"""Compare /i n o/ release steps across descending pitches on a two-voice score."""
import argparse
import json
import math
from pathlib import Path
import secrets

from check_crossing import (PROFILES, blind, check_pack, check_page, command, db,
                            encode, page, previous, run, same, samples)
from check_repeat_mi import crossing_mi
from check_upper_o import CASES, take
from check_low_no import trace

FRAMES = 278640


def render_pairs(root,arrival=False):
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
        if arrival:
            cmd.append("--no-arrival")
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


def harmonic_ratio(x,hz):
    """H2 relative to H1 in a Hann-windowed 20 ms opening."""
    def amplitude(f):
        total = 0j
        for i,v in enumerate(x):
            w = .5-.5*math.cos(math.tau*i/(len(x)-1))
            phase = math.tau*i*f/48000
            total += v*w*complex(math.cos(phase),math.sin(phase))
        return abs(total)
    return 20*math.log10(amplitude(2*hz)/amplitude(hz))


def measure_arrival(root,name):
    rows = []
    for v in (0,1):
        ref,prior,points = previous(root/(name+"-base"),v)
        job,raw,states = previous(root/(name+"-revised"),v)
        a,b = ref["capabilities"],job["capabilities"]
        assert a["engineId"]!=b["engineId"]
        assert b["range"]["stateFormat"]==a["range"]["stateFormat"]+"+no-arrival/1"
        assert b["timing"]==dict(a["timing"],lookaheadFrames=a["timing"]["lookaheadFrames"]+4224)
        for field in ("sourceSha256","pitchCurves","pcm","notes","phonemes","units"):
            assert ref[field]==job[field]
        assert [(s["frame"],s["eventId"]) for s in points]==[(s["frame"],s["eventId"]) for s in states]
        x,y = samples(prior),samples(raw)
        assert all(abs(i)>=abs(j) for i,j in zip(x,y,strict=True))
        notes = {n["id"]:n["midi"] for n in job["notes"]}
        cursor = 0
        for k in (5,13,23,31,45):
            n,o = job["phonemes"][k-1:k+1]
            assert (n["symbol"],o["symbol"])==("n","o") and n["endFrame"]==o["startFrame"]
            edge = o["startFrame"]-job["pcm"]["startFrame"]
            assert x[cursor:edge-1152]==y[cursor:edge-1152]
            cursor = edge+1440
            hz = 440*2**((notes[o["resolvedNoteId"]]-69)/12)
            def level(z):
                opening = z[edge:edge+960]
                return db(opening)-db(z[edge+2880:edge+3840]),harmonic_ratio(opening,hz)
            before,h = level(x)
            after,g = level(y)
            assert 0<=after<=before and abs(h-g)<.02
            if k==23 and v==0:
                assert .4<before-after<.6
            if k==31 or (v==1 and k==23):
                assert x[edge-1152:cursor]==y[edge-1152:cursor]
            rows.append(dict(name=name,voice=v,phone=k,beforeDb=before,afterDb=after,h2DeltaDb=g-h))
        assert x[cursor:]==y[cursor:]
        assert trace(ref,points,23,name,prior)==trace(job,states,23,name,raw)
        print(name,v,"arrival verified",flush=True)
    return rows


def verify(root,arrival=False):
    rows = []
    for name in PROFILES:
        same(root/(name+"-partial"),root/(name+"-fresh"))
        rows.extend(measure_arrival(root,name) if arrival else measure(root,name))
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=FRAMES)
    check_pack(root,CASES,reader=take,frames=FRAMES)
    check_page(root,CASES,frames=FRAMES)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root",type=Path)
    parser.add_argument("--arrival",action="store_true",help="compare --no-arrival after nasal smoothing")
    args = parser.parse_args()
    render_pairs(args.root,args.arrival)
    verify(args.root,args.arrival)
