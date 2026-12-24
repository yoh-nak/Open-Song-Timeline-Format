# SPDX-License-Identifier: MIT
"""Verify generated A/B audio and simulated responses. No human judgments."""
import argparse
import base64
import json
from pathlib import Path
import subprocess
import tempfile

from pitch_edge_listen import FADE, HALF, RATE, identity
from pitch_phrase_listen import EDGES, decode, reissue, summarize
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
    return key, report


def verify_summary(folder, takes, node):
    key, report = verify(folder, takes, node)
    with tempfile.TemporaryDirectory() as tmp:
        other = Path(tmp)/"other"
        session = reissue(folder, other)
        second, simulated = verify(other, takes, node)
        _require(session == identity(second) != identity(key), "reused-session")
        _require(key["clips"] == second["clips"], "changed-clips")
        answers = ["same" if a == b else "A" if a == "trial" else "B"
                   for _, a, b in second["order"]]
        first = key, report
        last = second, dict(simulated, answers=answers)
        result = summarize([first, last])
        _require(result == summarize([last, first]) and result["sessions"] == 2, "order-dependent")
        for row in result["edges"].values():
            _require(row["comparisons"] == dict(baseline=0, trial=2, same=0, unsure=2)
                     and row["controls"] == dict(A=0, B=0, same=1, unsure=1), "wrong-totals")
        for records, reason in [([], "missing-session"), ([first, first], "duplicate-session"),
                                ([first, (second, report)], "wrong session")]:
            try:
                summarize(records)
            except ValueError as exc:
                _require(str(exc) == reason, "wrong-refusal")
            else:
                raise AssertionError("accepted invalid summary")
        page = other/"listen.html"
        page.write_bytes(page.read_bytes()+b"changed")
        rejected = Path(tmp)/"rejected"
        try:
            reissue(other, rejected)
        except ValueError as exc:
            _require(str(exc) == "page-key-mismatch" and not rejected.exists(), "unsafe-reissue")
        else:
            raise AssertionError("accepted modified page")
    print("2 sessions, 8 boundaries, 32 simulated comparisons, 16 controls, 4 summary/reissue refusals")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    verify_summary(**vars(parser.parse_args()))
