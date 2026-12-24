"""Check time-aligned A/B windows against the original PCM16 bytes."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import os
from pathlib import Path
import struct
import tempfile
import wave
from unittest.mock import patch

from check_prepare_cancel import terminal
from check_track_set import make_pair, reject, ORIGIN, FRAMES
from mix_queue import MixQueue
from remix import compare_solo
from track_set import TrackSet, require


def check(lib, root):
    folder = root/"set"
    host = TrackSet(48000)
    start, total = ORIGIN-13, FRAMES+103
    expected = {}
    try:
        for name, channels, origin, lead in (("A", 1, 37, 13), ("B", 2, ORIGIN, 92)):
            tracks = make_pair(lib, root/name, channels, channels == 2, origin)
            path = root/name/"in.wav"
            with wave.open(str(path), "rb") as reader:
                raw = reader.readframes(FRAMES)
            dry = [0.0]*(total*2)
            for i, frame in enumerate(struct.iter_unpack("<"+"h"*channels, raw)):
                dry[2*(lead+i):2*(lead+i+1)] = [frame[0]/32768, frame[-1]/32768]
            expected[name] = tuple(dry), tracks, channels, lead
            host.add(name, root/name/"session", 0)
            host.move(name, start+lead)
            path.write_bytes(b"replaced input")
        host.set_control("A", "harmonic", muted=True)
        host.set_control("B", "residual", gain=0.25)
        host.save(folder)
    finally:
        host.close()
    host = TrackSet.open(folder)
    queue = MixQueue(host, folder)
    try:
        job = queue.submit(root/"mix.wav", start, total)
        terminal(queue, job)
        for name, (dry, tracks, channels, lead) in expected.items():
            for role, samples in tracks.items():
                solo = bytearray(8*total)
                for i in range(FRAMES):
                    struct.pack_into("<ff", solo, (lead+i)*8, samples[i*channels],
                                     samples[i*channels+channels-1])
                for pos, n in ((0, 65536), (65536, total-65536), (4090, 17), (total-5, 5)):
                    ab = queue.compare_solo(job, name, role, pos, n, pre_fader=True)
                    require(ab.source.pcm == dry[2*pos:2*(pos+n)] and
                            ab.source.peak == max(map(abs, ab.source.pcm)), "Original changed")
                    require(struct.pack(f"<{2*n}f", *ab.solo.pcm) == solo[8*pos:8*(pos+n)],
                            "Wrong solo")
                    for side in (ab.source, ab.solo):
                        require((side.start, side.frames, side.rate) == (start+pos, n, 48000),
                                "Clock drift")
        ab = compare_solo(host, "A", "harmonic", start, 65536)
        require(ab.source.peak > 0 and ab.solo.peak == 0, "Mute affected original")
        reject(lambda: queue.compare_solo(job, "A", "residual", 0, 1))
        reject(lambda: queue.compare_solo(job, "A", "harmonic", total, 1))
        reject(lambda: compare_solo(host, "A", "harmonic", start, 65537))
        with patch("track_set.samples", side_effect=OSError("source read failure")):
            reject(lambda: queue.compare_solo(job, "B", "residual", 92, 17), OSError)
        retry = queue.compare_solo(job, "B", "residual", 92, 17)
        require(retry.source.pcm == expected["B"][0][184:218] and not job.destination.exists(), "Retry failed")
        host.move("A", 0)
        reject(lambda: queue.compare_solo(job, "B", "residual", 0, 1))
        require(queue.finish(job) == "stale", "Published stale mix")
    finally:
        queue.close()
        host.close()
    print("Four aligned comparisons x", total, "frames, reopen, mute, retry and stale OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
