"""Host preview of an isolated onset and release across a tempo change."""
from pathlib import Path
import json
import sys
import wave

from check_frame_pickups import inputs, encode
from check_bound_singer import cast
from xsampa_host import RegionCache, render_score_region, render
from reuse import previous_by_voice


def options():
    opts = cast("extended")
    opts["default"].extend(["--rest-boundary-resume","--isolated-s-rise"])
    return opts


def setup(root):
    source,saved,request,_ = inputs()
    root.mkdir(parents=True,exist_ok=False)
    (root/"source.ostf").write_bytes(source)
    plain=options()
    plain["default"].remove("--isolated-s-rise")
    render(source,root/"plain",start_frame=12000,saved_pronunciation=saved,frame_moves=request,**plain)
    for name,changes in (("original",{}),("release",dict(frame_moves=dict(request,moves=request["moves"][1:]))),
                         ("both",dict(frame_moves=request))):
        render(source,root/name,start_frame=12000,saved_pronunciation=saved,**options(),**changes)
        print(name,flush=True)


def verify(root):
    import math
    import struct
    from xsampa_host import _region_gaps
    from check_trill import matched
    source,saved,request,_=inputs()
    cache=RegionCache(root/"original")
    lead,lower="voice.lead","voice.lower"
    args=dict(start_frame=12000,cache=cache,saved_pronunciation=saved,
              gap_plan=True,event_plan=True,**options())
    for name,req,left,right in [
            ("original",None,66000,70500),
            ("release",dict(request,moves=request["moves"][1:]),61500,70500),
            ("both",request,61500,66000)]:
        r,a=render_score_region(source,start=60000,end=80000,frame_moves=req,**args)
        assert a["regionReuse"][lead]["mode"]==("reused" if req is None else "partial")
        assert a["regionReuse"][lower]["mode"]=="reused"
        stem=r["stems"][lead]
        assert stem["gaps"]==[dict(leftEventId="a.lead.1",rightEventId="s.lead.2",
            startFrame=left,endFrame=right,offsetFrames=left-60000,
            frameCount=right-left,nonzeroFrames=0,peakAbsS16=0)]
        assert not r["stems"][lower]["gaps"]
        assert any(r["mix"][2*(left-60000):2*(right-60000)])
        assert [(e["startFrame"],e["requestedIPA"]) for e in stem["events"][1:]]==[(right,"s"),(76500,"a")]
        fresh=previous_by_voice(root/name)
        for voice,(_,pcm,states) in fresh.items():
            assert cache._read()[voice][1:]==(pcm,states)
            assert r["stems"][voice]["audio"]==pcm[96000:136000]
        print(name,left,right,flush=True)
    for start,end,count in [(62000,63000,1000),(65999,66001,1),(66000,66001,0),(12000,18000,0)]:
        r,a=render_score_region(source,start=start,end=end,frame_moves=request,**args)
        assert all(row["mode"]=="reused" for row in a["regionReuse"].values())
        gaps=r["stems"][lead]["gaps"]
        assert [g["frameCount"] for g in gaps]==([count] if count else [])
    # Test a non-silent gap independently of the example singer's silent rest.
    job,pcm,_=fresh[lead]
    tail=bytearray(pcm)
    struct.pack_into("<hhh",tail,2*(63000-12000),-32768,0,25)
    gap,=_region_gaps(job,tail,63000,63003)
    assert gap["peakAbsS16"]==32768 and gap["nonzeroFrames"]==2
    from continuous import render as synth, PROFILES
    import base64
    job,pcm,points=fresh[lead]
    for i in (3,4):
        start=job["phonemes"][i]["startFrame"]
        split=start-job["pcm"]["startFrame"]
        shape=dict(job["pcm"],startFrame=start,frameCount=job["pcm"]["frameCount"]-split)
        part=dict(job,pcm=shape,resume=points[i],phonemes=job["phonemes"][i:])
        result=synth(part,job["capabilities"],PROFILES["extended"])
        assert base64.b64decode(result["audio"])==pcm[2*split:]
        assert result["checkpoints"]==points[i:]
    print("PASS s and vowel restart",flush=True)
    tracks=matched(root,["plain","both"])
    old,new=tracks.values()
    first=66000-12000
    assert old[first+576:]==new[first+576:]
    assert old[9576:first]==new[9576:first]
    def db(x):
        return round(10*math.log10(sum(v*v for v in x)/len(x)/32768**2),2)
    for x in (old,new):
        print("6 ms dBFS", [db(x[first+k:first+k+288]) for k in (0,288,576)])
    assert db(new[first:first+288])<db(old[first:first+288])-6
    with wave.open(str(root/"comparison.wav"),"wb") as out:
        out.setparams((1,2,48000,0,"NONE","NONE"))
        for name in ("plain","both"):
            with wave.open(str(root/(name+".wav"))) as f:
                f.setpos(36000)
                if out.tell():
                    out.writeframes(bytes(24000))
                out.writeframes(f.readframes(66000))
    print("PASS fixed origin, two edits, four seeks, nonzero gap probe and isolated s rise")


if __name__=="__main__":
    root=Path(sys.argv[1])
    setup(root)
    verify(root)
