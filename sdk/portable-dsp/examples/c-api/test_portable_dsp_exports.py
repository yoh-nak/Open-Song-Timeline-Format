# SPDX-License-Identifier: MIT
"""Check that every public declaration in the installed C header is loadable."""

import argparse
import ctypes
import json
import re
from pathlib import Path

from portable_dsp_native import load_library


CAPABILITY_IDS = {
    b"gain", b"gain-ramp", b"gain-ramp-planar", b"hard-clip", b"tanh-saturation",
    b"delay", b"delay-planar", b"low-pass", b"low-pass-planar", b"low-pass-retune", b"biquad", b"biquad-planar",
    b"biquad-design-first-order-high-pass",
    b"biquad-design-peaking-eq", b"biquad-design-notch", b"biquad-design-band-pass", b"biquad-design-low-shelf",
    b"biquad-design-high-shelf",
    b"fir", b"fir-planar", b"compressor", b"compressor-planar", b"sample-peak-limiter", b"sample-peak-limiter-planar",
    b"sample-peak-limiter-lookahead", b"sample-peak-limiter-lookahead-planar", b"sample-peak-limiter-lookahead-budget",
    b"compressor-sidechain", b"compressor-sidechain-planar", b"compressor-sidechain-curve-planar", b"compressor-preflight", b"offline-reverb-v1", b"offline-pitch-v1",
    b"sine-voice", b"sine-voice-planar", b"sine-voice-pool", b"sine-voice-pool-planar",
    b"sine-note-choke", b"sine-note-gain",
    b"sine-note-frequency",
}


def read_declarations(header_path):
    header = header_path.read_text(encoding="utf-8")
    declaration_prefix = r"^PORTABLE_DSP_C_API\b"
    declarations = re.findall(
        declaration_prefix + r"\s+[\w*\s]+?\bPORTABLE_DSP_C_CALL\s+(portable_dsp_c_\w+)\s*\(",
        header,
        re.MULTILINE,
    )
    if ("portable_dsp_c_abi_version" not in declarations
            or len(declarations) != len(re.findall(declaration_prefix, header, re.MULTILINE))
            or len(set(declarations)) != len(declarations)):
        raise ValueError("Expected unique Portable DSP C declarations in the installed header.")
    return declarations


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("header", type=Path)
    parser.add_argument("--inventory-json", action="store_true")
    args = parser.parse_args()

    try:
        declarations = read_declarations(args.header)
    except ValueError as error:
        parser.exit(1, str(error) + "\n")
    library = load_library(args.library)
    missing = [name for name in declarations if not hasattr(library, name)]
    if missing:
        parser.exit(1, "Missing Portable DSP C exports: " + ", ".join(missing) + "\n")
    capability_id = library.portable_dsp_c_capability_id
    capability_id.argtypes = [ctypes.c_size_t]
    capability_id.restype = ctypes.c_char_p
    ids = [capability_id(index) for index in range(len(CAPABILITY_IDS))]
    if (set(ids) != CAPABILITY_IDS or capability_id(len(ids)) is not None
            or capability_id(ctypes.c_size_t(-1).value) is not None):
        parser.exit(1, f"Unexpected Portable DSP C capability inventory: {ids!r}\n")
    if args.inventory_json:
        print(json.dumps({"symbols": sorted(declarations), "capabilityIds": sorted(value.decode("ascii") for value in ids)}))
        return
    print(f"Loaded all {len(declarations)} public Portable DSP C symbols from the installed library.")
    print(f"Enumerated {len(ids)} unique Portable DSP C capability IDs.")


if __name__ == "__main__":
    main()
