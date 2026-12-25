"""Exercise saved IPA and X-SAMPA choices against independent Node.js requests."""
from copy import deepcopy
import json
from pathlib import Path

from candidates import locate, propose, prepare_receiver
from receiver_test_utils import receive

base = json.loads((Path(__file__).resolve().parents[1]/"singing/voices.ostf").read_bytes())
for lang, text, reading, ipa, xs in [
    ("ja", "詩", "し", ["ɕ","i"], ["s\\","i"]),
    ("ja", "ら", None, ["ɾ","a"], ["4","a"]),
    ("en", "red", None, ["ɹ","ɛ","d"], ["r\\","E","d"]),
    ("en", "sing", None, ["s","ɪ","ŋ"], ["s","I","N"]),
    ("es", "coro", None, ["k","o","ɾ","o"], ["k","o","4","o"]),
    ("es", "corro", None, ["k","o","r","o"], ["k","o","r","o"]),
]:
    source = deepcopy(base)
    u = locate(source,"u0")
    u["text"] = text
    u.pop("phonetics")
    u.pop("pronunciation")
    if reading:
        u["pronunciation"] = reading
    for manual, target, expected in [(None,"xsampa",xs), (dict(alphabet="xsampa",symbols=xs),"ipa",ipa)]:
        current, audit, _ = propose(source,"u0",lang,manual=manual)
        assert audit["origin"] == ("manual" if manual else "fixture-dictionary/2")
        saved = deepcopy(current)
        delivery, req, issues = prepare_receiver(source,current,audit,target,expected)
        assert not issues and req["symbols"] == expected and current == saved
        assert delivery["tracks"] == source["tracks"]
        index = 2 if lang == "es" else 0
        partial = [s for s in expected if s != expected[index]]
        if lang == "es":
            partial.append("r" if text == "coro" else ("4" if target == "xsampa" else "ɾ"))
        ok, denied, limited = receive(delivery,[req,dict(req,inventory=[]),dict(req,inventory=partial)])
        assert limited["code"] == "unsupported-symbols"
        assert limited["missing"] == [dict(index=index,symbol=expected[index])]
        assert prepare_receiver(source,current,audit,target,partial) == (
            None,None,[dict(code="unmapped-token",unitId="u0",index=index,symbol=expected[index])])
        assert ok["variant"] == dict(alphabet=target,language=lang,symbols=expected)
        assert ok["text"] == text and ok.get("pronunciation") == reading
        assert denied["code"] == "unsupported-symbols"
        assert denied["missing"] == [dict(index=i,symbol=s) for i,s in enumerate(expected)]
        assert prepare_receiver(source,current,audit,target,[]) == (
            None,None,[dict(code="unmapped-token",unitId="u0",**x) for x in denied["missing"]])
        assert prepare_receiver(source,delivery,audit,target,expected) == (delivery,req,[])
        stale = deepcopy(current)
        locate(stale,"u0")["text"] += "!"
        assert prepare_receiver(source,stale,audit,target,expected) == (
            None,None,[dict(code="lyrics-changed",unitId="u0")])
        assert current == saved
print("PASS 12 deliveries, 24 inventory refusals and 12 stale edits")
