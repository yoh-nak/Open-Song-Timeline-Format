"""Direction changes and score-authored vibrato after s."""
from hashlib import sha256
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_s_bend import BASE, MS, START, VOWELS, capabilities, level, pair, rms, synth
from check_formant_bank import fixture,render,selection
from check_pitch_reader import receive,samples_at
import continuous

FLAGS=(*BASE,"--s-bend-level")


def turning(v,offset,sign=1,split=False):
    job=pair(v,600,144*MS,midi=79)
    peak=START+offset
    job["notes"][0]["startFrame"]=START-600
    points=[dict(frame=START-600,value=sign*(60-(600+offset)/48)),
            dict(frame=peak,value=sign*60),dict(frame=peak+4800,value=-40*sign)]
    if split:
        points.insert(2,dict(frame=peak+2400,value=10*sign))
    job["pitchCurves"]=[dict(id="turn",targetNoteId="n",unit="cents",interpolation="linear",points=points)]
    return job


def matrix(root):
    root.mkdir(parents=True,exist_ok=True)
    caps=capabilities(*FLAGS)
    assert caps["engineId"]=="glottal-formants-file-sair-bend/3"
    rows=[]
    for v in VOWELS:
        for sign in (-1,1):
            values=[]
            for offset in (-1,0,1,576,1152):
                job=turning(v,offset,sign)
                weight=continuous._s_bend_weight(job["pitchCurves"][0],START)
                x,states=synth(job,caps)
                assert synth(turning(v,offset,sign,True),caps)==(x,states)
                pcm=dict(job["pcm"],startFrame=START,frameCount=144*MS)
                resumed,_=synth(dict(job,pcm=pcm,resume=states[1],phonemes=job["phonemes"][1:]),caps)
                assert resumed==x[START:]
                db=level(x,4,24)
                values.append(db)
                rows.append(dict(vowel=v,sign=sign,offset=offset,weight=weight,db=db))
            assert max(abs(values[0]-values[1]),abs(values[1]-values[2]))<.003
            assert rows[-2]["weight"]==.5 and rows[-1]["weight"]==0
        print(v,flush=True)
    (root/"levels.json").write_bytes(json.dumps(rows,ensure_ascii=False,indent=2).encode())
    print("max dB shift",max(abs(rows[i+k]["db"]-rows[i]["db"])
                             for i in range(1,len(rows),5) for k in (-1,1)),flush=True)


def duet(root):
    root.mkdir(parents=True,exist_ok=True)
    score=json.loads(fixture()[0])
    clip=score["tracks"][0]["clips"][0]
    clip["notes"][2]["pitch"]=60
    perf=clip["vocalPerformances"][0]
    perf["pitchCurves"]=perf["pitchCurves"][1:]
    # Five 200 ms periods at 60 BPM, sampled at 25 ms, ±20 cents.
    perf["pitchCurves"][0]["points"]=[
        dict(at=1920+24*k,value=(0,14,20,14,0,-14,-20,-14)[k%8]) for k in range(41)]
    source=json.dumps(score,ensure_ascii=False).encode()
    (root/"duet.ostf").open("xb").write(source)
    changes=fixture()[1]["boundaries"]
    changes["sourceSha256"]=sha256(source).hexdigest()
    opts=selection()
    opts["default"].extend(BASE)
    for name,prior in (("off",None),("on","off"),("late","on"),("fresh",None)):
        if name=="on":
            opts["default"].append("--s-bend-level")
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
        assert len(segments)==(39 if delayed else 40)
        assert segments[0]["firstCents"]==(14 if delayed else 0)
        if name in ("off","late"):
            reference=targets
        else:
            assert reference==targets
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"late"/f).read_bytes()==(root/"fresh"/f).read_bytes()


def compare(root):
    from check_s_register import pitch_error
    off,on=[samples_at(root,name,0) for name in ("off","on")]
    assert samples_at(root,"off",1)==samples_at(root,"on",1)
    start=108000-12000
    assert off[:start+3*MS]==on[:start+3*MS] and off[start+44*MS:]==on[start+44*MS:]
    assert off!=on and off[:start+3*MS]==on[:start+3*MS] and off[start+44*MS:]==on[start+44*MS:]
    assert level(off[start-START:],4,24)>level(on[start-START:],4,24)>0
    print("changed",sum(x!=y for x,y in zip(off,on)))
    for label,signal in (("off",off),("on",on)):
        z=signal[start-START:]
        print(label,level(z,4,24),flush=True)
        # Recenter the local 30 ms estimator on each peak and trough.
        readings=[pitch_error(z[(ms-24)*MS:],60) for ms in range(50,1000,100)]
        assert all(17<value*(-1)**i<21 for i,value in enumerate(readings))
        if label=="off":
            control=readings
        else:
            assert max(abs(a-b) for a,b in zip(control,readings))<.1
        print("cents",[round(v,2) for v in readings],flush=True)
        gain=2200/rms(signal)
        with wave.open(str(root/(label+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(signal)}h",*(round(v*gain) for v in signal)))


def scan(root):
    job=json.loads((root/"off/0.request.json").read_bytes())
    report=json.loads((root/"off/0.report.json").read_bytes())
    cp=report["checkpoints"][3]
    assert cp["eventId"]=="s.lead.2"
    job.update(resume=cp,phonemes=job["phonemes"][3:5])
    job["pcm"].update(startFrame=cp["frame"],frameCount=108000+MS*145-cp["frame"])
    job["phonemes"][1]["endFrame"]=108000+MS*145
    curve=job["pitchCurves"][0]
    curve["points"]=curve["points"][:7]
    old=capabilities(*BASE)
    new=capabilities(*FLAGS)
    rows=[]
    for k in (55,60,65,69,72,74,76,77,79,81,84):
        job["notes"][2]["midi"]=k
        a,b=[level(synth(job,c)[0][108000-cp["frame"]-START:],4,24) for c in (old,new)]
        assert abs(b)<=abs(a)+.001
        rows.append(dict(midi=k,before=a,after=b))
    by_midi={r["midi"]:r for r in rows}
    assert by_midi[60]["before"]>by_midi[60]["after"]
    assert by_midi[79]["before"]==by_midi[79]["after"]
    (root/"registers.json").write_bytes(json.dumps(rows,indent=2).encode())

def check(root):
    matrix(root)
    duet(root)
    compare(root)
    scan(root)


if __name__=="__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
