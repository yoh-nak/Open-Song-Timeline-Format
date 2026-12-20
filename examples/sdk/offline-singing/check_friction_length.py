"""Contrast Japanese /sa/, /ha/ and /za/ after an /i/ in a bilingual duet."""
import base64
import json
from pathlib import Path
import secrets
import sys
import struct

from checkpoint_excerpt import plan

from check_s_turn import (bent, blind, check_pack, check_page, command, continuous, db,
                          encode, excerpt, listen, page, previous, run, samples, shape, verify_time)


def phrase(symbol,ticks):
    data = json.loads(bent(shape(-300,15)))
    text = {"s":"さ","h":"は","z":"ざ"}[symbol]
    unit = data["lyrics"]["units"][13]
    unit.update(text=text,pronunciation=symbol+"a")
    unit["phonetics"][0].update(language="ja",symbols=[symbol,"a"])
    line = data["lyrics"]["phrases"][0]
    line["text"] = line["text"].replace("Sami",text+"mi")
    for track in data["tracks"]:
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        i,c,a = events[24:27]
        i["duration"] = a["start"]-ticks-i["start"]
        c.update(symbol=symbol,start=a["start"]-ticks,duration=ticks)
    return encode(data)


CASES = (("s",38),("s",39),("s",40),("s",37),("s",32),("s",96),
         ("h",96),("z",96),("z",39),("h",39))


def render(root,prior_engine=None):
    root.mkdir(parents=True)
    for symbol,ticks in CASES:
        (root/f"{symbol}{ticks}.ostf").write_bytes(phrase(symbol,ticks))
    for mode in (("base","revised") if prior_engine else ("revised",)):
        cmd = command(True)
        if mode=="base":
            cmd[1] = str(prior_engine)
        prior = None
        for symbol,ticks in CASES:
            name = f"{symbol}{ticks}"
            dest = root/f"{name}-{mode}"
            reports = run((root/f"{name}.ostf").read_bytes(),dest,cmd,strict=True,mix=True,reuse=prior)
            print(dest.name,[r["mode"] for r in reports],flush=True)
            prior = dest


def fixed_phase(folder):
    # Private DSP probe. Hold oscillator, noise and filters fixed, changing
    # only the saved /s/ length. Never reuse a synthetic state in a score.
    job,_,states = previous(folder,1)
    start = states[26]["frame"]
    req = plan(job,states,start,start+960)
    req["phonemes"] = req["phonemes"][:1]
    req["pcm"]["frameCount"] = req["phonemes"][0]["endFrame"]-start
    packed = bytearray(base64.b64decode(req["resume"]["state"]))
    offset = continuous.STATE.size
    assert struct.unpack_from("<I",packed,offset)[0]==570
    levels = []
    for frames in range(573,580):
        struct.pack_into("<I",packed,offset,frames)
        req["resume"] = dict(req["resume"],state=base64.b64encode(packed).decode())
        response = continuous.render(req,req["capabilities"],continuous.PROFILES["compact-unrounded"])
        x = samples(base64.b64decode(response["audio"]))
        levels.append([db(x[:n]) for n in (144,240,480,960)])
    assert max(abs(a-b) for left,right in zip(levels,levels[1:]) for a,b in zip(left,right))<.05
    return levels


def verify(root,compare):
    rows = {}
    for symbol,ticks in CASES:
        name = f"{symbol}{ticks}"
        data = phrase(symbol,ticks)
        assert (root/f"{name}.ostf").read_bytes()==data
        old,new = root/f"{name}-base",root/f"{name}-revised"
        for voice in (0,1):
            job,y,states = previous(new,voice)
            assert job["capabilities"]["sCycleBend"] and "-scyclebend3/1" in job["capabilities"]["engineId"]
            left,right = job["phonemes"][25:27]
            assert [left["symbol"],right["symbol"]]==[symbol,"a"] and not job["unsupported"]
            unit = next(u for u in job["units"] if u["id"]==left["unit_id"])
            ipa = unit["phonetics"][0]
            assert ipa["language"]=="ja" and ipa["symbols"]==[symbol,"a"]
            assert unit["pronunciation"]==symbol+"a"
            # Every event, note and pitch point has an independent absolute clock.
            verify_time(job,json.loads(data),voice,symbol)
            start,edge = left["startFrame"],right["startFrame"]
            assert edge-start==ticks*15 and left["endFrame"]==edge
            assert edge==job["notes"][13]["startFrame"]==states[26]["frame"]
            pos = edge-job["pcm"]["startFrame"]
            revised = samples(y)
            row = dict(frames=edge-start,head=db(revised[pos:pos+144]),
                       attack=db(revised[pos:pos+480]),consonant=db(revised[pos-144:pos]))
            if compare:
                ref,x,prior = previous(old,voice)
                assert "-scyclebend2/1" in ref["capabilities"]["engineId"]
                assert {k for k in ref if ref[k]!=job[k]}=={"capabilities","requestId"}
                assert states==prior and len(x)==len(y)
                assert x[:2*(pos+1)]==y[:2*(pos+1)] and x[2*(pos+960):]==y[2*(pos+960):]
                active = voice==1 and symbol=="s" and 37<=ticks<=40
                assert (x!=y)==active
                before = samples(x)
                row.update(oldHead=db(before[pos:pos+144]),oldAttack=db(before[pos:pos+480]))
                assert max(map(abs,revised[pos:pos+960]))<32767
                assert all(a*b>=0 for a,b in zip(before[pos:pos+960],revised[pos:pos+960]))
            if voice:
                rows[name] = row
                print(name,row,flush=True)
                if name in ("s38","s39","h39","z96"):
                    cuts = (start,edge,edge+144,edge+960)
                    parts = [excerpt(new,voice,l,r,command(True))[0] for l,r in zip(cuts,cuts[1:])]
                    assert b"".join(parts)==y[2*(pos-ticks*15):2*(pos+960)]
                if name in ("h39","z96"):
                    full = continuous.render(job,job["capabilities"],continuous.PROFILES["compact-unrounded"])
                    assert base64.b64decode(full["audio"])==y and full["checkpoints"]==states
    a,b = rows["s38"],rows["s39"]
    assert abs(a["head"]-b["head"])<1.8 and abs(a["attack"]-b["attack"])<.7
    probe = fixed_phase(root/"s38-revised")
    (root/"lengths.json").write_bytes(encode(dict(scores=rows,synthetic=probe)))
    if compare:
        assert abs(a["oldHead"]-b["oldHead"])>5 and abs(a["oldAttack"]-b["oldAttack"])>3.5
        pairs = [(f"s{n}",part) for n in range(37,41) for part in ("lower","duet")]
        blind(root,secrets.randbits(63),cases=pairs,reader=listen)
        page(root,pairs,frames=41311)
        check_pack(root,pairs,reader=listen,frames=41311)
        check_page(root,pairs,frames=41311)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    prior = Path(sys.argv[2]).resolve(strict=True) if len(sys.argv)>2 else None
    render(root,prior)
    verify(root,prior is not None)
