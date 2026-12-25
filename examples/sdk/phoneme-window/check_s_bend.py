"""Evaluate linear bends after /s/ with a file-backed singer."""
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_s_register import FLAGS, MS, START, VOWELS, capabilities, level, pair, pitch_error, rms, synth

BASE=(*FLAGS,"--s-vowel-level")
NOTES=(55,65,74,79)


def bend(v,midi,cents):
    job=pair(v,600,144*MS,midi=midi)
    job["pitchCurves"]=[dict(id="bend",targetNoteId="n",unit="cents",interpolation="linear",
                            points=[dict(at=0,frame=START,value=cents),
                                    dict(at=96,frame=START+100*MS,value=0)])]
    return job


def measure(root):
    root.mkdir(parents=True,exist_ok=True)
    old=capabilities(*BASE)
    new=capabilities(*BASE,"--s-bend-level")
    assert old["engineId"]!=new["engineId"] and old["singerBinding"]==new["singerBinding"]
    results=[]
    for midi in NOTES:
        for cents in (-100,100):
            for v in VOWELS:
                job=bend(v,midi,cents)
                x,states=synth(job,old)
                y,updated=synth(job,new)
                assert states==updated and max(map(abs,y))<32767
                assert x[:START+3*MS]==y[:START+3*MS] and x[START+44*MS:]==y[START+44*MS:]
                a,b=[level(z,4,24) for z in (x,y)]
                near=[level(z,4,24)-level(z,28,48) for z in (x,y)]
                assert abs(b)<=abs(a)+.001 and abs(near[1])<=abs(near[0])+.001
                errors=[pitch_error(z,midi+cents*.76/100) for z in (x,y)]
                if x!=y:
                    pcm=dict(job["pcm"],startFrame=START,frameCount=144*MS)
                    resumed,_=synth(dict(job,pcm=pcm,resume=updated[1],phonemes=job["phonemes"][1:]),new)
                    assert resumed==y[START:]
                results.append(dict(midi=midi,cents=cents,vowel=v,before=a,after=b,
                                    near=near,pitchError=errors,changed=x!=y))
        print(midi,sum(r["changed"] for r in results if r["midi"]==midi),flush=True)
    assert len(results)==72 and sum(r["changed"] for r in results)==24
    assert max(abs(r["pitchError"][1]-r["pitchError"][0]) for r in results)<.7
    assert min(r["after"] for r in results)>-3.32 and max(r["after"] for r in results)<1.86
    (root/"levels.json").write_bytes(json.dumps(results,ensure_ascii=False,indent=2).encode())
    for k in ("before","after"):
        print(k,min(r[k] for r in results),max(r[k] for r in results))
    print("max estimated shift",max(abs(r["pitchError"][1]-r["pitchError"][0]) for r in results))
    print("changed",sum(r["changed"] for r in results),flush=True)


def duet(root):
    from check_formant_bank import fixture,render,selection
    from check_pitch_reader import receive
    score=json.loads(fixture()[0])
    clip=score["tracks"][0]["clips"][0]
    clip["notes"][0]["pitch"]=74
    clip["notes"][2]["pitch"]=79
    curves=clip["vocalPerformances"][0]["pitchCurves"]
    curves[0]["points"]=[dict(at=0,value=-100),dict(at=192,value=0)]
    curves[1]["points"]=[dict(at=1920,value=100),dict(at=2016,value=0)]
    source=json.dumps(score,ensure_ascii=False).encode()
    (root/"duet.ostf").open("xb").write(source)
    opts=selection()
    opts["default"].extend(BASE)
    for label in ("before","after"):
        if label=="after":
            opts["default"].append("--s-bend-level")
        reports,audit=render(source,root/label,**opts,start_frame=12000,pitch_plan=True,
                             reuse=root/"before" if label=="after" else None)
        modes=[r["mode"] for r in reports]
        print(label,modes,flush=True)
        assert modes==(["full","full"] if label=="before" else ["full","reused"])
        packet=dict(bindings=opts["singer_bindings"],startFrame=12000,moves=[],pitchEdit=None,
                    audit=audit,report=dict(voices=reports))
        targets=receive(root,packet)
        if label=="before":
            original=targets
        else:
            assert targets==original


def compare(root):
    from check_pitch_reader import samples_at
    x,y=[samples_at(root,l,0) for l in ("before","after")]
    assert samples_at(root,"before",1)==samples_at(root,"after",1)
    assert x!=y and all(a==b or any(c+3*MS<=i<c+44*MS for c in (12000,96000))
                        for i,(a,b) in enumerate(zip(x,y)))
    for c in (12000,96000):
        print(c+12000,[level(z[c-START:],4,24) for z in (x,y)])
    for name,signal in (("before",x),("after",y)):
        gain=2200/rms(signal)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack("<240480h",*(round(v*gain) for v in signal)))



def delayed(root):
    from hashlib import sha256
    from check_formant_bank import fixture,render,selection
    from check_pitch_reader import receive
    source=(root/"duet.ostf").read_bytes()
    moves=fixture()[1]["boundaries"]
    moves["sourceSha256"]=sha256(source).hexdigest()
    opts=selection()
    opts["default"].extend((*BASE,"--s-bend-level"))
    for label in ("late","full"):
        reports,audit=render(source,root/label,**opts,start_frame=12000,pitch_plan=True,
                             boundaries=moves,reuse=root/"after" if label=="late" else None)
        modes=[r["mode"] for r in reports]
        print(label,modes,flush=True)
        assert modes==(["partial","reused"] if label=="late" else ["full","full"])
        targets=receive(root,dict(bindings=opts["singer_bindings"],startFrame=12000,moves=moves["moves"],
                                  pitchEdit=None,audit=audit,report=dict(voices=reports)))
        onset=targets[0]["phones"][4]
        assert onset["startFrame"]==109200 and onset["segments"][0]["firstCents"]==75
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"late"/f).read_bytes()==(root/"full"/f).read_bytes()
    print("25 ms delay: exact stems and mix",flush=True)


def guards():
    old=capabilities(*BASE)
    new=capabilities(*BASE,"--s-bend-level")
    for case in ("step","fast","turn","late","short","plain"):
        job=bend("i",79,100)
        curve=job["pitchCurves"][0]
        points=curve["points"]
        if case=="step":
            curve["interpolation"]="step"
        elif case=="fast":
            points[1].update(at=48,frame=START+50*MS)
        elif case=="turn":
            points.insert(1,dict(at=48,frame=START+50*MS,value=-5))
        elif case=="late":
            points[0].update(at=12,frame=START+600)
        elif case=="short":
            end=START+80*MS
            job["notes"][0]["endFrame"]=job["phonemes"][1]["endFrame"]=job["pcm"]["frameCount"]=end
            points[1].update(at=72,frame=START+3600,value=25)
        else:
            job["pitchCurves"]=[]
        assert synth(job,old)==synth(job,new),case
    print("six exclusions unchanged",flush=True)


def check(root):
    guards()
    measure(root)
    duet(root)
    compare(root)
    delayed(root)


if __name__=="__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
