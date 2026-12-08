"""Draft installer publication for an explicitly chosen local Tool root."""

from hashlib import sha256
import os
from pathlib import Path
import stat
from tempfile import mkdtemp

from check_discovered_tool_approval import identify_selected_tool
from scan_discovery_layout import MANIFEST, TOOL_ID, VERSION, inspect_target, is_link, read_metadata


def regular_entry(path, expected_type):
    entry = path.lstat()
    return not is_link(entry) and expected_type(entry.st_mode)


def package_root(root, tool_id):
    if not TOOL_ID.fullmatch(tool_id):
        raise ValueError("expected a reverse-domain Tool ID")
    root = Path(root)
    if not root.is_absolute():
        raise ValueError("expected an absolute installation root")
    resolved = root.resolve(strict=True)
    package = resolved / tool_id
    if not package.is_relative_to(resolved):
        raise ValueError("Tool directory is outside the installation root")
    return package


def begin_stage(root, tool_id):
    package = package_root(root, tool_id)
    package.mkdir(exist_ok=True)
    if not regular_entry(package, stat.S_ISDIR) or package.resolve(strict=True).name != tool_id:
        raise ValueError("expected a local Tool directory")
    return Path(mkdtemp(prefix=".stage-", dir=package))


def checked_stage(root, tool_id, stage):
    package = package_root(root, tool_id)
    stage = Path(stage)
    if (stage.parent != package or not stage.name.startswith(".stage-")
            or not regular_entry(package, stat.S_ISDIR) or not regular_entry(stage, stat.S_ISDIR)
            or package.resolve(strict=True).name != tool_id
            or stage.resolve(strict=True).parent != package):
        raise ValueError("expected a local stage directly under the Tool directory")
    return stage


def review_stage(root, tool_id, version, stage, target, *, max_members, max_bytes):
    if not VERSION.fullmatch(version):
        raise ValueError("expected a SemVer package version")
    folder = checked_stage(root, tool_id, stage)
    descriptor = folder / MANIFEST
    if not regular_entry(descriptor, stat.S_ISREG):
        raise ValueError("expected a regular staged Tool descriptor")
    data, source = read_metadata(descriptor, tool_id, version)
    candidate = {
        "toolId": tool_id, "version": version, "descriptor": str(descriptor),
        "descriptorSha256": sha256(source).hexdigest(), **inspect_target(data, target, folder, regular_entry),
    }
    return identify_selected_tool(candidate, max_members=max_members, max_bytes=max_bytes)


def publish_stage(root, tool_id, version, stage, target, reviewed, *, max_members, max_bytes):
    """Recheck and publish one version. Participating installers share the lock."""
    if not VERSION.fullmatch(version):
        raise ValueError("expected a SemVer package version")
    folder = checked_stage(root, tool_id, stage)
    destination = folder.parent / version
    if destination.resolve().parent != folder.parent:
        raise ValueError("destination is outside the Tool directory")
    lock = folder.parent / ".publish-lock"
    with lock.open("xb"):
        pass
    try:
        if os.path.lexists(destination):
            raise FileExistsError("Tool version is already present")
        observed = review_stage(root, tool_id, version, folder, target,
                                max_members=max_members, max_bytes=max_bytes)
        if observed != reviewed:
            raise ValueError("staged Tool differs from the reviewed package")
        folder.rename(destination)
        return destination
    finally:
        lock.unlink()
