# SPDX-License-Identifier: MIT
from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_ticks import map_review_ticks
from test_onset_ms_pcm import fixture


class ReviewTicks(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        generate(root/"guide", 44100)
        self.score = root/"guide"/"guide.ostf"
        self.wav = root/"take.wav"
        core = json.loads(self.score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        self.score.write_text(json.dumps(core), encoding="utf8")

    def test_fractional_tempo_boundary(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                fixture(self.wav, rate, width)
                doc = review_record(self.wav, 500, 2, start=31, windows=1,
                                    pre_frames=127, post_frames=511)
                saved = deepcopy(doc)
                result = map_review_ticks(self.wav, doc, self.score, origin=360,
                                          expected_id=doc["reviewId"])
                self.assertEqual(doc, saved)
                self.assertEqual(json.loads(json.dumps(result)), result)
                self.assertEqual(result["report"], doc["report"])
                ticks = result["sourceTicks"]
                self.assertEqual(set(map(int, ticks)), {0,31,1952,2079,4127,6175,6686,8223,10271,10408})
                # 120 ticks at 120 BPM and PPQ 480 last exactly 1/8 second.
                for f, pair in ticks.items():
                    seconds = Fraction(int(f), rate)
                    split = Fraction(1, 8)
                    expected = 360 + 960*min(seconds, split) + 480*max(0, seconds-split)
                    self.assertEqual(Fraction(*map(int, pair)), expected)
                self.assertEqual(result["mapping"]["rounding"], "none")

    def test_placement_and_stale_inputs(self):
        fixture(self.wav, 48000, 2)
        doc = review_record(self.wav, 500, 2, start=31, windows=1, post_frames=0, end=6175)
        result = map_review_ticks(self.wav, doc, self.score, origin=0)
        self.assertIsNone(result["report"]["groups"][0]["evidence"][0]["endDecisionFrame"])
        key = result["mappingId"]
        replay = map_review_ticks(self.wav, doc, self.score, origin=0, expected_mapping_id=key)
        self.assertEqual(replay, result)
        fixture(self.wav, 48000, 3)
        with self.assertRaisesRegex(ValueError, "identity"):
            map_review_ticks(self.wav, doc, self.score, origin=0)
        fixture(self.wav, 48000, 2)
        for origin in (True, -1, 3840):
            with self.assertRaises(ValueError):
                map_review_ticks(self.wav, doc, self.score, origin=origin)
        with self.assertRaisesRegex(ValueError, "placement"):
            map_review_ticks(self.wav, doc, self.score, origin=1, expected_mapping_id=key)
        self.score.write_bytes(self.score.read_bytes()+b" ")
        with self.assertRaisesRegex(ValueError, "placement"):
            map_review_ticks(self.wav, doc, self.score, origin=0, expected_mapping_id=key)
        doc["report"]["groups"].clear()
        with self.assertRaisesRegex(ValueError, "record changed"):
            map_review_ticks(self.wav, doc, self.score, origin=0)

    def test_no_complete_window(self):
        fixture(self.wav, 48000, 2)
        doc = review_record(self.wav, 500, 2, start=5999, end=6001, windows=1)
        result = map_review_ticks(self.wav, doc, self.score, origin=360)
        self.assertEqual(result["report"]["pendingFrames"], [5999,6001])
        self.assertEqual(result["report"]["groups"], [])
        self.assertEqual(result["sourceTicks"]["5999"], ["23999","50"])
        self.assertEqual(result["sourceTicks"]["6001"], ["48001","100"])
        boundary = review_record(self.wav, 500, 2, start=6000, end=6001, windows=1)
        exact = map_review_ticks(self.wav, boundary, self.score, origin=360)
        self.assertEqual(exact["sourceTicks"]["6000"], ["480","1"])
