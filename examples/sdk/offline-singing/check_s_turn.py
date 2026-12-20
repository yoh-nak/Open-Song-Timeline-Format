"""Probe early pitch reversals and sustained bends on the lower /a/."""
import base64
import json
import math
from pathlib import Path
import secrets
import sys

from check_s_bend import (untreated, blind, check_pack, check_page, command, continuous, db, encode,
                          excerpt, gap, listen, page, previous, run, samples, score, verify_time)


def bent(points):
    data = json.loads(score(0))
    clip = data["tracks"][1]["clips"][0]
    curve = clip["vocalPerformances"][0]["pitchCurves"][2]
    start = clip["notes"][13]["start"]
    curve["points"] = [dict(at=start+t,value=c) for t,c in points]
    return encode(data)


def shape(amount,ticks):
    if ticks:
        return [(0,0),(ticks,amount),(2*ticks,0),(544,0)]
    return [(0,0),(192,amount),(320,amount),(512,0),(544,0)]


CASES = {"dip14":(-300,14),"dip15":(-300,15),"dip16":(-300,16),
         "dip20":(-300,20),"rise20":(300,20),"longUp":(500,0),"longDown":(-500,0)}


def render(root):
    root.mkdir(parents=True)
    for enabled in (False,True):
        prior = None
        for name,args in CASES.items():
            data = bent(shape(*args))
            if not enabled:
                (root/f"{name}.ostf").write_bytes(data)
            dest = root/f"{name}-{'revised' if enabled else 'base'}"
            reports = run(data,dest,command(enabled),strict=True,mix=True,reuse=prior)
            modes = [r["mode"] for r in reports]
            assert modes == (["reused","partial"] if prior else ["full","full"])
            print(dest.name,modes,flush=True)
            prior = dest


def boundaries(points):
    # Integrate each linear cents segment separately as a geometric sum.
    def cycles(n):
        total = 0.
        for (a,u),(b,v) in zip(points,points[1:]):
            frames = max(0,min(n,b*15)-a*15)
            start_hz = 440*2**((55-69+u/100)/12)
            step = math.log(2)*(v-u)/(1200*(b-a)*15)
            total += start_hz/48000*(math.expm1(step*frames)/math.expm1(step) if step else frames)
        return total
    return tuple(min(range(673),key=lambda n:abs(cycles(n)-k)) for k in (1,2))


def pitch(x,amount):
    expected = 440*2**((55-69+amount/100)/12)
    # Search over +/- 4 semitones about the plateau, using a normalised
    # waveform correlation within 60-100 ms. Both windows stay on the hold.
    def corr(lag):
        a = x[2880:4320]
        b = x[2880+lag:4320+lag]
        return sum(u*v for u,v in zip(a,b))/math.sqrt(sum(u*u for u in a)*sum(v*v for v in b))
    lo = math.floor(48000/expected/2**(4/12))
    hi = math.ceil(48000/expected*2**(4/12))
    lag = max(range(lo,hi+1),key=corr)
    return 48000/lag,1200*math.log2(48000/lag/expected),corr(lag)


def compare_revision(root,prior_engine):
    # Supply a trusted local copy of continuous.py from d6c8e55ff.
    revision = root/"revision"
    revision.mkdir()
    cmd = command(True)
    cmd[1] = str(prior_engine)
    prior = None
    levels = []
    for name in ("dip14","dip15","dip16","dip20"):
        old = revision/f"{name}-base"
        new = root/f"{name}-revised"
        run((root/f"{name}.ostf").read_bytes(),old,cmd,strict=True,mix=True,reuse=prior)
        prior = old
        assert previous(old,0)[1:]==previous(new,0)[1:]
        job,x,s = previous(old,1)
        assert "-scyclebend/1" in job["capabilities"]["engineId"]
        _,y,t = previous(new,1)
        pos = s[26]["frame"]-job["pcm"]["startFrame"]
        assert s==t and x[:pos*2]==y[:pos*2] and x[2*(pos+288):]==y[2*(pos+288):]
        assert (x==y)==(name=="dip14")
        levels.append([db(samples(w)[pos:pos+144]) for w in (x,y)])
        print(name,levels[-1],flush=True)
    assert abs(levels[0][0]-levels[1][0])>2.8 and abs(levels[0][1]-levels[1][1])<.02
    (revision/"levels.json").write_bytes(encode(levels))
    def reader(folder,part):
        return listen((root if folder.name.endswith("-revised") else revision)/folder.name,part)
    pairs = [(name,part) for name in ("dip15","dip16","dip20") for part in ("lower","duet")]
    pack(revision,pairs,reader)


