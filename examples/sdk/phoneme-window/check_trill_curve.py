"""Continuous Spanish trill with bends and a tempo change inside the consonant."""
from check_trill import word, route, previous, matched, encode, run, render
from check_short_tap import contour
from continuous import PROFILES
from pathlib import Path
import json, sys, base64


def score(up, ticks=96):
    doc = json.loads(word("corro",ticks))
    doc["timeline"]["tempoChanges"].append(dict(at=2280-ticks//2,bpm=120))
    clip = doc["tracks"][0]["clips"][0]
    first, second = clip["notes"]
    first.update(duration=1320,pitch=63 if up else 70)
    second["pitch"] = 70 if up else 63
    cut = 1320-ticks
    a,b = (100,-100) if up else (-100,100)
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    curves[0].update(interpolation="linear" if up else "step",
                     points=[dict(at=0,value=0 if up else a),dict(at=cut,value=a if up else 75)])
    curves.append(dict(id="arrive",targetNoteId=second["id"],unit="cents",interpolation="linear",
                       points=[dict(at=1320,value=b),dict(at=1920,value=b)]))
    return encode(doc)


def make(root, mode):
    for name in ("compact","extended"):
        opts = route(name)
        opts["default"].append("--trill-contrast")
        if mode == "curve":
            opts["default"].append("--trill-curve")
        for up in (True,False):
            label = name+("-up" if up else "-down")
            raw = score(up)
            (root/(label+".ostf")).write_bytes(raw)
            run(raw,root/(label+"-"+mode),strict=True,mix=True,**opts)
            print(label,mode,flush=True)


def verify(root):
    import wave
    from continuous import _pre_note_bend
    measurements = {}
    for name in ("compact","extended"):
        with wave.open(str(root/(name+"-ab.wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            for up in (True,False):
                label = name+("-up" if up else "-down")
                labels = [label+"-"+mode for mode in ("plain","curve")]
                tracks = matched(root,labels)
                x,y = tracks.values()
                before,job = [previous(root/key,0)[0] for key in labels]
                assert all(before[k] == job[k] for k in ("pcm","phonemes","notes","pitchCurves","tempos"))
                assert previous(root/labels[0],1)[1] == previous(root/labels[1],1)[1]
                assert before["capabilities"]["range"] != job["capabilities"]["range"]
                a,b = job["phonemes"][1:3]
                assert (b["startFrame"],b["endFrame"]) == (73200,76800)
                notes = {n["id"]:n for n in job["notes"]}
                curves = {c["targetNoteId"]:c for c in job["pitchCurves"]}
                def offsets(left, right, bends=curves):
                    return _pre_note_bend(left,right,notes,bends,{"r"})
                assert offsets(a,b) == ((-500,-100) if up else (500,100))
                assert offsets(dict(a,endFrame=a["endFrame"]-1),b) == (0,0)
                assert offsets(a,dict(b,namespace="private")) == (0,0)
                assert offsets(a,b,{}) == (0,0)
                origin = job["pcm"]["startFrame"]
                i,k = 73200-origin,76800-origin
                assert x[:i] == y[:i]
                plain,curve = [contour(t,i,k) for t in (x,y)]
                assert abs(plain[1]-plain[0]) > 5.5 and abs(curve[1]-curve[0]) < .3
                assert abs(curve[-1]-curve[-2]) < .4
                expected = [64+5*t*t*(3-2*t) for t in (.1,.3,.5,.7,.9)]
                if not up:
                    expected.reverse()
                assert max(abs(u-v) for u,v in zip(curve[1:-1],expected,strict=True)) < .35
                measurements[label] = dict(plain=plain,curve=curve)
                _,pcm,states = previous(root/labels[1],0)
                for index, split in ((2,i),(3,k)):
                    shape = dict(job["pcm"],startFrame=origin+split,frameCount=job["pcm"]["frameCount"]-split)
                    suffix = dict(job,resume=states[index],pcm=shape,phonemes=job["phonemes"][index:])
                    result = render(suffix,job["capabilities"],PROFILES[name])
                    assert base64.b64decode(result["audio"]) == pcm[2*split:]
                    assert result["checkpoints"] == states[index:]
                for key in labels:
                    if out.tell():
                        out.writeframes(bytes(24000))
                    with wave.open(str(root/(key+".wav"))) as f:
                        out.writeframes(f.readframes(f.getnframes()))
                print(label,plain,curve,flush=True)
    (root/"pitch.json").write_text(json.dumps(measurements,indent=2),encoding="utf8")


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True,exist_ok=False)
    for mode in ("plain","curve"):
        make(root,mode)
    verify(root)
