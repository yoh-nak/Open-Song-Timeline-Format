from copy import deepcopy
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import route_history as log
import route_priorities as priorities


class Ranking(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        context = log.identity()
        cls.records = {name: (name, log.run(name, context)) for name in log.EXPERIMENTS}

    def test_repeated_windows_and_routes(self):
        result = priorities.rank(self.records)
        group, = result["candidateReview"]
        self.assertEqual((group["issue"], group["distinctScores"], group["distinctFirstNotes"]),
                         ("startTick", 2, 6))
        self.assertTrue(group["recurrent"])
        self.assertEqual(len(group["examples"]), 6)
        self.assertTrue(all(x["recoveryRecord"] == "recovery" for x in group["examples"]))
        failure, = result["baselineFailures"]
        self.assertEqual(failure["issue"], "SDK.RESOURCE_LIMIT")
        self.assertEqual(len(failure["examples"]), 2)
        self.assertEqual(failure["distinctFirstNotes"], 0)

    def test_recovery_alone_has_no_open_issue(self):
        result = priorities.rank({"recovery": self.records["recovery"]})
        self.assertEqual(result["candidateReview"], [])

    def test_overlapping_windows_do_not_imply_recurrence(self):
        records = deepcopy(self.records)
        records["regression"][1]["candidate"]["results"].pop()
        group, = priorities.rank(records)["candidateReview"]
        self.assertFalse(group["recurrent"])
        self.assertEqual(group["distinctFirstNotes"], 3)

    def test_blocker_then_breadth_then_note_count(self):
        records = deepcopy(self.records)
        audit = records["regression"][1]["candidate"]
        failure = records["interrupted"][1]["baseline"]["results"][0]["windows"][0]["failures"]
        audit["results"][0]["windows"][0]["failures"] = failure
        for song in audit["results"]:
            findings = song["windows"][0]["findings"]
            extra = deepcopy(findings[0])
            extra["firstDivergence"]["feature"] = "other-reader"
            findings.append(extra)
        single = deepcopy(extra)
        single["firstDivergence"]["feature"] = "one-score"
        findings.append(single)
        queue = priorities.rank(records)["candidateReview"]
        self.assertEqual([g["feature"] for g in queue],
                         ["lite.expand", log.cr.LOCAL[-1].feature, "other-reader", "one-score"])
        self.assertEqual([g["priority"] for g in queue], [1, 2, 3, 4])
        self.assertNotIn("recoveryRecord", queue[2]["examples"][0])


class HistoryScan(unittest.TestCase):
    def test_invalid_duplicate_stale_and_rehashed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            key = log.save("regression", root)["id"]
            item = log.read(key, root)

            def add(record):
                raw = log.encode(record)
                (root / (log.cr.digest(raw) + ".json")).write_bytes(raw)

            add(dict(item, recorded="2026-12-01T00:00:00+00:00"))
            add(dict(item, context={}))
            add(dict(item, report={}))
            (root / "invalid.json").write_bytes(b"{}")
            with patch.object(log, "run", wraps=log.run) as run:
                result = priorities.summarize(root)
                self.assertEqual(run.call_count, 1)
            self.assertEqual(sorted(x["reason"] for x in result["excluded"]),
                             ["duplicate", "not-reproduced", "stale", "unreadable"])
            self.assertEqual(result["candidateReview"][0]["distinctFirstNotes"], 6)
            self.assertEqual(result["missing"], ["control", "interrupted", "recovery"])

    def test_empty_is_incomplete(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = priorities.summarize(Path(tmp))
            self.assertEqual(result["missing"], sorted(log.EXPERIMENTS))
            self.assertFalse(result["candidateReview"])

    def test_context_changed(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(log, "identity", side_effect=[{}, {"x": 1}]):
            with self.assertRaisesRegex(ValueError, "context changed"):
                priorities.summarize(Path(tmp))
