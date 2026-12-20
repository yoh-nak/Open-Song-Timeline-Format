"""Compare upper close vowel releases before 125 ms of silence."""
import json
from pathlib import Path
import secrets
import sys

from check_crossing import (PROFILES, blind, check_pack, check_page, command, db,
                            encode, page, previous, run, same, samples)
from check_repeat_mi import crossing_mi
from check_upper_o import CASES, take
from check_low_no import trace
from check_medium_breath_tail import air_level


def score(vowel):
    data = json.loads(crossing_mi(-4))
    unit = data["lyrics"]["units"][11]
    unit.update(text="n"+vowel,pronunciation="n"+vowel)
    unit["phonetics"][0]["symbols"] = ["n",vowel]
    phrase = data["lyrics"]["phrases"][0]
    phrase["text"] = data["song"]["title"] = phrase["text"].replace("mi mi mi no,", "mi mi mi n"+vowel+",")
    for v,track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        clip["notes"][11].update(pitch=76-12*v,duration=776)
        clip["vocalPerformances"][0]["phonemeEvents"][23].update(symbol=vowel,duration=776)
    return encode(data)


def render_pairs(root):
    root.mkdir(parents=True)
    data,edit = score("i"),score("u")
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    for name in PROFILES:
        cmd = command(name,True)+["--low-i-body","--bend-i-body","--brief-mi-closure",
                                  "--extend-mi-closure","--slide-mi-closure","--long-falling-no",
                                  "--no-arrival","--breath-tail","--medium-breath-tail","--rest-close-tail"]
        old,new = root/(name+"-base"),root/(name+"-revised")
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        print(name,"pair",flush=True)
        partial,fresh = root/(name+"-partial"),root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        assert [r["mode"] for r in reports]==["partial","partial"]
        run(edit,fresh,cmd,strict=True,mix=True)
        same(partial,fresh)
        run(edit,root/(name+"-control"),cmd[:-1],strict=True,mix=True)
        print(name,"edit",flush=True)


def measure(root,name,vowel,old_mode,new_mode):
    old,new = root/(name+"-"+old_mode),root/(name+"-"+new_mode)
    ref,prior,points = previous(old,0)
    job,raw,states = previous(new,0)
    assert points==states and previous(old,1)[1:]==previous(new,1)[1:]
    for field in ("sourceSha256","pitchCurves","pcm","notes","phonemes","units"):
        assert ref[field]==job[field]
    n,p,following = job["phonemes"][22:25]
    assert (n["symbol"],p["symbol"])==("n",vowel)
    assert p["endFrame"]==171840 and following["startFrame"]==177840
    b = p["endFrame"]-job["pcm"]["startFrame"]
    a,c = samples(prior),samples(raw)
    assert a[:b-1440]==c[:b-1440] and a[b:]==c[b:]
    assert not any(c[b-1:b+6000])
    assert trace(ref,points,23,name,prior)==trace(job,states,23,name,raw)
    def drop(x):
        return db(x[b-960:b-480])-db(x[b-480:b])
    before,after = drop(a),drop(c)
    assert 0<after<before and max(map(abs,c[b-1440:b]))<32767
    def relative(r,s,x):
        return air_level(r,s,x,name)-db(samples(x)[b-480:b])
    air_a,air_b = relative(ref,points,prior),relative(job,states,raw)
    assert air_b<air_a<0
    row = dict(name=name,vowel=vowel,beforeDb=before,afterDb=after,
               relativeAirBeforeDb=air_a,relativeAirAfterDb=air_b)
    print(row,flush=True)
    return row


def phrase(folder,part):
    vowel,voice = part.split("-")
    if vowel=="u":
        profile,mode = folder.name.rsplit("-",1)
        folder = folder.with_name(profile+("-control" if mode=="base" else "-fresh"))
    origin = 25920
    return take(folder,voice)[141120-origin:177840-origin]


def verify(root):
    rows = []
    for name in PROFILES:
        same(root/(name+"-partial"),root/(name+"-fresh"))
        for v in (0,1):
            report = json.loads((root/(name+"-partial")/f"{v}.report.json").read_bytes())
            assert report["mode"]=="partial"
        rows.append(measure(root,name,"i","base","revised"))
        rows.append(measure(root,name,"u","control","fresh"))
    (root/"measurements.json").write_bytes(encode(rows))
    cases = [(name,vowel+"-"+part) for vowel in ("i","u") for name,part in CASES]
    frames = 177840-141120
    blind(root,secrets.randbits(63),cases=cases,reader=phrase)
    page(root,cases,frames=frames)
    check_pack(root,cases,reader=phrase,frames=frames)
    check_page(root,cases,frames=frames)


if __name__=="__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
