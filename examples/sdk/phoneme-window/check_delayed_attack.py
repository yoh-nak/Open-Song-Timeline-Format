"""Cross a note gate with short consonants, then compare two offline host paths."""
from pathlib import Path
import json
import struct
import sys
import wave

from check_curved_core import FLAGS, cast, rms
from check_tuned_vowels import vowel_score
from timed_notation import transcribe
from xsampa_host import render


def fixture():
    score = vowel_score()
    score["timeline"]["tempoChanges"][1]["at"] = 1088
    score["lyrics"]["phrases"][0]["text"] = "すえのあみ"
    units = score["lyrics"]["units"]
    for u, text, reading, phones in zip(units, "すえのあみ", "スエノアミ",
                                        ("sɯ", "e", "no", "a", "mi"), strict=True):
        u.update(text=text, pronunciation=reading)
        u["phonetics"][0]["symbols"] = list(phones)
    for track in score["tracks"]:
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        events = []
        for i, (note, curve, unit, at, length, lead, delay) in enumerate(zip(
                clip["notes"], perf["pitchCurves"], units, (0,64,160,192,256),
                (64,64,32,32,288), (8,0,6,0,8), (8,0,6,0,8), strict=True)):
            note.update(start=at, duration=length)
            a = 50 if i%2 else -50
            curve.update(interpolation="linear", points=[
                dict(at=at,value=a), dict(at=at+length,value=-a)])
            common = dict(unitId=unit["id"], noteId=note["id"], alphabet="ipa")
            tokens = unit["phonetics"][0]["symbols"]
            if lead:
                events.append(dict(common, id="pre."+note["id"], symbol=tokens[0],
                                   start=at-lead, duration=lead+delay))
            events.append(dict(common, id="p."+note["id"], symbol=tokens[-1],
                               start=at+delay, duration=length-delay))
        perf["phonemeEvents"] = events
        clip["duration"] = 544
    return score


def options(protected):
    opts = cast("extended")
    for cmd in (opts["default"], opts["routes"]["voice.lower"]):
        cmd.extend(FLAGS+["--nasal-m","--nasal-n","--curved-vowel-level"])
        if protected:
            cmd.extend(["--curved-vowel-core","--keep-vowel-attack"])
    return opts


def encode(score):
    return json.dumps(score, ensure_ascii=False).encode()


def check(root):
    root.mkdir(parents=True, exist_ok=False)
    ipa = fixture()
    ids = [u["id"] for u in ipa["lyrics"]["units"]]
    xs, issues = transcribe(ipa, ids, "ipa", "xsampa")
    assert not issues and transcribe(xs, ids, "xsampa", "ipa") == (ipa, [])
    for name, score in (("ipa",ipa),("xsampa",xs)):
        (root/(name+".ostf")).write_bytes(encode(score))
    _, audit = render(encode(xs), root/"xsampa", pitch_plan=True, start_frame=22848,
                            **options(True))
    assert not audit["diagnostics"] and len(audit["conversions"]) == 16
    expected = [22848,23232,24576,27412,28012,29312,32112,32912]
    for voice in ("voice.lead","voice.lower"):
        events = audit["eventLinks"][voice]
        assert [e["startFrame"] for e in events] == expected
        assert [e["endFrame"] for e in events] == [23232,24576,26112,28012,29312,30912,32912,46912]
        assert [e["noteOffsetFrames"] for e in events] == [-192,192,0,-300,300,0,-400,400]
        assert [e["requestedIPA"] for e in events] == list("sɯenoami")
        assert audit["outputByVoice"][voice] == dict(startFrame=22848, frameCount=24544,
                                                    rateHz=48000, channels=1, format="s16le")
    from negotiate import run
    for name, enabled in (("dry",False),("ipa",True)):
        run(encode(ipa),root/name,strict=True,mix=True,pitch_plan=True,start_frame=22848,
            **options(enabled))
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"ipa"/f).read_bytes() == (root/"xsampa"/f).read_bytes()
    for i in (0,1):
        def read(name):
            with wave.open(str(root/name/f"{i}.wav"),"rb") as w:
                return struct.unpack("<24544h",w.readframes(w.getnframes()))
        x,y = read("dry"),read("ipa")
        # The final long /i/ and both rests are outside the two eligible gates.
        for a,b in ((0,384),(4564,5164),(9264,10064)):
            assert rms(y[a:b]) > 0 and x[a:b] == y[a:b]
        assert x[:672] == y[:672] and x[1728:5452] == y[1728:5452] and x[6464:] == y[6464:]
        assert x[672:1728] != y[672:1728] and x[5452:6464] != y[5452:6464]
    from hashlib import sha256
    move = dict(voiceId="voice.lead", left="pre.lead.2", right="p.lead.2",
                fromTick=1126, toTick=1130)
    edit = dict(version=1, sourceSha256=sha256(encode(xs)).hexdigest(), moves=[move])
    moved, log = render(encode(xs), root/"edited", reuse=root/"xsampa", boundaries=edit,
                        pitch_plan=True, start_frame=22848, **options(True))
    assert [r["mode"] for r in moved] == ["partial", "reused"]
    assert log["boundaryMoves"] == [dict(voiceId="voice.lead", eventId="p.lead.2",
                                        fromTick=1126, toTick=1130, fromFrame=28012, toFrame=28212)]
    (root/"move.json").write_text(json.dumps(edit,indent=2),"utf8")
    # Apply the same timing by hand to the IPA fixture for a fresh reference.
    events = ipa["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[3]["duration"] += 4
    events[4]["start"] += 4
    events[4]["duration"] -= 4
    run(encode(ipa), root/"fresh", strict=True, mix=True, pitch_plan=True, start_frame=22848,
        **options(True))
    for f in ("0.wav","1.wav","mix.wav"):
        data = (root/"edited"/f).read_bytes()
        assert data == (root/"fresh"/f).read_bytes()
        assert (data == (root/"xsampa"/f).read_bytes()) == (f == "1.wav")
    print("16 events, 6 consonants, 4 delayed short vowels, 200-frame edit PASS")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve())
