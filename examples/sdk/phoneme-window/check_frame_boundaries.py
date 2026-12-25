"""Edit a nasal across a tempo change and replay saved vowels in the same render."""
from hashlib import sha256
from pathlib import Path
import json
import sys

from check_saved_batch import build, encode, render, route, transcribe
from batch import record
from boundaries import frame_boundaries


def inputs():
    raw,_,journal = build()
    base = json.loads(raw)
    base["lyrics"]["units"][6]["phonetics"][0]["symbols"][1] = "e"
    for track in base["tracks"]:
        track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][12]["symbol"] = "e"
    edit = dict(unitId="unit.6",language="ja",manual=dict(alphabet="ipa",symbols=["n","i"]))
    doc,history,_ = record(base,[edit,*journal["data"]["edits"]])
    data = encode(doc)
    saved = dict(before=encode(base),journal=history,selections={"voice.lead":[0,1,2,3]})
    request = dict(sourceSha256=sha256(data).hexdigest(),rateHz=48000,moves=[
        dict(voiceId="voice.lead",left="p.lead.5",right="pre.lead.6",fromFrame=90360,toFrame=90960),
        dict(voiceId="voice.lead",left="pre.lead.6",right="p.lead.6",fromFrame=92760,toFrame=93360)])
    return data,saved,request


def guards(data,request):
    a,b=request["moves"]
    def test(moves,reason,tol=0,**fields):
        try:
            frame_boundaries(data,dict(request,moves=moves,**fields),tolerance_frames=tol)
        except ValueError as exc:
            assert reason in str(exc),exc
        else:
            raise AssertionError(reason)
    test([a,b],"invalid frame",rateHz=44100)
    test([a,b],"stale frame",sourceSha256="0"*64)
    test([a,dict(b,fromFrame=92761)],"stale frame")
    test([a,dict(b,toFrame=93359)],"outside frame tolerance")
    test([a,dict(b,toFrame=93335)],"ambiguous",25)
    test([a,a],"duplicate")
    test([a,dict(b,toFrame=90960)],"collapsed phoneme")
    test([a,dict(b,toFrame=-1)],"outside timeline")
    test([dict(a,toFrame=True)],"invalid frame")
    test([a,dict(b,toFrame=92761)],"unchanged",1)
    rounded=dict(request,moves=[dict(a,toFrame=90961),dict(b,toFrame=93359)])
    plan,report=frame_boundaries(data,rounded,tolerance_frames=1)
    assert [r["errorFrames"] for r in report]==[-1,1]
    assert plan==frame_boundaries(data,request)[0]
    print("10 guards and signed quantization PASS",flush=True)


def check(root):
    data,saved,request=inputs()
    guards(data,request)
    root.mkdir(parents=True,exist_ok=False)
    changes,offsets=frame_boundaries(data,request)
    assert [(m["fromTick"],m["toTick"]) for m in offsets]==[(3765,3790),(3852,3864)]
    assert all(m["errorFrames"]==0 for m in offsets)
    (root/"input.ostf").write_bytes(data)
    (root/"frames.json").write_bytes(encode(request))
    (root/"offsets.json").write_bytes(encode(offsets))
    (root/"journal.json").write_bytes(encode(saved["journal"]))
    (root/"before.ostf").write_bytes(saved["before"])
    opts=route("alto.demo",True)
    args=dict(frame_moves=request,saved_pronunciation=saved,pitch_plan=True)
    _,preview=render(data,root/"preview",**opts,**args,inspect_only=True,review=True)
    digest=preview["reviewSha256"]
    assert preview["frameEdits"]==dict(rateHz=48000,toleranceFrames=0,moves=offsets)
    rounded=dict(request,moves=[dict(request["moves"][0],toFrame=90961),request["moves"][1]])
    _,near=render(data,root/"preview",**opts,**dict(args,frame_moves=rounded,tolerance_frames=1),
                  inspect_only=True,review=True)
    assert near["boundaryMoves"]==preview["boundaryMoves"]
    assert near["reviewSha256"]!=digest and near["frameEdits"]["moves"][0]["errorFrames"]==-1
    for invalid in (dict(boundaries=changes),dict(frame_moves=None,tolerance_frames=1)):
        try:
            render(data,root/"invalid",**opts,**dict(args,**invalid),inspect_only=True)
        except ValueError as exc:
            assert "frame" in str(exc)
        else:
            raise AssertionError("conflicting frame options")
    assert not (root/"preview").exists()
    alternate=dict(request,moves=[dict(request["moves"][0],toFrame=90984),request["moves"][1]])
    try:
        render(data,root/"invalid",**opts,**dict(args,frame_moves=alternate),
               reviewed_sha256=digest)
    except ValueError as exc:
        assert str(exc)=="stale render review",exc
    else:
        raise AssertionError("stale frame choice accepted")
    assert not (root/"invalid").exists()
    render(data,root/"base",**opts,pitch_plan=True)
    reports,actual=render(data,root/"edited",**opts,**args,reuse=root/"base",reviewed_sha256=digest)
    assert actual==preview
    assert [r["mode"] for r in reports]==["partial","reused"]
    print("resumed at",reports[0]["resumedAt"],flush=True)
    doc=json.loads(data)
    direct,issues=transcribe(doc,[u["id"] for u in doc["lyrics"]["units"]],"xsampa","ipa")
    assert not issues
    phones=direct["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    # Independent clip-relative ticks for the 125 -> 60 BPM fixture.
    phones[10]["duration"]+=25
    phones[11].update(start=2830,duration=74)
    phones[12].update(start=2904,duration=phones[12]["duration"]-12,symbol="i")
    for i,symbol in ((9,"ɯ"),(14,"ɯ"),(16,"i")):
        phones[2*i]["symbol"]=symbol
    (root/"direct.ostf").write_bytes(encode(direct))
    render(encode(direct),root/"fresh",**opts,pitch_plan=True)
    for f in ("0.wav","1.wav","mix.wav"):
        x=(root/"edited"/f).read_bytes()
        assert x==(root/"fresh"/f).read_bytes()
        assert (x==(root/"base"/f).read_bytes())==(f=="1.wav")
    old,new=[json.loads((root/name/"1.request.json").read_bytes()) for name in ("base","edited")]
    for field in ("phonemes","units","notes","pitchCurves","pcm"):
        assert old[field]==new[field]
    assert (root/"input.ostf").read_bytes()==data
    print("joint frame moves and 4 choices match fresh IPA")


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
