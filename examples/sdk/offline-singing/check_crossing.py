"""Two singers, three tempi and alternating nasal glides in a 24-syllable duet."""
import json
from pathlib import Path
import secrets
import sys

from check_low_no import (PROFILES, blind, check_pack, check_page, db, encode, page,
                          previous, ridge, run, samples, score)
from check_upper_o import CASES, take
from check_wind_path import engine, same

PITCHES = (65, 67, 69, 72, 69, 72, 74, 77,
           69, 67, 65, 62, 69, 67, 65, 60,
           69, 76, 69, 62, 69, 74, 66, 65)
GAPS = {4: 192, 8: 8, 12: 240, 16: 10, 18: 4, 20: 12, 22: 6}
GLIDES = (8, 16, 18, 20, 22)
FRAMES = 30*3936+24*3840+25*3840+480


def crossing(edit=False):
    data = json.loads(score())
    lyrics = data["lyrics"]
    text = "かぜのね、なみのね、mi camino, tu camino, ni me mira ni me nota"
    data["song"]["title"] = lyrics["phrases"][0]["text"] = text
    timeline = data["timeline"]
    timeline["tempoChanges"] = [dict(at=0,bpm=100),dict(at=4800,bpm=125),dict(at=8640,bpm=120)]
    timeline["duration"] = 15360
    timeline["sections"][-1]["duration"] = 11520
    for key in ("chords","scales"):
        data["harmony"][key][-1]["duration"] = 11520
    syllables = "ka ze no ne na mi no ne mi ca mi no tu ca mi no ni me mi ra ni me no ta".split()
    lyrics["units"], lyrics["alignments"] = [], []
    for i,syllable in enumerate(syllables):
        ipa = syllable.replace("c","k").replace("r","ɾ")
        unit = dict(id=f"unit.{i}",phraseId=lyrics["phrases"][0]["id"],
                    text="かぜのねなみのね"[i] if i<8 else syllable,
                    pronunciation="カゼノネナミノネ"[i] if i<8 else syllable.replace("c","k"),
                    phonetics=[dict(language="ja" if i<8 else "es",alphabet="ipa",symbols=list(ipa))])
        lyrics["units"].append(unit)
    for voice,track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        clip["duration"],clip["notes"] = 11520,[]
        perf.update(noteIds=[],phonemeEvents=[],pitchCurves=[])
        for i,pitch in enumerate(PITCHES):
            note = f"{track['id']}.{i}"
            unit = lyrics["units"][i]
            at = 480*i
            gap = GAPS.get(i+1,0)
            length = 384-gap if gap else 480
            if edit and not voice and i==20:
                pitch += 1
            clip["notes"].append(dict(id=note,pitch=pitch-12*voice,start=at,duration=length))
            perf["noteIds"].append(note)
            lyrics["alignments"].append(dict(id="link."+note,voiceId=perf["voiceId"],
                                             noteIds=[note],unitIds=[unit["id"]]))
            for k,symbol in enumerate(unit["phonetics"][0]["symbols"]):
                duration = (480 if i==23 else 384-gap) if k else 96
                perf["phonemeEvents"].append(dict(id=f"{note}.p{k}",noteId=note,unitId=unit["id"],
                    alphabet="ipa",symbol=symbol,start=at if k else at-96,duration=duration))
    return encode(data)


def command(name, revised):
    cmd = engine(name)+["--close-support","--short-close-support","--front-i","--rest-nasal-slide"]
    if revised:
        cmd += ["--gap-nasal-power","--gap-nasal-glide","--gap-nasal-rise","--gap-nasal-onset"]
    return cmd


def takes(root):
    root.mkdir(parents=True)
    data, edit = crossing(), crossing(True)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    for name in PROFILES:
        old, new = root/(name+"-base"), root/(name+"-revised")
        cmd = command(name,True)
        run(data,old,command(name,False),strict=True,mix=True)
        run(data,new,cmd,strict=True,mix=True)
        print(name,"pair",flush=True)
        partial, fresh = root/(name+"-partial"), root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        assert [r["mode"] for r in reports] == ["partial","reused"]
        run(edit,fresh,cmd,strict=True,mix=True)
        same(partial,fresh)
        print(name,"edit",reports[0]["resumedAt"],flush=True)


def frame(tick):
    # The 96 ticks of consonant lead time can belong to the previous tempo.
    return (30*min(tick,4800) + 24*max(0,min(tick,8640)-4800)
            + 25*max(0,tick-8640))


def check_voice(root, name, voice):
    ref, before, _ = previous(root/(name+"-base"),voice)
    job, after, _ = previous(root/(name+"-revised"),voice)
    for key in ("sourceSha256","units","alignments","notes","phonemes","pcm","tempos"):
        assert ref[key] == job[key]
    assert not job["unsupported"] and len(job["phonemes"]) == 48
    origin = job["pcm"]["startFrame"]
    a,b = samples(before),samples(after)
    assert origin == frame(864) and len(a) == len(b) == FRAMES
    assert a[:frame(4800-96)-origin] == b[:frame(4800-96)-origin]
    rows = []
    for k,note in enumerate(job["notes"]):
        consonant,vowel = job["phonemes"][2*k:2*k+2]
        tick = 960+480*k
        s,e = frame(tick-96),frame(tick)
        assert (consonant["startFrame"],consonant["endFrame"]) == (s,e)
        assert vowel["startFrame"] == note["startFrame"] == e
        stop = tick + (480 if k==23 else 384-GAPS.get(k+1,0))
        assert vowel["endFrame"] == frame(stop)
        if k in GAPS:
            left = job["phonemes"][2*k-1]["endFrame"]
            assert left == frame(tick-96-GAPS[k])
            assert not any(a[left-origin:s-origin]) and not any(b[left-origin:s-origin])
        if k not in GLIDES:
            continue
        source,target = [440*2**((p-69-12*voice)/12) for p in PITCHES[k-1:k+1]]
        width = 864 if voice else 576
        s,e = s-origin,e-origin

        def peaks(x):
            return [ridge(x[t:t+width],min(source,target),max(source,target))
                    for t in (s,(s+e-width)//2,e-width,e+480)]

        old,new = peaks(a),peaks(b)
        assert abs(new[0]-source) < abs(old[0]-source)
        assert all((v-u)*(target-source)>0 for u,v in zip(new[:2],new[1:3]))
        assert abs(new[3]/target-1) < .03
        left = job["phonemes"][2*k-1]["endFrame"]
        rows.append(dict(profile=name,voice=voice,unit=k,ipa=consonant["symbol"],
                         startFrame=s+origin,vowelFrame=e+origin,gapFrames=s+origin-left,
                         beforeHz=old,afterHz=new,beforeDb=db(a[s:e]),afterDb=db(b[s:e])))
    return rows


def verify(root):
    rows = []
    for name in PROFILES:
        same(root/(name+"-partial"),root/(name+"-fresh"))
        for voice in (0,1):
            rows.extend(check_voice(root,name,voice))
    assert len(rows)==20
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=FRAMES)
    check_pack(root,CASES,reader=take,frames=FRAMES)
    check_page(root,CASES,frames=FRAMES)


if __name__=="__main__":
    folder = Path(sys.argv[1])
    takes(folder)
    verify(folder)
