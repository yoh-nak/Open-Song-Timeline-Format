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
JS_SCRIPT = SCRIPT.with_suffix(".mjs")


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

    def test_javascript_and_python_use_the_same_events_and_ties_to_even(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            score = json.loads(SCORE.read_bytes())
            score["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 160}]
            score["tracks"][0]["clips"][0]["midiEvents"][0]["start"] = 243
            tied_source = root / "half-frame.ostf"
            tied_source.write_text(json.dumps(score), encoding="utf-8")
            for index, source in enumerate((SCORE, tied_source)):
                output = root / f"js-{index}.json"
                subprocess.run(["node", JS_SCRIPT, source, output, "--bend-range", "2"],
                               check=True, capture_output=True, timeout=12)
                js = json.loads(output.read_bytes())
                self.assertEqual(js, self.make_program(source.read_bytes()))
                if source == tied_source:
                    self.assertEqual(js["events"][1]["frame"], 18112)

    def test_both_sdks_audition_fractional_tempo(self):
        score = json.loads(SCORE.read_bytes())
        score["timeline"]["tempoChanges"][0]["bpm"] = 120.5
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "fractional-tempo.ostf"
            output = root / "program.json"
            source.write_text(json.dumps(score), encoding="utf-8")
            subprocess.run(["node", JS_SCRIPT, source, output, "--bend-range", "2"],
                           check=True, capture_output=True, timeout=12)
            program = json.loads(output.read_bytes())
            self.assertEqual(program, self.make_program(source.read_bytes()))
            self.assertEqual(program["events"][1]["frame"], 23900)


if __name__ == "__main__":
    unittest.main()
