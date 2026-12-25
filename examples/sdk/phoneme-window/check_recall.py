"""Replay saved pronunciation edits into an independent reader and the PCM preview."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from candidates import locate, propose, recall
from receiver_test_utils import receive
from ostf_sdk._singing import _plan, _render

here = Path(__file__).resolve().parent
score = json.loads((here.parent/"singing/voices.ostf").read_bytes())
score["lyrics"]["phrases"][0]["text"] = "素 see sí so 啦 la mi あ"
for uid, text, reading in [("u0","素","す"), ("u1","see",None), ("u2","sí",None)]:
    unit = locate(score,uid)
    unit.update(text=text)
    unit.pop("phonetics")
    unit.pop("pronunciation")
    if reading:
        unit["pronunciation"] = reading

history = []
for uid, language, manual in [("u0","ja",None), ("u1","en",None), ("u2","es",None),
                              ("u0","ja",dict(alphabet="ipa",symbols=["s","a"]))]:
    source = score
    score, audit, _ = propose(source,uid,language,manual=manual)
    history.append([source,audit])

with TemporaryDirectory() as tmp:
    path = Path(tmp)/"saved.json"
    path.write_text(json.dumps([score,history],ensure_ascii=False),encoding="utf8")
    current, saved = json.loads(path.read_bytes())

current["song"]["title"] = "歌声テスト"
before = deepcopy(current)
inventory = ["s","i","a","ɯ"]
requests = []
for source, audit in saved:
    request, errors = recall(source,current,audit,inventory)
    assert request and not errors
    requests.append(request)
results = receive(current, requests)
assert [r["code"] for r in results] == ["selected"]*4
assert [r["variant"]["language"] for r in results] == ["ja","en","es","ja"]
assert [r["variant"]["symbols"] for r in results] == [["s","ɯ"],["s","i"],["s","i"],["s","a"]]
assert results[-1]["text"] == "素" and results[-1]["pronunciation"] == "す"

# Apply explicit selections to transient copies only. Timed events need review.
takes = []
for selected in (results[:3],results[1:]):
    take = deepcopy(current)
    for r in selected:
        locate(take,r["unitId"])["phonetics"] = [r["variant"]]
    plan = _plan(json.dumps(take,ensure_ascii=False).encode(),["lead"])
    assert not any(e["warning"] for e in plan["events"][:3])
    takes.append(plan)
assert [p["events"][0]["phones"] for p in takes] == [["s","ɯ"],["s","a"]]
outputs = []
for singer in ["warm","bright"]:
    auto, manual = [_render(dict(p,independentAttacks=True),{"lead":singer}) for p in takes]
    end = takes[0]["events"][0]["end"]
    assert auto[:end] != manual[:end] and auto[end:] == manual[end:]
    outputs.append(manual)
assert outputs[0] != outputs[1] and current == before

source,audit = saved[-1]
for key,value in [("text","巣"),("pronunciation","さ")]:
    stale = deepcopy(current)
    locate(stale,"u0")[key] = value
    assert recall(source,stale,audit,inventory) == (None,[dict(code="lyrics-changed",unitId="u0")])
stale = deepcopy(current)
stale["lyrics"]["documents"][0]["language"] = "en"
assert recall(source,stale,audit,inventory)[1][0]["code"] == "lyrics-changed"
locate(stale,"u0")["phonetics"].pop()
stale["lyrics"]["documents"][0].pop("language")
assert recall(source,stale,audit,inventory)[1][0]["code"] == "candidate-not-unique"
assert recall(source,current,audit,["s"]) == (None,[dict(code="unmapped-token",unitId="u0",index=1,symbol="a")])
assert recall(score,current,audit,inventory)[1][0]["code"] == "source-mismatch"
for invalid in [dict(audit,resultObjectSha256="0"*64),dict(audit,origin="fixture-dictionary/1")]:
    assert recall(source,current,invalid,inventory)[1][0]["code"] == "audit-mismatch"
duplicate = deepcopy(current)
variants = locate(duplicate,"u0")["phonetics"]
variants.append(dict(variants[-1],preferred=True))
assert recall(source,duplicate,audit,inventory)[1][0]["code"] == "candidate-not-unique"

mixed = json.loads((here.parent/"offline-singing/mixed.ostf").read_bytes())
edited, log, _ = propose(mixed,"unit.sa","ja",manual=dict(alphabet="xsampa",symbols=["s","M"]))
request, errors = recall(mixed,edited,log,["s","M"])
assert not errors
answer, = receive(edited,[request])
assert answer["code"] == "review-timed-events" and len(answer["timings"]) == 2
assert answer["variant"]["alphabet"] == "xsampa"
expected = {t["id"]:[e for e in t["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
                     if e["unitId"] == "unit.sa"] for t in mixed["tracks"]}
assert {t["trackId"]: t["events"] for t in answer["timings"]} == expected
assert expected["lead"][0]["start"] == -120 and expected["lower"][0]["start"] == 0
print("PASS 4 selections, ja/en/es, manual IPA, 2 PCM timbres, stale lyrics and inventory refusal")
