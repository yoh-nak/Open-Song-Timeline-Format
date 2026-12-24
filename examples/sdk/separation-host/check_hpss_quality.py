"""Measure the existing MIT HPSS fixture through installed ABI and saved pairs."""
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

from check_track_session import reject
from hpss_quality import _attack, measure_hpss
from track_import import Timeline, prepare, require
from track_session import save_session
from track_set import TrackSet
from wav_host import export
from measure_hpss import HITS, RATE, SIZE, measure as measure_float, sources


def save_pair(lib, folder, words, origin, channels=1):
    folder.mkdir()
    src, output = folder/"input.wav", folder/"output"
    with wave.open(str(src), "wb") as wav:
        wav.setparams((channels, 2, RATE, SIZE, "NONE", ""))
        wav.writeframes(struct.pack(f"<{SIZE*channels}h", *words))
    export(lib, src, output, origin=origin, block=4093)
    timeline = Timeline(src, origin, None)
    try:
        with prepare(timeline.begin(), output) as pending:
            timeline.commit(pending)
        save_session(timeline, folder/"session")
    finally:
        timeline.close()


def check(lib, root):
    # Quantize each existing reference once, then add integer samples without clipping.
    h, p = ([round(x*32768) for x in part] for part in sources())
    mix = [a+b for a, b in zip(h, p)]
    song = TrackSet(RATE)
    try:
        for i, (key, pcm) in enumerate((("H", h), ("P", p), ("M", mix))):
            save_pair(lib, root/key, pcm, 37+i)
            song.add(key, root/key/"session", 2**54 + 137*i)
        song.set_control("M", "percussive", muted=True)
        song.set_control("H", "percussive", gain=3)
        song.save(root/"set")
    finally:
        song.close()
    song = TrackSet.open(root/"set")
    try:
        args = song, "H", "P", "M", HITS
        report = measure_hpss(*args)
        again = measure_hpss(*args, block=4093)
        for key, value in report.items():
            if key.endswith("_db"):
                require(math.isclose(value, again[key], abs_tol=1e-10), "Block drift")
            else:
                require(value == again[key], "Window drift")
        require(len(report["attacks"]) == 8 and report["frames"] == SIZE, "Short report")
        reject(lambda: measure_hpss(song, "H", "M", "P", HITS))
        reject(lambda: measure_hpss(*args[:4], [239]))
        reject(lambda: measure_hpss(*args[:4], [240, 241]))
        reject(lambda: measure_hpss(*args, checkpoint=Mock(side_effect=[None, InterruptedError])),
               InterruptedError)
        reject(lambda: measure_hpss(*args, checkpoint=lambda: song.move("H", 0)))
    finally:
        song.close()
    ref, delayed = [0.0]*1200, [0.0]*1200
    ref[240], delayed[243] = 1.0, 0.5
    probe = _attack(ref, delayed, 240)
    require(probe["peak_shift_frames"] == 3 and
            all(math.isclose(probe[k], -6.02059991328) for k in
                ("peak_change_db", "first_10ms_energy_change_db")), "Bad peak scale")
    require(_attack(ref, [0.0]*1200, 240)["peak_shift_frames"] is None, "Missing peak")
    # Check agreement with the independent float probe, not an acceptance
    # threshold for separation quality. Both paths use the same installed DLL.
    direct = measure_float(lib)
    deltas = [abs(value-direct[key]) for key, value in report.items() if key.endswith("_db")]
    for i, item in enumerate(report["attacks"]):
        require(item["peak_shift_frames"] == direct["peak_shift_frames"][i], "Peak drift")
        for key in ("peak_change_db", "first_10ms_energy_change_db"):
            deltas.append(abs(item[key]-direct[key][i]))
    report["max_delta_vs_float_db"] = max(deltas)
    require(max(deltas) < 0.001, "Saved metrics diverge from float probe")
    return report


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
