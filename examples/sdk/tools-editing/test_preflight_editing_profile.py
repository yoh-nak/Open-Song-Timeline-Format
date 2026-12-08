"""Verify offline Editing Profile capability preflight."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from preflight_editing_profile import preflight


HERE = Path(__file__).resolve().parent
HOST = HERE / "preflight-host.json"
TOOL = HERE / "preflight-tool.json"
REQUEST = {"operation": "edit-note-velocity", "target": "note-selection", "features": {"edit-transaction"}}


class EditingProfilePreflightTests(unittest.TestCase):
    def test_profile_only_uses_revision_one(self):
        report = preflight(HOST, TOOL, **REQUEST)
        self.assertEqual(report["prelaunch"], {
            "status": "eligible", "agreement": {"revision": 1, "operations": ["edit-note-velocity"]},
        })

    def test_missing_host_feature_and_wrong_target(self):
        self.assertEqual(preflight(HOST, TOOL, **(REQUEST | {"features": set()}))["prelaunch"]["status"],
                         "host-feature-unavailable")
        self.assertEqual(preflight(HOST, TOOL, **(REQUEST | {"target": "harmony-range"}))["prelaunch"]["status"],
                         "operation-unavailable")

    def test_runtime_can_withdraw_the_agreement(self):
        advertised = json.loads(TOOL.read_bytes())
        with TemporaryDirectory() as directory:
            runtime = Path(directory) / "description.json"
            runtime.write_text(json.dumps(advertised | {"revisions": [2]}), encoding="utf-8")
            result = preflight(HOST, TOOL, **REQUEST, runtime_description=runtime)
            self.assertEqual(result["prelaunch"]["status"], "eligible")
            self.assertEqual(result["runtime"]["status"], "revision-unavailable")
            self.assertTrue(result["descriptionChanged"])
            self.assertTrue(result["agreementChanged"])

            runtime.write_text(json.dumps(advertised | {"revisions": [1, 3]}), encoding="utf-8")
            result = preflight(HOST, TOOL, **REQUEST, runtime_description=runtime)
            self.assertTrue(result["descriptionChanged"])
            self.assertFalse(result["agreementChanged"])

    def test_invalid_runtime_does_not_return_a_success_report(self):
        with TemporaryDirectory() as directory:
            runtime = Path(directory) / "description.json"
            runtime.write_text(json.dumps({"revisions": "1", "operations": []}), encoding="utf-8")
            command = [sys.executable, HERE / "preflight_editing_profile.py", HOST, TOOL,
                       "--operation", "edit-note-velocity", "--target", "note-selection",
                       "--host-feature", "edit-transaction", "--runtime-description", runtime]
            result = subprocess.run(command, capture_output=True, timeout=15, check=False)
            self.assertEqual(result.returncode, 1)
            self.assertFalse(result.stdout)
            self.assertIn(b"Invalid OSTF Tools capability declaration", result.stderr)


if __name__ == "__main__":
    unittest.main()
