"""Compare linked and independent HPSS with known stereo references."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import json
import math
import os
from pathlib import Path
import struct
import tempfile
import wave

from check_hpss_stereo import DELAY, HITS, RATE, SIZE, references, save_pair, stereo
from check_track_session import reject
from hpss_modes import preview_hpss_modes
from hpss_quality import _attack
from track_set import TrackSet, require


def balance(pcm):
    a, b = pcm[::2], pcm[1::2]
    left, right = math.hypot(*a), math.hypot(*b)
    return dict(left_over_right_db=20*math.log10(left/right),
                correlation=math.fsum(x*y for x, y in zip(a, b))/(left*right))


def wav_output(folder, role):
    output = folder/"output"
    scale = json.loads((output/"result.json").read_text())["pcm16_scale"]
    with wave.open(str(output/(role+".wav")), "rb") as wav:
        data = wav.readframes(SIZE)
    return tuple(ctypes.c_float(x/scale).value for x, in struct.iter_unpack("<h", data))


def evaluate(song, root, h, p, delay):
    result = {}
    for role, ref in (("harmonic", h), ("percussive", p)):
        dry = [x/32768 for x in ref]
        modes = {"linked": [], "independent": []}
        for offset in range(0, SIZE, 65536):
            n = min(SIZE-offset, 65536)
            pair = preview_hpss_modes(song, "S", "L", "R", role, offset, n)
            for name, preview in (("linked", pair.linked), ("independent", pair.independent)):
                require((preview.start, preview.frames, preview.rate) == (2**54+offset, n, RATE)
                        and preview.peak == max(map(abs, preview.pcm)), "Clock or peak drift")
                modes[name].extend(preview.pcm)
        require(tuple(modes["linked"]) == wav_output(root/"S", role), "Stereo drift")
        require(modes["independent"] == stereo(wav_output(root/"L", role),
                                               wav_output(root/"R", role)), "Mono drift")
        window = preview_hpss_modes(song, "S", "L", "R", role, 65530, 17)
        for name, preview in (("linked", window.linked), ("independent", window.independent)):
            require(preview.pcm == tuple(modes[name][2*65530:2*65547]), "Window drift")
        result[role] = {"reference": balance(dry)}
        for name, pcm in modes.items():
            stats = balance(pcm)
            reference = result[role]["reference"]["left_over_right_db"]
            stats["balance_error_db"] = stats["left_over_right_db"] - reference
            if role == "percussive":
                for ch, side in enumerate(("left", "right")):
                    events = []
                    for hit in HITS:
                        t = hit + ch*delay
                        window = slice(2*(t-240)+ch, 2*(t+960), 2)
                        events.append(_attack(dry[window], pcm[window], t))
                    require(all(a["peak_shift_frames"] == 0 for a in events), "Peak drift")
                    stats[side] = events
            result[role][name] = stats
    return result


def check_case(lib, root, centered):
    root.mkdir()
    h, p = references()
    if centered:
        p = stereo(p[::2], p[::2])
    mix = [a+b for a, b in zip(h, p)]
    song = TrackSet(RATE)
    try:
        for i, (key, samples) in enumerate((("S", mix), ("L", mix[::2]), ("R", mix[1::2]))):
            save_pair(lib, root/key, samples, 37+i, channels=2 if key == "S" else 1)
            song.add(key, root/key/"session", 2**54+137*i)
        song.set_control("S", "percussive", muted=True)
        song.set_control("L", "harmonic", gain=3)
        song.save(root/"set")
    finally:
        song.close()
    song = TrackSet.open(root/"set")
    try:
        args = song, "S", "L", "R", "harmonic"
        reject(lambda: preview_hpss_modes(song, "S", "R", "L", "harmonic", 0, 4093))
        reject(lambda: preview_hpss_modes(*args, SIZE, 1))
        reject(lambda: preview_hpss_modes(*args, 0, 65537))
        reject(lambda: preview_hpss_modes(*args[:-1], "residual", 0, 1))
        revision = song.revision
        result = evaluate(song, root, h, p, 0 if centered else DELAY)
        require(song.revision == revision, "Preview edited timeline")
        return result
    finally:
        song.close()


def check(lib, root):
    return {key: check_case(lib, root/key, key == "centered") for key in ("offset", "centered")}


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
