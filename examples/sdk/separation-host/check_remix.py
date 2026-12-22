"""Compare the offline mix with independently indexed source tracks."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
from unittest.mock import patch

from check_track_set import make_pair, reject, ORIGIN, FRAMES
import remix
from track_set import TrackSet, require


def check(lib, root):
    mono = make_pair(lib, root/"a", 1, False, 37)
    stereo = make_pair(lib, root/"b", 2, True, ORIGIN)
    host = TrackSet(48000)
    dest = root/"out.wav"
    start, count = ORIGIN-13, FRAMES+103
    levels = [("A", "harmonic", 0.5), ("A", "percussive", 0), ("B", "residual", 8)]
    try:
        host.add("A", root/"a/session", ORIGIN)
        host.add("B", root/"b/session", ORIGIN+79)
        host.save(root/"set")
        for invalid in (("A", "residual", 1), ("C", "harmonic", 1),
                        ("B", "residual", -1), ("B", "residual", float("nan")),
                        ("B", "residual", float("inf")), levels[0]):
            reject(lambda: remix.render(host, dest, start, count, levels+[invalid]))
        reject(lambda: remix.render(host, dest, start, 2**29))
        with patch.object(host, "read", side_effect=[host.read(start, 4093), OSError()]):
            reject(lambda: remix.render(host, dest, start, count), OSError)
        require(not dest.exists() and not list(root.glob(".remix-*")), "Partial mix")
        peak = remix.render(host, dest, start, count, levels)
        reject(lambda: remix.render(host, dest, start, count), FileExistsError)
        data = dest.read_bytes()
        require(data[:4] == b"RIFF" and data[8:16] == b"WAVEfmt " and
                struct.unpack_from("<I", data, 4)[0] == len(data)-8 and
                struct.unpack_from("<IHHIIHHH", data, 16) == (18, 3, 2, 48000, 384000, 8, 32, 0)
                and struct.unpack_from("<4sII4sI", data, 38) == (b"fact", 4, count, b"data", count*8),
                "WAV header")
        expected = bytearray()
        for frame in range(-13, count-13):
            for channel in (0, 1):
                value = mono["harmonic"][frame]*0.5 if 0 <= frame < FRAMES else 0.0
                if 79 <= frame < FRAMES+79:
                    index = (frame-79)*2+channel
                    value += stereo["pitched-target"][index]
                    value += 8*stereo["residual"][index]
                expected.extend(struct.pack("<f", value))
        require(data[58:] == expected, "Samples differ")
        require(peak == max(abs(x) for x, in struct.iter_unpack("<f", expected)) > 1, "Peak")
        remix.render(host, root/"other.wav", start, count, levels, block=257)
        require((root/"other.wav").read_bytes() == data, "Block size changed mix")
        subprocess.run([sys.executable, "-B", remix.__file__, str(root/"set"), str(root/"cli.wav"),
                        str(start), str(count), "--gain", "A", "harmonic", "0.5",
                        "--mute", "A", "percussive", "--gain", "B", "residual", "8"], check=True)
        require((root/"cli.wav").read_bytes() == data, "CLI mismatch")
        print(count, "frames, exact samples, peak", peak, "rollback OK")
    finally:
        host.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
