from copy import deepcopy
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import route_cross_history as log


class PairedHistory(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(tmp.name)
        cls.key = log.save(cls.root)["id"]
        cls.record = log.read(cls.key, cls.root)

    def test_round_trip(self):
        self.assertTrue(any(x["id"] == self.key and x["contextMatches"] for x in log.listing(self.root)))
        report = log.replay(self.key, self.root)
        self.assertTrue(report["reproduced"] and report["synthetic"] and report["reviewOnly"])
        notes, midi = report["proposals"]
        self.assertEqual((notes["priority"], midi["priority"]), (1, 2))
        self.assertEqual(len(notes["regressionTargets"]), 6)
        self.assertEqual(len(midi["regressionTargets"]), 5)
        self.assertEqual(midi["regressionTargets"][0]["eventId"], "expr.soft")
        for proposal in (notes, midi):
            for target in proposal["regressionTargets"]:
                self.assertEqual(target["observedTick"] - target["expectedTick"], 1)

    def test_stale_core_and_oracle(self):
        for path in ("tools/check_route_core.py", "sdk/fixtures/core-midi-event-window.json",
                     "examples/sdk/score-expression/hold-the-d.ostf"):
            changed = deepcopy(self.record["context"])
            del changed["files"][path]
            with patch.object(log, "identity", return_value=changed), patch.object(log, "measure") as measure:
                with self.assertRaisesRegex(ValueError, "stale"):
                    log.replay(self.key, self.root)
                measure.assert_not_called()

    def test_rehashed_report(self):
        item = deepcopy(self.record)
        item["reports"]["injected"]["core"]["cases"][0]["messages"] += 1
        data = log.history.encode(item)
        key = log.cr.digest(data)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / f"{key}.json").write_bytes(data)
            with self.assertRaisesRegex(ValueError, "not reproduced"):
                log.replay(key, root)

    def test_invalid_id_and_corruption(self):
        with self.assertRaisesRegex(ValueError, "invalid record ID"):
            log.read("../bad", self.root)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / f"{self.key}.json").write_bytes(b"{}")
            with self.assertRaisesRegex(ValueError, "integrity"):
                log.replay(self.key, root)

    def test_stops_on_failed_control(self):
        pair = deepcopy(self.record["reports"])
        pair["control"]["passed"] = False
        self.assertEqual(log.proposals(pair), [])

    def test_missing_evidence(self):
        pair = deepcopy(self.record["reports"])
        pair["injected"]["liteCheckpoints"] -= 1
        self.assertEqual(log.proposals(pair), [])
        pair = deepcopy(self.record["reports"])
        pair["injected"]["core"]["cases"][0]["links"] = None
        self.assertEqual(log.proposals(pair), [])

    def test_unrelated_difference(self):
        pair = deepcopy(self.record["reports"])
        pair["injected"]["candidateReview"][1]["issue"] = "pitch"
        self.assertEqual(log.proposals(pair), [])
