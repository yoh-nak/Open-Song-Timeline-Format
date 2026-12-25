"""Compare the actual final-vowel contour, full rerenders and independent node output."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import wave

from check_rest_resize import HOST, cast, bounce, previous, render_cases, analyze
from reuse import _final_rest_plan
import math
import struct


def cents_at(pcm, tick, midi):
    # 50 ms centered at the authored offset, 50 frames/tick after the tempo change.
    x = struct.unpack_from("<2400h",pcm,2*(204000-12000+50*tick-1200))
    assert max(x)-min(x) > 200
    hz = 440*2**((midi-69)/12)
    def error(period):
        start = (2400-2000-period)//2
        return sum((x[i]-x[i+period])**2 for i in range(start,start+2000))
    lag = min(range(round(.8*48000/hz),round(1.2*48000/hz)),key=error)
    a,b,c = map(error,(lag-1,lag,lag+1))
    lag += .5*(a-c)/(a-2*b+c)
    return 1200*math.log2(48000/lag/hz)


def measure(root):
    for name, midi, points in (
            ("edited",64,((120,-80),(330,-40),(420,0),(510,40),(720,80),(960,40))),
            ("undo",57,((160,60),(460,-60),(660,0)))):
        job, pcm, _ = previous(root/name,1)
        assert job["notes"][-1]["midi"] == midi
        curve = job["pitchCurves"][-1]
        assert all(pt["frame"] == 204000+(pt["at"]-3840)*50 for pt in curve["points"])
        for tick, target in points:
            observed = cents_at(pcm,tick,midi)
            print(name,tick,target,round(observed,2))
            assert abs(observed-target) < 5
        old, _, states = previous(root/("base" if name=="edited" else "edited"),1)
        for case in ("capability","early","late","units","prior","extra","duplicate","unknown"):
            a, b = deepcopy(old), deepcopy(job)
            curve = b["pitchCurves"][-1]
            if case=="capability":
                for req in (a,b):
                    del req["capabilities"]["finalRestPitch"]
            elif case=="early":
                curve["points"][0]["at"] -= 1
            elif case=="late":
                curve["points"][-1]["frame"] = b["notes"][-1]["endFrame"]+1
            elif case=="units":
                curve["unit"] = "Hz"
            elif case=="prior":
                b["pitchCurves"][0]["points"][0]["value"] += 1
            elif case=="extra":
                curve["points"][0]["other"] = 1
            elif case=="duplicate":
                b["pitchCurves"].append(curve)
            else:
                curve["interpolation"] = "unknown"
            assert _final_rest_plan(a,b,states) is None, case


def comparison(root):
    # Identical MIDI, durations, gain settings and singer. Only the final curve differs.
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    clip = score["tracks"][1]["clips"][0]
    events = clip["vocalPerformances"][0]["phonemeEvents"]
    clip["notes"][-2]["duration"] = events[-2]["duration"] = 720
    clip["notes"][-1].update(pitch=64,duration=1080)
    events[-1]["duration"] = 1080
    opts = cast("extended","compact-wide")
    opts["routes"]["voice.lower"].extend(["--smooth-tail-end","--rest-boundary-resume",
                                         "--final-rest-resize","--final-rest-pitch"])
    bounce(json.dumps(score,ensure_ascii=False).encode(),root/"flat",start_frame=12000,
           voice_ends=True,**opts)
    a,b = [previous(root/n,1) for n in ("flat","direct")]
    assert {k for k in a[0] if a[0][k]!=b[0][k]} == {"requestId","sourceSha256","pitchCurves"}
    assert a[1][:384000]==b[1][:384000] and len(a[1])==len(b[1])
    segments = [struct.unpack("<54480h",data[1][384000:]) for data in (a,b)]
    rms = lambda x: math.sqrt(sum(v*v for v in x)/len(x))
    level = min(map(rms,segments))
    results = []
    for label,x in zip(("flat","linear"),segments):
        gain = level/rms(x)
        y = [round(v*gain) for v in x]
        results.append(rms(y))
        with wave.open(str(root/(label+".wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE",""))
            out.writeframes(struct.pack("<54480h",*y))
    print("RMS",results)
    assert abs(results[0]-results[1]) < 1


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_cases(root,curved=True)
    analyze(root,curved=True)
    measure(root)
    comparison(root)
