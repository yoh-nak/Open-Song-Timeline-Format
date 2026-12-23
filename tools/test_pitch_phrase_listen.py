# SPDX-License-Identifier: MIT
"""Verify generated A/B audio and simulated responses. No human judgments."""
import argparse
import base64
import json
from pathlib import Path
import subprocess

from pitch_edge_listen import FADE, HALF, RATE, identity
from pitch_phrase_listen import EDGES, decode
from pitch_session import _require, _sha


def verify(folder, takes, node):
    page = folder/"listen.html"
    key = json.loads((folder/"key.json").read_bytes())
    data = json.loads(page.read_text("utf8").split("const data = ")[1].split(";")[0])
    _require(data["session"] == identity(key) and len(data["trials"]) == 24, "wrong-session")
    wavs = [base64.b64decode(s, validate=True) for s in data["audio"]]
    _require(len(wavs) == len(set(wavs)) == 16, "missing-audio")
    for (edge, a, b), indices in zip(key["order"], data["trials"]):
        singer, frame = edge.split("@")
        source = (takes/(singer+"_long_straight_a.wav")).read_bytes()
        _require(len(indices) == 2, "missing-side")
        for label, i in zip((a, b), indices):
            wav = wavs[i]
            _require(_sha(wav) == key["clips"][edge+"/"+label], "wrong-side")
            pcm = wav[44:44+4*HALF]
            _require(wav[44:] == pcm + bytes(2*(RATE//5)) + pcm, "wrong-repeat")
            if label == "baseline":
                center = 44 + 2*int(frame)
                radius = 2*(HALF-FADE)
                _require(pcm[2*FADE:-2*FADE] == source[center-radius:center+radius], "wrong-center")
    script = Path(__file__).with_name("test_pitch_edge_listen.cjs")
    report = json.loads(subprocess.check_output([node, script, page], timeout=30))
    result = decode(key, report)
    _require(result["identicalPairs"] == dict.fromkeys(EDGES, "unsure"), "wrong-controls")
    answers = ["same" if a == b else "A" if a == "trial" else "B" for _, a, b in key["order"]]
    votes = decode(key, dict(report, answers=answers))
    _require(all(votes["preferences"][e] == {"trial": 2} for e in EDGES), "wrong-votes")
    for k, r in [(key, dict(report, session="other")), (key, dict(report, answers=answers[:-1])),
                 (dict(key, clips={}), report), (dict(key, order=key["order"][:1]*24), report)]:
        try:
            decode(k, r)
        except ValueError:
            continue
        raise AssertionError("accepted invalid input")
    print("16 clips, 8 boundaries, 24 simulated responses, 4 refusals")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    verify(**vars(parser.parse_args()))
