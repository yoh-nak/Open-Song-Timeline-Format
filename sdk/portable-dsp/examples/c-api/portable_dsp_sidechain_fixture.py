# SPDX-License-Identifier: MIT
"""Create a three-frame PCM16 fixture for the sidechain measurement example."""

import argparse
import json
from pathlib import Path
import struct
import wave


def _write_pcm16(path, channels, samples):
    with wave.open(str(path), "wb") as audio:
        audio.setparams((channels, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack(f"<{len(samples)}h", *samples))


def write_sidechain_fixture(directory):
    directory.mkdir()
    _write_pcm16(directory / "program.wav", 2, (-32768, 32767, 16384, -1200, 1, -1))
    _write_pcm16(directory / "detector.wav", 1, (-32768, -32768, -32768))
    # 20 * log10(0.0625), written as a literal for identical JSON on each platform.
    curve = {"events": [{"frame": 1, "thresholdDb": -24.082399653118497, "ratio": 4}]}
    (directory / "curve.json").write_bytes(json.dumps(curve).encode("ascii") + b"\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="New directory in an existing parent directory")
    args = parser.parse_args()
    try:
        write_sidechain_fixture(args.directory)
    except OSError as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
