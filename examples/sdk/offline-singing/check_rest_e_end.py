"""Pitch automation beyond the vowel must not duck an earlier syllable."""
from pathlib import Path
import json
import sys

from continuous import _rest_e_curve_weight, _ease
from check_upper_rest_e import (cmd, command, encode, excerpt, level, listening, pitch,
                                previous, read, run, samples, velocity_only)


def edges():
    # Independent per-sample reference, including held endpoints and a
    # ramp crossing the vowel end. The engine checks only extrema.
    n = 0
    for mode in ("linear","step"):
        for points in [[(4,-48),(19,12),(25,89)],[(0,0),(16,0),(30,85)],
                       [(0,90),(8,0),(14,-15),(30,-60)],[(10,20)]]:
            lane = dict(interpolation=mode,points=[dict(frame=f,value=v) for f,v in points])
            def cents(frame):
                value = points[0][1]
                for (a,x),(b,y) in zip(points,points[1:]):
                    if frame >= b:
                        value = y
                    elif frame >= a and mode == "linear":
                        value = x+(y-x)*(frame-a)/(b-a)
                return value
            for start in range(33):
                for stop in range(start+1,34):
                    peak = max(abs(cents(f)) for f in range(start,stop))
                    expected = _ease(((35 if mode == "step" else 65)-peak)/30)
                    assert abs(_rest_e_curve_weight(lane,start,stop)-expected) < 1e-10
                    n += 1
    print("curve windows",n,flush=True)


def check(prior,root):
    edges()
    root.mkdir()
    data = json.loads((prior/"baseline"/"short-tap.ostf").read_bytes())
    clip = data["tracks"][0]["clips"][0]
    note = clip["notes"][12]
    perf = clip["vocalPerformances"][0]
    vowel = perf["phonemeEvents"][19]
    assert vowel["symbol"] == "e" and note["start"] == vowel["start"]
    start = note["start"]
    end = start+vowel["duration"]
    assert end < start+note["duration"]
    lane = dict(id="late",targetNoteId=note["id"],unit="cents",interpolation="linear",
                points=[dict(at=start,value=0),dict(at=end,value=0),
                        dict(at=start+note["duration"],value=100)])
    perf["pitchCurves"].append(lane)
    source = encode(data)
    (root/"late.ostf").write_bytes(source)

    def lead(enabled):
        # Change only the singer relative to the original raised lead.
        route = command(0,True)
        route[route.index("--singer")+1] = "extended"
        return route+(["--upper-rest-e"] if enabled else [])

    def render(name,enabled,reuse=None):
        run(encode(data),root/name,lead(enabled),routes={"voice.lower":cmd(1)},
            strict=True,mix=True,reuse=reuse)
        print(name,flush=True)

    for name,enabled in [("base",False),("revised",True)]:
        render(name,enabled)
        velocity_only(source,root/name,root/f"extended-{name}")
    job,y,_ = previous(root/"revised",0)
    _,x,_ = previous(root/"base",0)
    event = job["phonemes"][19]
    a,b = event["startFrame"],event["endFrame"]
    pos = a-job["pcm"]["startFrame"]
    stop = pos+b-a
    assert x[:2*(pos+576)] == y[:2*(pos+576)] and x[2*stop:] == y[2*stop:]
    levels = [level(z,pos+2400,pos+4320) for z in (x,y)]
    pitches = [pitch(z,pos,81) for z in (x,y)]
    print(levels,pitches,flush=True)
    assert 1 < levels[1]-levels[0] <= 3.51
    assert max(abs(u-v) for u,v in zip(*pitches)) < .5
    assert (root/"base"/"1.wav").read_bytes() == (root/"revised"/"1.wav").read_bytes()
    cuts = (a-120,a,a+4320,b-1,b,b+120)
    parts = [excerpt(root/"revised",0,l,r,lead(True))[0] for l,r in zip(cuts,cuts[1:])]
    assert b"".join(parts) == y[2*(pos-120):2*(stop+120)]
    lane["points"][-1]["value"] = 0
    render("flat",True)
    lane["points"][-1]["value"] = 100
    render("edit",True,root/"flat")
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"edit"/f).read_bytes() == (root/"revised"/f).read_bytes()
    flat = previous(root/"flat",0)[1]
    assert flat[2*pos:2*stop] == y[2*pos:2*stop]
    for i,mode in enumerate(("partial","reused")):
        assert json.loads((root/"edit"/f"{i}.report.json").read_bytes())["mode"] == mode
    left,right,mix = [samples(read(root/"extended-revised"/f"{n}.wav")) for n in ("0","1","mix")]
    assert all((a+b)//2 == m for a,b,m in zip(left,right,mix,strict=True))
    listening(root,len(mix),pos)


if __name__ == "__main__":
    check(*map(Path,sys.argv[1:]))
