# SPDX-License-Identifier: MIT
"""Open a reviewed frozen audition directly from OSTFP for a receiving host."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import re
import wave

from ostf_sdk import SdkError
from preset_map_inputs import MAX_MAP

fallback = import_module("check-instrument-preset-map-fallback")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("receipt", type=Path)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--receipt-sha256", required=True, help="SHA-256 recorded at handoff review")
    parser.add_argument("--output", type=Path, help="New file for the selected WAV or native state")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{64}", args.receipt_sha256):
        parser.error("--receipt-sha256 requires a lowercase SHA-256 digest.")
    try:
        report, payload = fallback.open_frozen(
            fallback.read(args.project, fallback.LIMIT), fallback.read(args.receipt, MAX_MAP),
            args.receipt_sha256, fallback.read(args.inventory, fallback.INVENTORY_LIMIT),
        )
        if args.output:
            with args.output.open("xb") as stream:
                stream.write(payload)
        print(json.dumps(report, indent=2))
        return 0
    except (EOFError, KeyError, OSError, TypeError, ValueError, wave.Error) as error:
        code = error.diagnostic.code if isinstance(error, SdkError) else "REFERENCE.PRESET_DIRECT_OPEN_REFUSED"
        print(json.dumps({"status": "refused", "code": code, "cause": str(error),
                          "pointer": error.pointer if isinstance(error, SdkError) else None}))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
