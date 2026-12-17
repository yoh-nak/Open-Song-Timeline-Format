"""Verify courtesy accidentals separately from dynamics and playback."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import CoreNotePlacement, stage_notation_melody, OstfpLimits, open_project, stage_notation_courtesy_accidentals

part = (HERE / "within-bar-courtesy.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
notes = [CoreNotePlacement("held:0", 0, 480, 66)]
base = stage_notation_melody(1, notes, tuplets=[("melody", 0, 3)]).copy_bytes()
courtesy = [["tie","held:0","parentheses",0,160], ["tie","held:0","bracket",0,320]]
assert stage_notation_courtesy_accidentals(base, courtesy).copy_bytes() == part
assert json.loads(part)["tracks"] == json.loads(base)["tracks"]
assert stage_notation_courtesy_accidentals(part, []).copy_bytes() == base
print("Courtesy signs reproduced byte-for-byte. One playback note.")
