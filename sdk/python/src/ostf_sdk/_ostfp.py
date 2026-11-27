"""OSTFP local header prefix inspection without member extraction."""

from dataclasses import dataclass
from struct import unpack_from

from . import ByteSequence, SdkError

_MIMETYPE = b"application/vnd.ostf-project+zip"
_LOCAL_HEADER = b"PK\x03\x04"


@dataclass(frozen=True, slots=True)
class OstfpPrefixInspection:
    original: ByteSequence
    scope: str = "local-header-prefix"


def inspect_ostfp_prefix(source: bytes | bytearray, max_byte_length: int) -> OstfpPrefixInspection:
    """Recognize the first two local records and retain the supplied bytes."""
    original = ByteSequence.capture(source, max_byte_length)
    prefix = original.copy_range(0, min(original.byte_length, 65700), 65700)
    invalid = SdkError("SDK.INVALID_PACKAGE_HEADER", "Invalid or truncated OSTFP local header prefix.")
    if len(prefix) < 38 or prefix[:4] != _LOCAL_HEADER:
        raise invalid
    flags, method = unpack_from("<HH", prefix, 6)
    compressed, expanded, name_length, extra_length = unpack_from("<IIHH", prefix, 18)
    if method != 0 or name_length != 8 or prefix[30:38] != b"mimetype":
        raise invalid
    if flags & 0x2049:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Encrypted or descriptor-based mimetype entries are unsupported.")
    data = 38 + extra_length
    second = data + len(_MIMETYPE)
    if (compressed != len(_MIMETYPE) or expanded != len(_MIMETYPE)
            or prefix[data:second] != _MIMETYPE or len(prefix) < second + 43
            or prefix[second:second + 4] != _LOCAL_HEADER):
        raise invalid
    name_length, extra_length = unpack_from("<HH", prefix, second + 26)
    if (name_length != 13 or prefix[second + 30:second + 43] != b"manifest.json"
            or original.byte_length < second + 43 + extra_length):
        raise invalid
    return OstfpPrefixInspection(original)
