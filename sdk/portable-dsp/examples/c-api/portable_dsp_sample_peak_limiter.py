# SPDX-License-Identifier: MIT
"""Use sample-peak limiting from standalone Python."""

from array import array
import ctypes
import operator
from pathlib import Path
import sys

from portable_dsp_native import PreparedPlanarStream, load_library, native_size, positive_size


def _release_frames(value):
    frames = operator.index(value)
    if not 0 <= frames <= 16777216:
        raise ValueError("Release must be between 0 and 16777216 frames.")
    return frames


class SamplePeakLimiter(PreparedPlanarStream):
    """Own a linked limiter for writable native Float32 blocks."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels,
                 ceiling_db=0, release_frames=0):
        super().__init__(
            library_path, name="sample-peak limiter", symbol="sample_peak_limiter",
            sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames, channels=channels,
            settings=((ctypes.c_double, ceiling_db), (ctypes.c_size_t, _release_frames(release_frames))),
        )


def max_lookahead_frames(library_path, *, sample_rate_hz, max_block_frames, channels, max_history_bytes) -> int | None:
    """Return the native frame limit, or None if an older ABI 1 library lacks the query."""
    rate = float(sample_rate_hz)
    block_size, channel_count, budget = map(native_size, (max_block_frames, channels, max_history_bytes))
    library = load_library(library_path)
    query = getattr(library, "portable_dsp_c_sample_peak_limiter_max_lookahead_frames", None)
    if query is None:
        return None
    query.argtypes = [ctypes.c_double, ctypes.c_size_t, ctypes.c_size_t, ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t)]
    query.restype = ctypes.c_int32
    limit = ctypes.c_size_t()
    status = query(rate, block_size, channel_count, budget, ctypes.byref(limit))
    if status != 0:
        raise RuntimeError(f"Unexpected Portable DSP status {status}.")
    return limit.value


class LookaheadSamplePeakLimiter(PreparedPlanarStream):
    """Own a linked limiter with explicit startup latency and a drainable tail."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels,
                 lookahead_frames, max_history_bytes, ceiling_db=0, release_frames=0):
        lookahead_frames = operator.index(lookahead_frames)
        if not 1 <= lookahead_frames <= 16777216:
            raise ValueError("Lookahead must be between 1 and 16777216 frames.")
        super().__init__(
            library_path, name="lookahead sample-peak limiter", symbol="sample_peak_limiter",
            sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames, channels=channels,
            create_suffix="create_lookahead",
            settings=((ctypes.c_double, ceiling_db), (ctypes.c_size_t, _release_frames(release_frames)),
                      (ctypes.c_size_t, lookahead_frames), (ctypes.c_size_t, positive_size(max_history_bytes))),
        )
        try:
            self._latency = self._library.portable_dsp_c_sample_peak_limiter_latency_frames
            self._drain = self._library.portable_dsp_c_sample_peak_limiter_drain
        except AttributeError as error:
            self.close()
            raise RuntimeError("The loaded Portable DSP library does not expose the lookahead sample-peak limiter API.") from error
        self._latency.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_size_t)]
        self._latency.restype = ctypes.c_int32
        self._drain.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_float), ctypes.c_size_t,
                                ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t)]
        self._drain.restype = ctypes.c_int32
        self._drain_planar = getattr(self._library, "portable_dsp_c_sample_peak_limiter_drain_planar", None)
        if self._drain_planar is not None:
            channel_pointers = ctypes.POINTER(ctypes.POINTER(ctypes.c_float))
            self._drain_planar.argtypes = [
                ctypes.c_void_p, channel_pointers, ctypes.c_size_t, ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t),
            ]
            self._drain_planar.restype = ctypes.c_int32

    @property
    def supports_planar_drain(self):
        """Return whether the loaded library can drain into separate channels."""
        return self._drain_planar is not None

    @property
    def latency_frames(self):
        """Return the configured startup delay in frames."""
        result = ctypes.c_size_t()
        status = self._latency(self._open_handle(), ctypes.byref(result))
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")
        return result.value

    def drain(self, samples):
        """Write the tail into a caller-owned interleaved buffer and return frames written."""
        handle = self._open_handle()
        count, frames, storage = self._float_block(samples)
        written = ctypes.c_size_t()
        status = self._drain(handle, storage, frames, count, ctypes.byref(written))
        if status == 1:
            raise ValueError("The drain buffer exceeds the configured maximum frame count.")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")
        return written.value

    def drain_planar(self, outputs):
        """Write the pending tail to writable Float32 planes and return frames written."""
        handle = self._open_handle()
        if not self.supports_planar_drain:
            raise RuntimeError("The loaded Portable DSP library does not expose planar limiter draining.")
        capacity, _, output_ptrs = self._planar_block(outputs, None)
        written = ctypes.c_size_t()
        status = self._drain_planar(handle, output_ptrs, capacity, self._channels, ctypes.byref(written))
        if status == 1:
            raise ValueError("Invalid Portable DSP limiter drain buffer routing or frame count.")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")
        return written.value


def _lookahead_example(library):
    with LookaheadSamplePeakLimiter(library, sample_rate_hz=48000, max_block_frames=3, channels=2,
                                    lookahead_frames=2, max_history_bytes=1024) as limiter:
        samples = array("f", [0.5, 0.25, 0.5, -0.25, 4, 2])
        limiter.process(samples)
        tail = array("f", [0] * 4)
        written = limiter.drain(tail)
        print(f"latency {limiter.latency_frames}, tail {written}")
        print(f"prefix {list(samples)}")
        print(f"tail {list(tail)}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[2] == "--lookahead":
        _lookahead_example(sys.argv[1])
    elif len(sys.argv) == 2:
        with SamplePeakLimiter(sys.argv[1], sample_rate_hz=48000, max_block_frames=2,
                               channels=2, release_frames=2) as limiter:
            samples = array("f", [2, -4, 0.25, -0.5])
            limiter.process(samples)
            print(list(samples))
    else:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY [--lookahead]")
