"""Run from the repository with sdk/python/src on PYTHONPATH."""
import json
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from candidates import convert_tokens, fingerprint, locate, propose
from ostf_sdk import read_core_phoneme_window, validate_core_vocal_references

root = Path(__file__).resolve().parents[1]
source = (root/"singing/voices.ostf").read_bytes()
base = json.loads(source)
cases = [("ja","素","す",["s","ɯ"],["s","M"]), ("en","see",None,["s","i"],["s","i"]),
         ("es","sí",None,["s","i"],["s","i"]), ("en","ah",None,["ɑ"],["A"])]
for language,text,reading,ipa,xs in cases:
    score = deepcopy(base)
    u = locate(score,"u0")
    u.pop("phonetics")
    u.pop("pronunciation")
    u["text"] = text
    if reading is not None:
        u["pronunciation"] = reading
    before = deepcopy(score)
    result,audit,issues = propose(score,"u0",language)
    assert not issues and score==before
    assert audit["origin"]=="fixture-dictionary/1"
    assert audit["inputField"]==("text" if reading is None else "pronunciation")
    variant, = locate(result,"u0")["phonetics"]
    assert variant["symbols"]==ipa
    encoded,errors = convert_tokens(variant,"xsampa")
    assert not errors and encoded["symbols"]==xs
    assert convert_tokens(encoded,"ipa")== (variant,[])
    with TemporaryDirectory() as tmp:
        for key,value in [("score.ostf",result),("origin.json",audit)]:
            (Path(tmp)/key).write_text(json.dumps(value,ensure_ascii=False),"utf8")
        raw = (Path(tmp)/"score.ostf").read_bytes()
        validate_core_vocal_references(raw,len(raw))
        saved = json.loads(raw)
        assert fingerprint(saved)==json.loads((Path(tmp)/"origin.json").read_bytes())["resultObjectSha256"]
        assert propose(saved,"u0",language)[1] is None
    print(language,text,ipa,xs)
mixed = json.loads((root/"offline-singing/mixed.ostf").read_bytes())
old = deepcopy(mixed)
edited,audit,issues = propose(mixed,"unit.sa","ja",manual={"alphabet":"ipa","symbols":["s","a"]})
assert audit["origin"]=="manual" and mixed==old and fingerprint(edited)!=audit["sourceObjectSha256"]
assert [i["code"] for i in issues]==["review-alternatives","timed-events-retained","timed-events-retained"]
restored = deepcopy(edited)
locate(restored,"unit.sa")["phonetics"].pop()
assert restored==mixed
def gates(doc,track):
    clip=track["clips"][0]
    raw=json.dumps(doc).encode()
    validate_core_vocal_references(raw,len(raw))
    return read_core_phoneme_window(raw,clip["vocalPerformances"][0]["voiceId"],clip["id"],
                                    0,doc["timeline"]["duration"],len(raw),2000000)
for track in mixed["tracks"]:
    assert gates(mixed,track)==gates(edited,track)
assert propose(mixed,"unit.sa","es")[2][0]["code"]=="no-reading"
assert convert_tokens({"alphabet":"ipa","symbols":["s","ɬ"]},"xsampa")==(
    None,[{"code":"unmapped-token","index":1,"symbol":"ɬ"}])
assert convert_tokens({"alphabet":"other","namespace":"demo.v1","symbols":["x"]},"ipa")[0] is None
assert propose(mixed,"unit.sa","ja",manual={"alphabet":"other","namespace":"demo.v1","symbols":["x"]})[1]["origin"]=="manual"
try:
    propose(mixed,"unit.sa","ja",manual={"alphabet":"other","symbols":["x"]})
except ValueError as exc:
    assert str(exc)=="invalid-manual-variant"
else:
    raise AssertionError("namespace required")
for token, expected in zip("saiɯɑtmneouyɛhzkpɕɸçɾ",
                           [*'saiMAtmneouyEhzkp', 's\\', 'p\\', 'C', '4'], strict=True):
    assert convert_tokens({"alphabet":"ipa","symbols":[token]}, "xsampa") == (
        {"alphabet":"xsampa","symbols":[expected]}, [])
    single = {"alphabet":"ipa","symbols":[token]}
    assert convert_tokens(convert_tokens(single,"xsampa")[0],"ipa") == (single,[])
preferred = deepcopy(mixed)
locate(preferred,"unit.sa")["phonetics"][0]["preferred"] = True
assert propose(preferred,"unit.sa","ja")[2][0]["code"]=="already-present"
assert propose(preferred,"unit.sa","ja")[0]==preferred
print("PASS candidate persistence, manual edit, unchanged two-voice gates and explicit losses")
