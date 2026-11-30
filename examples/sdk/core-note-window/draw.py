"""Draw the three complete gates returned for the published selection example."""
from html import escape
from pathlib import Path
import sys

from ostf_sdk import read_core_note_window

source = Path(__file__).with_name("selection.ostf").read_bytes()
notes = read_core_note_window(source, 360, 600, 65536, 2000)
x = lambda tick: 174 + tick * 0.75
rows = []
for index, note in enumerate(notes):
    y = 82 + 44 * index
    label = escape(f"{note.track_id} / {note.id}")
    target = escape(note.sound_slot_id or str(note.pitch))
    rows.append(f'<text x="10" y="{y+17}">{label}</text><rect x="{x(note.start_tick)}" y="{y}" width="{x(note.end_tick)-x(note.start_tick)}" height="24" rx="4" fill="#206858"/><text x="{x(note.start_tick)+6}" y="{y+17}" fill="white">{target}</text>')
grid = "".join(f'<path d="M{x(t)} 56v157" stroke="#9aaeb5"/><text x="{x(t)}" y="232" text-anchor="middle">{t}</text>' for t in range(0, 721, 120))
svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 745 246" role="img" font-family="sans-serif" font-size="13"><title>Core note window, source ticks at 480 PPQ</title><desc>Three saved gates intersect the selected interval [360, 600). Bars show full note gates.</desc><rect width="745" height="246" rx="10" fill="#eef5f4"/><text x="10" y="25" font-size="18">Saved notes · source ticks (480 PPQ)</text><rect x="444" y="55" width="180" height="158" fill="#f8db99"/><text x="449" y="49">Selection [360, 600)</text>' + grid + "".join(rows) + '</svg>\n'
Path(sys.argv[1]).write_bytes(svg.encode("utf8"))
