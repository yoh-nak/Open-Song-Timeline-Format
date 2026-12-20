# SPDX-License-Identifier: MIT
"""Offline pitch session v1. Analysis and edit files are independent of render output."""

import argparse
from bisect import bisect_right
import hashlib
import json
import math
from pathlib import Path
import struct
import tempfile
import wave

from pcm16_wav import _open_pcm_wav
from portable_dsp_analysis import ENGINE, analyze_pcm_window
from portable_dsp_shift_wav import _publish


def _require(ok, reason):
    if not ok:
        raise ValueError(reason)


def _unique(items):
    obj = dict(items)
    _require(len(obj) == len(items), "duplicate-key")
    return obj


def _json(raw):
    _require(len(raw) <= 1048576, "document-too-large")
    return json.loads(raw, object_pairs_hook=_unique, parse_constant=lambda _: _require(False, "nonfinite"))


def _document(path):
    with open(path, "rb") as stream:
        return stream.read(1048577)


def _sha(raw):
    return hashlib.sha256(raw).hexdigest()


def _frames(pair):
    return isinstance(pair, list) and len(pair) == 2 and all(type(x) is int for x in pair)


def _validate_regions(regions, rate, total):
    _require(isinstance(regions, list) and 1 <= len(regions) <= 64, "invalid-regions")
    previous = None
    for part in regions:
        _require(isinstance(part, list) and len(part) == 3 and _frames(part[:2]), "invalid-region")
        a, b, kind = part
        _require(0 <= a < b <= total and (previous is None or previous == a), "gap-or-overlap")
        _require(kind in ("mono", "unvoiced"), "unsupported-source")
        previous = b
    _require(previous - regions[0][0] <= 2 * rate, "range-too-long")


