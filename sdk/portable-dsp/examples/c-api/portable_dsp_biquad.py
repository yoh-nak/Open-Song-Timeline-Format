# SPDX-License-Identifier: MIT
"""Call the Portable DSP normalized biquad from an independent Python application."""

from array import array
import ctypes
from pathlib import Path
import sys

from portable_dsp_native import PreparedStream, load_library


class _Coefficients(ctypes.Structure):
    _fields_ = [(name, ctypes.c_double) for name in ("b0", "b1", "b2", "a1", "a2")]


def design_first_order_high_pass(library_path, *, sample_rate_hz, cutoff_hz):
    """Return five coefficients for a Biquad prepared at the same sample rate."""
    library = load_library(library_path)
    try:
        design = library.portable_dsp_c_design_first_order_high_pass
    except AttributeError as error:
        raise RuntimeError("The loaded Portable DSP library does not expose high-pass design.") from error
    design.argtypes = [ctypes.c_double, ctypes.c_double, ctypes.POINTER(_Coefficients)]
    design.restype = ctypes.c_int32
    coefficients = _Coefficients()
    status = design(sample_rate_hz, cutoff_hz, ctypes.byref(coefficients))
    if status == 1:
        raise ValueError("Expected a stable high-pass cutoff above zero and below Nyquist.")
    if status != 0:
        raise RuntimeError(f"Unexpected Portable DSP status {status}.")
    return (coefficients.b0, coefficients.b1, coefficients.b2, coefficients.a1, coefficients.a2)


class Biquad(PreparedStream):
    """Own one prepared biquad filter with normalized coefficients."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels, coefficients):
        values = tuple(coefficients)
        if len(values) != 5:
            raise ValueError("Expected five normalized biquad coefficients in order b0, b1, b2, a1, a2.")
        settings = _Coefficients(*values)
        super().__init__(library_path, name="biquad", symbol="biquad", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels,
                         settings=((ctypes.POINTER(_Coefficients), ctypes.byref(settings)),))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    with Biquad(sys.argv[1], sample_rate_hz=48000, max_block_frames=4, channels=1,
                coefficients=(0.25, 0.5, 0.25, -0.5, 0.25)) as biquad:
        for block in (array("f", [1, 0]), array("f", [0, 0, 0, 0])):
            biquad.process(block)
            print(list(block))
