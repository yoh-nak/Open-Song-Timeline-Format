"""Compare the decay inside a nasal across unison, small rises and controls."""
import base64
import hashlib
import json
from pathlib import Path
import secrets
import sys

from check_upper_nasal import (SINGERS, blind, check_pack, check_page, continuous, db, encode,
                               engine, excerpt, listen, page, phrase, previous, route, run,
                               samples, verify_time)


CASES = [(p,a,76) for p in ("m","n") for a in (76,77,78,80,64)]


def render(root,enabled):
    for singer in SINGERS:
        prior = None
        cmd = route(singer)+["--nasal-link-level","--upper-nasal-link"]+(["--nasal-release"] if enabled else [])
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


def check_limits():
    import struct
    for frames,code,tail in ((960,255,1000),(1440,0,1000),(1440,255,0),(1440,255,9500)):
        x = struct.pack(f"<{frames}h",*([10000]*288+[tail]*(frames-288)))
        y = bytearray(x)
        continuous._nasal_release(y,0,frames,code)
        assert x==y
    x = [25000]*288+[5000]*1152
    x[725:727] = [32766,-32768]
    y = bytearray(struct.pack("<1440h",*x))
    continuous._nasal_release(y,0,1440,255)
    z = samples(y)
    assert z[725:727]==(32767,-32768) and z[640]>5000
    assert z[:192]==tuple(x[:192]) and z[-1]==5000


def levels(raw,pos):
    z = samples(raw)[pos:pos+1440]
    return dict(attack=db(z[:288]),middle=db(z[576:864]),end=db(z[-288:]))


def verify(root):
    check_limits()
    rows,trials = [],[]
    for singer in SINGERS:
        cmd = route(singer)+["--nasal-link-level","--upper-nasal-link","--nasal-release"]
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
            assert caps["nasalRelease"] and caps["engineId"].endswith("-nasalrelease/1")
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
            pos = edge-job["pcm"]["startFrame"]
            assert first==second
            assert x[:2*(pos+192)]==y[:2*(pos+192)] and x[2*(pos+1439):]==y[2*(pos+1439):]
            left,right = levels(x,pos),levels(y,pos)
            before = left["attack"]-left["middle"]
            after = right["attack"]-right["middle"]
            assert (x!=y)==(arrival!=80 and before>1.)
            if x!=y:
                assert 0<after<before and 0<right["middle"]-left["middle"]<=3.001
                u,v = [samples(blob)[pos:pos+1440] for blob in (x,y)]
                assert max(map(abs,v))<32767
                assert all((a>0)==(b>0) and (a<0)==(b<0) for a,b in zip(u,v))
                trials.extend([(name,"lower"),(name,"duet")])
            rows.append(dict(singer=singer,midi=midi,phone=phone,arrival=arrival,
                             before=left,after=right,changed=x!=y))
            print(name,round(before,3),round(after,3),flush=True)
            if arrival==77:
                full = continuous.render(job,caps,continuous.PROFILES[singer])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
                cuts = (edge-1440,edge,edge+192,edge+720,edge+768,edge+1104,edge+1440,edge+2400)
                pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces)==y[2*(pos-1440):2*(pos+2400)]
    (root/"release.json").write_bytes(encode(rows))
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
