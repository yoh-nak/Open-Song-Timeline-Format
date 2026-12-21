"""Compare short fricatives at two registers and two vowel orders."""
import json
import math
from pathlib import Path
import sys

from paired_mix import friction_band
from short_s import (connected_mix, encode, inside, mixes, previous_by_voice, rms,
                     save, score, shape, support, synthesize)


def phrase(midi, order):
    song = json.loads(score(8, 24))
    lyrics = song["lyrics"]
    for i, symbol in zip((7, 8, 9), order, strict=True):
        unit = lyrics["units"][i]
        unit["text"] = unit["pronunciation"] = "s" + symbol
        unit["phonetics"][0]["symbols"] = ["s", symbol]
        for track in song["tracks"]:
            clip = track["clips"][0]
            note = clip["notes"][i]
            if track["id"] == "lead":
                note["pitch"] = midi - (2 if i == 8 else 0)
            events = clip["vocalPerformances"][0]["phonemeEvents"]
            vowel, = [p for p in events if p.get("noteId") == note["id"]]
            vowel["symbol"] = symbol
    lyrics["phrases"][0]["text"] = " ".join(u["text"] for u in lyrics["units"])
    return encode(song)


def cases(root):
    for midi in (57, 69):
        for order in ("eau", "uoe"):
            for cast in ("original", "reverse"):
                yield root / str(midi) / order / cast, phrase(midi, order), cast


def generate(root):
    root.mkdir(parents=True)
    for folder, source, cast in cases(root):
        folder.parent.mkdir(parents=True, exist_ok=True)
        synthesize(folder, reverse=cast == "reverse", source=source)


def band_level(samples):
    if len(samples) <= 32 or not any(samples):
        return None
    high = rms(friction_band(samples))
    return 20*math.log10(high/rms(samples)) if high else None


def select(samples, required):
    # Keep the reference fade unless another fade preserves the relative
    # friction-band level better at the same requested loudness.
    reference = shape(samples, required)
    level = band_level(samples)
    if level is None or required <= 0:
        return reference
    target = min(3, required)
    base = rms(samples)

    def rank(candidate):
        wave, peak, ramp = candidate
        error = abs(20*math.log10(rms(wave)/base)-target)
        current = band_level(wave)
        drift = abs(current-level) if current is not None else math.inf
        return max(0, error-.001), drift, -ramp

    choices = [reference, shape(samples, required, compact=True)]
    for ramp in (48, 54, 60, 66, 72):
        if ramp < len(samples)//4:
            choices.append(shape(samples, required, max_ramp=ramp))
    return min(choices, key=rank)


def balance(origin, rows, joined):
    details, previous = inside(origin, rows, joined)
    result = previous.copy()
    for row in details:
        a, b = row["startFrame"]-origin, row["endFrame"]-origin
        source = joined[a:b]
        wave, peak, ramp = select(source, row["requiredDb"])
        result[a:b] = wave
        row.update(referenceRampFrames=row["rampFrames"], rampFrames=ramp, peakDb=peak,
                   achievedDb=20*math.log10(rms(wave)/rms(source)) if any(source) else 0,
                   bandDb=[band_level(s) for s in (source, previous[a:b], wave)])
    return details, previous, result


def audition(root):
    for folder, source, cast in cases(root):
        if (folder / "paired.ostf").read_bytes() != source:
            raise ValueError("unexpected register or vowel order")
        takes = previous_by_voice(folder / "edit")
        job = takes["voice.lead"][0]
        for db, spans, audio in mixes(takes, source, connect=connected_mix):
            target = folder / str(db)
            target.mkdir()
            rows, _ = support(job, spans, audio["weighted"], audio["joined"])
            origin = job["pcm"]["startFrame"]
            details, audio["inside"], audio["band"] = balance(origin, rows, audio["joined"])
            report = dict(sourceSha256=job["sourceSha256"], startFrame=origin,
                          frameCount=len(audio["joined"]), lowerDb=db, gains={}, rows=details)
            for name in ("joined", "inside", "band"):
                mix = audio[name]
                gain = 2048 / rms(mix)
                report["gains"][name] = gain
                save(target / (name + ".wav"), [round(v * gain) for v in mix])
            (target / "band.json").write_bytes(encode(report))
        print(folder, flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    audition(root)
