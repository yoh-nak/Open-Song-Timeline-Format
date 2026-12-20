"""Measure high /i/ into anticipated /n/ across three departure pitches."""
import base64
import hashlib
import json
from pathlib import Path
import secrets
import sys

from check_brief_i_resonance import (SINGERS, blind, check_pack, check_page, command, continuous,
                                     db, encode, engine, excerpt, harmonics, listen, page,
                                     previous, run, samples, score, verify_time)


def phrase(midi,target):
    data = json.loads(score(75,midi))
    data["tracks"][1]["clips"][0]["notes"][15]["pitch"] = target
    return encode(data)


CASES = [(m,t) for m in (77,78,80) for t in (48,m-7,m,m+2)]


def route(singer):
    return command(singer)+["--brief-i-resonance"]


def render(root,enabled):
    for singer in SINGERS:
        prior = None
        cmd = route(singer)+(["--i-nasal-link"] if enabled else [])
        for midi,target in CASES:
            data = phrase(midi,target)
            name = f"{singer}-{midi}-{target}"
            dest = root/f"{name}-{'revised' if enabled else 'base'}"
            if not enabled:
                (root/f"{name}.ostf").write_bytes(data)
            reports = run(data,dest,engine(True),routes={"voice.lower":cmd},
                          strict=True,mix=True,reuse=prior)
            print(dest.name,[r["mode"] for r in reports],flush=True)
            prior = dest


def check_limits():
    import struct
    def code(tail=2000,duration=3600,nasal=1440,f2=2250):
        x = struct.pack("<2400h",*([10000]*1920+[tail]*480))
        return continuous._i_nasal_gain(x,2400,duration,nasal,78,f2)
    assert code()==191
    assert code(0)==code(8000)==code(duration=2400)==code(nasal=768)==code(f2=2430)==0
    assert 0<code(duration=2880)<code()


def check_curve(folder,singer):
    from checkpoint_excerpt import plan
    job,pcm,states = previous(folder,1)
    part = plan(job,states,193751,198791)
    note = part["notes"][14]
    part["pitchCurves"] = part["pitchCurves"]+[dict(id="bend.control",targetNoteId=note["id"],
        unit="cents",interpolation="linear",points=[
            dict(at=note["startTick"],frame=note["startFrame"],value=0),
            dict(at=note["endTick"],frame=note["endFrame"],value=70)])]
    def synth(enabled):
        caps = dict(part["capabilities"],iNasalLink=enabled)
        return continuous.render(dict(part,capabilities=caps),caps,continuous.PROFILES[singer])
    a,b = synth(False),synth(True)
    pos = note["startFrame"]-job["pcm"]["startFrame"]
    assert base64.b64decode(a["audio"])[:4800]!=pcm[2*pos:2*pos+4800]
    assert a["audio"]==b["audio"] and a["checkpoints"]==b["checkpoints"]


def verify(root):
    check_limits()
    rows,trials = [],[]
    for singer in SINGERS:
        cmd = route(singer)+["--i-nasal-link"]
        near = 80 if singer==SINGERS[0] else 78
        for midi,target in CASES:
            data = phrase(midi,target)
            name = f"{singer}-{midi}-{target}"
            assert (root/f"{name}.ostf").read_bytes()==data
            old,new = root/f"{name}-base",root/f"{name}-revised"
            assert previous(old,0)[1:]==previous(new,0)[1:]
            ref,x,first = previous(old,1)
            job,y,second = previous(new,1)
            assert job["sourceSha256"]==hashlib.sha256(data).hexdigest()
            assert {k for k in ref if ref[k]!=job[k]}=={"capabilities","requestId"}
            caps = job["capabilities"]
            assert caps["iNasalLink"] and caps["engineId"].endswith("-inasallink/1")
            for key in ("range","timing"):
                assert caps[key]==ref["capabilities"][key]
            verify_time(job,json.loads(data),1)
            if singer==SINGERS[1]:
                other = root/f"{SINGERS[0]}-{midi}-{target}-revised"
                assert previous(new,0)[1:]==previous(other,0)[1:]
                prior,z,_ = previous(other,1)
                for key in ("notes","units","phonemes","pitchCurves","pcm"):
                    assert job[key]==prior[key]
                assert y!=z
            n,i,next_n,o = job["phonemes"][27:31]
            assert [p["symbol"] for p in (n,i,next_n,o)]==["n","i","n","o"]
            edge = i["startFrame"]
            end = edge+3600
            assert edge==193751==n["endFrame"]==second[28]["frame"]
            assert end==i["endFrame"]==next_n["startFrame"]==second[29]["frame"]
            assert end+1440==next_n["endFrame"]==o["startFrame"]
            pos = end-job["pcm"]["startFrame"]
            assert x[:2*(pos-960)]==y[:2*(pos-960)] and x[2*(pos+1440):]==y[2*(pos+1440):]
            assert (x!=y)==(midi==near)
            for idx,(a,b) in enumerate(zip(first,second,strict=True)):
                if idx!=29:
                    assert a==b
                else:
                    assert (a["eventId"],a["frame"])==(b["eventId"],b["frame"])
                    u,v = [base64.b64decode(q["state"]) for q in (a,b)]
                    # One nasal-link byte before the slide offset in this fixture.
                    assert u[:116]+u[117:]==v[:116]+v[117:] and u[116]==0
                    code = v[116]
                    assert (code>0)==(midi==near) and code<=191
            body = db(samples(x)[pos-2400:pos-1440])
            before,after = [harmonics(z,pos-480,midi) for z in (x,y)]
            nasal = [db(samples(z)[pos:pos+480]) for z in (x,y)]
            if x!=y:
                assert before[0]<after[0]<body-4 and before[3]<after[3]
                assert nasal[0]<nasal[1]<body
                assert max(map(abs,samples(y)[pos-960:pos+1440]))<24000
                assert abs(after[0]-nasal[1])<2
                trials.extend([(name,"lower"),(name,"duet")])
            rows.append(dict(singer=singer,midi=midi,target=target,body=body,code=code,
                             before=before,after=after,nasal=nasal,changed=x!=y))
            print(name,code,round(body-before[0],2),round(body-after[0],2),flush=True)
            if midi==near and target==midi:
                check_curve(old,singer)
            if midi==near and target in (midi-7,midi):
                full = continuous.render(job,caps,continuous.PROFILES[singer])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
                cuts = (end-1440,end-960,end-288,end,end+240,end+768,end+1440,end+1920)
                pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces)==y[2*(pos-1440):2*(pos+1920)]
    (root/"link.json").write_bytes(encode(rows))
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