def _positions(a, b, rate):
    width = 4 * math.ceil(rate / 80)
    if b - a >= width:
        last = b - width
        for i in range(a, last, width // 4):
            yield i, i + width
        yield last, b


def _analyze(x, identity, regions):
    rate = identity["sampleRateHz"]
    origin = regions[0][0]
    windows = []
    for a, b, kind in regions:
        if kind == "mono":
            for i, j in _positions(a, b, rate):
                block = [v / 32768 for v in x[i-origin:j-origin]]
                windows.append(analyze_pcm_window(block, sample_rate_hz=rate, start_frame=i))
    return dict(format="pitch-analysis-v1", source=identity, regions=regions, windows=windows)


def _runs(analysis):
    """The union of unreliable windows stays dry. Never bridge holes."""
    rate = analysis["source"]["sampleRateHz"]
    windows = iter(analysis["windows"])
    for a, b, kind in analysis["regions"]:
        if kind == "unvoiced":
            yield a, b, kind, []
            continue
        valid, gaps = [], []
        for i, j in _positions(a, b, rate):
            row = next(windows, None)
            _require(isinstance(row, dict) and row.get("engine") == ENGINE and row["channel"] == 0
                     and row["resultVersion"] == 1 and row["sampleRateHz"] == rate
                     and row["startFrame"] == i and row["endFrameExclusive"] == j
                     and row["minHz"] == 80 and row["maxHz"] == 1000, "invalid-window")
            hz, q = row["pitchHz"], row["periodicity"]
            if hz is not None:
                _require(type(hz) in (float, int) and 80 <= hz <= 1000
                         and type(q) in (float, int) and 0 <= q <= 1 and row["reason"] is None,
                         "invalid-measurement")
            if hz is None or q < 0.95:
                if gaps and gaps[-1][1] >= i:
                    gaps[-1][1] = j
                else:
                    gaps.append([i, j])
            else:
                valid.append(((i+j)//2, hz))
        cursor = a
        for left, right in gaps + [[b, b]]:
            if cursor < left:
                points = [p for p in valid if cursor <= p[0] < left]
                if points and left - cursor >= 4 * math.ceil(rate / 80):
                    yield cursor, left, "voiced", points
                else:
                    yield cursor, left, "undetected", []
            if left < right:
                yield left, right, "undetected", []
            cursor = right
    _require(not list(windows), "extra-windows")


def _linear(points, frame):
    i = bisect_right(points, (frame, math.inf))
    if i == 0 or i == len(points):
        return points[0 if i == 0 else -1][1]
    a, x = points[i-1]
    b, y = points[i]
    return x + (y - x) * (frame - a) / (b - a)


def _shift(x, origin, a, b, contour, curve, rate):
    # Accumulate only the requested phase difference. Two adjacent source
    # cycles crossfade at phase wraps, while the input modulation remains.
    def sample(t):
        t = min(b - 1, max(a, t))
        if t == b - 1:
            return x[b - 1 - origin]
        j = int(t) - origin
        return x[j] + (x[j+1] - x[j]) * (t - int(t))

    phase = 0.0
    for frame in range(a, b):
        period = rate / _linear(contour, frame)
        dry = x[frame-origin]
        distance = min(frame - a, b - 1 - frame)
        weight = max(0.0, min(1.0, (distance / period - 1) / 2))
        if weight:
            ahead = sample(frame + phase * period)
            behind = sample(frame - (1 - phase) * period)
            wet = ahead + (behind - ahead) * phase
            yield round(dry + weight * (wet - dry))
        else:
            yield dry
        phase = (phase + (2 ** (_linear(curve, frame) / 1200) - 1) / period) % 1


def _render(x, analysis, raw_hash, edit):
    identity = analysis["source"]
    rate = identity["sampleRateHz"]
    a, b = analysis["regions"][0][0], analysis["regions"][-1][1]
    _require(isinstance(edit, dict) and set(edit) == {"format", "analysisSha256", "points"}
             and edit["format"] == "pitch-curve-v1" and edit["analysisSha256"] == raw_hash, "stale-curve")
    points = edit["points"]
    _require(isinstance(points, list) and 2 <= len(points) <= 256
             and all(_frames(p) and -600 <= p[1] <= 600 for p in points)
             and points[0][0] == a and points[-1][0] == b
             and all(l[0] < r[0] for l, r in zip(points, points[1:])), "invalid-points")
    curve = list(map(tuple, points))
    y = list(x)
    spans = []
    for start, stop, state, contour in _runs(analysis):
        spans.append([start, stop, state])
        if contour:
            y[start-a:stop-a] = _shift(x, a, start, stop, contour, curve, rate)
    _require(any(s[2] == "voiced" for s in spans), "no-voiced-audio")
    return struct.pack(f"<{len(y)}h", *y), spans


def _session(source, analysis_path, *, regions=None, curve=None, destination=None):
    # Validate and render from the exact bytes that were hashed, even if
    # the host later replaces the file at the supplied path.
    with tempfile.TemporaryDirectory() as folder:
        snapshot = Path(folder) / "original.wav"
        digest = hashlib.sha256()
        with open(source, "rb") as src, snapshot.open("xb") as out:
            while block := src.read(65536):
                digest.update(block)
                out.write(block)
        with _open_pcm_wav(snapshot, (2,)) as (wav, _, channels, rate):
            _require(channels == 1 and 16000 <= rate <= 48000, "unsupported-wav")
            total = wav.getnframes()
            identity = dict(sha256=digest.hexdigest(), sampleRateHz=rate, frames=total)
            if curve is not None:
                raw = _document(analysis_path)
                analysis = _json(raw)
                _require(isinstance(analysis, dict) and set(analysis) == {"format", "source", "regions", "windows"}
                         and analysis["format"] == "pitch-analysis-v1" and analysis["source"] == identity
                         and isinstance(analysis["windows"], list), "stale-analysis")
                regions = analysis["regions"]
            _validate_regions(regions, rate, total)
            a, b = regions[0][0], regions[-1][1]
            wav.setpos(a)
            x = struct.unpack(f"<{b-a}h", wav.readframes(b-a))
            if curve is None:
                analysis = _analyze(x, identity, regions)
                raw = (json.dumps(analysis, indent=2, allow_nan=False) + "\n").encode()
                with open(analysis_path, "xb") as out:
                    out.write(raw)
                return dict(analysisSha256=_sha(raw), source=identity, spans=[list(r[:3]) for r in _runs(analysis)])
            edit = _document(curve)
            pcm, spans = _render(x, analysis, _sha(raw), _json(edit))
            result = dict(format="pitch-render-v1", analysisSha256=_sha(raw), curveSha256=_sha(edit),
                          source=identity, startFrame=a, endFrameExclusive=b, frameCount=b-a,
                          sampleRateHz=rate, outputFrames=total, latencyFrames=0, tailFrames=0,
                          selectionSha256=_sha(pcm), spans=spans)
            _publish(wav, destination, result, pcm)
            with open(destination, "rb") as output:
                result["wavSha256"] = hashlib.file_digest(output, "sha256").hexdigest()
            return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("analyze", "render"):
        command = commands.add_parser(action)
        command.add_argument("source")
        command.add_argument("analysis_path")
        if action == "analyze":
            command.add_argument("regions", help='JSON [[startFrame,endFrameExclusive,"mono"|"unvoiced"],...]')
        else:
            command.add_argument("curve")
            command.add_argument("destination")
    args = vars(parser.parse_args())
    try:
        if args.pop("action") == "analyze":
            args["regions"] = _json(args["regions"])
        print(json.dumps(_session(**args), allow_nan=False))
    except (ValueError, KeyError, TypeError, OSError, EOFError, struct.error, wave.Error, RecursionError) as exc:
        parser.exit(2, f"pitch session: {exc}\n")
