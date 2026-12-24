# SPDX-License-Identifier: MIT
"""Check opposite shifts at true WAV edges and across protected VocalSet breaks."""
import argparse
import json
from pathlib import Path
import struct
import tempfile
import wave

from pitch_motion import _pair, _transition_steps, _unchanged_edges, audit
from pitch_handoff import EXAMPLES, encode, preview
from pitch_session import _require, _session, _sha


def guards():
    # Count whole PCM16 frames even if only one byte differs.
    x = bytes(12)
    for pos, expected in ((None, (4, 4)), (2, (0, 3)), (9, (3, 0)), (5, (1, 2))):
        y = bytearray(x)
        y[0] = y[-1] = 1
        if pos is not None:
            y[pos] = 1
        leading, trailing = expected
        _require(_unchanged_edges(x, y, 1, 5) == dict(leadingFrames=leading,
                 trailingFrames=trailing), "edge-count")
    _require(_transition_steps(x, x, 1, 5, 44100, _unchanged_edges(x, x, 1, 5)) is None,
             "false-transition")
    # One changed sample. The source already has a full-scale downward step.
    dry = struct.pack("<3h", 32767, -32768, -32768)
    wet = struct.pack("<3h", 32767, 32767, -32768)
    result = _transition_steps(dry, wet, 0, 3, 44100, _unchanged_edges(dry, wet, 0, 3))
    _require(result["leading"] == dict(joinFrame=1, stepStartFrame=1, stepCount=1,
             joinDelta=65535, sourcePeak=65535, renderedPeak=0, maxIncrease=0,
             maxIncreaseFrame=None), "decreased-step")
    _require(result["trailing"] == dict(joinFrame=2, stepStartFrame=2, stepCount=1,
             joinDelta=-65535, sourcePeak=0, renderedPeak=65535, maxIncrease=65535,
             maxIncreaseFrame=2), "increased-step")


def verify_steps(dry, wet, changed, result):
    def delta(pcm, i):
        def sample(j):
            return int.from_bytes(pcm[2*j:2*j+2], "little", signed=True)
        return sample(i)-sample(i-1)

    for side, join, start in (("leading", changed[0], changed[0]),
                              ("trailing", changed[-1]+1, changed[-1]+1-1102)):
        frames = range(start, start+1103)
        gains = {i: abs(delta(wet, i))-abs(delta(dry, i)) for i in frames}
        peak = max(gains, key=gains.get)
        _require(result[side] == dict(joinFrame=join, stepStartFrame=start, stepCount=1103,
                 joinDelta=delta(wet, join)-delta(dry, join),
                 sourcePeak=max(abs(delta(dry, i)) for i in frames),
                 renderedPeak=max(abs(delta(wet, i)) for i in frames),
                 maxIncrease=max(0, gains[peak]), maxIncreaseFrame=peak if gains[peak] > 0 else None),
                 "preview-transition")


def check(source, digest, start, left, right, kind, root, node, workers=()):
    _require(_sha(source.read_bytes()) == digest, "wrong-recording")
    frames = 88200
    clip = root/"clip.wav"
    with wave.open(str(source), "rb") as original, wave.open(str(clip), "wb") as out:
        _require(original.getparams()[:3] == (1, 2, 44100), "wrong-format")
        original.setpos(start)
        out.setparams(original.getparams())
        out.writeframes(original.readframes(frames))
    info = root/"analysis.json"
    regions = ([[0, left, "mono"], [left, right, kind], [right, frames, "mono"]]
               if kind == "unvoiced" else [[0, frames, "mono"]])
    data = _session(clip, info, regions=regions)
    print(source.name, data["spans"], flush=True)
    _require(data["spans"] == [[0, left, "voiced"], [left, right, kind],
                              [right, frames, "voiced"]], "unexpected-break")
    reports = []
    original_pcm = clip.read_bytes()[44:]
    for cents in (200, -200):
        curve = root/"curve.json"
        curve.write_bytes(encode(dict(format="pitch-curve-v1", analysisSha256=data["analysisSha256"],
                                      points=[[0, cents], [frames, cents]])))
        folder = root/str(cents)
        saved = preview(clip, info, curve, folder)
        report = audit(clip, folder/"edit.json", saved["handoffSha256"], node)
        _require(report["receipt"] == saved["receipt"], "replay-mismatch")
        for worker in workers:
            native = audit(clip, folder/"edit.json", saved["handoffSha256"], node, worker)
            _require(native == report, "native-edge-mismatch")
            print(worker.name, source.name, cents, "matched", flush=True)
        rendered = (folder/"preview.wav").read_bytes()[44:]
        _require(original_pcm[2*left:2*right] == rendered[2*left:2*right], "changed-break")
        for i in (0, 2):
            span = report["spans"][i]
            a, b = span["startFrame"], span["endFrameExclusive"]
            changed = [j for j in range(a, b)
                       if original_pcm[2*j:2*j+2] != rendered[2*j:2*j+2]]
            _require(changed and span["unchangedEdges"] == dict(
                leadingFrames=changed[0]-a, trailingFrames=b-1-changed[-1]), "preview-edges")
            verify_steps(original_pcm, rendered, changed, span["transitionSteps"])
        reports.append(report)
    pair = _pair(*reports)
    _require(pair["checks"]["frames"] == frames and pair["latencyFrames"] == pair["tailFrames"] == 0
             and pair["checks"]["seamFrames"] == [0, left, right, frames], "timing-mismatch")
    first, gap, last = pair["spans"]
    _require(gap["status"] == "excluded" and gap["reasons"] == [kind, kind]
             and gap["dryFrames"] == right-left and "windows" not in gap, "break-not-dry")
    for index, row in ((0, first), (2, last)):
        expected = (row["endFrameExclusive"]-row["startFrame"])//2208-1
        _require(row["status"] == "measured" and row["pairedWindows"] == expected
                 and row["magnitudeCents"] == 200, "missing-pairs")
        print(row["status"], row["pairedWindows"], len(row["windows"]), row["unchangedEdges"],
              row.get("up"), row.get("down"), flush=True)
        for direction, report in zip(("up", "down"), reports):
            steps = row["transitionSteps"][direction]
            _require(steps == report["spans"][index]["transitionSteps"], "swapped-transition")
            print(direction, json.dumps(steps), flush=True)
            _require(max(row[direction].values()) < 5, "motion-error")
            edge = row["unchangedEdges"][direction]
            # One dry period including distance zero at 44100 Hz, pitch <= 1000 Hz.
            _require(min(edge.values()) >= 45 and sum(edge.values()) <
                     row["endFrameExclusive"]-row["startFrame"], "unexpected-edge")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    parser.add_argument("--native", type=Path, action="append", default=[],
                        help="also verify with this trusted absolute worker path (repeatable)")
    args = parser.parse_args()
    guards()
    refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())["results"]
    hashes = {r["file"]: r["sourceSha256"] for r in refs}
    for singer, start, left, right, kind in (("m2", 79380, 11592, 63480, "unvoiced"),
                                             ("f1", 273420, 29256, 65136, "undetected")):
        name = singer+"_long_straight_a.wav"
        with tempfile.TemporaryDirectory() as tmp:
            check(args.takes/name, hashes[name], start, left, right, kind, Path(tmp), args.node,
                  args.native)
