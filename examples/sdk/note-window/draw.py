"""Run with OSTF SDK 0.2.0 installed. Write a reproducible piano-roll SVG to the given path."""
from pathlib import Path
import sys

from ostf_sdk import read_lite_note_window

source = Path(__file__).with_name("phrase.ostfl.json").read_bytes()
def notes(start, end):
    return read_lite_note_window(source, start, end, len(source), 7)

left, right = 3600, 4320
selected = {n.id for n in notes(left, right)}
def x(tick):
    return 68 + (tick - 2880) / 3

svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 770 282" role="img" aria-labelledby="title desc">',
       '<title id="title">Lite note gates across two bars</title>',
       '<desc id="desc">Five authored notes. Pitches 60, 67 and 64 intersect source ticks 3600 through 4319.</desc>',
       '<rect width="770" height="282" rx="12" fill="#102837"/>',
       '<g font-family="sans-serif" fill="#f1f5f9" font-size="16">',
       '<text x="18" y="30">MIDI</text><text x="525" y="30">Source ticks · PPQ 960</text>',
       f'<rect x="{x(left)}" y="47" width="{x(right)-x(left)}" height="182" fill="#284957"/>']
for tick in (2880, left, 3840, right, 4800):
    svg += [f'<path d="M{x(tick)} 47 v182" stroke="#8199a5" stroke-dasharray="4 4"/>',
            f'<text x="{x(tick)}" y="253" text-anchor="middle">{tick}</text>']
for n in notes(0, 7680):
    y = 58 + (72 - n.pitch) * 8
    color = "#79e1b4" if n.id in selected else "#a1aab4"
    svg += [f'<text x="17" y="{y+14}">{n.pitch}</text>',
            f'<rect x="{x(n.start_tick)}" y="{y}" width="{x(n.end_tick)-x(n.start_tick)}" height="16" fill="{color}"/>']
svg += ['</g></svg>']
Path(sys.argv[1]).write_bytes(("\n".join(svg) + "\n").encode())
