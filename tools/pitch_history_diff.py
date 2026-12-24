# SPDX-License-Identifier: MIT
"""Read-only comparison of the current pitch history preview with a saved version."""
import argparse
from bisect import bisect_right
from fractions import Fraction
import json
from pathlib import Path
import struct
import subprocess
import tempfile

from pitch_history import validate
from pitch_handoff import reopen
from pitch_session import _document, _json, _require, _sha


def _value(points, frame):
    i = bisect_right(points, frame, key=lambda point: point[0]) - 1
    a, x = points[i]
    if a == frame:
        return Fraction(x)
    b, y = points[i+1]
    return x + Fraction((frame-a)*(y-x), b-a)


def curve_changed(left, right, start, end):
    # Between adjacent knots the difference is linear. Compare exact values at
    # both included endpoints and every interior knot, even in dry spans.
    frames = {start, end-1}
    frames.update(f for f, _ in left + right if start < f < end-1)
    return any(_value(left, f) != _value(right, f) for f in frames)


def compare(source, record, trusted, index, node="node", *, native=None):
    raw = _document(record)
    _require(_sha(raw) == trusted, "untrusted-record")
    versions, cursor = validate(_json(raw))
    _require(type(index) is int and 0 <= index < len(versions), "invalid-index")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        def render(i):
            packet = versions[i].encode()
            handoff, wav = root/f"{i}.json", root/f"{i}.wav"
            handoff.write_bytes(packet)
            receipt = reopen(source, handoff, _sha(packet), node, target=wav, native=native)
            points = _json(_json(packet)["curve"])["points"]
            return receipt, points, wav.read_bytes()

        current = render(cursor)
        other = current if index == cursor else render(index)
        a, left, before = current
        b, right, after = other
        _require(all(a[k] == b[k] for k in ("source", "analysisSha256", "spans", "outputFrames",
                                            "latencyFrames", "tailFrames")), "session-drift")
        # The verified renderer emits canonical mono PCM16 with a 44-byte header.
        rows, candidates = [], []
        offset = 0
        for start, end, kind in a["spans"]:
            lo, hi = 44+2*start, 44+2*end
            _require(before[offset:lo] == after[offset:lo], "outside-span-changed")
            old, new = before[lo:hi], after[lo:hi]
            count = 0
            if old != new:
                _require(kind == "voiced", "dry-span-changed")
                count = sum(x != y for x, y in zip(struct.iter_unpack("<h", old),
                                                   struct.iter_unpack("<h", new)))
                candidates.append([start, end, index])
            rows.append(dict(startFrame=start, endFrameExclusive=end, kind=kind,
                             curveChanged=curve_changed(left, right, start, end),
                             changedPcmFrames=count))
            offset = hi
        _require(before[offset:] == after[offset:], "outside-span-changed")
        return dict(format="pitch-history-diff/1", historySha256=trusted, source=a["source"],
                    analysisSha256=a["analysisSha256"], cursor=cursor, comparedIndex=index,
                    currentWavSha256=a["wavSha256"], comparedWavSha256=b["wavSha256"],
                    spans=rows, restoreCandidates=candidates)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("record", type=Path)
    parser.add_argument("trusted", help="independently retained historySha256")
    parser.add_argument("--index", type=int, required=True)
    parser.add_argument("--node", default="node")
    parser.add_argument("--native", type=Path, help="absolute trusted pitch_pcm path for all replays")
    try:
        print(json.dumps(compare(**vars(parser.parse_args())), indent=2))
    except (ValueError, KeyError, TypeError, OSError, RecursionError, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"pitch history diff: {exc}\n")
