# SPDX-License-Identifier: MIT
"""Prepare or decode local A/B trials around natural breaks in VocalSet."""
import argparse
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


def decode(key, report):
    _require(isinstance(key, dict) and set(key) == {"format", "clips", "order", "nonce"}
             and key["format"] == "pitch-phrase-key/1" and identity(key["clips"]) == MANIFEST
             and isinstance(key["nonce"], str) and len(key["nonce"]) == 32
             and isinstance(key["order"], list) and len(key["order"]) == 3*len(EDGES)
             and all(pair in key["order"] for pair in pairs(EDGES)), "invalid-phrase-key")
    return score(key, report, EDGES)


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
    args = parser.parse_args()
    if args.action == "prepare":
        print(prepare(args.takes, args.folder, args.node))
    else:
        print(json.dumps(decode(_json(_document(args.key)), _json(_document(args.answers))), indent=2))
