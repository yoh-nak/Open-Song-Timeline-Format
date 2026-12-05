# SPDX-License-Identifier: MIT
"""Check exact tempo projection in the Harmony audition example."""

import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class AuditionClockTests(unittest.TestCase):
    command = [sys.executable, Path(__file__).with_name("preview-generated-harmony.py")]

    def test_constant_and_mid_bar_tempo(self):
        with tempfile.TemporaryDirectory() as directory:
            for name, arguments, starts, frames in (
                ("constant", [], [0, 96000, 192000, 288000], 384000),
                ("change", ["--tempo-change", "5760", "90"], [0, 96000, 208000, 336000], 464000),
                ("waltz", ["--waltz"], [0, 72000, 144000, 216000], 288000),
                ("waltz-change", ["--waltz", "--tempo-change", "4320", "90"],
                 [0, 72000, 156000, 252000], 348000),
            ):
                with self.subTest(name=name):
                    output = Path(directory) / (name + ".json")
                    result = subprocess.run([*self.command, output, *arguments], capture_output=True, check=True)
                    self.assertEqual(json.loads(result.stdout),
                                     {"chords": ["C", "F", "G", "C"], "frames": frames, "eventCount": 24})
                    program = json.loads(output.read_bytes())
                    self.assertEqual(program["frames"], frames)
                    self.assertEqual([row["frame"] for row in program["events"] if row["kind"] == "note-on"],
                                     [frame for frame in starts for _ in range(3)])
                    self.assertEqual([row["frame"] for row in program["events"] if row["kind"] == "note-off"],
                                     [frame - 2400 for frame in [*starts[1:], frames] for _ in range(3)])

    def test_plagal_endings_preserve_major_and_minor_chord_pitches(self):
        with tempfile.TemporaryDirectory() as directory:
            for mode, labels, final_pitches in (
                ("major", ["C", "Am", "F", "C"], [65, 69, 72, 60, 64, 67]),
                ("minor", ["Am", "F", "Dm", "Am"], [62, 65, 69, 69, 72, 76]),
            ):
                with self.subTest(mode=mode):
                    output = Path(directory) / (mode + ".json")
                    result = subprocess.run(
                        [*self.command, output, "--mode", mode, "--ending", "plagal"],
                        capture_output=True, check=True,
                    )
                    self.assertEqual(json.loads(result.stdout),
                                     {"chords": labels, "frames": 384000, "eventCount": 24})
                    program = json.loads(output.read_bytes())
                    final_notes = [event for event in program["events"]
                                   if event["kind"] == "note-on" and event["frame"] >= 192000]
                    self.assertEqual([event["frame"] for event in final_notes], [192000] * 3 + [288000] * 3)
                    self.assertEqual([round(69 + 12 * math.log2(event["frequencyHz"] / 440)) for event in final_notes],
                                     final_pitches)

    def test_fractional_boundary_refuses_to_publish(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "no-preview.json"
            result = subprocess.run([*self.command, output, "--tempo-change", "5761", "123"], capture_output=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"requires chord boundaries on whole sample frames", result.stderr)
            self.assertFalse(output.exists())

    def test_equal_bar_lengths_have_distinct_click_groups(self):
        with tempfile.TemporaryDirectory() as directory:
            for flag, offsets in (("--waltz", (0, 24000, 48000)), ("--six-eight", (0, 36000))):
                with self.subTest(meter=flag):
                    output = Path(directory) / f"{flag[2:]}.json"
                    result = subprocess.run([*self.command, output, flag, "--meter-clicks"],
                                            capture_output=True, check=True)
                    self.assertEqual(json.loads(result.stdout),
                                     {"chords": ["C", "F", "G", "C"], "frames": 288000,
                                      "eventCount": 24 + 8 * len(offsets)})
                    onsets = [row for row in json.loads(output.read_bytes())["events"] if row["kind"] == "note-on"]
                    click_onsets = [row for row in onsets if row["noteId"] > 12]
                    self.assertEqual([row["frame"] for row in click_onsets],
                                     [bar + offset for bar in range(0, 288000, 72000) for offset in offsets])
                    self.assertEqual([row["linearGain"] for row in click_onsets],
                                     ([.15] + [.08] * (len(offsets) - 1)) * 4)
                    self.assertEqual([row["frame"] for row in onsets if row["noteId"] <= 12],
                                     [bar for bar in range(0, 288000, 72000) for _ in range(3)])

    def test_waltz_rejects_a_tempo_change_after_its_final_bar(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "no-preview.json"
            result = subprocess.run([*self.command, output, "--waltz", "--tempo-change", "11520", "120"],
                                    capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn(b"inside the four-bar fixture", result.stderr)
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
