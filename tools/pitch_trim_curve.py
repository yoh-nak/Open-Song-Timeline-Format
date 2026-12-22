# SPDX-License-Identifier: MIT
"""Preview or save a shorter source-frame pitch selection without stretching its curve."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import struct
import wave

from pitch_reselect import reselect
from pitch_session import _document, _frames, _json, _require, _runs, _sha, _validate_regions


def clip_points(points, bounds, start, end, round_cents):
    _require(isinstance(points, list) and 2 <= len(points) <= 256
             and all(_frames(p) and -600 <= p[1] <= 600 for p in points)
             and (points[0][0], points[-1][0]) == bounds
             and all(p[0] < q[0] for p, q in zip(points, points[1:])), "invalid-points")
    _require(_frames([start, end]) and bounds[0] <= start < end <= bounds[1]
             and (start, end) != bounds, "expected-shorter-range")

    def at(frame):
        for (a, x), (b, y) in zip(points, points[1:]):
            if a <= frame <= b:
                return x + Fraction((frame-a)*(y-x), b-a)
        raise ValueError("outside-curve")

    left, right = at(start), at(end)
    errors = [round(v)-v for v in (left, right)]
    _require(round_cents or not any(errors), "fractional-endpoint")
    inner = [p for p in points if start < p[0] < end]
    return [[start, round(left)], *inner, [end, round(right)]], [str(e) for e in errors]


def trim(source, previous, curve, trusted, start, end, round_cents=False):
    _require(_sha(curve) == trusted, "untrusted-curve")
    edit = _json(curve)
    _require(isinstance(edit, dict) and set(edit) == {"format", "analysisSha256", "points"}
             and edit["format"] == "pitch-curve-v1" and edit["analysisSha256"] == _sha(previous),
             "stale-curve")
    old = _json(previous)
    regions = old["regions"]
    _validate_regions(regions, old["source"]["sampleRateHz"], old["source"]["frames"])
    bounds = regions[0][0], regions[-1][1]
    points, errors = clip_points(edit["points"], bounds, start, end, round_cents)
    kept = [[max(a, start), min(b, end), kind] for a, b, kind in regions if a < end and start < b]
    analysis, report = reselect(source, previous, edit["analysisSha256"], kept)
    voiced = [(a, b) for a, b, kind in report["spans"] if kind == "voiced"]
    _require(voiced, "no-voiced-audio")
    # A shorter window grid must not make previously protected samples editable.
    for a, b, kind, _ in _runs(old):
        if kind != "voiced":
            _require(not any(i < b and a < j for i, j in voiced), "newly-voiced")
    updated = dict(format=edit["format"], analysisSha256=report["analysisSha256"], points=points)
    data = (json.dumps(updated, indent=2) + "\n").encode()
    report.update(previousCurveSha256=trusted, curveSha256=_sha(data),
                  points=points, endpointErrorCents=errors)
    return analysis, data, report


def save(folder, analysis, curve):
    folder.mkdir()
    for name, content in (("analysis.json", analysis), ("curve.json", curve)):
        with (folder / name).open("xb") as stream:
            stream.write(content)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("analysis", type=Path)
    parser.add_argument("curve", type=Path)
    parser.add_argument("trusted", help="curveSha256 from the prior trusted render receipt")
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    parser.add_argument("--round-cents", action="store_true")
    parser.add_argument("--save", type=Path, help="new folder, omit for preview")
    args = parser.parse_args()
    try:
        analysis, curve, report = trim(args.source, _document(args.analysis), _document(args.curve),
                                       args.trusted, args.start, args.end, args.round_cents)
        if args.save:
            save(args.save, analysis, curve)
        print(json.dumps(report))
    except (ValueError, KeyError, TypeError, OSError, EOFError, struct.error, wave.Error, RecursionError) as exc:
        parser.exit(2, f"pitch trim: {exc}\n")
