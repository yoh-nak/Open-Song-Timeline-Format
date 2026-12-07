# SPDX-License-Identifier: MIT
"""Use the standalone Portable DSP compressor from Python."""

from array import array
import ctypes
import operator
from pathlib import Path
import sys

from portable_dsp_native import PreparedPlanarStream, float_storage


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


class Compressor(PreparedPlanarStream):
    """Own a linked compressor with optional external Float32 detection."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels,
                 threshold_db=0, ratio=1, knee_db=0, attack_frames=0, release_frames=0, makeup_db=0):
        attack_frames = operator.index(attack_frames)
        release_frames = operator.index(release_frames)
        if not (0 <= attack_frames <= 16777216 and 0 <= release_frames <= 16777216):
            raise ValueError("Attack and release must be between 0 and 16777216 frames.")
        settings = _Settings(threshold_db, ratio, knee_db, attack_frames, release_frames, makeup_db)
        super().__init__(library_path, name="compressor", symbol="compressor", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels,
                         settings=((ctypes.POINTER(_Settings), ctypes.byref(settings)),))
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

    @property
    def supports_sidechain(self):
        """Return whether the library exports the interleaved sidechain call."""
        return self._process_sidechain is not None

    @property
    def supports_sidechain_planar(self):
        """Return whether the library exports the planar sidechain call."""
        return self._process_sidechain_planar is not None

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

    def process_sidechain_planar(self, inputs, detector, outputs=None):
        """Duck channel-separated audio against mono or stereo detector planes. Omit outputs for in-place processing."""
        handle = self._open_handle()
        if not self.supports_sidechain_planar:
            raise RuntimeError("The loaded Portable DSP library does not expose planar compressor sidechain processing.")
        channels = len(detector)
        if channels not in (1, 2):
            raise ValueError("The detector must have one or two planes.")
        frames, input_ptrs, output_ptrs = self._planar_block(inputs, outputs)
        if frames > self._max_block_frames:
            raise ValueError("The block exceeds the configured maximum frame count.")
        detector_planes = [float_storage(plane, allow_readonly=True, expected_count=frames) for plane in detector]
        detector_ptrs = (_FLOAT_POINTER * channels)(*(storage for _, storage in detector_planes))
        self._check_process_status(
            self._process_sidechain_planar(handle, input_ptrs, output_ptrs, frames, self._channels, detector_ptrs, channels),
            "Invalid Portable DSP compressor sidechain buffer routing or frame count.",
        )


if __name__ == "__main__":
    use_sidechain = sys.argv[2:] == ["--sidechain"]
    if len(sys.argv) != 2 and not use_sidechain:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY [--sidechain]")
    with Compressor(sys.argv[1], sample_rate_hz=48000, max_block_frames=2, channels=2, ratio=2) as compressor:
        if use_sidechain:
            music = array("f", [0.5, -0.25, 0.5, -0.25])
            key = array("f", [0, -4])
            compressor.process_sidechain(music, key)
            print(list(music))
        else:
            samples = array("f", [4, -2, 0.5, -2])
            compressor.process(samples)
            print(list(samples))
