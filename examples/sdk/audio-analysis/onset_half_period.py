# SPDX-License-Identifier: MIT
"""Compare half-period and odd/even harmonic evidence on saved pitch decisions."""
import argparse
import cmath
from collections import Counter
import json
import math
from pathlib import Path

from onset_balanced import manifest
from onset_boundary_validation import gaps
from onset_compare import END, RATE, read_take
from onset_harmonics import read_notes
from onset_instruments import select
from onset_noise_grid import score
from onset_period_limits import SPLITS
from onset_search_transfer import isolated
from onset_signed_offsets import BLOCKS
from onset_string_windows import LONG, WINDOW
from onset_strings import INSTRUMENTS
from onset_tone_controls import MIN_HZ, MAX_HZ, residual

LIMIT = 0.2
POWER_RATIO = 0.01
METHODS = ("half", "even", "both")


def half_minimum(samples, lag):
    """Recompute local minima near the half lag, before its range gate."""
    center = round(lag/2)
    radius = math.ceil(center*(2**(50/1200)-1))+1
    values = {i:residual(samples,i) for i in range(center-radius-1,center+radius+2)}
    options = []
    for i in range(center-radius,center+radius+1):
        a,b,c = values[i-1],values[i],values[i+1]
        if a > b <= c:
            pos = i+0.5*(a-c)/(a+c-2*b)
            hz = RATE/pos
            cents = 1200*math.log2(lag/(2*pos))
            if abs(cents) <= 50:
                options.append(dict(hz=hz, offsetCents=cents, difference=b, lag=i,
                                    belowLimit=b<0.1, inRange=MIN_HZ <= hz <= MAX_HZ,
                                    scanned=i >= math.floor(RATE/MAX_HZ)))
    return min(options,key=lambda p:abs(p["offsetCents"]),default=None)


def evidence(samples, hz):
    """Use the measured frequency alone. No label or annotation enters the gates."""
    if len(samples) != LONG or not all(map(math.isfinite, samples)) or not MIN_HZ <= hz <= MAX_HZ:
        raise ValueError("Expected finite center and measured pitch in range")
    lag = RATE/hz
    weighted = [x*w for x,w in zip(samples, WINDOW)]
    powers = []
    for order in range(1,9):
        omega = -2j*math.pi*order/lag
        z = sum(x*cmath.exp(omega*i) for i,x in enumerate(weighted))
        powers.append(abs(2*z/sum(WINDOW))**2)
    odd, even = sum(powers[::2]), sum(powers[1::2])
    half = residual(samples, lag/2)
    eligible = 2*hz <= MAX_HZ and max(samples)-min(samples) >= 1e-8
    periodic = eligible and half < LIMIT
    harmonic = eligible and even > 0 and odd <= POWER_RATIO*even
    return dict(nearHalf=half_minimum(samples,lag), fullResidual=residual(samples,lag), halfResidual=half,
                nearestHalfResidual=residual(samples,round(lag/2)),
                powers=powers, odd=odd, even=even, eligible=eligible,
                flags=dict(half=periodic,even=harmonic,both=periodic and harmonic))


def evaluate(folder, take, clip, blocks, signed):
    start, stop = blocks[0]*END, (blocks[-1]+1)*END
    if (clip["requested"] != [start,stop] or
            any(clip[k] != take[k] for k in ("id","wavSha256","csvSha256","instrument"))):
        raise ValueError("Mismatched recording or interval")
    notes = read_notes(folder,take)
    rows, spans = [], []
    source = iter(clip["rows"])
    for block in blocks:
        samples, _ = read_take(folder,take,start=block*END)
        for frame, midi, expected in sorted(isolated(notes,block*END)):
            r = next(source,None)
            a,b = frame+LONG, frame+2*LONG
            if (not r or r["midi"] != midi or r["expectedHz"] != expected or
                    (r["processed"] != [frame,b+LONG] if signed else r["center"] != [a,b])):
                raise ValueError("Mismatched annotation or center")
            old = r if signed else r["results"]["combined"]
            estimate = old["estimate"]
            baseline = score(expected,estimate)
            if any(old[k] != v for k,v in baseline.items()):
                raise ValueError("Inconsistent input score")
            if estimate is None:
                rows.append(dict(center=[a,b], baseline=baseline, reason="missing-estimate"))
                continue
            hz = estimate["hz"]
            obs = evidence(samples[a-block*END:b-block*END],hz)
            spans.append([a,b])
            rows.append(dict(center=[a,b],midi=midi,expectedHz=expected,hz=hz,
                             baseline=baseline,evidence=obs,
                             doubled=score(expected,dict(hz=2*hz)) if obs["eligible"] else None))
    if next(source,None) is not None:
        raise ValueError("Extra input centers")
    return dict(id=take["id"],wavSha256=take["wavSha256"],csvSha256=take["csvSha256"],
                requested=[start,stop],processed=spans,unprocessed=gaps(start,stop,spans),rows=rows)


def summarize(clips):
    rows = [r for c in clips for r in c["rows"]]
    result = dict(total=len(rows),baseline=dict(Counter(r["baseline"]["outcome"] for r in rows)),
                  eligible=sum(bool(r.get("doubled")) for r in rows))
    for name in METHODS:
        changes = Counter(r["baseline"]["outcome"]+"->"+r["doubled"]["outcome"] for r in rows
                          if r.get("doubled") and r["evidence"]["flags"][name])
        result[name] = dict(changes)
    return result


def study(folder, signed, context):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    groups = {}
    for name, report, contract in (("focus",signed,"onset-signed-offsets/1"),
                                    ("comparison",context,"onset-period-context/1")):
        if (report["contract"] != contract or report["sampleRateHz"] != RATE or
                report["channels"] != 1 or report["windowFrames"] != LONG):
            raise ValueError("Unexpected report contract")
        focus = name == "focus"
        source = report["clips"] if focus else [c for s in SPLITS for c in report["splits"][s]["excerpts"]]
        expected = ([(t,BLOCKS[t["instrument"]]) for t in takes if t["instrument"] in BLOCKS] if focus
                    else [(t,(s//END,)) for starts in SPLITS.values() for t in takes
                          if t["instrument"] in INSTRUMENTS for s in starts])
        clips = [evaluate(folder,t,c,blocks,focus) for (t,blocks),c in zip(expected,source,strict=True)]
        groups[name] = dict(clips=clips,summary=summarize(clips))
        print(name,groups[name]["summary"],flush=True)
    return dict(contract="onset-half-period/1",sampleRateHz=RATE,channels=1,windowFrames=LONG,
                minimumSearchCents=50, halfLimit=LIMIT,oddEvenLimit=POWER_RATIO,toleranceCents=25,confidence=None,groups=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("folder","signed","context","output"):
        parser.add_argument(key,type=Path)
    args = parser.parse_args()
    report = study(args.folder,json.loads(args.signed.read_bytes()),json.loads(args.context.read_bytes()))
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
