# SPDX-License-Identifier: MIT
"""Check twice the measured period when both pitch ceilings agree."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_balanced import manifest
from onset_band_validation import GROUPS, schedule
from onset_boundary_validation import gaps
from onset_compare import END, RATE, read_take
from onset_half_period import POWER_RATIO, evidence
from onset_harmonics import read_notes
from onset_instruments import select
from onset_noise_grid import score
from onset_pitch_ceiling import compare
from onset_search_transfer import isolated
from onset_tone_controls import LONG, MIN_HZ, period_minima, residual

MODES = ("available", "better", "strong", "supported")
TOLERANCE = 50


def alternative(samples, hits):
    """Find a measured minimum, never fabricate an exact subharmonic."""
    base = hits["1400"]
    if base is None or hits["700"] != base:
        return None
    return lower_minimum(samples, base)


def lower_minimum(samples, base):
    """Measure the nearest lower octave independently of ceiling agreement."""
    limit = 2 ** (TOLERANCE/1200)
    if base["hz"]*limit < 2*MIN_HZ:
        return None
    options = []
    for p in period_minima(samples, upper_hz=700):
        offset = 1200*math.log2(2*p["hz"]/base["hz"])
        if offset < -TOLERANCE:
            break
        if offset <= TOLERANCE:
            options.append((abs(offset), offset, p))
    if not options:
        return None
    _, offset, p = min(options, key=lambda item: item[0])
    first = residual(samples, base["lagFrames"])
    second = residual(samples, p["lagFrames"])
    obs = evidence(samples, p["hz"])
    available = p["difference"] < 0.1
    strong = available and second < first/2
    return dict(estimate=p, offsetCents=offset, initialResidual=first,
                alternativeResidual=second, odd=obs["odd"], even=obs["even"],
                choose=dict(available=available, better=available and second < first,
                            strong=strong, supported=strong and obs["odd"] > POWER_RATIO*obs["even"]))


def inspect(folder, take, block):
    start = block*END
    samples, _ = read_take(folder, take, start=start)
    rows = []
    notes = isolated(read_notes(folder, take), start, upper_hz=1400)
    for first, midi, expected in sorted(notes):
        a = first+LONG
        center = samples[a-start:a-start+LONG]
        hits = compare(center)
        alt = alternative(center, hits)
        base = hits["1400"]
        results = {"1400":score(expected, base)}
        for mode in MODES:
            use = alt is not None and alt["choose"][mode]
            results[mode] = score(expected, alt["estimate"] if use else base)
        rows.append(dict(processed=[a,a+LONG], midi=midi, expectedHz=expected,
                         narrow=hits["700"], wide=base, alternative=alt, results=results))
    return dict(id=take["id"], instrument=take["instrument"], wavSha256=take["wavSha256"],
                csvSha256=take["csvSha256"], requested=[start,start+END], rows=rows,
                unprocessed=gaps(start,start+END,[r["processed"] for r in rows]))


def summarize(rows, *, modes=MODES):
    stats = {}
    for key in modes:
        pairs = Counter((r["results"]["1400"]["outcome"], r["results"][key]["outcome"])
                        for r in rows if r["alternative"] and r["alternative"]["choose"][key])
        stats[key] = dict(changed=sum(pairs.values()),
                          gained=sum(n for (a,b),n in pairs.items() if b=="within25" and a!=b),
                          lost=sum(n for (a,b),n in pairs.items() if a=="within25" and a!=b),
                          transitions={a+"->"+b:n for (a,b),n in pairs.items()})
    return dict(total=len(rows), matches=sum(r["results"]["1400"]["outcome"]=="within25" for r in rows),
                agreed=sum(r["wide"] is not None and r["wide"]==r["narrow"] for r in rows),
                minima=sum(r["alternative"] is not None for r in rows), modes=stats)


def study(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    groups = {}
    all_rows = []
    for name, plan in schedule(takes, GROUPS).items():
        clips = [inspect(folder, take, block) for take, block in plan]
        rows = [r for clip in clips for r in clip["rows"]]
        groups[name] = dict(excerpts=clips, overall=summarize(rows))
        all_rows.extend(rows)
        print(name, len(rows), flush=True)
    return dict(contract="onset-double-period/1", sampleRateHz=RATE, channels=1,
                centerFrames=LONG, ceilingsHz=[700,1400], minimumHz=MIN_HZ,
                searchToleranceCents=TOLERANCE, scoreToleranceCents=25, differenceLimit=0.1,
                strongRatio=0.5, oddEvenPowerRatio=POWER_RATIO, confidence=None,
                groups=groups, overall=summarize(all_rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    print(report["overall"])
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
