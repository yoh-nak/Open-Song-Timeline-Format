"""Exercise the MusicXML tempo preview's reuse, insertion and conflict cases."""

import hashlib
import json
import unittest
from fractions import Fraction
from pathlib import Path

from ostf_sdk import SdkError, inspect_native_core_candidate

from plan_initial_tempo import CORE_LIMIT, plan_initial_tempo
from read_initial_tempo import TempoError


DIRECTORY = Path(__file__).parent
SCORE = (DIRECTORY / "tempo-placement.ostf").read_bytes()
XML = (DIRECTORY / "two-endings.musicxml").read_bytes().replace(b'tempo="135"', b'tempo="108.125"', 1)
MEASURE = "opening-measure"
MARK_ID = "imported-tempo"


def preview(core):
    return plan_initial_tempo(XML, json.dumps(core).encode(), measure_id=MEASURE, mark_id=MARK_ID)


class TempoPlanTest(unittest.TestCase):
    def test_playback_range_including_later_events(self):
        core = json.loads(SCORE)
        core["timeline"]["tempoChanges"] = [{"at": 480, "bpm": 1000}]
        score = json.dumps(core).encode()
        upper = XML.replace(b'tempo="108.125"', b'tempo="1000"')
        self.assertEqual(plan_initial_tempo(upper, score, measure_id=MEASURE)["playback"]["bpmDecimal"], "1000")
        with self.assertRaises(TempoError) as failure:
            plan_initial_tempo(upper.replace(b'tempo="1000"', b'tempo="1001"'), score, measure_id=MEASURE)
        self.assertEqual(failure.exception.code, "tempo-out-of-range")
        for event in [{"at": 480}] + [{"at": 480, "bpm": b} for b in (0, -1, 1001, True, "120", None)]:
            with self.subTest(event=event), self.assertRaises(TempoError) as failure:
                core["timeline"]["tempoChanges"] = [{"at": 0, "bpm": 108.125}, event]
                preview(core)
            self.assertEqual(failure.exception.code, "invalid-tempo-map")

    def test_same_values_are_reused_with_exact_hashes(self):
        plan = plan_initial_tempo(XML, SCORE, measure_id=MEASURE)
        self.assertEqual(plan["baseSha256"], hashlib.sha256(SCORE).hexdigest())
        self.assertEqual(plan["sourceSha256"], hashlib.sha256(XML).hexdigest())
        self.assertEqual(plan["playback"], {"action": "reuse", "at": 0, "bpmDecimal": "108.125"})
        self.assertEqual(plan["notation"]["action"], "reuse")
        self.assertEqual(plan["notation"]["markId"], "opening-tempo")
        self.assertEqual(plan["diagnostics"], [])

    def test_preview_locates_shared_direction_elements_left_in_source(self):
        xml = XML.replace(b"</metronome>",
                          b"</metronome><words>Allegro</words></direction-type>"
                          b"<direction-type><dynamics><f/></dynamics>", 1)
        self.assertNotEqual(xml, XML)
        plan = plan_initial_tempo(xml, SCORE, measure_id=MEASURE)
        self.assertEqual(plan["sourceSha256"], hashlib.sha256(xml).hexdigest())
        self.assertEqual((plan["playback"]["action"], plan["notation"]["action"]), ("reuse", "reuse"))
        self.assertEqual(plan["diagnostics"], [
            {
                "code": "direction-element-not-imported",
                "severity": "info",
                "sourceLocation": {"partId": "P1", "measure": "1", "measureChild": 3,
                                   "directionChild": 1, "typeChild": 2, "element": "words"},
            },
            {
                "code": "direction-element-not-imported",
                "severity": "info",
                "sourceLocation": {"partId": "P1", "measure": "1", "measureChild": 3,
                                   "directionChild": 2, "typeChild": 1, "element": "dynamics"},
            },
        ])

    def test_insert_actions_make_a_valid_score_and_preserve_later_tempos(self):
        core = json.loads(SCORE)
        later = {"at": 480, "bpm": 110}
        core["timeline"]["tempoChanges"] = [later]
        core["notation"]["marks"] = []
        plan = preview(core)
        playback = plan["playback"]
        notation = plan["notation"]
        self.assertEqual((playback["action"], notation["action"]), ("insert", "insert"))
        self.assertEqual(core["timeline"]["tempoChanges"], [later])
        self.assertEqual(core["notation"]["marks"], [])
        self.assertEqual(Fraction(playback["bpmDecimal"]), Fraction(865, 8))
        core["timeline"]["tempoChanges"].insert(0, {"at": playback["at"], "bpm": float(playback["bpmDecimal"])})
        mark = {key: notation[key] for key in ("kind", "code", "anchor")}
        tempo = {key: notation["tempo"][key] for key in ("beatType", "dots")}
        core["notation"]["marks"].append({
            **mark, "id": notation["markId"],
            "tempo": {**tempo, "perMinute": int(notation["tempo"]["perMinuteDecimal"])},
        })
        candidate = json.dumps(core).encode()
        inspect_native_core_candidate(candidate, CORE_LIMIT)
        self.assertEqual(plan_initial_tempo(XML, candidate, measure_id=MEASURE)["notation"]["action"], "reuse")
        self.assertEqual(core["timeline"]["tempoChanges"][1], later)

    def test_missing_or_ambiguous_destination_fails(self):
        for measure_id in (None, "1", "missing"):
            with self.subTest(measure_id=measure_id), self.assertRaisesRegex(TempoError, "measure ID"):
                plan_initial_tempo(XML, SCORE, measure_id=measure_id)
        core = json.loads(SCORE)
        core["notation"]["measures"][0]["order"] = 1
        with self.assertRaisesRegex(TempoError, "measure ID"):
            preview(core)

    def test_exact_bpm_comparison_detects_a_sub_float_difference(self):
        current = SCORE.replace(b'"bpm": 108.125', b'"bpm": 108.12500000000000001')
        with self.assertRaises(TempoError) as failure:
            plan_initial_tempo(XML, current, measure_id=MEASURE)
        self.assertEqual(failure.exception.code, "playback-conflict")

    def test_equivalent_numeric_tokens_reuse_existing_values(self):
        current = SCORE.replace(b'"at": 0, "bpm": 108.125', b'"at": 0.0, "bpm": 1.08125e2')
        current = current.replace(b'"dots": 1', b'"dots": 1e0')
        plan = plan_initial_tempo(XML, current, measure_id=MEASURE)
        self.assertEqual(plan["playback"]["action"], "reuse")
        self.assertEqual(plan["notation"]["action"], "reuse")

    def test_duplicate_origin_and_different_notation_fail(self):
        core = json.loads(SCORE)
        core["timeline"]["tempoChanges"] *= 2
        with self.assertRaisesRegex(TempoError, "multiple tempo"):
            preview(core)
        core = json.loads(SCORE)
        core["notation"]["marks"][0]["tempo"]["beatType"] = "half"
        with self.assertRaises(TempoError) as failure:
            preview(core)
        self.assertEqual(failure.exception.code, "notation-conflict")

    def test_an_event_anchored_tempo_at_the_opening_is_not_duplicated(self):
        core = json.loads(SCORE)
        notation = core["notation"]
        notation["events"].append({
            "id": "written-note", "partId": "written-flute", "staffId": "flute-staff", "voiceId": "flute-voice",
            "measureId": MEASURE, "offsetQuarter": {"numerator": 0, "denominator": 1},
            "durationQuarter": {"numerator": 1, "denominator": 1},
        })
        notation["marks"][0]["anchor"] = {"eventId": "written-note", "edge": "start"}
        with self.assertRaises(TempoError) as failure:
            preview(core)
        self.assertEqual(failure.exception.code, "notation-conflict")

    def test_unknown_and_occupied_mark_ids(self):
        core = json.loads(SCORE)
        core["notation"]["marks"] = []
        score = json.dumps(core).encode()
        for mark_id, code in [(None, "mark-id"), ("flute-staff", "mark-id-conflict")]:
            with self.subTest(mark_id=mark_id), self.assertRaises(TempoError) as failure:
                plan_initial_tempo(XML, score, measure_id=MEASURE, mark_id=mark_id)
            self.assertEqual(failure.exception.code, code)

    def test_no_printed_mark_needs_no_notation_binding(self):
        start, remaining = XML.split(b"<metronome>", 1)
        xml = start + b"<words>Allegro</words>" + remaining.split(b"</metronome>", 1)[1]
        core = json.loads(SCORE)
        del core["notation"]
        self.assertEqual(plan_initial_tempo(xml, json.dumps(core).encode())["notation"], {"action": "none"})

    def test_invalid_core_is_refused(self):
        with self.assertRaises(SdkError):
            plan_initial_tempo(XML, b'{"timeline":{},"timeline":{}}')


if __name__ == "__main__":
    unittest.main()
