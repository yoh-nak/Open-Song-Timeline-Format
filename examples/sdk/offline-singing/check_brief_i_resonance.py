"""Test /ni/ followed by /no/ with a changing vowel duration and a fixed nasal lead."""
import base64
import hashlib
import json
from pathlib import Path
import secrets
import sys

from check_i_resonance import (SINGERS, blind, check_pack, check_page, continuous, db, encode,
                               engine, excerpt, harmonics, listen, page, phrase, previous, route,
                               run, samples, verify_time)


def score(ms,midi):
    data = json.loads(phrase("n",midi))
    clip = data["tracks"][1]["clips"][0]
    events = clip["vocalPerformances"][0]["phonemeEvents"]
    delta = 384-ms*16//5
    assert delta*5==(120-ms)*16
    clip["notes"][14]["duration"] -= delta
    events[28]["duration"] -= delta
    events[29]["start"] -= delta
    for item in (clip["notes"][15],events[30]):
        item["start"] -= delta
        item["duration"] += delta
    return encode(data)


CASES = [(ms,77) for ms in (30,45,60,75,90,105,120)] + [(75,78),(75,80)]


def command(singer):
    return route(singer)+["--nasal-link-level","--upper-nasal-link","--nasal-release","--i-resonance"]


def render(root,enabled):
    for singer in SINGERS:
        prior = None
        cmd = command(singer)+(["--brief-i-resonance"] if enabled else [])
        for ms,midi in CASES:
            data = score(ms,midi)
            name = f"{singer}-{ms}-{midi}"
            dest = root/f"{name}-{'revised' if enabled else 'base'}"
            if not enabled:
                (root/f"{name}.ostf").write_bytes(data)
            reports = run(data,dest,engine(True),routes={"voice.lower":cmd},
                          strict=True,mix=True,reuse=prior)
            print(dest.name,[r["mode"] for r in reports],flush=True)
            prior = dest


def check_long(folder,singer):
    # Resume directly on the vowel. Exercise the overlap with --front-i.
    from checkpoint_excerpt import plan
    job,_,states = previous(folder,1)
    for pitch in (74,75,76):
        part = plan(job,states,193751,199511)
        part["notes"] = [dict(n,midi=pitch) if n["id"]=="lower.14" else n for n in part["notes"]]
        def synth(enabled):
            caps = dict(part["capabilities"],briefIResonance=enabled)
            return continuous.render(dict(part,capabilities=caps),caps,continuous.PROFILES[singer])
        a,b = synth(False),synth(True)
        assert a["audio"]==b["audio"] and a["checkpoints"]==b["checkpoints"]


def verify(root):
    rows,trials = [],[]
    for singer in SINGERS:
        cmd = command(singer)+["--brief-i-resonance"]
        for ms,midi in CASES:
            data = score(ms,midi)
            name = f"{singer}-{ms}-{midi}"
            assert (root/f"{name}.ostf").read_bytes()==data
            old,new = root/f"{name}-base",root/f"{name}-revised"
            assert previous(old,0)[1:]==previous(new,0)[1:]
            ref,x,first = previous(old,1)
            job,y,second = previous(new,1)
            assert job["sourceSha256"]==hashlib.sha256(data).hexdigest()
            assert {k for k in ref if ref[k]!=job[k]}=={"capabilities","requestId"}
            caps = job["capabilities"]
            assert caps["briefIResonance"] and caps["engineId"].endswith("-briefiresonance/1")
            for key in ("range","timing"):
                assert caps[key]==ref["capabilities"][key]
            verify_time(job,json.loads(data),1)
            if singer==SINGERS[1]:
                other = root/f"{SINGERS[0]}-{ms}-{midi}-revised"
                assert previous(new,0)[1:]==previous(other,0)[1:]
                prior,z,_ = previous(other,1)
                for key in ("notes","units","phonemes","pitchCurves","pcm"):
                    assert job[key]==prior[key]
                assert y!=z
            n,i,next_n,o = job["phonemes"][27:31]
            assert [p["symbol"] for p in (n,i,next_n,o)]==["n","i","n","o"]
            edge = i["startFrame"]
            end = edge+ms*48
            assert edge==193751==n["endFrame"]==second[28]["frame"]
            assert end==i["endFrame"]==next_n["startFrame"]==second[29]["frame"]
            assert end+1440==next_n["endFrame"]==o["startFrame"]
            pos = edge-job["pcm"]["startFrame"]
            span = min(1440,round(ms*48*.30))
            assert first==second and x[:2*pos]==y[:2*pos] and x[2*(pos+span):]==y[2*(pos+span):]
            near = 80 if singer==SINGERS[0] else 78
            assert (x!=y)==(ms not in (30,120) and midi!=near)
            before,after = [harmonics(z,pos,midi) for z in (x,y)]
            body = harmonics(x,pos+ms*24-240,midi)
            tail = harmonics(x,pos+ms*48-480,midi)
            nasal = db(samples(x)[pos+ms*48:pos+ms*48+480])
            if x!=y:
                assert before[0]<after[0]<body[0] and before[1]<after[1]<body[1]
                assert abs(before[3]-after[3])<.6 and max(map(abs,samples(y)[pos:pos+span]))<24000
                trials.extend([(name,"lower"),(name,"duet")])
            rows.append(dict(singer=singer,ms=ms,midi=midi,before=before,after=after,
                             body=body,tail=tail,nasal=nasal,changed=x!=y))
            print(name,round(before[1],2),round(after[1],2),flush=True)
            if ms==120:
                check_long(new,singer)
            if ms==75 and midi==80:
                full = continuous.render(job,caps,continuous.PROFILES[singer])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
            if ms in (45,75) and midi==77:
                cuts = (edge-480,edge,edge+240,edge+533,edge+span,end,end+480)
                pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces)==y[2*(pos-480):2*(pos+ms*48+480)]
        series = [r for r in rows if r["singer"]==singer and r["midi"]==77 and r["ms"]>=45]
        def spread(field):
            values = [r[field][1] for r in series]
            return max(values)-min(values)
        assert spread("before")>7 and spread("after")<.25
    (root/"duration.json").write_bytes(encode(rows))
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
