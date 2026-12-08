"""Draft installer publication and retirement for a chosen local Tool root."""

from contextlib import ExitStack, contextmanager
import errno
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
    _require_local_package(package, tool_id)
    return Path(mkdtemp(prefix=".stage-", dir=package))


def _require_local_package(package, tool_id):
    if not regular_entry(package, stat.S_ISDIR) or package.resolve(strict=True).name != tool_id:
        raise ValueError("expected a local Tool directory")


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
    return _review_package(folder, tool_id, version, target, max_members=max_members, max_bytes=max_bytes)


def _review_package(folder, tool_id, version, target, *, max_members, max_bytes):
    descriptor = folder / MANIFEST
    if not regular_entry(descriptor, stat.S_ISREG):
        raise ValueError("expected a regular Tool descriptor")
    data, source = read_metadata(descriptor, tool_id, version)
    candidate = {
        "toolId": tool_id, "version": version, "descriptor": str(descriptor),
        "descriptorSha256": sha256(source).hexdigest(), **inspect_target(data, target, folder, regular_entry),
    }
    return identify_selected_tool(candidate, max_members=max_members, max_bytes=max_bytes)


@contextmanager
def _publication_lock(package):
    # Keep the guard at a stable path so simultaneous open calls lock the same file.
    guard = package / ".publish-guard"
    try:
        if not regular_entry(guard, stat.S_ISREG):
            raise ValueError("expected a regular publication guard")
    except FileNotFoundError:
        pass
    flags = os.O_RDWR | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(guard, flags, 0o600), "r+b") as handle:
        opened = os.fstat(handle.fileno())
        entry = guard.lstat()
        if (is_link(entry) or not stat.S_ISREG(opened.st_mode)
                or opened.st_nlink != 1 or not os.path.samestat(opened, entry)):
            raise ValueError("expected a regular publication guard")
        _lock_guard(handle.fileno())
        if os.path.lexists(package / ".publish-lock"):
            raise FileExistsError("legacy publication marker exists")
        yield


def _lock_guard(descriptor):
    try:
        if os.name == "nt":
            import msvcrt
            msvcrt.locking(descriptor, msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError as error:
        if error.errno not in (errno.EACCES, errno.EAGAIN, errno.EWOULDBLOCK):
            raise
        raise FileExistsError("Tool publication is busy") from error


def inspect_publication(root, tool_id, version, stage, target, reviewed, *, max_members, max_bytes):
    """Classify an interrupted publication without moving or replacing either copy."""
    if not VERSION.fullmatch(version):
        raise ValueError("expected a SemVer package version")
    package = package_root(root, tool_id)
    stage = Path(stage)
    if stage.parent != package or not stage.name.startswith(".stage-"):
        raise ValueError("expected a local stage directly under the Tool directory")
    _require_local_package(package, tool_id)
    destination = package / version
    with ExitStack() as lock:
        try:
            lock.enter_context(_publication_lock(package))
        except FileExistsError:
            return "publication-busy"

        staged = os.path.lexists(stage)
        published = os.path.lexists(destination)
        if staged and published:
            return "conflict"
        if not staged and not published:
            return "missing"
        if staged:
            folder = checked_stage(root, tool_id, stage)
        else:
            if not regular_entry(destination, stat.S_ISDIR) or destination.resolve(strict=True).name != version:
                raise ValueError("expected an installed local Tool directory")
            folder = destination
        observed = _review_package(folder, tool_id, version, target, max_members=max_members, max_bytes=max_bytes)
        if observed != reviewed:
            return "conflict"
        return "ready-to-publish" if staged else "published"


def publish_stage(root, tool_id, version, stage, target, reviewed, *, max_members, max_bytes):
    """Recheck and publish one version. Participating installers share the lock."""
    if not VERSION.fullmatch(version):
        raise ValueError("expected a SemVer package version")
    folder = checked_stage(root, tool_id, stage)
    destination = folder.parent / version
    if destination.resolve().parent != folder.parent:
        raise ValueError("destination is outside the Tool directory")
    with _publication_lock(folder.parent):
        if os.path.lexists(destination):
            raise FileExistsError("Tool version is already present")
        observed = review_stage(root, tool_id, version, folder, target,
                                max_members=max_members, max_bytes=max_bytes)
        if observed != reviewed:
            raise ValueError("staged Tool differs from the reviewed package")
        folder.rename(destination)
        return destination


def retire_version(root, tool_id, version, target, reviewed, *, max_members, max_bytes):
    """Hide one reviewed version from discovery while retaining its package files."""
    if not VERSION.fullmatch(version):
        raise ValueError("expected a SemVer package version")
    package = package_root(root, tool_id)
    _require_local_package(package, tool_id)
    with _publication_lock(package):
        # Match the scanner's case-sensitive version name even on case-insensitive filesystems.
        version_path = next((child for child in package.iterdir() if child.name == version), None)
        if version_path is None:
            raise FileNotFoundError("Tool version is not installed")
        if not regular_entry(version_path, stat.S_ISDIR):
            raise ValueError("expected an installed local Tool directory")
        observed = _review_package(version_path, tool_id, version, target, max_members=max_members, max_bytes=max_bytes)
        if observed != reviewed:
            raise ValueError("installed Tool differs from the reviewed package")

        retired = Path(mkdtemp(prefix=".retired-", dir=package))
        destination = retired / version
        try:
            version_path.rename(destination)
        except OSError:
            retired.rmdir()
            raise
        return destination


def restore_retired_version(root, tool_id, version, retired, target, reviewed, *, max_members, max_bytes):
    """Publish the retained copy again once its original reviewed identity matches."""
    if not VERSION.fullmatch(version):
        raise ValueError("expected a SemVer package version")
    package = package_root(root, tool_id)
    _require_local_package(package, tool_id)
    retired = Path(retired)
    container = retired.parent
    if container.parent != package or not container.name.startswith(".retired-") or retired.name != version:
        raise ValueError("expected a retained version under the same Tool directory")
    destination = package / version
    with _publication_lock(package):
        if os.path.lexists(destination):
            raise FileExistsError("Tool version is already present")
        if not regular_entry(container, stat.S_ISDIR) or not regular_entry(retired, stat.S_ISDIR):
            raise ValueError("expected a local retained Tool directory")
        resolved = retired.resolve(strict=True)
        if resolved.parent != container or resolved.name != version:
            raise ValueError("expected a local retained Tool directory")
        observed = _review_package(retired, tool_id, version, target, max_members=max_members, max_bytes=max_bytes)
        if observed != reviewed:
            raise ValueError("retained Tool differs from the reviewed package")
        retired.rename(destination)
        return destination
