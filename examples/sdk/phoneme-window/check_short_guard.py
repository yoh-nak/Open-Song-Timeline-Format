from check_vowel_pairs import previous, PROFILES, render, samples
from check_vowel_vibrato import FLAGS, COMPACT, EXTENDED
from pathlib import Path
from copy import deepcopy
import math, sys, base64, json, subprocess


def template(root,name,extra):
    j = previous(root/(name+"-base"),0)[0]
    cmd = (COMPACT if name=="compact" else EXTENDED)+FLAGS+["--short-vowels"]+extra
    j["capabilities"] = json.loads(subprocess.check_output(cmd,input=json.dumps(
        dict(operation="capabilities",protocol=j["protocol"])).encode()))
    return j


def pair(template,name,phones,ticks,midi=64):
    job = deepcopy(template)
    job["pcm"].update(startFrame=60000,frameCount=100*ticks)
    for key in ("notes","phonemes","pitchCurves"):
        job[key] = job[key][-2:]
    for i,symbol in enumerate(phones):
        start = 60000+50*ticks*i
        tick = 1920+ticks*i
        job["notes"][i].update(midi=midi,startFrame=start,endFrame=start+50*ticks,
                               startTick=tick,endTick=tick+ticks)
        job["phonemes"][i].update(symbol=symbol,startFrame=start,endFrame=start+50*ticks,
                                 start_tick=tick,end_tick=tick+ticks,clip_offset_tick=tick-960)
        job["pitchCurves"][i]["points"] = [
            dict(at=tick-960+t,frame=start+50*t,
                 value=30*math.sin(math.tau*5.25*(i*ticks+t)/960)) for t in [*range(0,ticks,8),ticks]]
    answer = render(job,job["capabilities"],PROFILES[name])
    assert not answer["diagnostics"]
    return base64.b64decode(answer["audio"])


GUARD = ["--spread-vowel-level","--guard-vowel-level"]

RAMP = GUARD+["--short-guard-ramp"]


def sweep(root):
    count = active = faded = 0
    for name in ("compact","extended"):
        configs = [template(root,name,flags) for flags in ([],GUARD,RAMP)]
        for phones in ("ai","ia","eu","ou","oi","ua","ie","io","ui","ei"):
            for ticks in (47,48,49,52,57,58):
                x,y,z = [samples(pair(t,name,phones,ticks)) for t in configs]
                count += 1
                old,new = [max(abs(a-b) for a,b in zip(x,v)) for v in (y,z)]
                if ticks<=48:
                    assert z==x
                    active += int(old>0)
                if ticks>=58:
                    assert z==y
                if 48<ticks<58:
                    r = (ticks*50-2400)/480
                    assert new <= old*r*r*(3-2*r)+.51
                    faded += int(0<new<old)
                edge = 50*ticks
                assert z[edge-480:]==x[edge-480:]
                if phones=="ie":
                    print(name,ticks,old,new,flush=True)
    print("cases, threshold, partial",count,active,faded)
    assert active>0 and faded>0

def fast(root):
    from check_vowel_vibrato import fixture, run, encode, BASE
    from check_palatal_flow import compare
    root.mkdir(parents=True,exist_ok=True)
    song = json.loads(fixture())
    song["lyrics"]["phrases"][0]["text"] = "みいえ"
    unit = song["lyrics"]["units"][0]
    unit.update(text="みいえ",pronunciation="ミイエ")
    unit["phonetics"][0]["symbols"] = ["m","i","i","e"]
    clip = song["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    perf["phonemeEvents"][2]["symbol"] = "i"
    perf["phonemeEvents"][3]["symbol"] = "e"
    for i,(start,length) in enumerate(((960,49),(1009,1871)),1):
        clip["notes"][i].update(start=start,duration=length,pitch=64)
        perf["phonemeEvents"][i+1].update(start=start,duration=length)
        perf["pitchCurves"][i]["points"] = [
            dict(at=start+t,value=30*math.sin(math.tau*5.25*(start+t-960)/960))
            for t in [*range(0,length,8),length]]
    perf["pitchCurves"][0]["points"][-1]["value"] = 0
    raw = encode(song)
    (root/"fast.ostf").write_bytes(raw)
    for name,cmd in (("compact",COMPACT),("extended",EXTENDED)):
        for label,flags in (("base",[]),("guard",GUARD),("ramp",RAMP)):
            run(raw,root/(name+"-"+label),EXTENDED+BASE,
                routes={"voice.lead":cmd+FLAGS+["--short-vowels"]+flags},strict=True,mix=True)
        jobs = [previous(root/(name+"-"+tag),0) for tag in ("base","guard","ramp")]
        x,y,z = [samples(j[1]) for j in jobs]
        print(name,"fast",max(abs(a-b) for a,b in zip(x,y)),max(abs(a-b) for a,b in zip(x,z)),flush=True)
        assert jobs[0][2]==jobs[1][2]==jobs[2][2]
        assert 0<max(abs(a-b) for a,b in zip(x,z))<=max(abs(a-b) for a,b in zip(x,y))*.031
        compare(root/(name+"-ab.wav"),(y,z))

def resumes(root):
    for name in ("compact","extended"):
        job,pcm,states = previous(root/(name+"-ramp"),0)
        for i in (2,3):
            start = job["phonemes"][i]["startFrame"]
            split = start-job["pcm"]["startFrame"]
            shape = dict(job["pcm"],startFrame=start,frameCount=job["pcm"]["frameCount"]-split)
            answer = render(dict(job,resume=states[i],pcm=shape,phonemes=job["phonemes"][i:]),
                            job["capabilities"],PROFILES[name])
            assert base64.b64decode(answer["audio"])==pcm[2*split:]
            assert answer["checkpoints"]==states[i:]
        print(name,"resume PASS",flush=True)


if __name__=="__main__":
    root = Path(sys.argv[1])
    fast(root)
    resumes(root)
    sweep(root)
