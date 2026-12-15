# SPDX-License-Identifier: MIT
"""Verify the integrity inventory of an extracted acceptance bundle."""

from hashlib import file_digest
from pathlib import PurePosixPath
import re
import stat
from zipfile import ZipFile


BUNDLE_ROOT = "OSTF-Adoption-Acceptance/"


def check_inventory(root, *, inventory_name="SHA256SUMS.txt"):
    names = set()
    for line in (root / inventory_name).read_text(encoding="utf-8").splitlines():
        fingerprint, name = line.split("  ", 1)
        relative = PurePosixPath(name)
        if (not re.fullmatch(r"[a-f0-9]{64}", fingerprint) or name in names or not relative.parts
                or relative.as_posix() != name or relative.is_absolute() or ".." in relative.parts
                or "\\" in name or ":" in name):
            raise ValueError("Invalid or duplicate bundle inventory entry.")
        path = root.joinpath(*relative.parts)
        if not path.resolve(strict=True).is_relative_to(root) or path.is_symlink():
            raise ValueError(f"Bundle file leaves its root: {name}")
        with path.open("rb") as stream:
            if file_digest(stream, "sha256").hexdigest() != fingerprint:
                raise ValueError(f"Bundle file differs from its SHA-256: {name}")
        names.add(name)
    actual = {path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file()}
    if not names or actual != names | {inventory_name}:
        raise ValueError("The extracted bundle inventory differs from the declared files.")
    return names


def file_identity(path):
    with path.open("rb") as stream:
        return {"byteLength": path.stat().st_size, "sha256": file_digest(stream, "sha256").hexdigest()}


def check_archive(archive, root, names, *, bundle_root=BUNDLE_ROOT, inventory_name="SHA256SUMS.txt"):
    """Bind the extracted bundle to the exact archive supplied for replay."""
    expected = {bundle_root + name for name in names | {inventory_name}}
    with ZipFile(archive) as bundle:
        members = bundle.infolist()
        if len(members) != len(expected) or {member.filename for member in members} != expected:
            raise ValueError("The acceptance ZIP differs from the extracted inventory.")
        for member in members:
            target = root / member.filename.removeprefix(bundle_root)
            if not stat.S_ISREG(member.external_attr >> 16) or member.file_size != target.stat().st_size:
                raise ValueError(f"Invalid acceptance ZIP member: {member.filename}")
            with target.open("rb") as local, bundle.open(member) as archived:
                if file_digest(local, "sha256").digest() != file_digest(archived, "sha256").digest():
                    raise ValueError(f"Acceptance ZIP member differs from the extracted file: {member.filename}")
    return {"name": archive.name, **file_identity(archive)}
