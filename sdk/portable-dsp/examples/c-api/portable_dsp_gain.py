# SPDX-License-Identifier: MIT
"""Call the standalone Portable DSP gain C ABI with the Python standard library."""

from array import array
import ctypes
from pathlib import Path
import sys


ABI_VERSION = 1
_NATIVE_BYTE_ORDER = "<" if sys.byteorder == "little" else ">"
_FLOAT_FORMATS = {"f", "@f", "=f", _NATIVE_BYTE_ORDER + "f"}


class FixedGain:
    """Load a specific shared library and scale caller-owned Float32 samples."""

    def __init__(self, library_path):
        self._library = ctypes.CDLL(str(Path(library_path).resolve(strict=True)))
        version = self._library.portable_dsp_c_abi_version
        version.argtypes = []
        version.restype = ctypes.c_uint32
        loaded_version = version()
        if loaded_version != ABI_VERSION:
            raise RuntimeError(f"Portable DSP C ABI {loaded_version} does not match required ABI {ABI_VERSION}.")
        self._process = self._library.portable_dsp_c_process_gain
        self._process.argtypes = [ctypes.POINTER(ctypes.c_float), ctypes.c_size_t, ctypes.c_float]
        self._process.restype = ctypes.c_int32

    def apply(self, samples, linear_gain):
        """Apply gain in place to a writable, aligned, contiguous 1-D Float32 buffer."""
        view = memoryview(samples)
        if (view.readonly or not view.c_contiguous or view.ndim != 1
                or view.itemsize != 4 or view.format not in _FLOAT_FORMATS):
            raise TypeError("Expected a writable, contiguous one-dimensional native Float32 buffer.")

        count = len(view)
        storage = (ctypes.c_float * count).from_buffer(view) if count else None
        if storage is not None and ctypes.addressof(storage) % ctypes.alignment(ctypes.c_float):
            raise TypeError("Expected a buffer aligned for native Float32 samples.")

        status = self._process(storage, count, ctypes.c_float(linear_gain))
        if status == 1:
            raise ValueError("Expected a finite Float32 gain.")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    gain = FixedGain(sys.argv[1])
    samples = array("f", [0.5, -0.5, 1, -0.25])
    gain.apply(samples, 0.5)
    print(list(samples))
