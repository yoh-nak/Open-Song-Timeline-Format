"""Compare channel statistics with independent PCM16 WAV reads."""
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
from unittest.mock import Mock, patch

from check_track_set import make_pair, reject, ORIGIN, FRAMES
from track_import import Track
from track_set import TrackSet, require


def words(path):
    with wave.open(str(path), "rb") as src:
        return struct.unpack(f"<{FRAMES*src.getnchannels()}h", src.readframes(FRAMES))


def check(lib, root):
    host = TrackSet(48000)
    try:
        for name, channels, guided in (("A", 1, False), ("B", 2, True)):
            folder = root/name
            make_pair(lib, folder, channels, guided, 37)
            meta = json.loads((folder/"tracks/result.json").read_text())
            scale = meta["pcm16_scale"]
            dry = words(folder/"in.wav")
            a, b = [words(folder/"tracks"/o["file"]) for o in meta["outputs"]]
            clip = host.add(name, folder/"session", 0)
            host.move(name, ORIGIN)
            host.set_control(name, clip.roles[0], muted=True)
            host.set_control(name, clip.roles[1], gain=3)
            for offset, n, block in ((-13, FRAMES+103, 65536), (0, FRAMES, 4093),
                                     (4091, 19, 1), (FRAMES-1, 99, 7)):
                lo, hi = max(0, offset), min(offset+n, FRAMES)
                r = host.measure_reconstruction(name, ORIGIN+offset, n, block=block)
                require((r.start, r.source_start, r.frames, r.rate, len(r.channels)) ==
                        (ORIGIN+lo, 37+lo, hi-lo, 48000, channels), "Wrong measurement clock")
                for ch, stats in enumerate(r.channels):
                    e = [abs(dry[i]/32768 - (a[i]+b[i])/scale)
                         for i in range(lo*channels+ch, hi*channels, channels)]
                    rms = math.sqrt(math.fsum(x*x for x in e)/len(e))
                    require(stats.peak == max(e) and stats.peak_frame == ORIGIN+lo+e.index(max(e))
                            and math.isclose(stats.rms, rms, rel_tol=1e-13)
                            and r.limit == 1/scale+1e-7 and stats.over_limit == 0, "Wrong error")
                    if offset == -13:
                        print(name, ch, stats, "limit", r.limit)
        for key, pos, n, block in (("?", ORIGIN, 1, 1), ("B", 0, 1, 1),
                                   ("B", ORIGIN, 4, 65537), ("B", 2**64-1, 2, 1)):
            reject(lambda: host.measure_reconstruction(key, pos, n, block=block))
        def measure(callback):
            return host.measure_reconstruction("B", ORIGIN, 8, block=4, checkpoint=callback)

        cancel = Mock(side_effect=[None, InterruptedError])
        reject(lambda: measure(cancel), InterruptedError)
        require(cancel.call_count == 2, "Missed cancellation")
        reject(lambda: measure(lambda: host.move("A", 0)))
        read = Track._read_pcm16

        def damaged(track, pos, n):
            data = read(track, pos, n)
            if track.role == "residual" and pos == 41:
                data[3] = 12345
            return data

        with patch.object(Track, "_read_pcm16", damaged):
            left, right = measure(lambda: None).channels
            require(left.over_limit == 0 and right.over_limit == 1 and
                    right.peak_frame == ORIGIN+5, "Missed right-channel error")
        require(measure(lambda: None).channels[1].over_limit == 0, "Retry failed")
    finally:
        host.close()
    print("PCM16 reference, clipping to placement, cancellation and injected error OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
