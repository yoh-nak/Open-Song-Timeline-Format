"""A 16-syllable Japanese and Spanish duet with repeating four-note phrases."""
import json
from pathlib import Path
import secrets
import sys

from check_low_no import (PROFILES, blind, check_pack, check_page, command, db,
                          encode, page, previous, ridge, run, samples, score)
from check_upper_o import CASES, take


def song(edit=False):
    data = json.loads(score())
    lyrics = data["lyrics"]
    text = "かぜのね、なみのね、mi camino, tu camino"
    data["song"]["title"] = lyrics["phrases"][0]["text"] = text
    data["timeline"]["tempoChanges"] = [dict(at=0,bpm=100),dict(at=3840,bpm=125)]
    syllables = "ka ze no ne na mi no ne mi ka mi no tu ka mi no".split()
    lyrics["units"], lyrics["alignments"] = [], []
    for i,ipa in enumerate(syllables):
        unit = dict(id=f"unit.{i}",phraseId=lyrics["phrases"][0]["id"],
                    text="かぜのねなみのね"[i] if i<8 else ("ca" if ipa=="ka" else ipa),
                    pronunciation="カゼノネナミノネ"[i] if i<8 else ipa,
                    phonetics=[dict(language="ja" if i<8 else "es",alphabet="ipa",symbols=list(ipa))])
        lyrics["units"].append(unit)
    for voice,track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        clip["duration"], clip["notes"] = 6240, []
        perf.update(noteIds=[],phonemeEvents=[],pitchCurves=[])
        for i,ipa in enumerate(syllables):
            note = f"{track['id']}.{i}"
            unit = f"unit.{i}"
            at = 360*i + (480 if i>=8 else 0)
            pitch = (69,72,74,72)[i%4] - 12*voice
            if edit and not voice and i==14:
                pitch -= 1
            clip["notes"].append(dict(id=note,pitch=pitch,start=at,duration=360))
            perf["noteIds"].append(note)
            lyrics["alignments"].append(dict(id="link."+note,voiceId=perf["voiceId"],
                                             noteIds=[note],unitIds=[unit]))
            for k,symbol in enumerate(ipa):
                length = (360 if i in (7,15) else 264) if k else 96
                perf["phonemeEvents"].append(dict(id=f"{note}.p{k}",noteId=note,unitId=unit,
                    alphabet="ipa",symbol=symbol,start=at if k else at-96,duration=length))
    return encode(data)


def engine(name):
    cmd = command(name)+["--low-no-balance","--upper-o","--upper-no"]
    cmd[1] = str(Path(__file__).with_name("continuous.py").resolve())
    return cmd


def measure(old, new, name):
    ref, before, _ = previous(old,0)
    job, after, _ = previous(new,0)
    assert previous(old,1)[1] == previous(new,1)[1]
    for field in ("sourceSha256","notes","phonemes","pitchCurves","pcm","units","alignments"):
        assert ref[field] == job[field]
    assert job["pcm"]["startFrame"] == 25920 and len(after) == 170400*2
    phones = job["phonemes"]
    assert [phones[15]["endFrame"],phones[16]["startFrame"],phones[17]["startFrame"]] == [115200,124416,126720]
    assert [p["startFrame"] for p in previous(new,1)[0]["phonemes"]] == [p["startFrame"] for p in phones]
    rows = []
    for i in (5,8,10,14):
        p = phones[2*i+1]
        assert p["symbol"] == "i"
        s,e = p["startFrame"]-25920,p["endFrame"]-25920
        a,b = samples(before)[s:e],samples(after)[s:e]
        hz = 440*2**((job["notes"][i]["midi"]-69)/12)
        peaks = [ridge(x[1440:4320],hz,hz) for x in (a,b)]
        row = dict(name=name,unit=i,before=db(a),after=db(b),peaksHz=peaks)
        rows.append(row)
        print(row,flush=True)
        if i!=8:
            assert 1 < db(b)-db(a) < 3
        else:
            assert abs(db(b)-db(a)) < 1
        assert all(abs(f-hz)<12 for f in peaks)
    return rows


def same(a,b):
    for voice in (0,1):
        assert previous(a,voice)==previous(b,voice)
    assert (a/"mix.wav").read_bytes()==(b/"mix.wav").read_bytes()


def verify(root):
    root.mkdir(parents=True)
    data, edit = song(), song(True)
    (root/"duet.ostf").write_bytes(data)
    (root/"edit.ostf").write_bytes(edit)
    rows = []
    for name in PROFILES:
        old,new = root/(name+"-base"),root/(name+"-revised")
        cmd = engine(name)
        run(data,old,cmd,strict=True,mix=True)
        cmd += ["--close-support","--short-close-support","--front-i"]
        run(data,new,cmd,strict=True,mix=True)
        rows.extend(measure(old,new,name))
        partial,fresh = root/(name+"-partial"),root/(name+"-fresh")
        reports = run(edit,partial,cmd,strict=True,mix=True,reuse=new)
        assert [r["mode"] for r in reports] == ["partial","reused"]
        run(edit,fresh,cmd,strict=True,mix=True)
        same(partial,fresh)
        if name=="compact":
            swap = root/"switched"
            reports = run(data,swap,cmd,strict=True,mix=True,reuse=root/"extended-revised")
            assert [r["mode"] for r in reports] == ["full","full"]
            same(swap,new)
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=170400)
    check_pack(root,CASES,reader=take,frames=170400)
    check_page(root,CASES,frames=170400)


if __name__=="__main__":
    verify(Path(sys.argv[1]))
