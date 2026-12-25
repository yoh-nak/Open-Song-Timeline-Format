"""Measure sustained level against score-authored vibrato in the file receiver."""
from pathlib import Path
import json
import math
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_s_turn import FLAGS, MS, START, VOWELS, capabilities, pair, rms, synth


def vibrato(v,midi,hz,depth):
    job=pair(v,600,1000*MS,midi=midi)
    if depth:
        points=[dict(at=i*12,frame=START+600*i,value=round(depth*math.sin(2*math.pi*hz*i/80),5))
                for i in range(81)]
        job["pitchCurves"]=[dict(id="v",targetNoteId="n",unit="cents",interpolation="linear",points=points)]
    return job


def span(x):
    levels=[20*math.log10(rms(x[START+t*MS:START+(t+30)*MS])) for t in range(170,841,10)]
    return max(levels)-min(levels)


def measure(root):
    root.mkdir(parents=True,exist_ok=True)
    old=capabilities(*FLAGS)
    new=capabilities(*FLAGS,"--score-vibrato-level")
    data=[]
    for v,m in (("i",60),("i",74),("i",79),("a",69),("ɯ",79),("e",84)):
        for hz,d in ((0,0),(4,15),(5,20),(6,40)):
            job=vibrato(v,m,hz,d)
            x,states=synth(job,old)
            y,checkpoints=synth(job,new)
            assert states==checkpoints and max(map(abs,y))<32767
            assert x[:START+100*MS]==y[:START+100*MS] and x[START+900*MS:]==y[START+900*MS:]
            if not d:
                assert x==y
            if x!=y:
                pcm=dict(job["pcm"],startFrame=START,frameCount=1000*MS)
                resumed,_=synth(dict(job,pcm=pcm,resume=states[1],phonemes=job["phonemes"][1:]),new)
                assert resumed==y[START:]
            assert span(y)<=span(x)+.005
            data.append(dict(vowel=v,midi=m,hz=hz,depth=d,before=span(x),after=span(y),changed=x!=y))
            print(v,m,hz,round(span(x),3),round(span(y),3),x!=y,flush=True)
    assert sum(r["before"]-r["after"]>.05 for r in data)>=8
    assert max(r["after"] for r in data)<1.8
    (root/"levels.json").write_bytes(json.dumps(data,ensure_ascii=False,indent=2).encode())


def duet(root):
    from check_formant_bank import fixture,render,selection
    from check_pitch_reader import receive
    from hashlib import sha256
    root.mkdir(parents=True,exist_ok=True)
    score=json.loads(fixture()[0])
    clip=score["tracks"][0]["clips"][0]
    clip["notes"][2]["pitch"]=79
    perf=clip["vocalPerformances"][0]
    perf["pitchCurves"]=perf["pitchCurves"][1:]
    # Two periods at 4 Hz, then three at 6 Hz. Increase depth from 15 to 40 cents.
    points=[]
    for k in range(81):
        t=k/80
        phase=4*t if k<=40 else 2+6*(t-.5)
        points.append(dict(at=1920+12*k,value=round((15+25*t)*math.sin(2*math.pi*phase),5)))
    perf["pitchCurves"][0]["points"]=points
    source=json.dumps(score,ensure_ascii=False).encode()
    (root/"duet.ostf").open("xb").write(source)
    changes=fixture()[1]["boundaries"]
    changes["sourceSha256"]=sha256(source).hexdigest()
    opts=selection()
    opts["default"].extend(FLAGS)
    for name,prior in (("off",None),("on","off"),("late","on"),("fresh",None)):
        if name=="on":
            opts["default"].append("--score-vibrato-level")
        delayed=name in ("late","fresh")
        reports,audit=render(source,root/name,**opts,start_frame=12000,pitch_plan=True,
                             boundaries=changes if delayed else None,reuse=root/prior if prior else None)
        modes=[r["mode"] for r in reports]
        print(name,modes,flush=True)
        assert modes==(["full","full"] if not prior else ["partial" if delayed else "full","reused"])
        packet=dict(bindings=opts["singer_bindings"],startFrame=12000,moves=changes["moves"] if delayed else [],
                    pitchEdit=None,audit=audit,report=dict(voices=reports))
        targets=receive(root,packet)
        segments=targets[0]["phones"][4]["segments"]
        assert len(segments)==(78 if delayed else 80)
        assert segments[0]["firstCents"]==(points[2]["value"] if delayed else 0)
        if name in ("off","late"):
            reference=targets
        else:
            assert reference==targets
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"late"/f).read_bytes()==(root/"fresh"/f).read_bytes()


def compare(root):
    from check_pitch_reader import samples_at
    from check_s_register import pitch_error
    off,on=[samples_at(root,label,0) for label in ("off","on")]
    assert samples_at(root,"off",1)==samples_at(root,"on",1)
    start=108000-12000
    assert off!=on and off[:start+100*MS]==on[:start+100*MS] and off[start+900*MS:]==on[start+900*MS:]
    assert span(on[start-START:])<1.8<span(off[start-START:])
    for label,signal in (("off",off),("on",on)):
        z=signal[start-START:]
        print(label,span(z),flush=True)
        readings=[pitch_error(z[(ms-24)*MS:],79) for ms in range(150,851,25)]
        if label=="off":
            control=readings
        else:
            shifts=[abs(a-b) for a,b in zip(control,readings)]
            assert len(shifts)==29 and max(shifts)<.7
            print("max estimated shift",max(shifts),flush=True)
        gain=2200/rms(signal)
        with wave.open(str(root/(label+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(signal)}h",*(round(v*gain) for v in signal)))


def guards():
    import continuous
    old=capabilities(*FLAGS)
    new=capabilities(*FLAGS,"--score-vibrato-level")
    assert old["engineId"]!=new["engineId"] and old["singerBinding"]==new["singerBinding"]
    for hz,depth in ((2,20),(10,20),(5,4),(5,80),(5,20)):
        job=vibrato("i",79,hz,depth)
        if (hz,depth)==(5,20):
            job["pitchCurves"][0]["interpolation"]="step"
        assert synth(job,old)==synth(job,new)
    # A loud transient surrounded by relatively quiet audio needs headroom.
    curve=vibrato("i",79,5,20)["pitchCurves"][0]
    data=[10000 if i<21000 or i>26000 else 500 for i in range(48000)]
    data[23600:23602]=[-32768,32767]
    pcm=bytearray(struct.pack("<48000h",*data))
    continuous._level_score_vibrato(pcm,0,START,START+48000,curve)
    result=struct.unpack("<48000h",pcm)
    assert result[23600:23602]==(-32768,32767) and list(result)!=data
    print("5 exclusions and headroom passed",flush=True)


def check(root):
    guards()
    measure(root)
    duet(root)
    compare(root)


if __name__=="__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
