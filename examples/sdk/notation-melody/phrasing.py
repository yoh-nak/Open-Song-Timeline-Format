"""Verify phrasing separately from dynamics and playback."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, stage_notation_phrasing

part = (HERE / "phrasing.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
base = (HERE / "marks.ostf").read_bytes()
symbols = [("n2", "trill"), ("n3", "breath"), ("n5", "turn"), ("n6", "fermata")]
slurs = [("rise", "n0", "n3", "above"), ("fall", "n4", "n6", "auto")]
assert stage_notation_phrasing(base, symbols, slurs).copy_bytes() == part
assert json.loads(part)["tracks"] == json.loads(base)["tracks"]
assert stage_notation_phrasing(part, [], []).copy_bytes() == base
print("Phrasing reproduced byte-for-byte. Dynamics retained.")
