"""Tempo split and independent host boundary probes for /s/ + vowel bends."""
import json
from pathlib import Path
import math
import struct
import wave
from tempfile import TemporaryDirectory
import sys
from hashlib import sha256

from check_s_bend import BASE, MS, START, VOWELS, capabilities, level, pair, rms, synth
from check_formant_bank import fixture,render,selection
from check_pitch_reader import receive
import continuous


def probe(symbol, midi, offset, subdivide=False):
    job=pair(symbol,600,144*MS,midi=midi)
    split=START+offset
    start=split-600
    job["notes"][0]["startFrame"]=start
    points=[dict(at=0,frame=start,value=100),dict(at=24,frame=split,value=75,derived=True),
            dict(at=96,frame=split+3600,value=0)]
    if subdivide:
        points[1:1]=[dict(at=12,frame=start+300,value=87.5)]
        points.insert(-1,dict(at=60,frame=split+1800,value=37.5))
    job["pitchCurves"]=[dict(id="bend",targetNoteId="n",unit="cents",interpolation="linear",points=points)]
    return job


def source_for(split):
    score=json.loads(fixture()[0])
    score["timeline"]["tempoChanges"][1]["at"]=2904
    clip=score["tracks"][0]["clips"][0]
    clip["notes"][2]["pitch"]=79
    curve=clip["vocalPerformances"][0]["pitchCurves"][1]
    curve["points"]=[dict(at=1920,value=100),dict(at=2016,value=0)]
    if split:
        curve["points"].insert(1,dict(at=1944,value=75))
    return json.dumps(score,ensure_ascii=False).encode()


def take(root,label,tick,split=False,prior=None):
    folder=root/label
    folder.mkdir()
    source=source_for(split)
    (folder/"duet.ostf").write_bytes(source)
    boundaries=fixture()[1]["boundaries"]
    boundaries.update(sourceSha256=sha256(source).hexdigest())
    boundaries["moves"][0]["toTick"]=tick
    opts=selection()
    opts["default"].extend((*BASE,"--s-bend-level"))
    reports,audit=render(source,folder/"audio",**opts,start_frame=12000,pitch_plan=True,
                         boundaries=boundaries,reuse=root/prior/"audio" if prior else None)
    modes=[r["mode"] for r in reports]
    print(label,modes,flush=True)
    assert modes==(["partial","reused"] if prior else ["full","full"])
    packet=dict(bindings=opts["singer_bindings"],startFrame=12000,moves=boundaries["moves"],
                pitchEdit=None,audit=audit,report=dict(voices=reports))
    targets=receive(folder,packet)
    (folder/"targets.json").write_bytes(json.dumps(targets,ensure_ascii=False).encode())
    point=reports[0]["pitchPlan"]["pitchCurves"][1]["points"][1]
    assert point["frame"]==72600 and point["value"]==75 and point.get("derived",False)==(not split)
    phone=targets[0]["phones"][4]
    assert phone["startFrame"]=={2903:72575,2904:72600,2905:72650}[tick]
    expected=100*(2976-tick)/96
    assert abs(phone["segments"][0]["firstCents"]-expected)<1e-8
    print(tick,phone["startFrame"],expected,flush=True)


def duet(root):
    root.mkdir(parents=True,exist_ok=True)
    take(root,"before",2903)
    take(root,"at",2904,prior="before")
    take(root,"after",2905,prior="at")
    take(root,"authored",2905,split=True)
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"after/audio"/f).read_bytes()==(root/"authored/audio"/f).read_bytes()
    assert (root/"after/targets.json").read_bytes()==(root/"authored/targets.json").read_bytes()
    print("explicit and projected split matched",flush=True)


def matrix(root):
    root.mkdir(parents=True,exist_ok=True)
    caps=capabilities(*BASE,"--s-bend-level")
    assert caps["engineId"]=="glottal-formants-file-sair-bend/3"
    data=[]
    for v in VOWELS:
        for offset in (480,300,240,25,1,0,-1,-50):
            job=probe(v,79,offset)
            x,states=synth(job,caps)
            split=probe(v,79,offset,True)
            y,other=synth(split,caps)
            assert x==y and states==other,(v,offset)
            pcm=dict(job["pcm"],startFrame=START,frameCount=144*MS)
            suffix=dict(job,pcm=pcm,resume=states[1],phonemes=job["phonemes"][1:])
            assert synth(suffix,caps)[0]==x[START:]
            weight=continuous._s_bend_weight(job["pitchCurves"][0],START)
            data.append(dict(vowel=v,offset=offset,weight=weight,db=level(x,4,24)))
        print(v,flush=True)
    (root/"levels.json").write_bytes(json.dumps(data,ensure_ascii=False,indent=2).encode())
    for v in VOWELS:
        db={r["offset"]:r["db"] for r in data if r["vowel"]==v}
        assert abs(db[1]-db[0])<.003 and abs(db[0]-db[-1])<.003
    print([r for r in data if r["vowel"]=="i"],flush=True)


def compare(root):
    source=(root/"before/duet.ostf").read_bytes()
    moves=fixture()[1]["boundaries"]
    moves["sourceSha256"]=sha256(source).hexdigest()
    moves["moves"][0]["toTick"]=2903
    opts=selection()
    opts["default"].extend(BASE)
    render(source,root/"off",**opts,start_frame=12000,pitch_plan=True,boundaries=moves)
    assert (root/"off/1.wav").read_bytes()==(root/"before/audio/1.wav").read_bytes()
    for label,folder in (("off","off"),("on","before/audio")):
        with wave.open(str(root/folder/"0.wav")) as w:
            assert (w.getnchannels(),w.getframerate(),w.getsampwidth())==(1,48000,2)
            frames=w.getnframes()
            signal=struct.unpack(f"<{frames}h",w.readframes(frames))
        if label=="off":
            original=signal
        else:
            assert len(original)==len(signal) and original!=signal
            changes=[i+12000 for i,(a,b) in enumerate(zip(original,signal)) if a!=b]
            assert 72575+3*MS<=changes[0]<=changes[-1]<72575+44*MS
            print("changed",len(changes),changes[0],changes[-1],flush=True)
        print(label,frames,level(signal[72575-12000-START:],4,24),flush=True)
        gain=2200/rms(signal)
        with wave.open(str(root/(label+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{frames}h",*(round(x*gain) for x in signal)))


def edges():
    for shift in range(-480,481):
        def weight(offset,split):
            j=probe("i",79,offset,split)
            return continuous._s_bend_weight(j["pitchCurves"][0],START)
        assert abs(weight(shift,True)-weight(shift,False))<1e-12
        # Mirror the same two slopes around the reference window midpoint.
        points=[dict(frame=START+80*MS-shift-3600,value=0),
                dict(frame=START+80*MS-shift,value=75),
                dict(frame=START+80*MS-shift+600,value=100)]
        if points[0]["frame"]>START:
            points.insert(0,dict(frame=START,value=0))
        curve=dict(interpolation="linear",points=points)
        assert abs(weight(shift,False)-continuous._s_bend_weight(curve,START))<1e-12


def check(root):
    edges()
    matrix(root)
    duet(root)
    compare(root)


if __name__=="__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
