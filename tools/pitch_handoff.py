# SPDX-License-Identifier: MIT
"""Offline handoff of one reviewed pitch edit. No embedded audio or filesystem paths."""
import argparse
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import wave

EXAMPLES = Path(__file__).resolve().parents[1] / "sdk/portable-dsp/examples/c-api"
sys.path.insert(0, str(EXAMPLES))
from pitch_session import _document, _json, _require, _session, _sha

FORMAT = "pitch-handoff/1"


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()


def preview(source, analysis, curve, folder):
    # Capture the exact two JSON documents once. The renderer binds its own WAV snapshot.
    with source.open("rb") as stream:
        original = stream.read(64*1024*1024+1)
    _require(len(original) <= 64*1024*1024, "source-too-large")
    info, edit = _document(analysis), _document(curve)
    with tempfile.TemporaryDirectory(dir=folder.parent) as tmp:
        stage = Path(tmp)
        a, c = stage/"analysis.json", stage/"curve.json"
        a.write_bytes(info)
        c.write_bytes(edit)
        audio = stage/"preview.wav"
        snapshot = stage/"source.wav"
        snapshot.write_bytes(original)
        receipt = _session(snapshot, a, curve=c, destination=audio)
        with audio.open("rb") as stream:
            _require(len(original) == audio.stat().st_size and stream.read(44) == original[:44],
                     "canonical-wav-required")
        data = encode(dict(format=FORMAT, analysis=info.decode(), curve=edit.decode(), receipt=receipt))
        _require(len(data) <= 1048576, "handoff-too-large")
        saved = stage/"edit.json"
        saved.write_bytes(data)
        folder.mkdir()
        os.link(audio, folder/audio.name)
        os.link(saved, folder/saved.name)
    return dict(handoffSha256=_sha(data), receipt=receipt)


def reopen(source, handoff, trusted, node, *, target=None, export=None, native=None):
    _require(target is None or export is None, "ambiguous-destination")
    raw = _document(handoff)
    _require(_sha(raw) == trusted, "untrusted-handoff")
    doc = _json(raw)
    _require(isinstance(doc, dict) and set(doc) == {"format", "analysis", "curve", "receipt"}
             and doc["format"] == FORMAT and isinstance(doc["analysis"], str)
             and isinstance(doc["curve"], str) and isinstance(doc["receipt"], dict),
             "invalid-handoff")
    with tempfile.TemporaryDirectory(dir=target.parent if target else None) as tmp:
        stage = Path(tmp)
        a, c, r = (stage/name for name in ("analysis.json", "curve.json", "receipt.json"))
        a.write_bytes(doc["analysis"].encode())
        c.write_bytes(doc["curve"].encode())
        r.write_bytes(encode(doc["receipt"]))
        output = stage/"checked.wav"
        # Node rechecks the original bytes, curve binding, spans and complete receipt
        # before exposing its result. Never read the audition WAV as render input.
        command = [node, EXAMPLES/"pitch_render.cjs"]
        if native is not None:
            _require(Path(native).is_absolute(), "absolute-native-path-required")
            command.extend(["--native", native])
        run = subprocess.run([*command, "reopen", source, a, c, output, r],
                             capture_output=True, timeout=90)
        if run.returncode:
            raise ValueError(run.stderr.decode(errors="replace").strip() or "renderer-failed")
        receipt = _json(run.stdout)
        _require(receipt == doc["receipt"] and _sha(output.read_bytes()) == receipt["wavSha256"],
                 "replay-mismatch")
        if export:
            export.mkdir()
            for file in (a, c, r):
                with (export/file.name).open("xb") as dest:
                    dest.write(file.read_bytes())
        if target:
            os.link(output, target)
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("preview", "reopen", "apply"):
        cmd = commands.add_parser(action)
        cmd.add_argument("source", type=Path)
        if action == "preview":
            for name in ("analysis", "curve", "folder"):
                cmd.add_argument(name, type=Path)
        else:
            cmd.add_argument("handoff", type=Path)
            cmd.add_argument("trusted", help="handoffSha256 retained separately at preview")
            cmd.add_argument("--node", default="node")
            cmd.add_argument("--native", type=Path, help="absolute path to a trusted pitch_pcm executable")
            if action == "apply":
                cmd.add_argument("target", type=Path)
            else:
                cmd.add_argument("--export", type=Path, help="new folder for editable JSON files")
    args = vars(parser.parse_args())
    try:
        operation = preview if args.pop("action") == "preview" else reopen
        print(json.dumps(operation(**args), allow_nan=False))
    except (ValueError, KeyError, TypeError, OSError, EOFError, struct.error, wave.Error,
            RecursionError, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"pitch handoff: {exc}\n")
