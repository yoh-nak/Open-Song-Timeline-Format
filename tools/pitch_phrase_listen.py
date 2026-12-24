# SPDX-License-Identifier: MIT
"""Prepare or decode local A/B trials around natural breaks in VocalSet."""
import argparse
import base64
import json
import secrets
import tempfile
from pathlib import Path

from pitch_edge_listen import EXAMPLES, HALF, clip, identity, page, pairs, score
from pitch_session import _document, _json, _require, _sha
from test_pitch_phrases import check

# Absolute source frame positions from the two verified two-second analyses.
CENTERS = {"m2": (79380, 90972, 142860, 167580), "f1": (273420, 302676, 338556, 361620)}
EDGES = tuple(f"{singer}@{frame}" for singer, frames in CENTERS.items() for frame in frames)
# Binds all sixteen labeled WAV clips, independently of random trial order.
MANIFEST = "76f55d48ba399e41243e4782303fa9b838ade1951fa4736e174024f834511f92"


def excerpts(singer, raw, edited):
    _require(len(raw) == len(edited), "changed-length")
    clips = {}
    for center in CENTERS[singer]:
        _require(center >= HALF and 44+2*(center+HALF) <= len(raw), "short-context")
        for label, audio in (("baseline", raw), ("trial", edited)):
            clips[f"{singer}@{center}/{label}"] = clip(audio, center)
    return clips


def publish(folder, clips):
    hashes = {name: _sha(audio) for name, audio in clips.items()}
    _require(identity(hashes) == MANIFEST, "unexpected-clips")
    order = pairs(EDGES)
    secrets.SystemRandom().shuffle(order)
    key = dict(format="pitch-phrase-key/1", clips=hashes, order=order, nonce=secrets.token_hex(16))
    content = page(key, clips)
    if folder.exists():
        raise FileExistsError(folder)
    with tempfile.TemporaryDirectory(dir=folder.parent) as tmp:
        stage = Path(tmp)/"review"
        stage.mkdir()
        (stage/"key.json").write_text(json.dumps(key, indent=2), "utf8")
        (stage/"listen.html").write_text(content, "utf8")
        stage.rename(folder)
    return identity(key)


def validate_key(key):
    _require(isinstance(key, dict) and set(key) == {"format", "clips", "order", "nonce"}
             and key["format"] == "pitch-phrase-key/1" and identity(key["clips"]) == MANIFEST
             and isinstance(key["nonce"], str) and len(key["nonce"]) == 32
             and isinstance(key["order"], list) and len(key["order"]) == 3*len(EDGES)
             and all(pair in key["order"] for pair in pairs(EDGES)), "invalid-phrase-key")


def decode(key, report):
    validate_key(key)
    return score(key, report, EDGES)


def reissue(review, folder):
    """Reuse verified excerpts without copying or executing the supplied HTML."""
    key = _json(_document(review/"key.json"))
    validate_key(key)
    with (review/"listen.html").open("rb") as stream:
        raw = stream.read(2**21+1)
    _require(len(raw) <= 2**21, "oversized-page")
    text = raw.decode().replace("\r\n", "\n")
    _, marker, rest = text.partition("const data = ")
    _require(marker, "missing-state")
    state = json.loads(rest.partition(";")[0])
    names = sorted(key["clips"], key=key["clips"].get)
    _require(isinstance(state, dict) and isinstance(state.get("audio"), list)
             and len(state["audio"]) == len(names), "invalid-audio")
    clips = {name: base64.b64decode(audio, validate=True)
             for name, audio in zip(names, state["audio"])}
    _require(text == page(key, clips), "page-key-mismatch")
    return publish(folder, clips)


def summarize(records):
    """Each session contributes two ordered comparisons and one control per boundary."""
    seen = set()
    totals = {edge: dict(comparisons=dict.fromkeys(("baseline", "trial", "same", "unsure"), 0),
                         controls=dict.fromkeys(("A", "B", "same", "unsure"), 0)) for edge in EDGES}
    for key, report in records:
        result = decode(key, report)
        _require(result["session"] not in seen, "duplicate-session")
        seen.add(result["session"])
        for edge, row in totals.items():
            for choice, count in result["preferences"][edge].items():
                row["comparisons"][choice] += count
            row["controls"][result["identicalPairs"][edge]] += 1
    _require(seen, "missing-session")
    return dict(format="pitch-phrase-summary/1", manifest=MANIFEST, sessions=len(seen), edges=totals)


def prepare(takes, folder, node):
    _require(not folder.exists(), "output-exists")
    refs = _json(_document(EXAMPLES/"pitch_listen.json"))["results"]
    hashes = {row["file"]: row["sourceSha256"] for row in refs}
    clips = {}
    for singer, frames in CENTERS.items():
        source = takes/(singer+"_long_straight_a.wav")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            check(source, hashes[source.name], frames[0], root, node)
            clips.update(excerpts(singer, (root/"dry/preview.wav").read_bytes(),
                                  (root/"2/preview.wav").read_bytes()))
    return publish(folder, clips)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    create = commands.add_parser("prepare")
    create.add_argument("takes", type=Path)
    create.add_argument("folder", type=Path)
    create.add_argument("--node", default="node")
    read = commands.add_parser("decode")
    read.add_argument("key", type=Path)
    read.add_argument("answers", type=Path)
    repeat = commands.add_parser("reissue")
    repeat.add_argument("review", type=Path)
    repeat.add_argument("folder", type=Path)
    summary = commands.add_parser("summarize")
    summary.add_argument("--pair", nargs=2, type=Path, action="append", required=True,
                         metavar=("KEY", "ANSWERS"))
    args = parser.parse_args()
    if args.action == "prepare":
        print(prepare(args.takes, args.folder, args.node))
    elif args.action == "reissue":
        print(reissue(args.review, args.folder))
    elif args.action == "summarize":
        print(json.dumps(summarize((_json(_document(k)), _json(_document(r)))
                                   for k, r in args.pair), indent=2))
    else:
        print(json.dumps(decode(_json(_document(args.key)), _json(_document(args.answers))), indent=2))
