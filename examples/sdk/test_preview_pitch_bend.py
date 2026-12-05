# SPDX-License-Identifier: MIT
"""Verify timing and rejection in the standalone Score-to-DSP audition."""

import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).with_name("preview-pitch-bend.py")
SCORE = Path(__file__).with_name("pitch-bend-audition.ostf")
MAKE_PROGRAM = runpy.run_path(str(SCRIPT))["make_program"]


class PitchBendAuditionTests(unittest.TestCase):
    def make_program(self, source, bend_range=2):
        return MAKE_PROGRAM(source, track_id="lead", clip_id="bend", bend_range=bend_range)

    def test_bend_endpoints_and_center_on_the_source_clock(self):
        source = SCORE.read_bytes()
        program = self.make_program(source)
        self.assertEqual(program["frames"], 70400)
        self.assertEqual([event["frame"] for event in program["events"]], [12000, 24000, 36000, 52000, 68000])
        self.assertEqual([event["kind"] for event in program["events"]],
                         ["note-on", "note-frequency", "note-frequency", "note-frequency", "note-off"])
        frequencies = [event["frequencyHz"] for event in program["events"][:-1]]
        self.assertEqual(frequencies, [440, 440 * 2 ** (2 / 12), 440 * 2 ** (-2 / 12), 440])
        self.assertEqual(SCORE.read_bytes(), source)

    def test_controls_must_address_the_note_and_fit_the_gate(self):
        for changes in ({"start": 960}, {"targetNoteId": None}, {"type": "controlChange", "controller": 1, "value": 20}):
            with self.subTest(changes=changes):
                score = json.loads(SCORE.read_bytes())
                control = score["tracks"][0]["clips"][0]["midiEvents"][0]
                if changes.get("type") == "controlChange":
                    del control["value14"]
                if "targetNoteId" in changes:
                    del control["targetNoteId"]
                else:
                    control.update(changes)
                with self.assertRaisesRegex(ValueError, "Pitch Bend point targeting the held note"):
                    self.make_program(json.dumps(score).encode())

    def test_range_is_explicit_and_invalid_requests_leave_no_program(self):
        with tempfile.TemporaryDirectory() as temporary:
            program = Path(temporary) / "audition.json"
            for arguments in ([], ["--bend-range", "0"], ["--bend-range", "1000"]):
                with self.subTest(arguments=arguments):
                    result = subprocess.run([sys.executable, SCRIPT, SCORE, program, *arguments],
                                            capture_output=True, timeout=12)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertFalse(program.exists())


if __name__ == "__main__":
    unittest.main()
