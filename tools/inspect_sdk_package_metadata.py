"""Read package metadata or compare archive files to an existing SDK installation."""

from email.parser import BytesParser
from hashlib import file_digest
import json
from pathlib import Path, PurePosixPath
import sys
import tarfile
from zipfile import ZipFile


MAX_METADATA_BYTES = 1024 * 1024


def npm_metadata(path):
    with tarfile.open(path, "r:gz") as archive:
        members = [member for member in archive if member.name == "package/package.json"]
        if len(members) != 1 or not members[0].isfile() or members[0].size > MAX_METADATA_BYTES:
            raise ValueError("Expected one regular package/package.json in the npm archive")
        with archive.extractfile(members[0]) as metadata:
            values = json.load(metadata)
    result = {key: values[key] for key in ("name", "version")}
    if any(not isinstance(value, str) or not value.strip() for value in result.values()):
        raise ValueError("Expected a non-empty npm package name and version")
    return result


def wheel_metadata(path):
    with ZipFile(path) as archive:
        members = []
        for member in archive.infolist():
            parts = PurePosixPath(member.filename).parts
            if len(parts) == 2 and parts[0].endswith(".dist-info") and parts[1] == "METADATA":
                members.append(member)
        if len(members) != 1 or members[0].file_size > MAX_METADATA_BYTES:
            raise ValueError("Expected one top-level dist-info/METADATA entry in the wheel")
        headers = BytesParser().parsebytes(archive.read(members[0]), headersonly=True)
    result = {}
    for field in ("Name", "Version"):
        values = headers.get_all(field, [])
        if len(values) != 1 or not values[0].strip():
            raise ValueError(f"Expected one non-empty wheel metadata {field} field")
        result[field.lower()] = values[0]
    return result


def verify_files(root, members, open_member, *, ignore_python_cache=False):
    if not members or len({name for name, _ in members}) != len(members):
        raise ValueError("Expected unique SDK files in the archive")
    files = {}
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if ignore_python_cache and ("__pycache__" in relative.parts or path.suffix == ".pyc"):
            continue
        if path.is_file():
            files[relative.as_posix()] = path
    expected = {name for name, _ in members}
    if expected != files.keys():
        raise ValueError(f"Installed SDK inventory differs from the archive ({root.name}); "
                         f"missing: {sorted(expected - files.keys())}; unexpected: {sorted(files.keys() - expected)}")
    for name, entry in members:
        with open_member(entry) as archived, files[name].open("rb") as installed:
            if file_digest(archived, "sha256").digest() != file_digest(installed, "sha256").digest():
                raise ValueError(f"Installed SDK file differs from the archive: {root.name}/{name}")


def archive_identity(path):
    with path.open("rb") as stream:
        return {"byteLength": path.stat().st_size, "sha256": file_digest(stream, "sha256").hexdigest()}


def verify_installed(npm_path, wheel_path, npm_root, python_root):
    with tarfile.open(npm_path, "r:gz") as archive:
        npm_files = []
        for member in archive:
            if member.isdir():
                continue
            if not member.isfile() or not member.name.startswith("package/"):
                raise ValueError("Expected only regular npm package files")
            npm_files.append((member.name.removeprefix("package/"), member))
        verify_files(npm_root, npm_files, archive.extractfile)
    with ZipFile(wheel_path) as archive:
        wheel_files = [(entry.filename.removeprefix("ostf_sdk/"), entry) for entry in archive.infolist()
                       if not entry.is_dir() and entry.filename.startswith("ostf_sdk/")]
        verify_files(python_root / "ostf_sdk", wheel_files, archive.open, ignore_python_cache=True)
    return {"npmArchive": archive_identity(npm_path), "pythonWheel": archive_identity(wheel_path)}


if __name__ == "__main__":
    if sys.argv[1:2] == ["--verify-installed"]:
        print(json.dumps(verify_installed(*(Path(path) for path in sys.argv[2:]))))
    else:
        npm_path, wheel_path = sys.argv[1:]
        print(json.dumps({"typescript": npm_metadata(npm_path), "python": wheel_metadata(wheel_path)}))
