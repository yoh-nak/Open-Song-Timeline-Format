"""Verify host vibrato over a tempo change, resize, independent receiver and undo."""
import json
import math
import struct
import wave
from pathlib import Path
import sys

from check_rest_resize import HOST, cast, bounce, previous, analyze
from host_vibrato import vibrato_curve


def render(root):
    score = json.loads((HOST/"mixed.ostf").read_bytes())
    score["timeline"]["tempoChanges"].append(dict(at=5280,bpm=75))
    clip = score["tracks"][1]["clips"][0]
    perf = clip["vocalPerformances"][0]
    note = clip["notes"][-1]
    clip["notes"][-2]["duration"] = perf["phonemeEvents"][-2]["duration"] = 720
    opts = cast("extended","compact-wide")
    opts["routes"]["voice.lower"].extend(["--smooth-tail-end","--rest-boundary-resume",
                                         "--final-rest-resize","--final-rest-pitch"])
    for name,parent in (("base",None),("edited","base"),("direct",None),("undo","edited"),("flat",None)):
        short = name in ("base","undo")
        ticks = 840 if short else 1200
        note.update(pitch=64,duration=ticks)
        perf["phonemeEvents"][-1]["duration"] = ticks
        del perf["pitchCurves"][1:]
        if name != "flat":
            curve = vibrato_curve(score,clip,note,"curve.ending",rate_hz=6.25 if short else 5,
                                  depth_cents=25 if short else 40)
            perf["pitchCurves"].append(curve)
        raw = json.dumps(score,ensure_ascii=False).encode()
        reports,_ = bounce(raw,root/name,start_frame=12000,voice_ends=True,**opts,
                           **({"reuse":root/parent} if parent else {}))
        (root/name/"source.ostf").write_bytes(raw)
        print(name,[r["mode"] for r in reports],flush=True)


def pitch(pcm, ms):
    # 25 ms analysis window centered on elapsed audio time, independent of tick mapping.
    x = struct.unpack_from("<1200h",pcm,2*(192000+ms*48-600))
    assert max(x)-min(x)>200
    def error(lag):
        start = (200-lag)//2
        return sum((x[i]-x[i+lag])**2 for i in range(start,start+1000))
    lag = min(range(136,157),key=error)
    a,b,c = map(error,(lag-1,lag,lag+1))
    lag += .5*(a-c)/(a-2*b+c)
    return 1200*math.log2(48000/lag/(440*2**(-5/12)))


def measure(root):
    for name, rate, depth, duration in (("edited",5,40,1100),("undo",6.25,25,800)):
        job,pcm,_ = previous(root/name,1)
        points = job["pitchCurves"][-1]["points"]
        assert any(p["at"]==4320 and p["frame"]==228000 for p in points)
        assert points[0]["value"] == points[-1]["value"] == 0
        assert points[-1]["frame"] == 204000+48*duration
        series = [(t,pitch(pcm,t)) for t in range(40,duration-29,10)]
        plateau = [(t,v) for t,v in series if 210<=t<=duration-110]
        crossings = [t-10*v/(w-v) for (t,v),(_,w) in zip(plateau,plateau[1:]) if v<=0<w]
        measured = 1000*(len(crossings)-1)/(crossings[-1]-crossings[0])
        span = (max(v for _,v in plateau)-min(v for _,v in plateau))/2
        errors = [abs(v-depth*math.sin(math.tau*rate*(t-100)/1000)) for t,v in plateau]
        print(name,len(points),measured,span,max(errors))
        assert crossings[0] < 500 < crossings[-1]
        assert abs(rate-measured)<.05 and abs(depth-span)<2 and max(errors)<5
        assert max(abs(v) for t,v in series if t<=90)<1
        assert abs(series[-1][1])<depth*.3


def compare(root):
    flat, wet = [previous(root/name,1) for name in ("flat","edited")]
    assert {k for k in flat[0] if flat[0][k]!=wet[0][k]} == {"sourceSha256","requestId","pitchCurves"}
    assert flat[1][:384000] == wet[1][:384000]
    data = [struct.unpack("<53280h",row[1][384000:]) for row in (flat,wet)]
    def rms(x):
        return math.sqrt(sum(v*v for v in x)/len(x))
    level = min(map(rms,data))
    results = []
    for label,x in zip(("straight","vibrato"),data):
        gain = level/rms(x)
        y = [round(v*gain) for v in x]
        results.append(rms(y))
        with wave.open(str(root/(label+".wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE",""))
            out.writeframes(struct.pack("<53280h",*y))
    print("RMS",results)
    assert abs(results[0]-results[1]) < 1


def guards(root):
    source = (root/"edited"/"source.ostf").read_bytes()
    score = json.loads(source)
    clip = score["tracks"][1]["clips"][0]
    note = clip["notes"][-1]
    def reject(**kw):
        try:
            vibrato_curve(score,clip,note,"curve.ending",**dict({"rate_hz":5,"depth_cents":40},**kw))
        except ValueError:
            return
        raise AssertionError("accepted invalid curve")
    reject()
    original = clip["vocalPerformances"][0]["pitchCurves"].pop()
    reject(rate_hz=True)
    reject(depth_cents=math.nan)
    reject(delay_ms=1000)
    reject(rate_hz=12)
    reject(release_ms=0)
    assert original == vibrato_curve(score,clip,note,"curve.ending",rate_hz=5,depth_cents=40)
    clip["vocalPerformances"][0]["pitchCurves"].append(original)
    assert json.loads(source) == score


def check(root):
    guards(root)
    measure(root)
    analyze(root,curved=True)
    compare(root)


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    render(folder)
    check(folder)
