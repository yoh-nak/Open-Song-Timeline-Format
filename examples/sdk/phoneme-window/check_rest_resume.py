"""Compare resumed rest edits, fresh PCM and checkpoints with a file-backed singer."""
from copy import deepcopy
import json
from pathlib import Path
import struct
import sys
import wave

from check_frame_pickups import inputs, route, render
from reuse import previous
from ostf_sdk._singing_checkpoints import _resume, _verify_overlap


def options():
    opts=route("alto.demo",True)
    opts["default"].extend(["--rest-boundary-resume","--phrase-dynamics","--short-rest",
                            "--rest-dynamics","--soft-ending","--breath-release","--brief-gap-release",
                            "--gap-vowel-balance","--gap-tail-shape"])
    return opts

def samples(folder):
    with wave.open(str(folder/"0.wav"),"rb") as stream:
        return struct.unpack("<208980h",stream.readframes(stream.getnframes()))


def guards(root):
    old, pcm, states = previous(root/"base",0)
    new, _, _ = previous(root/"short",0)
    plan = _resume(old,new,states)
    _, left, _ = plan
    assert left == new["phonemes"][2]["startFrame"]-new["capabilities"]["timing"]["lookaheadFrames"]
    for mode in (None,"shared-edge/1","rest-edge/2"):
        a,b=deepcopy(old),deepcopy(new)
        for job in (a,b):
            job["capabilities"]["range"]["boundaryReuse"]=mode
        assert _resume(a,b,states) is None
    for i,field,value in ((0,"startFrame",20000),(-1,"endFrame",220499),
                          (3,"startFrame",66000),(3,"startFrame",65999),
                          (3,"start_tick",2640),(3,"start_tick",2639),
                          (3,"note_id","other"),(3,"unit_id","other")):
        invalid=deepcopy(new)
        invalid["phonemes"][i][field]=value
        assert _resume(old,invalid,states) is None
    bad=bytearray(pcm[2*(plan[0]["pcm"]["startFrame"]-old["pcm"]["startFrame"]):])
    bad[0]^=1
    try:
        _verify_overlap(new,plan,pcm,bad)
    except ValueError as exc:
        assert "overlap" in str(exc)
    else:
        raise AssertionError("bad overlap accepted")
    assert samples(root/"base")[49500:54000] != samples(root/"short")[49500:54000]
    print("unsupported policies, outside edits, closed gaps and corrupt overlap rejected",flush=True)


def late(root):
    from hashlib import sha256
    src,_,_,_=inputs()
    doc=json.loads(src)
    phones=doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    phones[-2]["duration"]=840
    src=json.dumps(doc,ensure_ascii=False).encode()
    req=dict(sourceSha256=sha256(src).hexdigest(),rateHz=48000,startFrame=12000,
             moves=[dict(voiceId="voice.lead",releaseId="a.lead.3",fromFrame=166500,toFrame=171300)])
    opts=options()
    render(src,root/"late-base",**opts,start_frame=12000)
    reports,_=render(src,root/"late",**opts,frame_moves=req,reuse=root/"late-base")
    assert [r["mode"] for r in reports]==["partial","reused"]
    assert reports[0]["resumedAt"]==76500
    render(src,root/"late-fresh",**opts,frame_moves=req)
    assert previous(root/"late",0)==previous(root/"late-fresh",0)
    x,y=samples(root/"late-base"),samples(root/"late")
    assert x[:64500]==y[:64500] and any(x[:64500])
    assert not any(y[159300:160500])
    assert (root/"late/mix.wav").read_bytes()==(root/"late-fresh/mix.wav").read_bytes()
    print("late voiced prefix PASS",reports[0]["verifiedOverlapFrames"],flush=True)


def check(root):
    root.mkdir(parents=True,exist_ok=False)
    src,saved,req,first=inputs()
    opts=options()
    onset,cut=req["moves"]
    short=dict(req,moves=[dict(onset,toFrame=67200)])
    release=dict(req,moves=[cut])
    outside=dict(req,moves=[first])
    (root/"input.ostf").write_bytes(src)
    def take(name,prior=None,**kwargs):
        reports,_=render(src,root/name,**opts,start_frame=12000,pitch_plan=True,
                          reuse=root/prior if prior else None,**kwargs)
        print(name,[r["mode"] for r in reports],reports[0].get("resumedAt"),
              reports[0].get("verifiedOverlapFrames"),flush=True)
        return reports
    take("base")
    for name,edits,start,end in (("short",short,66000,67200),("release",release,61500,70500),
                                 ("both",req,61500,66000)):
        args=dict(frame_moves=edits)
        if name=="both":
            args["saved_pronunciation"]=saved
        reports=take(name,"base",**args)
        assert [r["mode"] for r in reports]==["partial","reused"]
        assert reports[0]["verifiedOverlapFrames"]>0
        take(name+"-fresh",**args)
        for f in ("0.wav","1.wav","mix.wav"):
            a=(root/name/f).read_bytes()
            assert a==(root/(name+"-fresh")/f).read_bytes()
            assert (a==(root/"base"/f).read_bytes())==(f=="1.wav")
        assert previous(root/name,0)==previous(root/(name+"-fresh"),0)
        x=samples(root/name)
        left,right=start-12000,end-12000
        assert x[left-1]==0 and not any(x[left:right]) and any(x[right:right+240])
        print("gap",right-left,"last sample",x[left-1],"tail peak",max(map(abs,x[left-240:left])),flush=True)
    intro=take("outside","base",frame_moves=outside)
    assert [r["mode"] for r in intro]==["full","reused"]
    undo=take("undo","both")
    assert [r["mode"] for r in undo]==["partial","reused"]
    assert previous(root/"undo",0)==previous(root/"base",0)
    guards(root)
    late(root)
    print("rest edits and reverse PASS")


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
