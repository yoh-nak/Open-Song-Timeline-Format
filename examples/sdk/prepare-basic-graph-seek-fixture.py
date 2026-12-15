# SPDX-License-Identifier: MIT
"""Write a fixed 48 kHz PCM16 source for a Basic Graph callback check."""

from argparse import ArgumentParser
from pathlib import Path
import struct
import wave


SEGMENTS = (
    (4800, 0),
    (43200, 16384),
    (33600, 0),
    (38400, -8192),
    (24000, 0),
)
BYPASS_SEGMENTS = ((4800, 0), (21120, 16384), (26880, -24576), (91200, 0))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("wav", type=Path)
    parser.add_argument("--channels", type=int, choices=(1, 2), default=2)
    parser.add_argument("--bypass", action="store_true", help="Generate the history-discriminating bypass fixture")
    args = parser.parse_args()
    try:
        with args.wav.open("xb") as target, wave.open(target, "wb") as output:
            output.setparams((args.channels, 2, 48000, 0, "NONE", "not compressed"))
            for frames, sample in (BYPASS_SEGMENTS if args.bypass else SEGMENTS):
                output.writeframesraw(struct.pack("<h", sample) * args.channels * frames)
    except OSError as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
