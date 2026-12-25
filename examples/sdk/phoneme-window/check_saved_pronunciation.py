"""Replay a manual X-SAMPA correction on a host-bound lead and compare fresh IPA."""
from check_singer_pitch_review import encode, score, route, transcribe, render
from candidates import propose
from pathlib import Path
import json
import sys


def fixture():
    doc=score()
    unit=doc["lyrics"]["units"][9]
    unit["phonetics"][0]["symbols"]=["m","o"]
    for track in doc["tracks"]:
        events=track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        events[18]["symbol"]="o"
    xs,issues=transcribe(doc,[u["id"] for u in doc["lyrics"]["units"]],"ipa","xsampa")
    assert not issues
    return xs


def proposal(xs, symbols=("m","M"), voice="voice.lead"):
    candidate,origin,_=propose(xs,"unit.9","ja",manual=dict(alphabet="xsampa",symbols=list(symbols)))
    return encode(candidate),dict(before=encode(xs),origin=origin,voiceId=voice)


def guards(root, raw, selection, digest):
    xs=fixture()
    bank=route("alto.demo",True)
    def refuse(source,saved,message,**opts):
        try:
            render(source,root/"denied",saved_pronunciation=saved,pitch_plan=True,**bank,**opts)
        except ValueError as exc:
            assert message in str(exc),exc
        else:
            raise AssertionError(message)
        assert not (root/"denied").exists()

    for symbols in (("n","M"),("M",),("m","M","a")):
        refuse(*proposal(xs,symbols),"needs new timing")
    refuse(*proposal(xs,("m","?")),"unmapped-token")
    refuse(*proposal(xs,("m","o")),"unchanged")
    refuse(raw,dict(selection,voiceId="unknown"),"ambiguous pronunciation voice")
    refuse(raw,selection,"conflicting",voice_choices={})
    refuse(raw,dict(selection,origin=dict(selection["origin"],origin="auto")),"audit-mismatch")
    changed=json.loads(raw)
    changed["lyrics"]["units"][9]["pronunciation"]="モ"
    refuse(encode(changed),selection,"lyrics-changed")
    changed=json.loads(raw)
    changed["tracks"][0]["clips"][0]["notes"][0]["pitch"]+=1
    refuse(encode(changed),selection,"stale saved pronunciation")
    refuse(raw,dict(selection,voiceId="voice.lower"),"stale render review",reviewed_sha256=digest)
    refuse(raw,None,"stale render review",reviewed_sha256=digest)
    print("12 invalid or stale choices PASS",flush=True)


def dictionary_preview(root):
    xs=fixture()
    u=xs["lyrics"]["units"][16]
    assert u["text"]=="mi"
    u["phonetics"][0]["symbols"]=["m","e"]
    for track in xs["tracks"]:
        track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][32]["symbol"]="e"
    proposed,origin,_=propose(xs,"unit.16","es")
    assert origin["origin"]=="fixture-dictionary/1"
    selection=dict(before=encode(xs),origin=origin,voiceId="voice.lower")
    _,preview=render(encode(proposed),root/"preview",**route("alto.demo",True),
                     saved_pronunciation=selection,inspect_only=True,review=True,pitch_plan=True)
    assert preview["savedPronunciation"]["origin"]==origin
    assert preview["eventLinks"]["voice.lower"][32]["requestedIPA"]=="i"
    assert preview["eventLinks"]["voice.lead"][32]["requestedIPA"]=="e"
    assert not (root/"preview").exists()
    print("Spanish dictionary origin PASS",flush=True)


def check(root):
    root.mkdir(parents=True,exist_ok=False)
    xs=fixture()
    raw,selection=proposal(xs)
    (root/"before.ostf").write_bytes(selection["before"])
    (root/"candidate.ostf").write_bytes(raw)
    (root/"origin.json").write_text(json.dumps(selection["origin"],indent=2),"utf8")
    saved=dict(before=(root/"before.ostf").read_bytes(),voiceId="voice.lead",
               origin=json.loads((root/"origin.json").read_bytes()))
    raw=(root/"candidate.ostf").read_bytes()
    bank=route("alto.demo",True)
    plans,preview=render(raw,root/"preview",**bank,saved_pronunciation=saved,
                         inspect_only=True,review=True,pitch_plan=True)
    assert not (root/"preview").exists()
    digest=preview["reviewSha256"]
    guards(root,raw,saved,digest)
    dictionary_preview(root)
    direct,issues=transcribe(json.loads(raw),[u["id"] for u in xs["lyrics"]["units"]],"xsampa","ipa")
    assert not issues
    direct["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][18]["symbol"]="ɯ"
    (root/"direct.ostf").write_bytes(encode(direct))
    for name,source,prior,opts in (
            ("base",raw,None,{}),
            ("manual",raw,"base",dict(saved_pronunciation=saved,reviewed_sha256=digest)),
            ("fresh",encode(direct),None,{}),
            ("undo",raw,"manual",{})):
        reports,audit=render(source,root/name,**bank,**opts,pitch_plan=True,
                             reuse=root/prior if prior else None)
        print(name,[r["mode"] for r in reports],reports[0].get("resumedAt"),flush=True)
        assert [r["mode"] for r in reports]==(["partial","reused"] if prior else ["full","full"])
        if name=="manual":
            assert audit==preview
            assert [(s["symbol"],s["requested"]) for s in audit["selections"]]==[("m","m"),("o","ɯ")]
            assert audit["eventLinks"]["voice.lower"][18]["requestedIPA"]=="o"
    assert (root/"base/1.request.json").read_bytes()==(root/"manual/1.request.json").read_bytes()
    base,manual=[json.loads((root/name/"0.request.json").read_bytes()) for name in ("base","manual")]
    assert base["phonemes"][18]["symbol"]=="o" and manual["phonemes"][18]["symbol"]=="ɯ"
    base["phonemes"][18]["symbol"]="ɯ"
    assert base.pop("requestId")!=manual.pop("requestId") and base==manual
    for f in ("0.wav","1.wav","mix.wav"):
        original=(root/"base"/f).read_bytes()
        edited=(root/"manual"/f).read_bytes()
        assert edited==(root/"fresh"/f).read_bytes()
        assert original==(root/"undo"/f).read_bytes()
        assert (original==edited)==(f=="1.wav")
    assert (root/"candidate.ostf").read_bytes()==raw and (root/"before.ostf").read_bytes()==encode(xs)
    print("manual, direct IPA and undo PASS")


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
