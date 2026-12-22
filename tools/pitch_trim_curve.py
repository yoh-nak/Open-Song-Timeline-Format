# SPDX-License-Identifier: MIT
"""Preview or save a trimmed, extended or shifted pitch selection without stretching its curve."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import struct
import wave

from pitch_reselect import reselect
from pitch_session import _document, _frames, _json, _require, _runs, _sha, _validate_regions


def validate_points(points, bounds):
    _require(isinstance(points, list) and 2 <= len(points) <= 256
             and all(_frames(p) and -600 <= p[1] <= 600 for p in points)
             and (points[0][0], points[-1][0]) == bounds
             and all(p[0] < q[0] for p, q in zip(points, points[1:])), "invalid-points")


def clip_points(points, bounds, start, end, round_cents):
    validate_points(points, bounds)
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


def extend_points(points, regions, start, end, mode):
    """Only extend a declared mono edge. Never move or discard an old control point."""
    a, b = regions[0][0], regions[-1][1]
    _require(mode in ("hold", "to-zero"), "invalid-extension")
    _require(_frames([start, end]) and 0 <= start <= a < b <= end
             and (start, end) != (a, b), "expected-longer-range")
    _require(len(points) + (start < a) + (end > b) <= 256, "too-many-points")
    expanded = [r.copy() for r in regions]
    result = list(points)
    if start < a:
        _require(regions[0][2] == "mono", "non-mono-edge")
        expanded[0][0] = start
        result.insert(0, [start, points[0][1] if mode == "hold" else 0])
    if end > b:
        _require(regions[-1][2] == "mono", "non-mono-edge")
        expanded[-1][1] = end
        result.append([end, points[-1][1] if mode == "hold" else 0])
    return result, expanded


def trim(source, previous, curve, trusted, start, end, round_cents=False, *, extend=None, slide=None):
    _require(_sha(curve) == trusted, "untrusted-curve")
    edit = _json(curve)
    _require(isinstance(edit, dict) and set(edit) == {"format", "analysisSha256", "points"}
             and edit["format"] == "pitch-curve-v1" and edit["analysisSha256"] == _sha(previous),
             "stale-curve")
    old = _json(previous)
    regions = old["regions"]
    _validate_regions(regions, old["source"]["sampleRateHz"], old["source"]["frames"])
    bounds = regions[0][0], regions[-1][1]
    _require(extend is None or slide is None, "incompatible-options")
    if extend is None:
        left, right = start, end
        if slide is not None:
            a, b = bounds
            _require(_frames([start, end]) and start >= 0 and end-start == b-a
                     and start != a and start < b and end > a, "expected-overlapping-slide")
            _require(end <= old["source"]["frames"], "outside-source")
            left, right = max(start, a), min(end, b)
        points, errors = clip_points(edit["points"], bounds, left, right, round_cents)
        kept = [[max(a, left), min(b, right), kind] for a, b, kind in regions if a < right and left < b]
        if slide is not None:
            # Extend only after clipping. The cut endpoint keeps its rounding error
            # and the opposite endpoint is an exact copy or zero.
            points, kept = extend_points(points, kept, start, end, slide)
    else:
        _require(not round_cents, "incompatible-options")
        validate_points(edit["points"], bounds)
        points, kept = extend_points(edit["points"], regions, start, end, extend)
        errors = ["0", "0"]
    analysis, report = reselect(source, previous, edit["analysisSha256"], kept)
    voiced = [(a, b) for a, b, kind in report["spans"] if kind == "voiced"]
    _require(voiced, "no-voiced-audio")
    # A changed window grid must not make previously protected samples editable.
    for a, b, kind, _ in _runs(old):
        if kind != "voiced":
            _require(not any(i < b and a < j for i, j in voiced), "newly-voiced")
    updated = dict(format=edit["format"], analysisSha256=report["analysisSha256"], points=points)
    data = (json.dumps(updated, indent=2) + "\n").encode()
    report.update(previousCurveSha256=trusted, curveSha256=_sha(data),
                  points=points, endpointErrorCents=errors)
    if extend is not None:
        report["extension"] = extend
    if slide is not None:
        report.update(slide=slide, offsetFrames=start-bounds[0], overlap=[left, right])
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
    mode = parser.add_mutually_exclusive_group()
    parser.add_argument("--round-cents", action="store_true")
    mode.add_argument("--slide", choices=("hold", "to-zero"), help="move an overlapping range of equal length")
    mode.add_argument("--extend", choices=("hold", "to-zero"), help="added audio must be monophonic")
    parser.add_argument("--save", type=Path, help="new folder, omit for preview")
    args = parser.parse_args()
    try:
        analysis, curve, report = trim(args.source, _document(args.analysis), _document(args.curve),
                                       args.trusted, args.start, args.end, args.round_cents,
                                       extend=args.extend, slide=args.slide)
        if args.save:
            save(args.save, analysis, curve)
        print(json.dumps(report))
    except (ValueError, KeyError, TypeError, OSError, EOFError, struct.error, wave.Error, RecursionError) as exc:
        parser.exit(2, f"pitch trim: {exc}\n")
