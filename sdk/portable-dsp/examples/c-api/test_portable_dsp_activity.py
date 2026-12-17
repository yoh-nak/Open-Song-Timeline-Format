# SPDX-License-Identifier: MIT
from itertools import chain, repeat
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from drive_demo import write
from portable_dsp_activity import analyze_activity_wav
from portable_dsp_lyrics import lyric_candidates_wav
from transient_demo import drums


class ActivityTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.wav = Path(folder.name) / "sample.wav"

    def test_eight_attacks_against_known_grid(self):
        write(self.wav, chain(repeat(0, 4800), drums()))
        expected = [4800 + 24000 * i for i in range(8)]
        before = self.wav.read_bytes()
        result = analyze_activity_wav(self.wav, gap_ms=100)
        self.assertEqual([item["startFrame"] for item in result["attacks"]], expected)
        self.assertEqual([item["startFrame"] for item in result["regions"]], expected)
        self.assertIsNone(result["attacks"][0]["riseDb"])
        cli = Path(__file__).with_name("portable_dsp_activity.py")
        self.assertEqual(json.loads(subprocess.check_output(
            [sys.executable, str(cli), str(self.wav), "--gap-ms", "100"])), result)
        self.assertEqual(before, self.wav.read_bytes())

    def test_rise_inside_continuous_region_with_offset(self):
        right = [0.0] * 17 + [0.0625] * 640 + [-0.25] * 640
        write(self.wav, (x for v in right for x in (0.125, v)), rate=16000, channels=2)
        report = analyze_activity_wav(self.wav, channel=1, start_frame=17, frame_count=1280)
        self.assertEqual(report["regions"], [dict(startFrame=17, endFrameExclusive=1297)])
        self.assertEqual(len(report["attacks"]), 1)
        hit = report["attacks"][0]
        self.assertEqual((hit["startFrame"], hit["peakFrame"], hit["endFrameExclusive"]), (657, 657, 737))
        self.assertAlmostEqual(hit["riseDb"], 20 * math.log10(4))
        self.assertEqual(analyze_activity_wav(self.wav)["attacks"], [])

    def test_release_and_click_filter_share_lyric_boundaries(self):
        write(self.wav, [0]*640 + [-1] + [0]*959 + [0.125]*480 + [0.03125]*320 + [0]*320, rate=16000)
        options = dict(threshold=0.0625, release=0.02, gap_ms=30, min_active_ms=20)
        result = analyze_activity_wav(self.wav, **options)
        self.assertEqual(result["regions"], [dict(startFrame=1600, endFrameExclusive=2400)])
        self.assertEqual([x["peakFrame"] for x in result["attacks"]], [640, 1600])
        self.assertEqual(result["attacks"][0]["peak"], 1)
        lyrics = lyric_candidates_wav(self.wav, layer_id="lead", language="ja-JP", lines=["空"], **options)
        self.assertEqual(lyrics["engine"], "rms-regions-v2")
        self.assertEqual(lyrics["pcmSha256"], result["pcmSha256"])
        self.assertEqual(lyrics["lines"][0]["endFrameExclusive"], 2400)
        self.assertEqual(lyrics["lines"][0]["startFrame"], 1600)

    def test_fractional_grid_tail_and_retrigger_spacing(self):
        pcm = [0] * 22053
        for index in (2205, 2646, 4410, 22052):
            pcm[index] = 0.75
        write(self.wav, pcm, rate=22050)
        result = analyze_activity_wav(self.wav, gap_ms=10)
        self.assertEqual([x["peakFrame"] for x in result["attacks"]], [2205, 4410, 22052])
        self.assertEqual(result["regions"][-1]["endFrameExclusive"], len(pcm))
        self.assertEqual(result["attacks"][-1]["endFrameExclusive"], len(pcm))
        self.assertEqual(len(analyze_activity_wav(self.wav, spacing_ms=10, rise_db=5)["attacks"]), 4)

    def test_quiet_gaps_do_not_inflate_active_duration(self):
        write(self.wav, [0.25]*160 + [0]*1600 + [0.25]*160, rate=16000)
        self.assertEqual(analyze_activity_wav(self.wav, min_active_ms=21)["regions"], [])
        self.assertEqual(len(analyze_activity_wav(self.wav, min_active_ms=20)["regions"]), 1)

    def test_silence_and_invalid_settings(self):
        write(self.wav, [0]*800, rate=8000)
        result = analyze_activity_wav(self.wav)
        self.assertEqual((result["regions"], result["attacks"]), ([], []))
        for change in (dict(release=0.02), dict(threshold=True), dict(rise_db=math.nan),
                       dict(min_active_ms=-1), dict(spacing_ms=4), dict(gap_ms=1), dict(channel=1)):
            with self.subTest(change=change), self.assertRaises(ValueError):
                analyze_activity_wav(self.wav, **change)


if __name__ == "__main__":
    unittest.main()
