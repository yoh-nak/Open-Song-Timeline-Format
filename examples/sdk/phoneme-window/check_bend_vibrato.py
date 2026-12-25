"""Verify host vibrato over a tempo change, resize, independent receiver and undo."""
import json
import math
from pathlib import Path
import sys

from check_rest_resize import HOST, cast, bounce, previous, analyze
from host_vibrato import overlay_vibrato, PitchRangeError
from check_host_vibrato import pitch, compare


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
        bend = dict(id="curve.ending",targetNoteId=note["id"],unit="cents",interpolation="linear",
                    points=[dict(at=3840+t,value=v) for t,v in
                            ((0,-45),(177,-10),(603,35),(ticks,0))])
        perf["pitchCurves"].append(bend)
        if name != "flat":
            perf["pitchCurves"][-1] = overlay_vibrato(score,clip,note,bend["id"],
                rate_hz=6.25 if short else 5,depth_cents=25 if short else 40)
        raw = json.dumps(score,ensure_ascii=False).encode()
        reports,_ = bounce(raw,root/name,start_frame=12000,voice_ends=True,**opts,
                           **({"reuse":root/parent} if parent else {}))
        (root/name/"source.ostf").write_bytes(raw)
        print(name,[r["mode"] for r in reports],flush=True)


def measure(root):
    dry,wet = [previous(root/name,1)[1] for name in ("flat","edited")]
    errors = []
    for t in range(210,1000,10):
        delta = pitch(wet,t)-pitch(dry,t)
        errors.append(abs(delta-40*math.sin(math.tau*5*(t-100)/1000)))
    print("PCM",len(errors),max(errors),sum(errors)/len(errors))
    assert max(errors)<6
    assert dry[:2*(192000+4700)] == wet[:2*(192000+4700)]


def guards(root):
    from copy import deepcopy
    source = json.loads((root/"flat"/"source.ostf").read_bytes())
    score = deepcopy(source)
    clip = score["tracks"][1]["clips"][0]
    note = clip["notes"][-1]
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    original = curves[-1]
    def make(depth=40):
        return overlay_vibrato(score,clip,note,original["id"],rate_hz=5,depth_cents=depth)
    neutral = make(0)
    assert neutral == original
    neutral["points"][0]["value"] = 100
    assert score == source
    result = make()
    assert score == source
    saved = json.loads((root/"edited"/"source.ostf").read_bytes())
    assert saved["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"][-1] == result
    points = {p["at"]:p["value"] for p in result["points"]}
    assert {3840,4017,4320,4443,5040} <= points.keys()
    for at,value in points.items():
        t = at-3840
        base = (-45+35*t/177 if t<=177 else -10+45*(t-177)/426 if t<=603 else 35*(1200-t)/597)
        ms = min(t,480)*50/48 + max(0,t-480)*40/48
        u = max(0,min(1,(ms-100)/100,(1100-ms)/100))
        expected = base+40*u*u*(3-2*u)*math.sin(math.tau*5*(ms-100)/1000)
        assert abs(value-expected)<.000006
    for sign in (1,-1):
        curves[-1] = deepcopy(original)
        for p in curves[-1]["points"]:
            p["value"] = sign*90
        before = deepcopy(score)
        try:
            make()
        except PitchRangeError as exc:
            print("rejected",exc)
            assert exc.curve_id==original["id"] and 3840<exc.at<5040 and sign*exc.cents>100
        else:
            raise AssertionError("silently clipped")
        assert score == before
    for case in ("step","short","extra","duplicate","wrong"):
        curves[1:] = [deepcopy(original)]
        if case=="step":
            curves[-1]["interpolation"] = "step"
        if case=="short":
            curves[-1]["points"].pop()
        if case=="extra":
            curves[-1]["points"][1]["extra"] = 2
        if case=="duplicate":
            curves.append(original)
        if case=="wrong":
            curves[-1]["id"] = "other"
        try:
            make()
        except ValueError:
            continue
        raise AssertionError(case)


def check(root):
    guards(root)
    measure(root)
    analyze(root,curved=True)
    compare(root)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    check(root)
