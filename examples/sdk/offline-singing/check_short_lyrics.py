"""A short /so/ and /su/ followed by a held /sa/ across a tempo change."""
import base64
import json
from pathlib import Path
import sys

from first_hearing import command, encode, score, previous, run
from check_palatal_flow import samples, compare
from check_phrase_v7 import read_stem
from check_repeated_s import db
from check_s_curve_ease import estimate
from check_stop_ending import suffix
from continuous import PROFILES, render


def song(edit=False, rest=0):
    data = json.loads(score(3))
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "そらから、su casa"
    for unit,text,ipa in zip(lyrics["units"][4:],("su","ca","sa"),("su","ka","sa"),strict=True):
        unit.update(text=text,pronunciation=text,
                    phonetics=[dict(language="es",alphabet="ipa",symbols=list(ipa))])
    for change,bpm in zip(data["timeline"]["tempoChanges"],(180,200),strict=True):
        change["bpm"] = bpm
    for voice,track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        notes = clip["notes"]
        perf = clip["vocalPerformances"][0]
        phones = perf["phonemeEvents"]
        for p,c in zip(phones[8:],"sukasa",strict=True):
            p["symbol"] = c
        perf["pitchCurves"] = []
        for k,span in ((0,96),(4,80),(6,320)):
            if k!=6:
                shift = phones[2*k+1]["duration"]-span
                notes[k]["duration"] -= shift
                notes[k+1]["start"] -= shift
                notes[k+1]["duration"] += shift
                phones[2*k+1]["duration"] = span
                phones[2*k+2]["start"] -= shift
                phones[2*k+3]["start"] -= shift
                phones[2*k+3]["duration"] += shift
            note = notes[k]
            t = note["start"]
            bend = 35 if voice else -45
            if edit and not voice and k==4:
                bend = -70
            perf["pitchCurves"].append(dict(id="curve."+note["id"],targetNoteId=note["id"],
                unit="cents",interpolation="linear",points=[dict(at=t,value=bend),
                                                           dict(at=t+min(80,span//2),value=0)]))
        if rest:
            clip["duration"] += rest
            for item in notes[4:]+phones[8:]:
                item["start"] += rest
            for curve in perf["pitchCurves"][1:]:
                for point in curve["points"]:
                    point["at"] += rest
    return encode(data)


def flags(name):
    return command(name)+["--s-curve-tract","--s-curve-ease"]


def onset(x,edge):
    levels = [db(x[t:t+240]) for t in range(edge-240,edge+720,240)]
    return max(abs(a-b) for a,b in zip(levels,levels[1:]))


def verify(root):
    root.mkdir(parents=True)
    source = song()
    (root/"duet.ostf").write_bytes(source)
    rows = []
    for name in ("extended","compact"):
        old,new = root/(name+"-old"),root/(name+"-new")
        cmd = flags(name)+["--short-s-curve"]
        run(source,old,flags(name),strict=True,mix=True)
        run(source,new,cmd,strict=True,mix=True)
        for voice in (0,1):
            ref,prior,points = previous(old,voice)
            job,raw,states = previous(new,voice)
            assert points==states and job["capabilities"]["engineId"]!=ref["capabilities"]["engineId"]
            for key in ("pcm","notes","phonemes","pitchCurves","sourceSha256"):
                assert ref[key]==job[key]
            a,b = samples(prior),samples(raw)
            origin = job["pcm"]["startFrame"]
            assert origin==14400 and len(a)==len(b)
            cursor = 0
            for k,frame,length in ((1,16000,1600),(9,36800,1200),(13,46400,4800)):
                vowel = job["phonemes"][k]
                assert vowel["startFrame"]==frame and vowel["endFrame"]==frame+length
                edge = frame-origin
                assert a[cursor:edge]==b[cursor:edge]
                if k==13:
                    assert a[edge:]==b[edge:]
                    break
                cursor = edge+720
                assert max(map(abs,b[edge:cursor]))<=max(map(abs,a[edge:cursor]))
                before,after = onset(a,edge),onset(b,edge)
                assert after<before
                note = job["notes"][k//2]
                curve = job["pitchCurves"][0 if k==1 else 1]
                assert curve["targetNoteId"]==note["id"]
                p,q = curve["points"]
                expected = p["value"]*max(0,1-672/(q["frame"]-p["frame"]))
                pitch = [estimate(x,edge+672,note["midi"]) for x in (a,b)]
                row = dict(singer=name,voice=voice,vowel=vowel["symbol"],frame=frame,
                           beforeDb=before,afterDb=after,expectedCents=expected,at14msCents=pitch)
                rows.append(row)
                print(row,flush=True)
                for j in (k-1,k):
                    part = suffix(job,states[j],j)
                    resumed = render(part,job["capabilities"],PROFILES[name])
                    assert base64.b64decode(resumed["audio"])==raw[2*(states[j]["frame"]-origin):]
                    assert resumed["checkpoints"]==states[j:]
            compare(root/f"{name}-{voice}.wav",(a,b))
        compare(root/f"{name}-mix.wav",[read_stem(folder/"mix.wav") for folder in (old,new)])
        if name=="extended":
            for rest,mode in ((0,"full"),(960,"partial")):
                base = new
                if rest:
                    base = root/"with-rest"
                    (root/"rest.ostf").write_bytes(song(rest=rest))
                    run(song(rest=rest),base,cmd,strict=True,mix=True)
                edited = song(True,rest)
                changed,fresh = root/mode,root/("fresh-"+mode)
                reports = run(edited,changed,cmd,strict=True,mix=True,reuse=base)
                print(rest,[r["mode"] for r in reports],flush=True)
                assert [r["mode"] for r in reports]==[mode,"reused"]
                run(edited,fresh,cmd,strict=True,mix=True)
                for voice in (0,1):
                    assert previous(changed,voice)==previous(fresh,voice)
                assert (changed/"mix.wav").read_bytes()==(fresh/"mix.wav").read_bytes()
    (root/"measurements.json").write_bytes(encode(rows))


if __name__=="__main__":
    verify(Path(sys.argv[1]))
