"""Draft byte-identity checks for a local Tool approval, with no process launch."""

from hashlib import sha256
import json
from pathlib import Path
import stat

from scan_discovery_layout import MANIFEST, executable_parts, is_link


APPROVAL_BOUNDS = {"max_members": 32, "max_bytes": 65536}


class StaleToolDescriptor(ValueError):
    """The selected descriptor no longer matches the scan."""


def file_identity(path, remaining):
    digest = sha256()
    size = 0
    with path.open("rb") as handle:
        while chunk := handle.read(min(65536, remaining - size + 1)):
            size += len(chunk)
            if size > remaining:
                raise ValueError("package exceeds the byte limit")
            digest.update(chunk)
    return {"byteLength": size, "sha256": digest.hexdigest()}


def package_inventory(package, *, max_members, max_bytes):
    """Inventory regular files under a stable, locally selected package directory."""
    if type(max_members) is not int or max_members < 1 or type(max_bytes) is not int or max_bytes < 1:
        raise ValueError("positive inventory bounds are required")
    root_stat = package.lstat()
    if is_link(root_stat) or not stat.S_ISDIR(root_stat.st_mode):
        raise ValueError("expected a package directory")
    pending = [package]
    files = {}
    remaining = max_bytes
    seen = 0
    while pending:
        for path in pending.pop().iterdir():
            seen += 1
            if seen > max_members:
                raise ValueError("package exceeds the member limit")
            entry = path.lstat()
            if is_link(entry):
                raise ValueError("linked package entries cannot be approved by this check")
            if stat.S_ISDIR(entry.st_mode):
                pending.append(path)
            elif stat.S_ISREG(entry.st_mode):
                identity = file_identity(path, remaining)
                remaining -= identity["byteLength"]
                files[path.relative_to(package).as_posix()] = identity
            else:
                raise ValueError("expected a regular file or directory in the package")
    return files


def identify_selected_tool(candidate, *, max_members, max_bytes):
    """Describe the selected bytes so that a host can compare a separate approval."""
    descriptor = Path(candidate["descriptor"])
    if not descriptor.is_absolute() or descriptor.name != MANIFEST:
        raise ValueError("expected an absolute selected descriptor")
    executable = "/".join(executable_parts(candidate.get("entryPoint")))
    files = package_inventory(descriptor.parent, max_members=max_members, max_bytes=max_bytes)
    if files.get(MANIFEST, {}).get("sha256") != candidate["descriptorSha256"]:
        raise StaleToolDescriptor("selected descriptor changed after scanning")
    if executable not in files:
        raise ValueError("selected executable is missing")
    canon = json.dumps(files, sort_keys=True, separators=(",", ":")).encode("ascii")
    return {"toolId": candidate["toolId"], "version": candidate["version"],
            "entryPoint": executable, "packageSha256": sha256(canon).hexdigest()}


def check_local_approval(candidate, approval, *, max_members, max_bytes):
    identity = identify_selected_tool(candidate, max_members=max_members, max_bytes=max_bytes)
    return {"status": "matched" if approval == identity else "approval-required", "identity": identity}
