# SPDX-License-Identifier: MIT
import json
import math
from pathlib import Path
import random
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import wave

from portable_dsp_analysis import PcmWindowCache, analyze_pcm_window
from portable_dsp_pitch_wav import analyze_note_candidates_wav, analyze_pitch_contour_wav, analyze_pitch_wav

RATE = 16000
FRAMES = 1024


def tone(frame, hz):
    angle = math.tau * hz * frame / RATE
    return 0.4 * math.sin(angle) + 0.13 * math.sin(2.0 * angle)


class PitchWindowTest(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.source = Path(directory.name) / "input.wav"

    def write(self, samples, channels=1, width=2):
        with wave.open(str(self.source), "wb") as output:
            output.setparams((channels, width, RATE, 0, "NONE", "not compressed"))
            output.writeframes(b"".join(
                round(value * (1 << (8 * width - 1))).to_bytes(width, "little", signed=True)
                for value in samples
            ))

    def analyze(self, **options):
        return analyze_pitch_wav(self.source, **({"start_frame": 0, "frame_count": FRAMES} | options))

    def test_cache_isolates_reports_and_skips_estimation_on_hit(self):
        cache = PcmWindowCache()
        pcm = [0.0] * FRAMES
        options = dict(sample_rate_hz=RATE, start_frame=0, cache=cache)
        result = analyze_pcm_window(pcm, **options)
        result["pitchHz"] = 440
        with patch("portable_dsp_analysis._estimate", side_effect=AssertionError):
            hit = analyze_pcm_window(pcm.copy(), **options)
            self.assertIsNone(hit["pitchHz"])
            hit["reason"] = None
            self.assertEqual(analyze_pcm_window(pcm, **options)["reason"], "below-level-floor")
        pcm[-1] = 2 ** -30
        self.assertEqual(analyze_pcm_window(pcm, **options)["peak"], 2 ** -30)
        self.assertEqual((cache.hits, cache.misses), (2, 2))

    def test_cache_binds_clock_selection_and_search_limits(self):
        cache = PcmWindowCache()
        options = dict(samples=[0] * FRAMES, sample_rate_hz=RATE, start_frame=0, cache=cache)
        for change in ({}, {"channel": 1}, {"start_frame": 1}, {"sample_rate_hz": 22050},
                       {"min_hz": 90}, {"max_hz": 900}, {"samples": [0] * (FRAMES - 1)}):
            request = options | change
            self.assertEqual(analyze_pcm_window(**request), analyze_pcm_window(**(request | {"cache": None})))
        with self.assertRaises(ValueError):
            analyze_pcm_window(**(options | {"channel": False}))
        self.assertEqual((cache.hits, cache.misses), (0, 7))

    def test_cache_evicts_least_recently_used(self):
        for capacity in (True, 0, 4097):
            with self.assertRaises(ValueError):
                PcmWindowCache(capacity)
        cache = PcmWindowCache(2)
        for start in (0, 1, 0, 2, 0, 1):
            analyze_pcm_window([0] * FRAMES, sample_rate_hz=RATE, start_frame=start, cache=cache)
        self.assertEqual((cache.hits, cache.misses), (2, 4))

    def test_same_path_edit_recomputes_only_changed_window(self):
        cache = PcmWindowCache()
        options = dict(start_frame=0, window_frames=FRAMES, window_count=3, cache=cache)
        note = [tone(i, 440) for i in range(FRAMES)]
        self.write(note * 3)
        before = analyze_pitch_contour_wav(self.source, hop_frames=FRAMES, **options)
        self.assertEqual((cache.hits, cache.misses), (0, 3))
        self.write(note + [0] * FRAMES + note)
        after = analyze_note_candidates_wav(self.source, **options)
        self.assertEqual((cache.hits, cache.misses), (2, 4))
        self.assertEqual(after["noteCandidates"], [])
        self.assertEqual(after["windows"][1]["reason"], "below-level-floor")
        self.assertEqual(self.analyze(cache=cache), before["windows"][0])
        self.assertEqual((cache.hits, cache.misses), (3, 4))
        self.assertEqual(after, analyze_note_candidates_wav(self.source, **(options | {"cache": None})))

    def test_pcm_window_matches_selected_wav_channel(self):
        pcm = [round(tone(i, 440) * 32768) / 32768 for i in range(FRAMES)]
        original = pcm.copy()
        self.write([0] * 14 + [x for sample in pcm for x in (0, sample)], channels=2)
        result = analyze_pcm_window(pcm, sample_rate_hz=RATE, start_frame=7, channel=1)
        self.assertEqual(pcm, original)
        self.assertEqual(result["endFrameExclusive"], 7 + FRAMES)
        self.assertAlmostEqual(result["pitchHz"], 440, delta=0.5)
        wav = self.analyze(start_frame=7, channel=1)
        for key in ("pitchHz", "periodicity", "reason", "startFrame", "channel", "sampleRateHz"):
            self.assertEqual(result[key], wav[key])

    def test_pcm_levels_include_dc_but_dc_has_no_pitch(self):
        for value in (0, -0.5):
            result = analyze_pcm_window([value] * FRAMES, sample_rate_hz=RATE, start_frame=0)
            self.assertEqual((result["peak"], result["rms"]), (abs(value), abs(value)))
            self.assertIsNone(result["pitchHz"])
            self.assertIsNone(result["periodicity"])
            self.assertEqual(result["reason"], "below-level-floor")
        result = analyze_pcm_window([0, -1] * 512, sample_rate_hz=RATE, start_frame=0)
        self.assertEqual(result["peak"], 1)
        self.assertAlmostEqual(result["rms"], math.sqrt(0.5))

    def test_pcm_rejects_bad_samples_clocks_and_ranges(self):
        defaults = dict(samples=[0] * FRAMES, sample_rate_hz=RATE, start_frame=0)
        for change in ({"channel": -1}, {"start_frame": True}, {"sample_rate_hz": 0},
                       {"min_hz": 1}, {"max_hz": 4001}, {"samples": [0] * 600},
                       {"samples": [0] * 4097},
                       *({"samples": [x] * FRAMES} for x in (math.nan, math.inf, -1.1, True))):
            with self.subTest(change=list(change)), self.assertRaises(ValueError):
                analyze_pcm_window(**(defaults | change))

    def test_stereo_source_seek_and_selected_channel(self):
        self.write(
            (sample for frame in range(FRAMES * 2)
             for sample in (tone(frame, 220.0), tone(frame, 440.0) if frame >= FRAMES else 0)),
            channels=2, width=3,
        )
        before = self.source.read_bytes()
        left = self.analyze(start_frame=FRAMES, channel=0)
        right = self.analyze(start_frame=FRAMES, channel=1)
        self.assertAlmostEqual(left["pitchHz"], 220, delta=0.5)
        self.assertAlmostEqual(right["pitchHz"], 440, delta=0.5)
        self.assertGreater(right["periodicity"], 0.98)
        self.assertEqual((right["startFrame"], right["channel"], right["sampleBits"]), (FRAMES, 1, 24))
        self.assertEqual(self.source.read_bytes(), before)

    def test_quiet_dc_and_noise_are_unvoiced(self):
        self.write([0.25] * FRAMES)
        self.assertEqual(self.analyze()["reason"], "below-level-floor")
        rng = random.Random(7)
        self.write(rng.uniform(-0.5, 0.5) for _ in range(FRAMES))
        self.assertIsNone(self.analyze()["pitchHz"])
        self.assertEqual(self.analyze()["reason"], "no-periodic-candidate")

    def test_illegal_ranges_and_truncation(self):
        self.write(tone(frame, 110.0) for frame in range(FRAMES))
        for options in ({"channel": 1}, {"start_frame": 1}, {"min_hz": 30}, {"max_hz": 8000},
                        {"frame_count": 4097}, {"frame_count": True}):
            with self.subTest(options=options), self.assertRaises(ValueError):
                self.analyze(**options)
        self.source.write_bytes(self.source.read_bytes()[:-2])
        with self.assertRaises(ValueError):
            self.analyze()

    def test_cli_returns_the_same_result(self):
        self.write(tone(frame, 261.626) for frame in range(FRAMES))
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("portable_dsp_pitch_wav.py")), str(self.source),
             "--start-frame", "0", "--frame-count", str(FRAMES)],
            check=True, capture_output=True, text=True,
        )
        self.assertEqual(json.loads(result.stdout), self.analyze())
        self.assertAlmostEqual(self.analyze()["pitchHz"], 261.626, delta=0.5)

    def test_contour_preserves_silent_window_and_never_pads(self):
        self.write([tone(frame, 220) for frame in range(FRAMES)] + [0] * FRAMES
                   + [tone(frame, 440) for frame in range(FRAMES)])
        options = dict(start_frame=0, window_frames=FRAMES, hop_frames=FRAMES, window_count=3)
        report = analyze_pitch_contour_wav(self.source, **options)
        windows = report["windows"]
        self.assertEqual([item["startFrame"] for item in windows], [0, FRAMES, 2 * FRAMES])
        self.assertAlmostEqual(windows[0]["pitchHz"], 220, delta=0.5)
        self.assertEqual(windows[1]["reason"], "below-level-floor")
        self.assertAlmostEqual(windows[2]["pitchHz"], 440, delta=0.5)
        self.assertEqual(windows[2], self.analyze(start_frame=2 * FRAMES))
        for change in ({"hop_frames": 0}, {"window_count": 65}, {"window_count": 4}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                analyze_pitch_contour_wav(self.source, **(options | change))
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("portable_dsp_pitch_wav.py")), str(self.source),
             "--start-frame", "0", "--frame-count", str(FRAMES), "--hop-frames", str(FRAMES),
             "--window-count", "3"], check=True, capture_output=True, text=True,
        )
        self.assertEqual(json.loads(result.stdout), report)

    def test_note_candidates_have_exclusive_ends_and_do_not_bridge_silence(self):
        pitches = [220, 220, 0, 220, 220, 440, 440, 0, 330]
        self.write(tone(frame, hz) if hz else 0 for hz in pitches for frame in range(FRAMES))
        report = analyze_note_candidates_wav(
            self.source, start_frame=0, window_frames=FRAMES, window_count=len(pitches),
        )
        self.assertEqual(report["noteCandidates"], [
            {"midiPitch": 57, "startFrame": 0, "endFrameExclusive": 2 * FRAMES, "windowCount": 2},
            {"midiPitch": 57, "startFrame": 3 * FRAMES, "endFrameExclusive": 5 * FRAMES, "windowCount": 2},
            {"midiPitch": 69, "startFrame": 5 * FRAMES, "endFrameExclusive": 7 * FRAMES, "windowCount": 2},
        ])
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("portable_dsp_pitch_wav.py")), str(self.source),
             "--start-frame", "0", "--frame-count", str(FRAMES), "--window-count", str(len(pitches)),
             "--min-note-windows", "2"], check=True, capture_output=True, text=True,
        )
        self.assertEqual(json.loads(result.stdout), report)


if __name__ == "__main__":
    unittest.main()
