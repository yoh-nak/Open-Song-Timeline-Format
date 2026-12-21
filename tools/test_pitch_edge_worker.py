# SPDX-License-Identifier: MIT
"""Compare private C99 edge packets to the Python experiment without audio devices."""
from pathlib import Path
import random
import struct
import subprocess
import sys
import unittest

from pitch_edge_study import EDGE, GUARD, protect

WINDOW = struct.Struct(f"<{GUARD+1}h")
OUTPUT = struct.Struct(f"<B{EDGE}h")


def encode(pair):
    return b"".join(WINDOW.pack(*row) for row in pair)


def expected(pair):
    samples, step = protect(*pair)
    return OUTPUT.pack(step, *samples[1:EDGE+1])


def worker(data):
    return subprocess.run([WORKER], input=data, capture_output=True, timeout=10)


class EdgeWorker(unittest.TestCase):
    def test_steps(self):
        # At the second interior sample the cosine is nearly one. Vary the
        # overrun while the constant background keeps the RMS guard satisfied.
        covered = set()
        for i in range(17):
            source = [7000] * (GUARD+1)
            base = source.copy()
            # Create a separate source peak, leaving the correction site flat.
            source[30] += 750
            base[2] = 7000 + round(12000 / (16.5-i)) if i else 7750
            pair = (source, base)
            other = ([-v for v in source], [-v for v in base])
            result = worker(encode(pair) + encode(other))
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, expected(pair) + expected(other))
            covered.add(result.stdout[0])
        self.assertEqual(covered, set(range(17)))

    def test_guards(self):
        flat = [0] * (GUARD+1)
        full = [-32768, 32767] * ((GUARD+1)//2)
        spike = flat.copy()
        spike[EDGE] = 32767
        cases = [(flat, flat), (full, full), (flat, spike)]
        rng = random.Random(44100)
        for _ in range(12):
            x = [rng.randint(-30000, 30000) for _ in flat]
            y = x[:2] + [rng.randint(-32768, 32767) for _ in x[2:]]
            cases.append((x, y))
        for pair in cases:
            result = worker(encode(pair) + encode((full, full)))
            self.assertEqual(result.returncode, 0)
            self.assertEqual(result.stdout, expected(pair) + expected((full, full)))

    def test_bad_packet(self):
        data = bytes(4 * WINDOW.size)
        for invalid in (data[:-1], data+b"x", b"", data[:3*WINDOW.size+2] + b"x" + data[3*WINDOW.size+3:]):
            result = worker(invalid)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b"")


if __name__ == "__main__":
    WORKER = Path(sys.argv.pop(1)).resolve(strict=True)
    unittest.main()
