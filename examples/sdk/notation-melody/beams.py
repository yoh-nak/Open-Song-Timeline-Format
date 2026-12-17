"""Restore automatic beaming, then split the first beat."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, stage_notation_beams

part = (HERE / "beams.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
auto = stage_notation_beams(part).copy_bytes()
assert [len(s["eventIds"]) for s in json.loads(auto)["notation"]["spans"] if s.get("beamLevel") == 1] == [4, 2, 2, 3]
assert json.loads(part)["tracks"] == json.loads(auto)["tracks"]
assert stage_notation_beams(auto, ["event:n2:0"]).copy_bytes() == part
print("Restored five beam groups with unchanged playback.")
