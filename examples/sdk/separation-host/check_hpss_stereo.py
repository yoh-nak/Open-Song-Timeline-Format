"""Measure saved stereo HPSS with asymmetric MIT references and silent-side probes."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import json
import math
import os
from pathlib import Path
import tempfile
from unittest.mock import Mock

from check_hpss_quality import HITS, RATE, SIZE, save_pair, sources
from check_track_session import reject
from hpss_quality import measure_hpss, measure_hpss_stereo
from track_set import TrackSet, require

DELAY = 65536 - HITS[2]


def stereo(left, right):
    return [x for pair in zip(left, right, strict=True) for x in pair]


def references():
    tone, hits = sources()
    h = stereo([round(x*32768) for x in tone], [round(-x*16384) for x in reversed(tone)])
    p = stereo([round(x*32768) for x in hits],
               [0]*DELAY + [round(-x*24576) for x in hits[:-DELAY]])
    return h, p


def prepare(lib, root):
    h, p = references()
    mix = [a+b for a, b in zip(h, p)]
    left, right = mix[::2], mix[1::2]
    silence = [0]*SIZE
    song = TrackSet(RATE)
    try:
        for i, (key, pcm) in enumerate((("H", h), ("P", p), ("M", mix),
                                        ("swap", stereo(right, left)),
                                        ("L", stereo(left, silence)), ("R", stereo(silence, right)))):
            save_pair(lib, root/key, pcm, 37+i, channels=2)
            song.add(key, root/key/"session", 2**54 + 137*i)
        song.set_control("M", "percussive", muted=True)
        song.set_control("H", "percussive", gain=3)
        song.save(root/"set")
    finally:
        song.close()


def check_routing(song):
    placements = {c.clip_id: c for c in song.placements}
    peaks = {}
    for role in ("harmonic", "percussive"):
        peak = 0.0
        for pos in range(0, SIZE, 65536):
            def read(key):
                part, = song.read(placements[key].start+pos, min(SIZE-pos, 65536), only=(key, role))
                return part.pcm
            mix, swap = read("M"), read("swap")
            require(mix[::2] == swap[1::2] and mix[1::2] == swap[::2], "Stereo swap drift")
            for key, active in (("L", 0), ("R", 1)):
                data = read(key)
                require(any(data[active::2]), "Missing active channel")
                peak = max(peak, max(map(abs, data[1-active::2])))
        require(peak == 0, "Output on silent side")
        peaks[role] = peak
    return peaks


def check(lib, root):
    prepare(lib, root)
    song = TrackSet.open(root/"set")
    try:
        right = [t+DELAY for t in HITS]
        args = song, "H", "P", "M", HITS, right
        report = measure_hpss_stereo(*args)
        again = measure_hpss_stereo(*args, block=4093)
        for side, hits in (("left", HITS), ("right", right)):
            items = report[side]["attacks"]
            require([i["frame"] for i in items] == hits and
                    all(i["peak_shift_frames"] == 0 for i in items), "Attack misalignment")
            for key, value in report[side].items():
                other = again[side][key]
                if key.endswith("_db"):
                    require(math.isclose(value, other, rel_tol=0, abs_tol=1e-10), "Block drift")
                else:
                    require(value == other, "Window drift")
        reject(lambda: measure_hpss(*args[:-1]))
        reject(lambda: measure_hpss_stereo(*args[:-1], [SIZE]))
        reject(lambda: measure_hpss_stereo(song, "H", "P", "swap", HITS, right))
        reject(lambda: measure_hpss_stereo(*args, checkpoint=Mock(side_effect=[None, InterruptedError])),
               InterruptedError)
        report["silent_side_peak"] = check_routing(song)
        report["swap_exact"] = True
        return report
    finally:
        song.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        result = check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
        print(json.dumps(result, indent=2, allow_nan=False))
