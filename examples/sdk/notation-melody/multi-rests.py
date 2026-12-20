"""Verify a four-bar rest between two notes."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk/python/src"))
from ostf_sdk.core import export_notation_multi_measure_rests, CoreNotePlacement, stage_notation_melody, OstfpLimits, open_project, read_notation_multi_measure_rests, stage_notation_multi_measure_rests

legacy = (HERE / "multi-rests.ostf").read_bytes()
part = (HERE / "native-multi-rests.ostf").read_bytes()
if len(sys.argv) > 1:
    limits = OstfpLimits(max_archive_bytes=200000, max_expanded_bytes=200000, max_members=3)
    assert open_project(Path(sys.argv[1]).read_bytes(), limits).score.original.copy_bytes() == part
base = stage_notation_melody(6, [
    CoreNotePlacement("opening", 0, 480, 60),
    CoreNotePlacement("return", 9600, 10080, 67)
]).copy_bytes()
proposal = read_notation_multi_measure_rests(base, include_suggestions=True)
assert proposal == ((1, 5),)
assert read_notation_multi_measure_rests(base) == ()
assert stage_notation_multi_measure_rests(base, proposal).copy_bytes() == part
assert read_notation_multi_measure_rests(part) == ((1, 5),)
assert stage_notation_multi_measure_rests(legacy, read_notation_multi_measure_rests(legacy)).copy_bytes() == legacy
assert export_notation_multi_measure_rests(legacy, "d6-113")[0].copy_bytes() == part
assert "extensions" not in json.loads(part)["notation"]
assert json.loads(part)["tracks"] == json.loads(base)["tracks"]
assert stage_notation_multi_measure_rests(part, []).copy_bytes() == base
print("Four-bar rest reproduced byte-for-byte. Two playback notes.")
