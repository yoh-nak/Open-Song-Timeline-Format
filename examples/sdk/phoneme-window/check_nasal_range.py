"""Compare nasal openings at fixed phoneme boundaries across three note offsets."""
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HOST = Path(__file__).resolve().parent.parent/"offline-singing"
sys.path.insert(0,str(HOST))
from check_cv_opening import score, samples, rms, run, validate_core_vocal_references
from timed_notation import transcribe
from xsampa_host import render

CASES = [(key,c,delay) for key in (60,67,69,70,71,72,73,74)
         for c in "mn" for delay in (24,72,168)]
STEP = 672
EDGE = 240


def sources():
    doc = json.loads(score([(key,c,"a") for key,c,_ in CASES]))
    clip = doc["tracks"][0]["clips"][0]
    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    units = doc["lyrics"]["units"]
    for i,(_,c,delay) in enumerate(CASES):
        t = i*STEP
        clip["notes"][i].update(start=t+EDGE-delay,duration=360+delay)
        phones[2*i].update(start=t,duration=EDGE)
        phones[2*i+1].update(start=t+EDGE,duration=360)
        language = ("ja","en","es")[i%3]
        units[i]["phonetics"][0]["language"] = language
        if language == "ja":
            units[i].update(text="ま" if c=="m" else "な",pronunciation="マ" if c=="m" else "ナ")
    doc["lyrics"]["phrases"][0]["text"] = " ".join(u["text"] for u in units)
    length = STEP*len(CASES)
    doc["timeline"]["duration"] = clip["duration"] = length
    doc["timeline"]["sections"][0]["duration"] = length
    xs, errors = transcribe(doc,[u["id"] for u in units],"ipa","xsampa")
    assert not errors and xs["lyrics"] == doc["lyrics"]
    assert transcribe(xs,[u["id"] for u in units],"xsampa","ipa") == (doc,[])
    raw = [json.dumps(value,ensure_ascii=False).encode() for value in (doc,xs)]
    for data in raw:
        validate_core_vocal_references(data,len(data))
    return raw


def generate(root, modes):
    render_pair(root,modes,sources(),len(CASES))


def render_pair(root, modes, inputs, count):
    ipa,xs = inputs
    root.mkdir(exist_ok=True,parents=True)
    (root/"ipa.ostf").write_bytes(ipa)
    (root/"xsampa.ostf").write_bytes(xs)
    for singer in ("extended","compact-wide"):
        cmd = [sys.executable,"-B",str(HOST/"continuous.py"),"--glottal","--nasal-m",
               "--nasal-n","--singer",singer,"--delayed-vowel-balance"]
        for mode in modes:
            out = root/singer/mode
            flags = cmd+([] if mode=="before" else ["--delayed-nasal-release"])
            if mode=="xsampa":
                reports,audit = render(xs,out,flags,start_frame=0)
                assert reports and len(audit["conversions"])==2*count
            else:
                run(ipa,out,flags,strict=True,start_frame=0)
            print(singer,mode,flush=True)


def levels(data,i):
    e = (i*STEP+EDGE)*25
    def level(a,b):
        return 20*math.log10(max(1,rms(data[e+a*48:e+b*48])))
    ref = level(60,100)
    return [round(level(a,b)-ref,2) for a,b in ((-60,-30),(-15,-5),(-10,0),(0,10),(10,20))]


def compare(root):
    import base64
    import struct
    import wave
    import continuous
    from check_stop_ending import suffix
    from reuse import previous

    voices = []
    for singer in ("extended","compact-wide"):
        folder = root/singer
        a,b,z = [samples(folder/m) for m in ("before","after","xsampa")]
        assert b == z and len(b) == 805080
        voices.append(b)
        dry,_,_ = previous(folder/"before",0)
        job,pcm,states = previous(folder/"after",0)
        other,other_pcm,other_states = previous(folder/"xsampa",0)
        assert pcm == other_pcm and states == other_states
        assert dry["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        for field in ("units","notes","phonemes","pitchCurves","pcm"):
            assert dry[field] == job[field] == other[field]
        units = json.loads((root/"ipa.ostf").read_bytes())["lyrics"]["units"]
        assert job["units"] == sorted(units,key=lambda u:u["id"])
        rows = []
        last = 0
        for i,(key,c,delay) in enumerate(CASES):
            edge = (i*STEP+EDGE)*25
            assert job["notes"][i]["startFrame"] == edge-delay*25
            assert job["phonemes"][2*i+1]["startFrame"] == edge
            assert a[last:edge-1152] == b[last:edge-1152]
            last = edge-1
            changed = a[edge-1152:edge] != b[edge-1152:edge]
            x,y = levels(a,i),levels(b,i)
            assert x[2] >= y[2] >= -.6
            if key <= 67:
                assert not changed
            if key == 74 and c == "n":
                assert x[2] > 3 and y[2] < (2.1 if delay == 24 else 1.5)
            rows.append(dict(midi=key,phone=c,delayMs=delay*25/48,before=x,after=y,changed=changed))
        assert a[last:] == b[last:]
        # Resume at the final /n/ and at its vowel without the nasal PCM.
        for idx in (len(states)-2,len(states)-1):
            frame = states[idx]["frame"]
            assert frame == (len(CASES)-1)*STEP*25 + (idx%2)*EDGE*25
            partial = suffix(job,states[idx],idx)
            result = continuous.render(partial,job["capabilities"],continuous.PROFILES[singer])
            assert base64.b64decode(result["audio"]) == pcm[2*frame:]
            assert result["checkpoints"] == states[idx:]
        (folder/"levels.json").write_text(json.dumps(rows,indent=2),"utf8")
        maxima = [max(r["after"][2] for r in rows[j::3]) for j in range(3)]
        print(singer,len(b),sum(r["changed"] for r in rows),maxima,flush=True)
        assert maxima[0] <= 2.41 and max(maxima[1:]) <= 1.8
        # Last six notes are the MIDI 74 pair at all three offsets.
        for label,data in (("before",a),("after",b)):
            pair = data[(len(CASES)-6)*STEP*25:]
            gain = 2200/rms(pair)
            with wave.open(str(folder/(label+"-matched.wav")),"wb") as stream:
                stream.setparams((1,2,48000,0,"NONE","NONE"))
                stream.writeframes(struct.pack(f"<{len(pair)}h",*(round(v*gain) for v in pair)))
    assert voices[0] != voices[1]


def check(root):
    generate(root,("before","after","xsampa"))
    compare(root)


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
