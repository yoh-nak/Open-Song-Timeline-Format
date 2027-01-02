# SPDX-License-Identifier: MIT
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import wave

from fixture import generate
from stereo_selection import measure_stereo_selection
from test_onset_ms_pcm import fixture


class StereoSelection(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.wav = self.root/"take.wav"

    def test_raw_pcm_and_window_invariance(self):
        for rate in (44100, 48000):
            for width in (2, 3):
                raw = fixture(self.wav, rate, width)
                source = hashlib.sha256(self.wav.read_bytes()).hexdigest()
                with patch("onset_ms_pcm._review", side_effect=AssertionError):
                    result = measure_stereo_selection(self.wav, start=53, end=8591,
                                                      frames_per_window=4100, expected_source_id=source)
                self.assertEqual(result["sourceId"], source)
                self.assertEqual(result["requestedFrames"], [53, 8591])
                self.assertEqual(result["processedFrames"], [53, 8591])
                self.assertIsNone(result["pendingFrames"])
                self.assertIsNone(result["mapping"])
                self.assertIsNone(result["sourceTicks"])
                self.assertEqual(json.loads(json.dumps(result, allow_nan=False)), result)
                self.assertEqual([(w["startFrame"], w["frames"]) for w in result["windows"]],
                                 [(53, 4100), (4153, 4100), (8253, 338)])
                whole = measure_stereo_selection(self.wav, start=53, end=8591)
                self.assertEqual(whole["windows"], [])
                self.assertEqual(result["summary"], whole["summary"])
                self.assertNotEqual(result["resultId"], whole["resultId"])
                rows = result["windows"] + [dict(startFrame=53, frames=8538, **result["summary"])]
                for row in rows:
                    a = row["startFrame"]
                    b = a+row["frames"]
                    samples = [int.from_bytes(raw[i:i+width], "little", signed=True)/(1 << (8*width-1))
                               for i in range(2*width*a, 2*width*b, width)]
                    left, right = samples[::2], samples[1::2]
                    mid = [(l+r)/2 for l, r in zip(left, right)]
                    side = [(l-r)/2 for l, r in zip(left, right)]
                    def power(values):
                        return math.fsum(v*v for v in values)/len(values)
                    for name, values in zip(("leftRms", "rightRms", "midRms", "sideRms"),
                                            (left, right, mid, side)):
                        self.assertAlmostEqual(row[name], math.sqrt(power(values)), places=14)
                    cross = math.fsum(l*r for l, r in zip(left, right))/len(left)
                    self.assertAlmostEqual(row["correlation"], cross/math.sqrt(power(left)*power(right)))
                    retained = 2*power(mid)/(power(left)+power(right))
                    self.assertAlmostEqual(row["monoFoldDown"]["retained"], retained)

    def test_empty_one_frame_and_silence(self):
        with wave.open(str(self.wav), "wb") as f:
            f.setparams((2, 2, 48000, 0, "NONE", ""))
            f.writeframes(bytes(4)+bytes.fromhex("004000c0 00400000"))
        self.assertEqual(measure_stereo_selection(self.wav)["processedFrames"], [0, 3])
        empty = measure_stereo_selection(self.wav, start=3, frames_per_window=1)
        self.assertEqual(empty["processedFrames"], [3, 3])
        self.assertIsNone(empty["summary"])
        self.assertEqual(empty["windows"], [])
        rows = measure_stereo_selection(self.wav, frames_per_window=1)["windows"]
        self.assertEqual([r["correlation"] for r in rows], [None, -1, None])
        self.assertEqual([r["monoFoldDown"]["status"] for r in rows], ["silent", "cancelled", "measured"])
        single = measure_stereo_selection(self.wav, start=1, end=2)
        self.assertEqual(single["summary"]["monoFoldDown"]["retained"], 0)

    def test_optional_score_and_tempo_change(self):
        generate(self.root/"guide", 44100)
        score = self.root/"guide"/"guide.ostf"
        core = json.loads(score.read_bytes())
        core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
        score.write_text(json.dumps(core), encoding="utf8")
        for rate in (44100, 48000):
            fixture(self.wav, rate, 3)
            result = measure_stereo_selection(self.wav, start=4701, end=7000, frames_per_window=1000,
                                              score=score, origin=360)
            ticks = result["sourceTicks"]
            self.assertEqual(set(ticks), {"4701", "5701", "6701", "7000"})
            for frame, tick in ticks.items():
                seconds = Fraction(int(frame), rate)
                self.assertEqual(Fraction(*map(int, tick)), 360+480*(seconds+min(seconds, Fraction(1, 8))))
            empty = measure_stereo_selection(self.wav, start=4701, end=4701, score=score, origin=360)
            self.assertEqual(empty["sourceTicks"], {"4701": ticks["4701"]})

    def test_invalid_bounds_and_limits(self):
        fixture(self.wav, 48000, 2)
        with patch("stereo_selection._stereo_sums") as read:
            for options in (dict(start=True), dict(start=-1), dict(start=2, end=1), dict(end=10409),
                            dict(frames_per_window=0), dict(frames_per_window=False), dict(origin=0),
                            dict(score=self.wav), dict(end=4097, frames_per_window=1),
                            dict(expected_source_id="old")):
                with self.assertRaises(ValueError):
                    measure_stereo_selection(self.wav, **options)
            read.assert_not_called()
        result = measure_stereo_selection(self.wav, end=4096, frames_per_window=1)
        self.assertEqual(len(result["windows"]), 4096)
