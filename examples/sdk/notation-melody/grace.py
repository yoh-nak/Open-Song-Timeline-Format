"""Verify grace notes separately from dynamics and playback."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, stage_notation_grace_notes

legacy = (HERE / "grace.ostf").read_bytes()
part = (HERE / "grace-accidentals.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
base = (HERE / "phrasing.ostf").read_bytes()
graces = [["lead","n0","before",62,"eighth",False], ["run1","n3","before",64,"16th",True],
  ["run2","n3","before",66,"16th",True], ["tail","n6","after",59,"32nd",False]]
assert stage_notation_grace_notes(base, graces).copy_bytes() == part
assert stage_notation_grace_notes(legacy, graces).copy_bytes() == part
assert json.loads(part)["notation"]["events"][-2]["accidental"] == {"code": "sharp"}
assert json.loads(part)["tracks"] == json.loads(base)["tracks"]
assert stage_notation_grace_notes(part, []).copy_bytes() == base
print("Grace notes reproduced byte-for-byte. Dynamics retained.")
