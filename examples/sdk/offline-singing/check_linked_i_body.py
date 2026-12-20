"""Follow the full duet through rests and the Japanese /ɯ/ to Spanish /i/ link."""
import base64
import hashlib
import json
from pathlib import Path
import secrets
import sys
import wave

from check_nasal_link import score
from check_nasal_period import db, samples
from check_nasal_phase_lead import (SINGERS, blind, check_pack, check_page, continuous, encode,
                                    engine, excerpt, page, previous, route, run, verify_time)


PITCHES = (65,67,69,70,72,74,76)


def phrase(midi):
    data = json.loads(score(67,40))
    data["tracks"][1]["clips"][0]["notes"][12]["pitch"] = midi
    return encode(data)


def command(singer):
    return route(singer)+["--i-nasal-link","--nasal-period","--wide-nasal-period","--nasal-phase-lead"]


def render(root,enabled):
    for singer in SINGERS:
        prior = None
        cmd = command(singer)+(["--linked-i-body"] if enabled else [])
        for midi in PITCHES:
            data = phrase(midi)
            name = f"{singer}-{midi}"
            dest = root/f"{name}-{'revised' if enabled else 'base'}"
            if not enabled:
                (root/f"{name}.ostf").write_bytes(data)
            reports = run(data,dest,engine(True),routes={"voice.lower":cmd},
                          strict=True,mix=True,reuse=prior)
            print(dest.name,[r["mode"] for r in reports],flush=True)
            prior = dest


def listen(folder,part):
    with wave.open(str(folder/("1.wav" if part=="lower" else "mix.wav")),"rb") as stream:
        assert stream.getparams()[:4]==(1,2,48000,278711)
        return samples(stream.readframes(278711))


def gaps(job,raw):
    origin = job["pcm"]["startFrame"]
    spans = []
    for left,right in zip(job["phonemes"],job["phonemes"][1:]):
        a,b = left["endFrame"],right["startFrame"]
        if a<b:
            assert not any(raw[2*(a-origin):2*(b-origin)])
            spans.append(b-a)
    return spans


def limits():
    import struct
    for ms,v in ((90,2500),(260,2500),(120,0),(120,12000)):
        x = struct.pack(f"<{ms*48}h",*([v]*(ms*48)))
        y = bytearray(x)
        continuous._balance_linked_i(y,0,ms*48,184)
        assert y==x
    assert continuous._linked_i_reference(bytes(5760),2880,2880)==3
    assert continuous._linked_i_reference(b"",0,2400)==3


def verify(root):
    limits()
    rows,trials = [],[]
    for singer in SINGERS:
        cmd = command(singer)+["--linked-i-body"]
        for midi in PITCHES:
            name = f"{singer}-{midi}"
            old,new = root/f"{name}-base",root/f"{name}-revised"
            data = phrase(midi)
            assert (root/f"{name}.ostf").read_bytes()==data
            lead,main,states = previous(new,0)
            assert previous(old,0)[1:]==(main,states)
            ref,x,first = previous(old,1)
            job,y,second = previous(new,1)
            assert job["sourceSha256"]==hashlib.sha256(data).hexdigest()
            assert {k for k in ref if ref[k]!=job[k]}=={"capabilities","requestId"}
            caps = job["capabilities"]
            assert caps["linkedIBody"] and caps["engineId"].endswith("-linkedibody/1")
            assert caps["range"]["stateFormat"]==ref["capabilities"]["range"]["stateFormat"].replace(
                "+nasal-core/3","+nasal-core/4")
            assert caps["timing"]==ref["capabilities"]["timing"]
            assert lead["pcm"]==job["pcm"] and len(job["tempos"])==6
            verify_time(lead,json.loads(data),0)
            verify_time(job,json.loads(data),1)
            assert gaps(lead,main)==[5760,4800,7440,150,100,300,150]
            assert gaps(job,y)==[5760,4800,150,100,300,150]
            u,i,hiss = job["phonemes"][23:26]
            assert [v["symbol"] for v in (u,i,hiss)]==["ɯ","i","s"]
            edge = u["endFrame"]
            assert edge==i["startFrame"]==177911 and i["endFrame"]==hiss["startFrame"]==183551
            pos = edge-job["pcm"]["startFrame"]
            assert x[:2*pos]==y[:2*pos] and x[2*(pos+5160):]==y[2*(pos+5160):]
            def level(raw,l,r):
                return db(samples(raw)[pos+48*l:pos+48*r])
            prior = level(x,-60,-20)
            off,on = [level(z,15,75) for z in (x,y)]
            code = 4+round(10*(30+prior)) if midi>65 else 0
            for idx,(a,b) in enumerate(zip(first,second,strict=True)):
                if idx==24 and midi>65:
                    assert a["eventId"]==b["eventId"] and a["frame"]==b["frame"]==edge
                    v = bytearray(base64.b64decode(a["state"]))
                    # Fixture-specific location of the nasal-core marker.
                    assert v[102]==3
                    v[102] = code
                    assert bytes(v)==base64.b64decode(b["state"])
                else:
                    assert a==b
            lift = max(0.,min(3.5,(code-4)/10-30-off-2.5))
            assert (x!=y)==(lift>0) and abs(on-off-lift)<.01
            if lift:
                assert off<on<prior and max(map(abs,samples(y)[pos:pos+5160]))<24000
                trials.extend([(name,"lower"),(name,"duet")])
            rows.append(dict(singer=singer,midi=midi,prior=prior,off=off,on=on,
                             lowerDb=db(samples(y)),duetDb=db(listen(new,"duet"))))
            print(name,round(prior-off,2),round(prior-on,2),flush=True)
            if midi==72:
                full = continuous.render(job,caps,continuous.PROFILES[singer])
                assert base64.b64decode(full["audio"])==y and full["checkpoints"]==second
                cuts = (edge-960,edge,edge+720,edge+3600,edge+5160,edge+5640,edge+6240)
                parts = [excerpt(new,1,l,r,cmd)[0] for l,r in zip(cuts,cuts[1:])]
                assert b"".join(parts)==y[2*(pos-960):2*(pos+6240)]
                try:
                    excerpt(new,1,edge,edge+480,command(singer))
                except ValueError as exc:
                    assert "capabilities changed" in str(exc)
                else:
                    raise AssertionError("incompatible checkpoint reused")
                # Probe a rising interval after a real 155 ms lead rest.
                part = dict(lead,phonemes=lead["phonemes"][23:26],pitchCurves=[])
                part["pcm"] = dict(lead["pcm"],startFrame=158344,frameCount=186551-158344)
                assert "resume" not in part and part["phonemes"][1]["startFrame"]==179351
                part["notes"] = [dict(n,midi=65) if n["id"]=="lead.11" else n for n in part["notes"]]
                def synth(c):
                    return continuous.render(dict(part,capabilities=c),c,continuous.PROFILES[singer])
                a,b = synth(ref["capabilities"]),synth(caps)
                assert a["audio"]==b["audio"] and a["checkpoints"]==b["checkpoints"]
    (root/"balance.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=trials,reader=listen)
    page(root,trials,frames=278711)
    check_pack(root,trials,reader=listen,frames=278711)
    check_page(root,trials,frames=278711)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    render(root,False)
    render(root,True)
    verify(root)
