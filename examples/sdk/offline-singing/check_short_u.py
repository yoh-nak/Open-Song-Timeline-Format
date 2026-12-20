"""Separate source pitch from short-window PCM estimates on the same /su/."""
import base64
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_short_lyrics import (compare, db, encode, estimate, flags, onset, previous,
                                read_stem, run, samples, song, suffix)


def trace(job, states, k, name, raw):
    positions = []
    pulse = continuous.glottal_pulse

    def capture(position, air, softness):
        positions.append(position)
        return pulse(position, air, softness)

    part = suffix(job, states[k], k)
    with patch.object(continuous, "glottal_pulse", capture):
        reply = continuous.render(part, job["capabilities"], continuous.PROFILES[name])
    offset = states[k]["frame"]-job["pcm"]["startFrame"]
    assert base64.b64decode(reply["audio"]) == raw[2*offset:]
    assert reply["checkpoints"] == states[k:]
    return positions


def measure(old, new, name, voice):
    ref, before, points = previous(old, voice)
    job, after, states = previous(new, voice)
    assert points == states and ref["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    for key in ("pcm","notes","phonemes","pitchCurves","sourceSha256"):
        assert ref[key] == job[key]
    k, = [i for i,p in enumerate(job["phonemes"]) if p["symbol"]=="u"]
    vowel = job["phonemes"][k]
    assert vowel["startFrame"] == 36800 and vowel["endFrame"] == 38000
    pos = trace(job, states, k, name, after)
    assert pos == trace(ref, points, k, name, before)
    trace(job, states, k-1, name, after)
    note, = [n for n in job["notes"] if n["id"]==vowel["resolvedNoteId"]]
    curve, = [c for c in job["pitchCurves"] if c["targetNoteId"]==note["id"]]
    p,q = curve["points"]
    assert p["frame"]==36800 and q["frame"]==37400 and q["value"]==0
    midi = note["midi"]
    hz = 440*2**((midi-69)/12)
    source = [1200*math.log2(((pos[t]-pos[t-1])%1)*48000/hz) for t in range(1,1200)]
    deviation = max(abs(value-p["value"]*max(0,1-t/600)) for t,value in enumerate(source,1))
    assert deviation < 1e-6
    a,b = samples(before),samples(after)
    edge = vowel["startFrame"]-job["pcm"]["startFrame"]
    assert a[:edge]==b[:edge] and a[edge+1200:]==b[edge+1200:]
    assert (a==b)==(voice==1)
    assert max(map(abs,b))<32767
    assert abs(db(b[edge:edge+1200])-db(a[edge:edge+1200]))<1
    times = [11,12,13,14,15]
    sine = [math.sin(math.tau*t) for t in pos]
    estimates = [[estimate(x,t*48,midi) for t in times] for x in (sine,a[edge:],b[edge:])]
    if voice==0:
        assert all(abs(y)<abs(x) for x,y in zip(*estimates[1:]))
    print(name,voice,"source",deviation,"14 ms",[round(x[3],3) for x in estimates],flush=True)
    return dict(singer=name,voice=voice,maxSourceErrorCents=deviation,timesMs=times,
                sineCents=estimates[0],beforeCents=estimates[1],afterCents=estimates[2],
                onsetDb=[onset(x,edge) for x in (a,b)])


def verify(root):
    root.mkdir(parents=True)
    data = song()
    (root/"duet.ostf").write_bytes(data)
    rows = []
    for name in ("extended","compact"):
        old,new = root/(name+"-old"),root/(name+"-new")
        cmd = flags(name)+["--short-s-curve","--short-u-resonance"]
        run(data,old,cmd[:-1],strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        rows.extend(measure(old,new,name,i) for i in (0,1))
        for label,file in (("lead","0.wav"),("mix","mix.wav")):
            compare(root/f"{name}-{label}.wav",[read_stem(d/file) for d in (old,new)])
    base = root/"rest"
    run(song(rest=960),base,cmd,strict=True,mix=True)
    edit = song(True,960)
    reports = run(edit,root/"partial",cmd,strict=True,mix=True,reuse=base)
    assert [r["mode"] for r in reports]==["partial","reused"]
    run(edit,root/"fresh",cmd,strict=True,mix=True)
    for voice in (0,1):
        assert previous(root/"partial",voice)==previous(root/"fresh",voice)
    assert (root/"partial/mix.wav").read_bytes()==(root/"fresh/mix.wav").read_bytes()
    (root/"measurements.json").write_bytes(encode(rows))


if __name__=="__main__":
    verify(Path(sys.argv[1]))
