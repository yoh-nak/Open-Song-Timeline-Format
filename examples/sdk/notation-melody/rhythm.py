"""Read the dotted study, optionally checking its JavaScript OSTFP package."""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import CoreNotePlacement, OstfpLimits, open_project, read_core_note_window, stage_piano_score

data = (HERE / "rhythm.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == data
notes = read_core_note_window(data, 0, 3840, 200000, 100000)


def hand(track):
    return [CoreNotePlacement(n.id, n.start_tick, n.end_tick, n.pitch) for n in notes if n.track_id == track]


right, left = hand("melody"), hand("lower")
assert stage_piano_score(2, right, left, ["inner"], dotted=True).copy_bytes() == data
assert stage_piano_score(2, right, left, ["inner"], data).copy_bytes() == data
written = json.loads(data)["notation"]
assert len(notes) == 10 and len(written["spans"]) == 3
print("Exact Python reproduction. Ten playback notes, three ties.")
