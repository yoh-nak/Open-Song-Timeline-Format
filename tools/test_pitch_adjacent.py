# SPDX-License-Identifier: MIT
"""Adjacent voiced restores from shaped curves, with a fractional discarded guard."""
import argparse
import json
from pathlib import Path
import tempfile

from pitch_handoff import EXAMPLES, encode, preview
from pitch_history import HISTORY, step
from pitch_revise_span import _restore_points
from pitch_session import _require, _session, _sha


def limits():
    left = [[i, i % 2] for i in range(128)] + [[300, 0]]
    right = [[0, 0]] + [[i, i % 2] for i in range(128, 255)] + [[300, 1]]
    current = [[0, 0]] + [[i, 1] for i in range(128, 301)]
    combined = _restore_points(current, [(0, 128, left), (128, 300, right)])
    _require(len(combined) == 256, "final-budget")
    for spans, error in [
        ([(0, 128, left), (128, 300, right[:-1]+[[255, 0], [300, 1]])], "too-many-points"),
        ([(0, 128, [[0, 0], [300, 1]]), (128, 300, right)], "fractional-guard")]:
        try:
            _restore_points(current, spans)
        except ValueError as exc:
            _require(str(exc) == error, "wrong-refusal")
        else:
            raise AssertionError("accepted invalid curve")


def verify(source, ref, root, node, workers):
    _require(_sha(source.read_bytes()) == ref["sourceSha256"], "wrong-source")
    a, b = ref["startFrame"], ref["startFrame"]+ref["frameCount"]
    cut = (a+b)//2
    info = root/"analysis.json"
    data = _session(source, info, regions=[[a, cut, "mono"], [cut, b, "mono"]])
    _require(data["spans"] == [[a, cut, "voiced"], [cut, b, "voiced"]], "unexpected-spans")
    curves = [
        [[a, -150], [(a+cut)//2, 100], [cut-1, -50], [b, 0]],
        [[a, 0], [cut, 120], [(cut+b)//2, -100], [b, 150]],
        [[a, 0], [b, 1]]]
    versions, audio = [], []
    for i, points in enumerate(curves):
        curve = root/"curve.json"
        curve.write_bytes(encode(dict(format="pitch-curve-v1", analysisSha256=data["analysisSha256"],
                                      points=points)))
        folder = root/str(i)
        preview(source, info, curve, folder)
        versions.append((folder/"edit.json").read_bytes().decode())
        audio.append((folder/"preview.wav").read_bytes())
    record = root/"history.json"
    raw = encode(dict(format=HISTORY, cursor=2, versions=versions))
    record.write_bytes(raw)
    lo, split, hi = [44+2*i for i in (a, cut, b)]
    expected = audio[2][:lo]+audio[0][lo:split]+audio[1][split:hi]+audio[2][hi:]
    _require(expected[split-2:split+2] == source.read_bytes()[split-2:split+2], "changed-seam")
    plan = [[a, cut, 0], [cut, b, 1]]
    reference = None
    for k, worker in enumerate(workers):
        def run(name, rows):
            return step("restore-many", source, record, _sha(raw), root/name,
                        node=node, native=worker, plan=rows)
        name = f"mixed{k}"
        result = run(name, plan[::-1])
        _require((root/name/"preview.wav").read_bytes() == expected, "wrong-pcm")
        points = json.loads(json.loads((root/name/"edit.json").read_bytes())["curve"])["points"]
        _require(points == curves[0][:-1]+curves[1][1:], "wrong-cut")
        if reference is None:
            reference = result
        _require(reference == result, "renderer-drift")
        # The same donor crosses the cut fractionally. No interior knot is needed.
        run(f"shared{k}", [[a, cut, 1], [cut, b, 1]])
        _require((root/f"shared{k}"/"preview.wav").read_bytes() == audio[1], "wrong-shared")
        try:
            run(f"bad{k}", plan[:1])
        except ValueError as exc:
            _require(str(exc) == "fractional-guard" and not (root/f"bad{k}").exists(), "wrong-guard")
        else:
            raise AssertionError("rounded retained guard")
    _require(record.read_bytes() == raw, "changed-history")
    print(source.name, a, cut, b, len(workers), "routes exact", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    parser.add_argument("--native", type=Path, action="append", default=[])
    args = parser.parse_args()
    limits()
    refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())["results"]
    for ref in refs:
        if ref["cents"] == 200:
            with tempfile.TemporaryDirectory() as tmp:
                verify(args.takes/ref["file"], ref, Path(tmp), args.node,
                       [None]+[exe.resolve() for exe in args.native])
