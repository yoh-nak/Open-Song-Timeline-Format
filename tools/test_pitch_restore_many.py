# SPDX-License-Identifier: MIT
"""Atomic multi-version restore against the natural-break pitch history fixtures."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile
from unittest.mock import patch

from pitch_history import step
from pitch_session import _require, _sha
from test_pitch_phrases import EXAMPLES, check


def verify(source, fixture, out, node, native=None):
    record = fixture/"2/history.json"
    old = (fixture/"2/preview.wav").read_bytes()
    spans = json.loads((fixture/"2/edit.json").read_bytes())["receipt"]["spans"]
    first, last = [[a, b] for a, b, kind in spans if kind == "voiced" and b-a >= 8832]
    # A third edit makes both targets different from their respective donors.
    current = step("edit", source, record, _sha(record.read_bytes()), out/"current", node=node, native=native,
                   plan=[[*first, 100, "replace"], [*last, -100, "replace"]])
    record = out/"current/history.json"
    before = (out/"current/preview.wav").read_bytes()

    def run(plan, name):
        return step("restore-many", source, record, current["historySha256"], out/name, node=node, native=native, plan=plan)

    plan = [[*first, 0], [*last, 2]]
    def traced(rows, name, count):
        with patch("pitch_handoff.subprocess.run", wraps=subprocess.run) as calls:
            result = run(rows, name)
        commands = [call.args[0] for call in calls.call_args_list]
        route = ["--native", native, "reopen"] if native is not None else ["reopen"]
        _require(len(commands) == count and all(cmd[2:2+len(route)] == route for cmd in commands),
                 "incorrect-replay-route")
        return result

    result = traced(plan, "mixed", 4)
    _require(result["cursor"] == 4 and result["undoCount"] == 4, "not-one-step")
    expected = bytearray(before)
    for (a, b, _), wav in zip(plan, (source.read_bytes(), old)):
        region = slice(44+2*a, 44+2*b)
        _require(before[region] != wav[region], "fixture-no-op")
        expected[region] = wav[region]
    _require((out/"mixed/preview.wav").read_bytes() == expected, "wrong-mix")
    _require(run(plan[::-1], "reverse") == result, "order-dependent")
    back = step("undo", source, out/"mixed/history.json", result["historySha256"], out/"back", node=node, native=native)
    _require((out/"back/preview.wav").read_bytes() == before, "wrong-undo")
    again = step("redo", source, out/"back/history.json", back["historySha256"], out/"again", node=node, native=native)
    _require(again == result and (out/"again/preview.wav").read_bytes() == expected, "wrong-redo")
    traced([[*first, 2], [*last, 2]], "same", 3)
    _require((out/"same/preview.wav").read_bytes() == old, "wrong-shared-donor")
    for bad, reason in (([], "invalid-edit-count"), (plan*21, "invalid-edit-count"),
                        ([plan[0], [*first, 1]], "overlapping-edits"),
                        ([plan[0], [*last, True]], "invalid-index"),
                        ([plan[0], [*last, 4]], "invalid-index"),
                        ([plan[0], [last[0]+1, last[1], 2]], "expected-one-voiced-span"),
                        ([plan[0], [*last, 3]], "unchanged-span")):
        try:
            run(bad, "bad")
        except ValueError as exc:
            _require(str(exc) == reason and not (out/"bad").exists(), "wrong-refusal")
        else:
            raise AssertionError("accepted invalid batch")
    _require(_sha(record.read_bytes()) == current["historySha256"], "history-changed")
    # The first donor is valid. The second must fail before any folder is published.
    history = json.loads(record.read_bytes())
    donor = json.loads(history["versions"][2])
    donor["receipt"]["wavSha256"] = "0"*64
    history["versions"][2] = json.dumps(donor)
    invalid = out/"invalid.json"
    invalid.write_text(json.dumps(history), "utf8")
    try:
        step("restore-many", source, invalid, _sha(invalid.read_bytes()), out/"partial",
             node=node, native=native, plan=plan)
    except ValueError as exc:
        _require("receipt-mismatch" in str(exc) and not (out/"partial").exists(), "unsafe-donor")
    else:
        raise AssertionError("accepted invalid second donor")
    print(source.name, plan, "mixed, reverse, undo, redo, shared, 7 refusals", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    parser.add_argument("--native", type=Path, help="trusted pitch_pcm executable")
    args = parser.parse_args()
    refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())["results"]
    hashes = {row["file"]: row["sourceSha256"] for row in refs}
    for singer, start in (("m2", 79380), ("f1", 273420)):
        source = args.takes/(singer+"_long_straight_a.wav")
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out:
            check(source, hashes[source.name], start, Path(tmp), args.node)
            verify(source, Path(tmp), Path(out), args.node, args.native.resolve() if args.native else None)
