"""Check moving pitch across successive, separately articulated vowels."""
from copy import deepcopy
import json
import math
from pathlib import Path
import subprocess
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_tuned_vowels import MS, cast, negotiate, synth, rms, phrase, levels, wobble

FLAGS = ["--vowel-blend","--short-vowels","--vowel-level","--tuned-vowel-level"]


def capabilities(enabled):
    cmd = cast("extended")["default"]+FLAGS
    if enabled:
        cmd.append("--curved-vowel-level")
    return negotiate.exchange(cmd,dict(protocol=negotiate._VERSION,operation="capabilities"))


def contour(midi,ms,depth):
    job = phrase("ieoai",midi,ms,0)
    for i,c in enumerate(job["pitchCurves"]):
        start = c["points"][0]["frame"]
        amount = depth if i%2 else -depth
        c.update(interpolation="linear",points=[dict(frame=start,value=amount),
                                                dict(frame=start+ms*MS,value=-amount)])
    return job


def guards():
    dry,wet = capabilities(False),capabilities(True)
    for case in ("step","late","gap","same","static"):
        job = phrase("oo" if case=="same" else "oa",76,64,25)
        if case!="static":
            curve = job["pitchCurves"][0]
            curve.update(interpolation="step" if case=="step" else "linear")
            curve["points"].append(dict(frame=64*MS,value=-25))
        if case=="late":
            job["pitchCurves"][1]["points"][0]["frame"]+=1
        if case=="gap":
            job["phonemes"][0]["endFrame"]-=1
        assert synth(job,dry)==synth(job,wet),case
    # Adding a later bend to the incoming note must not change the prior vowel.
    job = contour(76,64,50)
    baseline,_ = synth(job,wet)
    future = deepcopy(job)
    future["pitchCurves"][1]["points"].insert(1,dict(frame=96*MS,value=-25))
    changed,_ = synth(future,wet)
    assert changed[:64*MS]==baseline[:64*MS] and changed!=baseline
    split = deepcopy(job)
    split["pitchCurves"][0]["points"].insert(1,dict(frame=32*MS,value=0))
    assert synth(split,wet)[0]==baseline
    print("five bypasses, future edit and collinear split PASS",flush=True)


def estimate(x,center,midi):
    period = 48000/(440*2**((midi-69)/12))
    def corr(lag):
        start = center-8*MS-lag//2
        a = x[start:start+16*MS]
        b = x[start+lag:start+lag+16*MS]
        return sum(u*v for u,v in zip(a,b))/math.sqrt(sum(u*u for u in a)*sum(v*v for v in b))
    scores = {k:corr(k) for k in range(round(period*.89),round(period*1.11)+1)}
    k = max(scores,key=scores.get)
    assert min(scores)<k<max(scores) and scores[k]>.75
    a,b,c = scores[k-1],scores[k],scores[k+1]
    lag = k+.5*(a-c)/(a-2*b+c)
    return 1200*math.log2(period/lag)


def matrix(root):
    dry,wet = capabilities(False),capabilities(True)
    assert dry["timing"]==wet["timing"] and wet["curvedVowelLevel"]
    rows = []
    for midi in (60,69,76):
        for ms in (48,64,96):
            for depth in (-50,50):
                job = contour(midi,ms,depth)
                x,old = synth(job,dry)
                y,states = synth(job,wet)
                assert old==states and max(map(abs,y))<32767
                n = ms*MS
                assert x[4*n:]==y[4*n:]
                for i in (1,2,3,4):
                    edge = i*n
                    assert x[edge-n:edge-30*MS]==y[edge-n:edge-30*MS]
                    a,b = (wobble(levels(z,edge)) for z in (x,y))
                    assert b<=a+1e-5
                    shift = 0.
                    if a!=b:
                        p,q = (estimate(z,edge-15*MS,midi) for z in (x,y))
                        shift = abs(p-q)
                    rows.append(dict(midi=midi,ms=ms,depth=depth,index=i,dry=a,wet=b,shift=shift))
                shape = dict(job["pcm"],startFrame=n,frameCount=4*n)
                resumed,rs = synth(dict(job,pcm=shape,resume=states[1],phonemes=job["phonemes"][1:]),wet)
                assert resumed==y[n:] and rs==states[1:]
        print(midi,len(rows),sum(r["dry"]>r["wet"] for r in rows),max(r["shift"] for r in rows),flush=True)
    assert any(r["dry"]-r["wet"]>.5 for r in rows)
    assert max(r["shift"] for r in rows)<.5
    (root/"bends.json").write_text(json.dumps(rows,indent=2),"utf8")


def duet(root):
    from check_tuned_vowels import vowel_score
    from xsampa_host import render
    score = vowel_score()
    score["timeline"]["tempoChanges"][1]["at"] = 1248
    clip = score["tracks"][0]["clips"][0]
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    for i,(note,curve) in enumerate(zip(clip["notes"],curves,strict=True)):
        a = 50 if i%2 else -50
        curve.update(interpolation="linear",points=[
            dict(at=note["start"],value=a),dict(at=note["start"]+note["duration"],value=-a)])
    original = json.dumps(score,ensure_ascii=False).encode()
    curves[-1]["points"].insert(1,dict(at=520,value=-8))
    edit = json.dumps(score,ensure_ascii=False).encode()
    (root/"phrase.ostf").write_bytes(original)
    (root/"edit.ostf").write_bytes(edit)
    opts = cast("extended")
    opts["default"].extend(FLAGS)
    for name,prior in (("dry",None),("wet","dry"),("edit","wet"),("fresh",None)):
        if name=="wet":
            opts["default"].append("--curved-vowel-level")
        source = original if name in ("dry","wet") else edit
        reports,audit = render(source,root/name,pitch_plan=True,**opts,
                               reuse=root/prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(name,modes,flush=True)
        assert not audit["diagnostics"] and len(audit["conversions"])==10
        assert [e["startFrame"] for e in audit["eventLinks"]["voice.lead"]] == [23040,26112,29184,31552,34752]
        if name=="wet":
            assert modes==["full","reused"]
        if name=="edit":
            assert modes==["partial","reused"]
    for f in ("0.wav","1.wav","mix.wav"):
        data = (root/"edit"/f).read_bytes()
        assert data==(root/"fresh"/f).read_bytes()
        assert (data==(root/"wet"/f).read_bytes())==(f=="1.wav")
    readings = []
    for name in ("dry","wet","edit"):
        with wave.open(str(root/name/"0.wav"),"rb") as w:
            frames = w.getnframes()
            x = struct.unpack(f"<{frames}h",w.readframes(frames))
        if name=="edit":
            assert x[:11712]==prior_pcm[:11712]
            continue
        prior_pcm = x
        gain = 2200/rms(x)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(x)}h",*(round(v*gain) for v in x)))
        readings.append([wobble(levels(x,k)) for k in (3072,6144,8512,11712)])
        print(name,frames,readings[-1],flush=True)
    assert all(a>=b for a,b in zip(*readings))
    subprocess.run(["node",str(Path(__file__).with_name("read_curved_vowels.mjs")),str(root)],check=True)


def short_comparison(root):
    job = contour(76,48,-50)
    for name,enabled in (("short-dry",False),("short-wet",True)):
        x,_ = synth(job,capabilities(enabled))
        gain = 2200/rms(x)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(x)}h",*(round(v*gain) for v in x)))


def check(root):
    root.mkdir(parents=True,exist_ok=True)
    guards()
    matrix(root)
    short_comparison(root)
    duet(root)
    print("curved vowels PASS")


if __name__=="__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
