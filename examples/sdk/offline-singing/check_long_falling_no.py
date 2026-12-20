"""Compare /i n o/ release steps across descending pitches on a two-voice score."""
import json
import math
from pathlib import Path
import secrets
import sys

from check_crossing import (PROFILES, blind, check_pack, check_page, command, db,
                            encode, page, previous, run, same, samples)
from check_repeat_mi import crossing_mi
from check_upper_o import CASES, take
from check_low_no import trace

FRAMES = 278640


def render_pairs(root):
    root.mkdir(parents=True)
    data = crossing_mi(-4)
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][11]["pitch"] = 70
    edit = encode(edited)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    for name in PROFILES:
        cmd = command(name,True)+["--low-i-body","--bend-i-body","--brief-mi-closure",
                                  "--extend-mi-closure","--slide-mi-closure","--long-falling-no"]
        old,new = root/(name+"-base"),root/(name+"-revised")
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        print(name,"pair",flush=True)
        partial,fresh = root/(name+"-partial"),root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        assert [r["mode"] for r in reports]==["partial","reused"]
        run(edit,fresh,cmd,strict=True,mix=True)
        same(partial,fresh)
        print(name,"edit",reports[0]["resumedAt"],flush=True)

def changes(x):
    # Compare adjacent RMS levels independently of the engine's energy sums.
    return [max(abs(db(x[t:t+w])-db(x[t-w:t]))
                for t in range(w,len(x)-w+1,24)) for w in (240,384,480)]


def measure(root,name):
    old,new = root/(name+"-base"),root/(name+"-revised")
    ref,prior,points = previous(old,0)
    job,raw,states = previous(new,0)
    assert points==states and previous(old,1)[1:]==previous(new,1)[1:]
    for field in ("sourceSha256","pitchCurves","pcm","notes","phonemes"):
        assert ref[field]==job[field]
    i,n,o = job["phonemes"][21:24]
    assert [p["symbol"] for p in (i,n,o)]==["i","n","o"]
    assert i["endFrame"]==n["startFrame"]==157320
    assert n["endFrame"]==o["startFrame"]==160200
    start = n["startFrame"]-job["pcm"]["startFrame"]
    end = start+2880
    a,b = samples(prior),samples(raw)
    assert a[:start+1152]==b[:start+1152] and a[end-96:]==b[end-96:]
    x,y = a[start:end],b[start:end]
    assert max(map(abs,y))<=max(map(abs,x))
    before,after = changes(x),changes(y)
    assert all(u-v>.2 for u,v in zip(before,after))
    assert trace(ref,points,22,name,prior)==trace(job,states,22,name,raw)
    row = dict(name=name,windowsMs=[5,8,10],beforeDb=before,afterDb=after)
    print(row,flush=True)
    return [row]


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
