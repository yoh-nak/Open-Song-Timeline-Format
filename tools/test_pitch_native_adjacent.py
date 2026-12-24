# SPDX-License-Identifier: MIT
"""Verify independent inward fades on the two sides of an interior pitch edit."""
import argparse
import json
from pathlib import Path
import struct
import tempfile

from pitch_handoff import EXAMPLES, reopen
from pitch_session import _require, _sha
from pitch_transition_study import FADE, GUARD, RATE, probe
from test_pitch_motion import STARTS, verify
from test_pitch_native_transition import run


def adjacent(source, rendered, report, worker):
    left, right = report["spans"]
    cut = left["endFrameExclusive"]
    _require(cut == right["startFrame"] and report["receipt"]["sampleRateHz"] == RATE
             and all(s["status"] == "measured" for s in (left, right)), "unsupported-cut")
    _require(len(source) == len(rendered) and source[2*cut-2:2*cut+2] ==
             rendered[2*cut-2:2*cut+2], "changed-cut")
    windows, positions, rows, references = [], [], [], []
    for span, side, sign in ((left, "trailing", -1), (right, "leading", 1)):
        step = span["transitionSteps"][side]
        anchor = step["joinFrame"] - int(sign == 1)
        indices = range(anchor, anchor+sign*(GUARD+1), sign)
        _require(span["startFrame"] <= min(indices) and max(indices) < span["endFrameExclusive"],
                 "window-crosses-cut")
        start = 2*min(indices)
        x, y = [struct.unpack_from(f"<{GUARD+1}h", data, start)[::sign]
                for data in (source, rendered)]
        reference, row = probe(x, y)
        references.append(reference)
        _require(row["before"]["join"] == abs(step["joinDelta"]) and
                 row["before"]["peak"] == step["renderedPeak"] and
                 row["before"]["increase"] == step["maxIncrease"], "misaligned-window")
        windows.append((x, y))
        positions.append(indices)
        rows.append(row)

    result = list(run(worker, windows))
    _require(result == list(run(worker, windows[::-1]))[::-1], "order-dependent")
    output = bytearray(rendered)
    for inputs, indices, (use, *pcm), row, expected in zip(
            windows, positions, result, rows, references, strict=True):
        _require(list(run(worker, [inputs, inputs])) == [(use, *pcm)]*2, "neighbor-dependent")
        _require(use == row["use"] and pcm == list(expected[1:1+len(pcm)]), "native-mismatch")
        # The worker omits the unchanged anchor (input sample zero).
        _require(pcm[FADE:] == list(inputs[1][FADE+1:len(pcm)+1]), "changed-context")
        for i, value in zip(indices[1:FADE+1], pcm[:FADE], strict=True):
            struct.pack_into("<h", output, 2*i, value)

    # Only the inner transitions are eligible. Compare every other sample.
    lo, hi = 2*positions[0][FADE], 2*(positions[1][FADE]+1)
    gap_start, gap_end = 2*positions[0][0], 2*(positions[1][0]+1)
    _require(output[:lo] == rendered[:lo] and output[hi:] == rendered[hi:] and
             output[gap_start:gap_end] == source[gap_start:gap_end], "changed-exterior")
    for span, indices, row in zip((left, right), positions, rows, strict=True):
        first = next(i for i in indices if output[2*i:2*i+2] != source[2*i:2*i+2])
        delta = abs(struct.unpack_from("<h", output, 2*first)[0] -
                    struct.unpack_from("<h", source, 2*first)[0])
        metrics = row["candidate"] if row["use"] else row["before"]
        _require(first == indices[metrics["first"]] and delta == metrics["join"], "shifted-join")
        for window in span["windows"]:
            m = window["original"]
            a, b = 2*m["startFrame"], 2*m["endFrameExclusive"]
            _require(output[a:b] == rendered[a:b], "changed-pitch-window")
    return bytes(output), rows


def guards():
    # Invalid cuts must be rejected before invoking an external worker.
    raw = bytes(4*GUARD)
    left = dict(startFrame=0, endFrameExclusive=GUARD, status="measured",
                transitionSteps={"trailing": {"joinFrame": GUARD-1}})
    right = dict(startFrame=GUARD, endFrameExclusive=2*GUARD, status="measured")
    changed = bytearray(raw)
    changed[2*GUARD] = 1
    for second, rate, pcm, reason in (
            (dict(right, startFrame=GUARD+1), RATE, raw, "unsupported-cut"),
            (dict(right, status="unreliable"), RATE, raw, "unsupported-cut"),
            (right, 48000, raw, "unsupported-cut"),
            (right, RATE, changed, "changed-cut"),
            (right, RATE, raw, "window-crosses-cut")):
        report = dict(spans=[left, second], receipt=dict(sampleRateHz=rate))
        try:
            adjacent(raw, pcm, report, None)
        except ValueError as exc:
            _require(str(exc) == reason, "unexpected-refusal")
        else:
            raise AssertionError(reason)


def check(source, folder, report, node, pitch, edge):
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        target = Path(tmp)/"native.wav"
        reopen(source, folder/"edit.json", report["handoffSha256"], node, native=pitch, target=target)
        wav = target.read_bytes()
    _require(wav == (folder/"preview.wav").read_bytes(), "native-pitch-mismatch")
    pcm, rows = adjacent(source.read_bytes()[44:], wav[44:], report, edge)
    print(source.name, folder.name, edge.name, [int(r["use"]) for r in rows],
          [r["before"]["join"] for r in rows],
          [r["candidate"]["join"] if r["use"] else r["before"]["join"] for r in rows],
          _sha(wav[:44]+pcm), flush=True)
    return pcm


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--workers", nargs=2, type=Path, action="append", required=True,
                        metavar=("PITCH", "EDGE"))
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    guards()
    _require(all(p.is_absolute() for pair in args.workers for p in pair), "absolute-worker-path-required")
    refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())["results"]
    hashes = {r["file"]: r["sourceSha256"] for r in refs}
    for singer, start in STARTS.items():
        source = args.takes/(singer+"_long_straight_a.wav")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            reports = verify(source, hashes[source.name], start, root, args.node)
            for folder, report in zip(("wet", "reverse"), reports, strict=True):
                candidates = [check(source, root/folder, report, args.node, pitch, edge)
                              for pitch, edge in args.workers]
                _require(all(pcm == candidates[0] for pcm in candidates), "different-candidates")
