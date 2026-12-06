# SPDX-License-Identifier: MIT
"""Check that every public declaration in the installed C header is loadable."""

import argparse
import re
from pathlib import Path

from portable_dsp_native import load_library


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("header", type=Path)
    args = parser.parse_args()

    header = args.header.read_text(encoding="utf-8")
    declaration_prefix = r"^PORTABLE_DSP_C_API\b"
    declarations = re.findall(
        declaration_prefix + r"\s+[\w*\s]+?\bPORTABLE_DSP_C_CALL\s+(portable_dsp_c_\w+)\s*\(",
        header,
        re.MULTILINE,
    )
    if ("portable_dsp_c_abi_version" not in declarations
            or len(declarations) != len(re.findall(declaration_prefix, header, re.MULTILINE))
            or len(set(declarations)) != len(declarations)):
        parser.exit(1, "Expected unique Portable DSP C declarations in the installed header.\n")
    library = load_library(args.library)
    missing = [name for name in declarations if not hasattr(library, name)]
    if missing:
        parser.exit(1, "Missing Portable DSP C exports: " + ", ".join(missing) + "\n")
    print(f"Loaded all {len(declarations)} public Portable DSP C symbols from the installed library.")


if __name__ == "__main__":
    main()
