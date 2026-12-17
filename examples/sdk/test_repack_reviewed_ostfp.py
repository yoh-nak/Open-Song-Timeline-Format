# SPDX-License-Identifier: MIT
"""Exercise authorized OSTFP saving and a refused retry with retained handoff data."""

from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent
saver = import_module("repack-reviewed-ostfp")


class ReviewedRepackTests(unittest.TestCase):
    def test_native_review_refuses_different_asset_or_archive_identity(self):
        archive = b"saved bytes"
        asset = {"id": "required-preset", "identity": saver.byte_identity(b"test")}
        opening = {"originalIdentity": saver.byte_identity(archive), "verifiedExternalAssets": [asset],
                   "declaredVersions": {"package": "2.0.0", "score": "6.0.0"}}
        native = {**opening, "packageAbiVersion": 1, "findings": [], "operations": {"read": {
            "status": "requires-check", "reason": "edition-companion-validation-required",
        }}}
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for report, code in (
                (native, None),
                ({**native, "originalIdentity": saver.byte_identity(b"another")}, "HANDOFF_REPACK_MISMATCH"),
                ({**native, "verifiedExternalAssets": []}, "HANDOFF_REPACK_MISMATCH"),
                ({**native, "operations": {}}, "HANDOFF_NATIVE_REVIEW_FAILED"),
            ):
                result = subprocess.CompletedProcess([], 0, json.dumps(report).encode(), b"")
                with self.subTest(code=code), patch.object(saver.subprocess, "run", return_value=result):
                    args = (root / "native", root, archive, {"required-preset": b"test"}, opening)
                    if code is None:
                        self.assertEqual(saver.check_native_opening(*args), native)
                    else:
                        with self.assertRaises(saver.PlaybackRefused) as refused:
                            saver.check_native_opening(*args)
                        self.assertEqual(refused.exception.report["code"], code)

    def test_authorized_repack_keeps_members_and_refusal_keeps_previous_save(self):
        with TemporaryDirectory() as directory, ZipFile(HERE / "fixtures/retained-preset-host-acceptance.zip") as fixture:
            root = Path(directory)
            source, preset, output = (root / name for name in ("source.ostfp", "preset.bin", "output.ostfp"))
            original = fixture.read("recovery.ostfp")
            source.write_bytes(original)
            preset.write_bytes(fixture.read("external-preset.bin"))
            args = [sys.executable, "-B", HERE / "repack-reviewed-ostfp.py", source, output,
                    "--expected-archive-sha256", sha256(original).hexdigest(),
                    "--external-asset", "required-preset", preset]
            success = subprocess.run(args, capture_output=True, check=True)
            report = json.loads(success.stdout)
            candidate = output.read_bytes()
            self.assertNotEqual(original, candidate)
            self.assertEqual(report["opening"]["originalIdentity"]["sha256"], sha256(candidate).hexdigest())
            self.assertEqual(report["opening"]["operations"]["read"]["status"], "ready")
            with ZipFile(source) as input_zip, ZipFile(output) as output_zip:
                self.assertEqual(input_zip.namelist(), output_zip.namelist())
                for path in input_zip.namelist():
                    self.assertEqual(input_zip.read(path), output_zip.read(path), path)
            occupied = subprocess.run(args, capture_output=True)
            self.assertEqual(json.loads(occupied.stderr)["code"], "HANDOFF_SAVE_FAILED")
            preset.write_bytes(b"wrong")
            refusal = subprocess.run(args, capture_output=True)
            self.assertEqual(refusal.returncode, 1)
            assessment = json.loads(refusal.stderr)["assessment"]
            self.assertEqual(assessment["findings"][0]["code"], "SDK.STALE_ARTIFACT")
            self.assertEqual(source.read_bytes(), original)
            self.assertEqual(output.read_bytes(), candidate)
