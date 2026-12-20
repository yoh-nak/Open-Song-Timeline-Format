# SPDX-License-Identifier: MIT
"""Compare aligned renders to the original eight-note fixture, never to one another's file digests."""
import argparse
import json
import math
from pathlib import Path
from statistics import median
import wave

from analysis import analyze, bounded, load, request, sha
from pcm16_wav import _read_pcm_blocks


def mono(path, rate, frames):
    with wave.open(str(path)) as w:
        if (w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()) != (1, 2, rate, frames):
            raise ValueError("Expected aligned mono PCM16")
        return [v for block in _read_pcm_blocks(w, frames, 2, 1, 4096) for v in block]


def residual(x, y):
    return math.sqrt(sum((a-b)**2 for a,b in zip(x,y,strict=True))/len(x))


def evaluate(folder, worker):
    truth = load(folder/"truth.json")
    rate, n = truth["sampleRateHz"], truth["frames"]
    core = folder/"guide.ostf"
    if sha(core.read_bytes()) != truth["scoreSha256"]:
        raise ValueError("Changed score")
    sources = {}
    for key in ("mix","tone","attacks"):
        wav = folder/(key+".wav")
        if sha(bounded(wav, 64 << 20)) != truth["files"][key]["sha256"]:
            raise ValueError("Changed fixture")
        sources[key] = mono(wav, rate, n)
    if any(t+a != m for t,a,m in zip(sources["tone"],sources["attacks"],sources["mix"],strict=True)):
        raise ValueError("Fixture reconstruction failed")
    stems = folder/"stems"
    harmonic = mono(stems/"harmonic.wav",rate,n)
    percussive = mono(stems/"percussive.wav",rate,n)
    if mono(stems/"mix.wav",rate,n) != sources["mix"]:
        raise ValueError("Different mix gain or timing")
    result = dict(reconstructionRms=residual([h+p for h,p in zip(harmonic,percussive)],sources["mix"]),
                  harmonicVsToneRms=residual(harmonic,sources["tone"]),
                  percussiveVsAttackRms=residual(percussive,sources["attacks"]))
    # Compare the middle of each note. Frame locations are derived exactly
    # from the shared clock, including for the 24 kHz singing preview.
    for name,path in (("pitchEdit",folder/"shift.wav"),("singing",folder/"voice/warm.wav")):
        req = request(path, score=core, origin=0)
        out_rate = req["source"]["sampleRateHz"]
        if req["source"]["layout"] != ["M"] or req["source"]["frames"]*rate != n*out_rate:
            raise ValueError("Unaligned output")
        if name == "pitchEdit":
            if rate != 48000:
                raise ValueError("The example edit selects frames 6000 to 18000 at 48 kHz")
            shifted = mono(path, rate, n)
            if shifted[:6000] != sources["tone"][:6000] or shifted[18000:] != sources["tone"][18000:]:
                raise ValueError("Edit changed unselected PCM")
        report = analyze(req, path, worker, core)
        errors = []
        for i,note in enumerate(truth["notes"]):
            a,b = note["frames"]
            target = note["pitchHz"] * (2**(100/1200) if name == "pitchEdit" and i == 0 else 1)
            values = [e["value"] for e in report["observations"]
                      if e["kind"] == "pitch" and e["value"] is not None
                      and e["frames"][0]*rate >= a*out_rate
                      and e["frames"][1]*rate <= b*out_rate
                      and 2*(a+rate//10)*out_rate <= sum(e["frames"])*rate <= 2*(b-rate//20)*out_rate]
            errors.append(1200*math.log2(median(values)/target) if values else None)
        result[name] = dict(rateHz=out_rate, centsByNote=errors,
                            loudnessCoverage=report["coverage"]["loudness"])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("worker", type=Path)
    args = parser.parse_args()
    print(json.dumps(evaluate(args.folder, args.worker), indent=2, allow_nan=False))
