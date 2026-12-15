# SPDX-License-Identifier: MIT
"""Verify equivalent OSTFP live imports at two observed host block partitions."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
from struct import iter_unpack

from ostf_sdk import SDK_VERSION, SdkError

live = import_module("replay-native-sidechain-live-import")


def process_window(report, files, phase):
    start, end = report["playback"]["captures"][phase]["captureFrameRange"]
    return files[f"{phase}-process.f32le"][8 * start:8 * end]


def compare(left, right):
    a, a_files = live.replay(left)
    b, b_files = live.replay(right)
    if (a["host"] != b["host"] or a["clock"] != b["clock"] or a["hostStartFrame"] != b["hostStartFrame"]
            or any(a_files[name] != b_files[name] for name in ("source.ostfp", "receipt.json", *live.native.INPUT_NAMES))):
        raise ValueError("The recordings must use the same host build, exact OSTFP, preparation and placement.")
    if "blocks" not in a or "blocks" not in b:
        raise ValueError("Both recordings must include a master block observation.")
    if "playback" not in a or "playback" not in b:
        raise ValueError("Both recordings must include process captures for the block comparison.")

    def agreement(first, second):
        peak = max(abs(x - y) for (x,), (y,) in zip(iter_unpack("<f", first), iter_unpack("<f", second), strict=True))
        if peak > live.native.routing_check.checker.TOLERANCE:
            raise ValueError("The recordings differ by more than the Float32 reference tolerance.")
        return {"byteIdentical": first == second, "maxAbsoluteError": peak}

    phases = {}
    for phase in live.native.PHASES:
        first, second = a["blocks"][phase], b["blocks"][phase]
        if first["windowPartitions"] == second["windowPartitions"]:
            raise ValueError(f"{phase}: the observed master window partitions are identical.")
        phases[phase] = {
            "blocks": [first, second],
            "master": agreement(a_files[f"{phase}-master.f32le"], b_files[f"{phase}-master.f32le"]),
            "process": agreement(process_window(a, a_files, phase), process_window(b, b_files, phase)),
        }
    return {"format": "OSTF-NativeSidechainLiveBlockComparison-1", "sdkVersion": SDK_VERSION,
            "host": a["host"], "clock": a["clock"], "source": a["inputs"]["source.ostfp"], "phases": phases}, {
        "first": a_files, "second": b_files,
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Directory containing first and second capture folders")
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        result, recordings = compare(args.directory / "first", args.directory / "second")
        if args.retain is not None:
            args.retain.mkdir()
            for group, files in recordings.items():
                destination = args.retain / group
                destination.mkdir()
                for name, data in files.items():
                    (destination / name).write_bytes(data)
    except (AttributeError, KeyError, OSError, TypeError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not compare live host blocks: {error}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
