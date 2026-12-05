# SPDX-License-Identifier: MIT
"""Check source-clock projection of the two-bar Phrase audition."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class PhraseAuditionTests(unittest.TestCase):
    directory = Path(__file__).resolve().parent
    preview = directory / "preview-generated-phrase.py"

    def test_project_both_pitched_parts_to_48_khz(self):
        completed = subprocess.check_output([sys.executable, self.directory / "offline-phrase-sequence.py"], timeout=12)
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "phrase.ostf"
            source.write_bytes(completed)
            program = Path(directory) / "phrase.json"
            result = subprocess.check_output([sys.executable, self.preview, source, program], timeout=12)
            self.assertEqual(json.loads(result), {"tracks": {"lead": 8, "bass": 6}, "frames": 205714, "eventCount": 28})
            payload = json.loads(program.read_bytes())
            self.assertEqual(payload["sampleRateHz"], 48000)
            self.assertEqual(payload["frames"], 205714)
            events = payload["events"]
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .25],
                             [0, 25714, 51429, 77143, 102857, 128571, 154286, 180000])
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .2],
                             [0, 51429, 77143, 102857, 154286, 180000])
            self.assertEqual(events[-1]["frame"], 205714 - 2400)

    def test_an_empty_score_does_not_write_a_program(self):
        with tempfile.TemporaryDirectory() as directory:
            program = Path(directory) / "phrase.json"
            source = self.directory / "phrase-two-bars.ostf"
            result = subprocess.run([sys.executable, self.preview, source, program], capture_output=True, timeout=12)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"Expected notes on the lead track", result.stderr)
            self.assertFalse(program.exists())

    def test_fixed_three_four_keeps_display_numbers_out_of_the_sample_clock(self):
        completed = subprocess.check_output([
            sys.executable, self.directory / "offline-phrase-sequence.py", self.directory / "phrase-two-bars-waltz.ostf",
        ], timeout=12)
        self.assertEqual(json.loads(completed)["timeline"]["barOrigin"], 1)
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "waltz.ostf"
            source.write_bytes(completed)
            program = Path(directory) / "waltz.json"
            result = subprocess.check_output([sys.executable, self.preview, source, program], timeout=12)
            self.assertEqual(json.loads(result), {"tracks": {"lead": 6, "bass": 4}, "frames": 154286, "eventCount": 20})
            events = json.loads(program.read_bytes())["events"]
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .25],
                             [0, 25714, 51429, 77143, 102857, 128571])
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .2],
                             [0, 51429, 77143, 128571])
            self.assertEqual(events[-1]["frame"], 154286 - 2400)

            cues = Path(directory) / "waltz-cues.json"
            result = subprocess.check_output([sys.executable, self.preview, source, cues, "--drum-cues"], timeout=12)
            self.assertEqual(json.loads(result), {
                "tracks": {"lead": 6, "bass": 4, "drums": 18}, "frames": 154286, "eventCount": 56,
            })
            cue_events = json.loads(cues.read_bytes())["events"]
            self.assertEqual([event for event in cue_events if event["noteId"] <= 10], events)
            for frequency, expected in (
                (55, [0, 51429, 77143, 128571]),
                (180, [25714, 102857]),
                (1600, [0, 12857, 25714, 38571, 51429, 64286, 77143, 90000, 102857, 115714, 128571, 141429]),
            ):
                self.assertEqual([event["frame"] for event in cue_events if event.get("frequencyHz") == frequency],
                                 expected)

            unrecognized = json.loads(completed)
            unrecognized["soundSlots"].append({"id": "ride", "name": "Ride", "role": "ride"})
            unrecognized["drumKits"][0]["soundSlotIds"].append("ride")
            unrecognized["tracks"][2]["clips"][0]["notes"][0]["soundSlotId"] = "ride"
            source.write_text(json.dumps(unrecognized), encoding="utf-8")
            invalid = Path(directory) / "unrecognized.json"
            result = subprocess.run([sys.executable, self.preview, source, invalid, "--drum-cues"],
                                    capture_output=True, timeout=12)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"using bd, sd or hh", result.stderr)
            self.assertFalse(invalid.exists())

    def test_fixed_six_eight_uses_two_dotted_quarter_beats_per_bar(self):
        completed = subprocess.check_output([
            sys.executable, self.directory / "offline-phrase-sequence.py", self.directory / "phrase-two-bars-six-eight.ostf",
        ], timeout=12)
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "six-eight.ostf"
            source.write_bytes(completed)
            program = Path(directory) / "six-eight.json"
            result = subprocess.check_output([sys.executable, self.preview, source, program, "--drum-cues"], timeout=12)
            self.assertEqual(json.loads(result), {
                "tracks": {"lead": 4, "bass": 4, "drums": 16}, "frames": 144000, "eventCount": 48,
            })
            events = json.loads(program.read_bytes())["events"]
            for gain in (.25, .2):
                self.assertEqual([event["frame"] for event in events if event.get("linearGain") == gain],
                                 [0, 36000, 72000, 108000])
            for frequency, expected in ((55, [0, 72000]), (180, [36000, 108000]), (1600, list(range(0, 144000, 12000)))):
                self.assertEqual([event["frame"] for event in events if event.get("frequencyHz") == frequency], expected)

    def test_audition_four_composed_bars(self):
        composition = subprocess.check_output([
            sys.executable, self.directory / "compose-offline.py", "--seed", "4", "--ending", "plagal",
        ], timeout=12)
        with tempfile.TemporaryDirectory() as directory:
            score = Path(directory) / "composed.ostf"
            score.write_bytes(composition)
            program = Path(directory) / "composed.json"
            result = subprocess.check_output([
                sys.executable, self.preview, score, program, "--bars", "4", "--drum-cues",
            ], timeout=12)
            self.assertEqual(json.loads(result), {
                "tracks": {"lead": 12, "bass": 8, "drums": 36}, "frames": 308571, "eventCount": 112,
            })
            events = json.loads(program.read_bytes())["events"]
            lead = [event for event in events if event.get("linearGain") == .25]
            self.assertEqual([event["frame"] for event in lead[::3]], [0, 77143, 154286, 231429])
            invalid = Path(directory) / "invalid.json"
            result = subprocess.run([sys.executable, self.preview, score, invalid, "--bars", "0"],
                                    capture_output=True, timeout=12)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"bar count must be positive", result.stderr)
            self.assertFalse(invalid.exists())

    def test_audition_four_composed_six_eight_bars(self):
        composition = subprocess.check_output([
            sys.executable, self.directory / "compose-offline.py", self.directory / "composition-four-bars-six-eight.ostf",
            "--seed", "4", "--ending", "plagal",
        ], timeout=12)
        with tempfile.TemporaryDirectory() as directory:
            score = Path(directory) / "composed.ostf"
            score.write_bytes(composition)
            program = Path(directory) / "composed.json"
            result = subprocess.check_output([
                sys.executable, self.preview, score, program, "--bars", "4", "--drum-cues",
            ], timeout=12)
            self.assertEqual(json.loads(result), {
                "tracks": {"lead": 8, "bass": 8, "drums": 32}, "frames": 288000, "eventCount": 96,
            })
            events = json.loads(program.read_bytes())["events"]
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .25],
                             list(range(0, 288000, 36000)))
            self.assertEqual([event["frame"] for event in events if event.get("frequencyHz") == 55],
                             [0, 72000, 144000, 216000])


if __name__ == "__main__":
    unittest.main()
