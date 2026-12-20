"""A one-tick space between Japanese /e/ and Spanish /mi/ at 125 BPM."""
import json
from pathlib import Path
import secrets
import sys

from check_low_no import (PROFILES, blind, check_pack, check_page, db, encode, page,
                          previous, run, samples, trace)
from check_upper_o import CASES, take
from check_wind_path import engine, same, song


def variant(gap, midi=69):
    data = json.loads(song())
    clip = data["tracks"][0]["clips"][0]
    clip["notes"][7]["duration"] = 744-gap if gap else 840
    clip["notes"][8]["pitch"] = midi
    clip["vocalPerformances"][0]["phonemeEvents"][15]["duration"] = 744-gap
    return encode(data)


def measure(name, connected, old, new):
    ref, prior, points = previous(old,0)
    job, raw, states = previous(new,0)
    assert ref["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    for field in ("sourceSha256","notes","phonemes","pitchCurves","pcm"):
        assert ref[field] == job[field]
    assert previous(old,1)[1:] == previous(new,1)[1:]
    assert ref["phonemes"][15]["endFrame"] == 124392
    assert states[16]["frame"] == 124416 and states[17]["frame"] == 126720
    assert points[:16] == states[:16] and points[16] != states[16]
    assert trace(ref,points,16,name,prior) == trace(job,states,16,name,raw)
    m,i = 124416-25920,126720-25920
    a,b = samples(prior),samples(raw)
    assert a[:m] == b[:m] and not any(b[m-24:m])
    control, dry, _ = previous(connected,0)
    assert control["phonemes"][15]["endFrame"] == 124416
    assert control["phonemes"][16:] == job["phonemes"][16:]
    c = samples(dry)
    row = dict(name=name)
    for label,s,e in (("m",m,i),("i",i,i+6336)):
        levels = [db(x[s:e]) for x in (c,a,b)]
        row[label] = levels
        assert abs(levels[2]-levels[0]) < .4
        assert abs(levels[2]-levels[0]) < abs(levels[1]-levels[0])
    print(row,flush=True)
    return row


def verify(root):
    root.mkdir(parents=True)
    data, edit = variant(1),variant(1,70)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    (root/"connected.ostf").write_bytes(variant(0))
    rows = []
    for name in PROFILES:
        cmd = engine(name)+["--close-support","--short-close-support","--front-i","--gap-nasal-power"]
        old,new = root/(name+"-base"),root/(name+"-revised")
        connected = root/(name+"-connected")
        run(variant(0),connected,cmd,strict=True,mix=True)
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        rows.append(measure(name,connected,old,new))
        partial,fresh = root/(name+"-partial"),root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        assert [r["mode"] for r in reports] == ["partial","reused"]
        run(edit,fresh,cmd,strict=True,mix=True)
        same(partial,fresh)
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=170400)
    check_pack(root,CASES,reader=take,frames=170400)
    check_page(root,CASES,frames=170400)


if __name__=="__main__":
    verify(Path(sys.argv[1]))
