"""Check the five meters and recreate the score from Python."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, stage_notation_beams, stage_notation_melody, CoreNotePlacement

part = (HERE / "meters.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
meters = [(0, 3, 4), (1, 6, 8), (2, 9, 8), (3, 12, 8), (4, 4, 4)]
notes = [CoreNotePlacement(f"n{i}", i * 240, (i + 1) * 240, 60 + i % 8) for i in range(41)]
base = stage_notation_melody(5, notes, meters=meters).copy_bytes()
assert stage_notation_beams(base).copy_bytes() == part
assert stage_notation_melody(5, notes, part).copy_bytes() == part
assert json.loads(part)["timeline"]["duration"] == 9840
print("All five meters reproduced byte-for-byte.")
