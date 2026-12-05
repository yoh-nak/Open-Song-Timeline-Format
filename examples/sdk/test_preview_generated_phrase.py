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


if __name__ == "__main__":
    unittest.main()
