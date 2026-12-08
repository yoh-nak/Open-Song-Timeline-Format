# SPDX-License-Identifier: MIT
"""Use the standalone Portable DSP compressor from Python."""

from array import array
import ctypes
from dataclasses import dataclass
from itertools import islice
import math
import operator
from pathlib import Path
import sys

from portable_dsp_native import PreparedPlanarStream, float_storage, native_size, positive_size


_FLOAT_POINTER = ctypes.POINTER(ctypes.c_float)
_CHANNEL_POINTERS = ctypes.POINTER(_FLOAT_POINTER)


class _Settings(ctypes.Structure):
    _fields_ = [
        ("threshold_db", ctypes.c_double),
        ("ratio", ctypes.c_double),
        ("knee_db", ctypes.c_double),
        ("attack_frames", ctypes.c_size_t),
        ("release_frames", ctypes.c_size_t),
        ("makeup_db", ctypes.c_double),
    ]


@dataclass(frozen=True, slots=True)
class CompressorCurveEvent:
    frame_offset: int
    threshold_db: float
    ratio: float


class _CurveEvent(ctypes.Structure):
    _fields_ = [("frame_offset", ctypes.c_size_t), ("threshold_db", ctypes.c_double), ("ratio", ctypes.c_double)]


class Compressor(PreparedPlanarStream):
    """Own a linked compressor with optional external Float32 detection."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels,
                 threshold_db=0, ratio=1, knee_db=0, attack_frames=0, release_frames=0, makeup_db=0,
                 max_events=0):
        attack_frames = operator.index(attack_frames)
        release_frames = operator.index(release_frames)
        if not (0 <= attack_frames <= 16777216 and 0 <= release_frames <= 16777216):
            raise ValueError("Attack and release must be between 0 and 16777216 frames.")
        max_events = native_size(max_events)
        if max_events > positive_size(max_block_frames):
            raise ValueError("The maximum event count cannot exceed the maximum block size.")
        settings = _Settings(threshold_db, ratio, knee_db, attack_frames, release_frames, makeup_db)
        native_settings = ((ctypes.POINTER(_Settings), ctypes.byref(settings)),)
        if max_events:
            native_settings = ((ctypes.c_size_t, max_events), *native_settings)
        self._events = (_CurveEvent * max_events)()
        super().__init__(library_path, name="compressor sidechain curve" if max_events else "compressor",
                         symbol="compressor", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels,
                         settings=native_settings, create_suffix="create_with_curve" if max_events else "create")
        self._process_sidechain = getattr(self._library, "portable_dsp_c_compressor_process_sidechain", None)
        if self._process_sidechain is not None:
            self._process_sidechain.argtypes = [ctypes.c_void_p, _FLOAT_POINTER, ctypes.c_size_t, ctypes.c_size_t,
                                              _FLOAT_POINTER, ctypes.c_size_t, ctypes.c_size_t]
            self._process_sidechain.restype = ctypes.c_int32
        self._process_sidechain_planar = getattr(self._library, "portable_dsp_c_compressor_process_sidechain_planar", None)
        if self._process_sidechain_planar is not None:
            self._process_sidechain_planar.argtypes = [ctypes.c_void_p, _CHANNEL_POINTERS, _CHANNEL_POINTERS,
                                                     ctypes.c_size_t, ctypes.c_size_t, _CHANNEL_POINTERS, ctypes.c_size_t]
            self._process_sidechain_planar.restype = ctypes.c_int32
        self._process_sidechain_curve = None
        if max_events:
            self._process_sidechain_curve = getattr(
                self._library, "portable_dsp_c_compressor_process_sidechain_curve_planar", None)
            if self._process_sidechain_curve is None:
                self.close()
                raise RuntimeError("The loaded Portable DSP library does not expose the compressor sidechain curve API.")
            self._process_sidechain_curve.argtypes = [
                ctypes.c_void_p, _CHANNEL_POINTERS, _CHANNEL_POINTERS, ctypes.c_size_t, ctypes.c_size_t,
                _CHANNEL_POINTERS, ctypes.c_size_t, ctypes.POINTER(_CurveEvent), ctypes.c_size_t,
            ]
            self._process_sidechain_curve.restype = ctypes.c_int32

    @property
    def supports_sidechain(self):
        """Return whether the library exports the interleaved sidechain call."""
        return self._process_sidechain is not None

    @property
    def supports_sidechain_planar(self):
        """Return whether the library exports the planar sidechain call."""
        return self._process_sidechain_planar is not None

    @property
    def supports_sidechain_curve(self):
        """Return whether the handle was prepared to accept planar sidechain curve events."""
        return self._process_sidechain_curve is not None

    def process_sidechain(self, samples, detector, *, detector_channels=1):
        """Duck a writable interleaved block against a frame-aligned mono or stereo detector."""
        handle = self._open_handle()
        if not self.supports_sidechain:
            raise RuntimeError("The loaded Portable DSP library does not expose interleaved compressor sidechain processing.")
        channels = operator.index(detector_channels)
        if channels not in (1, 2):
            raise ValueError("The detector must be mono or stereo.")
        count, frames, storage = self._float_block(samples)
        if frames > self._max_block_frames:
            raise ValueError("The block exceeds the configured maximum frame count.")
        detector_count, detector_storage = float_storage(detector, allow_readonly=True, expected_count=frames * channels)
        self._check_process_status(
            self._process_sidechain(handle, storage, frames, count, detector_storage, channels, detector_count),
            "Invalid Portable DSP compressor sidechain buffer routing or frame count.",
        )

    def process_sidechain_planar(self, inputs, detector, outputs=None, *, events=()):
        """Duck planar audio against a mono or stereo detector, optionally changing its curve within the block."""
        handle = self._open_handle()
        events = tuple(islice(events, len(self._events) + 1))
        event_count = len(events)
        if event_count and not self.supports_sidechain_curve:
            raise RuntimeError("Prepare the compressor with max_events to use sidechain curve events.")
        if event_count > len(self._events):
            raise ValueError("The event count exceeds the configured maximum.")
        if not event_count and not self.supports_sidechain_planar:
            raise RuntimeError("The loaded Portable DSP library does not expose planar compressor sidechain processing.")
        channels = len(detector)
        if channels not in (1, 2):
            raise ValueError("The detector must have one or two planes.")
        frames, input_ptrs, output_ptrs = self._planar_block(inputs, outputs)
        if frames > self._max_block_frames:
            raise ValueError("The block exceeds the configured maximum frame count.")
        detector_planes = [float_storage(plane, allow_readonly=True, expected_count=frames) for plane in detector]
        detector_ptrs = (_FLOAT_POINTER * channels)(*(storage for _, storage in detector_planes))
        args = handle, input_ptrs, output_ptrs, frames, self._channels, detector_ptrs, channels
        if event_count:
            for index, event in enumerate(events):
                if not isinstance(event, CompressorCurveEvent):
                    raise TypeError("Expected a CompressorCurveEvent.")
                offset = native_size(event.frame_offset)
                if offset >= frames:
                    raise ValueError("Each frame offset must be inside the block.")
                self._events[index] = (offset, event.threshold_db, event.ratio)
            status = self._process_sidechain_curve(*args, self._events, event_count)
        else:
            status = self._process_sidechain_planar(*args)
        self._check_process_status(
            status,
            "Invalid Portable DSP compressor sidechain buffer routing, frame count or curve event.",
        )


if __name__ == "__main__":
    use_sidechain = sys.argv[2:] == ["--sidechain"]
    use_curve = sys.argv[2:] == ["--curve"]
    if len(sys.argv) != 2 and not (use_sidechain or use_curve):
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY [--sidechain|--curve]")
    with Compressor(sys.argv[1], sample_rate_hz=48000, max_block_frames=2, channels=2, ratio=2,
                    threshold_db=20 * math.log10(0.25) if use_curve else 0,
                    max_events=int(use_curve)) as compressor:
        if use_curve:
            music = array("f", [0.5, 0.5]), array("f", [-0.25, -0.25])
            key = (array("f", [1, 1]),)
            output = array("f", [0, 0]), array("f", [0, 0])
            change = CompressorCurveEvent(1, 20 * math.log10(0.0625), 4)
            compressor.process_sidechain_planar(music, key, output, events=(change,))
            print("First block", *(list(plane) for plane in output))
            compressor.process_sidechain_planar(music, key, output)
            print("Next block", *(list(plane) for plane in output))
        elif use_sidechain:
            music = array("f", [0.5, -0.25, 0.5, -0.25])
            key = array("f", [0, -4])
            compressor.process_sidechain(music, key)
            print(list(music))
        else:
            samples = array("f", [4, -2, 0.5, -2])
            compressor.process(samples)
            print(list(samples))
