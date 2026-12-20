"""Measure the first six harmonics at high /i/ onset and sustain."""
import base64
import cmath
import hashlib
import json
import math
from pathlib import Path
import secrets
import sys

from check_upper_nasal import (SINGERS, blind, check_pack, check_page, continuous, db, encode,
                               engine, excerpt, listen, page, phrase, previous, route, run,
                               samples, verify_time)


def harmonics(raw,pos,midi):
    z = samples(raw)[pos:pos+480]
    freq = 440*2**((midi-69)/12)
    w = [.5-.5*math.cos(i*math.tau/479) for i in range(480)]
    def amplitude(h):
        v = sum(a*b*cmath.exp(-1j*math.tau*freq*h*i/48000) for i,(a,b) in enumerate(zip(z,w)))
        return 20*math.log10(max(1e-10,2*abs(v)/(32768*sum(w))))
    return [db(z)]+[amplitude(h) for h in range(1,7)]


CASES = [(p,a,76) for p in ("m","n") for a in (76,77,78,80,64)]


def render(root,enabled):
    for singer in SINGERS:
        prior = None
        cmd = route(singer)+["--nasal-link-level","--upper-nasal-link","--nasal-release"]+(["--i-resonance"] if enabled else [])
        for phone,arrival,midi in CASES:
            data = phrase(phone,arrival,midi)
            name = f"{singer}-{phone}-{midi}-{arrival}"
            dest = root/f"{name}-{'revised' if enabled else 'base'}"
            if not enabled:
                (root/f"{name}.ostf").write_bytes(data)
            reports = run(data,dest,engine(True),routes={"voice.lower":cmd},
                          strict=True,mix=True,reuse=prior)
            print(dest.name,[r["mode"] for r in reports],flush=True)
            prior = dest


def check_period(raw,pos,midi):
    """Local lag around the score period, not a blind pitch tracker."""
    hz = 440*2**((midi-69)/12)
    z = samples(raw)[pos:pos+1440]
    def rho(lag):
        a,b = z[480:1248],z[480+lag:1248+lag]
        return sum(x*y for x,y in zip(a,b))/math.sqrt(sum(x*x for x in a)*sum(x*x for x in b))
    k = round(48000/hz)
    best = max(range(k-4,k+5),key=rho)
    a,b,c = [rho(best+i) for i in (-1,0,1)]
    offset = .5*(a-c)/(a-2*b+c)
    cents = 1200*math.log2(48000/(best+offset)/hz)
    assert b>.99 and abs(cents)<1


def check_bend(folder,singer):
    from checkpoint_excerpt import plan
    j,x,s = previous(folder,1)
    job = plan(j,s,193751,199511)
    note = next(n for n in job["notes"] if n["id"]=="lower.14")
    a,b = note["startTick"],note["endTick"]
    lo,hi = note["startFrame"],note["endFrame"]
    job["pitchCurves"].append(dict(id="probe.i",targetNoteId=note["id"],unit="cents",
        interpolation="linear",points=[dict(at=a,frame=lo,value=0),
        dict(at=(a+b)//2,frame=(lo+hi)//2,value=60),dict(at=b,frame=hi,value=0)]))
    caps = job["capabilities"]
    def synth(c):
        return continuous.render(dict(job,capabilities=c),c,continuous.PROFILES[singer])
    bent = synth(caps)
    assert bent["audio"]==synth(dict(caps,iResonance=False))["audio"]
    pos = lo-j["pcm"]["startFrame"]
    assert base64.b64decode(bent["audio"])[:11520]!=x[2*pos:2*pos+11520]


def verify(root):
    rows,trials = [],[]
    for singer in SINGERS:
        cmd = route(singer)+["--nasal-link-level","--upper-nasal-link","--nasal-release","--i-resonance"]
        for phone,arrival,midi in CASES:
            data = phrase(phone,arrival,midi)
            name = f"{singer}-{phone}-{midi}-{arrival}"
            assert (root/f"{name}.ostf").read_bytes()==data
            old,new = root/f"{name}-base",root/f"{name}-revised"
            assert previous(old,0)[1:]==previous(new,0)[1:]
            ref,x,first = previous(old,1)
            job,y,second = previous(new,1)
            assert job["sourceSha256"]==hashlib.sha256(data).hexdigest()
            assert {k for k in ref if ref[k]!=job[k]}=={"capabilities","requestId"}
            caps = job["capabilities"]
            assert caps["iResonance"] and caps["engineId"].endswith("-iresonance/1")
            for key in ("range","timing"):
                assert caps[key]==ref["capabilities"][key]
            verify_time(job,json.loads(data),1)
            if singer==SINGERS[1]:
                other = root/f"{SINGERS[0]}-{phone}-{midi}-{arrival}-revised"
                assert previous(new,0)[1:]==previous(other,0)[1:]
                prior,z,_ = previous(other,1)
                for key in ("notes","units","phonemes","pitchCurves","pcm"):
                    assert job[key]==prior[key]
                assert y!=z
            a,m,i = job["phonemes"][26:29]
            assert [p["symbol"] for p in (a,m,i)]==["a",phone,"i"]
            edge = m["startFrame"]
            assert edge==a["endFrame"]==second[27]["frame"]==192311
            assert m["endFrame"]==i["startFrame"]==edge+1440
            edge = i["startFrame"]
            pos = edge-job["pcm"]["startFrame"]
            assert edge==193751 and i["endFrame"]==edge+5760
            assert first==second and x[:2*pos]==y[:2*pos] and x[2*(pos+1440):]==y[2*(pos+1440):]
            expected = (76,77,78) if singer==SINGERS[0] else (76,77,80)
            assert (x!=y)==(arrival in expected)
            before,after = [harmonics(z,pos,arrival) for z in (x,y)]
            body = harmonics(x,pos+2400,arrival)
            if x!=y:
                check_period(y,pos,arrival)
                assert before[0]<after[0]<body[0]
                assert before[1]+6<after[1]<body[1]
                assert abs(before[3]-after[3])<.6
                z = samples(y)[pos:pos+1440]
                assert max(map(abs,z))<24000
                assert max(db(z[t:t+240]) for t in range(0,1440,240))<body[0]+.75
                trials.extend([(name,"lower"),(name,"duet")])
            rows.append(dict(singer=singer,phone=phone,arrival=arrival,before=before,after=after,
                             body=body,changed=x!=y))
            print(name,round(after[0]-before[0],2),round(after[1]-before[1],2),flush=True)
            if arrival==77:
                if phone=="m":
                    check_bend(new,singer)
                full = continuous.render(job,caps,continuous.PROFILES[singer])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
                cuts = (edge-1440,edge,edge+192,edge+480,edge+720,edge+1104,edge+1440,edge+2400)
                pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces)==y[2*(pos-1440):2*(pos+2400)]
    (root/"harmonics.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=64000)
    check_pack(root,trials,reader=listen,frames=64000)
    check_page(root,trials,frames=64000)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root,False)
    render(root,True)
    verify(root)
