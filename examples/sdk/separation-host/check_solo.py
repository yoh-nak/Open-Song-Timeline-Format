"""Compare isolated windows with individual source tracks and a one-role WAV."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import os
from pathlib import Path
import struct
import tempfile
from unittest.mock import patch

from check_prepare_cancel import terminal
from check_track_set import make_pair, reject, ORIGIN, FRAMES
from mix_queue import MixQueue
from remix import preview_solo, render
from track_import import Track
from track_set import TrackSet, require


def check(lib, root):
    mono = make_pair(lib, root/"a", 1, False, 37)
    stereo = make_pair(lib, root/"b", 2, True, ORIGIN)
    host = TrackSet(48000)
    folder = root/"set"
    queue = MixQueue(host, folder)
    start, total = ORIGIN-13, FRAMES+103
    try:
        host.add("A", root/"a/session", ORIGIN)
        host.add("B", root/"b/session", ORIGIN+79)
        host.add("copy", root/"a/session", ORIGIN+5)
        host.set_control("A", "percussive", muted=True)
        host.set_control("B", "residual", gain=0.25)
        host.save(folder)
        revision = host.revision
        for name, tracks, channels, lead in (("A", mono, 1, 13), ("B", stereo, 2, 92)):
            for role, samples in tracks.items():
                head = preview_solo(host, name, role, start, 65536, pre_fader=True)
                tail = preview_solo(host, name, role, start+65536, total-65536, pre_fader=True)
                expected = bytearray(8*total)
                for i in range(FRAMES):
                    struct.pack_into("<ff", expected, (lead+i)*8, samples[i*channels],
                                     samples[i*channels+channels-1])
                actual = struct.pack(f"<{total*2}f", *(head.pcm+tail.pcm))
                require(actual == expected and head.start == start and tail.start == start+65536
                        and head.rate == 48000 and head.peak == max(map(abs, head.pcm)), "Solo drift")
        require(preview_solo(host, "A", "percussive", start, 4093).peak == 0, "Ignored mute")
        require(preview_solo(host, "copy", "percussive", start, 65536).peak > 0, "Leaked mute")
        for args in (("unknown", "harmonic", start, 1), ("A", "residual", start, 1),
                     ("A", "harmonic", start, 65537), ("A", "harmonic", 2**64-1, 1)):
            reject(lambda: preview_solo(host, *args))
        reject(lambda: preview_solo(host, "A", "harmonic", start, 1, pre_fader=1))
        others = [(p.clip_id, role, 0) for p in host.placements for role in p.roles
                  if (p.clip_id, role) != ("B", "residual")]
        render(host, root/"solo.wav", start, total, others)
        job = queue.submit(root/"mix.wav", start, total)
        terminal(queue, job)
        reads = []
        read = Track.read

        def observe(track, pos, n):
            reads.append((track.role, pos, n))
            return read(track, pos, n)

        with patch.object(Track, "read", observe):
            part = queue.preview_solo(job, "B", "residual", 4090, 17)
        require(reads == [("residual", ORIGIN+4090-92, 17)], "Read unrelated stem")
        require(part.start == queue.preview(job, 4090, 17).start, "Different mix clock")
        pcm = b"".join(struct.pack(f"<{n*2}f", *queue.preview_solo(job, "B", "residual", pos, n).pcm)
                       for pos, n in ((0, 65536), (65536, total-65536)))
        require(pcm == (root/"solo.wav").read_bytes()[58:], "Gain or channel mismatch")
        reject(lambda: queue.preview_solo(job, "A", "harmonic", total, 1))
        require(host.revision == revision and queue.completed_jobs() == (job,)
                and not job.destination.exists(), "Preview changed host")
        require(host.undo_controls() and host.control("B", "residual").gain == 1, "Undo changed")
        reject(lambda: queue.preview_solo(job, "A", "harmonic", 0, 1))
        require(queue.finish(job) == "stale", "Stale mix published")
    finally:
        queue.close()
        host.close()
    print("Four roles x", total, "frames exact, solo WAV, single read, mute and undo OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
