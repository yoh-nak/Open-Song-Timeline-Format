"""Check a D.S. al Coda and replace it with D.C. al Fine."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, read_core_visit_note_window, stage_notation_melody, CoreNotePlacement, stage_notation_jump

part = (HERE / "jump.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
notes = [CoreNotePlacement(f"n{i}", i * 1920, i * 1920 + 480, pitch)
         for i, pitch in enumerate([60, 62, 64, 65, 67, 69])]
base = stage_notation_melody(6, notes).copy_bytes()
assert stage_notation_jump(base, 5, 3, 1, 5).copy_bytes() == part
assert stage_notation_jump(part, 0).copy_bytes() == base
assert json.loads(part)["tracks"] == json.loads(base)["tracks"]


def order(score):
    gates = read_core_visit_note_window(score, "notation-repeat", 0, 15360, 200000, 10000)
    return [int(g.note.id[1:]) + 1 for g in gates]


assert order(part) == [1, 2, 3, 4, 5, 2, 3, 6]
assert order(stage_notation_jump(part, 6, 2).copy_bytes()) == [1, 2, 3, 4, 5, 6, 1, 2]
print("D.S. al Coda and D.C. al Fine verified.")
