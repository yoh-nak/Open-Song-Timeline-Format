"""Optional lead focus for the 48 kHz two-voice dynamics example."""
import math
from pathlib import Path
import sys

from dynamics_s import score
from high_s import compare, correct, encode, previous_by_voice, rms, save
from shift_s import limited


def windows(lead, lower):
    vowels = {"a", "e", "i", "o", "u", "ɯ"}
    phones = lead["phonemes"]
    for s, v in zip(phones, phones[1:]):
        start = v["startFrame"]
        if (s.get("namespace") is not None or v.get("namespace") is not None
                or s["alphabet"] != "ipa" or v["alphabet"] != "ipa"
                or s["symbol"] != "s" or v["symbol"] not in vowels
                or s["endFrame"] != start or s["resolvedNoteId"] != v["resolvedNoteId"]):
            continue
        for held in lower["phonemes"]:
            end = min(start + 3840, v["endFrame"], held["endFrame"])
            if (held.get("namespace") is None and held["alphabet"] == "ipa" and held["symbol"] in vowels
                    and held["startFrame"] <= start - 3840 and end - start >= 2304):
                yield dict(lead=v["id"], lower=held["id"], startFrame=start, endFrame=end)


def focus(samples, origin, spans):
    out = samples.copy()
    last = 0
    for span in spans:
        a, b = span["startFrame"] - origin, span["endFrame"] - origin
        if not last <= a < b <= len(samples):
            raise ValueError("unordered, overlapping or out-of-range vowel spans")
        for i in range(a, b):
            t = min(i - a, b - 1 - i, 1152) / 1152
            gain = 10 ** (-span.get("depthDb", 6) * (1 - math.cos(math.pi * t)) / 40)
            out[i] = round(samples[i] * gain)
        last = b
    return out


def prepare(takes, source):
    lead, lower = (takes[k][0] for k in ("voice.lead", "voice.lower"))
    spans = list(windows(lead, lower))
    stems = {}

    def process(job, samples, events):
        data, changes = correct(job, samples, events, dense=True, local=limited)
        stems[job["voice"]["id"]] = data
        return data, changes

    _, _, before = compare(takes, source, processor=process)
    return stems, spans, before


def render(takes, source):
    stems, spans, before = prepare(takes, source)
    lower = takes["voice.lower"][0]
    attenuated = focus(stems["voice.lower"], lower["pcm"]["startFrame"], spans)

    def replay(job, samples, events):
        key = job["voice"]["id"]
        return (attenuated if key == "voice.lower" else stems[key]), []

    _, _, after = compare(takes, source, processor=replay)
    return spans, before, after


def audition(root, dest):
    dest.mkdir(parents=True)
    for label in ("original", "reverse"):
        clips = []
        for velocity in (24, 80):
            folder = root / str(velocity) / label
            source = score(velocity)
            if (folder / "paired.ostf").read_bytes() != source:
                raise ValueError("unexpected dynamics score")
            takes = previous_by_voice(folder / "edit")
            spans, before, after = render(takes, source)
            job = takes["voice.lead"][0]
            path = dest / str(velocity) / label
            path.mkdir(parents=True)
            gains = {}
            for name, mix in (("local", before), ("focus", after)):
                gains[name] = 2048 / rms(mix)
                save(path / (name + ".wav"), [round(v * gains[name]) for v in mix])
            report = dict(sourceSha256=job["sourceSha256"], startFrame=job["pcm"]["startFrame"],
                          frameCount=len(after), gains=gains, spans=spans)
            (path / "focus.json").write_bytes(encode(report))
            clips.append(after)
        scale = 24000 / max(max(map(abs, clip)) for clip in clips)
        save(dest / (label + "-levels.wav"),
             [round(v * scale) for v in clips[0]] + [0] * 24000 + [round(v * scale) for v in clips[1]])


if __name__ == "__main__":
    audition(Path(sys.argv[1]), Path(sys.argv[2]))
