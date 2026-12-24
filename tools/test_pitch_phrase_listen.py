# SPDX-License-Identifier: MIT
"""Verify generated A/B audio and simulated responses. No human judgments."""
import argparse
import base64
import json
import math
from pathlib import Path
import struct
import subprocess
import tempfile

from pitch_edge_listen import FADE, HALF, RATE, identity
from pitch_phrase_listen import (ADJACENT, CASES, DOUBLE, FADES, PEAKS, SIDES, TRANSITION,
                                 decode, reissue, side_clips, study, summarize)
from pitch_session import _require, _sha


def verify_fade(edge, original, center, baseline, trial):
    # Reconstruct the 44-sample mix from the two independent inputs in excerpt coordinates.
    leading = edge.split(":")[0] in ("m2@143038", "f1@338616")
    dry = struct.unpack_from("<88h", original, center-88)
    expected = bytearray(baseline)
    for i in range(1, 45):
        offset = i-1 if leading else -i
        index = 2*(HALF+offset)
        sample = struct.unpack_from("<h", baseline, index)[0]
        mix = math.sin(math.pi*i/90)**2
        value = round(dry[44+offset]*(1-mix)+sample*mix)
        struct.pack_into("<h", expected, index, value)
    _require(expected == trial and trial != baseline, "wrong-fade-or-context")


def verify_adjacent(edge, original, center, baseline, trial):
    # Find the first shifted sample from the cut independently on each side.
    selected = {"f1@448776:down-up": "LR", "f1@448776:up-down": "L",
                "f2@163944:down-up": "R", "m1@202584:down-up": "R",
                "m2@63480:down-up": "L", "m2@63480:up-down": "LR"}
    dry = struct.unpack_from(f"<{2*HALF}h", original, center-2*HALF)
    before = struct.unpack(f"<{2*HALF}h", baseline)
    expected = list(before)
    for side, first, sign in (("L", HALF-1, -1), ("R", HALF, 1)):
        _require(before[first] == dry[first], "changed-cut")
        if side not in selected[edge]:
            continue
        start = next(i for i in range(first, first+sign*1103, sign) if before[i] != dry[i])
        for j in range(44):
            i = start+sign*j
            mix = math.sin(math.pi*(j+1)/90)**2
            expected[i] = round(dry[i]+mix*(before[i]-dry[i]))
    _require(struct.pack(f"<{2*HALF}h", *expected) == trial != baseline, "wrong-adjacent-fade")


def verify_sides(excerpts, takes):
    # The same four versions recur under different labels in the four comparisons.
    for join in DOUBLE:
        singer, frame = join.split(":")[0].split("@")
        original = (takes/(singer+"_long_straight_a.wav")).read_bytes()
        base = excerpts[join+":before:off/baseline"]
        both = excerpts[join+":after:on/trial"]
        verify_adjacent(join, original, 44+2*int(frame), base, both)
        split = 2*HALF
        before = both[:split]+base[split:]
        after = base[:split]+both[split:]
        _require(len({base, before, after, both}) == 4, "missing-side-variant")
        for condition, x, y in (("before:off", base, before), ("before:on", after, both),
                                ("after:off", base, after), ("after:on", before, both)):
            name = join+":"+condition
            _require(excerpts[name+"/baseline"] == x and excerpts[name+"/trial"] == y,
                     "wrong-fixed-side")


