"""Verify the simultaneous tuplet study and fill its middle rest."""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import CoreNotePlacement, OstfpLimits, open_project, read_core_note_window, stage_piano_score

data = (HERE / "tuplets.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == data
notes = read_core_note_window(data, 0, 1920, 200000, 100000)


def hand(track):
    return [CoreNotePlacement(n.id, n.start_tick, n.end_tick, n.pitch) for n in notes if n.track_id == track]


right, left = hand("melody"), hand("lower")
assert [n.start_tick for n in right] == [0, 0, 320, 480]
assert [n.start_tick for n in left] == [0, 96, 192, 288, 384, 480]
beats = [("melody", 0, 3), ("lower", 0, 5)]
assert stage_piano_score(1, right, left, [], tuplets=beats).copy_bytes() == data
filled = stage_piano_score(1, right + [CoreNotePlacement("middle", 160, 320, 74)], left, [], data).copy_bytes()
assert json.loads(filled)["tracks"][1] == json.loads(data)["tracks"][1]
assert stage_piano_score(1, right, left, [], filled).copy_bytes() == data
print("Both hands reach tick 480. Filling and clearing the rest restored identical bytes.")

# Development SDK. In (3+2)/8 the last two eighths start at tick 720.
entry = [CoreNotePlacement("entry", 880, 1200, 60)]
grouped = stage_piano_score(1, entry, [], [], meters=[(0, 5, 8, [3, 2])],
                            tuplets=[("melody", 720, 3)]).copy_bytes()
assert stage_piano_score(1, entry, [], [], grouped).copy_bytes() == grouped
print("5/8 triplet reopened at ticks 720, 880 and 1040.")
