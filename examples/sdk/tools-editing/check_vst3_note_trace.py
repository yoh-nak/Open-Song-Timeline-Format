"""Compare VST3 process-boundary events from two renders of the same project."""

from argparse import ArgumentParser
import json
from pathlib import Path

from check_stacked_note_daw import read_vst3_capture as read_capture


def compare(offline, playback):
    """Match activation traces as an unordered collection while preserving event order within each."""
    unmatched = list(playback)
    missing = []
    for expected in offline:
        index = next((i for i, candidate in enumerate(unmatched) if candidate["events"] == expected["events"]), None)
        if index is None:
            missing.append(expected)
        else:
            unmatched.pop(index)
    return {
        "status": "mismatch" if missing or unmatched else "matched",
        "offline": offline,
        "playback": playback,
        "diagnostics": (
            [{"code": "vst3-trace-missing-in-playback", "sha256": capture["sha256"]} for capture in missing]
            + [{"code": "vst3-trace-extra-in-playback", "sha256": capture["sha256"]} for capture in unmatched]
        ),
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--offline", type=Path, nargs="+", required=True)
    parser.add_argument("--playback", type=Path, nargs="+", required=True)
    parser.add_argument("--sample-rate", type=int, required=True)
    parser.add_argument("--project-end-frame", type=int,
                        help="Compare from the first event at project frame zero to this exclusive end on the activation clock.")
    args = parser.parse_args()
    try:
        if args.sample_rate <= 0:
            raise ValueError("Expected a positive sample rate.")
        if len(set(args.offline)) != len(args.offline) or len(set(args.playback)) != len(args.playback):
            raise ValueError("A trace path may appear only once per render.")
        report = compare([read_capture(path, args.sample_rate, project_end=args.project_end_frame)
                          for path in args.offline],
                         [read_capture(path, args.sample_rate, project_end=args.project_end_frame)
                          for path in args.playback])
    except (OSError, ValueError, OverflowError) as exc:
        report = {"status": "invalid", "diagnostics": [{"code": "invalid-vst3-trace", "reason": str(exc)}]}
    print(json.dumps(report, indent=2))
    return int(report["status"] != "matched")


if __name__ == "__main__":
    raise SystemExit(main())
