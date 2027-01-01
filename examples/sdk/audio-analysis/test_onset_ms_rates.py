# SPDX-License-Identifier: MIT
import cmath
import math
import unittest

from onset_ms_correlation import RollingStereo, RollingStereoBlocks, local_stereo, matched

# Nearest centers for each of the four odd orders, independent of the FFT code.
CENTERS = {
    44100: {330: (15, 46, 77, 107), 500: (23, 70, 116, 163), 700: (33, 98, 163, 228)},
    48000: {330: (14, 42, 70, 99), 500: (21, 64, 107, 149), 700: (30, 90, 149, 209)},
}


def direct(left, right, center):
    a = b = cross = mono = 0.
    for offset in (-5, -4, -3, 3, 4, 5):
        kernel = [math.sin(math.pi*i/2048)**2 * cmath.exp(-2j*math.pi*(center+offset)*i/2048)
                  for i in range(2048)]
        x, y = [sum(v*w for v, w in zip(channel, kernel)) for channel in (left, right)]
        a += abs(x)**2
        b += abs(y)**2
        cross += (x*y.conjugate()).real
        mono += abs((x+y)/2)**2
    scale = 1 / (2048 * 768)
    return dict(leftPower=a*scale, rightPower=b*scale, monoPower=mono*scale,
                retained=2*mono/(a+b), correlation=cross/math.sqrt(a*b))


class StereoRates(unittest.TestCase):
    def test_direct_dft(self):
        _, x, y = list(matched(8111))[1]
        for rate, frequencies in CENTERS.items():
            for hz, centers in frequencies.items():
                row = local_stereo(x, y, 9100, hz, sample_rate=rate)
                self.assertEqual(row["sampleRate"], rate)
                self.assertEqual(row["frames"], [9100, 11148])
                if rate == 44100:
                    self.assertEqual(row, local_stereo(x, y, 9100, hz))
                for band, center in zip(row["bands"], centers, strict=True):
                    for key, value in direct(x, y, center).items():
                        self.assertTrue(math.isclose(band[key], value, rel_tol=1e-10, abs_tol=1e-14),
                                        (rate, hz, center, key, band[key], value))

    def test_partition_and_reset(self):
        _, x, y = list(matched(8177))[1]
        left = x + y + x + x[:37]
        right = y + y + [-v for v in x] + y[:37]
        for rate in CENTERS:
            fixed = RollingStereo(500, 2, sample_rate=rate)
            expected = [fixed.process(left[i:i+2048], right[i:i+2048], 17+i)
                        for i in range(0, 6144, 2048)]
            self.assertEqual(expected[0]["bands"],
                             local_stereo(x, y, 17, 500, sample_rate=rate)["bands"])
            for size in (127, 4097, len(left)):
                blocks = RollingStereoBlocks(500, 2, sample_rate=rate)
                rows = []
                for i in range(0, len(left), size):
                    rows.extend(blocks.process(left[i:i+size], right[i:i+size], 17+i))
                self.assertEqual(rows, expected)
                self.assertEqual(blocks.reset(), [6161, 6198])
                self.assertEqual(blocks.process(x, y, 17), expected[:1])
                self.assertEqual(rows[-1]["sampleRate"], rate)

    def test_invalid_rate(self):
        x = [0.] * 2048
        for rate in (0, True, 48000., "48000", None, 96000):
            with self.assertRaises(ValueError):
                local_stereo(x, x, 0, 500, sample_rate=rate)
            for cls in (RollingStereo, RollingStereoBlocks):
                with self.assertRaises(ValueError):
                    cls(500, 2, sample_rate=rate)
