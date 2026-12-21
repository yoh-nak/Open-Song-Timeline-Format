"""Descending octave and pitch-lane boundary in the /i ɾ e/ of sirena."""
import json
from pathlib import Path
import sys

from check_full_tap_slide import (arrival, command as narrow, encode, excerpt, listening,
                                  previous, read, run, samples, validate_core_vocal_references,
                                  velocity_only, oscillator)
from continuous import _pre_note_bend


def command(i,wide=True):
    return narrow(i)+(["--wide-tap-slide"] if wide else [])


def score(prior):
    data = json.loads((prior/"short.ostf").read_bytes())
    for i,track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        a,b,c = clip["notes"][14:17]
        b["pitch"] = a["pitch"]-12
        c["pitch"] = b["pitch"]-2
        tap = perf["phonemeEvents"][24]
        assert tap["symbol"]=="ɾ"
        perf["pitchCurves"].extend([
            dict(id="fall.out."+str(i),targetNoteId=a["id"],unit="cents",interpolation="linear",
                 points=[dict(at=a["start"],value=0),dict(at=tap["start"],value=25 if i else 1)]),
            dict(id="fall.in."+str(i),targetNoteId=b["id"],unit="cents",interpolation="step",
                 points=[dict(at=b["start"],value=-20 if i else 0)])])
    source = encode(data)
    validate_core_vocal_references(source,1048576)
    return source


def render_pair(root,source):
    for name,wide in [("base",False),("revised",True)]:
        folder = root/name
        run(source,folder,command(0,wide),routes={"voice.lower":command(1,wide)},strict=True,mix=True)
        velocity_only(source,folder,root/f"extended-{name}")
        print(name,flush=True)


def bounds(root):
    job,_,_ = previous(root/"revised",1)
    notes = {n["id"]:n for n in job["notes"]}
    left,right = job["phonemes"][23:25]
    a,b = left["resolvedNoteId"],right["resolvedNoteId"]
    count = 0
    for direction in (-1,1):
        notes[b]["midi"] = notes[a]["midi"]-12*direction
        for width in (1,287,288,575,576,2483,4320,10560,10561):
            cut = right["endFrame"]-width
            notes[a]["startFrame"] = cut-4800
            l,r = dict(left,startFrame=cut-4800,endFrame=cut),dict(right,startFrame=cut)
            for cents in (1199,1200,1201,1245,1799,1800,1801):
                curves = {b:dict(interpolation="step",points=[dict(frame=r["endFrame"],
                                                                  value=direction*(1200-cents))])}
                def offsets(l,r,enabled):
                    return _pre_note_bend(l,r,notes,curves,{"ɾ"},full_tap=True,wide_tap=enabled)
                got = offsets(l,r,True)
                if cents<=1200:
                    assert got==offsets(l,r,False)
                elif width<=10560 and cents<=1800:
                    assert got==(direction*cents,direction*(1200-cents))
                    assert offsets(l,r,False)==(0.,0.)
                else:
                    assert got==(0.,0.)
                assert offsets(dict(l,endFrame=cut-1),r,True)==(0.,0.)
                assert offsets(l,dict(r,namespace="other"),True)==(0.,0.)
                count += 1
    print(count,"interval and duration cases",flush=True)


def measure(root):
    for i,fall in enumerate((1201,1245)):
        before = oscillator(root/"base",i,24)
        after = oscillator(root/"revised",i,24)
        assert min(before) < -1200
        assert max(map(abs,after)) < .76 and max(after[1:]) <= 0
        assert abs(sum(after)+fall)<.01


def verify(root,source):
    for i in (0,1):
        j,x,_ = previous(root/"base",i)
        k,y,_ = previous(root/"revised",i)
        assert {f for f in j if j[f]!=k[f]}=={"capabilities","requestId"}
        assert j["capabilities"]["range"]==k["capabilities"]["range"]
        tap = j["phonemes"][24]
        a,b = tap["startFrame"],tap["endFrame"]
        origin = j["pcm"]["startFrame"]
        pos = a-origin
        assert x[:2*pos]==y[:2*pos] and x[2*pos:2*(b-origin)]!=y[2*pos:2*(b-origin)]
        measured = arrival(y,b-origin,j["notes"][15]["midi"])
        assert abs(measured-(0 if not i else -20)) < 1
        cuts = (a-384,a,a+100,b-1,b,b+480)
        parts = [excerpt(root/"revised",i,l,r,command(i))[0] for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts)==y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
    left,right,mix = [samples(read(root/"extended-revised"/f"{n}.wav")) for n in ("0","1","mix")]
    assert all((u+v)//2 == m for u,v,m in zip(left,right,mix,strict=True))
    listening(root,len(mix),pos)

    data = json.loads(source)
    curves = data["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    curves[-1]["points"][0]["value"] = 30
    changed = encode(data)
    validate_core_vocal_references(changed,1048576)
    for name,prior in [("edit",root/"revised"),("fresh",None)]:
        run(changed,root/name,command(0),routes={"voice.lower":command(1)},strict=True,mix=True,reuse=prior)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (root/"edit"/name).read_bytes()==(root/"fresh"/name).read_bytes()
    assert (root/"edit/1.wav").read_bytes()!=(root/"revised/1.wav").read_bytes()
    for i,mode in enumerate(("reused","partial")):
        assert json.loads((root/"edit"/f"{i}.report.json").read_bytes())["mode"]==mode


if __name__ == "__main__":
    prior,root = map(Path,sys.argv[1:])
    root.mkdir()
    source = score(prior)
    (root/"fall.ostf").write_bytes(source)
    render_pair(root,source)
    bounds(root)
    measure(root)
    verify(root,source)
