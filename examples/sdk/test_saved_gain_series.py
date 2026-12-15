# SPDX-License-Identifier: MIT

from fractions import Fraction
from importlib import import_module
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase


series = import_module("check-saved-gain-series")
callback = import_module("check-saved-gain-callback")


class SavedGainSeriesTests(TestCase):
    def test_44100_fractional_ticks_and_exclusive_end(self):
        rate = 44100
        source, expected, report = series.expected_rate(series.make_fixture(rate), rate)
        self.assertEqual(report["inputFrames"], 26)
        self.assertEqual(report["tailFrames"], 4)
        self.assertEqual(len(source), 60)
        self.assertEqual(len(expected), 30 * 8)
        self.assertEqual(report["coalescedSourceTicks"], [[1, [1, 2]], [4, [8, 9]]])
        self.assertEqual(report["gainPlan"]["events"], [
            {"frame": frame, "linearGain": float(level), "rampFrames": 0}
            for frame, level in ((1, Fraction(5, 8)), (4, Fraction(7, 16)),
                                 (5, Fraction(13, 16)), (7, Fraction(11, 32)))
        ])

    def test_custom_continuous_origin_moves_pcm_and_events_together(self):
        with TemporaryDirectory() as location:
            directory = Path(location)
            rates = []
            for rate in series.SAMPLE_RATES:
                archived = series.make_fixture(rate)
                source, expected, row = series.expected_rate(archived, rate)
                rates.append(row)
                for suffix, data in ((".ostfp", archived), ("-input.f32le", series.f32_bytes(source)),
                                     ("-expected.f32le", expected), ("-actual.f32le", expected)):
                    (directory / f"series-{rate}{suffix}").write_bytes(data)
            report = {"scope": "saved-device-automation-offline-pre-fader", "abiVersion": series.ABI_VERSION,
                      "sdkVersion": series.SDK_VERSION, "rates": rates}
            (directory / "report.json").write_text(json.dumps(report), encoding="utf-8")
            origin, _, events, pcm, expected = callback.fixture_input(directory, rate=44100, origin=22050)
            self.assertEqual(origin, 22050)
            self.assertEqual([frame for frame, _ in events], [22051, 22054, 22055, 22057])
            self.assertEqual(len(pcm), 88200 * 4)
            self.assertFalse(any(pcm[:origin * 4]))
            self.assertTrue(any(pcm[origin * 4:(origin + len(expected) // 8) * 4]))
            with self.assertRaisesRegex(ValueError, "tail must fit"):
                callback.fixture_input(directory, rate=44100, origin=88199)
            with self.assertRaisesRegex(ValueError, "requires a continuous fixture"):
                callback.fixture_input(directory, rate=44100, origin=22050, seek=True)
