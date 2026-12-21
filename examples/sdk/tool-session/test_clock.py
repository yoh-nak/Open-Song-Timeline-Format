# SPDX-License-Identifier: MIT
"""Check preview timing independently of the native instrument process."""
import json
import unittest
from dataclasses import replace

from ostf_sdk import SdkError
from consumer import ORIGINAL, TRACK
from instrument import scheduled_events


class Clock(unittest.TestCase):
    def setUp(self):
        self.score = json.loads(ORIGINAL)
        self.scope = replace(TRACK, start=240, end=720)
        self.notes = [dict(start=i * 240, duration=240, pitch=64, velocity=90) for i in range(2)]

    def events(self, rate=48000):
        return scheduled_events(json.dumps(self.score).encode(), self.scope, self.notes, rate)

    def test_exact_origin(self):
        self.score["timeline"]["tempoChanges"] = [
            dict(at=t, bpm=b) for t, b in [(0, 123.5), (240, 120), (360, 60), (480, 90), (600, 120)]]
        self.assertEqual(self.events(44100), [(0, 1, 64, 90), (16538, 1, 64, 0),
                                             (16538, 2, 64, 90), (29400, 2, 64, 0)])
        self.score["ppq"] = 960
        self.assertEqual([e[0] for e in self.events()], [0, 9000, 9000, 16000])

    def test_decimal_and_half_even(self):
        self.score["timeline"]["tempoChanges"] = [dict(at=0, bpm=112.5)]
        self.assertEqual([e[0] for e in self.events()], [0, 12800, 12800, 25600])
        self.score["timeline"]["tempoChanges"] = [dict(at=0, bpm=96)]
        self.notes = [dict(start=1, duration=2, pitch=61, velocity=1)]
        self.assertEqual([e[0] for e in self.events()], [62, 188])

    def test_invalid_map(self):
        for points in ([], [(1, 120)], [(0, 120), (0, 60)], [(0, 120), (480, 0)]):
            self.score["timeline"]["tempoChanges"] = [dict(at=t, bpm=b) for t, b in points]
            with self.subTest(points=points), self.assertRaises(SdkError):
                self.events()

    def test_gate_outside_selection(self):
        self.notes[-1]["duration"] += 1
        with self.assertRaisesRegex(ValueError, "outside selection"):
            self.events()


if __name__ == "__main__":
    unittest.main()
