"""Short consecutive vowels and medial /s/ across Japanese and Spanish."""
import base64
import json
from pathlib import Path
import sys

from check_short_lyrics import (PROFILES, compare, db, encode, flags, previous, read_stem,
                               render, run, samples, song, suffix)


def score(edit=False):
    data = json.loads(song(edit,rest=960))
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "ささのは、su casa"
    for unit,text,kana,ipa in zip(lyrics["units"][:4],"ささのは","ササノハ",
                                  ("sa","sa","no","ha"),strict=True):
        unit.update(text=text,pronunciation=kana,
                    phonetics=[dict(language="ja",alphabet="ipa",symbols=list(ipa))])
    for track in data["tracks"]:
        clip = track["clips"][0]
        notes = clip["notes"]
        perf = clip["vocalPerformances"][0]
        phones = perf["phonemeEvents"]
        for p,s in zip(phones[:8],"sasanoha",strict=True):
            p["symbol"] = s
        for i,length in ((1,84),(5,96)):
            vowel,c,next_vowel = phones[2*i+1:2*i+4]
            shift = vowel["duration"]-length
            vowel["duration"] = length
            notes[i]["duration"] -= shift
            for item in (notes[i+1],next_vowel):
                item["start"] -= shift
                item["duration"] += shift
            c["start"] -= shift
            for curve in perf["pitchCurves"]:
                if curve["targetNoteId"]==notes[i+1]["id"]:
                    for point in curve["points"]:
                        point["at"] -= shift
    return encode(data)


def engine(name):
    return flags(name)+["--short-s-curve","--short-u-resonance","--short-u-balance"]


def edited():
    data = json.loads(score())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "ささのは、su cosa"
    unit = lyrics["units"][5]
    unit.update(text="co",pronunciation="co")
    unit["phonetics"][0]["symbols"] = ["k","o"]
    for track in data["tracks"]:
        track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][11]["symbol"] = "o"
    return encode(data)


def verify(root):
    root.mkdir(parents=True)
    source = score()
    (root/"duet.ostf").write_bytes(source)
    (root/"edit.ostf").write_bytes(edited())
    rows = []
    for name in ("extended","compact"):
        old,new = root/(name+"-old"),root/(name+"-new")
        cmd = engine(name)+["--linked-s-release"]
        run(source,old,cmd[:-1],strict=True,mix=True)
        run(source,new,cmd,strict=True,mix=True)
        for voice in (0,1):
            ref,prior,points = previous(old,voice)
            job,raw,states = previous(new,voice)
            assert ref["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
            assert points==states
            for field in ("pcm","notes","phonemes","pitchCurves","sourceSha256"):
                assert ref[field]==job[field]
            a,b = samples(prior),samples(raw)
            origin = job["pcm"]["startFrame"]
            cursor = 0
            for k,frame in ((2,17600),(12,55280)):
                c = job["phonemes"][k]
                assert c["symbol"]=="s" and c["startFrame"]==frame
                e = frame-origin
                assert a[cursor:e-288]==b[cursor:e-288]
                assert a[e-1]==b[e-1] and max(map(abs,b[e-288:e]))<=max(map(abs,a[e-432:e]))
                cursor = e
                def difference(x):
                    return db(x[e:e+144])-db(x[e-144:e])
                before,after = difference(a),difference(b)
                assert abs(after)<=abs(before)
                if before<=0:
                    assert a[e-288:e]==b[e-288:e]
                print(name,voice,frame,round(before,3),round(after,3),flush=True)
                rows.append(dict(singer=name,voice=voice,frame=frame,beforeDb=before,afterDb=after))
                for j in (k-1,k):
                    part = suffix(job,states[j],j)
                    answer = render(part,job["capabilities"],PROFILES[name])
                    assert answer["checkpoints"]==states[j:]
                    assert base64.b64decode(answer["audio"])==raw[2*(states[j]["frame"]-origin):]
            assert a[cursor:]==b[cursor:]
            compare(root/f"{name}-{voice}.wav",(a,b))
        compare(root/f"{name}-mix.wav",[read_stem(p/"mix.wav") for p in (old,new)])
        reports = run(edited(),root/(name+"-edit"),cmd,strict=True,mix=True,reuse=new)
        print([r["mode"] for r in reports],flush=True)
        assert [r["mode"] for r in reports]==["partial","partial"]
        run(edited(),root/(name+"-fresh"),cmd,strict=True,mix=True)
        for voice in (0,1):
            assert previous(root/(name+"-edit"),voice)==previous(root/(name+"-fresh"),voice)
        assert (root/(name+"-edit")/"mix.wav").read_bytes()==(root/(name+"-fresh")/"mix.wav").read_bytes()
    assert sum(r["beforeDb"]>r["afterDb"] for r in rows)>=3
    (root/"measurements.json").write_bytes(encode(rows))


if __name__=="__main__":
    verify(Path(sys.argv[1]))
