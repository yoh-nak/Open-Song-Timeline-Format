# SPDX-License-Identifier: MIT
"""Shared loader and buffer validation for the standalone ctypes examples."""

import ctypes
import operator
from pathlib import Path
import sys


ABI_VERSION = 1
_NATIVE_BYTE_ORDER = "<" if sys.byteorder == "little" else ">"
_FLOAT_FORMATS = {"f", "@f", "=f", _NATIVE_BYTE_ORDER + "f"}
_SIZE_MAX = ctypes.c_size_t(-1).value


def load_library(library_path):
    library = ctypes.CDLL(str(Path(library_path).resolve(strict=True)))
    version = library.portable_dsp_c_abi_version
    version.argtypes = []
    version.restype = ctypes.c_uint32
    loaded_version = version()
    if loaded_version != ABI_VERSION:
        raise RuntimeError(f"Portable DSP C ABI {loaded_version} does not match required ABI {ABI_VERSION}.")
    return library


def float_storage(samples, *, allow_readonly=False, expected_count=None, max_count=None):
    view = memoryview(samples)
    if ((view.readonly and not allow_readonly) or not view.c_contiguous or view.ndim != 1
            or view.itemsize != 4 or view.format not in _FLOAT_FORMATS):
        access = "" if allow_readonly else "writable, "
        raise TypeError(f"Expected a {access}contiguous one-dimensional native Float32 buffer.")
    count = len(view)
    if max_count is not None and count > max_count:
        raise ValueError("The block exceeds the configured maximum frame count.")
    if expected_count is not None and count != expected_count:
        raise ValueError("The detector and program must have the same frame count.")
    if not count:
        return 0, None
    buffer_type = ctypes.c_float * count
    storage = buffer_type.from_buffer_copy(view) if view.readonly else buffer_type.from_buffer(view)
    if ctypes.addressof(storage) % ctypes.alignment(ctypes.c_float):
        raise TypeError("Expected a buffer aligned for native Float32 samples.")
    return count, storage


def native_size(value):
    count = operator.index(value)
    if not 0 <= count <= _SIZE_MAX:
        raise ValueError("Expected a nonnegative native size.")
    return count


def positive_size(value):
    count = operator.index(value)
    if not 1 <= count <= _SIZE_MAX:
        raise ValueError("Frame and channel counts must be positive native sizes.")
    return count


class StatelessSaturation:
    """Internal Float32 binding shared by the two standalone saturation effects."""

    def __init__(self, library_path, *, symbol, name):
        self._library = load_library(library_path)
        try:
            self._process = getattr(self._library, symbol)
        except AttributeError as error:
            raise RuntimeError(f"The loaded Portable DSP library does not expose the {name} API.") from error
        self._process.argtypes = [ctypes.POINTER(ctypes.c_float), ctypes.c_size_t,
                                  ctypes.c_float, ctypes.c_float, ctypes.c_float]
        self._process.restype = ctypes.c_int32

    def apply(self, samples, *, drive=1, ceiling=1, mix=1):
        """Change writable contiguous Float32 samples in place."""
        count, storage = float_storage(samples)
        status = self._process(storage, count, drive, ceiling, mix)
        if status == 1:
            raise ValueError("Expected finite samples, drive in [0, 64], ceiling in (0, 16] and mix in [0, 1].")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")


class StreamHandle:
    """Shared lifecycle and buffer contract for an owned C handle."""

    def _open_handle(self):
        if self._handle is None:
            raise RuntimeError(f"The Portable DSP {self._name} is closed.")
        return self._handle

    def _float_block(self, samples):
        count, storage = float_storage(samples)
        frames, remainder = divmod(count, self._channels)
        if remainder:
            raise ValueError("The sample count must be a multiple of the channel count.")
        return count, frames, storage

    def _planar_block(self, inputs, outputs):
        if len(inputs) != self._channels or (outputs is not None and len(outputs) != self._channels):
            raise ValueError("The caller must supply one plane per channel.")
        source = [float_storage(plane, allow_readonly=outputs is not None, max_count=self._max_block_frames)
                  for plane in inputs]
        destination = source if outputs is None else [
            float_storage(plane, max_count=self._max_block_frames) for plane in outputs
        ]
        frames = source[0][0]
        if any(count != frames for count, _ in (*source, *destination)):
            raise ValueError("All planes must contain the same number of frames.")
        pointers = ctypes.POINTER(ctypes.c_float) * self._channels
        input_ptrs = pointers(*(storage for _, storage in source))
        output_ptrs = input_ptrs if outputs is None else pointers(*(storage for _, storage in destination))
        return frames, input_ptrs, output_ptrs

    def close(self):
        if self._handle is not None:
            self._destroy(self._handle)
            self._handle = None

    def __copy__(self):
        raise TypeError(f"A Portable DSP {self._name} handle cannot be copied.")

    def __deepcopy__(self, memo):
        return self.__copy__()

    def __enter__(self):
        self._open_handle()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()


