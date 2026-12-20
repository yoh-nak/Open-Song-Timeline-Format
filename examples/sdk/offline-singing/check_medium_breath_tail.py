"""Check the voiced and air components of a vowel before a rest."""
import base64
import json
import sys
from pathlib import Path
import secrets
from unittest.mock import patch

import continuous

from check_crossing import (PROFILES, blind, check_pack, check_page, command, db,
                            encode, page, previous, run, same, samples)
from check_repeat_mi import crossing_mi
from check_upper_o import CASES, take
from check_low_no import suffix, trace

FRAMES = 278640


def render_pairs(root):
    root.mkdir(parents=True)
    data = crossing_mi(-4)
    edited = json.loads(data)
    clip = edited["tracks"][0]["clips"][0]
    clip["notes"][11]["duration"] -= 144
    clip["vocalPerformances"][0]["phonemeEvents"][23]["duration"] -= 144
    edit = encode(edited)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    for name in PROFILES:
        cmd = command(name,True)+["--low-i-body","--bend-i-body","--brief-mi-closure",
                                  "--extend-mi-closure","--slide-mi-closure","--long-falling-no",
                                  "--no-arrival","--breath-tail","--medium-breath-tail"]
        old,new = root/(name+"-base"),root/(name+"-revised")
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        print(name,"pair",flush=True)
        partial,fresh = root/(name+"-partial"),root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        assert [r["mode"] for r in reports]==["full","reused"]
        run(edit,fresh,cmd,strict=True,mix=True)
        same(partial,fresh)
        # A gate change invalidates automatic prefix reuse. Also test direct
        # engine resume from an unchanged, sufficiently early checkpoint.
        first,pcm,states = previous(new,0)
        job,raw,points = previous(fresh,0)
        assert job["phonemes"][23]["endFrame"]==172080
        k = 14
        assert first["phonemes"][:k]==job["phonemes"][:k] and states[:k+1]==points[:k+1]
        at = states[k]["frame"]
        assert at+job["capabilities"]["timing"]["lookaheadFrames"]<172080
        part = suffix(job,states[k],k)
        reply = continuous.render(part,job["capabilities"],continuous.PROFILES[name])
        prefix = pcm[:2*(at-job["pcm"]["startFrame"])]
        assert prefix+base64.b64decode(reply["audio"])==raw and reply["checkpoints"]==points[k:]
        print(name,"direct resume",at,flush=True)


def air_level(job,states,raw,name):
    # Remove only the injected release noise. The difference at the output
    # includes filtering and quantization, not an isolated recording of air.
    part = suffix(job,states[23],23)
    start = part["pcm"]["startFrame"]
    end = job["phonemes"][23]["endFrame"]
    with patch.object(continuous,"_release_air",lambda *args: 0.):
        reply = continuous.render(part,job["capabilities"],continuous.PROFILES[name])
    dry = samples(base64.b64decode(reply["audio"]))
    wet = samples(raw)[start-job["pcm"]["startFrame"]:]
    stop = end-start
    assert wet[:stop-2880]==dry[:stop-2880]
    return db([wet[i]-dry[i] for i in range(stop-480,stop)])


def measure(root,name):
    rows = []
    for v in (0,1):
        ref,prior,points = previous(root/(name+"-base"),v)
        job,raw,states = previous(root/(name+"-revised"),v)
        assert points==states
        for field in ("sourceSha256","pitchCurves","pcm","notes","phonemes"):
            assert ref[field]==job[field]
        o,following = job["phonemes"][23:25]
        assert o["symbol"]=="o" and o["endFrame"]==174240
        assert following["startFrame"]-o["endFrame"]==3600
        origin = job["pcm"]["startFrame"]
        b = o["endFrame"]-origin
        x,y = samples(prior),samples(raw)
        assert x[:b-2880]==y[:b-2880] and x[b:]==y[b:]
        assert not any(y[b-1:b+3600])
        assert trace(ref,points,23,name,prior)==trace(job,states,23,name,raw)
        def drop(z):
            return db(z[b-960:b-480])-db(z[b-480:b])
        before,after = drop(x),drop(y)
        dry,wet = air_level(ref,points,prior,name),air_level(job,states,raw,name)
        assert 0<after<before and .7<before-after<2 and 2<wet-dry<6
        rows.append(dict(name=name,voice=v,beforeDb=before,afterDb=after,
                         airBeforeDb=dry,airAfterDb=wet))
        print(rows[-1],flush=True)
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
