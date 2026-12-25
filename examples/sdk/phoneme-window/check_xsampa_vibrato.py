"""Trace a consonant, its vowel and phrase vibrato across a tempo change."""
from hashlib import sha256
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
import wave

from check_xsampa_host import HOST, events, render, UnsupportedPhonemes
import continuous


def score(midi):
    song = json.loads((HOST/"mixed.ostf").read_bytes())
    song["timeline"]["tempoChanges"][1]["at"] = 2700
    song["tracks"][0]["clips"][0]["notes"][2]["pitch"] = midi
    lyrics = song["lyrics"]
    template, = lyrics["phrases"]
    lyrics["phrases"] = [dict(template,id=name,text=text) for name,text in
                         [("intro","す ah"),("focus","sí"),("out","雨 est")]]
    for unit,name in zip(lyrics["units"], ("intro","intro","focus","out","out"), strict=True):
        unit["phraseId"] = name
    for e in events(song):
        if e["id"] in ("s.lead.2","a.lead.2","a.lead"):
            e.update(alphabet="xsampa", symbol={"ɯ":"M"}.get(e["symbol"],e["symbol"]))
    return json.dumps(song,ensure_ascii=False).encode()


def read(folder):
    with wave.open(str(folder/"0.wav")) as stream:
        return struct.unpack(f"<{stream.getnframes()}h", stream.readframes(stream.getnframes()))


def verify(root):
    root.mkdir(parents=True,exist_ok=True)
    cmd = [sys.executable,"-B",str(HOST/"continuous.py"),"--glottal","--vibrato","--singer"]
    lead = cmd+["extended","--phrase-vibrato-onset-ms","focus","160"]
    routes = {"voice.lower":cmd+["compact-wide","--phrase-vibrato-onset-ms","focus","320"]}
    raw = score(72)
    (root/"duet.ostf").write_bytes(raw)
    try:
        render(raw, root/"bad", cmd+["compact"], inspect_only=True, pitch_plan=True)
    except UnsupportedPhonemes as exc:
        first = exc.notation["eventLinks"]["voice.lead"][1]
        assert first["symbol"] == "M" and first["requestedIPA"] == "ɯ"
        assert not (root/"bad").exists()
    else:
        raise AssertionError("unsupported phone not reported")

    def run(name, moved=False, depth=100, midi=72, prior=None, inspect=False):
        source = score(midi)
        change = dict(version=1,sourceSha256=sha256(source).hexdigest(),
                      moves=[dict(voiceId="voice.lead",left="a.lead.1",right="s.lead.2",
                                  fromTick=2760,toTick=2640)]) if moved else None
        reports, audit = render(source, root/name, lead+["--phrase-vibrato-depth","focus",str(depth)],
                                routes, boundaries=change, start_frame=12000, pitch_plan=True,
                                inspect_only=inspect, reuse=root/prior if prior else None)
        assert audit["lyricUnits"] == json.loads(source)["lyrics"]["units"]
        phones = audit["eventLinks"]["voice.lead"]
        consonant, vowel = phones[3:5]
        assert consonant["sourceNoteId"] is None and consonant["resolvedNoteId"] == "lead.2"
        assert consonant["startFrame"] == (66000 if moved else 70500)
        assert consonant["endFrame"] == vowel["startFrame"] == 76500
        assert vowel["endFrame"] == 124500 and vowel["unitId"] == "u.2"
        for report in reports:
            plan = report["pitchPlan"]
            assert plan["format"] == "offline-pitch-plan/1" and len(plan["pitchCurves"]) == 1
            assert plan["notes"][2]["startFrame"] == 76500
        if inspect:
            assert not (root/name).exists()
        else:
            assert json.loads((root/name/"notation.json").read_bytes()) == audit
        return reports,audit

    run("base0",depth=0)
    run("base",prior="base0")
    run("moved0",True,0,prior="base")
    preview = run("inspect",True,inspect=True)[1]
    assert run("moved",True,prior="moved0")[1] == preview
    rows,_ = run("resume",True,midi=74,prior="moved")
    assert [r["mode"] for r in rows] == ["partial","reused"]
    run("fresh",True,midi=74)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (root/"resume"/name).read_bytes() == (root/"fresh"/name).read_bytes()
    for name in ("base","moved"):
        x,y = read(root/(name+"0")),read(root/name)
        first = next(i for i,(a,b) in enumerate(zip(x,y,strict=True)) if a!=b)+12000
        assert 84180 < first < 85140
        print(name, "first PCM delta", first, flush=True)
        gain = 2200/math.sqrt(sum(a*a for a in y)/len(y))
        with wave.open(str(root/(name+"-matched.wav")),"wb") as stream:
            stream.setparams((1,2,48000,0,"NONE","NONE"))
            stream.writeframes(struct.pack(f"<{len(y)}h",*(round(a*gain) for a in y)))
        assert (root/name/"1.wav").read_bytes() == (root/"base0/1.wav").read_bytes()
    for name in ("base","moved"):
        for i, (profile, onset) in enumerate([(continuous.EXTENDED,160),(continuous.COMPACT_WIDE,320)]):
            job = json.loads((root/name/f"{i}.request.json").read_bytes())
            original = continuous._vibrato_cents
            frames = []
            def trace(frame, *args, **kwargs):
                value = original(frame,*args,**kwargs)
                if value and 76500 <= frame < 124500 and not frames:
                    frames.append(frame)
                return value
            with patch.object(continuous,"_vibrato_cents", trace):
                continuous.render(job,job["capabilities"],profile)
            assert frames == [76500+48*onset+1]
    print("PASS", rows[0]["resumedAt"], rows[0]["replacedFrames"])


if __name__ == "__main__":
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            verify(Path(tmp))
