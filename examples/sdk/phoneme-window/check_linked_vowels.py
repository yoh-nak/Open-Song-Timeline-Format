"""Three rapid IPA vowels on a single lyric unit with continuous pitch."""
from check_short_guard import template, RAMP, previous, PROFILES, render, samples
from check_curved_core import difference, edge, rms
from copy import deepcopy
from pathlib import Path
import math
import json
import base64
import sys

CORE = RAMP+["--curved-vowel-core","--keep-vowel-attack"]
LINK = CORE+["--linked-vowel-core"]


def phrase(template,phones,ticks,midi):
    job = deepcopy(template)
    job["pcm"].update(startFrame=60000,frameCount=150*ticks)
    for key in ("notes","phonemes","pitchCurves"):
        job[key] = job[key][-3:]
    for i,symbol in enumerate(phones):
        start = 60000+50*ticks*i
        tick = 1920+ticks*i
        job["notes"][i].update(midi=midi,startFrame=start,endFrame=start+50*ticks,
                               startTick=tick,endTick=tick+ticks)
        job["phonemes"][i].update(symbol=symbol,startFrame=start,endFrame=start+50*ticks,
                                 start_tick=tick,end_tick=tick+ticks,clip_offset_tick=tick-960)
        job["pitchCurves"][i]["points"] = [
            dict(at=tick-960+t,frame=start+50*t,
                 value=25*math.sin(math.tau*5*(i*ticks+t)/960)) for t in [*range(0,ticks,8),ticks]]
    return job


def synth(job,caps,name):
    result = render(dict(job,capabilities=caps),caps,PROFILES[name])
    assert not result["diagnostics"]
    return samples(base64.b64decode(result["audio"])),result["checkpoints"]


def matrix(root):
    rows = []
    for name in ("compact","extended"):
        source = template(root,name,CORE)
        off = source["capabilities"]
        on = template(root,name,LINK)["capabilities"]
        for phones in ("iai","aie","eio","oai","iue","eui","uoa","aou"):
            for ticks in (24,32,40):
                n = ticks*50
                for midi in (57,64):
                    job = phrase(source,phones,ticks,midi)
                    x,old = synth(job,off,name)
                    y,states = synth(job,on,name)
                    assert old==states
                    hold = deepcopy(job)
                    hold["phonemes"][-1]["symbol"] = phones[1]
                    ref,_ = synth(hold,off,name)
                    a,b = [difference(w[n:],n,midi,ref[n:]) for w in (x,y)]
                    rows.append((name,phones,ticks,midi,a,b,edge(y,2*n)-edge(x,2*n),
                                 20*math.log10(rms(y[n:2*n])/rms(x[n:2*n]))))
    return rows


def fast(root):
    from check_vowel_vibrato import fixture, run, encode, BASE, FLAGS, COMPACT, EXTENDED
    root.mkdir(parents=True,exist_ok=True)
    song = json.loads(fixture())
    clip = song["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    for i,(start,length) in enumerate(((960,32),(992,1888)),1):
        clip["notes"][i].update(start=start,duration=length,pitch=64)
        perf["phonemeEvents"][i+1].update(start=start,duration=length)
        perf["pitchCurves"][i]["points"] = [
            dict(at=start+t,value=25*math.sin(math.tau*5*(start+t-960)/960))
            for t in [*range(0,length,8),length]]
    perf["pitchCurves"][0]["points"][-1]["value"] = 0
    raw = encode(song)
    (root/"fast.ostf").write_bytes(raw)
    for name,cmd in (("compact",COMPACT),("extended",EXTENDED)):
        for label,flags in (("base",CORE),("linked",LINK)):
            run(raw,root/(name+"-"+label),EXTENDED+BASE,
                routes={"voice.lead":cmd+FLAGS+["--short-vowels"]+flags},strict=True,mix=True)
        print(name,flush=True)


def verify(root):
    from check_palatal_flow import compare
    for name in ("compact","extended"):
        base = root/(name+"-base")
        linked = root/(name+"-linked")
        old,pcm0,prior = previous(base,0)
        job,pcm,states = previous(linked,0)
        assert prior==states and previous(base,1)[1]==previous(linked,1)[1]
        x,y = samples(pcm0),samples(pcm)
        origin = job["pcm"]["startFrame"]
        start,end = 60000-origin,61600-origin
        changed = [i for i,(a,b) in enumerate(zip(x,y)) if a!=b]
        print(name,len(changed),min(changed)-start,max(changed)-start,flush=True)
        assert min(changed)>=start+288 and max(changed)<end-288
        compare(root/(name+"-ab.wav"),(x,y))
        for i,frame in ((2,60000),(3,61600)):
            shape = dict(job["pcm"],startFrame=frame,frameCount=job["pcm"]["frameCount"]-frame+origin)
            resumed = dict(job,resume=states[i],pcm=shape,phonemes=job["phonemes"][i:])
            z,rs = synth(resumed,job["capabilities"],name)
            assert z==y[frame-origin:] and rs==states[i:]
        for case in ("repeat","long","step","jump","bare"):
            target = deepcopy(job)
            if case=="long":
                target = phrase(job,"iai",64,64)
            if case=="repeat":
                target["phonemes"][-1]["symbol"]="a"
            if case=="step":
                target["pitchCurves"][-2]["interpolation"]="step"
            if case=="jump":
                target["pitchCurves"][-1]["points"][0]["value"]+=1
            if case=="bare":
                target["pitchCurves"]=[]
            assert synth(target,old["capabilities"],name)==synth(target,job["capabilities"],name),case

def report(root):
    from statistics import median
    rows = matrix(root)
    assert len(rows)==96 and all(a>b and abs(delta)<.1 and abs(level)<.5
                                 for _,_,_,_,a,b,delta,level in rows)
    print("median harmonic distance",median(row[4] for row in rows),median(row[5] for row in rows))
    (root/"measurements.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__=="__main__":
    root = Path(sys.argv[1])
    fast(root)
    verify(root)
    report(root)
