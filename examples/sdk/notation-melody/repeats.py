"""Verify both ending passes using the finite playback plan."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, read_core_visit_note_window, stage_notation_melody, CoreNotePlacement, stage_notation_repeats

part = (HERE / "repeats.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
notes = [CoreNotePlacement(f"n{i}", i * 1920, i * 1920 + 480, pitch)
         for i, pitch in enumerate([60, 62, 64, 65, 67])]
base = stage_notation_melody(5, notes).copy_bytes()
assert stage_notation_repeats(base, [(1, 3, 2, 2, 4)]).copy_bytes() == part
assert stage_notation_repeats(part, []).copy_bytes() == base
assert json.loads(part)["tracks"] == json.loads(base)["tracks"]
gates = read_core_visit_note_window(part, "notation-repeat", 0, 11520, 200000, 10000)
assert [g.note.id for g in gates] == ["n0", "n1", "n2", "n1", "n3", "n4"]
assert [g.performance_start_tick for g in gates] == [0, 1920, 3840, 5760, 7680, 9600]
print("Five written notes, six attacks.")
