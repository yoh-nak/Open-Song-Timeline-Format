# SPDX-License-Identifier: MIT
"""Replace or shift the cent offset of one verified voiced span and create a new preview."""
import argparse
from fractions import Fraction
import json
import os
from pathlib import Path
import struct
import subprocess
import tempfile
import wave

from pitch_handoff import encode, preview, reopen
from pitch_session import _document, _frames, _json, _require, _sha


def _integer_at(curve, frame):
    for (a, x), (b, y) in zip(curve, curve[1:]):
        if a <= frame <= b:
            value = x + Fraction((frame-a)*(y-x), b-a)
            _require(value.denominator == 1, "fractional-guard")
            return int(value)
    raise ValueError("missing-guard")


def _restore_points(points, spans):
    """Compose sorted, verified replacements before testing guards and the point budget."""
    last = points[-1][0]
    result = []

    def append(curve, a, b):
        # Both ends here are included. Keep the terminal curve knot at last.
        if a > b:
            return
        result.append([a, _integer_at(curve, a)])
        result.extend([i, v] for i, v in curve if a < i < b)
        if b > a:
            result.append([b, _integer_at(curve, b)])

    cursor = points[0][0]
    groups = []
    for start, end, donor in spans:
        if groups and groups[-1][1] == start and groups[-1][2] == donor:
            groups[-1][1] = end
        else:
            groups.append([start, end, donor])
    for start, end, donor in groups:
        append(points, cursor, start-1)
        append(donor, start, end if end == last else end-1)
        cursor = end
    if cursor < last:
        append(points, cursor, last)
    _require(len(result) <= 256, "too-many-points")
    return result


def replace_span(points, start, end, cents, *, relative=False, donor=None):
    """Preserve the old linear function at every integer frame outside [start, end)."""
    _require(type(cents) is int and -600 <= cents <= 600, "invalid-cents")
    first, last = points[0][0], points[-1][0]
    _require(_frames([start, end]) and first <= start < end <= last, "invalid-span")

    if donor is not None:
        return _restore_points(points, [(start, end, donor)])
    if relative and cents == 0:
        return [list(point) for point in points]

    kept = {i: v for i, v in points if i < start or i >= end}
    if start > first:
        kept[start-1] = _integer_at(points, start-1)
    if end < last:
        kept[end] = _integer_at(points, end)
    final = end if end == last else end-1
    if relative:
        # At an internal cut, end belongs to the next span. The last
        # editable sample must be anchored at end-1, not at end.
        kept.update((i, v+cents) for i, v in points if start < i < final)
        kept[start] = _integer_at(points, start) + cents
        kept[final] = _integer_at(points, final) + cents
        _require(all(-600 <= value <= 600 for value in kept.values()), "shift-out-of-range")
    else:
        kept[start] = kept[final] = cents
    _require(len(kept) <= 256, "too-many-points")
    return [[i, kept[i]] for i in sorted(kept)]


def revise(source, handoff, trusted, start, end, cents, folder, node="node", *, relative=False):
    mode = "relative" if relative else "replace"
    result = revise_many(source, handoff, trusted, [[start, end, cents, mode]], folder, node)
    result.pop("edits")
    result.update(revisedFrames=[start, end], cents=cents)
    if relative:
        result["relative"] = True
    return result


def ordered_edits(edits):
    _require(isinstance(edits, list) and 1 <= len(edits) <= 40, "invalid-edit-count")
    for row in edits:
        _require(isinstance(row, list) and len(row) == 4 and _frames(row[:2])
                 and 0 <= row[0] < row[1] and row[3] in ("relative", "replace"), "invalid-edit")
        _require(type(row[2]) is int and -600 <= row[2] <= 600, "invalid-cents")
    ordered = sorted(edits, key=lambda row: row[0])
    _require(all(x[1] <= y[0] for x, y in zip(ordered, ordered[1:])), "overlapping-edits")
    return ordered


def revise_many(source, handoff, trusted, edits, folder, node="node", *, native=None):
    """Verify once, then render a single proposal from the immutable source."""
    edits = ordered_edits(edits)
    return _revise(source, handoff, trusted, edits, folder, node, native=native)


def restore_span(source, handoff, trusted, span, donor, folder, node, *, native=None):
    _require(isinstance(span, list) and len(span) == 2 and _frames(span), "invalid-span")
    return _revise(source, handoff, trusted, [[*span, 0, "restore"]], folder, node, {0: donor}, native=native)


