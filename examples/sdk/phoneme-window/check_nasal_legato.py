"""Two connected lines with a ritardando and nasal pickups spanning note boundaries."""
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_nasal_range import score, samples, rms, validate_core_vocal_references, transcribe, render_pair

MELODY = (60,64,67,69,71,72,74,72,71,67,64,60)
CASES = [(key,c) for sequence in ("mn"*6,"nm"*6) for key,c in zip(MELODY,sequence)]
STEP = 480
PICKUP = 24
NASAL = 84


def sources():
    doc = json.loads(score([(key,c,"a") for key,c in CASES]))
    clip = doc["tracks"][0]["clips"][0]
    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    units = doc["lyrics"]["units"]
    changes = []
    t = frame = 0
    expected = []
    for i,(key,c) in enumerate(CASES):
        j = i%len(MELODY)
        if not j:
            changes.append(dict(at=t,bpm=150))
            scale = 20
        new = {3:24,6:25,9:30}.get(j,scale)
        if new != scale:
            changes.append(dict(at=t+42,bpm=3000//new))
        final = j == len(MELODY)-1
        clip["notes"][i].update(start=t+PICKUP,duration=STEP-(PICKUP if final else 0))
        onset,vowel = phones[2*i:2*i+2]
        onset.update(start=t,duration=NASAL,noteId=vowel["noteId"])
        vowel.update(start=t+NASAL,duration=STEP-NASAL)
        unit = units[i]
        unit.update(text="ま" if c=="m" else "な",pronunciation="マ" if c=="m" else "ナ")
        unit["phonetics"][0]["language"] = "ja"
        edge = frame+42*(scale+new)
        end = edge+(STEP-NASAL)*new
        expected.append((frame,frame+PICKUP*scale,edge,end,end+(0 if final else PICKUP*new)))
        scale = new
        t += STEP+(192 if final else 0)
        frame = end+(192*scale if final else 0)
    doc["lyrics"]["phrases"][0]["text"] = "".join(u["text"] for u in units)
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


def compare(root,expected):
    import base64
    import struct
    import wave
    import continuous
    from check_nasal_slope import local_pitch
    from check_stop_ending import suffix
    from reuse import previous

    for singer in ("extended","compact-wide"):
        folder = root/singer
        a,b = [samples(folder/m) for m in ("before","after")]
        dry,_,_ = previous(folder/"before",0)
        job,pcm,states = previous(folder/"after",0)
        other,other_pcm,other_states = previous(folder/"xsampa",0)
        assert len(a) == len(b) == expected[-1][-1]+480 == 290520
        assert pcm == other_pcm and states == other_states
        assert dry["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        for field in ("units","notes","phonemes","pitchCurves","pcm"):
            assert dry[field] == job[field] == other[field]
        assert job["pcm"]["startFrame"] == 0 and job["pcm"]["frameCount"] == expected[-1][-1]
        rows = []
        last = 0
        for i,(start,note,edge,end,gate) in enumerate(expected):
            key,c = CASES[i]
            n = job["notes"][i]
            p,v = job["phonemes"][2*i:2*i+2]
            assert (n["startFrame"],n["endFrame"]) == (note,gate)
            assert (p["startFrame"],p["endFrame"],v["startFrame"],v["endFrame"]) == (start,edge,edge,end)
            assert p["resolvedNoteId"] == v["resolvedNoteId"] == n["id"]
            if i%len(MELODY):
                assert expected[i-1][3:] == (start,note)
            assert a[last:edge-1152] == b[last:edge-1152]
            last = edge-1
            changed = a[edge-1152:edge] != b[edge-1152:edge]
            def level(data):
                return round(20*math.log10(rms(data[edge-480:edge])/rms(data[edge+2880:edge+4800])),2)
            x,y = level(a),level(b)
            assert x >= y >= -1 and y < 1.75
            if key == 74:
                assert y < 1.2 and x > 2.5
            if key <= 67:
                assert not changed
            pitch = {}
            if changed:
                for offset in (-10,-5,0,5,60):
                    old,new = (local_pitch(data,edge+48*offset,key) for data in (a,b))
                    delta = None if old is None or new is None else abs(old-new)
                    pitch[str(offset)] = delta
                    if offset >= 0:
                        assert delta is not None and delta <= {0:3,5:.01,60:0}[offset]
            rows.append(dict(midi=key,phone=c,frames=edge-start,before=x,after=y,
                             changed=changed,pitchDeltaCents=pitch))
        assert a[last:] == b[last:]
        # The nasal starts before the preceding note gate closes.
        case = CASES.index((74,"n"))
        for idx in (2*case,2*case+1):
            frame = states[idx]["frame"]
            assert frame == expected[case][2*(idx%2)]
            partial = suffix(job,states[idx],idx)
            result = continuous.render(partial,job["capabilities"],continuous.PROFILES[singer])
            assert base64.b64decode(result["audio"]) == pcm[2*frame:]
            assert result["checkpoints"] == states[idx:]
        (folder/"levels.json").write_text(json.dumps(rows,indent=2),"utf8")
        print(singer,len(b),sum(r["changed"] for r in rows),max(r["after"] for r in rows),flush=True)
        for label,data in (("before",a),("after",b)):
            gain = 2200/rms(data)
            with wave.open(str(folder/(label+"-matched.wav")),"wb") as stream:
                stream.setparams((1,2,48000,0,"NONE","NONE"))
                stream.writeframes(struct.pack(f"<{len(data)}h",*(round(v*gain) for v in data)))


def check(root):
    raw,expected = sources()
    render_pair(root,("before","after","xsampa"),raw,len(CASES))
    compare(root,expected)


if __name__ == "__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
