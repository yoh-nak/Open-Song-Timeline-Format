"""Exercise host-capture receipts against a built CLAP replay bundle."""

from argparse import ArgumentParser
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from unittest import TestCase

from check_clap_sidechain_evidence import make_host_capture_receipt, verify_host_capture_receipt


def check_capture(reference):
    test = TestCase()
    original = reference / "release.ostfp"
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        observed = folder / "captured.f32le"
        receipt = folder / "capture.json"
        # One Float32 rounding step below the first dry sample remains within the comparison tolerance.
        pcm = bytearray((reference / "reference.f32le").read_bytes())
        struct.pack_into("<I", pcm, 0, 0x3EFFFFFF)
        observed.write_bytes(pcm)
        metadata = make_host_capture_receipt(reference, observed, original, "Receipt fixture", "test build")
        test.assertEqual(metadata["comparison"], {"pcmMatchesFixture": True, "byteIdenticalToReference": False,
                                                  "projectRoutingRestoration": "unverified"})
        receipt.write_text(json.dumps(metadata), encoding="utf-8")
        test.assertEqual(verify_host_capture_receipt(reference, observed, original, receipt), metadata)

        metadata["comparison"]["projectRoutingRestoration"] = "verified"
        receipt.write_text(json.dumps(metadata), encoding="utf-8")
        with test.assertRaisesRegex(ValueError, "receipt differs"):
            verify_host_capture_receipt(reference, observed, original, receipt)

        different = folder / "different.ostfp"
        different.write_bytes(original.read_bytes() + b"test")
        with test.assertRaisesRegex(ValueError, "archive differs"):
            make_host_capture_receipt(reference, observed, different, "Receipt fixture", "test build")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    args = parser.parse_args()
    check_capture(args.reference)
    print("Capture receipt accepted a matching render and rejected a different archive and unverified routing claim.")


if __name__ == "__main__":
    main()
