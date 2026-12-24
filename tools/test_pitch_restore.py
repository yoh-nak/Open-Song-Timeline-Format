# SPDX-License-Identifier: MIT
"""Verify selective history restoration against the two natural-break fixtures."""
import argparse
import json
from pathlib import Path
import tempfile

from pitch_history import step
from pitch_revise_span import replace_span
from pitch_session import _require, _sha
from test_pitch_phrases import EXAMPLES, check


def verify(source, root, out, node):
    current = root/"2/history.json"
    trusted = _sha(current.read_bytes())
    dry = source.read_bytes()
    edited = (root/"2/preview.wav").read_bytes()
    spans = json.loads((root/"2/edit.json").read_bytes())["receipt"]["spans"]
    voiced = [[a, b] for a, b, kind in spans if kind == "voiced" and b-a >= 8832]
    _require(len(voiced) == 2, "expected-two-targets")
    for i, span in enumerate(voiced):
        folder = out/str(i)
        restored = step("restore", source, current, trusted, folder, node=node, index=0, span=span)
        a, b = [44+2*f for f in span]
        actual = (folder/"preview.wav").read_bytes()
        _require(actual == edited[:a]+dry[a:b]+edited[b:] and actual != dry and actual != edited,
                 "not-isolated")
        _require(restored["cursor"] == 3 and restored["redoCount"] == 0, "missing-version")
        undone = step("undo", source, folder/"history.json", restored["historySha256"],
                      out/f"undo{i}", node=node)
        _require((out/f"undo{i}/preview.wav").read_bytes() == edited, "undo-failed")
        redone = step("redo", source, out/f"undo{i}/history.json", undone["historySha256"],
                      out/f"redo{i}", node=node)
        _require(redone == restored and (out/f"redo{i}/preview.wav").read_bytes() == actual,
                 "redo-failed")
        print(source.name, span, "isolated, undo, redo", flush=True)

    start, end = voiced[0]
    for span, index, reason in (([start+1, end], 0, "expected-one-voiced-span"),
                                ([end, voiced[1][0]], 0, "expected-one-voiced-span"),
                                (voiced[0], 1, "unchanged-span"),
                                (voiced[0], 3, "invalid-index")):
        try:
            step("restore", source, current, trusted, out/"bad", node=node, index=index, span=span)
        except ValueError as exc:
            _require(str(exc) == reason and not (out/"bad").exists(), "wrong-refusal")
        else:
            raise AssertionError("accepted invalid restore")
    _require(_sha(current.read_bytes()) == trusted, "changed-history")


def shaped(source, root, out, node):
    from pitch_handoff import encode, preview

    packet = json.loads((root/"0/edit.json").read_bytes())
    curve = json.loads(packet["curve"])
    a, b = 79380, 90972
    curve["points"] = [[a, -100], [(a+b)//2, 150], [b-1, 100], [b, 0], [167580, 0]]
    (out/"curve.json").write_bytes(encode(curve))
    first = preview(source, root/"analysis.json", out/"curve.json", out/"shape")
    start = step("start", source, out/"shape/edit.json", first["handoffSha256"], out/"start", node=node)
    changed = step("edit", source, out/"start/history.json", start["historySha256"], out/"flat",
                   plan=[[a, b, 0, "replace"], [142860, 167580, 200, "replace"]], node=node)
    step("restore", source, out/"flat/history.json", changed["historySha256"], out/"back",
         index=0, span=[a, b], node=node)
    actual = (out/"back/preview.wav").read_bytes()
    flat = (out/"flat/preview.wav").read_bytes()
    original = (out/"shape/preview.wav").read_bytes()
    left, right = 44+2*a, 44+2*b
    _require(actual == flat[:left]+original[left:right]+flat[right:] and actual not in (flat, original),
             "shaped-span-mismatch")
    print("m2 shaped span restored, later transposition retained")


def curves():
    points = [[0, 20], [100, 20]]
    donor = [[0, 0], [40, 80], [100, -40]]
    result = replace_span(points, 10, 70, 0, donor=donor)
    _require(result == [[0, 20], [9, 20], [10, 20], [40, 80], [69, 22], [70, 20], [100, 20]],
             "lost-curve")
    try:
        replace_span(points, 10, 70, 0, donor=[[0, 0], [100, 1]])
    except ValueError as exc:
        _require(str(exc) == "fractional-guard", "wrong-guard")
    else:
        raise AssertionError("rounded fractional donor")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    curves()
    refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())["results"]
    hashes = {row["file"]: row["sourceSha256"] for row in refs}
    for singer, start in (("m2", 79380), ("f1", 273420)):
        source = args.takes/(singer+"_long_straight_a.wav")
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out:
            check(source, hashes[source.name], start, Path(tmp), args.node)
            verify(source, Path(tmp), Path(out), args.node)
            if singer == "m2":
                shaped(source, Path(tmp), Path(out), args.node)
