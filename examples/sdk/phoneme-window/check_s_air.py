"""A/B on two s-vowel joins with timing and pitch independently controlled."""
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_pitch_reader import fixture,selection,render,estimate,samples_at
from check_nasal_legato import rms


def controls(root):
    source,edits=fixture()
    root.mkdir(parents=True,exist_ok=True)
    for label,change in (("base",{}),("pitch",dict(pitch_edit=edits["pitch_edit"])),
                         ("timing",dict(boundaries=edits["boundaries"])),("edited",edits)):
        render(source,root/label,**selection(),**change,start_frame=12000,pitch_plan=True,
               reuse=root/"base" if change else None)


def generate(root,prior):
    source,edits=fixture()
    active=selection()
    active["default"].append("--s-air-overlap")
    for name,change,previous in (("base",{},prior/"base"),("pitch",dict(pitch_edit=edits["pitch_edit"]),root/"air-base"),
                                 ("timing",dict(boundaries=edits["boundaries"]),root/"air-base"),
                                 ("edited",edits,root/"air-pitch"),("fresh",edits,None)):
        reports,audit=render(source,root/("air-"+name),**active,**change,
                             start_frame=12000,pitch_plan=True,reuse=previous)
        print(name,[v["mode"] for v in reports],flush=True)


def suffix(root):
    import base64
    import continuous
    from formant_bank import load_bank
    from check_formant_bank import BANK,PIN
    vowels,_=load_bank(BANK,PIN)
    path=root/"air-fresh"
    job=json.loads((path/"0.request.json").read_bytes())
    report=json.loads((path/"0.report.json").read_bytes())
    cp=next(c for c in report["checkpoints"] if c["eventId"]=="a.lead.2")
    start=cp["frame"]
    drop=start-job["pcm"]["startFrame"]
    job["pcm"]["startFrame"]=start
    job["pcm"]["frameCount"]-=drop
    job["resume"]=cp
    job["phonemes"]=[p for p in job["phonemes"] if p["startFrame"]>=start]
    result=continuous.render(job,job["capabilities"],vowels)
    samples=samples_at(root,"air-fresh",0)[drop:]
    assert base64.b64decode(result["audio"])==struct.pack(f"<{len(samples)}h",*samples)
    print("resume at",start,len(samples),flush=True)


def compare(root,prior):
    measures=[]
    for label in ("base","pitch","timing","edited"):
        folder=prior if label in ("base","edited") else root
        x=samples_at(folder,label,0)
        y=samples_at(root,"air-"+label,0)
        assert samples_at(folder,label,1)==samples_at(root,"air-"+label,1)
        lead=json.loads((root/("air-"+label)/"0.report.json").read_bytes())
        low=json.loads((root/("air-"+label)/"1.report.json").read_bytes())
        assert low["mode"]=="reused" and lead["mode"]==("full" if label=="base" else "partial")
        delay=1200 if label in ("timing","edited") else 0
        centers=[12000,96000+delay]
        assert all(a==b or any(c-96<=i<c+144 for c in centers) for i,(a,b) in enumerate(zip(x,y)))
        for c in centers:
            before,after=[rms(signal[c-48:c+48]) for signal in (x,y)]
            reference=rms(x[c-480:c-96])
            assert before<after and abs(after-reference)<abs(before-reference)
            assert max(abs(v) for v in y[c-96:c+144])<32767
            measures.append(dict(label=label,frame=c+12000,before=before,after=after,reference=reference))
        # Measure the first voiced windows, independently of the noise level.
        start=-35 if label in ("pitch","edited") else 0
        for ms in (15,20,30,60):
            hz,q=estimate(y,centers[1]+ms*48)
            expected=start+(45-start)*(delay+ms*48)/24000
            error=1200*math.log2(hz/440)-300-expected
            assert q>.94 and abs(error)<2,(label,ms,error,q)
            measures.append(dict(label=label,ms=ms,centsError=error,correlation=q))
        if label=="edited":
            for name,signal in (("before",x),("after",y)):
                gain=2200/rms(signal)
                with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
                    w.setparams((1,2,48000,0,"NONE","NONE"))
                    w.writeframes(struct.pack("<240480h",*(round(v*gain) for v in signal)))
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"air-edited"/f).read_bytes()==(root/"air-fresh"/f).read_bytes()
    suffix(root)
    (root/"joins.json").write_bytes(json.dumps(measures,indent=2).encode())
    print("max cents",max(abs(r["centsError"]) for r in measures if "ms" in r))
    print("RMS",[(round(r["before"]),round(r["after"]),round(r["reference"])) for r in measures if "frame" in r])


def check(root):
    controls(root)
    generate(root,root)
    compare(root,root)


if __name__=="__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
