"""Compare connected upper /mi/ with the same phrase an octave below."""
import json
from pathlib import Path
import secrets
import sys

from check_bent_i import bent
from check_crossing import (PROFILES, blind, check_pack, check_page, command, db,
                            encode, page, previous, run, same, samples)
from check_upper_o import CASES, take
from check_low_no import trace

FRAMES = 272160


def repeated(edit=False):
    data = json.loads(bent())
    data["timeline"]["tempoChanges"][1]["bpm"] = 200
    if edit:
        data["tracks"][0]["clips"][0]["notes"][10]["pitch"] = 71
    return encode(data)


def render_pairs(root):
    root.mkdir(parents=True)
    data,edit = repeated(),repeated(True)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    for name in PROFILES:
        cmd = command(name,True)+["--low-i-body","--bend-i-body","--brief-mi-closure"]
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

def measure(root,name):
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
    for k,at in ((18,145800),(20,149040)):
        m,i = job["phonemes"][k:k+2]
        assert (m["symbol"],i["symbol"])==("m","i")
        assert m["startFrame"]==at and m["endFrame"]==i["startFrame"]==at+1440
        assert i["endFrame"]==at+3240
        s = at-origin
        assert a[cursor:s+96]==b[cursor:s+96]
        cursor = s+1440-96
        assert all(abs(y)<=abs(x) for x,y in zip(a[s:cursor],b[s:cursor],strict=True))
        def contrast(x):
            return db(x[s+2040:s+2640])-db(x[s+480:s+960])
        before,after = contrast(a),contrast(b)
        assert before<0<after and 2.8<after-before<3
        rows.append(dict(name=name,phone=k,beforeDb=before,afterDb=after))
        print(rows[-1],flush=True)
    assert a[cursor:]==b[cursor:]
    assert trace(ref,points,18,name,prior)==trace(job,states,18,name,raw)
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
