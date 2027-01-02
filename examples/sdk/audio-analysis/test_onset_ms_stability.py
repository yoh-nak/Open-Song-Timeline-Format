# SPDX-License-Identifier: MIT
import math
import unittest
from unittest.mock import patch

from onset_ms_correlation import local_stereo
from onset_ms_stability import confirmation, source, summary, trial


class Stability(unittest.TestCase):
    def test_confirmation(self):
        self.assertEqual(confirmation([-.2, -.3, None, -.1, -.2, -.3]), 6)
        self.assertEqual(confirmation([-.1, 0., -.1, -.1, -.1]), 5)
        self.assertIsNone(confirmation([-.2, -.3, -1e-14, -.5]))

    def test_pooled_reference(self):
        windows = list(source(8130))
        self.assertEqual(len({tuple(x) for x, _ in windows}), 40)
        for rate, depth in ((44100, 6), (48000, 7)):
            traces = trial(rate, 300, 8130)
            rows = [local_stereo(x, y, 9000+i*2048, 500, sample_rate=rate)
                    for i, (x, y) in enumerate(windows)]
            for j, trace in enumerate(traces):
                self.assertEqual(len(trace), 28)
                for i, value in enumerate(trace, 12):
                    bands = [row["bands"][j] for row in rows[i+1-depth:i+1]]
                    # Recover the cross term independently from mono power.
                    cross = sum(2*b["monoPower"]-b["channelMeanPower"] for b in bands)
                    ref = cross / math.sqrt(sum(b["leftPower"] for b in bands) *
                                            sum(b["rightPower"] for b in bands))
                    self.assertAlmostEqual(value, ref, places=12)

    def test_unconfirmed_and_percentile(self):
        def traces(*args):
            return [[.4, .8]*6 + [1.]*n + [-1.]*(16-n) for n in (0, 1, 7, 15)]
        with patch("onset_ms_stability.trial", traces):
            report = summary(48000, 300)
        self.assertEqual(report["steadyCount"], 768)
        self.assertAlmostEqual(report["steadyStd"], .2)
        self.assertAlmostEqual(report["steadyRmsError"], .2)
        self.assertEqual(report["unconfirmed"], 16)
        self.assertEqual(report["confirmed"], 48)
        self.assertEqual(report["medianFrames"], 4*2048)
        self.assertEqual(report["p90Frames"], 10*2048)
        with patch("onset_ms_stability.trial", return_value=[[-.1]*12 + [.1]*16]*4):
            report = summary(44100, 100)
        self.assertEqual(report["wrongSignCount"], 768)
        self.assertIsNone(report["medianFrames"])
        self.assertIsNone(report["p90Frames"])
