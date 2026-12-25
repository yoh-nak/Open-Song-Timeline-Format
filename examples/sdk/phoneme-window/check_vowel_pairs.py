"""Direct renderer probes for every ordered pair of distinct reference vowels."""
import base64
from copy import deepcopy
from itertools import permutations
import math
from pathlib import Path
import struct
import sys

from check_vowel_vibrato import PROFILES, previous, render, save, samples, compare
from continuous import _spread_vowel_level

EDGE = 6000


def probe(template, name, left, right, midi):
    # Engine-only synthetic 125 ms notes on the 60 BPM part of the clock.
    job = deepcopy(template)
    origin = 60000
    job["pcm"].update(startFrame=origin,frameCount=2*EDGE)
    job["notes"] = job["notes"][-2:]
    job["phonemes"] = job["phonemes"][-2:]
    job["pitchCurves"] = job["pitchCurves"][-2:]
    for i,symbol in enumerate((left,right)):
        start = origin+i*EDGE
        tick = 1920+120*i
        job["notes"][i].update(midi=midi,startFrame=start,endFrame=start+EDGE,
                               startTick=tick,endTick=tick+120)
        job["phonemes"][i].update(symbol=symbol,startFrame=start,endFrame=start+EDGE,
                                  start_tick=tick,end_tick=tick+120,clip_offset_tick=tick-960)
        job["pitchCurves"][i]["points"] = [
            dict(at=tick-960+t,frame=start+50*t,
                 value=30*math.sin(math.tau*5.25*(i*EDGE+50*t)/48000)) for t in range(0,121,8)]
    answer = render(job,job["capabilities"],PROFILES[name])
    assert not answer["diagnostics"]
    return base64.b64decode(answer["audio"])


def collect(root):
    for name in ("compact","extended"):
        job = previous(root/(name+"-base"),0)[0]
        for midi in (57,64,72):
            with (root/f"{name}-{midi}.pcm").open("xb") as f:
                for a,b in permutations(PROFILES[name],2):
                    f.write(probe(job,name,a,b,midi))
            print(name,midi,flush=True)


def stats(x):
    power = [0]
    for v in x[EDGE-2400:EDGE+1440]:
        power.append(power[-1]+v*v)
    db = [10*math.log10(1+(power[i+480]-power[i])/480) for i in range(0,3361,48)]
    return max(abs(a-b) for a,b in zip(db,db[5:])),max(db)-min(db)


def rows(root):
    for name in ("compact","extended"):
        for midi in (57,64,72):
            with (root/f"{name}-{midi}.pcm").open("rb") as f:
                for a,b in permutations(PROFILES[name],2):
                    raw = f.read((2*EDGE+480)*2)
                    assert len(raw)==(2*EDGE+480)*2
                    yield name,midi,a,b,raw
                assert not f.read(1)


def audit(root, *, rerender=True):
    tests = {}
    for name in ("compact","extended"):
        prior = previous(root/(name+"-base"),0)[0]
        job = previous(root/(name+"-guard"),0)[0]
        assert job["capabilities"]["guardVowelLevel"]
        assert job["capabilities"]["engineId"] != prior["capabilities"]["engineId"]
        tests[name] = job
    counts = [[0]*5 for _ in range(2)]
    for name,midi,a,b,raw in rows(root):
        u = stats(samples(raw))
        for guard,results in zip((False,True),counts):
            trial = bytearray(raw)
            _spread_vowel_level(trial,EDGE,1440,1,guard=guard)
            v = stats(samples(trial))
            results[0] += int(trial!=raw)
            for i in (0,1):
                results[1+2*i] += int(v[i]<u[i]-1e-5)
                results[2+2*i] += int(v[i]>u[i]+1e-5)
            if guard:
                assert trial[2*(EDGE-480):] == raw[2*(EDGE-480):]
                assert trial[:2*(EDGE-1200)] == raw[:2*(EDGE-1200)]
                assert all(y<=x+1e-5 for x,y in zip(u,v)),(name,midi,a,b,u,v)
                if rerender:
                    assert probe(tests[name],name,a,b,midi)==trial,(name,midi,a,b)
    print("changed, peak down/up, range down/up",counts,flush=True)
    assert counts[1][1]>0 and counts[1][3]>0


def listen(root):
    for name in ("compact","extended"):
        old,new = [previous(root/(name+"-"+label),0) for label in ("base","guard")]
        assert old[2]==new[2]
        if name=="compact":
            assert old[1]==new[1]
        else:
            assert old[1]!=new[1]
            compare(root/(name+"-guard.wav"),(samples(old[1]),samples(new[1])))
        job,pcm,states = new
        for i,boundary in enumerate((60000,108000),2):
            split = boundary-job["pcm"]["startFrame"]
            shape = dict(job["pcm"],startFrame=boundary,frameCount=job["pcm"]["frameCount"]-split)
            answer = render(dict(job,resume=states[i],pcm=shape,phonemes=job["phonemes"][i:]),
                            job["capabilities"],PROFILES[name])
            assert base64.b64decode(answer["audio"])==pcm[2*split:]
            assert answer["checkpoints"]==states[i:]


if __name__=="__main__":
    root = Path(sys.argv[1])
    save(root,"base",[])
    save(root,"guard",["--spread-vowel-level","--guard-vowel-level"])
    collect(root)
    listen(root)
    audit(root)
