# SPDX-License-Identifier: MIT
"""Preview selected pitch-history-diff/1 spans after verifying the comparison again."""
import argparse
import json
from pathlib import Path
import struct
import subprocess
import wave

from pitch_history import step
from pitch_history_diff import compare
from pitch_session import _document, _frames, _json, _require, _sha


def restore(source, record, trusted, report, folder, *, index, spans, node="node", native=None):
    raw = _document(report)
    saved = _json(raw)
    _require(isinstance(saved, dict) and saved.get("format") == "pitch-history-diff/1",
             "invalid-comparison")
    _require(saved.get("historySha256") == trusted and type(index) is int
             and saved.get("comparedIndex") == index, "stale-comparison")
    _require(isinstance(spans, list) and 1 <= len(spans) <= 40 and all(_frames(s) for s in spans),
             "invalid-selection")
    _require(len(set(map(tuple, spans))) == len(spans), "duplicate-selection")
    fresh = compare(source, record, trusted, index, node, native=native)
    # JSON object order is immaterial. Preserve type distinctions such as false vs 0.
    _require(json.dumps(saved, sort_keys=True) == json.dumps(fresh, sort_keys=True),
             "comparison-mismatch")
    plan = [[a, b, index] for a, b in sorted(spans)]
    _require(all(row in fresh["restoreCandidates"] for row in plan), "not-a-candidate")
    # step rechecks both immutable bindings and publishes one new preview directory.
    result = step("restore-many", source, record, trusted, folder, plan=plan, node=node, native=native)
    result.update(comparisonSha256=_sha(raw), previousHistorySha256=trusted, restored=plan)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("record", type=Path)
    parser.add_argument("trusted", help="historySha256 retained independently of the report")
    parser.add_argument("report", type=Path)
    parser.add_argument("folder", type=Path, help="new preview folder")
    parser.add_argument("--index", type=int, required=True, help="expected zero-based donor version")
    parser.add_argument("--span", dest="spans", type=int, nargs=2, action="append", required=True,
                        metavar=("START", "END"), help="exact candidate [start, end), repeat to combine")
    parser.add_argument("--node", default="node")
    parser.add_argument("--native", type=Path, help="absolute trusted pitch_pcm path for all replays")
    try:
        print(json.dumps(restore(**vars(parser.parse_args())), indent=2))
    except (ValueError, KeyError, TypeError, OSError, RecursionError, struct.error, wave.Error,
            subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"pitch restore diff: {exc}")
