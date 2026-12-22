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


def replace_span(points, start, end, cents, *, relative=False):
    """Preserve the old linear function at every integer frame outside [start, end)."""
    _require(type(cents) is int and -600 <= cents <= 600, "invalid-cents")
    first, last = points[0][0], points[-1][0]
    _require(_frames([start, end]) and first <= start < end <= last, "invalid-span")

    def original(frame):
        for (a, x), (b, y) in zip(points, points[1:]):
            if a <= frame <= b:
                value = x + Fraction((frame-a)*(y-x), b-a)
                _require(value.denominator == 1, "fractional-guard")
                return int(value)
        raise ValueError("missing-guard")

    if relative and cents == 0:
        return [list(point) for point in points]

    kept = {i: v for i, v in points if i < start or i >= end}
    if start > first:
        kept[start-1] = original(start-1)
    if end < last:
        kept[end] = original(end)
    final = end if end == last else end-1
    if relative:
        # At an internal cut, end belongs to the next span. The last
        # editable sample must be anchored at end-1, not at end.
        kept.update((i, v+cents) for i, v in points if start < i < final)
        kept[start] = original(start) + cents
        kept[final] = original(final) + cents
        _require(all(-600 <= value <= 600 for value in kept.values()), "shift-out-of-range")
    else:
        kept[start] = kept[final] = cents
    _require(len(kept) <= 256, "too-many-points")
    return [[i, kept[i]] for i in sorted(kept)]


def revise(source, handoff, trusted, start, end, cents, folder, node="node", *, relative=False):
    raw = _document(handoff)
    _require(_sha(raw) == trusted, "untrusted-handoff")
    with tempfile.TemporaryDirectory(dir=folder.parent) as tmp:
        stage = Path(tmp)
        saved, before = stage/"old.json", stage/"before.wav"
        saved.write_bytes(raw)
        prior = reopen(source, saved, trusted, node, target=before)
        _require([start, end, "voiced"] in prior["spans"], "expected-one-voiced-span")
        doc = _json(raw)
        edit = _json(doc["curve"])
        edit["points"] = replace_span(edit["points"], start, end, cents, relative=relative)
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
        a, b = 44+2*start, 44+2*end
        _require(len(old) == len(new) and old[:a] == new[:a] and old[b:] == new[b:],
                 "outside-span-changed")
        folder.mkdir()
        for name in ("preview.wav", "edit.json"):
            os.link(draft/name, folder/name)
        result.update(previousHandoffSha256=trusted, revisedFrames=[start, end],
                      cents=cents, changed=old != new)
        if relative:
            result["relative"] = True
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
