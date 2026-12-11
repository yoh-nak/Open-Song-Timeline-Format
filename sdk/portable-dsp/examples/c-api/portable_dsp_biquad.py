# SPDX-License-Identifier: MIT
"""Call the Portable DSP normalized biquad from an independent Python application."""

from array import array
import ctypes
from pathlib import Path
import sys

from portable_dsp_native import PreparedPlanarStream, load_library


class _Coefficients(ctypes.Structure):
    _fields_ = [(name, ctypes.c_double) for name in ("b0", "b1", "b2", "a1", "a2")]


def _design(library_path, suffix, name, args, invalid):
    library = load_library(library_path)
    try:
        design = getattr(library, f"portable_dsp_c_design_{suffix}")
    except AttributeError as error:
        raise RuntimeError(f"The loaded Portable DSP library does not expose {name} design.") from error
    design.argtypes = [ctypes.c_double] * len(args) + [ctypes.POINTER(_Coefficients)]
    design.restype = ctypes.c_int32
    coefficients = _Coefficients()
    status = design(*args, ctypes.byref(coefficients))
    if status == 1:
        raise ValueError(invalid)
    if status != 0:
        raise RuntimeError(f"Unexpected Portable DSP status {status}.")
    return (coefficients.b0, coefficients.b1, coefficients.b2, coefficients.a1, coefficients.a2)


def design_first_order_high_pass(library_path, *, sample_rate_hz, cutoff_hz):
    """Return five coefficients for a Biquad prepared at the same sample rate."""
    return _design(library_path, "first_order_high_pass", "high-pass", (sample_rate_hz, cutoff_hz),
                   "Expected a stable high-pass cutoff above zero and below Nyquist.")


def design_peaking_eq(library_path, *, sample_rate_hz, center_hz, quality_factor, gain_db):
    """Return a bell EQ's normalized coefficients in b0, b1, b2, a1, a2 order."""
    return _design(library_path, "peaking_eq", "peaking EQ", (sample_rate_hz, center_hz, quality_factor, gain_db),
                   "Expected a stable peaking EQ with a center below Nyquist, positive Q and finite gain.")


def design_notch(library_path, *, sample_rate_hz, center_hz, quality_factor):
    """Return normalized coefficients for a notch centered at center_hz."""
    return _design(library_path, "notch", "notch", (sample_rate_hz, center_hz, quality_factor),
                   "Expected a stable notch with a positive Q and a center above zero and below Nyquist.")


def design_band_pass(library_path, *, sample_rate_hz, center_hz, quality_factor):
    """Return normalized coefficients for a unity-peak band-pass at center_hz."""
    return _design(library_path, "band_pass", "band-pass", (sample_rate_hz, center_hz, quality_factor),
                   "Expected a stable band-pass with a positive Q and a center above zero and below Nyquist.")


def design_low_shelf(library_path, *, sample_rate_hz, center_hz, gain_db):
    """Return normalized coefficients for a monotonic low shelf."""
    return _design(library_path, "low_shelf", "low shelf", (sample_rate_hz, center_hz, gain_db),
                   "Expected a stable low shelf with a center above zero and below Nyquist and finite gain.")


def design_high_shelf(library_path, *, sample_rate_hz, center_hz, gain_db):
    """Return normalized coefficients for a monotonic high shelf."""
    return _design(library_path, "high_shelf", "high shelf", (sample_rate_hz, center_hz, gain_db),
                   "Expected a stable high shelf with a center above zero and below Nyquist and finite gain.")


class Biquad(PreparedPlanarStream):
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
