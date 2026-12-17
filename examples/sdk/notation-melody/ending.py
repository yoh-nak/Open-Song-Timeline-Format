"""Check a pickup and short closing measure and recreate the score from Python."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, stage_notation_beams, stage_notation_melody, CoreNotePlacement, stage_notation_ending

part = (HERE / "ending.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
meters = [(0, 5, 8, [3, 2])]
notes = [CoreNotePlacement(f"n{i}", i * 240, (i + 1) * 240, 60 + i % 8) for i in range(10)]
base = stage_notation_melody(3, notes, meters=meters, pickup_ticks=480).copy_bytes()
full = stage_notation_beams(base).copy_bytes()
assert stage_notation_ending(full, 720).copy_bytes() == part
assert stage_notation_ending(part, 0, "regular").copy_bytes() == full
assert stage_notation_melody(3, notes, part).copy_bytes() == part
assert json.loads(part)["timeline"]["duration"] == 2400
print("Pickup and closing measure reproduced byte-for-byte.")
