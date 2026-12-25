"""Phrase-specific vibrato buildup on short nuclei and long vowels."""
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from check_gap_vowels import HERE, render, rms, source
from check_phrase_depth import cents
from ostf_sdk import validate_core_vocal_references

# Each note extends 40 ticks past its vowel. The rest before /s/ is 25 ms.
CASES = [("brief", 672, 100), ("shortEarly", 960, 100), ("shortLate", 960, 360),
         ("early", 1536, 100), ("late", 1536, 360), ("inherit", 1536, None),
         ("written", 1536, 100)]
FLAG = "--phrase-vibrato-onset-ms"


def score():
    doc = json.loads(source([(72,"o")]*len(CASES)))
    clip = doc["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    lyrics = doc["lyrics"]
    template, = lyrics["phrases"]
    lyrics["phrases"] = []
    clip["duration"] = doc["timeline"]["duration"] = 2304*len(CASES)
    doc["timeline"]["sections"][0]["duration"] = clip["duration"]
    for i,(phrase,length,_) in enumerate(CASES):
        start = 2304*i
        lyrics["phrases"].append(dict(template, id=phrase, text="o sa"))
        for unit in lyrics["units"][2*i:2*i+2]:
            unit["phraseId"] = phrase
        first, second = clip["notes"][2*i:2*i+2]
        first.update(start=start, duration=length+40)
        second.update(start=start+length+160)
        vowel, pickup, syllable = perf["phonemeEvents"][3*i:3*i+3]
        vowel.update(start=start, duration=length)
        pickup.update(start=start+length+48)
        syllable.update(start=second["start"])
        if phrase == "written":
            perf["pitchCurves"].append(dict(id="bend", targetNoteId=first["id"],
                unit="cents", interpolation="linear",
                points=[dict(at=start+t,value=v) for t,v in [(0,100),(400,100),(1000,0)]]))
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def check_motion(job):
    from unittest.mock import patch
    import continuous

    caps = job["capabilities"]
    original = continuous._vibrato_cents
    first = {}

    def trace(frame, *args, **kwargs):
        amount = original(frame, *args, **kwargs)
        if amount:
            first.setdefault(frame//57600, frame%57600)
        return amount

    with patch.object(continuous, "_vibrato_cents", trace):
        continuous.render(job, caps, continuous.EXTENDED)
    assert first == {i: (ms or 240)*48+1 for i,(name,_,ms) in enumerate(CASES)
                     if name not in ("brief","written")}, first
    bad = dict(caps, phraseVibratoOnsetMs={"missing": 120})
    try:
        continuous.render(dict(job, capabilities=bad), bad, continuous.EXTENDED)
    except ValueError as exc:
        assert "unknown vibrato onset phrase" in str(exc)
    else:
        raise AssertionError("unknown onset phrase accepted")


def verify(root):
    root.mkdir(parents=True, exist_ok=True)
    raw = score()
    (root/"onsets.ostf").write_bytes(raw)
    flags = ["--vibrato","--nucleus-vibrato","--vibrato-rate","5","--vibrato-onset-ms","240"]
    overrides = [v for name,_,ms in CASES if ms for v in (FLAG,name,str(ms))]
    for args in ([FLAG,"early","99"],[FLAG,"early","361"],[FLAG,"early","125.5"],
                 [FLAG,"early","150",FLAG,"early","200"],["--legato","--vibrato-join",*overrides]):
        proc = subprocess.run([sys.executable,"-B",str(HERE/"continuous.py"),"--glottal",*flags,*args],
                              input=b"",capture_output=True)
        assert proc.returncode == 2 and b"phrase" in proc.stderr
    straight = render(raw,root/"straight","extended",flags+["--vibrato-depth","0"])
    default = render(raw,root/"default","extended",flags)
    varied = render(raw,root/"varied","extended",flags+overrides)
    jobs = [json.loads((root/name/"0.request.json").read_bytes()) for name in ("default","varied")]
    check_motion(jobs[1])
    assert jobs[0]["capabilities"]["engineId"] != jobs[1]["capabilities"]["engineId"]
    for key in ("notes","pitchCurves","phonemes","units","pcm"):
        assert jobs[0][key] == jobs[1][key]
    for i,(name,length,ms) in enumerate(CASES):
        start = 57600*i
        end = start+length*25
        assert not any(varied[end:end+1200])
        assert default[end:start+57600] == varied[end:start+57600]
        if name in ("brief","written"):
            assert straight[start:end] == varied[start:end] == default[start:end]
            continue
        if ms is None:
            assert default[start:end] == varied[start:end]
        onset = 48*(ms or 240)
        delta = next(t for t in range(end-start) if straight[start+t] != varied[start+t])
        assert onset < delta < onset+960, (name,delta)
        values = [cents(varied,start+t) for t in range(720,end-start-720,480)]
        print(name, "first PCM delta ms", round(delta/48,3), "peak cents", round(max(map(abs,values)),3))
    for name,data in (("default",default),("varied",varied)):
        gain = 2200/rms(data)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(data)}h",*(round(x*gain) for x in data)))


if __name__ == "__main__":
    if len(sys.argv)==2:
        verify(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            verify(Path(tmp))
