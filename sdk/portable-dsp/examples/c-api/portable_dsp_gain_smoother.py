# SPDX-License-Identifier: MIT
"""Process interleaved Float32 gain ramps with the standalone Portable DSP C ABI."""

import ctypes
from dataclasses import dataclass
import operator

from portable_dsp_native import StreamHandle, float_storage, load_library, positive_size


@dataclass(frozen=True, slots=True)
class GainEvent:
    frame_offset: int
    linear_gain: float
    ramp_frames: int = 0


class _NativeEvent(ctypes.Structure):
    _fields_ = [("frame_offset", ctypes.c_size_t), ("linear_gain", ctypes.c_float), ("ramp_frames", ctypes.c_size_t)]


def _optional_symbols(library):
    return tuple(getattr(library, f"portable_dsp_c_gain_smoother_{suffix}", None)
                 for suffix in ("create", "process", "reset", "destroy"))


def supports_gain_smoother(library_path):
    """Return whether this ABI 1 library exposes all four smoother functions."""
    return all(symbol is not None for symbol in _optional_symbols(load_library(library_path)))


class GainSmoother(StreamHandle):
    """Own gain state for one stream. Serialize calls on the handle."""

    def __init__(self, library_path, *, max_block_frames, channels, max_events, initial_gain=1.0):
        self._name = "gain smoother"
        self._channels = positive_size(channels)
        capacity = positive_size(max_block_frames)
        max_events = operator.index(max_events)
        if not 0 <= max_events <= capacity:
            raise ValueError("max_events must be between zero and the maximum block size.")
        self._library = load_library(library_path)
        create, self._process, self._reset, self._destroy = _optional_symbols(self._library)
        if any(symbol is None for symbol in (create, self._process, self._reset, self._destroy)):
            raise RuntimeError("The loaded Portable DSP library does not expose the gain smoother API.")
        pointer = ctypes.c_void_p
        count = ctypes.c_size_t
        create.argtypes = [count, count, count, ctypes.c_float, ctypes.POINTER(pointer)]
        create.restype = ctypes.c_int32
        self._process.argtypes = [pointer, ctypes.POINTER(ctypes.c_float), count, count,
                                  ctypes.POINTER(_NativeEvent), count]
        self._process.restype = ctypes.c_int32
        self._process_planar = getattr(self._library, "portable_dsp_c_gain_smoother_process_planar", None)
        if self._process_planar is not None:
            channel_pointers = ctypes.POINTER(ctypes.POINTER(ctypes.c_float))
            self._process_planar.argtypes = [pointer, channel_pointers, channel_pointers, count, count,
                                             ctypes.POINTER(_NativeEvent), count]
            self._process_planar.restype = ctypes.c_int32
        self._reset.argtypes = [pointer, ctypes.c_float]
        self._reset.restype = ctypes.c_int32
        self._destroy.argtypes = [pointer]
        self._destroy.restype = None

        self._events = (_NativeEvent * max_events)()
        handle = pointer()
        status = create(capacity, self._channels, max_events, initial_gain, ctypes.byref(handle))
        if status == 2:
            raise MemoryError("Portable DSP could not allocate the gain smoother.")
        _check_status(status)
        if not handle:
            raise RuntimeError("Portable DSP did not return a gain smoother handle.")
        self._handle = handle

    @property
    def supports_planar(self):
        """Return whether the loaded library exposes the optional planar symbol."""
        return self._process_planar is not None

    def _load_events(self, events, frames):
        event_count = len(events)
        if event_count > len(self._events):
            raise ValueError("The event count exceeds the configured maximum.")
        for index, event in enumerate(events):
            if not isinstance(event, GainEvent):
                raise TypeError("Expected a GainEvent.")
            offset = operator.index(event.frame_offset)
            duration = operator.index(event.ramp_frames)
            if not 0 <= offset < frames:
                raise ValueError("Each frame offset must be inside the block.")
            # Zero is an immediate step. Other sizes must fit native size_t.
            self._events[index] = (offset, event.linear_gain, positive_size(duration) if duration else 0)
        return event_count

    def process(self, samples, events=()):
        """Apply ordered, block-relative GainEvents to caller-owned samples."""
        handle = self._open_handle()
        count, frames, storage = self._float_block(samples)
        event_count = self._load_events(events, frames)
        _check_status(self._process(handle, storage, frames, count, self._events, event_count))

    def process_planar(self, inputs, outputs=None, *, events=()):
        """Borrow writable Float32 planes. With no outputs, process each plane in place."""
        handle = self._open_handle()
        if not self.supports_planar:
            raise RuntimeError("The loaded Portable DSP library does not expose planar gain smoothing.")
        if len(inputs) != self._channels or (outputs is not None and len(outputs) != self._channels):
            raise ValueError("The caller must supply one plane per channel.")
        source = [float_storage(plane) for plane in inputs]
        destination = source if outputs is None else [float_storage(plane) for plane in outputs]
        frames = source[0][0]
        if any(count != frames for count, _ in (*source, *destination)):
            raise ValueError("All planes must contain the same number of frames.")
        event_count = self._load_events(events, frames)
        pointers = ctypes.POINTER(ctypes.c_float) * self._channels
        input_ptrs = pointers(*(storage for _, storage in source))
        output_ptrs = input_ptrs if outputs is None else pointers(*(storage for _, storage in destination))
        _check_status(self._process_planar(handle, input_ptrs, output_ptrs, frames, self._channels,
                                           self._events, event_count))

    def reset(self, linear_gain=1.0):
        """Cancel any ramp and set the gain used on the next frame."""
        _check_status(self._reset(self._open_handle(), linear_gain))


def _check_status(status):
    if status == 1:
        raise ValueError("Invalid Portable DSP gain smoother configuration, buffer or event.")
    if status != 0:
        raise RuntimeError(f"Unexpected Portable DSP status {status}.")
