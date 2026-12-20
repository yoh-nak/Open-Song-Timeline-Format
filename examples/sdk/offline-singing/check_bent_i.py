"""Bend /i/ across F1 in both directions and repeat three short syllables."""
import json
import math
from pathlib import Path
import secrets
import sys

from check_crossing import (FRAMES, PROFILES, blind, check_pack, check_page, command,
                            crossing, db, encode, page, previous, ridge, run, same, samples)
from check_low_i import CASES, take
from check_low_no import trace

BENDS = ((5,60,500),(16,60,300),(18,65,-500))


def bent(edit=False):
    data = json.loads(crossing())
    lyrics = data["lyrics"]
    text = lyrics["phrases"][0]["text"].replace("mi camino", "mi mi mi no")
    data["song"]["title"] = lyrics["phrases"][0]["text"] = text
    unit = lyrics["units"][9]
    unit.update(text="mi",pronunciation="mi")
    unit["phonetics"][0]["symbols"] = ["m","i"]
    for voice,track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        phones = perf["phonemeEvents"]
        for i in (8,9,10,11):
            at = 3840+(i-8)*216
            duration = 216 if i<11 else 5760-96-240-at
            clip["notes"][i].update(start=at,duration=duration,pitch=(72 if i<11 else 67)-12*voice)
            phones[2*i].update(start=at-96,symbol="m" if i<11 else "n")
            phones[2*i+1].update(start=at,duration=120 if i<11 else duration,
                                 symbol="i" if i<11 else "o")
        if voice==1:
            for i,midi,depth in BENDS:
                note = clip["notes"][i]
                note["pitch"] = midi
                if edit and i==18:
                    depth += 100
                width = phones[2*i+1]["duration"]
                perf["pitchCurves"].append(dict(id=f"bend.{i}",targetNoteId=note["id"],
                    unit="cents",interpolation="linear",
                    points=[dict(at=note["start"]+offset,value=value)
                            for offset,value in ((0,0),(width//2,depth),(width,0))]))
    return encode(data)


def render_pairs(root):
    root.mkdir(parents=True)
    data,edit = bent(),bent(True)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    for name in PROFILES:
        cmd = command(name,True)+["--low-i-body","--bend-i-body"]
        old,new = root/(name+"-base"),root/(name+"-revised")
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        print(name,"pair",flush=True)
        partial,fresh = root/(name+"-partial"),root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        assert [r["mode"] for r in reports] == ["reused","partial"]
        run(edit,fresh,cmd,strict=True,mix=True)
        same(partial,fresh)
        print(name,"edit",reports[1]["resumedAt"],flush=True)


def measure(root,name):
    old,new = root/(name+"-base"),root/(name+"-revised")
    ref,prior,points = previous(old,1)
    job,raw,states = previous(new,1)
    assert points==states and previous(old,0)[1:]==previous(new,0)[1:]
    for field in ("sourceSha256","pitchCurves","pcm","notes","phonemes"):
        assert ref[field]==job[field]
    origin = job["pcm"]["startFrame"]
    a,b = samples(prior),samples(raw)
    cursor = 0
    rows = []
    for (i,midi,depth),curve in zip(BENDS,job["pitchCurves"],strict=True):
        p = job["phonemes"][2*i+1]
        s,e = p["startFrame"]-origin,p["endFrame"]-origin
        turn = (s+e)//2
        assert [q["frame"]-origin for q in curve["points"]]==[s,turn,e]
        assert [q["value"] for q in curve["points"]]==[0,depth,0]
        assert a[cursor:s+1680]==b[cursor:s+1680] and a[e-1680:e]==b[e-1680:e]
        cursor = e
        def dip(x):
            l,m,r = [db(x[t-720:t+720]) for t in (s+1680,turn,e-1680)]
            return (l+r)/2-m
        def peaks(x):
            return [ridge(x[t-480:t+480],210,410) for t in (s+720,turn,e-720)]
        before,after = dip(a),dip(b)
        f,g = peaks(a),peaks(b)
        assert all(abs(u-v)<=1 for u,v in zip(f,g))
        assert (g[1]-g[0])*depth>0 and (g[1]-g[2])*depth>0
        if before>.3:
            assert 0<after<before and before-after<.76
        else:
            assert a[s:e]==b[s:e]
        rows.append(dict(name=name,unit=i,midi=midi,cents=depth,beforeDb=before,afterDb=after,peaksHz=g))
        print(rows[-1],flush=True)
    assert a[cursor:]==b[cursor:]
    for i in (8,9,10):
        p = job["phonemes"][2*i+1]
        assert p["symbol"]=="i" and p["endFrame"]-p["startFrame"]==2880
    assert trace(ref,points,33,name,prior)==trace(job,states,33,name,raw)
    return rows


def verify(root):
    rows = []
    for name in PROFILES:
        same(root/(name+"-partial"),root/(name+"-fresh"))
        rows.extend(measure(root,name))
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=FRAMES)
    check_pack(root,CASES,reader=take,frames=FRAMES)
    check_page(root,CASES,frames=FRAMES)


if __name__=="__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
