# SPDX-License-Identifier: MIT
"""Shared loader and buffer validation for the standalone ctypes examples."""

import ctypes
from pathlib import Path
import sys


ABI_VERSION = 1
_NATIVE_BYTE_ORDER = "<" if sys.byteorder == "little" else ">"
_FLOAT_FORMATS = {"f", "@f", "=f", _NATIVE_BYTE_ORDER + "f"}


def load_library(library_path):
    library = ctypes.CDLL(str(Path(library_path).resolve(strict=True)))
    version = library.portable_dsp_c_abi_version
    version.argtypes = []
    version.restype = ctypes.c_uint32
    loaded_version = version()
    if loaded_version != ABI_VERSION:
        raise RuntimeError(f"Portable DSP C ABI {loaded_version} does not match required ABI {ABI_VERSION}.")
    return library


def float_storage(samples):
    view = memoryview(samples)
    if (view.readonly or not view.c_contiguous or view.ndim != 1
            or view.itemsize != 4 or view.format not in _FLOAT_FORMATS):
        raise TypeError("Expected a writable, contiguous one-dimensional native Float32 buffer.")
    count = len(view)
    storage = (ctypes.c_float * count).from_buffer(view) if count else None
    if storage is not None and ctypes.addressof(storage) % ctypes.alignment(ctypes.c_float):
        raise TypeError("Expected a buffer aligned for native Float32 samples.")
    return count, storage
