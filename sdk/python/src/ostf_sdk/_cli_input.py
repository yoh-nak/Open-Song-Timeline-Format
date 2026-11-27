"""Shared bounded input for local OSTF commands."""

from pathlib import Path
import stat

from . import OstfpLimits, SdkError

_LIMITS = OstfpLimits(max_archive_bytes=16 * 1024 * 1024, max_expanded_bytes=64 * 1024 * 1024, max_members=1000)


def _read_bounded(path: Path) -> bytearray:
    info = path.stat()
    if not stat.S_ISREG(info.st_mode):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a regular file.")
    if info.st_size > _LIMITS.max_archive_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Input exceeds the archive byte limit.")
    data = bytearray()
    with path.open("rb") as stream:
        while chunk := stream.read(min(64 * 1024, _LIMITS.max_archive_bytes - len(data) + 1)):
            if len(chunk) > _LIMITS.max_archive_bytes - len(data):
                raise SdkError("SDK.RESOURCE_LIMIT", "Input exceeds the archive byte limit.")
            data.extend(chunk)
    return data


