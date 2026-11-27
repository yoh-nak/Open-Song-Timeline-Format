"""Bounded physical ZIP reader for OSTFP."""

from dataclasses import dataclass
from struct import pack_into, unpack_from
import zlib

from . import ByteSequence, MAX_SAFE_INTEGER, SdkError, _require_count
from ._zip_path import decode_zip_path, zip_path_key


@dataclass(frozen=True, slots=True)
class OstfpLimits:
    max_archive_bytes: int
    max_members: int
    max_expanded_bytes: int


@dataclass(frozen=True, slots=True)
class _Entry:
    path: str
    name: bytes
    key: str
    directory: bool
    offset: int
    method: int
    flags: int
    zip64_sizes: bool
    crc: int
    packed: int
    size: int


def _invalid() -> SdkError:
    return SdkError("SDK.INVALID_PACKAGE_HEADER", "Inconsistent ZIP directory, local record or member CRC.")


def _unsupported() -> SdkError:
    return SdkError("SDK.UNSUPPORTED_FORMAT", "ZIP feature or member path is outside the supported subset.")


def _measure_stored_ostfp(
    score_path: str, mime: ByteSequence, manifest: ByteSequence, score: ByteSequence,
    trailing_members: list[tuple[str, ByteSequence]], limits: OstfpLimits,
) -> tuple[tuple[tuple[bytes, ByteSequence], ...], int, int, int, bool]:
    """Measure the stored ZIP layout without allocating its output buffer."""
    members = ((b"mimetype", mime), (b"manifest.json", manifest), (score_path.encode("utf-8"), score),
               *((path.encode("utf-8"), data) for path, data in trailing_members))
    expanded = sum(member.byte_length for _, member in members)
    local_size = sum(30 + len(name) + member.byte_length for name, member in members)
    central_size = sum(46 + len(name) for name, _ in members)
    size = local_size + central_size + 22
    exceeds_limits = (len(members) >= 65535 or len(members) > limits.max_members or expanded > limits.max_expanded_bytes
                      or size > limits.max_archive_bytes or size >= 0xFFFFFFFF)
    return members, size, local_size, central_size, exceeds_limits


def _write_stored_ostfp(
    score_path: str, mime: ByteSequence, manifest: ByteSequence, score: ByteSequence,
    trailing_members: list[tuple[str, ByteSequence]], limits: OstfpLimits,
) -> ByteSequence:
    """Encode the edited OSTFP and its trailing members as stored ZIP32."""
    members, size, local_size, central_size, exceeds_limits = _measure_stored_ostfp(
        score_path, mime, manifest, score, trailing_members, limits)
    if exceeds_limits:
        raise SdkError("SDK.RESOURCE_LIMIT", "Edited OSTFP exceeds ZIP32 or archive limits.")
    raw = bytearray(size)
    local, central = 0, local_size
    for name, member in members:
        payload = member.copy_bytes()
        crc = zlib.crc32(payload)
        pack_into("<IHHHHHIIIHH", raw, local, 0x04034B50, 20, 0x800, 0, 0, 33,
                  crc, len(payload), len(payload), len(name), 0)
        start = local + 30
        raw[start:start + len(name)] = name
        start += len(name)
        raw[start:start + len(payload)] = payload
        pack_into("<IHHHHHHIIIHHHHHII", raw, central, 0x02014B50, 20, 20, 0x800, 0, 0, 33,
                  crc, len(payload), len(payload), len(name), 0, 0, 0, 0, 0, local)
        raw[central + 46:central + 46 + len(name)] = name
        local = start + len(payload)
        central += 46 + len(name)
    pack_into("<IHHHHIIH", raw, central, 0x06054B50, 0, 0, len(members), len(members), central_size, local_size, 0)
    return ByteSequence.capture(raw, limits.max_archive_bytes)


