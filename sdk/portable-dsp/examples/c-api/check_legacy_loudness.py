# SPDX-License-Identifier: MIT
"""Compare legacy 48 kHz JSON byte for byte with an earlier local worker."""
import argparse
from array import array
from pathlib import Path
import random
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=Path)
    parser.add_argument("current", type=Path)
    args = parser.parse_args()
    rng = random.Random(191)
    count = 0
    for channels in (1, 2):
        for n in (1, 479, 480, 4799, 4800, 19199, 19200, 144000, 144001, 288017):
            pcm = array("f", (rng.uniform(-1, 1) * (0.003 if j//channels >= 144000 else 0.7)
                              for j in range(n*channels))).tobytes()
            flags = ["--native-float", str(channels), str(n)]
            expected = subprocess.check_output([args.previous.resolve(), *flags], input=pcm)
            for rate in ([], ["48000"]):
                actual = subprocess.check_output([args.current.resolve(), *flags, *rate], input=pcm)
                if actual != expected:
                    raise ValueError((channels, n, rate))
                count += 1
    print(f"{count} exact 48 kHz JSON matches")


if __name__ == "__main__":
    main()
