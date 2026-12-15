# SPDX-License-Identifier: MIT
"""Regression tests for the bounded Visit-based Tuning schedule."""

from importlib import import_module
import json
from pathlib import Path
import unittest

from ostf_sdk import SdkError

planner = import_module("prepare-vst3-score-tuning")
SOURCE = Path(__file__).with_name("stacked-tuning-repeat.ostf").read_bytes()


class VisitTuningTest(unittest.TestCase):
    def prepare(self, source=SOURCE):
        return planner.prepare_visits(source, "lead", "stacked", 6, "repeat")[1]["events"]

    def test_repeated_source_events_have_distinct_native_ids_and_resolved_frames(self):
        events = self.prepare()
        self.assertEqual([(e["visitId"], e["sourceNoteId"], e["noteId"], e["frame"])
                          for e in events if e["kind"] == "note-on"],
                         [("first-pass", "first-a", 1, 0), ("first-pass", "second-a", 2, 2400),
                          ("second-pass", "first-a", 3, 6600), ("second-pass", "second-a", 4, 9000)])
        self.assertEqual([(e["noteId"], e["sourceTick"], e["performanceTick"], e["frame"])
                          for e in events if e["kind"] == "tuning"],
                         [(1, 720, 720, 3600), (1, 840, 840, 4200), (1, 920, 920, 4520),
                          (3, 720, 2160, 10200), (3, 840, 2280, 10800), (3, 920, 2360, 11120)])

    def test_round_only_after_adding_the_visit_offset(self):
        core = json.loads(SOURCE)
        core["ppq"] = 4802
        events = self.prepare(json.dumps(core).encode())
        second = [e["frame"] for e in events if e["visitId"] == "second-pass" and e["kind"] == "tuning"]
        self.assertEqual(second, [10196, 10796, 11115])

    def test_refuse_truncated_and_unresolved_visits(self):
        core = json.loads(SOURCE)
        core["performancePlans"][0]["visits"][0]["sourceRange"]["duration"] = 900
        with self.assertRaises(planner.ProjectionRefused) as error:
            self.prepare(json.dumps(core).encode())
        self.assertEqual(error.exception.diagnostic["code"], "REFERENCE.TUNING_VISIT_GATE")
        core["performancePlans"][0]["mode"] = "adaptive"
        with self.assertRaises((planner.ProjectionRefused, SdkError)):
            self.prepare(json.dumps(core).encode())


if __name__ == "__main__":
    unittest.main()
