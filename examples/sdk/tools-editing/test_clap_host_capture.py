"""Exercise host-capture receipts against a built CLAP replay bundle."""

from argparse import ArgumentParser
from base64 import b64decode
import json
from pathlib import Path
import struct
import subprocess
from tempfile import TemporaryDirectory
from unittest import TestCase

from check_clap_sidechain_evidence import HERE, make_host_capture_receipt, verify_host_capture_receipt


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


def check_routing_capture(reference, probe, module):
    test = TestCase()
    original = reference / "release.ostfp"
    inputs = json.loads((reference / "receipt.json").read_bytes())["inputs"]
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        observation = folder / "routing.json"
        result = subprocess.check_output(["node", HERE / "replay-clap-sidechain.mjs", original, probe, module,
                                          inputs["channelId"], inputs["deviceId"], observation], timeout=30)
        observed = folder / "captured.f32le"
        observed.write_bytes(b64decode(json.loads(result)["pcm"], validate=True))
        metadata = make_host_capture_receipt(reference, observed, original, "JavaScript reference host",
                                             "routing test", observation)
        test.assertEqual(metadata["routingObservation"]["status"], "matches-fixture")
        test.assertEqual(metadata["comparison"]["projectRoutingRestoration"], "unverified")
        receipt = folder / "capture.json"
        receipt.write_text(json.dumps(metadata), encoding="utf-8")
        test.assertEqual(verify_host_capture_receipt(reference, observed, original, receipt, observation), metadata)

        original_report = json.loads(observation.read_bytes())
        for section, field, value in (("detector", "livePortId", "clap-port.99"),
                                      ("detector", "sourceChannelId", inputs["channelId"]),
                                      ("detector", "start", inputs["detector"]["start"] + 1),
                                      ("device", "deviceId", "other-device"),
                                      ("capture", "sha256", "0" * 64)):
            changed = {**original_report, section: {**original_report[section], field: value}}
            observation.write_text(json.dumps(changed), encoding="utf-8")
            with test.assertRaisesRegex(ValueError, "routing observation differs"):
                verify_host_capture_receipt(reference, observed, original, receipt, observation)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("--native", type=Path, nargs=2, metavar=("PROBE", "MODULE"))
    args = parser.parse_args()
    check_capture(args.reference)
    print("Capture receipt accepted a matching render and rejected a different archive and unverified routing claim.")
    if args.native:
        check_routing_capture(args.reference, *args.native)
        print("Native routing observation matched, and wrong route, device and capture identities were rejected.")


if __name__ == "__main__":
    main()
