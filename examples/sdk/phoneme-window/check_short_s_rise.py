"""Check isolated and linked s on two synthetic singers with both friction paths."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import wave
from copy import deepcopy

from continuous import render, PROFILES
from check_bound_singer import cast
from negotiate import run
from reuse import previous


def db(x):
    return 10*math.log10(max(1,sum(v*v for v in x)/len(x))/32768**2)


def probe(job,name,frames,caps,connected=False):
    req=deepcopy(job)
    left,fric,vowel=req["phonemes"][2:5]
    end=vowel["startFrame"]
    fric["startFrame"]=end-frames
    left.update(startFrame=end-frames-960,endFrame=end-frames)
    vowel["endFrame"]=end+960
    req["phonemes"]=[left,fric,vowel] if connected else [fric,vowel]
    req["pcm"].update(startFrame=req["phonemes"][0]["startFrame"],
                      frameCount=end+960-req["phonemes"][0]["startFrame"])
    req["capabilities"]=caps
    reply=render(req,caps,PROFILES[name])
    pcm=base64.b64decode(reply["audio"])
    return struct.unpack_from(f"<{frames+960}h",pcm,1920 if connected else 0)


def make(root):
    from check_region_boundary import inputs
    root.mkdir(parents=True,exist_ok=False)
    doc=json.loads(inputs()[0])
    clip=doc["tracks"][0]["clips"][0]
    # 80 ticks at 120 BPM, with the same note and vowel onset.
    clip["vocalPerformances"][0]["phonemeEvents"][3].update(start=1840,duration=80)
    raw=json.dumps(doc,ensure_ascii=False).encode()
    (root/"short.ostf").write_bytes(raw)
    for name,shaped in configurations():
        for mode,flags in (("off",[]),("rise",["--isolated-s-rise"]),
                           ("short",["--isolated-s-rise","--short-s-rise"])):
            opts=cast(name)
            if shaped:
                opts["default"].append("--sibilant")
            opts["default"].extend(flags)
            run(raw,root/(label(name,shaped)+"-"+mode),strict=True,mix=True,**opts)
            print(name,shaped,mode,flush=True)


def configurations():
    return [(name,shaped) for name in ("compact-wide","extended") for shaped in (False,True)]


def label(name,shaped):
    return name+("-shaped" if shaped else "-plain")


def measure(root):
    rows=[]
    for name,shaped in configurations():
        tag=label(name,shaped)
        keys=[tag+"-"+k for k in ("off","rise","short")]
        takes=[previous(root/key,0) for key in keys]
        j=takes[0][0]
        caps=[t[0]["capabilities"] for t in takes]
        start=j["phonemes"][3]["startFrame"]-j["pcm"]["startFrame"]
        end=j["phonemes"][4]["startFrame"]-j["pcm"]["startFrame"]
        print(tag,start,end,[(round(db(struct.unpack_from("<144h",p,2*start)),2),round(db(struct.unpack_from(f"<{end-start}h",p,2*start)),2)) for _,p,_ in takes],flush=True)
        assert end-start==2000
        assert len({previous(root/key,1)[1] for key in keys})==1
        job,pcm,points=takes[-1]
        assert pcm[2*(start+344):]==takes[0][1][2*(start+344):]
        origin=j["pcm"]["startFrame"]
        for index,split in ((3,start),(4,end)):
            shape=dict(j["pcm"],startFrame=origin+split,frameCount=j["pcm"]["frameCount"]-split)
            req=dict(job,resume=points[index],pcm=shape,phonemes=job["phonemes"][index:])
            reply=render(req,caps[-1],PROFILES[name])
            assert base64.b64decode(reply["audio"])==pcm[2*split:]
            assert reply["checkpoints"]==points[index:]
        from check_trill import matched
        matched(root,keys)
        with wave.open(str(root/(tag+".wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            for key in keys:
                with wave.open(str(root/(key+".wav"))) as f:
                    f.setpos(start-7200)
                    if out.tell():
                        out.writeframes(bytes(24000))
                    out.writeframes(f.readframes(30000))
        for ms in (1,2,4,6,8,10,12,16,20,24,32,40,48,60,72,96,102,125):
            f=48*ms
            plain,rise,short=[probe(j,name,f,cap) for cap in caps]
            assert plain[f:]==rise[f:]==short[f:]
            linked=probe(j,name,f,caps[0],True)
            assert all(probe(j,name,f,cap,True)==linked for cap in caps[1:])
            assert db(rise[:f])<=db(short[:f])<=db(plain[:f])
            if ms<=12 or ms>=102:
                assert rise==short
            rows.append([tag,ms,round(db(rise[:f])-db(plain[:f]),4),
                         round(db(short[:f])-db(plain[:f]),4),
                         round(db(short[:min(144,f//8)])-db(plain[:min(144,f//8)]),4)])
    return rows


def verify(root):
    rows=measure(root)
    for name,shaped in configurations():
        tag=label(name,shaped)
        seq=[r for r in rows if r[0]==tag]
        print(tag,min(r[2] for r in seq),min(r[3] for r in seq),max(r[4] for r in seq),flush=True)
        assert len(seq)==18 and sum(r[3]>r[2] for r in seq)==9
        assert min(r[3] for r in seq)>-.30 and max(r[4] for r in seq)<-3
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__=="__main__":
    root=Path(sys.argv[1])
    make(root)
    verify(root)
