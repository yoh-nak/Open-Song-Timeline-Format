# SPDX-License-Identifier: MIT
"""Own one Portable DSP fixed delay from Python using only the standard library."""

from array import array
import ctypes
from pathlib import Path
import sys

from portable_dsp_native import PreparedStream, positive_size


class FixedDelay(PreparedStream):
    """Own one stream. Use a context manager or explicitly close the handle."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels, delay_frames):
        super().__init__(library_path, name="delay", symbol="delay", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels,
                         settings=((ctypes.c_size_t, positive_size(delay_frames)),))
        self._process_planar = getattr(self._library, "portable_dsp_c_delay_process_planar", None)
        if self._process_planar is not None:
            channel_pointers = ctypes.POINTER(ctypes.POINTER(ctypes.c_float))
            self._process_planar.argtypes = [
                ctypes.c_void_p, channel_pointers, channel_pointers, ctypes.c_size_t, ctypes.c_size_t,
            ]
            self._process_planar.restype = ctypes.c_int32

    @property
    def supports_planar(self):
        """Return whether the loaded library exposes the optional planar delay."""
        return self._process_planar is not None

    def process_planar(self, inputs, outputs=None):
        """Borrow writable Float32 planes. Omit outputs to write in place."""
        handle = self._open_handle()
        if not self.supports_planar:
            raise RuntimeError("The loaded Portable DSP library does not expose planar delay processing.")
        frames, input_ptrs, output_ptrs = self._planar_block(inputs, outputs)
        status = self._process_planar(handle, input_ptrs, output_ptrs, frames, self._channels)
        if status == 1:
            raise ValueError("Invalid Portable DSP delay buffer routing or frame count.")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    with FixedDelay(sys.argv[1], sample_rate_hz=48000, max_block_frames=3, channels=2, delay_frames=2) as delay:
        for block in (array("f", [1, -1]), array("f", [2, -2, 3, -3, 4, -4])):
            delay.process(block)
            print(list(block))
