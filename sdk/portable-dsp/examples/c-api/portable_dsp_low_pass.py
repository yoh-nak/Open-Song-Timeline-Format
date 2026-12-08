# SPDX-License-Identifier: MIT
"""Call the Portable DSP one-pole low-pass from an independent Python application."""

from array import array
import ctypes
from pathlib import Path
import sys

from portable_dsp_native import PreparedPlanarStream


class OnePoleLowPass(PreparedPlanarStream):
    """Own one prepared low-pass stream for interleaved or planar Float32 blocks."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels, cutoff_hz):
        super().__init__(library_path, name="low-pass", symbol="low_pass", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels,
                         settings=((ctypes.c_double, cutoff_hz),))
        self._set_cutoff = getattr(self._library, "portable_dsp_c_low_pass_set_cutoff", None)
        if self._set_cutoff is not None:
            self._set_cutoff.argtypes = [ctypes.c_void_p, ctypes.c_double]
            self._set_cutoff.restype = ctypes.c_int32

    @property
    def supports_retune(self):
        """Return whether the loaded library can change cutoff on a prepared stream."""
        return self._set_cutoff is not None

    def set_cutoff(self, cutoff_hz):
        """Apply a new cutoff from the next frame while preserving channel history."""
        handle = self._open_handle()
        if not self.supports_retune:
            raise RuntimeError("The loaded Portable DSP library does not expose low-pass retuning.")
        self._check_process_status(
            self._set_cutoff(handle, cutoff_hz),
            "The cutoff must be positive and below half the prepared sample rate.",
        )


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] != "--retune"):
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY [--retune]")
    with OnePoleLowPass(sys.argv[1], sample_rate_hz=48000, max_block_frames=2, channels=2, cutoff_hz=12000) as low_pass:
        first = array("f", [1, 0])
        tail = array("f", [0, 0, 0, 0])
        low_pass.process(first)
        if len(sys.argv) == 3:
            low_pass.set_cutoff(6000)
        low_pass.process(tail)
        for block in (first, tail):
            print([round(value, 6) for value in block])
