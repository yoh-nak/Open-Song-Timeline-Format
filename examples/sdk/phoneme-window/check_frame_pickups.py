"""Move the two edges of a rest while keeping a fixed DAW origin and vowel gate."""
from hashlib import sha256
import json
from pathlib import Path
import sys

from batch import record
from boundaries import frame_boundaries
from check_singer_nasal_release import HOST, render, route


def encode(obj):
    return json.dumps(obj,ensure_ascii=False).encode()


def inputs():
    doc=json.loads((HOST/"mixed.ostf").read_bytes())
    doc["timeline"]["tempoChanges"][1]["at"]=2700
    clip=doc["tracks"][0]["clips"][0]
    clip["notes"][1]["duration"]=720
    events=clip["vocalPerformances"][0]["phonemeEvents"]
    events[2]["duration"]=720
    events[3]["alphabet"]="xsampa"
    events[4]["alphabet"]="xsampa"
    candidate,journal,_=record(doc,[dict(unitId="u.2",language="es",
                                         manual=dict(alphabet="ipa",symbols=["s","a"]))])
    source=encode(candidate)
    saved=dict(before=encode(doc),journal=journal,selections={"voice.lead":[0]})
    onset=dict(voiceId="voice.lead",eventId="s.lead.2",fromFrame=70500,toFrame=66000)
    release=dict(voiceId="voice.lead",releaseId="a.lead.1",fromFrame=66000,toFrame=61500)
    first=dict(voiceId="voice.lead",eventId="s.lead",fromFrame=21000,toFrame=18000)
    request=dict(sourceSha256=sha256(source).hexdigest(),rateHz=48000,startFrame=12000,
                 moves=[onset,release])
    return source,saved,request,first


def guards(source,req,first):
    onset,release=req["moves"]
    cases=[
        {k:v for k,v in req.items() if k!="startFrame"},
        dict(req,startFrame=True),dict(req,moves=[onset]),
        dict(req,moves=[onset,release,release]),
        dict(req,moves=[dict(onset,fromFrame=70499),release]),
        dict(req,moves=[dict(onset,toFrame=76500),release]),
        dict(req,moves=[dict(onset,toFrame=61500),release]),
        dict(req,moves=[dict(onset,releaseId="a.lead.1"),release]),
        dict(req,moves=[dict(release,toFrame=70500)]),
        dict(req,moves=[dict(first,toFrame=9000)]),
        dict(req,moves=[dict(first,voiceId="voice.lower")])]
    for bad in cases:
        try:
            frame_boundaries(source,bad)
        except ValueError:
            pass
        else:
            raise AssertionError(bad)
    print(len(cases),"invalid edits rejected",flush=True)


def check(root):
    source,saved,req,first=inputs()
    guards(source,req,first)
    root.mkdir(parents=True,exist_ok=False)
    (root/"input.ostf").write_bytes(source)
    (root/"frames.json").write_bytes(encode(req))
    (root/"before.ostf").write_bytes(saved["before"])
    (root/"journal.json").write_bytes(encode(saved["journal"]))
    opts=route("alto.demo",True)
    intro=dict(req,moves=[first,dict(req["moves"][0],toFrame=69000)])
    plan,_=frame_boundaries(source,intro)
    assert plan["version"]==2 and [m["toTick"] for m in plan["moves"]]==[720,2730]
    (root/"intro.json").write_bytes(encode(intro))
    plan,offsets=frame_boundaries(source,req)
    assert plan["version"]==3 and [m["toTick"] for m in offsets]==[2640,2460]
    def preview(request):
        return render(source,root/"preview",**opts,inspect_only=True,review=True,
                      pitch_plan=True,frame_moves=request,saved_pronunciation=saved)[1]
    audit=preview(req)
    reverse=preview(dict(req,moves=req["moves"][::-1]))
    assert audit["boundaryMoves"]==reverse["boundaryMoves"]
    assert audit["boundaryMoves"][0]["gapFrames"]==4500
    assert not (root/"preview").exists()
    assert audit["eventLinks"]["voice.lead"][4]["startFrame"]==76500
    assert audit["eventLinks"]["voice.lead"][4]["requestedIPA"]=="a"
    try:
        render(source,root/"bad",**opts,frame_moves=req,start_frame=0)
    except ValueError as exc:
        assert "origins differ" in str(exc)
    else:
        raise AssertionError("conflicting origins")
    for name,extra in [("base",{}),("intro",dict(frame_moves=intro)),
                       ("rest",dict(frame_moves=req,saved_pronunciation=saved,
                                    reviewed_sha256=audit["reviewSha256"]))]:
        reports,log=render(source,root/name,**opts,start_frame=12000,pitch_plan=True,
                           reuse=root/"base" if name!="base" else None,**extra)
        print(name,[r["mode"] for r in reports],reports[0].get("resumedAt"),flush=True)
        if name=="rest":
            # shared-edge/1 does not authorize reusing a shifted isolated onset.
            assert log==audit and reports[0]["mode"]=="full"
        if name!="base":
            assert reports[1]["mode"]=="reused"
            assert (root/name/"1.wav").read_bytes()==(root/"base/1.wav").read_bytes()
        for r in reports:
            assert r["outputPcm"]["startFrame"]==12000
    for name,values in (("intro",(-240,720,1770,"i")),("rest",(-120,540,1680,"a"))):
        doc=json.loads(source)
        phones=doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        first_at,length,pickup,vowel=values
        phones[0].update(start=first_at,duration=-first_at)
        phones[2]["duration"]=length
        phones[3].update(alphabet="ipa",start=pickup,duration=1920-pickup)
        phones[4].update(alphabet="ipa",symbol=vowel)
        render(encode(doc),root/(name+"-fresh"),**opts,start_frame=12000,pitch_plan=True)
        for f in ("0.wav","1.wav","mix.wav"):
            assert (root/name/f).read_bytes()==(root/(name+"-fresh")/f).read_bytes()
    print("first and post-rest starts, cutoff and vowel match fresh IPA")


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
