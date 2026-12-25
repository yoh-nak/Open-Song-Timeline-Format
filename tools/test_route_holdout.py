from dataclasses import replace
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import check_route_holdout as hold


class RuleChecks(unittest.TestCase):
    def test_fraction_and_section_origin(self):
        starts = hold.lite_origins((hold.cr.ROOT / hold.LITE).read_bytes())
        self.assertEqual(list(starts.values()), [4880, 4320, 4880, 6000])

    def test_unrepresentable_offset(self):
        score = json.loads((hold.cr.ROOT / hold.LITE).read_bytes())
        score["sections"][1]["notes"][0]["at"] = [1, 7]
        with self.assertRaisesRegex(ValueError, "nonintegral"):
            hold.lite_origins(json.dumps(score).encode())

    def test_whitespace_and_key_order(self):
        self.assertEqual(hold.fingerprint(b'{"a":1,"b":2}'), hold.fingerprint(b'{ "b": 2, "a": 1 }'))


class Trial(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.directory = Path(tmp.name)
        cls.key = hold.history.save(cls.directory)["id"]

    def test_independent_inputs(self):
        result = hold.check(self.key, self.directory)
        self.assertTrue(result["passed"])
        self.assertEqual([len(s["adjusted"]) for s in result["results"]], [3, 2])
        for song in result["results"]:
            self.assertTrue(song["cleanUnchanged"])
            self.assertFalse(song["subtractOneMatches"])

    def test_reuse_rejected(self):
        with patch.object(hold, "LITE", "sdk/fixtures/routes-seven.ostfl"):
            with self.assertRaisesRegex(ValueError, "input reused"):
                hold.check(self.key, self.directory)

    def test_midi_value_corruption_survives_timing_repair(self):
        data = (hold.cr.ROOT / hold.MIDI).read_bytes()
        read = hold.cr.sdk.read_core_midi_event_window

        def broken(*args):
            rows = read(*args)
            rows[0] = replace(rows[0], value14=1)
            return rows

        with patch.object(hold.cr.sdk, "read_core_midi_event_window", side_effect=broken):
            result = hold.evaluate(data, hold.core.MIDI, (-4, 0, 2), hold.MESSAGES)
        self.assertFalse(result["controlMatches"])
        self.assertFalse(result["candidateMatches"])

    def test_signed_pickup(self):
        score = json.loads((hold.cr.ROOT / hold.MIDI).read_bytes())
        event = dict(id="before", type="programChange", start=-120, program=3)
        score["tracks"][0]["clips"][0]["midiEvents"] = [event]
        result = hold.evaluate(json.dumps(score).encode(), hold.core.MIDI, (5,), [dict(event, startTick=120)])
        self.assertTrue(result["candidateMatches"])
