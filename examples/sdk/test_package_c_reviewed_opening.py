# SPDX-License-Identifier: MIT
"""Exercise the reviewed opening ABI with the existing OSTFP recovery fixture."""

from argparse import ArgumentParser
import ctypes as c
from hashlib import sha256
import json
from pathlib import Path


class Limits(c.Structure):
    _fields_ = [
        (name, c.c_uint64) for name in (
            "archive", "expanded", "members", "manifest", "member", "supplied", "supplied_count",
        )
    ]


class Asset(c.Structure):
    _fields_ = [("id", c.c_char_p), ("id_size", c.c_uint64), ("bytes", c.c_void_p), ("size", c.c_uint64)]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("archive", type=Path)
    parser.add_argument("preset", type=Path)
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run this acceptance replay without Python optimization.")
    lib = c.CDLL(str(args.library.resolve()))
    prefix = [c.c_void_p, c.c_uint64, c.POINTER(Asset), c.c_uint64, c.POINTER(Limits)]
    outputs = [c.c_void_p, c.c_uint64, c.POINTER(c.c_uint64)]
    reviewed = lib.ostf_package_preflight_reviewed_opening_v1
    reviewed.argtypes = [*prefix, c.c_char_p, c.c_uint64, *outputs]
    reviewed.restype = c.c_int32
    unpinned = lib.ostf_package_preflight_opening_v1
    unpinned.argtypes = [*prefix, *outputs]
    unpinned.restype = c.c_int32

    archive = args.archive.read_bytes()
    preset = args.preset.read_bytes()
    pin = sha256(archive).hexdigest().encode("ascii")
    limit = Limits(2_000_000, 2_000_000, 32, 65536, 2_000_000, 65536, 32)
    source = c.create_string_buffer(archive)
    preset_buffer = c.create_string_buffer(preset)
    asset_id = b"required-preset"
    verified = Asset(asset_id, len(asset_id), c.addressof(preset_buffer), len(preset))
    original = (source, len(archive), c.byref(verified), 1, c.byref(limit))

    def read(function, inputs):
        size = c.c_uint64()
        assert function(*inputs, None, 0, c.byref(size)) == 1
        out = c.create_string_buffer(size.value)
        assert function(*inputs, out, size.value, c.byref(size)) == 0
        return json.loads(out.raw)

    expected = read(unpinned, original)
    matched = read(reviewed, (*original, pin, len(pin)))
    assert matched == expected
    assert matched["operations"]["readScore"]["status"] == "ready"
    assert matched["operations"]["preview"]["status"] == "requires-check"

    # These bytes are neither the reviewed archive nor a valid ZIP. The asset ID
    # has an invalid character that would fail if asset contents were inspected.
    replacement = b"replaced archive"
    invalid_id = Asset(b"?", 1, c.addressof(preset_buffer), len(preset))
    stale = read(reviewed, (replacement, len(replacement), c.byref(invalid_id), 1, c.byref(limit), pin, len(pin)))
    assert stale["originalIdentity"] == {"sha256": sha256(replacement).hexdigest(), "byteLength": len(replacement)}
    assert stale["declaredVersions"] is None and not stale.get("scoreOverview")
    assert stale["findings"] == [{"code": "SDK.STALE_ARTIFACT", "targetId": "archive",
                                 "pointer": "/originalIdentity/sha256",
                                 "cause": "The archive changed since the previous assessment."}]
    assert stale["operations"]["preserve"]["status"] == "ready"
    assert all(operation == {"status": "blocked", "reason": "archive-review-required"}
               for name, operation in stale["operations"].items() if name != "preserve")

    size = c.c_uint64(777)
    out = c.create_string_buffer(b"sentinel")
    assert reviewed(*original, b"G" * 64, 64, out, 8, c.byref(size)) == 2
    assert (out.value, size.value) == (b"sentinel", 777)
    pin_buffer = c.create_string_buffer(pin)
    assert reviewed(*original, pin_buffer, 64, pin_buffer, 8, c.byref(size)) == 2
    assert pin_buffer.value == pin and size.value == 777
    assert source.raw[:-1] == archive and preset_buffer.raw[:-1] == preset
    print(json.dumps({
        "status": "matched",
        "abiVersion": matched["packageAbiVersion"],
        "matchedArchive": matched["originalIdentity"],
        "staleArchive": stale["originalIdentity"],
        "staleFinding": stale["findings"][0],
        "staleOperations": stale["operations"],
        "noWriteControls": ["invalid-pin", "pin-overlap"],
    }))


if __name__ == "__main__":
    main()
