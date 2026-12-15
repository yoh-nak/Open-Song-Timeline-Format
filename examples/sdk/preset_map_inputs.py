# SPDX-License-Identifier: MIT
"""Read bounded preset-map evidence without loading any playback adapter."""

from ostf_sdk import SdkError


MAX_MAP = 16_384


def read_bounded(path, limit):
    try:
        with path.open("rb") as stream:
            data = stream.read(limit + 1)
    except FileNotFoundError:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "A saved receiver input is missing.", pointer=f"/{path.name}") from None
    if len(data) > limit:
        raise SdkError("SDK.RESOURCE_LIMIT", "Saved reference input exceeds the byte limit.", pointer=f"/{path.name}")
    return data


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise SdkError("SDK.INVALID_STRUCTURE", "Duplicate JSON property in the preset map.")
    return result
