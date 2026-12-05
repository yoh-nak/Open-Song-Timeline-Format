# SPDX-License-Identifier: MIT
"""Render a standalone Portable DSP instrument through Python ctypes."""

from array import array
from collections.abc import Sequence
import ctypes
from dataclasses import dataclass
import math
import operator
from pathlib import Path
import sys

from portable_dsp_native import PreparedHandle


@dataclass(frozen=True, slots=True)
class SineEvent:
    frame_offset: int
    kind: str
    note_id: int
    frequency_hz: float = 0
    linear_gain: float = 0


class _NativeEvent(ctypes.Structure):
    _fields_ = [
        ("frame_offset", ctypes.c_size_t),
        ("kind", ctypes.c_uint32),
        ("note_id", ctypes.c_uint32),
        ("frequency_hz", ctypes.c_double),
        ("linear_gain", ctypes.c_float),
    ]


def _native_event(event, frames):
    if not isinstance(event, SineEvent):
        raise TypeError("Expected a SineEvent.")
    frame = operator.index(event.frame_offset)
    note = operator.index(event.note_id)
    if not 0 <= frame < frames or not 0 <= note <= 0xFFFFFFFF:
        raise ValueError("Expected a frame inside the block and an unsigned 32-bit note ID.")
    frequency = float(event.frequency_hz)
    gain = float(event.linear_gain)
    if event.kind == "note-on" and math.isfinite(frequency) and frequency > 0 and 0 <= gain <= 1:
        return _NativeEvent(frame, 0, note, frequency, gain)
    if event.kind == "note-off" and frequency == 0 and gain == 0:
        return _NativeEvent(frame, 1, note, 0, 0)
    raise ValueError("Expected note-on with positive frequency and gain in [0, 1], or note-off with zero frequency and gain.")


def _bounded_count(value, maximum, label):
    count = operator.index(value)
    if not 0 <= count <= maximum:
        raise ValueError(f"{label} must be between 0 and {maximum}.")
    return count


class SineVoice(PreparedHandle):
    """Own a native monophonic sine voice and render into caller buffers."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels,
                 attack_frames=0, release_frames=0, max_events=256):
        self._capacity = _bounded_count(max_events, 65536, "Event capacity")
        attack = _bounded_count(attack_frames, 16777216, "Attack")
        release = _bounded_count(release_frames, 16777216, "Release")
        super().__init__(
            library_path, name="sine voice", symbol="sine_voice", sample_rate_hz=sample_rate_hz,
            max_block_frames=max_block_frames, channels=channels,
            settings=((ctypes.c_size_t, attack), (ctypes.c_size_t, release), (ctypes.c_size_t, self._capacity)),
        )
        try:
            self._render = self._library.portable_dsp_c_sine_voice_render
            self._events = (_NativeEvent * self._capacity)()
        except AttributeError as error:
            self.close()
            raise RuntimeError("The loaded Portable DSP library does not expose the sine voice API.") from error
        except MemoryError:
            self.close()
            raise
        self._render.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_float), ctypes.c_size_t, ctypes.c_size_t,
                                 ctypes.POINTER(_NativeEvent), ctypes.c_size_t]
        self._render.restype = ctypes.c_int32

    def render(self, output, events=()):
        """Overwrite a writable interleaved Float32 block using ordered SineEvents."""
        handle = self._open_handle()
        samples, frames, storage = self._float_block(output)
        if not isinstance(events, Sequence):
            raise TypeError("Expected a sequence of SineEvents.")
        count = len(events)
        if count > self._capacity:
            raise ValueError("The number of events exceeds this voice's prepared capacity.")
        for index in range(count):
            self._events[index] = _native_event(events[index], frames)
        status = self._render(handle, storage, frames, samples, self._events, count)
        if status == 1:
            raise ValueError("The native sine voice rejected the block or its events.")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    with SineVoice(sys.argv[1], sample_rate_hz=48000, max_block_frames=8, channels=2,
                   attack_frames=4, release_frames=4, max_events=2) as voice:
        samples = array("f", [0] * 16)
        voice.render(samples, (SineEvent(0, "note-on", 7, 12000, 1), SineEvent(4, "note-off", 7)))
        print(list(samples[::2]))
