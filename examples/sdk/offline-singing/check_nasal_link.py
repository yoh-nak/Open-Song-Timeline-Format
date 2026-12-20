"""Follow the sustained Japanese /a/ into Spanish /mi/ across two singer settings."""
import base64
import json
import hashlib
from pathlib import Path
import secrets
import sys
import wave

from check_s_envelope import (blind, check_pack, check_page, continuous, db, encode, engine,
                              excerpt, page, previous, run, samples, score, verify_time)


PITCHES = (55,54,48,60,65,69,72,67,76)
SINGERS = ("compact-unrounded","extended")


def route(singer):
    cmd = engine(True)
    cmd[cmd.index("--singer")+1] = singer
    return cmd


def render(root):
    root.mkdir(parents=True)
    for midi in PITCHES:
        (root/f"{midi}.ostf").write_bytes(score(midi,40))
    for enabled in (False,True):
        for singer in SINGERS:
            prior = None
            cmd = route(singer)+(["--nasal-link-level"] if enabled else [])
            for midi in PITCHES:
                dest = root/f"{singer}-{midi}-{'revised' if enabled else 'base'}"
                reports = run(score(midi,40),dest,engine(True),routes={"voice.lower":cmd},
                              strict=True,mix=True,reuse=prior)
                modes = [r["mode"] for r in reports]
                assert modes==(["reused","partial"] if prior else ["full","full"])
                print(dest.name,modes,flush=True)
                prior = dest


def listen(folder,part):
    with wave.open(str(folder/("1.wav" if part=="lower" else "mix.wav")),"rb") as stream:
        stream.setpos(154000-25920)
        return samples(stream.readframes(64000))


def measure(raw,p):
    z = samples(raw)
    def level(a,b):
        return db(z[p+a*48:p+b*48])
    return dict(body=level(-60,-30),tail=level(-12,0),nasal=level(0,10),
                opening=level(20,30),following=level(30,60))


def verify(root):
    rows,trials = [],[]
    for singer in SINGERS:
        cmd = route(singer)+["--nasal-link-level"]
        for midi in PITCHES:
            data = score(midi,40)
            assert (root/f"{midi}.ostf").read_bytes()==data
            name = f"{singer}-{midi}"
            old,new = root/f"{name}-base",root/f"{name}-revised"
            assert previous(old,0)[1:]==previous(new,0)[1:]
            ref,x,first = previous(old,1)
            job,y,second = previous(new,1)
            assert job["sourceSha256"]==hashlib.sha256(data).hexdigest()
            assert {k for k in ref if ref[k]!=job[k]}=={"capabilities","requestId"}
            caps = job["capabilities"]
            assert caps["nasalLinkLevel"] and caps["engineId"].endswith("-nasallink/1")
            assert caps["range"]["stateFormat"]==ref["capabilities"]["range"]["stateFormat"]+"+nasal-link/1"
            assert caps["timing"]["lookaheadFrames"]==ref["capabilities"]["timing"]["lookaheadFrames"]+2112
            verify_time(job,json.loads(data),1)
            if singer==SINGERS[1]:
                other = root/f"{SINGERS[0]}-{midi}-revised"
                assert previous(new,0)[1:]==previous(other,0)[1:]
                prior,z,_ = previous(other,1)
                for key in ("notes","units","phonemes","pitchCurves","pcm"):
                    assert job[key]==prior[key]
                assert y!=z
            a,m,i = job["phonemes"][26:29]
            assert [p["symbol"] for p in (a,m,i)]==["a","m","i"]
            edge = m["startFrame"]
            assert edge==a["endFrame"]==second[27]["frame"]==192311
            assert m["endFrame"]==i["startFrame"]==edge+1440
            pos = edge-job["pcm"]["startFrame"]
            assert x[:2*(pos-960)]==y[:2*(pos-960)] and x[2*(pos+768):]==y[2*(pos+768):]
            # This fixture's codec places the byte just before the slide offset.
            # All pre-existing oscillator, filter and breath state must survive.
            for idx,(before,after) in enumerate(zip(first,second,strict=True)):
                assert (before["frame"],before["eventId"])==(after["frame"],after["eventId"])
                raw = base64.b64decode(after["state"])
                assert raw[:116]+raw[117:]==base64.b64decode(before["state"])
                if idx==27:
                    code = raw[116]
                else:
                    assert raw[116]==0
            left,right = measure(x,pos),measure(y,pos)
            assert all(left[k]==right[k] for k in ("body","opening","following"))
            expected = round(255*min(4.,max(0.,left["body"]-left["tail"]-2.25))/4) if midi>60 else 0
            assert code==expected and (x!=y)==bool(code)
            if code:
                assert left["tail"]<right["tail"]<right["body"]
                assert left["nasal"]<right["nasal"]<right["opening"]
                assert max(map(abs,samples(y)[pos-960:pos+768]))<32767
                trials.extend([(name,"lower"),(name,"duet")])
            rows.append(dict(singer=singer,midi=midi,code=code,before=left,after=right))
            print(name,code,round(left["body"]-left["tail"],3),round(right["body"]-right["tail"],3),flush=True)
            if midi==67:
                full = continuous.render(job,caps,continuous.PROFILES[singer])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
                cuts = (edge-1440,edge-480,edge,edge+240,edge+768,edge+1440,edge+2400)
                pieces = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(pieces)==y[2*(pos-1440):2*(pos+2400)]
    (root/"closure.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=64000)
    check_pack(root,trials,reader=listen,frames=64000)
    check_page(root,trials,frames=64000)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