def pack(root,pairs,reader):
    blind(root,secrets.randbits(63),cases=pairs,reader=reader)
    page(root,pairs,frames=41311)
    check_pack(root,pairs,reader=reader,frames=41311)
    check_page(root,pairs,frames=41311)


def verify(root):
    rows = {}
    for name,args in CASES.items():
        points = shape(*args)
        data = bent(points)
        assert (root/f"{name}.ostf").read_bytes()==data
        old,new = root/f"{name}-base",root/f"{name}-revised"
        assert previous(old,0)[1:]==previous(new,0)[1:]
        ref,x,first = previous(old,1)
        job,y,second = previous(new,1)
        assert {k for k in ref if ref[k]!=job[k]}=={"capabilities","requestId"}
        assert "-scyclebend3/1" in job["capabilities"]["engineId"]
        assert first==second and len(x)==len(y)
        _,start = verify_time(job,json.loads(data),1)
        pos = start-job["pcm"]["startFrame"]
        curve = next(c for c in job["pitchCurves"] if c["targetNoteId"]=="lower.13")
        assert [(p["frame"]-start,p["value"]) for p in curve["points"]]==[(t*15,c) for t,c in points]
        assert x[:2*(pos+1)]==y[:2*(pos+1)] and x[2*(pos+288):]==y[2*(pos+288):]
        a,b = samples(x)[pos:],samples(y)[pos:]
        n,end = boundaries(points)
        raw = untreated(job,second,start)
        expected = bytearray(raw)
        continuous._ease_s_voicing(expected,0,8160,480,n,end)
        assert expected[:864]==y[2*pos:2*(pos+432)]
        peak = max(map(abs,samples(raw[:864])))
        assert max(map(abs,b[:432]))<=peak<32767
        assert all(l*r>=0 for l,r in zip(a[:288],b[:288]))
        before,after = [gap(z,n,end) for z in (a,b)]
        assert 0<after<before and 0<gap(b,144,288)<gap(a,144,288)
        row = dict(first=n,second=end-n,before=before,after=after,head=db(b[:144]),
                   peakFrame=max(range(432),key=lambda k:abs(b[k])))
        if not args[1]:
            hz,error,correlation = pitch(b,args[0])
            assert abs(error)<6 and correlation>.99
            row.update(hz=hz,errorCents=error,correlation=correlation)
        rows[name] = row
        print(name,row,flush=True)
        if name in ("dip15","longUp"):
            full = continuous.render(job,job["capabilities"],continuous.PROFILES["compact-unrounded"])
            assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
            cuts = sorted({start-144,start,start+96,start+n,start+end,start+8160,
                           *(start+t*15 for t,_ in points)})
            parts = [excerpt(new,1,l,r,command(True))[0] for l,r in zip(cuts,cuts[1:])]
            assert b"".join(parts)==y[2*(pos-144):2*(pos+8160)]
    assert [rows[k]["peakFrame"] for k in ("dip14","dip15")]==[192,191]
    heads = [rows[k]["head"] for k in ("dip14","dip15","dip16")]
    assert max(heads)-min(heads)<.05
    (root/"turns.json").write_bytes(encode(rows))
    pack(root,[(name,part) for name in CASES for part in ("lower","duet")],listen)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
    if len(sys.argv)>2:
        compare_revision(root,Path(sys.argv[2]).resolve(strict=True))
