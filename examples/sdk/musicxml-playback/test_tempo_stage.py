"""Check freshness, exact JSON preservation and reopening of staged tempo imports."""

import hashlib
import json
import unittest
from fractions import Fraction

from ostf_sdk import read_core_note_window

from plan_initial_tempo import plan_initial_tempo
from read_initial_tempo import TempoError
from stage_initial_tempo import stage_initial_tempo
from test_tempo_plan import MARK_ID, MEASURE, SCORE, XML


def stage(xml, score, *, preview_xml=None, preview_score=None):
    return stage_initial_tempo(
        xml, score, measure_id=MEASURE, mark_id=MARK_ID,
        expected_source_sha256=hashlib.sha256(xml if preview_xml is None else preview_xml).hexdigest(),
        expected_base_sha256=hashlib.sha256(score if preview_score is None else preview_score).hexdigest(),
    )


class TempoStageTest(unittest.TestCase):
    def test_two_insertions_preserve_every_other_byte(self):
        tempo_items = b'[\r\n      { "at": 480, "bpm": 123.2500 } ]'
        before = SCORE.replace(b'[{ "at": 0, "bpm": 108.125 }]', tempo_items)
        start, tail = before.split(b'"marks": [', 1)
        mark, end = tail.rsplit(b']', 1)
        self.assertIn(b'"id": "opening-tempo"', mark)
        # Keep one unrelated later mark and an unknown extension with its original decimal spelling.
        later_mark = mark.replace(b'"opening-tempo"', b'"later-tempo"')
        later_mark = later_mark.replace(b'"numerator": 0', b'"numerator": 1')
        before = start + b'"marks": [' + later_mark + b']' + end
        before = before.replace(b'"ppq": 480', b'"ppq": 480, "extensions":{"test:keep":{"gain":0.12500000000000001}}')
        before = b" \r\n" + before.replace(b'"tempoChanges"', b'"tempo\\u0043hanges"') + b"\r\n"
        candidate = stage(XML, before)
        inserted_mark = (b'{"kind":"tempo","code":"ostf:metronome","anchor":{"measureId":"opening-measure",'
                         b'"offsetQuarter":{"numerator":0,"denominator":1}},"id":"imported-tempo",'
                         b'"tempo":{"beatType":"quarter","dots":1,"perMinute":90}},')
        self.assertIn(inserted_mark, candidate)
        trimmed = candidate.replace(inserted_mark, b"", 1).replace(b'{"at":0,"bpm":108.125},', b"", 1)
        self.assertEqual(trimmed, before)
        self.assertEqual([note.id for note in read_core_note_window(candidate, 0, 960, 65536, 2000)], ["first-note"])
        self.assertEqual(stage(XML, candidate), candidate)

    def test_omitted_or_empty_marks_and_tempo_list(self):
        for marks in (None, []):
            core = json.loads(SCORE)
            core["timeline"]["tempoChanges"] = []
            if marks is None:
                del core["notation"]["marks"]
            else:
                core["notation"]["marks"] = marks
            with self.subTest(marks=marks):
                candidate = stage(XML, json.dumps(core).encode())
                reopened = plan_initial_tempo(XML, candidate, measure_id=MEASURE)
                self.assertEqual(reopened["playback"]["action"], "reuse")
                self.assertEqual(reopened["notation"]["markId"], MARK_ID)

    def test_exact_decimal_numbers_survive_staging(self):
        xml = XML.replace(b"108.125", b"108.12500000000000001").replace(b">90</per-minute>", b">90.12500000000000001</per-minute>")
        core = json.loads(SCORE)
        core["timeline"]["tempoChanges"] = []
        core["notation"]["marks"] = []
        candidate = json.loads(stage(xml, json.dumps(core).encode()), parse_float=Fraction)
        self.assertEqual(candidate["timeline"]["tempoChanges"][0]["bpm"], Fraction("108.12500000000000001"))
        self.assertEqual(candidate["notation"]["marks"][0]["tempo"]["perMinute"], Fraction("90.12500000000000001"))

    def test_present_values_keep_the_complete_original(self):
        original = SCORE.replace(b"108.125", b"1.08125e2") + b" \r\n"
        self.assertEqual(stage(XML, original), original)

    def test_only_the_missing_side_is_inserted(self):
        core = json.loads(SCORE)
        core["timeline"]["tempoChanges"] = []
        before = json.dumps(core).encode()
        self.assertEqual(stage(XML, before).replace(b'{"at":0,"bpm":108.125}', b"", 1), before)

        core = json.loads(SCORE)
        core["notation"]["marks"] = []
        candidate = json.loads(stage(XML, json.dumps(core).encode()))
        self.assertEqual(candidate["timeline"], core["timeline"])
        self.assertEqual(candidate["notation"]["marks"][0]["id"], MARK_ID)

    def test_source_and_base_changes_are_rejected_even_when_only_whitespace_changes(self):
        for changed, code in [
            ({"xml": XML + b" ", "score": SCORE}, "source-changed"),
            ({"xml": XML, "score": SCORE + b" "}, "base-changed"),
        ]:
            with self.subTest(code=code), self.assertRaises(TempoError) as failure:
                stage(**changed, preview_xml=XML, preview_score=SCORE)
            self.assertEqual(failure.exception.code, code)

    def test_notation_conflict_does_not_stage_a_playback_only_result(self):
        core = json.loads(SCORE)
        core["timeline"]["tempoChanges"] = []
        core["notation"]["marks"][0]["tempo"]["beatType"] = "half"
        with self.assertRaises(TempoError) as failure:
            stage(XML, json.dumps(core).encode())
        self.assertEqual(failure.exception.code, "notation-conflict")


if __name__ == "__main__":
    unittest.main()
