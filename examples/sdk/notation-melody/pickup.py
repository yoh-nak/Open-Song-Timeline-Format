"""Check a pickup and additive meters and recreate the score from Python."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, stage_notation_beams, stage_notation_melody, CoreNotePlacement

part = (HERE / "pickup.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
meters = [(0, 5, 8, [2, 3]), (2, 7, 8, [3, 2, 2])]
notes = [CoreNotePlacement(f"n{i}", i * 240, (i + 1) * 240, 60 + i % 8) for i in range(14)]
base = stage_notation_melody(3, notes, meters=meters, pickup_ticks=480).copy_bytes()
assert stage_notation_beams(base).copy_bytes() == part
assert stage_notation_melody(3, notes, part).copy_bytes() == part
assert json.loads(part)["timeline"]["duration"] == 3360
print("Pickup and asymmetric groups reproduced byte-for-byte.")
