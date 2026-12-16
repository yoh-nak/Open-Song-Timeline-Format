"""Guard the minimum independent sidechain validation coverage."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from clap_validator_evidence import PLUGIN_ID, REQUIRED, VALIDATOR_VERSION, capture, identity, summarize


MODULE = "reference.clap"


def make_result(scope, name, code="success", details=None):
    reference = {"path": MODULE, "test": name}
    if scope == "plugin-instance":
        reference["plugin_id"] = PLUGIN_ID
    return {"test": {scope: reference}, "status": {"code": code, "details": details}}


class IndependentClapEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.report = {"results": [make_result(scope, name)
                                    for scope, required in REQUIRED.items() for name in sorted(required)]}
        self.report["results"].append(make_result("plugin-instance", "preset-example", "skipped", "No preset extension"))

    @staticmethod
    def summary(report):
        return summarize(json.dumps(report).encode(), MODULE)

    def test_preserves_optional_skip_with_reasons(self):
        observed = self.summary(self.report)
        self.assertEqual(observed["passed"], sum(map(len, REQUIRED.values())))
        self.assertEqual(observed["skipped"], [
            {"scope": "plugin-instance", "test": "preset-example", "reason": "No preset extension"}])

    def test_rejects_missing_skipped_and_failed_required_checks(self):
        for status, reason in [(None, "checks did not pass"), ("skipped", "checks did not pass"), ("failed", "is failed")]:
            with self.subTest(status=status):
                observation = deepcopy(self.report)
                row = observation["results"].pop(0)
                if status is not None:
                    row["status"] = {"code": status, "details": "Unavailable"}
                    observation["results"].append(row)
                with self.assertRaisesRegex(ValueError, reason):
                    self.summary(observation)

    def test_retains_raw_warning_without_a_pass_receipt(self):
        self.report["results"] = [
            make_result("plugin-instance", "process-audio-denormals", "warning", "Timing threshold exceeded.")
        ]
        raw = json.dumps(self.report).encode()
        transcript = b"Timing warning"
        with TemporaryDirectory() as work:
            root = Path(work)
            module, validator = root / MODULE, root / "validator"
            module.write_bytes(b"module")
            validator.write_bytes(b"validator")
            for code, error_type in [(0, ValueError), (1, subprocess.CalledProcessError)]:
                with self.subTest(exit_code=code):
                    output = root / f"capture-{code}"
                    result = subprocess.CompletedProcess([], code, raw, transcript)
                    with patch("clap_validator_evidence.subprocess.check_output",
                               return_value=VALIDATOR_VERSION.encode()), patch(
                                   "clap_validator_evidence.subprocess.run", return_value=result):
                        with self.assertRaises(error_type):
                            capture(validator, module, output)
                    self.assertEqual((output / "validator.json").read_bytes(), raw)
                    self.assertEqual((output / "validator.stderr").read_bytes(), transcript)
                    self.assertFalse((output / "receipt.json").exists())
                    rejected = json.loads((output / "rejected.json").read_bytes())
                    self.assertEqual(rejected["exitCode"], code)
                    self.assertEqual(rejected["stage"], "validator-exit" if code else "result-review")
                    self.assertIn("status 1" if code else "process-audio-denormals", rejected["reason"])
                    self.assertEqual(rejected["binaries"], {
                        "validator": identity(b"validator"), "module": identity(b"module")})
                    self.assertEqual(rejected["result"], identity(raw))
                    self.assertEqual(rejected["transcript"], identity(transcript))

    def test_rejects_unrelated_plugin_and_duplicate_case(self):
        observation = deepcopy(self.report)
        observation["results"][-1]["test"]["plugin-instance"]["plugin_id"] = "another.plugin"
        with self.assertRaisesRegex(ValueError, "different module"):
            self.summary(observation)
        self.report["results"].append(self.report["results"][0])
        with self.assertRaisesRegex(ValueError, "Duplicate validator"):
            self.summary(self.report)


if __name__ == "__main__":
    unittest.main()
