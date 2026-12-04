# SPDX-License-Identifier: MIT
"""Own one Portable DSP fixed delay from Python using only the standard library."""

from array import array
import ctypes
import operator
from pathlib import Path
import sys

from portable_dsp_native import float_storage, load_library


_SIZE_MAX = ctypes.c_size_t(-1).value


class FixedDelay:
    """Own one stream. Use a context manager or explicitly close the handle."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels, delay_frames):
        counts = tuple(map(operator.index, (max_block_frames, channels, delay_frames)))
        if any(not 1 <= count <= _SIZE_MAX for count in counts):
            raise ValueError("Delay frame and channel counts must be positive native sizes.")
        self._channels = counts[1]
        self._library = load_library(library_path)
        try:
            create = self._library.portable_dsp_c_delay_create
            self._process = self._library.portable_dsp_c_delay_process
            self._reset = self._library.portable_dsp_c_delay_reset
            self._destroy = self._library.portable_dsp_c_delay_destroy
        except AttributeError as error:
            raise RuntimeError("The loaded Portable DSP library does not expose the delay API.") from error

        create.argtypes = [ctypes.c_double, ctypes.c_size_t, ctypes.c_size_t, ctypes.c_size_t,
                           ctypes.POINTER(ctypes.c_void_p)]
        create.restype = ctypes.c_int32
        self._process.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_float), ctypes.c_size_t, ctypes.c_size_t]
        self._process.restype = ctypes.c_int32
        self._reset.argtypes = [ctypes.c_void_p]
        self._reset.restype = ctypes.c_int32
        self._destroy.argtypes = [ctypes.c_void_p]
        self._destroy.restype = None

        handle = ctypes.c_void_p()
        status = create(sample_rate_hz, *counts, ctypes.byref(handle))
        if status == 1:
            raise ValueError("Invalid Portable DSP delay configuration.")
        if status == 2:
            raise MemoryError("Portable DSP could not allocate the delay.")
        if status != 0 or not handle:
            raise RuntimeError(f"Portable DSP delay creation failed with status {status}.")
        self._handle = handle

    def _open_handle(self):
        if self._handle is None:
            raise RuntimeError("The Portable DSP delay is closed.")
        return self._handle

    def process(self, samples):
        """Replace a writable interleaved Float32 block with its delayed output."""
        handle = self._open_handle()
        count, storage = float_storage(samples)
        frames, remainder = divmod(count, self._channels)
        if remainder:
            raise ValueError("The sample count must be a multiple of the channel count.")
        status = self._process(handle, storage, frames, count)
        if status == 1:
            raise ValueError("The block exceeds the configured maximum frame count.")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")

    def reset(self):
        """Clear delay history and keep the stream configuration."""
        status = self._reset(self._open_handle())
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")

    def close(self):
        if self._handle is not None:
            self._destroy(self._handle)
            self._handle = None

    def __copy__(self):
        raise TypeError("A Portable DSP delay handle cannot be copied.")

    def __deepcopy__(self, memo):
        return self.__copy__()

    def __enter__(self):
        self._open_handle()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    with FixedDelay(sys.argv[1], sample_rate_hz=48000, max_block_frames=3, channels=2, delay_frames=2) as delay:
        for block in (array("f", [1, -1]), array("f", [2, -2, 3, -3, 4, -4])):
            delay.process(block)
            print(list(block))
