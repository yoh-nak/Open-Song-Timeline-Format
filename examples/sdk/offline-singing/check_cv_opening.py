"""Measure consonant openings that straddle a note onset."""
import json
import math
from pathlib import Path
import sys
import struct
import wave
from tempfile import TemporaryDirectory

from check_gap_vowels import HERE, source, rms, samples
from negotiate import run
from ostf_sdk import validate_core_vocal_references

CASES = [(midi,c,v) for midi in (60,67,72) for v in "ai" for c in "mns"]


def score(cases=CASES):
    doc = json.loads(source([(key,v) for key,_,v in cases]))
    clip = doc["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    lyrics = doc["lyrics"]
    lyrics["alignments"] = lyrics["alignments"][1::2]
    lyrics["units"] = lyrics["units"][1::2]
    clip["notes"] = clip["notes"][1::2]
    phones = []
    for i,(key,c,v) in enumerate(cases):
        t = i*1536
        unit = lyrics["units"][i]
        unit.update(text=c+v, pronunciation=c+v)
        unit["phonetics"][0]["symbols"] = [c,v]
        clip["notes"][i].update(start=t+120, duration=1224)
        onset, vowel = perf["phonemeEvents"][3*i+1:3*i+3]
        onset.update(symbol=c,start=t,duration=240)
        vowel.update(symbol=v,start=t+240,duration=1104)
        phones.extend((onset,vowel))
    perf["phonemeEvents"] = phones
    lyrics["phrases"][0]["text"] = " ".join(u["text"] for u in lyrics["units"])
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def trial(root, singer, flags, mode):
    command = [sys.executable,"-B",str(HERE/"continuous.py"),"--glottal","--nasal-m","--nasal-n",
               "--singer",singer]+flags
    out = root/singer/mode
    run(score(),out,command,strict=True,start_frame=0)
    return samples(out)


def metrics(data,i):
    edge = i*38400+6000
    ref = rms(data[edge+2880:edge+4800])
    return [round(20*math.log10(max(1,rms(data[edge+a*48:edge+b*48]))/ref),2)
            for a,b in [(-60,-30),(-10,0),(0,10),(10,20),(20,40)]]


def compare(root, singer):
    import base64
    import continuous
    from check_nasal_slope import local_pitch
    from check_stop_ending import suffix
    from reuse import previous

    folder = root/singer
    a,b = [samples(folder/m) for m in ("before","after")]
    before,_,_ = previous(folder/"before",0)
    job,pcm,states = previous(folder/"after",0)
    assert before["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    for field in ("notes","phonemes","pitchCurves","units","pcm"):
        assert before[field] == job[field]
    last = 0
    rows = []
    pitch = []
    for i,(key,c,v) in enumerate(CASES):
        edge = i*38400+6000
        left,right = edge+240,edge+1920
        assert a[last:left] == b[last:left]
        last = right
        x,y = metrics(a,i),metrics(b,i)
        assert x[3] >= y[3] and y[3] <= 1.7
        if x[3] < 1.5:
            assert a[left:right] == b[left:right]
        for t in (15,25,35):
            p,q = (local_pitch(z,edge+t*48,key) for z in (a,b))
            if p is not None and q is not None:
                pitch.append(abs(p-q))
        rows.append(dict(midi=key,syllable=c+v,before=x,after=y,changed=a[left:right]!=b[left:right]))
    assert a[last:] == b[last:]
    print(singer, sum(r["changed"] for r in rows), "changed, pitch comparisons",len(pitch),max(pitch),flush=True)
    (folder/"levels.json").write_text(json.dumps(rows,indent=2),"utf8")
    assert len(pitch) == 54 and max(pitch) < .1
    # Resume on the first corrected MIDI 67 vowel without its consonant PCM.
    case = next(i for i,r in enumerate(rows) if r["midi"]==67 and r["changed"])
    idx = case*2+1
    assert states[idx]["frame"] == case*38400+6000
    part = suffix(job,states[idx],idx)
    result = continuous.render(part,job["capabilities"],continuous.PROFILES[singer])
    assert base64.b64decode(result["audio"]) == pcm[2*states[idx]["frame"]:]
    assert result["checkpoints"] == states[idx:]
    for label,data in (("before",a),("after",b)):
        gain = 2200/rms(data)
        with wave.open(str(folder/(label+"-matched.wav")),"wb") as stream:
            stream.setparams((1,2,48000,0,"NONE","NONE"))
            stream.writeframes(struct.pack(f"<{len(data)}h",*(round(x*gain) for x in data)))


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    (root/"syllables.ostf").write_bytes(score())
    for singer in ("extended","compact-wide"):
        trial(root,singer,[],"before")
        trial(root,singer,["--delayed-vowel-balance"],"after")
        compare(root,singer)


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
