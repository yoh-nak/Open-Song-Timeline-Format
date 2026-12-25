"""Check the nasal body without touching the adjacent vowel or restart state."""
from pathlib import Path
import json
import struct
import sys
import wave

from check_curved_attack import config, pair, synth, MS, rms
from check_curved_core import cast, FLAGS, negotiate
import math
import statistics

def leap(c, target, delta, length, vowel):
    j = pair("a"+vowel, target, 64, 50)
    j["notes"][0]["midi"] -= delta
    left, right = j["phonemes"]
    left["endFrame"] -= length*MS//2
    right["startFrame"] += length*MS//2
    j["phonemes"].insert(1,dict(right,id="bridge",symbol=c,startFrame=left["endFrame"],
                                endFrame=right["startFrame"]))
    return j



def enabled():
    cmd = cast("extended")["default"] + FLAGS + ["--curved-vowel-level", "--nasal-m",
            "--nasal-n", "--curved-vowel-core", "--keep-vowel-attack", "--bent-nasal-body"]
    return negotiate.exchange(cmd, dict(protocol=negotiate._VERSION, operation="capabilities"))

def scan():
    dry, wet = config("protected"), enabled()
    rows = []
    for target in (60,69,76):
        for c in "mn":
            for delta in (-7,7):
                for length in (20,24,32):
                    for v in "aiɯ":
                        j = leap(c,target,delta,length,v)
                        x, old = synth(j,dry)
                        y, states = synth(j,wet)
                        a,b = [p["startFrame"] for p in j["phonemes"][1:]]
                        assert x[:a+1]==y[:a+1] and x[b-1:]==y[b-1:] and old==states
                        for idx, start in ((1,a),(2,b)):
                            shape = dict(j["pcm"], startFrame=start,
                                         frameCount=j["pcm"]["frameCount"]-start)
                            z, saved = synth(dict(j, pcm=shape, phonemes=j["phonemes"][idx:],
                                                  resume=states[idx]),wet)
                            assert z == y[start:] and saved == states[idx:]
                        q = (b-a)//4
                        def steps(z):
                            levels = [20*math.log10(rms(z[k:k+q])) for k in range(a-q,b+q,q)]
                            return [r-l for l,r in zip(levels,levels[1:])]
                        def slope(z):
                            w = 4*MS
                            vals = [20*math.log10(rms(z[k:k+w])) for k in range(a,b-w+1,MS)]
                            return max(h-l for l,h in zip(vals,vals[4:]))
                        rows.append(dict(dx=slope(x),dy=slope(y),c=c,target=target,delta=delta,length=length,v=v,
                                         before=steps(x),after=steps(y),changed=x!=y,peak=max(map(abs,y))))
    return rows

def demo(root):
    for name, cap in (("dry",config("protected")),("wet",enabled())):
        audio = []
        for c in "mn":
            for delta in (7,-7):
                for v in "aiɯ":
                    x, _ = synth(leap(c,76,delta,24,v),cap)
                    audio.extend(x)
                    audio.extend([0]*(96*MS))
        gain = 2200/rms(audio)
        data = [round(v*gain) for v in audio]
        with wave.open(str(root/(name+".wav")), "wb") as w:
            w.setparams((1,2,48000,0,"NONE",""))
            w.writeframes(struct.pack(f"<{len(data)}h",*data))
        print(name,len(data),rms(data),flush=True)


def host(root):
    from check_delayed_attack import fixture, options, encode, render
    score = fixture()
    for track in score["tracks"]:
        clip = track["clips"][0]
        clip["notes"][2]["pitch"] = 76
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        events[3].update(start=148, duration=24)
        events[4].update(start=172, duration=20)
    source = encode(score)
    (root/"host.ostf").write_bytes(source)
    for name in ("dry","wet","fresh"):
        opts = options(True)
        if name != "dry":
            opts["default"].append("--bent-nasal-body")
        reports, audit = render(source, root/("host-"+name), **opts,
                                reuse=root/"host-dry" if name=="wet" else None,
                                start_frame=22848, pitch_plan=True)
        assert not audit["diagnostics"]
        assert [r["timing"]["lookaheadFrames"] for r in reports] == [
            1440 if name=="dry" else 3168, 1440]
        if name=="wet":
            assert [r["mode"] for r in reports] == ["full","reused"]
    for f in ("0.wav","1.wav","mix.wav"):
        data = (root/"host-wet"/f).read_bytes()
        assert data == (root/"host-fresh"/f).read_bytes()
        assert (data == (root/"host-dry"/f).read_bytes()) == (f=="1.wav")
    def samples(name):
        with wave.open(str(root/("host-"+name)/"0.wav"),"rb") as w:
            return struct.unpack("<24544h", w.readframes(w.getnframes()))
    x,y = samples("dry"),samples("wet")
    assert x[:27112-22848]==y[:27112-22848] and x[28312-22848:]==y[28312-22848:]
    print("lead lookahead 1440 -> 3168, lower reused, host PCM PASS",flush=True)


def check(root):
    root.mkdir(parents=True,exist_ok=False)
    host(root)
    demo(root)
    dry, wet = config("protected"), enabled()
    assert wet["timing"]["lookaheadFrames"] == dry["timing"]["lookaheadFrames"]+36*MS
    for case in ("short","long","flat","gap","unit","bare"):
        j = leap("m",76,7,{"short":16,"long":36}.get(case,24),"a")
        if case=="flat":
            j["pitchCurves"][1]["interpolation"]="step"
        if case=="gap":
            j["phonemes"][2]["startFrame"]+=1
        if case=="unit":
            j["phonemes"][2]["unit_id"]="n0"
        if case=="bare":
            j["pitchCurves"]=[]
        assert synth(j,dry)==synth(j,wet),case
    rows=scan()
    (root/"levels.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2),"utf8")
    r=[d for d in rows if d["changed"]]
    print(len(r),max(d["peak"] for d in rows))
    for k in ("before","after"):
        print(k,statistics.median(d[k][3] for d in r),max(d[k][3] for d in r))
    print("4ms",statistics.median(d["dx"] for d in r),statistics.median(d["dy"] for d in r))
    assert len(rows)==108 and {d["c"] for d in r}==set("mn")
    assert all(d["dy"] < d["dx"] and d["after"][3] < d["before"][3] for d in r)
    assert max(d["peak"] for d in rows)<32767
    print("108 transitions, 216 resumes PASS")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve())
