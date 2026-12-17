"""Verify two dotted rests with one attack."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import CoreNotePlacement, stage_notation_melody, OstfpLimits, open_project, stage_notation_rests

part = (HERE / "rests.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
notes = [CoreNotePlacement("lead", 0, 480, 66)]
base = stage_notation_melody(1, notes, lower_voice=[], meters=[(0, 6, 8)]).copy_bytes()
rests = [["lower",0,0,720], ["lower",0,720,720]]
assert stage_notation_rests(base, rests).copy_bytes() == part
assert json.loads(part)["tracks"] == json.loads(base)["tracks"]
assert stage_notation_rests(part, []).copy_bytes() == base
print("Manual rests reproduced byte-for-byte. One playback note.")