def verify(folder, takes, node):
    page = folder/"listen.html"
    key = json.loads((folder/"key.json").read_bytes())
    text = page.read_text("utf8")
    data = json.loads(text.split("const data = ")[1].split(";")[0])
    transitions = key["format"] == TRANSITION
    fades = key["format"] == FADES
    adjacent = key["format"] == ADJACENT
    isolated = key["format"] == SIDES
    edges, _, _ = study(key["format"])
    _require(data["session"] == identity(key) and len(data["trials"]) == 3*len(edges), "wrong-session")
    _require(set(data) == {"audio", "trials", "session"} and all(e not in text for e in edges),
             "visible-label")
    if transitions:
        _require("中央付近のクリック" in text, "missing-cue")
    if fades:
        _require("移調量は同じ" in text, "missing-pitch-cue")
    if adjacent:
        _require("中央で移調の向きが切り替わります" in text, "missing-cut-cue")
    if isolated:
        _require("直前と直後の両方" in text, "missing-side-cue")
    wavs = [base64.b64decode(s, validate=True) for s in data["audio"]]
    distinct = 4*len(DOUBLE) if isolated else 2*len(edges)
    _require(len(wavs) == 2*len(edges) and len(set(wavs)) == distinct, "missing-audio")
    excerpts = {}
    for (edge, a, b), indices in zip(key["order"], data["trials"]):
        singer, frame = edge.split(":")[0].split("@")
        source = (takes/(singer+"_long_straight_a.wav")).read_bytes()
        _require(len(indices) == 2, "missing-side")
        sides = {}
        for label, i in zip((a, b), indices):
            wav = wavs[i]
            _require(_sha(wav) == key["clips"][edge+"/"+label], "wrong-side")
            pcm = wav[44:44+4*HALF]
            _require(wav[44:] == pcm + bytes(2*(RATE//5)) + pcm, "wrong-repeat")
            center = 44 + 2*int(frame)
            radius = 2*(HALF-FADE)
            if isolated:
                excerpts[edge+"/"+label] = pcm
            elif fades or adjacent:
                sides[label] = pcm
            elif label == "baseline":
                _require(pcm[2*FADE:-2*FADE] == source[center-radius:center+radius], "wrong-center")
            elif transitions:
                end = 44+2*(next(c[1] for c in CASES if c[0] == singer)+88200)
                _require(center < end < center+radius and
                         pcm[2*HALF+end-center:-2*FADE] == source[end:center+radius], "wrong-context")
                def step(data, pos):
                    return (int.from_bytes(data[pos:pos+2], "little", signed=True) -
                            int.from_bytes(data[pos-2:pos], "little", signed=True))
                increase = abs(step(pcm, 2*HALF))-abs(step(source, center))
                _require(increase == dict(zip(PEAKS, (1113, 892, 1956, 1433)))[edge], "wrong-peak")
        if fades and a != b:
            verify_fade(edge, source, center, sides["baseline"], sides["trial"])
        if adjacent and a != b:
            verify_adjacent(edge, source, center, sides["baseline"], sides["trial"])
    if isolated:
        verify_sides(excerpts, takes)
        try:
            side_clips(folder)
        except ValueError as exc:
            _require(str(exc) == "expected-adjacent-review", "wrong-input-refusal")
        else:
            raise AssertionError("accepted derived study as its own source")
    script = Path(__file__).with_name("test_pitch_edge_listen.cjs")
    report = json.loads(subprocess.check_output([node, script, page], timeout=30))
    result = decode(key, report)
    _require(result["identicalPairs"] == dict.fromkeys(edges, "unsure"), "wrong-controls")
    answers = ["same" if a == b else "A" if a == "trial" else "B" for _, a, b in key["order"]]
    votes = decode(key, dict(report, answers=answers))
    _require(all(votes["preferences"][e] == {"trial": 2} for e in edges), "wrong-votes")
    for k, r in [(key, dict(report, session="other")), (key, dict(report, answers=answers[:-1])),
                 (dict(key, clips={}), report), (dict(key, order=key["order"][:1]*len(answers)), report)]:
        try:
            decode(k, r)
        except ValueError:
            continue
        raise AssertionError("accepted invalid input")
    return key, report


def verify_repeats(key, report):
    # Rows are the answer for baseline/trial, columns for trial/baseline.
    options = ("A", "B", "same", "unsure")
    expected = (("oppositeVersions", "baseline", "oneSame", "unsure"),
                ("trial", "oppositeVersions", "oneSame", "unsure"),
                ("oneSame", "oneSame", "same", "unsure"),
                ("unsure",)*4)
    for control in options:
        for i, first in enumerate(options):
            for j, second in enumerate(options):
                answers = [control if a == b else first if a == "baseline" else second
                           for _, a, b in key["order"]]
                result = summarize([(key, dict(report, answers=answers))])
                for row in result["edges"].values():
                    table = row["repeatsByControl"]
                    _require(sum(sum(v.values()) for v in table.values()) == 1 and
                             table[control][expected[i][j]] == 1, "wrong-repeat")


def verify_summary(folder, takes, node, other_study=None):
    key, report = verify(folder, takes, node)
    verify_repeats(key, report)
    if other_study:
        different = verify(other_study, takes, node)
        try:
            summarize([(key, report), different])
        except ValueError as exc:
            _require(str(exc) == "mixed-studies", "wrong-study-refusal")
        else:
            raise AssertionError("merged different studies")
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
            _require(row["repeatsByControl"]["same"]["trial"] == 1 and
                     row["repeatsByControl"]["unsure"]["unsure"] == 1, "pooled-repeats")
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
        saved = page.read_bytes()
        audio = json.loads(saved.split(b"const data = ")[1].split(b";")[0])["audio"]
        page.write_bytes(saved.replace(audio[0].encode(), audio[-1].encode(), 1))
        rejected = Path(tmp)/"rejected"
        try:
            reissue(other, rejected)
        except ValueError as exc:
            _require(str(exc) == "wrong-clip" and not rejected.exists(), "unsafe-audio")
        else:
            raise AssertionError("accepted substituted clip")
        page.write_bytes(saved+b"changed")
        try:
            reissue(other, rejected)
        except ValueError as exc:
            _require(str(exc) == "page-key-mismatch" and not rejected.exists(), "unsafe-reissue")
        else:
            raise AssertionError("accepted modified page")
    n = len(result["edges"])
    print(f"2 sessions, {n} conditions, {4*n} simulated comparisons, {2*n} controls, 5 summary/reissue refusals")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    parser.add_argument("--other-study", type=Path, help="check refusal to pool with another study")
    verify_summary(**vars(parser.parse_args()))
