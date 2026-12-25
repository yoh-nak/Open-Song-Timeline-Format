from dataclasses import replace
import unittest
from unittest.mock import patch

import check_route_core as core


class Projection(unittest.TestCase):
    def test_point_vs_gate(self):
        clip = dict(start=100, notes=[dict(start=0, duration=20, pitch=60, id="n")],
                    midiEvents=[dict(start=-1, id="early"), dict(start=10, id="later")])
        self.assertEqual(core.expected(clip, (100, 110)), ([["n", 100, 120, 60, None]], []))
        self.assertEqual(core.expected(clip, (110, 110)), ([], []))
        self.assertEqual(core.expected(clip, (99, 100))[1][0]["startTick"], 99)

    def test_no_inferred_target(self):
        self.assertEqual(core.targets([["n", 0, 10, 60]], [{"id": "p", "pitch": 60}]), [])

    def test_later_message(self):
        rows = [dict(id="a", value=1), dict(id="b", value=2)]
        diff = core.compare_rows(core.MIDI, rows, [rows[0], dict(id="b", value=3)])
        self.assertEqual((diff["index"], diff["id"], diff["issue"]), (1, "b", "value"))


class CrossCheck(unittest.TestCase):
    def test_authored(self):
        report = core.audit()
        self.assertTrue(report["passed"])
        self.assertEqual(report["candidateReview"], [])
        cases = report["core"]["cases"]
        self.assertEqual(len(cases), 9)
        self.assertEqual([sum(c[k] for c in cases) for k in ("messages", "notes", "links")], [13, 7, 2])
        self.assertEqual(report["liteCheckpoints"], 72)

    def test_both_domains(self):
        report = core.audit(True)
        self.assertFalse(report["passed"])
        self.assertTrue(report["synthetic"])
        lite, midi = report["candidateReview"]
        self.assertEqual((lite["feature"], lite["distinctScores"]), (core.cr.LOCAL[-1].feature, 2))
        self.assertEqual((midi["feature"], midi["issue"], midi["distinctScores"]),
                         (core.MIDI, "startTick", 1))
        self.assertEqual([lite["priority"], midi["priority"]], [1, 2])

    def test_refusal_keeps_other_reader(self):
        error = core.cr.sdk.SdkError("SDK.RESOURCE_LIMIT", "private")
        with patch.object(core.cr.sdk, "read_core_note_window", side_effect=error):
            report = core.audit(True)
        self.assertFalse(report["passed"])
        self.assertEqual(report["candidateReview"][0]["feature"], core.NOTES)
        self.assertEqual(report["core"]["cases"][0]["messages"], 5)
        self.assertIsNone(report["core"]["cases"][0]["links"])
        self.assertNotIn("private", str(report))

    def test_wrong_explicit_target(self):
        read = core.cr.sdk.read_core_midi_event_window

        def swapped(*args):
            return [replace(row, target_note_id="wrong") if row.id == "key" else row
                    for row in read(*args)]

        with patch.object(core.cr.sdk, "read_core_midi_event_window", side_effect=swapped):
            result = core.core_audit()
        self.assertFalse(result["passed"])
        failures = [f for case in result["cases"] for f in case["findings"]]
        self.assertEqual([f["feature"] for f in failures], [core.MIDI, core.LINK])
