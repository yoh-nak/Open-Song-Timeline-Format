"""Compare short /s/ support with and without gain on adjacent vowels."""
import json
import math
from pathlib import Path
import sys

from chain_s import chain, connected_mix, encode, mixes, previous_by_voice, rms, save, support, synthesize


def score(ticks, velocity):
    song = json.loads(chain(False, velocity))
    events = song["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    for i in (8, 9):
        vowel, = [p for p in events if p["id"] == f"v.lead.{i-1}"]
        consonant, = [p for p in events if p["id"] == f"s.lead.{i}"]
        delta = consonant["duration"] - ticks
        vowel["duration"] += delta
        consonant["start"] += delta
        consonant["duration"] = ticks
    return encode(song)


def cases(root):
    for ticks in (8, 16):
        for velocity in (24, 80):
            for cast in ("original", "reverse"):
                yield root / str(ticks) / str(velocity) / cast, score(ticks, velocity), cast


def generate(root):
    root.mkdir(parents=True)
    for folder, source, cast in cases(root):
        folder.parent.mkdir(parents=True, exist_ok=True)
        synthesize(folder, reverse=cast == "reverse", source=source)


def compact_weight(i):
    """Integral of a unit trapezoid with 8-frame acceleration and braking."""
    if i < 8:
        return i*i/512
    if i <= 32:
        return (i-4)/32
    return 1-(40-i)**2/512


def shape(samples, required, *, max_ramp=96, compact=False):
    """Fit the requested RMS increase inside one phone, with unity endpoints."""
    size = len(samples)
    ramp = min(max_ramp, size//4)
    if ramp < 2 or required <= 0 or not any(samples):
        return samples.copy(), 0.0, 0
    if compact and ramp >= 40:
        ramp = 40
        envelope = [compact_weight(min(i, size-1-i, ramp)) for i in range(size)]
    else:
        envelope = [(1-math.cos(math.pi*min(i, size-1-i, ramp)/ramp))/2 for i in range(size)]
    # Limit only where gain is applied. A full-scale vowel must not silence the boost.
    limit = 3.0
    for sample, weight in zip(samples, envelope):
        if sample and weight:
            limit = min(limit, max(0, 20*math.log10(32767/abs(sample))/weight))

    def apply(db):
        return [round(v*10**(w*db/20)) for v, w in zip(samples, envelope)]

    target = rms(samples)*10**(min(required, 3)/20)
    lo, hi = 0.0, limit
    if rms(apply(hi)) < target:
        # Try a shorter fade only if the longer one missed the target.
        # At 48 kHz, 48 frames still bound the peak slope to 0.1 dB/frame.
        out = apply(hi)
        if ramp > 48:
            trial = shape(samples, required, max_ramp=48)
            if abs(rms(trial[0])-target) < abs(rms(out)-target):
                return trial
        return out, hi, ramp
    for _ in range(16):
        mid = (lo+hi)/2
        if rms(apply(mid)) < target:
            lo = mid
        else:
            hi = mid
    return apply(hi), hi, ramp


def inside(origin, rows, joined):
    result = joined.copy()
    details = []
    last = 0
    for row in rows:
        a, b = row["startFrame"]-origin, row["endFrame"]-origin
        if not last <= a < b <= len(joined):
            raise ValueError("unordered or out-of-range consonant")
        last = b
        part, peak, ramp = shape(joined[a:b], row["requiredDb"])
        result[a:b] = part
        before = rms(joined[a:b])
        achieved = 20*math.log10(rms(part)/before) if before else 0
        details.append(dict(phone=row["phone"], startFrame=row["startFrame"], endFrame=row["endFrame"],
                            requiredDb=row["requiredDb"], peakDb=peak, achievedDb=achieved, rampFrames=ramp))
    return details, result


def audition(root):
    for folder, source, cast in cases(root):
        if (folder / "paired.ostf").read_bytes() != source:
            raise ValueError("unexpected short consonant input")
        takes = previous_by_voice(folder / "edit")
        job = takes["voice.lead"][0]
        for db, spans, audio in mixes(takes, source, connect=connected_mix):
            target = folder / str(db)
            target.mkdir()
            rows, audio["supported"] = support(job, spans, audio["weighted"], audio["joined"])
            origin = job["pcm"]["startFrame"]
            details, audio["inside"] = inside(origin, rows, audio["joined"])
            report = dict(sourceSha256=job["sourceSha256"], startFrame=origin,
                          frameCount=len(audio["joined"]), lowerDb=db, gains={}, rows=details)
            for name in ("joined", "supported", "inside"):
                mix = audio[name]
                gain = 2048 / rms(mix)
                report["gains"][name] = gain
                save(target / (name + ".wav"), [round(v * gain) for v in mix])
            (target / "inside.json").write_bytes(encode(report))
        print(folder, flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    audition(root)
