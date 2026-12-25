"""Apply a saved edit journal to a lead or a duet with a registered singer."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from unittest.mock import patch

from batch import record
from check_saved_pronunciation import encode, fixture, render, route, transcribe


def build():
    base = fixture()
    # Two additional intentionally mistyped vowels. Keep text and reading intact.
    for i, vowel in ((14,"o"), (16,"e")):
        base["lyrics"]["units"][i]["phonetics"][0]["symbols"][1] = vowel
        for track in base["tracks"]:
            perf = track["clips"][0]["vocalPerformances"][0]
            perf["phonemeEvents"][2*i]["symbol"] = vowel
    edits = [
        dict(unitId="unit.9",language="ja",manual=dict(alphabet="xsampa",symbols=["m","M"])),
        dict(unitId="unit.14",language="ja",manual=dict(alphabet="xsampa",symbols=["n","M"])),
        dict(unitId="unit.16",language="es"),
        dict(unitId="unit.9",language="ja",manual=dict(alphabet="ipa",symbols=["m","a"])),
    ]
    candidate, journal, _ = record(base, edits)
    return encode(base), encode(candidate), journal


def guards(root, source, saved):
    import negotiate
    for case in ("empty","bool","index","duplicate","conflict","voice","journal","source","result"):
        bad = deepcopy(saved)
        raw = source
        if case=="empty":
            bad["selections"]={}
        if case in ("bool","index","duplicate","conflict"):
            bad["selections"]["voice.lead"].append(dict(bool=True,index=4,duplicate=0,conflict=3)[case])
        if case=="voice":
            bad["selections"]["voice.unknown"]=[0]
        if case=="journal":
            bad["journal"]["data"]["edits"][-1]["manual"]["symbols"][1]="i"
        if case in ("source","result"):
            obj = json.loads(bad["before"] if case=="source" else raw)
            obj["lyrics"]["units"][16]["pronunciation"]="ma"
            if case=="source":
                bad["before"]=encode(obj)
            else:
                raw=encode(obj)
        with patch.object(negotiate,"exchange",side_effect=AssertionError("engine contacted")):
            try:
                render(raw,root/"rejected",saved_pronunciation=bad,**route("alto.demo",True))
            except ValueError:
                pass
            else:
                raise AssertionError(case)
            assert not (root/"rejected").exists()
    print("nine invalid batches rejected before engine contact",flush=True)


def check(root):
    root.mkdir(parents=True,exist_ok=False)
    base,source,journal=build()
    (root/"before.ostf").write_bytes(base)
    (root/"candidate.ostf").write_bytes(source)
    (root/"journal.json").write_bytes(encode(journal))
    saved=dict(before=(root/"before.ostf").read_bytes(),
               journal=json.loads((root/"journal.json").read_bytes()),
               selections={"voice.lead":[2,0,1]})
    duet=deepcopy(saved)
    duet["selections"]["voice.lower"]=[3]
    guards(root,source,saved)
    opts=route("alto.demo",True)
    def preview(picks):
        _, audit=render(source,root/"preview",**opts,inspect_only=True,review=True,
                        pitch_plan=True,saved_pronunciation=picks)
        assert not (root/"preview").exists()
        return audit
    lead, both = preview(saved), preview(duet)
    assert lead["reviewSha256"]!=both["reviewSha256"]
    assert [r["origin"] for r in lead["savedPronunciations"]["entries"]]==[
        "fixture-dictionary/1","manual","manual"]
    assert both["savedPronunciations"]["journalSha256"]==journal["sha256"]
    try:
        render(source,root/"stale",**opts,pitch_plan=True,saved_pronunciation=duet,
               reviewed_sha256=lead["reviewSha256"])
    except ValueError as exc:
        assert str(exc)=="stale render review"
    else:
        raise AssertionError("stale review")
    assert not (root/"stale").exists()
    for label,picks,audit,prior,modes in (
            ("base",None,None,None,["full","full"]),
            ("lead",saved,lead,"base",["partial","reused"]),
            ("duet",duet,both,"lead",["reused","partial"]),
            ("undo",None,None,"duet",["partial","partial"])):
        reports,log=render(source,root/label,**opts,pitch_plan=True,saved_pronunciation=picks,
                           reviewed_sha256=audit["reviewSha256"] if audit else None,
                           reuse=root/prior if prior else None)
        print(label,[r["mode"] for r in reports],flush=True)
        assert [r["mode"] for r in reports]==modes
        if audit:
            assert log==audit
    for a,b,i in (("base","lead",1),("lead","duet",0)):
        for ext in ("request.json","wav"):
            assert (root/a/f"{i}.{ext}").read_bytes()==(root/b/f"{i}.{ext}").read_bytes()
        assert (root/a/f"{1-i}.wav").read_bytes()!=(root/b/f"{1-i}.wav").read_bytes()
    doc=json.loads(source)
    direct,issues=transcribe(doc,[u["id"] for u in doc["lyrics"]["units"]],"xsampa","ipa")
    assert not issues
    for track,changes in zip(direct["tracks"],({9:"ɯ",14:"ɯ",16:"i"},{9:"a"}),strict=True):
        events=track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for index,vowel in changes.items():
            events[index*2]["symbol"]=vowel
    (root/"direct.ostf").write_bytes(encode(direct))
    render(encode(direct),root/"fresh",**opts,pitch_plan=True)
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"fresh"/f).read_bytes()==(root/"duet"/f).read_bytes()
        assert (root/"base"/f).read_bytes()==(root/"undo"/f).read_bytes()
    assert (root/"candidate.ostf").read_bytes()==source
    print("manual X-SAMPA, dictionary IPA, independent duet choices and undo PASS")


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
