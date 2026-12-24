# SPDX-License-Identifier: MIT
"""Bounded, offline undo and redo for pitch-handoff/1 previews."""
import argparse
import json
import os
from pathlib import Path
import struct
import subprocess
import tempfile
import wave

from pitch_handoff import FORMAT, encode, reopen
from pitch_revise_span import restore_many, restore_span, revise_many
from pitch_session import _document, _json, _require, _sha

HISTORY = "pitch-history/1"
LIMIT = 16
ACTIONS = ("start", "edit", "reopen", "undo", "redo", "select", "restore", "restore-many")


def validate(history):
    _require(isinstance(history, dict) and set(history) == {"format", "cursor", "versions"}
             and history["format"] == HISTORY, "invalid-history")
    versions, cursor = history["versions"], history["cursor"]
    _require(isinstance(versions, list) and 1 <= len(versions) <= LIMIT
             and type(cursor) is int and 0 <= cursor < len(versions), "invalid-cursor")
    analysis = None
    for version in versions:
        _require(isinstance(version, str), "invalid-version")
        packet = _json(version)
        _require(isinstance(packet, dict) and set(packet) == {"format", "analysis", "curve", "receipt"}
                 and packet["format"] == FORMAT and isinstance(packet["analysis"], str)
                 and isinstance(packet["curve"], str) and isinstance(packet["receipt"], dict),
                 "invalid-version")
        if analysis is None:
            analysis = packet["analysis"]
        _require(packet["analysis"] == analysis, "different-analysis")
        receipt = packet["receipt"]
        digest = _sha(analysis.encode())
        _require(receipt["analysisSha256"] == digest and receipt["curveSha256"] == _sha(packet["curve"].encode())
                 and _json(packet["curve"])["analysisSha256"] == digest, "stale-version")
    return versions, cursor


def step(action, source, record, trusted, folder, *, plan=None, node="node", index=None, span=None,
         native=None):
    _require(action in ACTIONS, "invalid-action")
    _require((action == "restore") == (span is not None), "expected-span-only-for-restore")
    if action != "restore":
        _require((action == "select") == (index is not None), "expected-index-only-for-select")
    if action == "restore-many":
        _require(plan is not None, "missing-restore-plan")
    else:
        _require((action == "edit") == (plan is not None), "expected-plan-only-for-edit")
    raw = _document(record)
    _require(_sha(raw) == trusted, "untrusted-record")
    history = (dict(format=HISTORY, cursor=0, versions=[raw.decode()])
               if action == "start" else _json(raw))
    versions, cursor = validate(history)
    if action in ("select", "restore"):
        _require(type(index) is int and 0 <= index < len(versions), "invalid-index")
    if action == "select":
        cursor = index
    if action == "undo":
        _require(cursor > 0, "nothing-to-undo")
        cursor -= 1
    if action == "redo":
        _require(cursor+1 < len(versions), "nothing-to-redo")
        cursor += 1
    if os.path.lexists(folder):
        raise FileExistsError(folder)
    with tempfile.TemporaryDirectory(dir=folder.parent) as tmp:
        stage = Path(tmp)
        current = stage/"current.json"
        packet = versions[cursor].encode()
        current.write_bytes(packet)
        if action in ("edit", "restore", "restore-many"):
            _require(cursor+1 < LIMIT, "history-full")
            draft = stage/"revision"
            if action == "restore-many":
                result = restore_many(source, current, _sha(packet), plan, versions, draft, node, native=native)
            elif action == "restore":
                result = restore_span(source, current, _sha(packet), span,
                                      versions[index].encode(), draft, node, native=native)
            else:
                result = revise_many(source, current, _sha(packet), plan, draft, node, native=native)
            packet = (draft/"edit.json").read_bytes()
            _require(_sha(packet) == result["handoffSha256"], "changed-preview")
            _require(_json(_json(packet)["curve"]) != _json(_json(versions[cursor])["curve"]),
                     "unchanged-curve")
            cursor += 1
            history["versions"] = versions[:cursor] + [packet.decode()]
        history["cursor"] = cursor
        validate(history)
        data = encode(history)
        _require(len(data) <= 1048576, "history-too-large")
        dest = stage/"verified"
        dest.mkdir()
        edit = dest/"edit.json"
        edit.write_bytes(packet)
        # Re-render even when moving through history. Never copy cached preview audio.
        receipt = reopen(source, edit, _sha(packet), node, target=dest/"preview.wav", native=native)
        (dest/"history.json").write_bytes(data)
        dest.rename(folder)
    return dict(historySha256=_sha(data), handoffSha256=_sha(packet), cursor=cursor,
                undoCount=cursor, redoCount=len(history["versions"])-cursor-1, receipt=receipt)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=ACTIONS)
    parser.add_argument("--index", type=int, help="zero-based version for select or restore")
    parser.add_argument("--span", nargs=2, type=int, metavar=("START", "END"),
                        help="one complete voiced span [START, END), restore only")
    parser.add_argument("source", type=Path)
    parser.add_argument("record", type=Path, help="edit.json for start, history.json otherwise")
    parser.add_argument("trusted", help="handoffSha256 for start, historySha256 otherwise")
    parser.add_argument("folder", type=Path, help="new output folder")
    parser.add_argument("--plan", type=Path, help="edit batch or restore-many [[start, end, version], ...]")
    parser.add_argument("--node", default="node")
    parser.add_argument("--native", type=Path, help="absolute trusted pitch_pcm path for current, donor and final replay")
    args = vars(parser.parse_args())
    try:
        if args["plan"] is not None:
            args["plan"] = _json(_document(args["plan"]))
            _require(isinstance(args["plan"], list), "invalid-plan")
        print(json.dumps(step(**args)))
    except (ValueError, KeyError, TypeError, OSError, EOFError, struct.error, wave.Error,
            RecursionError, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"pitch history: {exc}\n")
