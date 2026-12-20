"""Descending from Japanese /o/ into Spanish /mi/ across a one-tick rest."""
import json
import math
from pathlib import Path
import secrets
import sys

from check_low_no import (PROFILES, blind, check_pack, check_page, db, encode, page,
                          previous, ridge, run, samples, trace)
from check_upper_o import CASES, take
from check_wind_path import engine, same
from check_mi_gap import variant as original


def variant(gap, midi=69):
    data = json.loads(original(gap,midi))
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "かぜのね、はなのこ、mi camino, tu camino"
    for i,(text,reading,ipa) in enumerate(zip("はなのこ","ハナノコ",("ha","na","no","ko")),4):
        unit = lyrics["units"][i]
        unit.update(text=text,pronunciation=reading)
        unit["phonetics"][0]["symbols"] = list(ipa)
        for track in data["tracks"]:
            phones = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
            for phone,symbol in zip(phones[2*i:2*i+2],ipa,strict=True):
                phone["symbol"] = symbol
    data["tracks"][0]["clips"][0]["notes"][7]["pitch"] = 77
    return encode(data)


def measure(name, connected, old, new, *, rising=False):
    ref, prior, points = previous(old,0)
    job, raw, states = previous(new,0)
    assert ref["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    for field in ("sourceSha256","notes","phonemes","pitchCurves","pcm"):
        assert ref[field] == job[field]
    assert previous(old,1)[1:] == previous(new,1)[1:]
    assert ref["phonemes"][15]["endFrame"] == 124392
    assert states[16]["frame"] == 124416 and states[17]["frame"] == 126720
    assert points[:16] == states[:16] and points[16] != states[16]
    old_phase = trace(ref,points,16,name,prior)
    phase = trace(job,states,16,name,raw)
    def cents(p,k):
        return 1200*math.log2(((p[k+1]-p[k])%1)*48000/440)
    offsets = [cents(phase,k) for k in (0,1152,2303)]
    print(name,offsets,flush=True)
    if rising:
        assert -910 < offsets[0] < -850 and offsets[0] < offsets[1] < offsets[2]
    else:
        assert 750 < offsets[0] < 810 and offsets[0] > offsets[1] > offsets[2]
    assert abs(offsets[-1]) < 2 and abs(cents(old_phase,0)) < 100
    m,i = 124416-25920,126720-25920
    a,b = samples(prior),samples(raw)
    assert a[:m] == b[:m] and not any(b[m-24:m])
    control, dry, _ = previous(connected,0)
    assert control["phonemes"][15]["endFrame"] == 124416
    assert control["phonemes"][16:] == job["phonemes"][16:]
    c = samples(dry)
    # Three 12 ms windows in the actual waveform, independent of the phase trace.
    def peaks(x):
        return [ridge(x[m+k:m+k+576],260 if rising else 440,440 if rising else 700) for k in (0,864,1728)]
    reference, before, after = map(peaks,(c,a,b))
    if rising:
        assert after[0] < after[1] < after[2]
    else:
        assert after[0] > after[1] > after[2]
    assert abs(after[-1]-440) < 15
    assert max(abs(f-g) for f,g in zip(reference,after)) < 30
    row = dict(name=name,cents=offsets,baseCents=cents(old_phase,0),
               connectedHz=reference,beforeHz=before,afterHz=after)
    nasal = "n" if rising else "m"
    for label,s,e in ((nasal,m,i),("i",i,i+6336)):
        levels = [db(x[s:e]) for x in (c,a,b)]
        row[label] = levels
        # A silent gap retains its own attack ramp in the rising nasal.
        limit = 1.2 if rising and label==nasal else .4
        assert abs(levels[2]-levels[0]) < limit
        if label==nasal:
            assert abs(levels[2]-levels[0]) < abs(levels[1]-levels[0])
    print(row,flush=True)
    return row


def verify(root, make_score=variant, *, rising=False):
    root.mkdir(parents=True)
    data, edit = make_score(1),make_score(1,70)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    (root/"connected.ostf").write_bytes(make_score(0))
    rows = []
    for name in PROFILES:
        cmd = engine(name)+["--close-support","--short-close-support","--front-i","--gap-nasal-power",
                            "--rest-nasal-slide","--gap-nasal-glide"]
        if rising:
            cmd.append("--gap-nasal-rise")
        old,new = root/(name+"-base"),root/(name+"-revised")
        connected = root/(name+"-connected")
        run(make_score(0),connected,cmd,strict=True,mix=True)
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        rows.append(measure(name,connected,old,new,rising=rising))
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
