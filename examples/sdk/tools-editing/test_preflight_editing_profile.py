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

    def test_runtime_may_remove_capability_or_add_requirements(self):
        advertised = json.loads(TOOL.read_bytes())
        with TemporaryDirectory() as directory:
            runtime = Path(directory) / "description.json"
            operation = advertised["operations"][0] | {"requiredHostFeatures": ["edit-transaction", "additional-feature"]}
            runtime.write_text(json.dumps({"revisions": [1], "operations": [operation]}), encoding="utf-8")
            result = preflight(HOST, TOOL, **REQUEST, runtime_description=runtime, check_runtime_subset=True)
            self.assertTrue(result["runtimeSubset"]["compatible"])
            self.assertFalse(result["requestEligible"])
            supported = REQUEST | {"features": {"edit-transaction", "additional-feature"}}
            result = preflight(HOST, TOOL, **supported, runtime_description=runtime, check_runtime_subset=True)
            self.assertTrue(result["requestEligible"])

            runtime.write_text(json.dumps({"revisions": [1], "operations": []}), encoding="utf-8")
            result = preflight(HOST, TOOL, **REQUEST, runtime_description=runtime, check_runtime_subset=True)
            self.assertTrue(result["runtimeSubset"]["compatible"])
            self.assertFalse(result["requestEligible"])

    def test_runtime_expansion_does_not_authorize_an_eligible_operation(self):
        advertised = json.loads(TOOL.read_bytes())
        operation = advertised["operations"][0]
        expanded = {"revisions": [1, 2, 3], "operations": [
            operation | {"requiredHostFeatures": []}, operation | {"target": "harmony-range"},
        ]}
        with TemporaryDirectory() as directory:
            runtime = Path(directory) / "description.json"
            runtime.write_text(json.dumps(expanded), encoding="utf-8")
            result = preflight(HOST, TOOL, **REQUEST, runtime_description=runtime, check_runtime_subset=True)
        self.assertEqual(result["runtime"]["status"], "eligible")
        self.assertFalse(result["requestEligible"])
        self.assertEqual(result["runtimeSubset"], {
            "compatible": False,
            "addedRevisions": [3],
            "addedOperations": [{"operation": "edit-note-velocity", "target": "harmony-range"}],
            "relaxedRequirements": [{"operation": "edit-note-velocity", "target": "note-selection",
                                     "removedHostFeatures": ["edit-transaction"]}],
        })

    def test_duplicate_operation_target_and_missing_runtime_are_rejected(self):
        advertised = json.loads(TOOL.read_bytes())
        with TemporaryDirectory() as directory:
            duplicates = Path(directory) / "duplicates.json"
            duplicates.write_text(json.dumps(advertised | {"operations": advertised["operations"] * 2}),
                                  encoding="utf-8")
            for advertised_path, runtime_path in ((TOOL, duplicates), (duplicates, TOOL)):
                with self.subTest(advertised=advertised_path.name, runtime=runtime_path.name):
                    with self.assertRaisesRegex(ValueError, "Duplicate operation and target"):
                        preflight(HOST, advertised_path, **REQUEST, runtime_description=runtime_path,
                                  check_runtime_subset=True)
        with self.assertRaisesRegex(ValueError, "requires --runtime-description"):
            preflight(HOST, TOOL, **REQUEST, check_runtime_subset=True)


if __name__ == "__main__":
    unittest.main()
