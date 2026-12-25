"""Run with sdk/python/src on PYTHONPATH."""
from copy import deepcopy
import json
from pathlib import Path

from ostf_sdk import validate_core_vocal_references
from timed_notation import transcribe
from receiver_test_utils import receive


def events(score):
    return [e for t in score["tracks"] for c in t["clips"]
            for perf in c["vocalPerformances"] for e in perf["phonemeEvents"]]


path = Path(__file__).resolve().parents[1] / "offline-singing/mixed.ostf"
raw = path.read_bytes()
score = json.loads(raw)
units = ["unit.sa", "u.1", "u.2"]
converted, errors = transcribe(score, units, "ipa", "xsampa")
assert not errors
expected = deepcopy(score)
selected = [e for e in events(expected) if e["unitId"] in units]
assert len(selected) == 8 and selected[0]["start"] == -120 and "noteId" not in selected[0]
for event, symbol in zip(selected, ["s", "M", "A", "s", "i", "M", "A", "i"], strict=True):
    event.update(alphabet="xsampa", symbol=symbol)
assert converted == expected
encoded = json.dumps(converted, ensure_ascii=False).encode()
validate_core_vocal_references(encoded, len(encoded))
assert transcribe(json.loads(encoded), units, "xsampa", "ipa") == (json.loads(raw), [])
assert score == json.loads(raw) and raw == path.read_bytes()

# An independent reader selects the original IPA candidates and reports the
# separately authored X-SAMPA timelines. The lower voice omits two consonants.
requests = [{"unitId": u["id"], "language": u["phonetics"][0]["language"],
             "alphabet": "ipa", "inventory": u["phonetics"][0]["symbols"]}
            for u in score["lyrics"]["units"] if u["id"] in units]
answers = receive(converted, requests)
assert len(answers) == 3
for answer, unit in zip(answers, score["lyrics"]["units"][:3], strict=True):
    assert answer["code"] == "review-timed-events" and answer["variant"] == unit["phonetics"][0]
    assert answer["text"] == unit["text"] and answer["pronunciation"] == unit["pronunciation"]
    assert [t["voiceId"] for t in answer["timings"]] == ["voice.lead", "voice.lower"]
    assert [e for t in answer["timings"] for e in t["events"]] == [
        e for e in selected if e["unitId"] == unit["id"]]

all_units = units + ["u.3", "u.4"]
full, errors = transcribe(score, all_units, "ipa", "xsampa")
assert not errors and [e["symbol"] for e in events(full)] == list("sMAsiyEMAiyE")
assert transcribe(full, all_units, "xsampa", "ipa") == (score, [])
unknown = deepcopy(score)
for e in events(unknown):
    if e["unitId"] in ("u.3", "u.4"):
        e["symbol"] = {"y": "ʏ", "ɛ": "œ"}[e["symbol"]]
result, issues = transcribe(unknown, all_units + ["missing"], "ipa", "xsampa")
assert result is None
assert [(x["voiceId"], x["symbol"]) for x in issues[:-1]] == [
    ("voice.lead", "ʏ"), ("voice.lead", "œ"), ("voice.lower", "ʏ"), ("voice.lower", "œ")]
assert all(x["code"] == "unmapped-token" and x["eventId"] for x in issues[:-1])
assert issues[-1] == {"code": "no-timed-events", "unitId": "missing"}
for changes, reason in [({"alphabet": "xsampa"}, "unexpected-source-alphabet"),
                        ({"namespace": "demo.v1"}, "unsupported-notation")]:
    altered = deepcopy(score)
    events(altered)[0].update(changes)
    result, issues = transcribe(altered, units, "ipa", "xsampa")
    assert result is None and len(issues) == 1 and issues[0]["code"] == reason
    assert issues[0]["eventId"] == "s.lead"
assert score == json.loads(raw)
print("PASS 12 timed events, 2 voices, unchanged lyrics, notes, curves and timing, 4 unmapped events")
