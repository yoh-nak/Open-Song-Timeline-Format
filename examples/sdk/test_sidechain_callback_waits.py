# SPDX-License-Identifier: MIT
"""Regression checks for independently decoded scheduler wait evidence."""

from pathlib import Path
from runpy import run_path
from unittest import TestCase, main


attribute_waits = run_path(str(Path(__file__).with_name("replay-sidechain-clap-handoff.py")))["attribute_waits"]


class CallbackWaitEvidenceTest(TestCase):
    clock = {
        "clock": "windows-qpc", "frequencyHz": 10_000_000, "processId": 20,
        "readControl": [1, 5, 10], "waitControl": [1, 12, 32],
        "blocks": [[2, 34, 43], [2, 44, 48], [2, 50, 60]],
    }
    capture = {
        "format": "OSTF-SchedulerWaits-1", "clock": "windows-qpc",
        "frequencyHz": 10_000_000, "processId": 20, "capturedQpc": [1, 80],
        "coveredThreads": [1, 2, 3], "lostEvents": 0,
        "waits": [[1, 15, 30], [2, 40, 44], [2, 46, 51], [3, 33, 70]],
    }

    def test_intersection_counts_only_callback_threads_and_spans(self):
        report = attribute_waits(self.clock, self.capture)
        self.assertEqual(report["status"], "wait-observed")
        self.assertEqual(report["waitControlQpcTicks"], 15)
        self.assertEqual(report["callbacksWithWait"], 3)
        self.assertEqual(report["totalWaitQpcTicks"], 6)
        self.assertEqual(report["maximumCallbackWaitQpcTicks"], 3)

    def test_background_thread_does_not_count(self):
        report = attribute_waits(self.clock, {**self.capture, "waits": [[1, 15, 30], [3, 33, 70]]})
        self.assertEqual(report["status"], "none-observed")

    def test_incomplete_and_mismatched_evidence_is_rejected(self):
        cases = [
            {"lostEvents": 1}, {"processId": 21}, {"frequencyHz": 20_000_000},
            {"capturedQpc": [1, 59]}, {"coveredThreads": [1, 3]},
            {"waits": [[2, 40, 44]]}, {"waits": [[1, 15, 30], [2, 40, 44], [2, 43, 50]]},
        ]
        for changes in cases:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                attribute_waits(self.clock, {**self.capture, **changes})


if __name__ == "__main__":
    main()
