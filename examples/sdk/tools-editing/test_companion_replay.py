# SPDX-License-Identifier: MIT
"""Exercise read-only companion evidence replay and its failure paths."""

import json
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from check_companion_edits import check, sha256, verify


class CompanionReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        capture = TemporaryDirectory()
        cls.addClassCleanup(capture.cleanup)
        cls.capture = Path(capture.name).resolve()
        check(cls.capture)

    def relocated_capture(self):
        destination = TemporaryDirectory()
        self.addCleanup(destination.cleanup)
        return copytree(self.capture, Path(destination.name).resolve() / "relocated")

    def test_replays_relocated_capture_without_starting_processes(self):
        root = self.relocated_capture()
        before = {path.relative_to(root): sha256(path.read_bytes()) for path in root.rglob("*") if path.is_file()}
        with patch("check_companion_edits.subprocess.check_output", side_effect=AssertionError("unexpected process")):
            summary = verify(root)
        self.assertEqual(summary["hostOutcomes"], 20)
        self.assertEqual(summary["captureSha256"], before[Path("report.json")])
        self.assertEqual(before, {path.relative_to(root): sha256(path.read_bytes())
                                  for path in root.rglob("*") if path.is_file()})

    def test_rejects_modified_original(self):
        root = self.relocated_capture()
        source = root / "instrumental.ostfp"
        source.write_bytes(source.read_bytes() + b"changed")
        with self.assertRaisesRegex(AssertionError, "source digest differs"):
            verify(root)

    def test_rejects_modified_request(self):
        root = self.relocated_capture()
        request = root / "scale" / "js" / "request.json"
        body = json.loads(request.read_bytes())
        body["input"]["endTick"] += 1
        request.write_text(json.dumps(body), encoding="utf-8")
        with self.assertRaisesRegex(AssertionError, "request"):
            verify(root)

    def test_rejects_rehashed_package_with_changed_attachment(self):
        root = self.relocated_capture()
        outputs = root / "velocity" / "js"
        saved = outputs / "saved.ostfp"
        with ZipFile(saved) as archive:
            members = {name: archive.read(name) for name in archive.namelist()}
        members["assets/attachment.bin"] = b"changed attachment"
        with ZipFile(saved, "w") as archive:
            for name, payload in members.items():
                archive.writestr(name, payload)
        data = saved.read_bytes()
        (outputs / "preview.ostfp").write_bytes(data)
        result_file = outputs / "result.json"
        result = json.loads(result_file.read_bytes())
        result["savedSha256"] = sha256(data)
        result_file.write_text(json.dumps(result), encoding="utf-8")
        report_file = root / "report.json"
        report = json.loads(report_file.read_bytes())
        report["cases"]["velocity"]["js"] = result
        report_file.write_text(json.dumps(report), encoding="utf-8")
        with self.assertRaisesRegex(AssertionError, "assets/attachment.bin"):
            verify(root)


if __name__ == "__main__":
    unittest.main()