def restore_many(source, handoff, trusted, plan, versions, folder, node, *, native=None):
    _require(isinstance(plan, list) and 1 <= len(plan) <= 40, "invalid-edit-count")
    edits, donors = [], {}
    for row in plan:
        _require(isinstance(row, list) and len(row) == 3 and _frames(row[:2])
                 and 0 <= row[0] < row[1], "invalid-span")
        index = row[2]
        _require(type(index) is int and 0 <= index < len(versions), "invalid-index")
        donors[index] = versions[index].encode()
        edits.append([*row, "restore"])
    edits.sort(key=lambda row: row[0])
    _require(all(x[1] <= y[0] for x, y in zip(edits, edits[1:])), "overlapping-edits")
    return _revise(source, handoff, trusted, edits, folder, node, donors, native=native)


def _revise(source, handoff, trusted, edits, folder, node, donors=None, *, native=None):
    raw = _document(handoff)
    _require(_sha(raw) == trusted, "untrusted-handoff")
    with tempfile.TemporaryDirectory(dir=folder.parent) as tmp:
        stage = Path(tmp)
        saved, before = stage/"old.json", stage/"before.wav"
        saved.write_bytes(raw)
        prior = reopen(source, saved, trusted, node, target=before, native=native)
        for start, end, _, _ in edits:
            _require([start, end, "voiced"] in prior["spans"], "expected-one-voiced-span")
        doc = _json(raw)
        edit = _json(doc["curve"])
        curves, expected = {}, {}
        # Verify each version once. Retain only the selected PCM, not a full WAV per donor.
        for index, donor in (donors or {}).items():
            packet = stage/"donor.json"
            packet.write_bytes(donor)
            with tempfile.TemporaryDirectory(dir=stage) as tmp:
                wav = Path(tmp)/"donor.wav"
                previous = reopen(source, packet, _sha(donor), node, target=wav, native=native)
                _require(previous["analysisSha256"] == prior["analysisSha256"], "different-analysis")
                curves[index] = _json(_json(donor)["curve"])["points"]
                with wav.open("rb") as stream:
                    for start, end, version, _ in edits:
                        if version == index:
                            stream.seek(44+2*start)
                            expected[start] = stream.read(2*(end-start))
        if donors is not None:
            edit["points"] = _restore_points(edit["points"],
                                             [(a, b, curves[i]) for a, b, i, _ in edits])
        else:
            for start, end, value, mode in edits:
                edit["points"] = replace_span(edit["points"], start, end, value, relative=mode == "relative")
        analysis, curve = stage/"analysis.json", stage/"curve.json"
        analysis.write_bytes(doc["analysis"].encode())
        curve.write_bytes(encode(edit))
        draft = stage/"draft"
        result = preview(source, analysis, curve, draft)
        receipt = result["receipt"]
        _require(all(receipt[k] == prior[k] for k in (
            "source", "analysisSha256", "spans", "outputFrames", "latencyFrames", "tailFrames"
        )), "session-drift")
        # Both renderers require a canonical 44-byte mono PCM16 header.
        old = before.read_bytes()
        new = (draft/"preview.wav").read_bytes()
        _require(len(old) == len(new), "outside-span-changed")
        cursor = 0
        for start, end, _, _ in edits:
            a, b = 44+2*start, 44+2*end
            _require(old[cursor:a] == new[cursor:a], "outside-span-changed")
            if donors is not None:
                _require(new[a:b] == expected[start], "restore-mismatch")
                _require(old[a:b] != new[a:b], "unchanged-span")
            cursor = b
        _require(old[cursor:] == new[cursor:], "outside-span-changed")
        # Publish both files together, on the same volume as the destination.
        if os.path.lexists(folder):
            raise FileExistsError(folder)
        draft.rename(folder)
        result.update(previousHandoffSha256=trusted, edits=edits, changed=old != new)
        return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("trusted", help="previous handoffSha256 retained by the host")
    for key in ("start", "end", "cents"):
        parser.add_argument(key, type=int)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--relative", action="store_true", help="add cents to the existing curve")
    parser.add_argument("--node", default="node")
    try:
        print(json.dumps(revise(**vars(parser.parse_args()))))
    except (ValueError, KeyError, TypeError, OSError, EOFError, struct.error, wave.Error,
            RecursionError, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"pitch revise: {exc}\n")
