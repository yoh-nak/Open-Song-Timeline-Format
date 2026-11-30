"""Draw the workshop figures from the supplied Scores and 12 kHz listening files."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
import struct
import wave
from xml.etree import ElementTree as ET
import zipfile


HERE = Path(__file__).resolve().parent
INK, TEAL, GOLD, LINE, MUTED = "#f5f2e9", "#81e1ce", "#ffc77e", "#3c5261", "#b3c6d1"


def draw(parent, tag, **attributes):
    return ET.SubElement(parent, tag, {k.replace("_", "-"): str(v) for k, v in attributes.items()})


def label(svg, x, y, value, size=16, color=INK, weight=500):
    draw(svg, "text", x=x, y=y, fill=color, font_family="Arial,sans-serif",
         font_size=size, font_weight=weight).text = value


def box(svg, x, y, width, height, color, radius=0):
    draw(svg, "rect", x=x, y=y, width=width, height=height, rx=radius, fill=color)


def panel(name, height):
    svg = ET.Element("svg", {"xmlns": "http://www.w3.org/2000/svg", "viewBox": f"0 0 800 {height}",
                             "width": "800", "height": str(height), "role": "img"})
    draw(svg, "title").text = name
    box(svg, 0, 0, 800, height, "#172a37", 14)
    return svg


def roll():
    base = json.loads((HERE / "song/base.ostf").read_bytes())
    with zipfile.ZipFile(HERE / "song/variation.ostfp") as archive:
        variation = json.loads(archive.read("score.ostf"))
    svg = panel("Daybreak · six bars", 318)
    label(svg, 22, 35, "Daybreak", 25, weight=700)
    label(svg, 434, 33, "6/8     |     ♩ = 72     |     PPQ 960", 18, MUTED)
    scale = 648 / base["timeline"]["duration"]
    for section in base["timeline"]["sections"]:
        x = 122 + section["start"] * scale
        box(svg, x, 51, section["duration"] * scale - 2, 24, "#2b4453", 3)
        label(svg, x + 9, 68, section["name"], 14)
    for i, c in enumerate(base["harmony"]["chords"]):
        x = 122 + c["start"] * scale
        if i == 3:
            box(svg, x, 77, c["duration"] * scale - 2, 203, "#483e34", 3)
        box(svg, x, 79, 1, 200, LINE)
        label(svg, x + 7, 101, c["label"], 20, GOLD if i == 3 else INK, 700)
        label(svg, x, 300, f"{i*2.5:g}", 14, MUTED)
    label(svg, 748, 300, "15 s", 14, MUTED)
    for title, track, center, low, color in [
            ("Piano", base["tracks"][0], 152, 60, TEAL),
            ("Bass · A", base["tracks"][1], 208, 41, MUTED),
            ("Bass · B", variation["tracks"][1], 267, 41, GOLD)]:
        label(svg, 22, center - 4, title, 16, color, 700)
        for clip in track["clips"]:
            for note in clip["notes"]:
                x = 122 + (clip["start"] + note["start"]) * scale
                y = center - (note["pitch"] - low) * 2.8
                box(svg, x + 1, round(y, 1), note["duration"] * scale - 2, 6, color, 2)
    return svg


def pcm(path):
    with wave.open(str(HERE / path)) as wav:
        assert (wav.getframerate(), wav.getnchannels(), wav.getsampwidth()) == (12000, 1, 2)
        return [x for x, in struct.iter_unpack("<h", wav.readframes(wav.getnframes()))]


def amplitude(data, hz):
    re = im = 0
    for i, value in enumerate(data):
        phase = math.tau * hz * i / 12000
        re += value * math.cos(phase)
        im += value * math.sin(phase)
    return 2 * math.hypot(re, im) / len(data)


def trace(svg, points, color):
    draw(svg, "polyline", points=" ".join(f"{x:.1f},{y:.1f}" for x, y in points),
         fill="none", stroke=color, stroke_width=1.8, stroke_linejoin="round")


def audio():
    svg = panel("A/B · component levels and dropout", 352)
    label(svg, 23, 37, "C4  +  E4  +  G4", 24, weight=700)
    label(svg, 418, 37, "480–520 ms", 23, weight=700)
    label(svg, 23, 65, "E4 → F4    /    +100 ¢", 16, MUTED)
    label(svg, 418, 65, "300 Hz   +   600 Hz", 16, MUTED)
    levels = [pcm("sound/mix.wav"), pcm("sound/retuned.wav")]
    for k, (hz, note) in enumerate([(262, "C4"), (330, "E4"), (330*2**(1/12), "F4"), (392, "G4")]):
        x = 34 + k * 83
        for dx, data, color in zip((0, 20), levels, (TEAL, GOLD)):
            h = amplitude(data, hz) / 40
            box(svg, x + dx, 252 - h, 16, h, color, 2)
        label(svg, x + 2, 278, note, 16)
    box(svg, 22, 253, 344, 1, LINE)
    for y, name, color in [(142, "damaged", TEAL), (224, "repaired", GOLD)]:
        data = pcm("sound/" + name + ".wav")
        box(svg, 493, y - 30, 205, 61, "#314250", 2)
        box(svg, 415, y, 360, 1, LINE)
        # Show 465..535 ms, including both splice boundaries.
        trace(svg, [(415 + i * 360/840, y - data[5580+i]/190) for i in range(840)], color)
    for x, text in [(417,"465"), (494,"480"), (688,"520"), (748,"535")]:
        label(svg, x, 278, text, 13, MUTED)
    for x, color, text in [(25,TEAL,"A"),(91,GOLD,"B")]:
        box(svg, x, 310, 20, 7, color, 2)
        label(svg, x + 26, 319, text, 15)
    label(svg, 664, 318, "t  /  ms", 15, MUTED)
    return svg


def voice():
    svg = panel("IPA · Score time and consonant A/B", 257)
    label(svg, 23, 38, "/s a/      /i/      /u/", 25, weight=700)
    label(svg, 575, 36, "♩ = 96     |     4/4", 17, MUTED)
    length = len(pcm("voice/base.wav"))
    for start, pitch in [(0, "C4"), (7500, "E4"), (15000, "G4")]:
        x = 116 + start / length * 648
        label(svg, x + 3, 75, pitch, 18, weight=700)
        label(svg, x, 235, f"{2.5 + start/12000:g} s", 15, MUTED)
        box(svg, x, 86, 1, 120, LINE)
    label(svg, 710, 235, "4.375 s", 15, MUTED)
    box(svg, 116, 85, 648 * 1020 / length, 120, "#494134", 2)
    for y, name, mark, color in [(118, "base","A", TEAL), (179, "consonant","B", GOLD)]:
        label(svg, 35, y + 6, mark, 18, color, 700)
        data = pcm("voice/" + name + ".wav")
        # Each column shows the peak absolute PCM amplitude in its own bin.
        for x in range(324):
            group = data[x*length//324:(x+1)*length//324]
            h = max(abs(v) for v in group) / 410
            box(svg, 116 + 2*x, y-h, 2, 2*h, color)
    return svg


def exchange_ranges():
    data = (HERE / "song/variation.ostfp").read_bytes()
    middle, size = len(data) // 2, len(data)
    svg = panel("Daybreak · Efficient Exchange", 230)
    label(svg, 22, 34, "variation.ostfp", 23, weight=700)
    label(svg, 429, 33, "JavaScript  ⇄  Python", 18, MUTED)
    x, width = 202, 550
    for offset in (0, middle, size):
        label(svg, x + width * offset / size - 4, 65, str(offset), 14, MUTED)
    for i, (name, lo, hi, color) in enumerate((
            ("First reply", middle, size, GOLD), ("Second reply", 0, middle, TEAL),
            ("Restored file", 0, size, INK))):
        y = 79 + 38 * i
        label(svg, 22, y + 16, name, 17)
        box(svg, x, y, width, 19, "#2b4453", 3)
        box(svg, x + width * lo / size, y, width * (hi - lo) / size, 19, color, 3)
    label(svg, 22, 206, "SHA-256", 16, MUTED)
    label(svg, x, 206, sha256(data).hexdigest()[:24] + "…", 17)
    return svg


def recording_identity():
    files = ["song/base.wav", "song/variation.wav"]
    score = json.loads((HERE / "daybreak-with-audio.ostf").read_bytes())
    pin = next(r["sha256"] for r in score["resources"] if r["id"] == "daybreak.preview")
    original, alternate = (pcm(path) for path in files)
    assert len(original) == len(alternate)
    changed = [i for i, (a, b) in enumerate(zip(original, alternate)) if a != b]
    svg = panel("Daybreak · WAV · SHA-256", 235)
    label(svg, 24, 32, "daybreak.preview", 23, weight=700)
    label(svg, 303, 32, f"resources[].sha256  =  {pin[:12]}…", 17)
    # Each bar is the peak difference between the two PCM streams in a 50 ms bin.
    label(svg, 24, 187, "Δ PCM", 18, GOLD)
    box(svg, 129, 182, 630, 1, MUTED)
    for column in range(300):
        start, end = column * len(original) // 300, (column + 1) * len(original) // 300
        peak = max(abs(a - b) for a, b in zip(original[start:end], alternate[start:end]))
        if peak:
            height = max(1, peak * 30 / 32768)
            box(svg, 129 + 2.1 * column, 182 - height, 2.1, height, GOLD)
    for i, filename in enumerate(files):
        raw = (HERE / filename).read_bytes()
        digest = sha256(raw).hexdigest()
        y = 76 + i * 42
        label(svg, 24, y, filename, 18)
        label(svg, 275, y, f"{len(raw)} B", 18, MUTED)
        label(svg, 435, y, digest[:12] + "…", 18)
        label(svg, 620, y, "match" if digest == pin else "mismatch", 19,
              TEAL if digest == pin else GOLD, 700)
    label(svg, 128, 213, "0 s", 15, MUTED)
    label(svg, 415, 213, f"{changed[0]/12000:.3f}–{(changed[-1]+1)/12000:.3f} s", 16, GOLD)
    label(svg, 725, 213, "15 s", 15, MUTED)
    return svg


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new output directory")
    destination = parser.parse_args().directory
    destination.mkdir()
    for key, diagram in [("daybreak", roll()), ("components", audio()), ("syllables", voice()),
                         ("recording-identity", recording_identity()), ("exchange-ranges", exchange_ranges())]:
        ET.ElementTree(diagram).write(destination / (key + ".svg"), encoding="utf-8")
