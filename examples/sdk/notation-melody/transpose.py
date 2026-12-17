"""Reopen a B-flat part and change the interval without moving playback notes."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import OstfpLimits, open_project, stage_notation_transposition

part = (HERE / "transpose.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
concert = stage_notation_transposition(part, 0, 0).copy_bytes()
alto = stage_notation_transposition(part, -5, -9).copy_bytes()
assert json.loads(part)["tracks"] == json.loads(alto)["tracks"] == json.loads(concert)["tracks"]
assert json.loads(alto)["notation"]["events"][0]["writtenPitch"]["step"] == "A"
assert stage_notation_transposition(alto, -1, -2).copy_bytes() == part
assert stage_notation_transposition(concert, -1, -2).copy_bytes() == part
print("E-flat and concert versions returned to the same B-flat score bytes.")
