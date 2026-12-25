"""Compare the central harmonics of short vowels to a held-tract control."""
from pathlib import Path
import json
import math
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_curved_vowels import FLAGS, MS, cast, contour, negotiate, rms, synth
from check_tuned_vowels import harmonic_shape


def caps(enabled):
    cmd = cast("extended")["default"]+FLAGS+["--curved-vowel-level"]
    if enabled:
        cmd.append("--curved-vowel-core")
    return negotiate.exchange(cmd,dict(protocol=negotiate._VERSION,operation="capabilities"))


def pair(text,midi,ms,depth):
    job = contour(midi,ms,depth)
    for key in ("phonemes","notes","pitchCurves","units"):
        job[key] = job[key][:2]
    job["pcm"]["frameCount"] = 2*ms*MS
    for event,symbol in zip(job["phonemes"],text,strict=True):
        event["symbol"] = symbol
    return job


def color(x,n,midi):
    center = n//2
    width = min(8*MS,n//4)
    return harmonic_shape(x[center-width:center+width],440*2**((midi-69)/12))


def difference(x,n,midi,ref):
    return .5*sum(abs(a-b) for a,b in zip(color(x,n,midi),color(ref,n,midi)))


def edge(x,n):
    left,right = (rms(x[k:k+6*MS]) for k in (n-6*MS,n))
    return abs(20*math.log10(right/left))


def guards():
    dry,wet = caps(False),caps(True)
    for case in ("late","gap","same","unit","long","brief","step","bare"):
        j = pair("aa" if case=="same" else "ai",69,{"long":60,"brief":12}.get(case,32),50)
        left,right = j["phonemes"]
        if case=="late":
            j["pitchCurves"][1]["points"][0]["frame"]+=1
        if case=="gap":
            left["endFrame"]-=1
        if case=="unit":
            right["unit_id"]=left["unit_id"]
        if case=="step":
            j["pitchCurves"][0]["interpolation"]="step"
        if case=="bare":
            j["pitchCurves"]=[]
        assert synth(j,dry)==synth(j,wet),case
    print("eight bypasses PASS",flush=True)


def matrix(root):
    dry,wet = caps(False),caps(True)
    assert dry["timing"]==wet["timing"] and wet["curvedVowelCore"]
    rows = []
    for midi in (60,69,76):
        for text in ("ai","ie","eo","oɯ","ɯa"):
            for ms in (20,32,48):
                n = ms*MS
                for depth in (-50,50):
                    j = pair(text,midi,ms,depth)
                    x,old = synth(j,dry)
                    y,states = synth(j,wet)
                    ref,_ = synth(pair(text[0]*2,midi,ms,depth),dry)
                    assert x[n:]==y[n:] and old==states
                    shape = dict(j["pcm"],startFrame=n,frameCount=n)
                    z,rs = synth(dict(j,pcm=shape,phonemes=j["phonemes"][1:],resume=states[1]),wet)
                    assert z==y[n:] and rs==states[1:]
                    rows.append(dict(midi=midi,text=text,ms=ms,depth=depth,
                                     dry=difference(x,n,midi,ref),wet=difference(y,n,midi,ref),
                                     edgeDelta=edge(y,n)-edge(x,n),peak=max(map(abs,y)),
                                     level=20*math.log10(rms(y[:n])/rms(x[:n]))))
        print(midi,len(rows),sum(r["wet"]<r["dry"] for r in rows),
              max(r["edgeDelta"] for r in rows),max(abs(r["level"]) for r in rows),flush=True)
    assert all(r["wet"]<r["dry"] and abs(r["edgeDelta"])<.1 and abs(r["level"])<1.1
               and r["peak"]<32767 for r in rows)
    (root/"color.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2),"utf8")


def duet(root):
    from check_tuned_vowels import vowel_score
    from xsampa_host import render
    score = vowel_score()
    score["timeline"]["tempoChanges"][1]["at"] = 1088
    for track in score["tracks"]:
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        tick = 0
        for i,(note,event,curve,length) in enumerate(zip(
                clip["notes"],perf["phonemeEvents"],perf["pitchCurves"],(64,64,32,32,288),strict=True)):
            note.update(start=tick,duration=length)
            event.update(start=tick,duration=length)
            a = 50 if i%2 else -50
            curve.update(interpolation="linear",points=[
                dict(at=tick,value=a),dict(at=tick+length,value=-a)])
            tick += length
        clip["duration"] = tick
    source = json.dumps(score,ensure_ascii=False).encode()
    (root/"phrase.ostf").write_bytes(source)
    opts = cast("extended")
    opts["default"].extend(FLAGS+["--curved-vowel-level"])
    for name,prior in (("dry",None),("wet","dry"),("fresh",None)):
        if name=="wet":
            opts["default"].append("--curved-vowel-core")
        reports,audit = render(source,root/name,pitch_plan=True,**opts,
                               reuse=root/prior if prior else None)
        assert not audit["diagnostics"] and len(audit["conversions"])==10
        assert [e["startFrame"] for e in audit["eventLinks"]["voice.lead"]] == [23040,24576,26112,27712,29312]
        if name=="wet":
            assert [r["mode"] for r in reports]==["full","reused"]
    for f in ("0.wav","1.wav","mix.wav"):
        data = (root/"wet"/f).read_bytes()
        assert data==(root/"fresh"/f).read_bytes()
        assert (data==(root/"dry"/f).read_bytes())==(f=="1.wav")
    readings = []
    for name in ("dry","wet"):
        with wave.open(str(root/name/"0.wav"),"rb") as w:
            frames = w.getnframes()
            x = struct.unpack(f"<{frames}h",w.readframes(frames))
        gain = 2200/rms(x)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(x)}h",*(round(v*gain) for v in x)))
        readings.append(x)
        print(name,frames,[round(edge(x,k),3) for k in (1536,3072,4672,6272)],flush=True)
    assert readings[0][6272:]==readings[1][6272:]


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    guards()
    matrix(root)
    duet(root)
    print("curved core PASS")


if __name__=="__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
