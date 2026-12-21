"""Optional dual-band correction on short consonants in the offline duet."""
import json
from pathlib import Path
import sys

from band_s import balance, cases, connected_mix, encode, mixes, previous_by_voice, save, support
import math
from band_s import band_level, rms
from measure_band_s import relative
from short_s import compact_weight
import cmath


def projection(samples, low, high):
    n = len(samples)
    out = [0.0]*n
    for k in range(math.ceil(n*low/48000), math.floor(n*high/48000)+1):
        basis = [cmath.exp(2j*math.pi*k*i/n) for i in range(n)]
        c = sum(x*b.conjugate() for x,b in zip(samples,basis))*2/n
        for i,b in enumerate(basis):
            out[i] += (c*b).real
    return out


def candidates(samples, wave):
    # Project two disjoint frequency regions without changing their phases.
    n = len(samples)
    center = projection(wave, 5000, 9000)
    broad = projection(wave, 3500, 10000)
    taper = [compact_weight(min(2*i,2*(n-1-i),40)) for i in range(n)]
    target = rms(wave)
    limit = min(32767, math.ceil(max(map(abs,samples))*10**.15))

    def evaluate(mid, side):
        y = [x+t*(mid*c+side*(b-c)) for x,t,c,b in zip(wave,taper,center,broad)]
        p = sum(t*t*x*x for t,x in zip(taper,y))
        q = sum(t*x*x for t,x in zip(taper,y))
        r = sum(x*x for x in y)-n*target**2
        if q <= 0 or q*q < p*r:
            return wave
        scale = -r/(q+math.sqrt(q*q-p*r))
        return [x*(1+t*scale) for x,t in zip(y,taper)]

    def errors(part):
        return band_level(part)-wide, relative(part)-narrow

    wide, narrow = band_level(samples), relative(samples)
    mid = side = 0
    # Bounded Newton steps using finite differences of the two level errors.
    for _ in range(4):
        a,b = errors(evaluate(mid, side))
        c,d = errors(evaluate(mid+.001, side))
        e,f = errors(evaluate(mid, side+.001))
        det = (c-a)*(f-b)-(e-a)*(d-b)
        if abs(det) < 1e-10:
            break
        mid = min(.15,max(-.15,mid+.001*(e*b-a*f)/det))
        side = min(.32,max(-.32,side+.001*(a*d-c*b)/det))
        for t in (1, .75, .5, .25):
            result = list(map(round,evaluate(mid*t,side*t)))
            if max(map(abs,result)) <= limit and abs(20*math.log10(rms(result)/target)) < .0005:
                yield result, mid*t, side*t


def correct(source, reference, current):
    if len(source) != 300 or not all(any(x) for x in (source, reference, current)):
        return current, None
    if any(band_level(x) is None or not any(projection(x, 5000, 9000))
           for x in (source, reference, current)):
        return current, None
    wide, narrow = band_level(source), relative(source)
    previous = abs(relative(reference)-narrow)
    allowed = abs(band_level(current)-wide)
    if abs(relative(current)-narrow) <= previous:
        return current, None
    best, log = current, None
    for wave, mid, side in candidates(source, current):
        a, b = abs(band_level(wave)-wide), abs(relative(wave)-narrow)
        if a <= allowed and b < previous and abs(20*math.log10(rms(wave)/rms(source))) <= 3.001:
            best, previous = wave, b
            log = dict(center=mid, sides=side, wideErrorDb=a, narrowErrorDb=b)
    return best, log


def process(job, spans, audio):
    origin = job["pcm"]["startFrame"]
    joined = audio["joined"]
    rows, _ = support(job, spans, audio["weighted"], joined)
    details, ref, current = balance(origin, rows, joined)
    output = current.copy()
    for row in details:
        a, b = row["startFrame"]-origin, row["endFrame"]-origin
        if row["requiredDb"] > 0:
            output[a:b], row["correction"] = correct(joined[a:b], ref[a:b], current[a:b])
    return details, dict(joined=joined, inside=ref, band=current, dual=output)


def audition(root, dest):
    dest.mkdir(parents=True)
    for folder, source, cast in cases(root):
        if (folder / "paired.ostf").read_bytes() != source:
            raise ValueError("unexpected source")
        takes = previous_by_voice(folder / "edit")
        job = takes["voice.lead"][0]
        for db, spans, audio in mixes(takes, source, connect=connected_mix):
            target = dest / folder.relative_to(root) / str(db)
            target.mkdir(parents=True)
            details, clips = process(job, spans, audio)
            report = dict(sourceSha256=job["sourceSha256"], startFrame=job["pcm"]["startFrame"],
                          frameCount=len(clips["dual"]), lowerDb=db, gains={}, rows=details)
            for name, mix in clips.items():
                gain = 2048 / rms(mix)
                report["gains"][name] = gain
                save(target / (name + ".wav"), [round(v * gain) for v in mix])
            (target / "dual.json").write_bytes(encode(report))
        print(folder.parts[-3:], flush=True)


if __name__ == "__main__":
    audition(Path(sys.argv[1]), Path(sys.argv[2]))
