"""Reopen the two-voice example and edit just the lower part."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk import CoreNotePlacement, open_project, OstfpLimits, read_core_note_window, stage_notation_melody

data = (HERE / "voices.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    saved = open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes()
    assert saved == data


def voice(source, track):
    return [CoreNotePlacement(n.id, n.start_tick, n.end_tick, n.pitch)
            for n in read_core_note_window(source, 0, 3840, 200000, 100000) if n.track_id == track]


upper = voice(data, "melody")
lower = voice(data, "lower")
assert stage_notation_melody(2, upper, data, lower_voice=lower).copy_bytes() == data
lower[0] = CoreNotePlacement("pedal", 960, 2880, 57)
edited = stage_notation_melody(2, upper, data, lower_voice=lower).copy_bytes()
assert voice(edited, "melody") == upper and voice(edited, "lower") == lower
print("Lower G3 changed to A3, seven upper notes preserved.")
