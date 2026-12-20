"""Check a one-tick /s/ edit across neighboring notes in a bilingual duet."""
import base64
import json
from pathlib import Path
import secrets
import sys

from check_friction_length import (blind, check_pack, check_page, command, continuous, db,
                                   encode, excerpt, listen, page, phrase, plan, previous,
                                   run, samples, verify_time)


def score(midi,ticks):
    data = json.loads(phrase("s",ticks))
    data["tracks"][1]["clips"][0]["notes"][13]["pitch"] = midi
    return encode(data)


PITCHES = (55,54,53,56,57)


def engine(enabled):
    return command(True)+(["--s-entry-envelope"] if enabled else [])


def render(root):
    root.mkdir(parents=True)
    for enabled in (False,True):
        prior = None
        for ticks in (40,41):
            for midi in PITCHES:
                name = f"{ticks}-{midi}"
                data = score(midi,ticks)
                if not enabled:
                    (root/f"{name}.ostf").write_bytes(data)
                dest = root/f"{name}-{'revised' if enabled else 'base'}"
                reports = run(data,dest,engine(enabled),strict=True,mix=True,reuse=prior)
                modes = [r["mode"] for r in reports]
                assert modes == (["full","full"] if midi==55 else ["reused","partial"])
                print(dest.name,modes,flush=True)
                prior = dest


def metrics(raw,pos):
    x = samples(raw)[pos:]
    return {str(ms):db(x[:48*ms]) for ms in (3,10,15,20)} | {"body":db(x[1200:2160])}


def spread(rows,key,mode):
    return [abs(rows[f"40-{m}"][mode][key]-rows[f"41-{m}"][mode][key]) for m in PITCHES]


def controls(x):
    # Guard the measured floor and the zero-weight ends of every gate.
    for length,friction,period in ((2160,600,245),(8160,480,245),(8160,1152,245),
                                   (8160,600,144),(8160,600,384)):
        copy = bytearray(x)
        continuous._steady_s_entry(copy,0,length,friction,period)
        assert copy==x
    silent = bytearray(4320)
    continuous._steady_s_entry(silent,0,8160,600,245)
    assert not any(silent)


def verify(root):
    rows = {}
    for ticks in (40,41):
        for midi in PITCHES:
            name = f"{ticks}-{midi}"
            data = score(midi,ticks)
            assert (root/f"{name}.ostf").read_bytes()==data
            old,new = root/f"{name}-base",root/f"{name}-revised"
            assert previous(old,0)[1:]==previous(new,0)[1:]
            ref,x,first = previous(old,1)
            job,y,second = previous(new,1)
            assert {k for k in ref if ref[k]!=job[k]}=={"capabilities","requestId"}
            caps = job["capabilities"]
            assert caps["sEntryEnvelope"] and "-sentryenvelope/1" in caps["engineId"]
            assert caps["timing"]["lookaheadFrames"] == ref["capabilities"]["timing"]["lookaheadFrames"]+2160
            assert caps["vowelLookaheadFrames"]==ref["capabilities"]["vowelLookaheadFrames"]
            assert first==second and len(x)==len(y)
            left,start = verify_time(job,json.loads(data),1)
            assert start-left==ticks*15 and job["notes"][13]["midi"]==midi
            pos = start-job["pcm"]["startFrame"]
            assert x[:2*(pos+1)]==y[:2*(pos+1)] and x[2*(pos+1151):]==y[2*(pos+1151):]
            a,b = samples(x)[pos:pos+2160],samples(y)[pos:pos+2160]
            assert max(map(abs,b))<=max(map(abs,a))<32767
            assert all(l*r>=0 for l,r in zip(a,b))
            before,after = metrics(x,pos),metrics(y,pos)
            assert before["body"]==after["body"]
            assert after["3"]<after["10"]<after["20"]<after["body"]
            rows[name] = dict(before=before,after=after)
            print(name,round(after["3"],3),round(after["20"],3),flush=True)
            if midi==55:
                controls(x[2*pos:2*(pos+2160)])
                cuts = (left,start,start+144,start+480,start+960,start+1152,start+2160)
                parts = [excerpt(new,1,l,r,engine(True))[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(parts)==y[2*(pos-ticks*15):2*(pos+2160)]
            if (ticks,midi) in ((40,53),(41,57)):
                full = continuous.render(job,caps,continuous.PROFILES["compact-unrounded"])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
    for key in ("3","10","15","20"):
        before,after = [spread(rows,key,mode) for mode in ("before","after")]
        assert max(after)<max(before) and sum(after)<sum(before)
        if key in ("3","20"):
            assert all(b<a for a,b in zip(before,after))
        print(key,max(before),max(after),flush=True)
    (root/"envelope.json").write_bytes(encode(rows))
    trials = [(name,part) for name in rows for part in ("lower","duet")]
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=41311)
    check_pack(root,trials,reader=listen,frames=41311)
    check_page(root,trials,frames=41311)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
