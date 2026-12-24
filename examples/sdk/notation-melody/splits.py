"""Verify four written quarters with one attack."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import (CoreNotePlacement, stage_notation_melody, OstfpLimits, open_project,
                           stage_notation_splits, stage_piano_score, stage_notation_beams,
                           stage_notation_grace_notes)

part = (HERE / "splits.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
base = stage_notation_melody(1, [CoreNotePlacement("held:0", 0, 1920, 66)]).copy_bytes()
splits = [["held:0",480], ["held:0",1440]]
assert stage_notation_splits(base, splits).copy_bytes() == part
assert json.loads(part)["tracks"] == json.loads(base)["tracks"]
assert stage_notation_splits(part, []).copy_bytes() == base
print("Manual splits reproduced byte-for-byte. One playback note.")

# Development SDK. The primary break must stay at 360 even after segment IDs change.
notes = [CoreNotePlacement("held:a", 0, 360, 60), CoreNotePlacement("tail", 360, 480, 62)]
piano = stage_piano_score(1, notes, [], ["held:a"], dotted=True).copy_bytes()
ornate = stage_notation_grace_notes(piano, [("post", "held:a", "after", 61, "eighth", False)])
before = stage_notation_beams(ornate.copy_bytes(), ["event:tail:0"]).copy_bytes()
after = stage_notation_splits(before, [("held:a", 120)]).copy_bytes()
assert after == stage_notation_beams(after, ["event:tail:0"]).copy_bytes()
assert stage_notation_splits(after, []).copy_bytes() == before
print("Primary break retained at 360. Exact rejoin.")
