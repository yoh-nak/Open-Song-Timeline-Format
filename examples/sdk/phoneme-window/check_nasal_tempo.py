"""Short IPA nasal openings with a tempo change inside each consonant."""
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_nasal_range import score, samples, rms, validate_core_vocal_references, transcribe, render_pair

# At 960 PPQ and 48 kHz the two tempos give exactly 30 and 20 frames/tick.
CASES = [(key,c,half) for key in (60,72,74) for c in "mn" for half in (36,48,56,64,80)]


def sources():
    doc = json.loads(score([(key,c,"a") for key,c,_ in CASES]))
    clip = doc["tracks"][0]["clips"][0]
    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    units = doc["lyrics"]["units"]
    changes = []
    t = frame = 0
    expected = []
    for i,(key,c,half) in enumerate(CASES):
        changes.extend([dict(at=t,bpm=100),dict(at=t+half,bpm=150)])
        clip["notes"][i].update(start=t+half//2,duration=half*3//2+432)
        phones[2*i].update(start=t,duration=2*half)
        phones[2*i+1].update(start=t+2*half,duration=432)
        expected.append((frame,frame+15*half,frame+50*half,frame+50*half+8640))
        t += 2*half+528
        frame += 50*half+10560
    doc["timeline"]["tempoChanges"] = changes
    doc["timeline"]["duration"] = clip["duration"] = t
    doc["timeline"]["sections"][0]["duration"] = t
    ids = [u["id"] for u in units]
    xs, errors = transcribe(doc,ids,"ipa","xsampa")
    assert not errors and transcribe(xs,ids,"xsampa","ipa") == (doc,[])
    raw = [json.dumps(value,ensure_ascii=False).encode() for value in (doc,xs)]
    for data in raw:
        validate_core_vocal_references(data,len(data))
    return raw,expected


def levels(data,start,edge):
    def db(x):
        return 20*math.log10(max(1,rms(x))/rms(data[edge+2880:edge+4800]))
    return [round(db(x),2) for x in (data[max(start,edge-2880):edge-1440],
                                     data[edge-720:edge-240],data[edge-480:edge],data[edge:edge+480])]


def compare(root,expected):
    import base64
    import struct
    import wave
    import continuous
    from check_stop_ending import suffix
    from reuse import previous

    for singer in ("extended","compact-wide"):
        folder = root/singer
        a,b = [samples(folder/m) for m in ("before","after")]
        dry,_,_ = previous(folder/"before",0)
        job,pcm,states = previous(folder/"after",0)
        other,other_pcm,other_states = previous(folder/"xsampa",0)
        assert len(a) == len(b) == expected[-1][-1]+480 == 400560
        assert pcm == other_pcm and states == other_states
        assert dry["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        for field in ("units","notes","phonemes","pitchCurves","pcm"):
            assert dry[field] == job[field] == other[field]
        assert job["pcm"]["startFrame"] == 0 and job["pcm"]["frameCount"] == expected[-1][-1]
        rows = []
        last = 0
        for i,(start,note,edge,end) in enumerate(expected):
            key,c,half = CASES[i]
            n = job["notes"][i]
            p,v = job["phonemes"][2*i:2*i+2]
            assert (n["startFrame"],n["endFrame"]) == (note,end)
            assert (p["startFrame"],p["endFrame"],v["startFrame"],v["endFrame"]) == (start,edge,edge,end)
            assert a[last:edge-1152] == b[last:edge-1152]
            last = edge-1
            changed = a[edge-1152:edge] != b[edge-1152:edge]
            assert changed == (key > 60)
            x,y = levels(a,start,edge),levels(b,start,edge)
            assert x[2] >= y[2] >= -.81
            if changed:
                assert y[2] <= (2.4 if half==36 else 1.65)
            rows.append(dict(midi=key,phone=c,frames=edge-start,before=x,after=y,changed=changed))
        assert a[last:] == b[last:]
        # Restart either side of the in-phone tempo change on the 50 ms /n/.
        case = CASES.index((74,"n",48))
        for idx in (case*2,case*2+1):
            frame = states[idx]["frame"]
            assert frame == expected[case][2*(idx%2)]
            partial = suffix(job,states[idx],idx)
            result = continuous.render(partial,job["capabilities"],continuous.PROFILES[singer])
            assert base64.b64decode(result["audio"]) == pcm[2*frame:]
            assert result["checkpoints"] == states[idx:]
        (folder/"levels.json").write_text(json.dumps(rows,indent=2),"utf8")
        print(singer,len(b),sum(r["changed"] for r in rows),
              [max(r["after"][2] for r in rows[j::5]) for j in range(5)],flush=True)
        for label,data in (("before",a),("after",b)):
            pair = data[expected[-10][0]:]
            gain = 2200/rms(pair)
            with wave.open(str(folder/(label+"-matched.wav")),"wb") as stream:
                stream.setparams((1,2,48000,0,"NONE","NONE"))
                stream.writeframes(struct.pack(f"<{len(pair)}h",*(round(v*gain) for v in pair)))


def check_short_window():
    """Check the duration ramp with a constant crest and no preceding PCM."""
    import continuous
    import struct

    gains = []
    for n in (24*48,35*48-1,35*48,35*48+1,36*48,40*48,45*48,50*48,60*48,80*48):
        raw = struct.pack("<h",500)*(n-960)+struct.pack("<h",3000)*960
        solo = bytearray(raw)
        prefix = struct.pack("<h",16000)*2880
        full = bytearray(prefix+raw)
        continuous._settle_delayed_nasal(solo,n,n,1200)
        continuous._settle_delayed_nasal(full,n+2880,n,1200)
        assert full == prefix+solo
        if n <= 35*48:
            assert solo == raw
        gains.append(struct.unpack_from("<h",solo,-960)[0])
    assert gains == sorted(gains,reverse=True) and gains[-3:] == [2250]*3


def check(root):
    check_short_window()
    raw,expected = sources()
    render_pair(root,("before","after","xsampa"),raw,len(CASES))
    compare(root,expected)


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
