"""Recreate dynamics, articulations and hairpins and check original note data."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, stage_notation_melody, CoreNotePlacement, stage_notation_marks

part = (HERE / "marks.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
notes = [CoreNotePlacement(f"n{i}", i * 480, (8 if i == 6 else i + 1) * 480, pitch)
         for i, pitch in enumerate([60, 62, 64, 67, 65, 64, 60])]
base = stage_notation_melody(2, notes).copy_bytes()
marks = [("n0", "p"), ("n1", "staccato"), ("n3", "f"), ("n3", "accent"), ("n6", "mp"), ("n6", "tenuto")]
hairpins = [("n0", "n3", "crescendo"), ("n3", "n6", "diminuendo")]
assert stage_notation_marks(base, marks, hairpins).copy_bytes() == part
assert json.loads(part)["tracks"] == json.loads(base)["tracks"]
assert stage_notation_marks(part, [], []).copy_bytes() == base
print("Six marks and two hairpins reproduced byte-for-byte.")
