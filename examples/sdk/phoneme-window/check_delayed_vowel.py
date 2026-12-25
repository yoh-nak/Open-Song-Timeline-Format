"""A delayed /i/ after /s/, with a tempo change inside the vibrato entrance."""
from hashlib import sha256
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
import wave

from check_xsampa_vibrato import HOST, continuous, read, render, score
from check_phrase_depth import cents
from xsampa_host import _phone_pitch


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    song = json.loads(score(72))
    song["timeline"]["tempoChanges"][1]["at"] = 3120
    cmd = [sys.executable,"-B",str(HOST/"continuous.py"),"--glottal","--vibrato","--singer"]
    lead = cmd+["extended","--phrase-vibrato-onset-ms","focus","160"]
    route = {"voice.lower": cmd+["compact-wide"]}
    move = dict(voiceId="voice.lead",left="s.lead.2",right="a.lead.2",fromTick=2880,toTick=3000)
    raw = json.dumps(song).encode()
    song["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"].append(
        dict(id="slope",targetNoteId="lead.2",unit="cents",interpolation="linear",
             points=[dict(at=1920,value=100),dict(at=2400,value=0)]))
    bent = json.dumps(song).encode()
    (root/"bend.ostf").write_bytes(bent)

    def run(name, source=raw, depth=100, prior=None, inspect=False, delayed=True):
        edits = dict(version=1,sourceSha256=sha256(source).hexdigest(),moves=[move]) if delayed else None
        reports, audit = render(source, root/name, lead+["--phrase-vibrato-depth","focus",str(depth)],
                                route, boundaries=edits, pitch_plan=True, start_frame=12000,
                                inspect_only=inspect, reuse=root/prior if prior else None)
        s, i = audit["eventLinks"]["voice.lead"][3:5]
        assert s["noteOffsetFrames"] == -3000
        assert i["noteOffsetFrames"] == (3000 if delayed else 0)
        assert s["endFrame"] == i["startFrame"] == (75000 if delayed else 72000)
        assert i["endFrame"] == 114000
        if delayed:
            part, = s["scorePitchSegments"]
            assert (part["startFrame"], part["endFrame"]) == (72000,75000)
        else:
            assert not s["scorePitchSegments"]
        if source == bent:
            assert part["firstCents"] == 100 and math.isclose(part["lastCents"],75+25/3000)
            ramp = i["scorePitchSegments"]
            assert [(p["startFrame"],p["endFrame"]) for p in ramp] == [
                (75000,78000),(78000,90000),(90000,114000)]
            for p,a,b in zip(ramp,[75,50,0],[50+25/3000,50/12000,0],strict=True):
                assert math.isclose(p["firstCents"],a) and math.isclose(p["lastCents"],b)
        return reports,audit

    # Verify step seams and one-frame segments without interpolating across a jump.
    note = dict(segments=[dict(startFrame=2,endFrame=3,firstCents=40,lastCents=40),
                          dict(startFrame=3,endFrame=8,firstCents=-10,lastCents=-10)])
    clipped = _phone_pitch(note,dict(startFrame=0,endFrame=5))
    assert clipped == [note["segments"][0],dict(note["segments"][1],endFrame=5)]
    run("early",inspect=True,delayed=False)
    run("zero",depth=0)
    run("vibrato",prior="zero")
    prep = run("preview",bent,inspect=True)[1]
    rows,audit = run("bend",bent,prior="vibrato")
    assert not (root/"preview").exists() and prep == audit
    assert [r["mode"] for r in rows] == ["partial","reused"]
    run("fresh",bent)
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"bend"/f).read_bytes() == (root/"fresh"/f).read_bytes()
    zero, active, curve = [read(root/d) for d in ("zero","vibrato","bend")]
    first = next(i for i,(x,y) in enumerate(zip(zero,active,strict=True)) if x!=y)+12000
    assert 82680 < first < 83640
    print("first PCM difference",first,"resumed",rows[0]["resumedAt"],flush=True)
    original = continuous._vibrato_cents
    for name,expected in [("vibrato",[82681]),("fresh",[])]:
        job = json.loads((root/name/"0.request.json").read_bytes())
        frames = []
        def trace(frame,*args,**kwargs):
            value = original(frame,*args,**kwargs)
            if value and 72000 <= frame < 114000 and not frames:
                frames.append(frame)
            return value
        with patch.object(continuous,"_vibrato_cents",trace):
            continuous.render(job,job["capabilities"],continuous.EXTENDED)
        assert frames == expected
    measured = [cents(curve,f-12000) for f in (76800,81000,87000,99000)]
    print("bend cents",measured)
    for actual,target in zip(measured,(60,37.5,12.5,0),strict=True):
        assert abs(actual-target)<3
    for name,data in (("vibrato",active),("bend",curve)):
        gain = 2200/math.sqrt(sum(v*v for v in data)/len(data))
        with wave.open(str(root/(name+"-matched.wav")),"wb") as stream:
            stream.setparams((1,2,48000,0,"NONE","NONE"))
            stream.writeframes(struct.pack(f"<{len(data)}h",*(round(v*gain) for v in data)))


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
