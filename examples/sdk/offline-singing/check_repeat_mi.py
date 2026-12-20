"""Compare connected upper /mi/ with the same phrase an octave below."""
import argparse
import base64
import json
from pathlib import Path
import secrets

from check_bent_i import bent
from check_crossing import (PROFILES, blind, check_pack, check_page, command, db,
                            encode, page, previous, ridge, run, same, samples)
from check_upper_o import CASES, take
from check_low_no import BANKS, render, suffix, trace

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


def crossing_mi(step=4, edit=False):
    data = json.loads(repeated(slow=True))
    changes = data["timeline"]["tempoChanges"]
    changes[1:1] = [{"at":4968, "bpm":200}, {"at":5184, "bpm":100}]
    if edit:
        changes[1]["at"] += 24
    for v,track in enumerate(data["tracks"]):
        notes = track["clips"][0]["notes"]
        notes[9]["pitch"] += step if not v else -step
    return encode(data)


def render_pairs(root, slow=False, step=0):
    root.mkdir(parents=True)
    if step:
        data,edit = crossing_mi(step),crossing_mi(step,True)
    else:
        data,edit = repeated(slow=slow),repeated(True, slow)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    for name in PROFILES:
        cmd = command(name,True)+["--low-i-body","--bend-i-body","--brief-mi-closure"]
        if slow or step:
            cmd.append("--extend-mi-closure")
        if step:
            cmd.append("--slide-mi-closure")
        old,new = root/(name+"-base"),root/(name+"-revised")
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        print(name,"pair",flush=True)
        partial,fresh = root/(name+"-partial"),root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        if step:
            assert [r["mode"] for r in reports] == ["full","full"]
        else:
            assert [r["mode"] for r in reports] == ["partial","reused"]
        run(edit,fresh,cmd,strict=True,mix=True)
        same(partial,fresh)
        print(name,"edit",reports[0]["mode"],reports[0].get("resumedAt"),flush=True)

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


def check_tempo_resume(root,name):
    # The host invalidates the whole stem when its length changes. Independently
    # test the engine with a known unchanged prefix outside the lookahead.
    for v in (0,1):
        orig,raw,states = previous(root/(name+"-revised"),v)
        edit,pcm,ref = previous(root/(name+"-fresh"),v)
        ahead = orig["capabilities"]["timing"]["lookaheadFrames"]
        boundary = 4968*30
        k = max(i for i,s in enumerate(states) if s["frame"]+ahead < boundary)
        assert orig["phonemes"][:k]==edit["phonemes"][:k] and states[:k+1]==ref[:k+1]
        start = states[k]["frame"]
        assert start==115200
        piece = suffix(edit,states[k],k)
        out = render(piece,edit["capabilities"],BANKS[name])
        prefix = raw[:2*(start-orig["pcm"]["startFrame"])]
        assert prefix+base64.b64decode(out["audio"])==pcm and out["checkpoints"]==ref[k:]


def measure_slide(root,name,step):
    old,new = root/(name+"-base"),root/(name+"-revised")
    ref,prior,points = previous(old,0)
    job,raw,states = previous(new,0)
    assert points==states and previous(old,1)[1:]==previous(new,1)[1:]
    for field in ("sourceSha256","pitchCurves","pcm","notes","phonemes"):
        assert ref[field]==job[field]
    check_tempo_resume(root,name)
    for v in (0,1):
        voice = previous(new,v)[0]
        edited = previous(root/(name+"-partial"),v)[0]
        report = json.loads((root/(name+"-partial")/f"{v}.report.json").read_bytes())
        assert report["mode"]=="full"
        # Each 96-tick m straddles two tempos. Shifting only the first
        # boundary by 24 ticks adds 24*(30-15) frames in both voices.
        for request,delta in ((voice,0),(edited,360)):
            phones = request["phonemes"][18:22]
            assert [p["symbol"] for p in phones]==["m","i","m","i"]
            assert [p["startFrame"] for p in phones]==[147600,149760+delta,151560+delta,153720+delta]
            assert [p["endFrame"] for p in phones]==[149760+delta,151560+delta,153720+delta,157320+delta]
            assert request["pcm"]["frameCount"]==278160+delta
    origin = job["pcm"]["startFrame"]
    a,b = samples(prior),samples(raw)
    cursor = 0
    rows = []
    for k in (18,20):
        m,i = job["phonemes"][k:k+2]
        s,e = m["startFrame"]-origin,m["endFrame"]-origin
        assert a[cursor:s+96]==b[cursor:s+96]
        cursor = e-96
        third = (i["endFrame"]-i["startFrame"])//3
        vowel = b[e+third:e+2*third]
        def contrast(x):
            return db(vowel)-db(x[s+720:e-720])
        before,after = contrast(a),contrast(b)
        assert 0<after and 1<abs(after-before)<2
        assert (after-before)*step<0
        hz = ridge(vowel,300,800)
        expected = 440*2**((72+(step if k==18 else 0)-69)/12)
        assert abs(hz-expected)<6
        rows.append(dict(name=name,phone=k,beforeDb=before,afterDb=after,peakHz=hz))
        print(rows[-1],flush=True)
    assert a[cursor:]==b[cursor:]
    assert trace(ref,points,18,name,prior)==trace(job,states,18,name,raw)
    return rows

def verify(root,slow=False,step=0):
    frames = 278640 if step else FRAMES + (648*15 if slow else 0)
    rows = []
    for name in PROFILES:
        same(root/(name+"-partial"),root/(name+"-fresh"))
        rows.extend(measure_slide(root,name,step) if step else measure(root,name,slow))
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=frames)
    check_pack(root,CASES,reader=take,frames=frames)
    check_page(root,CASES,frames=frames)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    case = parser.add_mutually_exclusive_group()
    case.add_argument("--slow", action="store_true")
    case.add_argument("--step", type=int, choices=(-4,4), default=0,
                      help="move voices in contrary motion across two tempo boundaries")
    args = parser.parse_args()
    render_pairs(args.root, args.slow, args.step)
    verify(args.root, args.slow, args.step)
