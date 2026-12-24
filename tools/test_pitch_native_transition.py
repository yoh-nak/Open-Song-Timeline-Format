# SPDX-License-Identifier: MIT
"""Cross-check native pitch replays and two-ended PCM16 transition decisions."""
import argparse
import json
from pathlib import Path
import struct
import subprocess
import tempfile

from pitch_handoff import reopen
from pitch_transition_study import CASES, EDGE, EXAMPLES, GUARD, check, probe, render_candidate
from pitch_session import _require, _sha

WINDOW = struct.Struct(f"<{GUARD+1}h")
RESULT = struct.Struct(f"<B{EDGE}h")


def run(edge, windows):
    packet = b"".join(WINDOW.pack(*samples) for pair in windows for samples in pair)
    output = subprocess.check_output([edge, "--transition"], input=packet, timeout=10)
    _require(len(output) == 2*RESULT.size, "wrong-response-length")
    return RESULT.iter_unpack(output)


def verify(root, pair, node, pitch, edge):
    source = struct.unpack("<88200h", (root/"clip.wav").read_bytes()[44:])
    for index, (direction, cents) in enumerate((("up", 200), ("down", -200))):
        folder = root/str(cents)
        rows, reference = render_candidate(root, pair, direction, cents)
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            target = Path(tmp)/"native.wav"
            reopen(root/"clip.wav", folder/"edit.json", pair["handoffSha256"][index],
                   node, native=pitch, target=target)
            wav = target.read_bytes()
        _require(wav == (folder/"preview.wav").read_bytes(), "native-pitch-mismatch")
        edited = struct.unpack("<88200h", wav[44:])
        output = list(edited)
        decisions = []
        for span in pair["spans"]:
            if "dryFrames" in span:
                continue
            windows, positions = [], []
            for side, sign in (("leading", 1), ("trailing", -1)):
                join = span["transitionSteps"][direction][side]["joinFrame"]
                anchor = join-1 if sign == 1 else join
                indices = range(anchor, anchor+sign*(GUARD+1), sign)
                positions.append(indices)
                windows.append([[v[i] for i in indices] for v in (source, edited)])
            for indices, (use, *pcm) in zip(positions, run(edge, windows), strict=True):
                decisions.append(use)
                for i, value in zip(indices[1:EDGE+1], pcm, strict=True):
                    output[i] = value
        _require(decisions == [r["use"] for r in rows], "native-decision-mismatch")
        candidate = struct.pack("<88200h", *output)
        _require(candidate == reference, "native-fade-mismatch")
        print(edge.name, direction, decisions, _sha(wav[:44]+candidate), flush=True)


def guards(edge):
    dry = [1000]*(GUARD+1)
    wet = dry.copy()
    wet[1:46] = [1050]*45
    quiet = [0]*(GUARD+1)
    spike = quiet.copy()
    spike[1] = 500
    windows = [(dry, wet), (quiet, spike)]
    results = list(run(edge, windows))
    _require([row[0] for row in results] == [1, 0], "expected-fade-and-energy-refusal")
    for result, inputs in zip(results, windows):
        samples, row = probe(*inputs)
        _require(result == (int(row["use"]), *samples[1:EDGE+1]), "wrong-guard-pcm")
    # Steps at 15 and 30 have mathematical weights 1/4 and 3/4. Exercise
    # half-integer PCM rounding with both polarities and different offsets.
    for base in (-25000, -1000, 1000, 25000):
        for delta in (-70, -50, -18, -6, 6, 18, 50, 70):
            x = [base]*(GUARD+1)
            y = x.copy()
            y[1:46] = [base+delta]*45
            samples, row = probe(x, y)
            expected = (int(row["use"]), *samples[1:EDGE+1])
            _require(list(run(edge, [(x, y)]*2)) == [expected]*2, "rounding-mismatch")
    good = WINDOW.pack(*dry)+WINDOW.pack(*wet)
    wrong = WINDOW.pack(*quiet)+WINDOW.pack(*wet)
    unchanged = WINDOW.pack(*dry)*2
    for packet in (good+wrong, good+unchanged, good+good[:-1], good+good+b"x"):
        result = subprocess.run([edge, "--transition"], input=packet, capture_output=True, timeout=10)
        _require(result.returncode == 2 and not result.stdout, "unsafe-partial-output")
    # Both existing modes retain their response for an identical dry pair.
    for mode in ([], ["--smooth"]):
        response = subprocess.check_output([edge, *mode], input=unchanged*2, timeout=10)
        _require(response == RESULT.pack(0, *dry[1:EDGE+1])*2, "legacy-mismatch")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--workers", nargs=2, type=Path, action="append", required=True,
                        metavar=("PITCH", "EDGE"))
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    for pitch, edge in args.workers:
        _require(pitch.is_absolute() and edge.is_absolute(), "absolute-worker-path-required")
        guards(edge)
    refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())["results"]
    hashes = {r["file"]: r["sourceSha256"] for r in refs}
    for singer, start, left, right, kind in CASES:
        source = args.takes/(singer+"_long_straight_a.wav")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pair = check(source, hashes[source.name], start, left, right, kind, root, args.node)
            for pitch, edge in args.workers:
                verify(root, pair, args.node, pitch, edge)
