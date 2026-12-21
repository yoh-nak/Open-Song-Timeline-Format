# SPDX-License-Identifier: MIT
"""Offline stereo audition for the reference host's selected melodic track."""
import json
import struct
import subprocess

from consumer import Memory


class InstrumentHost(Memory):
    def __init__(self, track, command):
        super().__init__()
        self.track = track
        self.process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.voice = None
        self.pending = []
        self.active = {}
        self.release = []
        try:
            if self.process.stdout.readline(128).split() != [b"ready", b"48000", b"512", b"480"]:
                raise RuntimeError("expected the 48 kHz reference instrument with a 480-frame tail")
        except Exception:
            self.close()
            raise

    def supports(self, feature, scope):
        return (scope.track == self.track and self.process.poll() is None
                and super().supports(feature, scope))

    def start(self, base, scope):
        if self.voice is not None or not self.supports("track-instrument-output", scope):
            raise ValueError("instrument unavailable")
        if base != self.snapshot() or scope != self.selection():
            raise ValueError("stale audition")
        score = json.loads(base.score)
        if score["ppq"] != 480 or score["timeline"]["tempoChanges"] != [{"at": 0, "bpm": 120}]:
            raise ValueError("reference clock requires 480 PPQ and fixed 120 BPM")
        self.cursor = 0
        self.release = []
        self.voice = object()
        return self.voice

    def output(self, token, track, notes):
        if token is None or token is not self.voice or track != self.track or self.pending or self.cursor:
            raise ValueError("wrong instrument or voice")
        # Relative Source Ticks. At 120 BPM, 480 PPQ and 48 kHz each tick is 50 frames.
        events = []
        for note_id, note in enumerate(notes, 1):
            start = note["start"] * 50
            end = start + note["duration"] * 50
            events.extend([(start, note_id, note["pitch"], note["velocity"]),
                           (end, note_id, note["pitch"], 0)])
        self.pending = sorted(events, key=lambda e: (e[0], bool(e[3]), e[1]))

    def block(self, frames, events):
        if not 1 <= frames <= 512 or len(events) > 128:
            raise ValueError("unsupported block")
        message = f"{frames} {len(events)}\n" + "".join("%d %d %d %d\n" % event for event in events)
        self.process.stdin.write(message.encode("ascii"))
        self.process.stdin.flush()
        raw = self.process.stdout.read(frames * 8)
        if len(raw) != frames * 8:
            raise RuntimeError("instrument process failed")
        samples = struct.unpack(f"<{frames * 2}f", raw)
        if samples[:frames] != samples[frames:]:
            raise ValueError("reference stereo channels differ")
        return list(samples[:frames])

    def render(self, frames, block_size=257):
        if self.voice is None or frames < 0 or not 1 <= block_size <= 512:
            raise ValueError("invalid audition render")
        pcm = []
        while frames:
            size = min(frames, block_size)
            events = []
            while self.pending and self.pending[0][0] < self.cursor + size:
                at, key, pitch, velocity = self.pending.pop(0)
                events.append((at - self.cursor, key, pitch, velocity))
                if velocity:
                    self.active[key] = pitch
                else:
                    del self.active[key]
            pcm.extend(self.block(size, events))
            self.cursor += size
            frames -= size
        return pcm

    def stop(self, token):
        if token is None or token is not self.voice:
            raise ValueError("wrong voice")
        self.pending.clear()
        offs = [(0, key, pitch, 0) for key, pitch in self.active.items()]
        self.release = self.block(512, offs)
        self.active.clear()
        self.voice = None

    def close(self):
        try:
            if self.process.poll() is None:
                self.process.stdin.write(b"0 0\n")
                self.process.stdin.close()
                if self.process.wait(timeout=10):
                    raise RuntimeError("instrument termination failed")
        finally:
            if self.process.poll() is None:
                self.process.kill()
                self.process.wait()
            self.process.stdout.close()
