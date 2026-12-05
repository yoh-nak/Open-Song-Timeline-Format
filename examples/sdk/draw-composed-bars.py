# SPDX-License-Identifier: MIT
"""Draw the default and seeded composition examples from their saved Core output."""

from argparse import ArgumentParser
from html import escape
import json
from pathlib import Path

from ostf_sdk import read_core_note_window


LIMIT = 65536
LEFT = 134
WIDTH = 834
PITCH_NAMES = ("C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B")
DRUMS = {"bd": (0, "#3c617a", "Kick"), "sd": (1, "#a45530", "Snare"), "hh": (2, "#526c3c", "Hi-hat")}


def read_score(path):
    core = path.read_bytes()
    score = json.loads(core)
    chords = score["harmony"]["chords"]
    end = score["timeline"]["duration"]
    tracks = {name: read_core_note_window(core, 0, end, LIMIT, 512, track_id=name)
              for name in ("lead", "bass", "drums")}
    return end, chords, tracks


def arrangement(parts, changed, y, heading):
    end, chords, tracks = parts

    def x(tick):
        return LEFT + WIDTH * tick / end

    yield f'<rect x="12" y="{y}" width="976" height="154" rx="12" fill="#f4f7f4"/>'
    yield f'<text x="26" y="{y + 24}" class="heading">{escape(heading)}</text>'
    for index, (chord, highlight) in enumerate(zip(chords, changed, strict=True), 1):
        start = x(chord["start"])
        width = x(chord["start"] + chord["duration"]) - start
        fill = "#f4e4b7" if highlight else "#d7e9e0"
        yield f'<path d="M{start:.2f} {y + 28}v115" stroke="#bccdc7" stroke-dasharray="3 3"/>'
        yield f'<text x="{start + 8:.2f}" y="{y + 24}" class="bar">Bar {index}</text>'
        yield f'<rect x="{start + 3:.2f}" y="{y + 31}" width="{width - 6:.2f}" height="22" rx="4" fill="{fill}"/>'
        yield f'<text x="{start + 10:.2f}" y="{y + 47}" class="chord">{escape(chord["label"])}</text>'

    for name, label, vertical, fill in (("lead", "Melody", 61, "#257462"), ("bass", "Bass", 88, "#3d5f78")):
        yield f'<text x="27" y="{y + vertical + 14}" class="bar">{label}</text>'
        for note in tracks[name]:
            start, stop = x(note.start_tick), x(note.end_tick)
            pitch = note.pitch
            pitch_label = f"{PITCH_NAMES[pitch % 12]}{pitch // 12 - 1}"
            yield (f'<rect x="{start + 3:.2f}" y="{y + vertical}" width="{stop - start - 6:.2f}" '
                   f'height="20" rx="3" fill="{fill}"/>')
            yield f'<text x="{start + 8:.2f}" y="{y + vertical + 14}" class="note">{pitch_label}</text>'

    yield f'<text x="27" y="{y + 128}" class="bar">Drums</text>'
    for note in tracks["drums"]:
        start, stop = x(note.start_tick), x(note.end_tick)
        row, fill, _ = DRUMS[note.sound_slot_id]
        yield (f'<rect x="{start + 3:.2f}" y="{y + 114 + row * 10}" width="{stop - start - 6:.2f}" '
               f'height="7" rx="2" fill="{fill}"/>')


def draw(first, second):
    expected = [(chord["start"], chord["duration"]) for chord in first[1]]
    if first[0] != second[0] or len(expected) != 4 or expected != [
        (chord["start"], chord["duration"]) for chord in second[1]
    ]:
        raise ValueError("Expected two compositions on the same four-bar grid.")
    changed = [left["label"] != right["label"] for left, right in zip(first[1], second[1], strict=True)]
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="370" viewBox="0 0 1000 370" role="img" aria-labelledby="title desc">',
        '<title id="title">Two arrangements from offline Harmony and Phrase</title>',
        '<desc id="desc">Four bars with actual chord, melody, bass and drum data. Gold highlights changed chord names.</desc>',
        '<style>text{font-family:system-ui,sans-serif;fill:#173643}.heading,.chord{font-weight:700;font-size:15px}'
        '.bar,.note,.legend{font-size:13px}.note{fill:#fff;font-weight:650}</style>',
        '<rect width="1000" height="370" rx="16" fill="#fcfdf9"/>',
    ]
    lines.extend(arrangement(first, changed, 10, "Default"))
    lines.extend(arrangement(second, changed, 178, "Seed 4 · plagal"))
    for index, (_, color, name) in enumerate(DRUMS.values()):
        x = 30 + index * 88
        lines.append(f'<rect x="{x}" y="344" width="14" height="9" rx="2" fill="{color}"/>')
        lines.append(f'<text x="{x + 20}" y="353" class="legend">{name}</text>')
    lines.append('<rect x="310" y="344" width="14" height="9" rx="2" fill="#f4e4b7"/>')
    lines.append('<text x="330" y="353" class="legend">Chord differs between the two results</text>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("default", type=Path)
    parser.add_argument("seeded", type=Path)
    parser.add_argument("figure", type=Path)
    options = parser.parse_args()
    figure = draw(read_score(options.default), read_score(options.seeded))
    with options.figure.open("x", encoding="utf-8", newline="\n") as file:
        file.write(figure)


if __name__ == "__main__":
    main()
