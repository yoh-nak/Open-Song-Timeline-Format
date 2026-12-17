"""Verify four written quarters with one attack."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import CoreNotePlacement, stage_notation_melody, OstfpLimits, open_project, stage_notation_splits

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
