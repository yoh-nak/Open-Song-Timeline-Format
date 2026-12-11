"""Read exact source and executable fingerprints for adapter evidence."""

from hashlib import sha256
from importlib.metadata import distributions
import json
import os
from pathlib import Path


def file_fingerprints(**paths):
    result = {}
    for field, path in paths.items():
        if path is not None:
            digest = sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            result[field] = digest.hexdigest()
    return result


def runtime_fingerprint(root, entries):
    names = sorted(path.relative_to(root).as_posix() for path in entries if path.is_file()
                   and path.suffix != ".pyc" and "__pycache__" not in path.parts)
    inventory = file_fingerprints(**{name: root / name for name in names})
    return sha256(json.dumps(inventory, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()


def reference_packages(*, include_sqlite=False):
    observed = {"javascript": {"mode": "checkout"}, "python": {"mode": "checkout"}}
    if npm := os.environ.get("OSTF_TEST_INSTALLED_NPM"):
        root = Path(npm).resolve(strict=True)
        metadata = root / "package.json"
        package = json.loads(metadata.read_bytes())
        (root / "dist" / "index.js").resolve(strict=True)
        files = [metadata, *(root / "dist").rglob("*")]
        if include_sqlite:
            files.append((root / "storage" / "sqlite.mjs").resolve(strict=True))
        observed["javascript"] = {
            "mode": "installed", "name": package["name"], "version": package["version"],
            "runtimeSha256": runtime_fingerprint(root, files),
        }
    if wheel := os.environ.get("OSTF_TEST_INSTALLED_PYTHON"):
        root = Path(wheel).resolve(strict=True)
        package, = distributions(path=[str(root)], name="ostf-sdk-development")
        (root / "ostf_sdk" / "__init__.py").resolve(strict=True)
        observed["python"] = {
            "mode": "installed", "name": package.metadata["Name"], "version": package.version,
            "runtimeSha256": runtime_fingerprint(root, (root / "ostf_sdk").rglob("*")),
        }
    return observed
