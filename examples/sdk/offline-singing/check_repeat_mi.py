"""Compare connected upper /mi/ with the same phrase an octave below."""
import argparse
import json
from pathlib import Path
import secrets

from check_bent_i import bent
from check_crossing import (PROFILES, blind, check_pack, check_page, command, db,
                            encode, page, previous, run, same, samples)
from check_upper_o import CASES, take
from check_low_no import trace

FRAMES = 272160


def repeated(edit=False, slow=False):
    data = json.loads(bent())
    data["timeline"]["tempoChanges"][1]["bpm"] = 200
    if slow:
        # Keep the three mi syllables at 100 BPM, with 100 ms before the first m.
        data["timeline"]["tempoChanges"][1]["at"] = 5448
        for track in data["tracks"]:
            clip = track["clips"][0]
            clip["notes"][7]["duration"] = 224
            clip["vocalPerformances"][0]["phonemeEvents"][15]["duration"] = 224
    if edit:
        data["tracks"][0]["clips"][0]["notes"][10]["pitch"] = 71
    return encode(data)


def render_pairs(root, slow=False):
    root.mkdir(parents=True)
    data,edit = repeated(slow=slow),repeated(True, slow)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    for name in PROFILES:
        cmd = command(name,True)+["--low-i-body","--bend-i-body","--brief-mi-closure"]
        if slow:
            cmd.append("--extend-mi-closure")
        old,new = root/(name+"-base"),root/(name+"-revised")
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        print(name,"pair",flush=True)
        partial,fresh = root/(name+"-partial"),root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        assert [r["mode"] for r in reports] == ["partial","reused"]
        run(edit,fresh,cmd,strict=True,mix=True)
        same(partial,fresh)
        print(name,"edit",reports[0]["resumedAt"],flush=True)

def measure(root,name,slow=False):
    old,new = root/(name+"-base"),root/(name+"-revised")
    ref,prior,points = previous(old,0)
    job,raw,states = previous(new,0)
    assert points==states and previous(old,1)[1:]==previous(new,1)[1:]
    for field in ("sourceSha256","pitchCurves","pcm","notes","phonemes"):
        assert ref[field]==job[field]
    origin = job["pcm"]["startFrame"]
    a,b = samples(prior),samples(raw)
    cursor = 0
    rows = []
    scale = 2 if slow else 1
    gap = job["phonemes"][16]["startFrame"]-job["phonemes"][15]["endFrame"]
    assert gap==(4800 if slow else 240)
    for k,at in ((18,144000+1800*scale),(20,144000+5040*scale)):
        m,i = job["phonemes"][k:k+2]
        assert (m["symbol"],i["symbol"])==("m","i")
        assert m["startFrame"]==at and m["endFrame"]==i["startFrame"]==at+1440*scale
        assert i["endFrame"]==at+3240*scale
        s = at-origin
        assert a[cursor:s+96]==b[cursor:s+96]
        cursor = s+1440*scale-96
        assert all(abs(y)<=abs(x) for x,y in zip(a[s:cursor],b[s:cursor],strict=True))
        def contrast(x):
            return db(x[s+2040*scale:s+2640*scale])-db(x[s+480*scale:s+960*scale])
        before,after = contrast(a),contrast(b)
        if slow:
            assert after>0 and 1.5<after-before<1.65
        else:
            assert before<0<after and 2.8<after-before<3
        rows.append(dict(name=name,phone=k,beforeDb=before,afterDb=after))
        print(rows[-1],flush=True)
    assert a[cursor:]==b[cursor:]
    assert trace(ref,points,18,name,prior)==trace(job,states,18,name,raw)
    return rows

def verify(root,slow=False):
    frames = FRAMES + (648*15 if slow else 0)
    rows = []
    for name in PROFILES:
        same(root/(name+"-partial"),root/(name+"-fresh"))
        rows.extend(measure(root,name,slow))
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=frames)
    check_pack(root,CASES,reader=take,frames=frames)
    check_page(root,CASES,frames=frames)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--slow", action="store_true")
    args = parser.parse_args()
    render_pairs(args.root, args.slow)
    verify(args.root, args.slow)
