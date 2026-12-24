# SPDX-License-Identifier: MIT
"""Compare peak search limits at octave changes and on isolated annotations."""
import argparse
from collections import Counter
import json
from pathlib import Path

from onset_harmonics import read_notes
from onset_instruments import passages, END
from onset_noise_grid import score, signal
from onset_noise_joint import analyze
from onset_noise_phase import add_pair
from onset_noise_shapes import background, SHAPES
from onset_octave_boundary import LIMITS
from onset_octave_context import contrast, neighbor, support
from onset_octave_probe import probe, symmetric, SCENES
from onset_tone_controls import LONG, RATE, MIN_HZ, MAX_HZ, period


def observations(samples):
    return {name: analyze(samples, search_bin=k) for name, k in LIMITS.items()}


def compare(samples, center, left, right, hz):
    pair = probe(samples)
    local = contrast(samples, pair) if pair else None
    results = {}
    for name, obs in center.items():
        a, b = left[name]["estimate"], right[name]["estimate"]
        vote = support(pair, a, b) if pair else None
        key = symmetric(vote, local)
        results[name] = dict(native=score(hz, obs["estimate"]),
                             candidate=score(hz, pair[key] if key else None),
                             removedHz=obs["removedHz"], left=a, right=b)
    return results


def transitions():
    for seed in (37, 59, 113):
        for shape in SHAPES:
            bg = background(seed, -20, shape)
            for gap in (1, 2):
                for phase in (0, 90, 180, 270):
                    p = dict(expectedHz=147, gapBins=gap, ratio=0.25, phaseDeg=phase, shape=shape)
                    sides = {(i, high): observations(neighbor(p, seed, i, 1, 0 if high else 0.18))
                             for i in (-1, 1) for high in (False, True)}
                    for high in (True, False):
                        x, _ = add_pair(signal(147, 0 if high else 0.02, bg), 147, gap, 0.25, phase)
                        center = observations(x)
                        hz = 294 if high else 147
                        scenes = {scene: compare(x, center, sides[-1, a == high], sides[1, b == high], hz)
                                  for scene, (a, b) in SCENES.items()}
                        yield dict(seed=seed, shape=shape, gapBins=gap, phaseDeg=phase,
                                   expectedHz=hz, scenes=scenes)


def isolated(notes, start, *, upper_hz=MAX_HZ):
    """Require a single annotation throughout all three half-open windows."""
    if not MIN_HZ <= upper_hz <= 1400:
        raise ValueError("Expected a selection ceiling from 80 to 1400 Hz")
    for i, (a, b, midi) in enumerate(notes):
        hz = 440*2**((midi-69)/12)
        first = (a+b-3*LONG)//2
        end = first+3*LONG
        if not (MIN_HZ <= hz <= upper_hz and start <= first and end <= start+END
                and a <= first and end <= b):
            continue
        if any(j != i and u < end and v > first for j, (u, v, _) in enumerate(notes)):
            continue
        yield first, midi, hz


def recordings(folder):
    for take, start, samples, _ in passages(folder):
        rows = []
        for frame, midi, hz in isolated(read_notes(folder, take), start):
            i = frame-start
            blocks = [samples[j:j+LONG] for j in range(i, i+3*LONG, LONG)]
            left, center, right = map(observations, blocks)
            rows.append(dict(processed=[frame, frame+3*LONG], midi=midi, expectedHz=hz,
                             **compare(blocks[1], center, left, right, hz)))
        yield dict(id=take["id"], instrument=take["instrument"], wavSha256=take["wavSha256"],
                   csvSha256=take["csvSha256"], requested=[start, start+END], rows=rows)


def counts(rows, metric):
    return dict(Counter(r["default"][metric]["outcome"]+"->"+r["extended"][metric]["outcome"]
                        for r in rows))


def audit(takes):
    """Identify possible harmonic collisions without treating annotations as measured F0."""
    rows = []
    for take in takes:
        cursor, end = take["requested"]
        gaps = []
        for r in take["rows"]:
            a, b = r["processed"]
            if not cursor <= a < b <= end or b-a != 3*LONG:
                raise ValueError("Invalid or overlapping source frames")
            if cursor < a:
                gaps.append([cursor, a])
            cursor = b
            old, new = r["default"], r["extended"]
            hz = r["expectedHz"]
            r["nearHarmonics"] = []
            for f in new["removedHz"]:
                order = round(f/hz)
                if (4500 <= f < 5000 and order >= 2 and
                        abs(f-order*hz) <= RATE/(2*LONG)):
                    r["nearHarmonics"].append(dict(hz=f, order=order, offsetHz=f-order*hz))
            before = old["native"]["errorCents"]
            after = new["native"]["errorCents"]
            r["absoluteErrorChangeCents"] = (None if before is None or after is None
                                             else abs(after)-abs(before))
            rows.append(r)
        if cursor < end:
            gaps.append([cursor, end])
        take["unprocessed"] = gaps
    hits = [r for r in rows if r["nearHarmonics"]]
    return dict(total=len(rows), nearHarmonics=len(hits), nearOutcomes=counts(hits, "native"),
                changedProjections=sum(r["default"]["removedHz"] != r["extended"]["removedHz"]
                                       for r in rows))


def check_missing(folder, report):
    """Recheck abstentions on the unprojected center, without using MIDI as a lag."""
    result = {}
    for t, (take, start, samples, _) in zip(report["recordings"], passages(folder), strict=True):
        if (t["wavSha256"] != take["wavSha256"] or t["csvSha256"] != take["csvSha256"]
                or t["requested"] != [start, start+END]):
            raise ValueError("Mismatched recording or interval")
        counts = result.setdefault(take["instrument"], dict(noPeriod=0, hasPeriod=0, flat=0))
        for r in t["rows"]:
            if r["default"]["native"]["outcome"] != "missing":
                continue
            a, b = r["processed"]
            if not start <= a < b <= start+END or b-a != 3*LONG:
                raise ValueError("Invalid source frames")
            x = samples[a-start+LONG:b-start-LONG]
            key = "flat" if max(x)-min(x) < 1e-8 else "noPeriod" if period(x) is None else "hasPeriod"
            counts[key] += 1
    return result


def study(folder):
    takes = list(recordings(folder))
    groups = {inst: [r for t in takes if t["instrument"] == inst for r in t["rows"]]
              for inst in sorted({t["instrument"] for t in takes})}
    def summary(rows):
        return {k: counts(rows, k) for k in ("native", "candidate")}
    totals = {k: summary(v) for k, v in groups.items()}
    print(totals, flush=True)
    controls = list(transitions())
    for scene in SCENES:
        totals[scene] = summary([r["scenes"][scene] for r in controls])
    print({s: totals[s] for s in SCENES})
    return dict(contract="onset-search-transfer/1", sampleRateHz=RATE, channels=1,
                windowFrames=LONG, searchBins=LIMITS, confidence=None, toleranceCents=25,
                audit=audit(takes), recordings=takes, controls=controls, counts=totals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
