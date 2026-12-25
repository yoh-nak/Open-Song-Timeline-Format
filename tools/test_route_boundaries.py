from copy import deepcopy
import unittest
from unittest.mock import patch

import check_route_boundaries as guard


class Guard(unittest.TestCase):
    def test_sustained_and_empty(self):
        notes = guard.hold.NOTES
        self.assertEqual(guard.select(notes, 5360, 5760, True), [notes[2]])
        self.assertEqual(guard.select(notes, 4880, 4880, True), [])
        with self.assertRaises(ValueError):
            guard.select(notes, 4881, 4880, True)

    def test_exchange_same_count(self):
        points = guard.hold.MESSAGES
        result = guard.check_window(points, [points[1]], [points[0]], 480, 720, False)
        self.assertEqual(result["before"]["missing"], ["bend-up"])
        self.assertEqual(result["before"]["extra"], ["bend-down"])
        self.assertTrue(result["eligible"])
        self.assertFalse(any(result["after"].values()))

    def test_reject_changed_duplicate_unknown_and_reordered(self):
        points = guard.hold.MESSAGES
        for observed, field in [
            ([dict(points[0], value14=2)], "changed"),
            ([dict(points[0], targetNoteId="other")], "changed"),
            ([points[0], points[0]], "duplicates"),
            ([dict(points[0], id="unknown")], "extra"),
            (points[::-1], "reordered"),
        ]:
            with self.subTest(field=field):
                result = guard.check_window(points, observed, points, 0, 1200, False)
                self.assertTrue(result["before"][field])
                self.assertFalse(result["eligible"])
                self.assertIsNone(result["after"])

    def test_changed_gate_is_not_replaced(self):
        notes = guard.hold.NOTES
        copy = deepcopy(notes)
        copy[0][3] -= 1
        self.assertFalse(guard.check_window(notes, copy, notes, 0, 7200, True)["eligible"])
        self.assertEqual(copy[0][3], 5359)

    def test_missing_source_cannot_restore(self):
        points = guard.hold.MESSAGES
        result = guard.check_window(points[1:], [], points, 0, 1200, False)
        self.assertFalse(result["eligible"])
        self.assertEqual(result["after"]["missing"], ["bend-up"])

    def test_candidate_regression(self):
        points = guard.hold.MESSAGES
        with patch.object(guard, "select", return_value=[dict(points[0], value14=0)]):
            result = guard.check_window(points, [], points[:1], 480, 720, False)
        self.assertFalse(result["eligible"])
        self.assertEqual(result["after"]["changed"], ["bend-up"])


class BoundaryAudit(unittest.TestCase):
    def test_control_and_candidate(self):
        for gates in (True, False):
            result = guard.experiment(gates)
            self.assertTrue(result["passed"])
            self.assertEqual(len(result["windows"]), 8)
            self.assertGreater(result["missing"], 0)
            self.assertGreater(result["extra"], 0)
            self.assertLess(result["affected"], 8)

    def test_no_partial_or_stale_evidence(self):
        for prior in (dict(passed=False), dict(passed=True, results=[])):
            with patch.object(guard.hold, "check", return_value=prior):
                with self.assertRaises(ValueError):
                    guard.audit("test")
