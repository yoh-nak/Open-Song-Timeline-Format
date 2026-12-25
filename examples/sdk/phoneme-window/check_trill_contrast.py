"""Measure two-contact trills at an internal tempo change and in direct frame probes."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_trill import word, route, previous, matched, encode, render, run, rms
from continuous import PROFILES
import struct


def contrast(samples):
    n = len(samples)
    # 6 ms RMS centred on the two contacts and intervening opening.
    a, b, c = [rms(samples[k-144:k+144]) for k in (n//4,n//2,3*n//4)]
    return [round(a/b,4), round(c/b,4)]


def probe(job, name, midi, frames):
    j = deepcopy(job)
    j["notes"][1]["midi"] = midi
    edge = j["phonemes"][2]["endFrame"]
    start = edge-frames
    j["phonemes"] = j["phonemes"][2:]
    j["phonemes"][0]["startFrame"] = start
    j["phonemes"][1]["endFrame"] = edge+1200
    j["pcm"].update(startFrame=start,frameCount=frames+1200)
    result = render(j,j["capabilities"],PROFILES[name])
    pcm = base64.b64decode(result["audio"])
    return contrast(struct.unpack(f"<{frames}h",pcm[:2*frames]))


def tempo_score(midi, ticks=96):
    doc = json.loads(word("corro", ticks))
    doc["timeline"]["tempoChanges"].append(dict(at=2280-ticks//2,bpm=120))
    for note in doc["tracks"][0]["clips"][0]["notes"]:
        note["pitch"] = 40 if note["id"]=="lead.a" else midi
    return encode(doc)


def make(root, mode):
    for name in ("compact","extended"):
        opts = route(name)
        if mode=="balanced":
            opts["default"].append("--trill-contrast")
        run(tempo_score(37), root/(name+"-"+mode), strict=True, mix=True, **opts)
        job, pcm, states = previous(root/(name+"-"+mode),0)
        e = job["phonemes"][2]
        start = e["startFrame"]-job["pcm"]["startFrame"]
        size = e["endFrame"]-e["startFrame"]
        print(name,mode,size,contrast(struct.unpack_from(f"<{size}h",pcm,2*start)),flush=True)


def verify(root):
    rows = []
    for name in ("compact","extended"):
        labels = [name+"-"+mode for mode in ("plain","balanced")]
        tracks = matched(root,labels)
        assert previous(root/labels[0],1)[1] == previous(root/labels[1],1)[1]
        before, after = [previous(root/label,0) for label in labels]
        j, pcm, states = after
        assert j["tempos"][-1] == {"at":2232,"bpm":120}
        assert before[0]["phonemes"] == j["phonemes"]
        assert before[0]["capabilities"]["engineId"] != j["capabilities"]["engineId"]
        event = j["phonemes"][2]
        assert (event["startFrame"],event["endFrame"]) == (73200,76800)
        origin = j["pcm"]["startFrame"]
        start = 73200-origin
        x, y = (tracks[label] for label in labels)
        assert x[:start+2250] == y[:start+2250] and x[start+3150:] == y[start+3150:]
        assert contrast(x[start:start+3600])[1] > .60
        assert .439 < contrast(y[start:start+3600])[1] < .441
        for i in (2,3):
            frame = j["phonemes"][i]["startFrame"]
            split = frame-origin
            shape = dict(j["pcm"],startFrame=frame,frameCount=j["pcm"]["frameCount"]-split)
            suffix = dict(j,resume=states[i],pcm=shape,phonemes=j["phonemes"][i:])
            result = render(suffix,j["capabilities"],PROFILES[name])
            assert base64.b64decode(result["audio"]) == pcm[2*split:]
            assert result["checkpoints"] == states[i:]
        for midi in (36,37,40,45,48,52,55,60,65,69,72,76):
            for size in (2304,2400,2880,3600):
                a,b = [probe(t[0],name,midi,size) for t in (before,after)]
                assert all(q<=p+.0002 for p,q in zip(a,b))
                if max(a) < .439:
                    assert a == b
                rows.append(dict(singer=name,midi=midi,frames=size,plain=a,balanced=b))
        import wave
        with wave.open(str(root/(name+"-ab.wav")), "wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            for i,label in enumerate(labels):
                with wave.open(str(root/(label+".wav"))) as f:
                    if i:
                        out.writeframes(bytes(24000))
                    out.writeframes(f.readframes(f.getnframes()))
    for key in ("plain","balanced"):
        print(key,len(rows),sum(max(r[key])>.5 for r in rows),max(max(r[key]) for r in rows))
    (root/"probes.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True,exist_ok=False)
    (root/"corro.ostf").write_bytes(tempo_score(37))
    for mode in ("plain","balanced"):
        make(root,mode)
    verify(root)
