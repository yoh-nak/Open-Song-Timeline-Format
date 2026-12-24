"""Measure a fixed side while varying the opposite side of saved stereo HPSS."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import json
import math
import os
from pathlib import Path
import struct
import tempfile
from unittest.mock import Mock
import wave

from check_hpss_stereo import DELAY, HITS, RATE, SIZE, save_pair, sources, stereo
from check_track_session import reject
from hpss_quality import measure_hpss_interaction
from track_set import TrackSet, require


def prepare(lib, root):
    tone, hits = sources()
    h = [round(x*32768) for x in tone]
    k = [round(-x*16384) for x in reversed(tone)]
    p = [round(x*32768) for x in hits]
    q = [round(-x*24576) for x in hits]

    def delay(words):
        return [0]*DELAY + words[:-DELAY]

    def add(a, b):
        return [x+y for x, y in zip(a, b, strict=True)]

    left = add(h, p)
    right = add(k, delay(q))
    silent = [0]*SIZE
    song = TrackSet(RATE)
    try:
        cases = (("original", left, right),
                 ("left-alone", left, silent), ("left-tone", left, k),
                 ("left-aligned", left, add(k, q)),
                 ("right-alone", silent, right), ("right-tone", h, right),
                 ("right-aligned", add(h, delay(p)), right))
        for i, (key, lpcm, rpcm) in enumerate(cases):
            save_pair(lib, root/key, stereo(lpcm, rpcm), 37+i, channels=2)
            song.add(key, root/key/"session", 2**54 + 137*i)
        song.add("copy", root/"original/session", 0)
        song.set_control("original", "percussive", muted=True)
        song.save(root/"set")
    finally:
        song.close()


def verify_delta(root, base, variant, report):
    """Independent reference using the pre-import PCM16 files in one pass."""
    ch = 0 if report["fixed_side"] == "left" else 1

    def read(path):
        with wave.open(str(path), "rb") as wav:
            return struct.unpack(f"<{2*SIZE}h", wav.readframes(SIZE))[ch::2]

    def output(key, role):
        folder = root/key/"output"
        scale = json.loads((folder/"result.json").read_text())["pcm16_scale"]
        return [x/scale for x in read(folder/(role+".wav"))]

    dry = read(root/base/"input.wav")
    require(dry == read(root/variant/"input.wav"), "Changed fixed input")
    for role in ("harmonic", "percussive"):
        a, b = output(base, role), output(variant, role)
        ratio = math.dist(a, b) / (math.hypot(*dry)/32768)
        require(abs(20*math.log10(ratio) - report["delta_db"][role]) < 1e-10, "Wrong delta")


def check(lib, root):
    prepare(lib, root)
    song = TrackSet.open(root/"set")
    results = {}
    try:
        for side, hits in (("left", HITS), ("right", [t+DELAY for t in HITS])):
            tone = side+"-tone"
            for name, base, variant in (("tone", side+"-alone", tone),
                                        ("aligned", tone, side+"-aligned"),
                                        ("offset", tone, "original")):
                args = song, base, variant, side, hits
                report = measure_hpss_interaction(*args)
                verify_delta(root, base, variant, report)
                again = measure_hpss_interaction(*args, block=4093)
                require(report["attacks"] == again["attacks"] and
                        [a["frame"] for a in report["attacks"]] == hits, "Attack drift")
                for role, value in report["delta_db"].items():
                    require(math.isclose(value, again["delta_db"][role], abs_tol=1e-10,
                                         rel_tol=0), "Delta drift")
                results[side+"_"+name] = report
            same = measure_hpss_interaction(song, "original", "copy", side, hits)
            require(all(x is None for x in same["delta_db"].values()) and
                    all(a["first_10ms_energy_change_db"] == 0 for a in same["attacks"]),
                    "Placement or mute affected identical pair")
        reject(lambda: measure_hpss_interaction(song, "left-alone", "right-tone", "left", HITS))
        reject(lambda: measure_hpss_interaction(song, "left-tone", "original", "both", HITS))
        reject(lambda: measure_hpss_interaction(*args, checkpoint=Mock(side_effect=[None, InterruptedError])),
               InterruptedError)
        reject(lambda: measure_hpss_interaction(*args, checkpoint=lambda: song.move("original", 0)))
    finally:
        song.close()
    return results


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
