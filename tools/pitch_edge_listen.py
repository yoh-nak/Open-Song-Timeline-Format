# SPDX-License-Identifier: MIT
"""Local, blinded comparison of the only changed take in the edge study."""
import argparse
import base64
from collections import Counter
import html
import io
import json
from pathlib import Path
import secrets
import struct
import wave

from pitch_audition import EXAMPLES
from pitch_edge_study import RATE, compare
from pitch_session import _document, _json, _render, _require, _sha

REPLAY = "3dbec224ca78781279d43deee731eedecb029da27d6eeac9756d0fb4a36f7e89"
EDGES = ("start", "end")
CHOICES = ("A", "B", "same", "unsure")
# 150 ms either side. The other join is 7728 frames away.
HALF = RATE * 15 // 100
FADE = round(RATE * .005)


def clip(wav, center):
    pcm = list(struct.unpack_from(f"<{2*HALF}h", wav, 44 + 2*(center-HALF)))
    for i in range(FADE):
        for j in (i, -1-i):
            pcm[j] = round(pcm[j] * i / (FADE-1))
    data = struct.pack(f"<{len(pcm)}h", *pcm)
    result = io.BytesIO()
    with wave.open(result, "wb") as out:
        out.setparams((1, 2, RATE, 0, "NONE", "not compressed"))
        out.writeframes(data + bytes(2*(RATE//5)) + data)
    return result.getvalue()


def prepare(source, record):
    raw = _document(record)
    _require(_sha(raw) == REPLAY, "expected pinned f2/up record")
    saved = _json(raw)
    analysis, curve = _json(saved["analysis"]), _json(saved["curve"])
    a, b, _ = analysis["regions"][0]
    with source.open("rb") as stream:
        wav = stream.read(45 + 2*analysis["source"]["frames"])
    _require(_sha(wav) == analysis["source"]["sha256"], "wrong original")
    x = list(struct.unpack_from(f"<{b-a+2}h", wav, 44 + 2*(a-1)))
    pcm, spans = _render(x[1:-1], analysis, _sha(saved["analysis"].encode()), curve)
    _require(spans == [[a, b, "voiced"]], "unexpected span")
    z, details = compare(x, [x[0], *struct.unpack(f"<{b-a}h", pcm), x[-1]])
    trial = struct.pack(f"<{b-a}h", *z[1:-1])
    _require([d["steps16"] for d in details] == saved["steps16"]
             and _sha(trial) == saved["selectionSha256"], "edge mismatch")
    clips = {}
    for name, data, field in (("baseline", pcm, "baselineSha256"), ("trial", trial, "wavSha256")):
        rendered = wav[:44+2*a] + data + wav[44+2*b:]
        _require(_sha(rendered) == saved[field], "render mismatch")
        for edge, center in zip(EDGES, (a, b)):
            clips[edge + "/" + name] = clip(rendered, center)
    _require(len(set(clips.values())) == 4, "indistinguishable PCM")
    return clips


def pairs(edges=EDGES):
    return [[edge, left, right] for edge in edges for left, right in
            (("baseline", "trial"), ("trial", "baseline"), ("baseline", "baseline"))]


def make_key(clips):
    order = pairs()
    secrets.SystemRandom().shuffle(order)
    return dict(format="pitch-edge-key/1", replay=REPLAY, order=order,
                clips={name: _sha(audio) for name, audio in clips.items()}, nonce=secrets.token_hex(16))


def identity(key):
    return _sha(json.dumps(key, separators=(",", ":"), sort_keys=True).encode())


def page(key, clips):
    # The HTML contains only opaque clip indices. Keep the decoding key with the evaluator.
    names = sorted(clips, key=lambda name: _sha(clips[name]))
    state = dict(session=identity(key),
                 audio=[base64.b64encode(clips[name]).decode() for name in names],
                 trials=[[names.index(edge + "/" + k) for k in (left, right)]
                         for edge, left, right in key["order"]])
    credits = _json(_document(EXAMPLES / "pitch_listen.json"))["credits"]
    return (Path(__file__).with_suffix(".html").read_text("utf8")
            .replace("@CREDITS@", html.escape(credits)).replace("@STATE@", json.dumps(state)))


def evaluate(key, report, clips):
    _require(isinstance(key, dict) and set(key) == {"format", "replay", "order", "clips", "nonce"}
             and key["format"] == "pitch-edge-key/1" and key["replay"] == REPLAY
             and isinstance(key["nonce"], str) and len(key["nonce"]) == 32
             and key["clips"] == {name: _sha(audio) for name, audio in clips.items()}
             and isinstance(key["order"], list) and len(key["order"]) == 6
             and all(pair in key["order"] for pair in pairs()), "invalid key")
    return score(key, report, EDGES)


def score(key, report, edges):
    _require(isinstance(report, dict) and set(report) == {"format", "session", "answers"}
             and report["format"] == "pitch-edge-answers/1" and report["session"] == identity(key),
             "wrong session")
    answers = report["answers"]
    _require(isinstance(answers, list) and len(answers) == len(key["order"]) and all(a in CHOICES for a in answers),
             "incomplete or invalid answers")
    votes = {edge: Counter() for edge in edges}
    controls = {}
    for (edge, left, right), answer in zip(key["order"], answers):
        if left == right:
            controls[edge] = answer
        else:
            votes[edge][{"A": left, "B": right}.get(answer, answer)] += 1
    return dict(session=report["session"], preferences=votes, identicalPairs=controls)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("record", type=Path)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--build", type=Path)
    group.add_argument("--check", nargs=2, type=Path, metavar=("KEY", "ANSWERS"))
    args = parser.parse_args()
    try:
        clips = prepare(args.source, args.record)
        if args.build:
            key = make_key(clips)
            content = page(key, clips)
            args.build.mkdir()
            for name, data in (("key.json", json.dumps(key, indent=2)), ("listen.html", content)):
                with (args.build / name).open("x", encoding="utf8", newline="\n") as stream:
                    stream.write(data)
            print(identity(key))
        else:
            print(json.dumps(evaluate(*(_json(_document(p)) for p in args.check), clips)))
    except (ValueError, OSError, RecursionError) as exc:
        parser.exit(2, f"pitch edge listening: {exc}\n")
