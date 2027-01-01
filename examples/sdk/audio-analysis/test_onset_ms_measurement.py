# SPDX-License-Identifier: MIT
import json
import unittest

from onset_ms_correlation import RollingStereo, RollingStereoBlocks, local_stereo, stereo_measurement
from test_onset_ms_rates import CENTERS


class Measurement(unittest.TestCase):
    def test_bin_mapping(self):
        x = [0.] * 2048
        for rate, cases in CENTERS.items():
            for hz, centers in cases.items():
                row = local_stereo(x, x, 9000, hz, sample_rate=rate)
                info = stereo_measurement(row)
                self.assertEqual(json.loads(json.dumps(info, allow_nan=False)), info)
                self.assertEqual(info["windowSeconds"], 2048 / rate)
                self.assertEqual(info["binSpacingHz"], rate / 2048)
                for order, k, band in zip((1, 3, 5, 7), centers, info["bands"], strict=True):
                    indexes = [k-5, k-4, k-3, k+3, k+4, k+5]
                    self.assertEqual(band["targetHz"], order * hz)
                    self.assertEqual(band["centerBin"], k)
                    self.assertEqual(band["centerHz"], k * rate / 2048)
                    self.assertEqual(band["bins"], indexes)
                    self.assertEqual(band["frequenciesHz"], [i*rate/2048 for i in indexes])

    def test_half_bin_ties(self):
        x = [0.] * 2048
        for k in (20, 21):
            hz = (k + .5)*48000/2048
            row = local_stereo(x, x, 0, hz, sample_rate=48000)
            self.assertEqual(stereo_measurement(row)["bands"][0]["centerBin"], k + k%2)

    def test_span_and_pending(self):
        start = 2**53 + 1
        x = [0.] * 2048
        for rate in CENTERS:
            fixed = RollingStereo(500, 2, sample_rate=rate)
            blocks = RollingStereoBlocks(500, 2, sample_rate=rate)
            y = x*3 + [0.]*137
            rows = blocks.process(y, y, start)
            self.assertEqual(len(rows), 3)
            for i, row in enumerate(rows):
                info = stereo_measurement(row)
                ref = fixed.process(x, x, start+i*2048)
                self.assertEqual(info, stereo_measurement(ref))
                end = start + (i+1)*2048
                span = min(i+1, 2)*2048
                self.assertEqual(info["durationSeconds"], span/rate)
                self.assertEqual(info["frames"], [end-span, end])
                self.assertEqual(info["availableAtFrame"], end)
                info["frames"].clear()
                self.assertEqual(row["frames"], [end-span, end])
            self.assertEqual(blocks.reset(), [start+6144, start+6281])

    def test_bad_geometry(self):
        x = [0.] * 2048
        row = local_stereo(x, x, 0, 500)
        for bad in ({}, None, dict(row, frames=[0, 1]), dict(row, historyWindows=True),
                    dict(row, sampleRate=96000), dict(row, candidateHz=float("nan")),
                    dict(row, bands=row["bands"][::-1]), dict(row, availableAtFrame=0)):
            with self.assertRaises(ValueError):
                stereo_measurement(bad)
