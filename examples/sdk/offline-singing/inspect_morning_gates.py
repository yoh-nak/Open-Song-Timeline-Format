"""Inspect the Blue Morning stems before changing any pitch points."""
import hashlib
import json
import math
from pathlib import Path
import struct
import sys

from check_morning_pitch import estimate
from connected_si import read
from morning_arc import contour, encode, previous_by_voice, rms, save
from morning_timing import timed


def reference(left, right, lanes, phase):
    """Integrate the two linear note-relative curves over 40 ms at 48 kHz."""
    gate = right["startFrame"]
    points = []
    for note in (left,right):
        lane = lanes[note["id"]]
        assert lane["unit"] == "cents" and lane["interpolation"] == "linear"
        for p in lane["points"]:
            item = p["frame"], note["midi"]*100+p["value"]
            if points and points[-1][0] == item[0]:
                assert points[-1] == item
                continue
            points.append(item)
    assert (gate,50*(left["midi"]+right["midi"])) in points
    samples = []
    for (a,x),(b,y) in zip(points,points[1:]):
        for t in range(max(a,gate-960),min(b,gate+960)):
            cents = x+(y-x)*(t-a)/(b-a)
            samples.append(math.sin(phase))
            phase += math.tau*440*2**((cents-6900)/1200)/48000
    assert len(samples)==1920
    return samples


def excerpt(wave, center):
    # 300 ms per side with 10 ms raised cosine fades outside the transition.
    audio = wave[center-14400:center+14400]
    faded = [x*(.5-.5*math.cos(math.pi*min(i,28799-i,480)/480)) for i,x in enumerate(audio)]
    gain = 2048/rms(faded)
    result = [round(x*gain) for x in faded]
    assert len(result)==28800 and abs(rms(result)-2048)<.1 and max(map(abs,result))<32768
    return result


def inspect(current, dest):
    dest.mkdir(parents=True)
    rows = []
    for label in ("original","reverse"):
        path = current/label
        source = timed(minimum=True)
        assert (path/"paired.ostf").read_bytes()==source
        takes = previous_by_voice(path/"edit")
        assert takes == previous_by_voice(path/"full")
        assert all(j["sourceSha256"]==hashlib.sha256(source).hexdigest() for j,_,_ in takes.values())
        for key in ("voice.lead","voice.lower"):
            job,raw,_ = takes[key]
            assert job["pcm"]["startFrame"]==28800
            shaped = struct.unpack("<472080h",contour(job,raw)[1][-1])
            unshaped = struct.unpack("<472080h",raw)
            lanes = {c["targetNoteId"]:c for c in job["pitchCurves"]}
            phones = {p["resolvedNoteId"]:p["symbol"] for p in job["phonemes"]}
            group = []
            for i in (0,1,2,5,6,7,10,11,12):
                left,right = job["notes"][i:i+2]
                if left["midi"]==right["midi"]:
                    continue
                gate = right["startFrame"]
                center = gate-28800
                mid = (left["midi"]+right["midi"])/2
                controls = [reference(left,right,lanes,k*math.pi/4) for k in range(4)]
                def measure(wave,at):
                    return [estimate(wave,at,mid,half=ms*24) for ms in (20,30,40)]
                row = dict(cast=label,voice=key,frame=gate,notes=[left["id"],right["id"]],
                           ipa=[phones[n["id"]] for n in (left,right)],
                           raw=measure(unshaped,center),stem=measure(shaped,center),sine=[measure(w,960) for w in controls])
                assert row["stem"][1] is not None
                group.append(row)
            worst = max(group,key=lambda r:abs(r["stem"][1]))
            center = worst["frame"]-28800
            a,b = [excerpt(w,center) for w in (unshaped,shaped)]
            name = label+"-"+key+".wav"
            worst["comparison"] = name
            audio = a+[0]*12000+b
            save(dest/name,audio)
            assert read(dest/name)==audio
            print(name,worst["ipa"],center/48000,worst["raw"],worst["stem"],a==b,flush=True)
            rows.extend(group)
    assert len(rows)==34
    (dest/"gates.json").write_bytes(encode(rows))
    for k in range(3):
        for values in ([r["raw"][k] for r in rows],[r["stem"][k] for r in rows],[s[k] for r in rows for s in r["sine"]]):
            valid = [abs(v) for v in values if v is not None]
            print((20,30,40)[k],len(valid),sum(valid)/len(valid),max(valid))


if __name__ == "__main__":
    inspect(*map(Path,sys.argv[1:]))
