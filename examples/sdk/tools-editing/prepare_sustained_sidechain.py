# SPDX-License-Identifier: MIT
"""Prepare two repeated WAV inputs for a continuous sidechain callback capture."""

from argparse import ArgumentParser
from pathlib import Path
import json

from check_sidechain_callback_clock import fixture, identity, repeated_inputs


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--repeats", type=int, default=32)
    args = parser.parse_args()
    try:
        manifest, files, _ = fixture(args.source)
        repeated = repeated_inputs(manifest, files, args.repeats)
        args.output.mkdir()
        for name, data in repeated.items():
            (args.output / name).write_bytes(data)
        report = {"sourceArchive": manifest["sourceArchive"], "sampleRateHz": manifest["sampleRateHz"],
                  "frames": manifest["frames"] * args.repeats, "fixtureRepeatCount": args.repeats,
                  "files": {name: identity(data) for name, data in repeated.items()}}
        (args.output / "fixture.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    except (AssertionError, OSError, ValueError) as error:
        parser.exit(1, f"Could not prepare sustained inputs: {error}\n")


if __name__ == "__main__":
    main()
