"""Map the three aligned syllables in the example Score to a small formant synthesizer."""
import argparse
import json
import math
from pathlib import Path
import random

from ostf_sdk import OstfpLimits, open_project
from pcm import RATE, frequency, taper, write_wav


FORMANTS = {"a": (780, 1200), "i": (320, 2200), "u": (380, 950)}
DEFAULT = dict(pitch=0, brightness=1.2, formants=1.0, consonant=1.0, breath=1.0)
VARIANT = dict(pitch=2, brightness=0.75, formants=1.22, consonant=0.18, breath=3.0)


def read_notes():
    data = Path(__file__).with_name("syllables.ostf").read_bytes()
    limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=10)
    score = json.loads(open_project(data, limits).original.copy_bytes())
    tempo, = score["timeline"]["tempoChanges"]
    if tempo["at"] != 0:
        raise ValueError("The example requires a constant tempo from tick zero")
    frames_per_tick = RATE * 60 / (score["ppq"] * tempo["bpm"])
    lyrics = score["lyrics"]
    voice, = lyrics["voices"]
    track = next(t for t in score["tracks"] if t["id"] == voice["trackId"])
    notes = {n["id"]: (clip["start"] + n["start"], n) for clip in track["clips"] for n in clip["notes"]}
    units = {u["id"]: u for u in lyrics["units"]}
    events = []
    for link in lyrics["alignments"]:
        if link["voiceId"] == voice["id"]:
            n, = link["noteIds"]
            u, = link["unitIds"]
            pronunciation, = units[u]["phonetics"]
            if pronunciation["alphabet"] != "ipa":
                raise ValueError("The example requires IPA")
            tick, note = notes[n]
            events.append((round(tick * frames_per_tick), round((tick + note["duration"]) * frames_per_tick),
                           note["pitch"], pronunciation["symbols"]))
    return sorted(events)


def vowel_weights(f0, vowel, controls):
    centers = [f * controls["formants"] for f in FORMANTS[vowel]]
    weights = []
    for k in range(1, min(16, math.ceil(RATE / (2 * f0)))):
        peaks = sum(math.exp(-0.5 * ((k * f0 - center) / 170) ** 2) for center in centers)
        weights.append((0.25 + 2.4 * peaks) / k ** controls["brightness"])
    return weights


def render(events, controls):
    origin = events[0][0]
    samples = [0.0] * (max(end for _, end, _, _ in events) - origin)
    noise = random.Random(19)
    for start, end, pitch, symbols in events:
        vowel = symbols[-1]
        if symbols not in ([vowel], ["s", vowel]):
            raise ValueError("Only the three fixture syllables are supported")
        f0 = frequency(pitch + controls["pitch"])
        weights = vowel_weights(f0, vowel, controls)
        length = end - start
        fricative = round(0.085 * RATE) if len(symbols) == 2 else 0
        previous = 0.0
        for i in range(length):
            white = noise.uniform(-1, 1)
            hiss = (white - previous) / 2
            previous = white
            if i < fricative:
                value = 4200 * controls["consonant"] * hiss * taper(i, fricative, 64)
            else:
                phase = math.tau * f0 * (i - fricative) / RATE
                voiced = sum(w * math.sin(k * phase) for k, w in enumerate(weights, 1))
                breath = max(0, 1 - (length - i) / (0.1 * RATE))
                value = (4400 * voiced + 1100 * breath * controls["breath"] * hiss)
                value *= taper(i - fricative, length - fricative, 160)
            samples[start - origin + i] = value
    return samples


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new output directory")
    parser.add_argument("--control", choices=VARIANT, default="consonant")
    args = parser.parse_args()
    events = read_notes()
    args.directory.mkdir()
    write_wav(args.directory / "base.wav", render(events, DEFAULT))
    write_wav(args.directory / (args.control + ".wav"),
              render(events, {**DEFAULT, args.control: VARIANT[args.control]}))
    print("Excerpt origin (frames):", events[0][0], "Control:", args.control)
