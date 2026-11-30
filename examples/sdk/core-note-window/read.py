from pathlib import Path
from ostf_sdk import read_core_note_window

score = Path("examples/sdk/core-note-window/selection.ostf").read_bytes()
for n in read_core_note_window(score, 360, 600, 65536, 2000):
    print(n.track_id, n.clip_id, n.id, n.start_tick, n.end_tick)
