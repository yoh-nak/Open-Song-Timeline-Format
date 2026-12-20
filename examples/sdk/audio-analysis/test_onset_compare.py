# SPDX-License-Identifier: MIT
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from onset_compare import HOP, SIZE, flux_onsets, match, read_take, spectrum


class TestOnsetComparison(unittest.TestCase):
    def test_assignment(self):
        # Nearest-first would lose the second pair. Equal starts form one chord.
        score = match([100, 100, 112], [92, 105], 8)
        self.assertEqual(score["pairs"], ((100, 92), (112, 105)))
        self.assertEqual(score["f1"], 1)
        self.assertEqual(score["medianAbsFrames"], 7.5)
        score = match([100], [92, 101, 101], 8)
        self.assertEqual(score["pairs"], ((100, 101),))
        self.assertEqual(score["fp"], 2)
        self.assertEqual(match([100], [109], 8)["fn"], 1)

    def test_undefined(self):
        self.assertIsNone(match([], [], 0)["f1"])
        score = match([20], [], 5)
        self.assertIsNone(score["precision"])
        self.assertIsNone(score["medianAbsFrames"])
        self.assertEqual(score["recall"], 0)

    def test_fft_and_attack(self):
        tone = [math.sin(2*math.pi*9*i/SIZE) for i in range(SIZE)]
        bins = spectrum(tone, 0)
        self.assertEqual(bins.index(max(bins))+1, 9)
        self.assertAlmostEqual(bins[8], math.log1p(SIZE/4))
        samples = [0.0]*(50*HOP)
        self.assertEqual(flux_onsets(samples), [])
        samples[20*HOP] = 1
        hits = flux_onsets(samples)
        self.assertEqual(len(hits), 1)
        self.assertLessEqual(abs(hits[0]-20*HOP), HOP)

    def test_source_binding(self):
        data = json.loads(Path(__file__).with_name("musicnet.json").read_text())
        with TemporaryDirectory() as root:
            for take in data["takes"]:
                (Path(root)/(take["id"]+".wav")).write_bytes(b"changed")
                with self.assertRaisesRegex(ValueError, "Unexpected MusicNet bytes"):
                    read_take(Path(root), take)
