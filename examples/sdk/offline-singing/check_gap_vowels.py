"""Measure vowel releases at five pitches before an identical 25 ms gap."""
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from negotiate import run
from ostf_sdk import validate_core_vocal_references

HERE = Path(__file__).resolve().parent
KEYS = [48,55,60,67,74]
CASES = [(k,v) for k in KEYS for v in "aiɯeou"]
FLAGS = ["--glottal","--phrase-dynamics","--soft-ending","--breath-release",
         "--gradual-release","--breath-tail","--early-breath-tail","--rest-dynamics",
         "--short-rest","--brief-gap-release"]


def source(cases):
    doc = json.loads((HERE/"mixed.ostf").read_bytes())
    doc["tracks"] = doc["tracks"][:1]
    lyrics = doc["lyrics"]
    lyrics["voices"] = lyrics["voices"][:1]
    lyrics["units"], lyrics["alignments"] = [], []
    clip = doc["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    perf["phonemeEvents"], perf["pitchCurves"] = [], []
    clip["notes"] = []
    duration = 1536*len(cases)
    clip.update(start=0,duration=duration)
    doc["timeline"].update(duration=duration,tempoChanges=[dict(at=0,bpm=120)],
                           sections=[dict(id="part",name="Test",start=0,duration=duration)])
    phrase = lyrics["phrases"][0]
    phrase["text"] = " ".join(v+" sa" for _,v in cases)
    for i,(key,vowel) in enumerate(cases):
        start = 1536*i
        for j,(text,phones,on,length) in enumerate(((vowel,[vowel],start,840),
                                                   ("sa",["s","a"],start+960,384))):
            uid,nid = f"u{i}.{j}",f"n{i}.{j}"
            clip["notes"].append(dict(id=nid,start=on,duration=length,pitch=key))
            lyrics["units"].append(dict(id=uid,phraseId=phrase["id"],text=text,
                pronunciation=text,phonetics=[dict(alphabet="ipa",symbols=phones)]))
            lyrics["alignments"].append(dict(id=f"link{i}.{j}",voiceId=perf["voiceId"],
                                               unitIds=[uid],noteIds=[nid]))
            if j:
                perf["phonemeEvents"].append(dict(id=f"s{i}",unitId=uid,alphabet="ipa",
                                                  symbol="s",start=on-112,duration=112))
            perf["phonemeEvents"].append(dict(id=f"v{i}.{j}",unitId=uid,noteId=nid,
                alphabet="ipa",symbol=phones[-1],start=on,duration=length if j else 800))
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def samples(folder):
    with wave.open(str(folder/"0.wav")) as w:
        assert w.getparams()[:3] == (1,2,48000)
        return struct.unpack(f"<{w.getnframes()}h",w.readframes(w.getnframes()))


def rms(x):
    return math.sqrt(sum(v*v for v in x)/len(x))


def levels(data,i):
    end = i*38400+20000
    assert not any(data[end:end+1200])
    ref = rms(data[end-2880:end-960])
    return [round(20*math.log10(rms(data[end-ms*48:end])/ref),3) for ms in (40,20,10,5)]


def render(raw,folder,singer,options):
    command = [sys.executable,"-B",str(HERE/"continuous.py"),"--singer",singer]+FLAGS+options
    run(raw,folder,command,strict=True,start_frame=0)
    return samples(folder)


def comparison(root, singer):
    # One complete row of six vowels on G3. Keep the same gain across vowels.
    for mode in ("before","after"):
        data = samples(root/f"{singer}-0"/mode)[6*38400:12*38400]
        gain = 2400/rms(data)
        output = [round(v*gain) for v in data]
        assert max(map(abs,output)) < 32768
        with wave.open(str(root/f"{singer}-{mode}.wav"),"wb") as w:
            w.setparams((1,2,48000,len(output),"NONE","NONE"))
            w.writeframes(struct.pack("<230400h",*output))


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    for singer in ("extended","compact-wide"):
        rows = []
        for group, cases in enumerate((CASES[:18],CASES[18:])):
            raw = source(cases)
            (root/f"{group}.ostf").write_bytes(raw)
            folder = root/f"{singer}-{group}"
            folder.mkdir()
            before = render(raw,folder/"before",singer,[])
            after = render(raw,folder/"after",singer,["--gap-vowel-balance"])
            assert len(before) == len(after)
            previous = 0
            for i,(key,vowel) in enumerate(cases):
                end = i*38400+20000
                assert before[previous:end-960] == after[previous:end-960]
                assert before[end-1] == after[end-1] == 0
                previous = end
                rows.append(dict(midi=key,vowel=vowel,before=levels(before,i),after=levels(after,i)))
            assert before[previous:] == after[previous:]
            print(singer,group,"PASS",flush=True)
        comparison(root,singer)
        (root/f"{singer}.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2),"utf8")
        for j,ms in enumerate((40,20,10,5)):
            spans = []
            for mode in ("before","after"):
                values = [row[mode][j] for row in rows]
                spans.append(round(max(values)-min(values),3))
            print(singer,ms,spans,flush=True)
            if ms == 10:
                assert spans[1] < spans[0]


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
