"""Measure the held vowel before attenuating it in a staggered duet."""
import json
import math
from pathlib import Path
import sys
import struct

from cross_s import render as synthesize
from focus_s import encode, focus, prepare, previous_by_voice, rms, save, score
from paired_mix import pair


def shifted(offset, velocity):
    song = json.loads(score(velocity))
    clip = song["tracks"][1]["clips"][0]
    performance = clip["vocalPerformances"][0]
    delta = offset - 120
    clip["notes"][6]["duration"] += delta
    clip["notes"][7]["start"] += delta
    for phone in performance["phonemeEvents"]:
        if phone["id"] == "v.lower.6":
            phone["duration"] += delta
        if phone["unitId"] == "u.7":
            phone["start"] += delta
    for point in performance["pitchCurves"][2]["points"]:
        point["at"] += delta
    return encode(song)


def fixtures(root):
    for offset in (-48, 0, 96, 120):
        for velocity in (24, 80):
            for label in ("original", "reverse"):
                yield root / str(offset) / str(velocity) / label, offset, velocity, label


def generate(root):
    root.mkdir(parents=True)
    for folder, offset, velocity, label in fixtures(root):
        folder.parent.mkdir(parents=True, exist_ok=True)
        synthesize(folder, reverse=label == "reverse", source=shifted(offset, velocity))


def measure(stems, origin, spans):
    result = []
    for span in spans:
        # Ignore the first 15 ms of the vowel and the release into /s/.
        a = span["startFrame"] - origin + 720
        b = span["endFrame"] - origin - 720
        lead, lower = (rms(stems[key][a:b]) for key in ("voice.lead", "voice.lower"))
        depth = 0.0
        if lead > 0 and lower > 0:
            depth = min(6.0, max(0.0, 20 * math.log10(lower / lead) + 6))
        result.append(dict(span, leadRms=lead, lowerRms=lower, depthDb=depth))
    return result


def mixes(takes, source, *, connect=None):
    stems, spans, original = prepare(takes, source)
    lead, lower = (takes[k][0] for k in ("voice.lead", "voice.lower"))
    origin = lower["pcm"]["startFrame"]

    def body(job, data):
        return job, struct.pack(f"<{len(data)}h", *data), None

    voice = body(lead, stems["voice.lead"])

    def bus(data):
        return pair(voice, body(lower, data), focused=True)[2]

    for db in (0, -9, -18):
        gain = 10 ** (db / 20)
        backing = [round(x * gain) for x in stems["voice.lower"]]
        weighted = measure({**stems, "voice.lower": backing}, origin, spans)
        dry = original if db == 0 else bus(backing)
        fixed = bus(focus(backing, origin, spans)) if spans else dry
        wet = bus(focus(backing, origin, weighted)) if spans else dry
        audio = dict(local=dry, fixed=fixed, weighted=wet)
        if connect is not None:
            audio["joined"] = connect(lead, backing, origin, weighted, wet, bus)
        yield db, weighted, audio


def audition(root):
    for folder, offset, velocity, label in fixtures(root):
        source = shifted(offset, velocity)
        if (folder / "paired.ostf").read_bytes() != source:
            raise ValueError("unexpected staggered input")
        takes = previous_by_voice(folder / "edit")
        job = takes["voice.lead"][0]
        for db, spans, audio in mixes(takes, source):
            target = folder / str(db)
            target.mkdir()
            report = dict(sourceSha256=job["sourceSha256"], startFrame=job["pcm"]["startFrame"],
                          frameCount=len(audio["local"]), spans=spans, lowerDb=db, gains={})
            for name, mix in audio.items():
                gain = 2048 / rms(mix)
                report["gains"][name] = gain
                save(target / (name + ".wav"), [round(v * gain) for v in mix])
            (target / "weighted.json").write_bytes(encode(report))
        print(offset, velocity, label, flush=True)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    audition(root)