def read_zip(original: ByteSequence, limits: OstfpLimits) -> dict[str, ByteSequence]:
    _require_count(limits.max_members, "max_members")
    _require_count(limits.max_expanded_bytes, "max_expanded_bytes")
    raw = original.copy_bytes()
    first_tail = max(0, len(raw) - 22 - 65535)
    for tail in range(len(raw) - 22, first_tail - 1, -1):
        if (raw[tail:tail + 4] == b"PK\x05\x06"
                and tail + 22 + unpack_from("<H", raw, tail + 20)[0] == len(raw)):
            break
    else:
        raise _invalid()
    disk, start_disk, disk_count, count, central_size, central = unpack_from("<HHHHII", raw, tail + 4)
    if disk or start_disk:
        raise _unsupported()
    central_end = tail
    locator = tail - 20
    if locator >= 0 and central + central_size != tail and raw[locator:locator + 4] == b"PK\x06\x07":
        zip64_disk, _, disks = unpack_from("<IQI", raw, locator + 4)
        if zip64_disk != 0 or disks != 1:
            raise _unsupported()
        record = _u64(raw, locator + 8)
        if record != locator - 56 or record < 0 or raw[record:record + 4] != b"PK\x06\x06":
            raise _invalid()
        if _u64(raw, record + 4) != 44 or unpack_from("<II", raw, record + 16) != (0, 0):
            raise _unsupported()
        actual_count, actual_size, actual_offset = (_u64(raw, record + n) for n in (32, 40, 48))
        if (_u64(raw, record + 24) != actual_count or disk_count not in (65535, actual_count)
                or count not in (65535, actual_count) or central_size not in (0xffffffff, actual_size)
                or central not in (0xffffffff, actual_offset)):
            raise _invalid()
        count, central_size, central, central_end = actual_count, actual_size, actual_offset, record
    elif disk_count != count or count == 65535 or 0xffffffff in (central, central_size):
        raise _invalid()
    if count > limits.max_members:
        raise SdkError("SDK.RESOURCE_LIMIT", "ZIP member limit exceeded.")
    if count < 2 or central + central_size != central_end:
        raise _invalid()
    entries: list[_Entry] = []
    names: dict[str, bool] = {}
    cursor = central
    expanded = 0
    for _ in range(count):
        if cursor + 46 > central_end or raw[cursor:cursor + 4] != b"PK\x01\x02":
            raise _invalid()
        flags, method = unpack_from("<HH", raw, cursor + 8)
        crc, packed, size, length, extra, comment, disk = unpack_from("<IIIHHHH", raw, cursor + 16)
        attributes, offset = unpack_from("<II", raw, cursor + 38)
        end = cursor + 46 + length
        next_record = end + extra + comment
        if next_record > central_end:
            raise _invalid()
        if flags & ~0x80e or method not in (0, 8) or disk:
            raise _unsupported()
        zip64_sizes = 0xffffffff in (size, packed)
        size, packed, offset = _zip64_fields(raw, end, extra, size, packed, offset)
        name = raw[cursor + 46:end]
        if len(name) > 4097:
            raise _unsupported()
        path = decode_zip_path(name, flags)
        directory = path.endswith("/")
        key = zip_path_key(path.removesuffix("/"))
        unix_kind = (attributes >> 16) & 0xf000
        if (unix_kind not in (0, 0x4000 if directory else 0x8000)
                or (not directory and attributes & 0x10)):
            raise _unsupported()
        if (key in names or (directory and (size != 0 or key in ("mimetype", "manifest.json")))
                or (method == 0 and packed != size)):
            raise _invalid()
        names[key] = directory
        expanded += size
        if expanded > limits.max_expanded_bytes:
            raise SdkError("SDK.RESOURCE_LIMIT", "ZIP expanded byte limit exceeded.")
        entries.append(_Entry(path, name, key, directory, offset, method, flags, zip64_sizes, crc, packed, size))
        cursor = next_record
    if cursor != central_end:
        raise _invalid()
    entries.sort(key=lambda entry: entry.offset)
    if entries[0].path != "mimetype" or entries[0].method != 0 or entries[1].path != "manifest.json":
        raise _invalid()

    ranges = []
    cursor = 0
    for index, entry in enumerate(entries):
        offset = entry.offset
        if offset != cursor or offset + 30 > central or raw[offset:offset + 4] != b"PK\x03\x04":
            raise _invalid()
        flags, method = unpack_from("<HH", raw, offset + 6)
        crc, packed, size, name_length, extra = unpack_from("<IIIHH", raw, offset + 14)
        name_end = offset + 30 + name_length
        start = name_end + extra
        end = start + entry.packed
        next_offset = entries[index + 1].offset if index + 1 < len(entries) else central
        if (end > next_offset or next_offset > central or raw[offset + 30:name_end] != entry.name
                or (flags, method) != (entry.flags, entry.method)):
            raise _invalid()
        local_zip64 = 0xffffffff in (size, packed)
        if local_zip64 and (size, packed) != (0xffffffff, 0xffffffff):
            raise _invalid()
        size, packed = _zip64_fields(raw, name_end, extra, size, packed)
        expected = entry.crc, entry.packed, entry.size
        if not flags & 8:
            if end != next_offset or (crc, packed, size) != expected:
                raise _invalid()
        else:
            # Extent distinguishes a signature from a CRC of the same value.
            descriptor_length = next_offset - end
            wide = local_zip64 or entry.zip64_sizes
            length = 20 if wide else 12
            if (crc, packed, size) != (0, 0, 0) or descriptor_length not in (length, length + 4):
                raise _invalid()
            signed = descriptor_length == length + 4
            if signed and raw[end:end + 4] != b"PK\x07\x08":
                raise _invalid()
            values = end + (4 if signed else 0)
            if wide:
                actual = unpack_from("<I", raw, values)[0], _u64(raw, values + 4), _u64(raw, values + 12)
            else:
                actual = unpack_from("<III", raw, values)
            if actual != expected:
                raise _invalid()
        parts = entry.key.split("/")
        for index in range(1, len(parts)):
            if names.get("/".join(parts[:index])) is False:
                raise _invalid()
        ranges.append((entry, start, end))
        cursor = next_offset
    if cursor != central:
        raise _invalid()

    members = {}
    for entry, start, end in ranges:
        compressed = raw[start:end]
        payload = compressed if entry.method == 0 else _inflate(compressed, entry.size)
        if zlib.crc32(payload) != entry.crc:
            raise _invalid()
        if not entry.directory:
            members[entry.path] = ByteSequence.capture(payload, entry.size)
    if members["mimetype"].copy_bytes() != b"application/vnd.ostf-project+zip":
        raise _invalid()
    return members


def _u64(raw: bytes, offset: int) -> int:
    value = unpack_from("<Q", raw, offset)[0]
    if value > MAX_SAFE_INTEGER:
        raise SdkError("SDK.RESOURCE_LIMIT", "ZIP64 value exceeds the supported integer range.")
    return value


def _zip64_fields(raw: bytes, offset: int, length: int, *fields: int) -> tuple[int, ...]:
    count = fields.count(0xffffffff)
    if length and (length < 4 or unpack_from("<H", raw, offset)[0] != 1):
        raise _unsupported()
    if count:
        if length != 4 + count * 8 or unpack_from("<H", raw, offset + 2)[0] != count * 8:
            raise _invalid()
    elif length:
        raise _invalid()
    cursor = offset + 4
    values = []
    for field in fields:
        if field == 0xffffffff:
            values.append(_u64(raw, cursor))
            cursor += 8
        else:
            values.append(field)
    return tuple(values)


def _inflate(source: bytes, size: int) -> bytes:
    decoder = zlib.decompressobj(-zlib.MAX_WBITS)
    try:
        output = decoder.decompress(source, size + 1)
    except zlib.error as exc:
        raise _invalid() from exc
    if len(output) != size or not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:
        raise _invalid()
    return output

