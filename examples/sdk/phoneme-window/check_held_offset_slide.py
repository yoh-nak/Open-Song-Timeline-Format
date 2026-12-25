"""Measure a held vowel with three fixed tuning offsets and two wide intervals."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
import wave

from check_held_language import fixture, render, select, negotiate, verify_reader
import continuous
from reuse import previous
from check_full_tap_slide import arrival


def phrase(root):
    root.mkdir(parents=True,exist_ok=True)
    raw, opts = fixture()
    score = json.loads(raw)
    notes = score["tracks"][0]["clips"][0]["notes"]
    for n, midi in zip(notes, (62,75,62), strict=True):
        n["pitch"] = midi
    source = json.dumps(score,ensure_ascii=False).encode()
    (root/"source.ostf").write_bytes(source)
    (root/"choice.json").write_bytes(opts["ipa_choices"])
    for name in ("base","slide","selected","fresh"):
        if name == "slide":
            opts["default"].append("--held-offset-slide")
        if name == "selected":
            opts["default"].append("--held-slide-level")
        try:
            render(source,root/"dry",inspect_only=True,**opts)
        except negotiate.SingerLanguageError as error:
            group, = error.voices[0]["phonemeIssues"]
            selected = select([dict(voiceId="voice.lead",unitId="unit.sa",
                                    selectionId=group["selectionId"],symbols=["s","a"])])
        else:
            raise AssertionError("expected explicit confirmation")
        if name == "selected":
            (root/"selection.json").write_bytes(selected)
        reports, _ = render(source,root/name,apply_ipa=selected,
                            reuse=root/"base" if name=="selected" else None,**opts)
        print(name,[r["mode"] for r in reports],flush=True)
        if name == "selected":
            assert [r["mode"] for r in reports] == ["full","reused"]
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"selected"/f).read_bytes()==(root/"fresh"/f).read_bytes()
        assert ((root/"selected"/f).read_bytes()==(root/"base"/f).read_bytes()) == (f=="1.wav")
    verify_reader(root)


def guards(root):
    job,_,_ = previous(root/"base",0)
    notes = {n["id"]:dict(n) for n in job["notes"]}
    curves = {c["targetNoteId"]:deepcopy(c) for c in job["pitchCurves"]}
    left,right = job["phonemes"][1:3]
    a,b = left["resolvedNoteId"],right["resolvedNoteId"]

    def slide(data, l=left, r=right, on=True):
        return continuous._legato(l,r,notes,data,offsets=on)

    for sign in (-1,1):
        for cents in (0,100,599,600,601,900,1199,1200,1201,1350,1799,1800,1801):
            notes[b]["midi"] = notes[a]["midi"]+sign*(cents//100)
            curves[b]["points"][0]["value"] = sign*(cents%100)
            span,delta = slide(curves)
            if 0<cents<=1800:
                assert delta==sign*cents and 2304<=span<=3456
            else:
                assert (span,delta)==(0,0)
            assert slide({})==slide({},on=False)
            assert slide(curves,r=dict(right,unit_id="other"))==(0,0)
            assert slide(curves,l=dict(left,endFrame=left["endFrame"]-1))==(0,0)
            for key in (a,b):
                delayed=deepcopy(curves)
                delayed[key]["points"][0]["frame"]+=1
                assert slide(delayed)==slide(delayed,on=False)
                multi=deepcopy(curves)
                first=multi[key]["points"][0]
                multi[key]["points"].append(dict(first,frame=first["frame"]+480))
                assert slide(multi)==slide(multi,on=False)==(0,0)
    print("26 intervals, rests, separate units, delayed and moving curves PASS")


def rms(x):
    return math.sqrt(sum(v*v for v in x)/len(x))


def trace_pcm(x,edge,span=3456):
    # Locate the first strong autocorrelation peak, independently of the glide shape.
    values = []
    for i in range(9):
        center = edge-span+round(i*span/8)
        def corr(lag):
            start = center-240-lag//2
            a = x[start:start+480]
            b = x[start+lag:start+lag+480]
            return sum(u*v for u,v in zip(a,b))/math.sqrt(sum(u*u for u in a)*sum(v*v for v in b))
        scores = {k:corr(k) for k in range(60,187)}
        peaks = [k for k in range(61,186) if scores[k-1]<scores[k]>=scores[k+1]]
        peak = max(peaks,key=scores.get)
        k = next(k for k in peaks if scores[k] >= scores[peak]-.08)
        a,b,c = scores[k-1],scores[k],scores[k+1]
        values.append(round(48000/(k+.5*(a-c)/(a-2*b+c)),2))
    return values


def measure(root,name):
    job,pcm,states = previous(root/name,0)
    caps = job["capabilities"]
    assert caps["timing"]["lookaheadFrames"] == (2304 if name=="base" else 3456)
    profile = continuous.PROFILES["extended"]
    assert bool(caps.get("heldOffsetSlide")) == (name!="base")
    origin = job["pcm"]["startFrame"]
    x = struct.unpack("<135480h",pcm)
    hz = {}
    pulse = continuous.glottal_pulse

    def watch(*args,**kwargs):
        env = sys._getframe(1).f_locals
        hz[env["frame"]] = env["hz"]
        return pulse(*args,**kwargs)

    continuous.glottal_pulse = watch
    try:
        out = continuous.render(job,caps,profile)
    finally:
        continuous.glottal_pulse = pulse
    assert base64.b64decode(out["audio"]) == pcm
    rows = []
    for i,(edge,midi,interval) in enumerate(((60000,75.5,1350),(108000,61.75,-1375)),2):
        k = edge-origin
        steps = [1200*math.log2(hz[f]/hz[f-1]) for f in range(edge-3456+1,edge+1)]
        peak = max(map(abs,steps))
        error = arrival(pcm,k,midi)
        assert abs(sum(steps)-interval)<.001 and abs(error)<1
        assert all(a*interval>=0 for a in steps)
        assert peak<.61 if name!="base" else abs(peak-abs(interval))<.001
        levels = [20*math.log10(rms(x[j:j+480])) for j in range(k-3456,k-479,48)]
        dip = max(levels[0]+(levels[-1]-levels[0])*j/(len(levels)-1)-value
                  for j,value in enumerate(levels))
        row = dict(mode=name,edge=edge,peakCentsPerFrame=peak,arrivalErrorCents=error,dipDb=dip)
        if name != "base":
            trajectory = trace_pcm(x,k)
            assert all((b-a)*interval>0 for a,b in zip(trajectory,trajectory[1:]))
            row["estimatedHz"] = trajectory
        print(row,flush=True)
        rows.append(row)
        if name == "selected":
            shape = dict(job["pcm"],startFrame=edge,frameCount=job["pcm"]["frameCount"]-k)
            suffix = dict(job,pcm=shape,resume=states[i],phonemes=job["phonemes"][i:])
            resumed = continuous.render(suffix,caps,profile)
            assert base64.b64decode(resumed["audio"])==pcm[2*k:]
            assert resumed["checkpoints"]==states[i:]
    gain = 2200/rms(x)
    with wave.open(str(root/(name+"-matched.wav")),"wb") as f:
        f.setparams((1,2,48000,0,"NONE","NONE"))
        f.writeframes(struct.pack("<135480h",*(round(v*gain) for v in x)))
    return rows


def check(root):
    phrase(root)
    guards(root)
    data = {name:measure(root,name) for name in ("base","slide","selected")}
    for before,after in zip(data["slide"],data["selected"],strict=True):
        assert before["peakCentsPerFrame"] == after["peakCentsPerFrame"]
        assert after["dipDb"] < before["dipDb"]
    (root/"metrics.json").write_text(json.dumps(data,indent=2),"utf8")
    print("held offset slide PASS")


if __name__=="__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]).resolve())
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
