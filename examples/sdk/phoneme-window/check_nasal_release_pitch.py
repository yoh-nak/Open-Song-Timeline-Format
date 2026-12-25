"""Compare the same pulse through swept and parallel tracts in a long phrase."""
from check_nasal_gate_line import song, caps, synth, MS, local_pitch, rms
from check_curved_core import cast, negotiate
import continuous
from unittest.mock import patch
from array import array
import math,statistics,sys,json,wave
from pathlib import Path


def profile():
    cmd = cast("extended")["default"] + [
        "--nasal-m","--nasal-n","--nasal-slide","--nasal-curve",
        "--cross-note-nasal","--cross-note-bend","--bent-nasal-body",
        "--nasal-gate-line","--nasal-blend"]
    return negotiate.exchange(cmd,dict(protocol=negotiate._VERSION,operation="capabilities"))


def capture(job, config):
    original = continuous.glottal_pulse
    drive, clock = array("d"), array("d")
    def tap(phase, air, softness):
        value = original(phase, air, softness)
        clock.append(phase)
        drive.append(value*10000)
        return value
    with patch.object(continuous, "glottal_pulse", tap):
        audio, states = synth(job, config)
    assert len(clock) == len(audio)
    return audio, states, drive, clock


def measure(job, stages, clock):
    rows=[]
    for i in range(1,len(job["notes"])):
        note=job["notes"][i]
        p,v=job["phonemes"][2*i-1:2*i+1]
        at=p["endFrame"]-8*MS
        gate=note["startFrame"]
        bend=50 if i%2 else -50
        expected=note["midi"]*100+bend*(1-(at-gate)/(120*MS))
        f0=(clock[at]-clock[at-1])%1*48000
        row=dict(i=i,c=p["symbol"],v=v["symbol"],lead=(gate-p["startFrame"])//MS,
                 expected=expected,source=6900+1200*math.log2(f0/440)-expected)
        for name,x in stages.items():
            y=local_pitch(x,at,expected/100)
            row[name]=None if y is None else y-expected
        rows.append(row)
    return rows


def contrast(job,x):
    vals=[]
    for p in job["phonemes"][1::2]:
        b=p["endFrame"]
        vals.append(20*math.log10(rms(x[b:b+6*MS])/rms(x[b-6*MS:b])))
    return vals


def matched(path, data):
    gain = 2200/rms(data)
    samples = array("h",(round(v*gain) for v in data))
    if sys.byteorder != "little":
        samples.byteswap()
    with wave.open(str(path),"wb") as w:
        w.setparams((1,2,48000,0,"NONE",""))
        w.writeframes(samples.tobytes())


def check(root):
    root.mkdir(parents=True,exist_ok=False)
    job = song(121)
    baseline, parallel = caps(True), profile()
    assert baseline["engineId"] != parallel["engineId"] and parallel["nasalFlow"]
    x, _, p, clock = capture(job,baseline)
    matched(root/"sweep.wav",x)
    print("sweep",len(x),flush=True)
    y, states, q, other = capture(job,parallel)
    assert clock == other and p == q
    assert len(y)==len(x)==1394400 and max(map(abs,y))<32767
    matched(root/"blend.wav",y)
    rows=measure(job,dict(pulse=p,sweep=x,blend=y),clock)
    for mode,pcm in (("sweep",x),("blend",y)):
        for row,db in zip(rows,contrast(job,pcm),strict=True):
            row[mode+"Db"]=db
    (root/"release.json").write_text(json.dumps(rows,indent=2,ensure_ascii=False),"utf8")
    for name in ("source","pulse","sweep","blend","sweepDb","blendDb"):
        values=[abs(r[name]) for r in rows if r[name] is not None]
        print(name,len(values),statistics.median(values),max(values),flush=True)
    assert all(abs(r["source"])<1e-7 and abs(r["pulse"])<1 for r in rows)
    assert all(r["blend"] is not None for r in rows)
    for idx in (109,110):
        start=states[idx]["frame"]
        shape=dict(job["pcm"],startFrame=start,frameCount=job["pcm"]["frameCount"]-start)
        z,rs=synth(dict(job,pcm=shape,phonemes=job["phonemes"][idx:],resume=states[idx]),parallel)
        assert z==y[start:] and rs==states[idx:]
        print("exact restart",idx,start,flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
