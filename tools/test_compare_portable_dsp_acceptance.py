# SPDX-License-Identifier: MIT
"""Exercise the matrix checks with explicitly synthetic, non-runtime receipts."""

from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from zipfile import ZipFile

from compare_portable_dsp_acceptance import PLATFORMS, REQUIRED_TESTS, STEM, compare


def write_case(root, suffix, name, *, output=0.5, commit="checkout", fixture=b"fixture"):
    path = root / f"portable-dsp-c-abi-acceptance-{suffix}"
    path.mkdir(exist_ok=True)
    binary = name.encode()
    platform = {"os": name, "architecture": "test"}
    library_digest = sha256(binary).hexdigest()
    native = {"abiVersion": 1, "librarySha256": library_digest, "scope": "offline",
              "capabilities": ["gain"], "cases": [{"output": [output]}], "sidechainCases": [{"output": [0]}]}
    inventory = {"symbols": ["symbol"], "capabilityIds": ["gain"]}
    library = "install/library"
    archive = path / f"{STEM}.zip"
    with ZipFile(archive, "w") as bundle:
        bundle.writestr(f"{STEM}/{library}", binary)
        bundle.writestr(f"{STEM}/fixtures/adoption-vectors.json", fixture)
        bundle.writestr(f"{STEM}/expected-native.json", json.dumps({**native, "inventory": inventory}))
        bundle.writestr(f"{STEM}/portable-dsp-install.json", json.dumps({**platform, "library": library,
                        "librarySha256": library_digest, "abiVersion": 1}))
    payload = archive.read_bytes()
    receipt = {"archive": {"sha256": sha256(payload).hexdigest(), "byteLength": len(payload)},
               "sourceCommit": commit, "platform": platform, "fixtureSha256": sha256(fixture).hexdigest(),
               "nativeReplay": {"native": native, "inventory": inventory},
               "relocatedPackage": "verified", "consumerTests": sorted(REQUIRED_TESTS)}
    report = path / "verification.json"
    report.write_text(json.dumps(receipt), encoding="utf-8")
    return report


class MatrixTests(TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(TemporaryDirectory()))
        for suffix, name in PLATFORMS.items():
            write_case(self.root, suffix, name)

    def test_platform_binaries_can_differ(self):
        result = compare(self.root, "checkout")
        self.assertEqual(len({runner["librarySha256"] for runner in result["runners"]}), 3)

    def test_different_checkout_is_refused(self):
        write_case(self.root, "macos-15", "Darwin", commit="other")
        with self.assertRaisesRegex(ValueError, "checkout"):
            compare(self.root, "checkout")

    def test_different_pcm_and_fixture_are_refused(self):
        for change in ({"output": 0.25}, {"fixture": b"other"}):
            with self.subTest(change=change):
                write_case(self.root, "macos-15", "Darwin", **change)
                with self.assertRaisesRegex(ValueError, "disagree"):
                    compare(self.root, "checkout")

    def test_altered_receipt_pcm_is_refused(self):
        report = write_case(self.root, "macos-15", "Darwin")
        contents = json.loads(report.read_text(encoding="utf-8"))
        contents["nativeReplay"]["native"]["cases"][0]["output"] = [0.25]
        report.write_text(json.dumps(contents), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "differ from the archive"):
            compare(self.root, "checkout")


if __name__ == "__main__":
    main()
