"""Compare a bilingual duet, then isolate five vowels on identical pitch ramps."""
import base64
from copy import deepcopy
import math
from pathlib import Path
import sys

from check_s_curve_tract import (PROFILES, command, compare, encode, previous, read_stem,
                                 render, run, samples, source, step, suffix)

TIMES = (16,25,35,45,60,85)


def estimate(x, center, midi):
    """Normalized correlation with a 15 ms window centered between both cycles."""
    expected = 48000/(440*2**((midi-69)/12))

    def loss(lag):
        start = center-360-lag//2
        a,b = x[start:start+720], x[start+lag:start+lag+720]
        return 1-sum(u*v for u,v in zip(a,b))/math.sqrt(sum(u*u for u in a)*sum(v*v for v in b))

    values = {k:loss(k) for k in range(round(.89*expected),round(1.11*expected)+1)}
    k = min(values,key=values.get)
    assert min(values)<k<max(values) and values[k]<.2
    a,b,c = [values[k+i] for i in (-1,0,1)]
    return 1200*math.log2(expected/(k+.5*(a-c)/(a-2*b+c)))


def probe(name, voice, old, new):
    job,raw,states = previous(new,voice)
    ref,prior,points = previous(old,voice)
    assert states==points and ref["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
    for field in ("notes","pcm","pitchCurves","phonemes","sourceSha256"):
        assert ref[field]==job[field]
    k, = [i for i,p in enumerate(job["phonemes"]) if p["symbol"]=="s"]
    start = states[k+1]["frame"]
    curve, = job["pitchCurves"]
    p,q = curve["points"][:2]
    assert start==p["frame"]==57600 and q["frame"]-start==2400 and q["value"]==0
    midi = next(n["midi"] for n in job["notes"] if n["id"]==curve["targetNoteId"])
    wanted = [p["value"]*max(0,1-t/50) for t in TIMES]
    for vowel in "aeiou":
        part = deepcopy(suffix(job,states[k],k))
        part["phonemes"][1]["symbol"] = vowel
        edge = start-part["pcm"]["startFrame"]
        def play(request,caps):
            reply = render(dict(request,capabilities=caps),caps,PROFILES[name])
            return base64.b64decode(reply["audio"]),reply["checkpoints"]
        first,_ = play(part,ref["capabilities"])
        second,checkpoints = play(part,job["capabilities"])
        if vowel=="e":
            offset = 2*(states[k]["frame"]-job["pcm"]["startFrame"])
            assert raw[:offset]==prior[:offset] and first==prior[offset:] and second==raw[offset:]
            assert checkpoints==states[k:]
        resume = suffix(part,checkpoints[1],1)
        assert play(resume,job["capabilities"])==(second[edge*2:],checkpoints[1:])
        x,y = samples(first),samples(second)
        assert x[:edge+120]==y[:edge+120] and x[edge+960:]==y[edge+960:]
        assert max(map(abs,y))<32767
        before,after = step(x,edge),step(y,edge)
        trace = [estimate(y,edge+48*t,midi) for t in TIMES]
        error = max(abs(u-v) for u,v in zip(trace,wanted))
        print(name,voice,vowel,round(before,3),round(after,3),round(error,3),flush=True)
        assert after<=before and error<10
        assert all((v-u)*p["value"]<0 for u,v in zip(trace[:4],trace[1:5]))
        yield dict(singer=name,voice=voice,vowel=vowel,beforeDb=before,afterDb=after,
                   expectedCents=wanted,estimatedCents=trace,maxErrorCents=error)


def verify(root):
    root.mkdir(parents=True)
    data = source()
    (root/"duet.ostf").write_bytes(data)
    rows = []
    for name in ("extended","compact"):
        old,new = root/(name+"-old"),root/(name+"-new")
        flags = command(name)+["--s-curve-tract","--s-curve-ease"]
        for folder,cmd in ((old,flags[:-1]),(new,flags)):
            run(data,folder,cmd,strict=True,mix=True)
        for voice in (0,1):
            rows.extend(probe(name,voice,old,new))
            compare(root/f"{name}-{voice}.wav",[samples(previous(d,voice)[1]) for d in (old,new)])
        compare(root/f"{name}-mix.wav",[read_stem(d/"mix.wav") for d in (old,new)])
        if name=="extended":
            edit = source(True)
            reports = run(edit,root/"partial",flags,strict=True,mix=True,reuse=new)
            assert [r["mode"] for r in reports]==["partial","reused"]
            run(edit,root/"fresh",flags,strict=True,mix=True)
            for i in (0,1):
                assert previous(root/"partial",i)==previous(root/"fresh",i)
            assert (root/"partial/mix.wav").read_bytes()==(root/"fresh/mix.wav").read_bytes()
    (root/"measurements.json").write_bytes(encode(dict(timesMs=TIMES,probes=rows)))


if __name__=="__main__":
    verify(Path(sys.argv[1]))
