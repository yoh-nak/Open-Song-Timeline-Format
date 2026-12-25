"""Python author -> saved OSTF -> independent Node reader -> Python verification."""
import json
from pathlib import Path
from receiver_test_utils import receive
from candidates import convert_tokens, locate, propose

here = Path(__file__).resolve().parent
score = json.loads((here.parent/"singing/voices.ostf").read_bytes())
requests = []
for i, (language, text, reading) in enumerate([("ja","素","す"), ("en","see",None), ("es","sí",None)]):
    uid = f"u{i}"
    unit = locate(score, uid)
    unit.pop("phonetics")
    unit.pop("pronunciation")
    unit["text"] = text
    if reading:
        unit["pronunciation"] = reading
    score, _, errors = propose(score, uid, language)
    assert not errors
    ipa, = locate(score, uid)["phonetics"]
    xs, errors = convert_tokens(ipa, "xsampa")
    assert not errors
    locate(score, uid)["phonetics"].append(xs)
    for variant in [ipa, xs]:
        requests.append(dict(unitId=uid, language=language, alphabet=variant["alphabet"],
                             inventory=variant["symbols"]))
results = receive(score, requests)
for request, result in zip(requests, results, strict=True):
    unit = locate(score, request["unitId"])
    assert result["code"] == "selected" and result["text"] == unit["text"]
    assert result.get("pronunciation") == unit.get("pronunciation")
    variant = result["variant"]
    assert variant["alphabet"] == request["alphabet"]
    if variant["alphabet"] == "xsampa":
        variant, errors = convert_tokens(variant, "ipa")
        assert not errors
    assert variant == unit["phonetics"][0]

mixed = json.loads((here.parent/"offline-singing/mixed.ostf").read_bytes())
edited, audit, _ = propose(mixed, "unit.sa", "ja", manual=dict(alphabet="ipa", symbols=["s","a"]))
assert audit["origin"] == "manual"
req = dict(requests[0], unitId="unit.sa", inventory=["s","a","ɯ"])
manual = dict(req, symbols=["s","a"])
answers = receive(edited, [req, manual, dict(manual, inventory=["s"]),
                           dict(manual, language="ja-JP"), dict(manual, alphabet="custom")])
assert [a["code"] for a in answers] == ["ambiguous-candidate", "review-timed-events",
                                        "unsupported-symbols", "no-match", "unsupported-request"]
assert answers[2]["missing"] == [dict(index=1, symbol="a")]
assert all("variant" not in a for a in answers if a is not answers[1])
assert answers[1]["variant"]["symbols"] == ["s","a"]
expected = [dict(trackId=t["id"], clipId=c["id"], voiceId=p["voiceId"],
                 events=[e for e in p["phonemeEvents"] if e["unitId"]=="unit.sa"])
            for t in mixed["tracks"] for c in t["clips"] for p in c["vocalPerformances"]]
assert len(expected) == 2 and answers[1]["timings"] == expected
assert expected[0]["events"][0]["start"] == -120
locate(edited, "unit.sa")["phonetics"][0]["preferred"] = True
assert receive(edited, [req])[0]["variant"]["symbols"] == ["s","ɯ"]
print("PASS ja/en/es × IPA/X-SAMPA, manual, preference, 2 timed voices and 4 refusals")
