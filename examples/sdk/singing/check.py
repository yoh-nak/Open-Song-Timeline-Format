"""Run directly with the development SDK on PYTHONPATH."""
import copy
import json
from pathlib import Path
import struct

from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render
from preview import midi

source = Path(__file__).with_name("voices.ostf").read_bytes()
validate_core_vocal_references(source, len(source))
tracks = ["lead", "upper", "lower"]
score = json.loads(source)
plan = _plan(source, tracks)
original = copy.deepcopy(plan)
assert len(plan["events"]) == 24 and plan["frames"] == 120000
assert {e["language"] for e in plan["events"]} == {"ja", "en", "zh", "es"}
assert not any(e["warning"] for e in plan["events"])
solo = _plan(source, ["lead"])
outputs = []
for singer in ("warm", "bright"):
    pcm = _render(plan, dict.fromkeys(tracks, singer))
    assert len(pcm) == 120000 and max(map(abs, pcm)) <= 30000
    assert all(pcm[i] == pcm[i + 14999] == 0 for i in range(0, len(pcm), 15000))
    assert all(max(map(abs, pcm[i:i+15000])) > 1000 for i in range(0, len(pcm), 15000))
    data = _render(solo, {"lead": singer})
    # Estimate D4 from a half-second vowel using autocorrelation near the expected period.
    lag = max(range(74, 92), key=lambda d: sum(data[i] * data[i+d] for i in range(500, 12500)))
    assert abs(24000 / lag - 293.665) < 3
    print(singer, "peak", max(map(abs, pcm)), "D4 Hz", round(24000 / lag, 2))
    outputs.append(pcm)
assert outputs[0] != outputs[1] and original == plan
assert outputs[0] == _render(plan, dict.fromkeys(tracks, "warm"))
seq = midi(score, plan, tracks)
assert struct.unpack(">4sIHHH", seq[:14]) == (b"MThd", 6, 1, 4, 960)
assert seq.count(b"\xff\x05") == 24 and seq.count("啦".encode()) == 3
assert seq.count(b"\x87\x40\x80") == 8
score["lyrics"]["units"][0]["phonetics"][0].update(language="ar", symbols=["ʕ", "a"])
fallback = _plan(json.dumps(score).encode(), ["lead"])
assert fallback["events"][0]["phones"] == ["ə"] and fallback["events"][0]["warning"]
for singer in ("warm", "bright"):
    assert any(_render(fallback, {"lead": singer})[:15000])
score["tracks"][0]["clips"][0]["notes"][1]["start"] = 959
try:
    _plan(json.dumps(score).encode(), ["lead"])
except ValueError as exc:
    assert "gate" in str(exc)
else:
    raise AssertionError("overlapping notes accepted")