class PreparedHandle(StreamHandle):
    """Internal owner of a sample-rate-dependent C processor."""

    def __init__(self, library_path, *, name, symbol, sample_rate_hz, max_block_frames,
                 channels, settings, create_suffix="create"):
        self._name = name
        self._channels = positive_size(channels)
        self._handle = None
        capacity = positive_size(max_block_frames)
        self._max_block_frames = capacity
        self._library = load_library(library_path)
        try:
            create = getattr(self._library, f"portable_dsp_c_{symbol}_{create_suffix}")
            self._reset = getattr(self._library, f"portable_dsp_c_{symbol}_reset")
            self._destroy = getattr(self._library, f"portable_dsp_c_{symbol}_destroy")
        except AttributeError as error:
            raise RuntimeError(f"The loaded Portable DSP library does not expose the {name} API.") from error

        create.argtypes = [ctypes.c_double, ctypes.c_size_t, ctypes.c_size_t,
                           *(setting_type for setting_type, _ in settings),
                           ctypes.POINTER(ctypes.c_void_p)]
        create.restype = ctypes.c_int32
        self._reset.argtypes = [ctypes.c_void_p]
        self._reset.restype = ctypes.c_int32
        self._destroy.argtypes = [ctypes.c_void_p]
        self._destroy.restype = None

        handle = ctypes.c_void_p()
        status = create(sample_rate_hz, capacity, self._channels, *(value for _, value in settings), ctypes.byref(handle))
        if status == 1:
            raise ValueError(f"Invalid Portable DSP {name} configuration.")
        if status == 2:
            raise MemoryError(f"Portable DSP could not allocate the {name}.")
        if status != 0 or not handle:
            raise RuntimeError(f"Portable DSP {name} creation failed with status {status}.")
        self._handle = handle

    def reset(self):
        """Clear history and keep the stream configuration."""
        status = self._reset(self._open_handle())
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")


class PreparedStream(PreparedHandle):
    """Internal owner of an in-place interleaved C processor."""

    def __init__(self, library_path, *, name, symbol, sample_rate_hz, max_block_frames,
                 channels, settings, create_suffix="create"):
        super().__init__(library_path, name=name, symbol=symbol, sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels, settings=settings,
                         create_suffix=create_suffix)
        try:
            self._process = getattr(self._library, f"portable_dsp_c_{symbol}_process")
        except AttributeError as error:
            self.close()
            raise RuntimeError(f"The loaded Portable DSP library does not expose the {name} API.") from error
        self._process.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_float), ctypes.c_size_t, ctypes.c_size_t]
        self._process.restype = ctypes.c_int32

    def process(self, samples):
        """Process a writable native interleaved Float32 block in place."""
        handle = self._open_handle()
        count, frames, storage = self._float_block(samples)
        self._check_process_status(
            self._process(handle, storage, frames, count),
            "The block exceeds the configured maximum frame count or the stream needs a reset.",
        )

    def _check_process_status(self, status, invalid_message):
        if status == 1:
            raise ValueError(invalid_message)
        if status == 4:
            raise ArithmeticError(f"The Portable DSP {self._name} rejected a non-finite or out-of-range sample.")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")


class PreparedPlanarStream(PreparedStream):
    """Internal owner of a C processor with optional planar processing."""

    def __init__(self, library_path, *, symbol, **options):
        super().__init__(library_path, symbol=symbol, **options)
        self._process_planar = getattr(self._library, f"portable_dsp_c_{symbol}_process_planar", None)
        if self._process_planar is not None:
            channel_pointers = ctypes.POINTER(ctypes.POINTER(ctypes.c_float))
            self._process_planar.argtypes = [
                ctypes.c_void_p, channel_pointers, channel_pointers, ctypes.c_size_t, ctypes.c_size_t,
            ]
            self._process_planar.restype = ctypes.c_int32

    @property
    def supports_planar(self):
        """Return whether the loaded library exposes the optional planar entry point."""
        return self._process_planar is not None

    def process_planar(self, inputs, outputs=None):
        """Process Float32 planes, copying read-only inputs when outputs are supplied."""
        handle = self._open_handle()
        if not self.supports_planar:
            raise RuntimeError(f"The loaded Portable DSP library does not expose planar {self._name} processing.")
        frames, input_ptrs, output_ptrs = self._planar_block(inputs, outputs)
        self._check_process_status(
            self._process_planar(handle, input_ptrs, output_ptrs, frames, self._channels),
            f"Invalid Portable DSP {self._name} buffer routing or frame count.",
        )
