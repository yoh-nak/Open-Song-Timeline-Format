"""Reopen the study, respell the tied note and restore its exact bytes."""
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, stage_notation_spelling

data = (HERE / "spelling.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == data
keys = [(0, 1), (1, -1)]
sharp = stage_notation_spelling(data, keys, [("held", "C")]).copy_bytes()
assert json.loads(sharp)["tracks"] == json.loads(data)["tracks"]
assert [e["writtenPitch"]["step"] for e in json.loads(sharp)["notation"]["events"]
        if e["id"].startswith("event:held:")] == ["C", "C"]
assert stage_notation_spelling(sharp, keys, [("held", "D")]).copy_bytes() == data
print("Restored both tied segments to D flat and reproduced the JavaScript score bytes.")
