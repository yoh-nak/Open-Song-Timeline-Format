# SPDX-License-Identifier: MIT
"""Reopen moved Python pitch histories in a Node process with only the source and history."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

from pitch_history import step
from pitch_handoff import EXAMPLES, encode, preview, reopen
from pitch_session import _require, _sha
from test_pitch_phrases import check


def verify(source, fixture, out, node, native=None):
    data = json.loads((fixture/"0/edit.json").read_bytes())
    spans = [(a, b) for a, b, state in data["receipt"]["spans"] if state == "voiced" and b-a >= 8832]
    (a, b), (c, d) = spans
    curve = json.loads(data["curve"])
    curve["points"] = [[a, -100], [(a+b)//2, 150], [b-1, 100], [b, 0], [d, 0]]
    (out/"curve.json").write_bytes(encode(curve))
    initial = preview(source, fixture/"analysis.json", out/"curve.json", out/"shape")
    start = step("start", source, out/"shape/edit.json", initial["handoffSha256"], out/"start",
                 node=node, native=native)
    latest = step("edit", source, out/"start/history.json", start["historySha256"], out/"latest",
                   plan=[[c, d, 200, "replace"]], node=node, native=native)
    moved = out/"moved"
    moved.mkdir()
    wav = moved/"renamed.wav"
    wav.write_bytes(source.read_bytes())
    record = moved/"renamed.json"
    raw = (out/"latest/history.json").read_bytes()
    record.write_bytes(raw)

    if native is not None:
        back = step("undo", wav, record, latest["historySha256"], moved/"back", node=node, native=native)
        selected = step("select", wav, record, latest["historySha256"], moved/"selected",
                        node=node, native=native, index=0)
        _require(back == selected and back["receipt"] == initial["receipt"], "native-selection")
        again = step("redo", wav, moved/"back/history.json", back["historySha256"], moved/"again",
                     node=node, native=native)
        _require(again == latest, "native-redo")
        for expected, actual in (("shape", "back"), ("shape", "selected"), ("latest", "again")):
            for file in ("preview.wav", "edit.json"):
                _require((out/expected/file).read_bytes() == (moved/actual/file).read_bytes(),
                         "native-history-mismatch")
        try:
            step("undo", wav, record, latest["historySha256"], moved/"failed",
                 node=node, native=moved/"missing.exe")
        except ValueError as exc:
            _require("native-render-failed" in str(exc) and not (moved/"failed").exists()
                     and record.read_bytes() == raw, "native-failure-published")
        else:
            raise AssertionError("missing native renderer accepted")

    def run(name, index=None, error=None, digest=latest["historySha256"]):
        target = moved/name
        cmd = [node, EXAMPLES/"pitch_render.cjs"]
        if native is not None:
            cmd.extend(["--native", native])
        cmd.extend(["history", wav, record, digest, target])
        if index is not None:
            cmd.append(str(index))
        result = subprocess.run(cmd, cwd=moved, capture_output=True, timeout=90)
        if error:
            _require(result.returncode == 2 and error in result.stderr.decode()
                     and not target.exists(), "unsafe-refusal: " + result.stderr.decode())
        else:
            _require(result.returncode == 0, result.stderr.decode())
            return json.loads(result.stdout), target.read_bytes()

    for name, index, expected, folder in (("cursor.wav", None, latest, "latest"),
                                          ("first.wav", 0, initial, "shape")):
        receipt, output = run(name, index)
        _require(receipt == expected["receipt"] and output == (out/folder/"preview.wav").read_bytes(),
                 "replay-mismatch")
        if native is not None:
            handoff = moved/(folder+".json")
            handoff.write_bytes((out/folder/"edit.json").read_bytes())
            applied = moved/("applied-"+name)
            inputs = wav, handoff, expected["handoffSha256"], node
            _require(reopen(*inputs, native=native) == receipt and not applied.exists(), "reopen-mismatch")
            _require(reopen(*inputs, native=native, target=applied) == receipt
                     and applied.read_bytes() == output, "apply-mismatch")
            for path, reason in ((Path("relative.exe"), "absolute-native-path-required"),
                                 (moved/"missing.exe", "native-render-failed")):
                try:
                    reopen(*inputs, native=path, target=moved/"bad.wav")
                except ValueError as exc:
                    _require(reason in str(exc) and not (moved/"bad.wav").exists(), "unsafe-fallback")
                else:
                    raise AssertionError("native failure silently accepted")
    run("bad.wav", error="untrusted-record", digest="0"*64)
    run("bad.wav", 2, "invalid-index")
    run("bad.wav", "0.0", "invalid-index")
    for reason in ("invalid-cursor", "stale-version", "different-analysis", "receipt-mismatch", "duplicate-key"):
        history = json.loads(raw)
        slot = 1 if reason == "different-analysis" else 0
        packet = json.loads(history["versions"][slot])
        if reason == "invalid-cursor":
            history["cursor"] = True
        elif reason == "stale-version":
            packet["curve"] += " "
        elif reason == "different-analysis":
            packet["analysis"] += " "
        elif reason == "receipt-mismatch":
            history["cursor"] = 0
            packet["receipt"]["wavSha256"] = "0"*64
        history["versions"][slot] = encode(packet).decode()
        changed = encode(history)
        if reason == "duplicate-key":
            changed = b'{"cursor":0,' + changed[1:]
        record.write_bytes(changed)
        run("bad.wav", error=reason, digest=_sha(changed))
    record.write_bytes(raw)
    original = wav.read_bytes()
    wav.write_bytes(original[:-1]+bytes([original[-1] ^ 1]))
    run("bad.wav", error="stale-analysis")
    print(source.name, spans, "current and shaped initial exact, 9 refusals", flush=True)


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
