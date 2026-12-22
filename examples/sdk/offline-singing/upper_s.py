"""Test a bounded upper-band adjustment on held-out vowel orders."""
import math
from pathlib import Path
import sys

from band_s import cases as prior_cases, phrase, synthesize
from dual_s import (band_level, compact_weight, connected_mix, encode, mixes, previous_by_voice,
                    process, projection, relative, rms, save)


def cases(root):
    for midi in (62, 74):
        for order in ("aeo", "oua"):
            for cast in ("original", "reverse"):
                yield root / str(midi) / order / cast, phrase(midi, order), cast


def generate(root):
    root.mkdir(parents=True)
    for folder, source, cast in cases(root):
        folder.parent.mkdir(parents=True, exist_ok=True)
        synthesize(folder, reverse=cast == "reverse", source=source)


def levels(x):
    if not 300 <= len(x) <= 1200 or not any(x):
        return None
    high = rms(projection(x, 10000, 14000))
    wide = band_level(x)
    if not high or wide is None or not any(projection(x, 5000, 9000)):
        return None
    return wide, relative(x), 20*math.log10(high/rms(x))


def adjust(source, current):
    if len(source) != len(current):
        raise ValueError("mismatched consonant lengths")
    ref, start = levels(source), levels(current)
    if ref is None or start is None or abs(ref[2]-start[2]) <= .02:
        return current, None
    # Apply a small phase-preserving component with zero weight at both ends.
    high = projection(current, 10000, 14000)
    taper = [compact_weight(min(i, len(current)-1-i, 40)) for i in range(len(current))]
    increment = min(.08, max(-.08, 10**((ref[2]-start[2])/20)-1))
    peak = min(32767, math.ceil(max(map(abs, source))*10**.15))
    energy = sum(x*x for x in current)
    best, report = current, None
    error = abs(ref[2]-start[2])
    for fraction in (1.2, 1, .75, .5, .25):
        coeff = min(.08, max(-.08, fraction*increment))
        wave = [x+t*coeff*h for x,t,h in zip(current,taper,high)]
        # Restore energy without moving the boundaries.
        p = sum((x*t)**2 for x,t in zip(wave,taper))
        q = sum(x*x*t for x,t in zip(wave,taper))
        r = sum(x*x for x in wave)-energy
        if q <= 0 or q*q < p*r:
            continue
        scale = -r/(q+math.sqrt(q*q-p*r))
        out = [round(x*(1+t*scale)) for x,t in zip(wave,taper)]
        if max(map(abs,out)) > peak or abs(20*math.log10(rms(out)/rms(current))) > .0005:
            continue
        end = levels(out)
        if end is None or any(abs(end[i]-ref[i]) > abs(start[i]-ref[i])+.005 for i in (0,1)):
            continue
        delta = abs(end[2]-ref[2])
        if delta < error and delta+.01 <= abs(start[2]-ref[2]):
            error = delta
            best = out
            report = dict(coefficient=coeff, sourceDb=ref, beforeDb=start, afterDb=end)
    return best, report


def apply(job, spans, audio):
    rows, clips = process(job, spans, audio)
    origin = job["pcm"]["startFrame"]
    out = clips["dual"].copy()
    for row in rows:
        if row["requiredDb"] > 0:
            a,b = row["startFrame"]-origin, row["endFrame"]-origin
            out[a:b], row["upper"] = adjust(clips["joined"][a:b], clips["dual"][a:b])
    clips["upper"] = out
    return rows, clips


def audition(root, dest, inputs):
    dest.mkdir(parents=True)
    for folder, source, cast in inputs(root):
        if (folder / "paired.ostf").read_bytes() != source:
            raise ValueError("unexpected source")
        takes = previous_by_voice(folder / "edit")
        job = takes["voice.lead"][0]
        for db, spans, audio in mixes(takes, source, connect=connected_mix):
            target = dest / folder.relative_to(root) / str(db)
            target.mkdir(parents=True)
            details, clips = apply(job, spans, audio)
            report = dict(sourceSha256=job["sourceSha256"], startFrame=job["pcm"]["startFrame"],
                          frameCount=len(clips["upper"]), lowerDb=db, gains={}, rows=details)
            for name in ("joined", "dual", "upper"):
                mix = clips[name]
                gain = 2048 / rms(mix)
                report["gains"][name] = gain
                save(target / (name + ".wav"), [round(v * gain) for v in mix])
            (target / "upper.json").write_bytes(encode(report))
        print(folder.parts[-3:], flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    audition(root, Path(sys.argv[2]), cases)
    if len(sys.argv) == 5:
        audition(Path(sys.argv[3]), Path(sys.argv[4]), prior_cases)
