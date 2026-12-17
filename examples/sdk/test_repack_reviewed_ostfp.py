# SPDX-License-Identifier: MIT
"""Exercise authorized OSTFP saving and a refused retry with retained handoff data."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent


class ReviewedRepackTests(unittest.TestCase):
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
