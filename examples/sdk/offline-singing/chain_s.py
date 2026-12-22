"""Three lead syllables over one held lower vowel at 48 kHz."""
import json
import math
from pathlib import Path
import sys

from joined_s import connected_mix, encode, mixes, phrase, previous_by_voice, rms, save, synthesize, transitions


def chain(rest, velocity):
    song = json.loads(phrase(False, velocity))
    lead, lower = [t["clips"][0] for t in song["tracks"]]
    perf = lead["vocalPerformances"][0]
    start = 3616 + (48 if rest else 0)
    lead["notes"][9].update(start=start, duration=4800-start)
    if rest:
        lead["notes"][8]["duration"] = 104
    for p in perf["phonemeEvents"]:
        if p["id"] == "v.lead.8":
            p["duration"] = 104
        if p["id"] == "s.lead.9":
            p.update(start=start-24, duration=24)
        if p["id"] == "v.lead.9":
            p.update(start=start, duration=4800-start)
    for p in perf["pitchCurves"][-1]["points"][:3]:
        p["at"] += start-4320

    perf = lower["vocalPerformances"][0]
    lower["notes"][6]["duration"] += 96
    lower["notes"][7]["start"] += 96
    lower["notes"][8]["start"] += 96
    lower["notes"][8]["duration"] -= 96
    for p in perf["phonemeEvents"]:
        if p["id"] == "v.lower.6":
            p["duration"] += 96
        if p["unitId"] in ("u.7", "u.8"):
            p["start"] += 96
        if p["id"] == "v.lower.8":
            p["duration"] -= 96
    for p in perf["pitchCurves"][2]["points"]:
        p["at"] += 96
    return encode(song)


def cases(root):
    for gap in ("chain", "rest"):
        for velocity in (24, 80):
            for cast in ("original", "reverse"):
                yield root / gap / str(velocity) / cast, chain(gap == "rest", velocity), cast


def generate(root):
    root.mkdir(parents=True)
    for folder, source, cast in cases(root):
        folder.parent.mkdir(parents=True, exist_ok=True)
        synthesize(folder, reverse=cast == "reverse", source=source)


def support(lead, spans, independent, joined):
    """Restore up to 3 dB on a connected /s/ with a 10 ms cosine shoulder."""
    origin = lead["pcm"]["startFrame"]
    result = joined.copy()
    rows = []
    last = 0
    for seg in transitions(lead, spans):
        a, b = seg["startFrame"]-origin, seg["endFrame"]-origin
        phone, = [p for p in lead["phonemes"] if p["symbol"] == "s"
                  and a <= p["startFrame"]-origin < p["endFrame"]-origin <= b]
        start, end = phone["startFrame"]-origin, phone["endFrame"]-origin
        if not last <= a <= start-480 < end+480 <= b <= len(joined):
            raise ValueError("unsupported transition geometry")
        last = b
        x, y = rms(independent[start:end]), rms(joined[start:end])
        need = max(0, 20*math.log10(x/y)-3) if x and y else 0
        peak = max(map(abs, joined[start-480:end+480]))
        headroom = max(0, 20*math.log10(32767/peak)) if peak else 0
        gain = min(3, need, headroom)
        for i in range(start-480, end+480):
            t = min(i-start+480, end+479-i, 480)/480
            result[i] = round(joined[i] * 10**(gain*(1-math.cos(math.pi*t))/40))
        rows.append(dict(phone=phone["id"], startFrame=start+origin, endFrame=end+origin,
                         gainDb=gain, requiredDb=need, headroomDb=headroom))
    return rows, result


def audition(root):
    for folder, source, cast in cases(root):
        if (folder / "paired.ostf").read_bytes() != source:
            raise ValueError("unexpected three-syllable input")
        takes = previous_by_voice(folder / "edit")
        job = takes["voice.lead"][0]
        for db, spans, audio in mixes(takes, source, connect=connected_mix):
            target = folder / str(db)
            target.mkdir()
            rows, audio["supported"] = support(job, spans, audio["weighted"], audio["joined"])
            report = dict(sourceSha256=job["sourceSha256"], startFrame=job["pcm"]["startFrame"],
                          frameCount=len(audio["joined"]), spans=spans, lowerDb=db, gains={}, rows=rows)
            for name in ("weighted", "joined", "supported"):
                mix = audio[name]
                gain = 2048 / rms(mix)
                report["gains"][name] = gain
                save(target / (name + ".wav"), [round(v * gain) for v in mix])
            (target / "supported.json").write_bytes(encode(report))
        print(folder, flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    audition(root)
