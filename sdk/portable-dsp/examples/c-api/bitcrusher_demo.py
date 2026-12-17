# SPDX-License-Identifier: MIT
"""Compare quantization, sample holding and both together on the same riff."""

import argparse
from pathlib import Path

from drive_demo import riff, samples, write
from portable_dsp_bitcrusher_wav import render


def demo(folder):
    folder.mkdir()
    source = folder / "dry.wav"
    write(source, riff())
    for name, settings in (
        ("dry", None),
        ("six-bit", dict(bits=6)),
        ("hold", dict(hold_frames=12)),
        ("combined", dict(bits=6, update_hz=4000)),
    ):
        path = folder / (name + ".wav")
        if settings:
            render(source, path, **settings)
        data = samples(path)
        changes = sum(a != b for a, b in zip(data, data[1:]))
        print(name, "distinct codes", len(set(data)), "adjacent changes", changes)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    demo(parser.parse_args().folder)
