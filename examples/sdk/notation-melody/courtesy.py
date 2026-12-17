"""Verify courtesy accidentals separately from dynamics and playback."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, stage_notation_courtesy_accidentals

part = (HERE / "courtesy.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
base = (HERE / "grace-accidentals.ostf").read_bytes()
courtesy = [["note","n0","plain"], ["grace","run2","parentheses"], ["note","n4","bracket"]]
assert stage_notation_courtesy_accidentals(base, courtesy).copy_bytes() == part
assert json.loads(part)["tracks"] == json.loads(base)["tracks"]
assert stage_notation_courtesy_accidentals(part, []).copy_bytes() == base
print("Courtesy signs reproduced byte-for-byte. Dynamics retained.")
