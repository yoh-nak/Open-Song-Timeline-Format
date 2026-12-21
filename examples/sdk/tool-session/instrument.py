# SPDX-License-Identifier: MIT
"""Offline stereo audition for the reference host's selected melodic track."""
from fractions import Fraction
import struct
import subprocess

from consumer import Memory
from ostf_sdk import read_core_source_frame_positions
from session import LIMIT


def scheduled_events(score, scope, notes, rate):
    """Measure from the exact selection origin. Round each shared edge only once."""
    edges = {scope.start}
    gates = []
    for key, note in enumerate(notes, 1):
        start = scope.start + note["start"]
        end = start + note["duration"]
        if not scope.start <= start < end <= scope.end:
            raise ValueError("gate outside selection")
        edges.update((start, end))
        gates.append((start, end, key, note["pitch"], note["velocity"]))
    positions = read_core_source_frame_positions(score, sorted(edges), rate, LIMIT, 100000)
    exact = {p.source_tick: Fraction(int(p.numerator), int(p.denominator)) for p in positions}
    frames = {tick: round(position - exact[scope.start]) for tick, position in exact.items()}
    events = []
    for start, end, key, pitch, velocity in gates:
        if frames[start] == frames[end]:
            raise ValueError("note collapses at the selected sample rate")
        events.extend([(frames[start], key, pitch, velocity), (frames[end], key, pitch, 0)])
    return sorted(events, key=lambda e: (e[0], bool(e[3]), e[1]))


class InstrumentHost(Memory):
    def __init__(self, track, command, rate=48000):
        super().__init__()
        if type(rate) is not int or rate not in (44100, 48000, 96000):
            raise ValueError("unsupported audition rate")
        self.track = track
        self.rate = rate
        self.tail = rate // 100
        self.process = subprocess.Popen([*command, str(rate)], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.voice = None
        self.pending = []
        self.active = {}
        self.release = []
        try:
            if self.process.stdout.readline(128) != f"ready {rate} 512 {self.tail}\n".encode():
                raise RuntimeError("instrument clock, block size or release mismatch")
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
        self.source, self.selection_at_start = base.score, scope
        self.cursor = 0
        self.release = []
        self.voice = object()
        return self.voice

    def output(self, token, track, notes):
        if token is None or token is not self.voice or track != self.track or self.pending or self.cursor:
            raise ValueError("wrong instrument or voice")
        self.pending = scheduled_events(self.source, self.selection_at_start, notes, self.rate)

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
        while len(self.release) < self.tail + 32:
            self.release.extend(self.block(512, []))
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
