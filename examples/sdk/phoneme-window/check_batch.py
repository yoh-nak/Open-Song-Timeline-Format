"""Check a compact pronunciation history, independent selection and incremental PCM."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from unittest.mock import patch

from batch import record, restore
from candidates import READINGS, fingerprint, locate, propose
from receiver_test_utils import receive
from ostf_sdk._singing import _plan, _render

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/"singing"))
from refresh import PreviewSession
from check_air import write_audio


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",",":")).encode()


def refuses(code, *args):
    try:
        restore(*args)
    except ValueError as error:
        assert str(error) == code, error
    else:
        raise AssertionError(code)


base = json.loads((here.parent/"singing/voices.ostf").read_bytes())
base["lyrics"]["phrases"][0]["text"] = "素 see sí so 啦 la mi あ"
edits = []
for uid, lang, text in [("u0","ja","素"),("u1","en","see"),("u2","es","sí")]:
    unit = locate(base, uid)
    unit["text"] = text
    unit.pop("phonetics")
    unit.pop("pronunciation")
    edits.append(dict(unitId=uid, language=lang))
locate(base,"u0")["pronunciation"] = "す"
edits.append(dict(unitId="u0", language="ja", manual=dict(alphabet="ipa",symbols=["s","a"])))
original = encode(base)
history, score = [], base
for edit in edits:
    prior = score
    score, audit, _ = propose(prior, edit["unitId"], edit["language"], manual=edit.get("manual"))
    history.append([prior,audit])

result, journal, issues = record(base, edits)
assert result == score and issues == [dict(code="review-alternatives", unitId="u0")]
# Compare the input history required to recreate the same result, excluding output on both sides.
old, new = len(encode(history)), len(original)+len(encode(journal))
print("history bytes", old, new, "journal only",len(encode(journal)))
assert new < old
journal = json.loads(encode(journal))
edits[-1]["manual"]["symbols"].clear()
auto, manual = [0,1,2], [3,1,2]
inventory = ["s","a","i","ɯ"]
bad = deepcopy(journal)
bad["data"]["edits"].reverse()
refuses("journal-mismatch",base,bad,manual,inventory)
bad["data"]["version"] = 2
bad["sha256"] = fingerprint(bad["data"])
refuses("unsupported-journal",base,bad,manual,inventory)
refuses("source-mismatch",result,journal,manual,inventory)
refuses("duplicate-unit-selection",base,journal,[0,3],inventory)
for invalid in ([False],[-1],[4],[1,1],[]):
    refuses("invalid-selection",base,journal,invalid,inventory)
with patch.dict(READINGS, {("en","see"):["s","a"]}):
    refuses("result-mismatch",base,journal,manual,inventory)
stale = deepcopy(result)
locate(stale,"u2")["text"] = "si"
assert restore(base,journal,manual,inventory,current=stale) == (
    None,[],[dict(code="lyrics-changed",unitId="u2")])

out = Path(sys.argv[1]) if len(sys.argv)>1 else None
if out:
    out.mkdir(parents=True,exist_ok=True)
    (out/"base.ostf").write_bytes(original)
    (out/"edits.json").write_bytes(encode(journal))
    (out/"candidates.ostf").write_bytes(encode(result))

session = PreviewSession()
last = None
for choice, singer, expected in [(auto,"warm",120000),(manual,"warm",15000),
                                  (manual,"bright",120000),(manual,"bright",0),
                                  (auto,"bright",15000),(auto,"warm",120000)]:
    # The simulated second inventory lacks the original vowel. Do not reuse a
    # previous singer's choices or alter the last good take after a refusal.
    rejected = restore(base,journal,auto,["s","a","i"])
    assert rejected == (None,[],[dict(code="unmapped-token",unitId="u0",index=1,symbol="ɯ")])
    available = ["s","i","a"] if choice == manual else inventory
    restored, requests, errors = restore(base,journal,choice,available)
    assert not errors and restored == result
    assert [q["unitId"] for q in requests] == ["u0","u1","u2"]
    answers = receive(restored,requests)
    take = deepcopy(restored)
    for answer in answers:
        assert answer["code"] == "selected"
        locate(take,answer["unitId"])["phonetics"] = [answer["variant"]]
    raw = encode(take)
    cast = {"lead":singer}
    plan = dict(_plan(raw,list(cast)),independentAttacks=True)
    assert not any(e["warning"] for e in plan["events"][:3])
    pcm, report = session.render(raw,cast)
    assert pcm == _render(plan,cast)
    assert report["renderedFrames"] == expected, report
    if expected == 15000:
        assert pcm[:15000] != last[:15000] and pcm[15000:] == last[15000:]
    if not expected:
        assert pcm == last
    print(singer, choice, report["windows"])
    if out:
        label = "manual" if choice == manual else "auto"
        write_audio(out/f"{singer}-{label}.wav",pcm)
        (out/f"{label}.ostf").write_bytes(raw)
    last = pcm
assert encode(base) == original
print("PASS batch replay and PCM")
