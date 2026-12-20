"""Check the attack of /a/ with flat and moving pitch curves after /s/."""
import base64
import json
import math
from pathlib import Path
import secrets
import sys

from checkpoint_excerpt import plan
from check_s_cycle import (blind, check_pack, check_page, continuous, db, encode, engine,
                           excerpt, listen, page, previous, run, samples, source, verify_time)


def score(cents,midi=55):
    data = json.loads(source(midi))
    clip = data["tracks"][1]["clips"][0]
    note = clip["notes"][13]
    at = note["start"]
    points = [dict(at=at+t,value=value) for t,value in
              ((0,cents),(48,0),(544,0))]
    clip["vocalPerformances"][0]["pitchCurves"].insert(2,dict(
        id="lower.bend.13",targetNoteId=note["id"],unit="cents",interpolation="linear",points=points))
    return encode(data)


BENDS = (0,1,-1,100,-100,300,-300)


def command(enabled):
    return engine(True)+(["--s-cycle-bend"] if enabled else [])


def render(root):
    root.mkdir(parents=True)
    for enabled in (False,True):
        prior = None
        for cents in BENDS:
            data = score(cents)
            if not enabled:
                (root/f"{cents}.ostf").write_bytes(data)
            dest = root/f"{cents}-{'revised' if enabled else 'base'}"
            reports = run(data,dest,command(enabled),strict=True,mix=True,reuse=prior)
            modes = [r["mode"] for r in reports]
            print(dest.name,modes,flush=True)
            assert modes == (["reused","partial"] if prior else ["full","full"])
            prior = dest


def edges(cents,midi=55):
    # Independently sum the geometric series of phase steps from the
    # linear 48-tick ramp (720 frames at 200 BPM, 960 PPQ).
    initial = (440/48000)*2**((midi-69+cents/100)/12)
    rate = -math.log(2)*cents/(1200*720)
    def turns(n):
        return initial*(math.expm1(rate*n)/math.expm1(rate) if rate else n)
    return tuple(min(range(721),key=lambda n:abs(turns(n)-k)) for k in (1,2))


def gap(z,first,end):
    return db(z[first:end])-db(z[:first])


def check_limits(raw):
    # Sweep each period independently through both shoulders of the gate.
    fixed = bytearray(raw)
    continuous._ease_s_voicing(fixed,0,8160,480)
    for first in (False,True):
        levels = []
        for n in range(143,338):
            x = bytearray(raw)
            continuous._ease_s_voicing(x,0,8160,480,n if first else 245,n+245)
            if n<=144 or n>=336:
                assert x==fixed
            levels.append(db(samples(x[:288])))
        assert max(levels)-min(levels)>1
        assert max(abs(l-r) for l,r in zip(levels,levels[1:])) < .1


def untreated(job,states,start):
    req = plan(job,states,start,start+720)
    caps = dict(req["capabilities"],sVoicingEase=False,sCycleRise=False,sCycleBend=False)
    result = continuous.render(req,caps,continuous.PROFILES["compact-unrounded"])
    return base64.b64decode(result["audio"])


def verify(root):
    rows = []
    for cents in BENDS:
        data = score(cents)
        assert (root/f"{cents}.ostf").read_bytes()==data
        old,new = root/f"{cents}-base",root/f"{cents}-revised"
        assert previous(old,0)[1:]==previous(new,0)[1:]
        ref,x,first = previous(old,1)
        job,y,second = previous(new,1)
        assert {k for k in ref if ref[k]!=job[k]} == {"capabilities","requestId"}
        assert job["capabilities"]["sCycleBend"] and "-scyclebend2/1" in job["capabilities"]["engineId"]
        assert first==second and len(x)==len(y)
        _,start = verify_time(job,json.loads(data),1)
        pos = start-job["pcm"]["startFrame"]
        curve = next(c for c in job["pitchCurves"] if c["targetNoteId"]=="lower.13")
        assert [(p["frame"]-start,p["value"]) for p in curve["points"]] == [(0,cents),(720,0),(8160,0)]
        assert x[:2*(pos+1)]==y[:2*(pos+1)] and x[2*(pos+288):]==y[2*(pos+288):]
        a,b = samples(x)[pos:],samples(y)[pos:]
        n,end = edges(cents)
        raw = untreated(job,second,start)
        expected = bytearray(raw)
        continuous._ease_s_voicing(expected,0,8160,480,n,end)
        assert expected[:864]==y[2*pos:2*(pos+432)]
        assert max(map(abs,b[:432])) <= max(map(abs,samples(raw[:864]))) < 32767
        assert all(l*r>=0 for l,r in zip(a[:288],b[:288]))
        before,after = [gap(z,n,end) for z in (a,b)]
        short = [gap(z,144,288) for z in (a,b)]
        assert 0<after<before and 0<short[1]<short[0]
        rows.append(dict(cents=cents,first=n,second=end-n,before=before,after=after,short=short))
        print(cents,n,end-n,round(before,3),round(after,3),flush=True)
        if cents==0:
            check_limits(raw[:16320])
        if abs(cents)==300:
            full = continuous.render(job,job["capabilities"],continuous.PROFILES["compact-unrounded"])
            assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
            cuts = (start-144,start,start+96,start+n,start+end,start+720,start+960)
            parts = [excerpt(new,1,l,r,command(True))[0] for l,r in zip(cuts,cuts[1:])]
            assert b"".join(parts)==y[2*(pos-144):2*(pos+960)]
    assert max(abs(r["after"]-rows[0]["after"]) for r in rows[1:3])<.01
    (root/"bends.json").write_bytes(encode(rows))
    trials = [(str(c),part) for c in BENDS if abs(c)!=1 for part in ("lower","duet")]
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=41311)
    check_pack(root,trials,reader=listen,frames=41311)
    check_page(root,trials,frames=41311)


def without_curve(root):
    for enabled in (False,True):
        mode = "revised" if enabled else "base"
        prior = root/f"0-{mode}"
        dest = root/f"straight-{mode}"
        reports = run(source(55),dest,command(enabled),strict=True,mix=True,reuse=prior)
        assert [r["mode"] for r in reports]==["reused","partial"]
        assert previous(prior,0)[1:]==previous(dest,0)[1:]
    assert previous(root/"straight-base",1)[1:]==previous(root/"straight-revised",1)[1:]
    def entry(name):
        job,x,_ = previous(root/name,1)
        p = job["phonemes"][26]["startFrame"]-job["pcm"]["startFrame"]
        return db(samples(x)[p:p+144])
    plain = entry("straight-revised")
    before,after = [abs(entry("0-"+mode)-plain) for mode in ("base","revised")]
    print("flat vs absent",before,after,flush=True)
    assert after < .05 < before


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
    without_curve(root)
