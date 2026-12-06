# SPDX-License-Identifier: MIT
"""Render a standalone Portable DSP instrument through Python ctypes."""

from array import array
from collections.abc import Sequence
import ctypes
from dataclasses import dataclass
from itertools import count
import math
import operator
from pathlib import Path
import sys

from portable_dsp_native import PreparedHandle, load_library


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


class _NativePoolSettings(ctypes.Structure):
    _fields_ = [(name, ctypes.c_size_t) for name in
                ("attack_frames", "release_frames", "max_voices", "max_events", "max_storage_bytes")]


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
    if event.kind == "note-gain" and frequency == 0 and 0 <= gain <= 1:
        return _NativeEvent(frame, 3, note, 0, gain)
    if event.kind == "note-frequency" and math.isfinite(frequency) and frequency > 0 and gain == 0:
        return _NativeEvent(frame, 4, note, frequency, 0)
    if frequency == 0 and gain == 0:
        if event.kind == "note-off":
            return _NativeEvent(frame, 1, note, 0, 0)
        if event.kind == "note-choke":
            return _NativeEvent(frame, 2, note, 0, 0)
    raise ValueError("Expected note-on with positive frequency and gain in [0, 1], "
                     "note-gain with zero frequency and gain in [0, 1], "
                     "note-frequency with positive frequency and zero gain, "
                     "or note-off or note-choke with zero frequency and gain.")


def _bounded_count(value, maximum, label):
    count = operator.index(value)
    if not 0 <= count <= maximum:
        raise ValueError(f"{label} must be between 0 and {maximum}.")
    return count


class _SineInstrument(PreparedHandle):
    def __init__(self, library_path, *, name, symbol, sample_rate_hz, max_block_frames, channels, capacity, settings):
        self._capacity = capacity
        super().__init__(library_path, name=name, symbol=symbol, sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels, settings=settings)

        try:
            self._render = getattr(self._library, f"portable_dsp_c_{symbol}_render")
            self._events = (_NativeEvent * self._capacity)()
        except AttributeError as error:
            self.close()
            raise RuntimeError(f"The loaded Portable DSP library does not expose the {name} API.") from error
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
            raise ValueError("The number of events exceeds the prepared capacity.")
        for index in range(count):
            self._events[index] = _native_event(events[index], frames)
        status = self._render(handle, storage, frames, samples, self._events, count)
        if status == 1:
            raise ValueError(f"The native {self._name} rejected the block or its events.")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")


class SineVoice(_SineInstrument):
    """Own a native monophonic sine voice and render into caller buffers."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels,
                 attack_frames=0, release_frames=0, max_events=256):
        capacity = _bounded_count(max_events, 65536, "Event capacity")
        attack = _bounded_count(attack_frames, 16777216, "Attack")
        release = _bounded_count(release_frames, 16777216, "Release")
        super().__init__(library_path, name="sine voice", symbol="sine_voice", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels, capacity=capacity,
                         settings=((ctypes.c_size_t, attack), (ctypes.c_size_t, release), (ctypes.c_size_t, capacity)))


class SineVoicePool(_SineInstrument):
    """Own a fixed-capacity native voice pool and route note IDs into it."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels, max_voices,
                 max_storage_bytes, attack_frames=0, release_frames=0, max_events=256):
        capacity = _bounded_count(max_events, 65536, "Event capacity")
        attack = _bounded_count(attack_frames, 16777216, "Attack")
        release = _bounded_count(release_frames, 16777216, "Release")
        size_limit = ctypes.c_size_t(-1).value
        voices = _bounded_count(max_voices, size_limit, "Voice capacity")
        storage = _bounded_count(max_storage_bytes, size_limit, "Native storage budget")
        settings = _NativePoolSettings(attack, release, voices, capacity, storage)
        super().__init__(library_path, name="sine voice pool", symbol="sine_voice_pool", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels, capacity=capacity,
                         settings=((ctypes.POINTER(_NativePoolSettings), ctypes.byref(settings)),))


def supports_note_choke(library_path, *, voice_pool=False):
    """Probe an isolated two-frame render with the selected installed instrument."""
    return _supports_sine_event(library_path, voice_pool, SineEvent(1, "note-choke", 7), (0, 0))


def supports_note_gain(library_path, *, voice_pool=False):
    """Check whether the isolated note reaches the specified nonzero gain."""
    return _supports_sine_event(library_path, voice_pool, SineEvent(1, "note-gain", 7, linear_gain=.25), (0, .25))


def supports_note_frequency(library_path, *, voice_pool=False):
    """Check whether the note keeps its phase and advances at the new frequency."""
    expected = (0, .5, math.sqrt(.125))
    return _supports_sine_event(library_path, voice_pool, SineEvent(1, "note-frequency", 7, 6000), expected)


def sine_event_capabilities(library_path, *, voice_pool=False, backend=None):
    """Report optional event kinds for one loaded instrument family."""
    if backend is None:
        backend = load_library(library_path)
    capability_id = getattr(backend, "portable_dsp_c_capability_id", None)
    if capability_id is None:
        return {
            "note_choke": supports_note_choke(library_path, voice_pool=voice_pool),
            "note_gain": supports_note_gain(library_path, voice_pool=voice_pool),
            "note_frequency": supports_note_frequency(library_path, voice_pool=voice_pool),
        }

    capability_id.argtypes = [ctypes.c_size_t]
    capability_id.restype = ctypes.c_char_p
    ids = set()
    for index in count():
        identifier = capability_id(index)
        if identifier is None:
            break
        ids.add(identifier)
    family = b"sine-voice-pool" if voice_pool else b"sine-voice"
    has_family = family in ids
    return {
        "note_choke": has_family and b"sine-note-choke" in ids,
        "note_gain": has_family and b"sine-note-gain" in ids,
        "note_frequency": has_family and b"sine-note-frequency" in ids,
    }


def _supports_sine_event(library_path, voice_pool, event, expected):
    prepare = SineVoicePool if voice_pool else SineVoice
    pool_settings = {"max_voices": 1, "max_storage_bytes": 4096} if voice_pool else {}
    samples = array("f", [99]) * len(expected)
    with prepare(library_path, sample_rate_hz=48000, max_block_frames=len(expected), channels=1,
                 max_events=2, **pool_settings) as voice:
        events = (SineEvent(0, "note-on", 7, 12000, .5), event)
        try:
            voice.render(samples, events)
        except ValueError:
            return False
    return all(math.isclose(actual, target, rel_tol=0, abs_tol=1e-6)
               for actual, target in zip(samples, expected, strict=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    with SineVoice(sys.argv[1], sample_rate_hz=48000, max_block_frames=8, channels=2,
                   attack_frames=4, release_frames=4, max_events=2) as voice:
        samples = array("f", [0] * 16)
        voice.render(samples, (SineEvent(0, "note-on", 7, 12000, 1), SineEvent(4, "note-off", 7)))
        print(list(samples[::2]))
