"""Exercise the optional DAW transaction audit without launching a DAW."""

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from startup_host_transactions import LOG_FORMAT, LOG_LIMIT, check_host_transactions


class StartupHostTransactionsTests(unittest.TestCase):
    def setUp(self):
        self.report = {"hostBuild": "Test host", "initializeTrace": True, "discoveryCases": True, "cases": []}
        self.log = {"format": LOG_FORMAT, "version": 1, "hostBuild": "Test host", "cases": []}
        for extension in ("ostf", "ostfp"):
            for scenario in ("preview-apply", "discover-and-apply"):
                self.report["cases"].append({"format": extension, "case": scenario, "adapter": {
                    "status": "committed-and-undone", "toolInitializeSha256": "init", "workingSha256": "original",
                    "undoDepth": [0, 1, 0], "previewUndoDepth": 0,
                    "outputFiles": {
                        "request.json": "request", "proposal.json": "proposal", f"preview.{extension}": "preview",
                        f"preview-working.{extension}": "original", f"saved.{extension}": "saved",
                        "reopened.ostf": "score",
                    },
                }})
                self.log["cases"].append({"format": extension, "case": scenario, "initializeSha256": "init", "events": [
                    {"stage": "preview", "requestSha256": "request", "proposalSha256": "proposal",
                     "candidateSha256": "preview", "workingSha256": "original", "undoDepth": 0},
                    {"stage": "save", "projectSha256": "saved", "undoDepth": 1},
                    {"stage": "reopen", "scoreSha256": "score"},
                    {"stage": "undo", "workingSha256": "original", "undoDepth": 0},
                ]})

    def check_log(self, data, expected_digest=None):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "transactions.json"
            path.write_bytes(data)
            return check_host_transactions(path, self.report, expected_digest or sha256(data).hexdigest())

    def test_checks_four_transactions_per_core_and_project_cases(self):
        self.assertEqual(self.check_log(json.dumps(self.log).encode()),
                         {"formatVersion": 1, "casesChecked": 4, "eventsChecked": 16})

    def test_rejects_wrong_case_stage_artifact_or_numeric_type(self):
        changes = (
            ("case", lambda row: row.update(case="different-case")),
            ("stage", lambda row: row["events"].reverse()),
            ("artifact", lambda row: row["events"][2].update(scoreSha256="unexpected")),
            ("type", lambda row: row["events"][1].update(undoDepth=True)),
            ("initialize", lambda row: row.update(initializeSha256="different-init")),
        )
        for name, mutate in changes:
            with self.subTest(name=name):
                altered = deepcopy(self.log)
                mutate(altered["cases"][0])
                with self.assertRaisesRegex(ValueError, "differs from the retained artifacts"):
                    self.check_log(json.dumps(altered).encode())

    def test_rejects_incomplete_coverage_and_extra_or_duplicate_log_content(self):
        data = json.dumps(self.log).encode()
        self.report["discoveryCases"] = False
        with self.assertRaisesRegex(ValueError, "requires Tool discovery"):
            self.check_log(data)
        self.report["discoveryCases"] = True
        with self.assertRaisesRegex(ValueError, "Duplicate member"):
            self.check_log(b'{"version":1,' + data[1:])
        self.log["cases"].append(self.log["cases"][0])
        with self.assertRaisesRegex(ValueError, "missing or extra"):
            self.check_log(json.dumps(self.log).encode())

    def test_bounds_size_and_pins_the_bytes(self):
        with self.assertRaisesRegex(ValueError, "byte limit"):
            self.check_log(b" " * (LOG_LIMIT + 1))
        with self.assertRaisesRegex(ValueError, "changed"):
            self.check_log(json.dumps(self.log).encode(), "stale-digest")


if __name__ == "__main__":
    unittest.main()
