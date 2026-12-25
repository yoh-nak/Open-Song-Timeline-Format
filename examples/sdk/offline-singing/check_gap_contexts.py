"""Compare timed short rests before nasal pickups and directly attacked vowels."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import math
import struct
import wave
from check_gap_vowels import source, render, rms, samples
from ostf_sdk import validate_core_vocal_references

CONTEXTS = ["m","n","a","early-a"]
GAPS = (12,48,68,77,96)
NOTES = [(55,"o"),(60,"e"),(67,"ɯ")]


def score(context):
    raw = json.loads(source(NOTES*len(GAPS)))
    clip = raw["tracks"][0]["clips"][0]
    events = clip["vocalPerformances"][0]["phonemeEvents"]
    units = raw["lyrics"]["units"]
    phones = [context,"a"] if context in ("m","n") else ["a"]
    for i in range(len(NOTES)*len(GAPS)):
        gap = GAPS[i//len(NOTES)]
        start = i*1536
        first, pickup, second = events[3*i:3*i+3]
        unit = units[2*i+1]
        unit["text"] = unit["pronunciation"] = "".join(phones)
        unit["phonetics"][0]["symbols"] = phones
        if len(phones) == 2:
            pickup.update(symbol=context,start=start+800+gap,duration=160-gap)
        else:
            # Identical phoneme gates, with the first note either ending at
            # release or extending slightly into the written silence.
            clip["notes"][2*i]["duration"] = 800+(8 if context=="early-a" else 0)
            second.update(start=start+800+gap,duration=544-gap)
            clip["notes"][2*i+1].update(start=second["start"],duration=second["duration"])
    if len(phones)==1:
        del events[1::3]
    raw["lyrics"]["phrases"][0]["text"] = " ".join(u["text"] for u in units)
    data = json.dumps(raw,ensure_ascii=False).encode()
    validate_core_vocal_references(data,len(data))
    return data


def level(data,end):
    return 20*math.log10(rms(data[end-480:end])/rms(data[end-2880:end-960]))


def compare(root):
    # Same audio gates, with eight ticks of additional notated duration only.
    aligned, early = [samples(root/(name+"-after")) for name in ("a","early-a")]
    assert aligned == early
    for label in ("before","after"):
        data = samples(root/("early-a-"+label))[:6*38400]
        gain = 2400/rms(data)
        normalized = [round(x*gain) for x in data]
        assert max(map(abs,normalized)) <= 32767
        with wave.open(str(root/(label+"-matched.wav")),"wb") as stream:
            stream.setparams((1,2,48000,len(data),"NONE","NONE"))
            stream.writeframes(struct.pack("<230400h",*normalized))


def check(root, contexts):
    root.mkdir(parents=True,exist_ok=True)
    for context in contexts:
        raw = score(context)
        (root/f"{context}.ostf").write_bytes(raw)
        flags = ["--nasal-m","--nasal-n"]
        dry = render(raw,root/(context+"-before"),"extended",flags)
        wet = render(raw,root/(context+"-after"),"extended",flags+["--gap-vowel-balance"])
        assert len(dry) == len(wet)
        for name in ("before","after"):
            job = json.loads((root/(context+"-"+name)/"0.request.json").read_bytes())
            assert not job["unsupported"]
            if name == "after":
                assert job["capabilities"]["gapVowelBalance"]
        previous = 0
        for j,gap in enumerate(GAPS):
            changes = []
            for k in range(len(NOTES)):
                i = j*len(NOTES)+k
                end = i*38400+20000
                assert dry[previous:end-960] == wet[previous:end-960]
                for data in (dry,wet):
                    assert not any(data[end-1:end+gap*25])
                    assert any(data[end+gap*25:end+gap*25+480])
                changes.append([round(level(data,end),2) for data in (dry,wet)])
                if gap*25 >= 1920:
                    assert dry[end-960:end] == wet[end-960:end]
                previous = end
            if gap == 48:
                lo, hi = zip(*changes)
                assert max(hi)-min(hi) < max(lo)-min(lo)
            print(context,gap,changes,flush=True)
        assert dry[previous:] == wet[previous:]
    if {"a","early-a"} <= set(contexts):
        compare(root)


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]),sys.argv[2:] or CONTEXTS)
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp),CONTEXTS)
