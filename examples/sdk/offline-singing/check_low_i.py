"""Match a lower /i/ near F1 against the unmodified octave duet."""
import json
import math
from pathlib import Path
import secrets
import sys

from check_crossing import (FRAMES, PROFILES, blind, check_pack, check_page, command,
                            crossing, db, encode, page, previous, ridge, run, same, samples)
from linked_nasal import read_stem

CASES = [(name,part) for name in PROFILES for part in ("harmony","duet")]


def take(folder,part):
    return read_stem(folder/("mix.wav" if part=="duet" else "1.wav"))


def render_pairs(root):
    root.mkdir(parents=True)
    data = crossing()
    changed = json.loads(data)
    changed["tracks"][1]["clips"][0]["notes"][18]["pitch"] = 60
    edit = encode(changed)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    for name in PROFILES:
        cmd = command(name,True)+["--low-i-body"]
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


def bands(x, hz):
    # Project the middle 100 ms onto the fundamental and harmonics in
    # the upper formant region. These are not perceptual scores.
    x = x[len(x)//2-2400:len(x)//2+2400]
    window = [v*(.5-.5*math.cos(math.tau*i/(len(x)-1))) for i,v in enumerate(x)]
    def power(f):
        step = math.tau*f/48000
        u = sum(v*math.cos(step*i) for i,v in enumerate(window))
        w = sum(v*math.sin(step*i) for i,v in enumerate(window))
        return u*u+w*w
    upper = sum(power(k*hz) for k in range(math.ceil(1900/hz),math.floor(3300/hz)+1))
    return 10*math.log10(upper/power(hz))


def measure(root,name,voice):
    old,new = root/(name+"-base"),root/(name+"-revised")
    ref,prior,points = previous(old,voice)
    job,raw,states = previous(new,voice)
    assert ref["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    for key in ("sourceSha256","notes","phonemes","pitchCurves","pcm"):
        assert ref[key]==job[key]
    assert points==states
    a,b = samples(prior),samples(raw)
    origin = job["pcm"]["startFrame"]
    cursor = 0
    rows = []
    for k,p in enumerate(job["phonemes"]):
        if p["symbol"]!="i":
            continue
        s,e = p["startFrame"]-origin,p["endFrame"]-origin
        assert a[cursor:s+193]==b[cursor:s+193] and a[e-193:e]==b[e-193:e]
        cursor = e
        midi = job["notes"][k//2]["midi"]
        hz = 440*2**((midi-69)/12)
        x,y = a[s:e],b[s:e]
        peaks = [ridge(z[1440:4320],hz,hz) for z in (x,y)]
        row = dict(name=name,voice=voice,unit=k//2,midi=midi,before=db(x),after=db(y),
                   oldUpperDb=bands(x,hz),newUpperDb=bands(y,hz),peaksHz=peaks)
        assert peaks[0]==peaks[1] and abs(peaks[1]-hz)<2
        if midi in (57,60,65):
            assert row["after"]<row["before"] and row["newUpperDb"]>row["oldUpperDb"]
        else:
            assert x==y
        if midi==60:
            assert .8 < row["before"]-row["after"] < 1.6
            assert 4 < row["newUpperDb"]-row["oldUpperDb"] < 8
        rows.append(row)
    assert a[cursor:]==b[cursor:]
    return rows


def verify(root):
    rows = []
    for name in PROFILES:
        same(root/(name+"-partial"),root/(name+"-fresh"))
        for voice in (0,1):
            rows.extend(measure(root,name,voice))
    assert len(rows)==28
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=FRAMES)
    check_pack(root,CASES,reader=take,frames=FRAMES)
    check_page(root,CASES,frames=FRAMES)


if __name__=="__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
