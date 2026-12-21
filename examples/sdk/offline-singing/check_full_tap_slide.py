"""Check a pre-note tap shorter than twelve milliseconds in both voices."""
import base64
import json
import math
from pathlib import Path
import sys

from check_brief_tap_bridge import route, encode, previous, run, excerpt, validate_core_vocal_references
from check_short_si import listening, velocity_only, read, samples
from checkpoint_excerpt import plan
import continuous


def command(i,full=True):
    return route(i)+["--tap-curve"]+(["--full-tap-slide"] if full else [])


def score(prior):
    data = json.loads((prior/"short.ostf").read_bytes())
    for i,track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        left,tap,right = perf["phonemeEvents"][16:19]
        assert [p["symbol"] for p in (left,tap,right)]==["i","ɾ","a"]
        delta = tap["duration"]-15
        left["duration"] += delta
        tap["start"] += delta
        tap["duration"] -= delta
        if i:
            a,b = clip["notes"][10:12]
            perf["pitchCurves"].extend([
                dict(id="leave",targetNoteId=a["id"],unit="cents",interpolation="linear",
                     points=[dict(at=a["start"],value=0),dict(at=tap["start"],value=25)]),
                dict(id="arrive",targetNoteId=b["id"],unit="cents",interpolation="step",
                     points=[dict(at=b["start"],value=-20)])])
    source = encode(data)
    validate_core_vocal_references(source,1048576)
    return source


def render_pair(root,source):
    for name,full in [("base",False),("revised",True)]:
        folder = root/name
        run(source,folder,command(0,full),routes={"voice.lower":command(1,full)},strict=True,mix=True)
        velocity_only(source,folder,root/f"extended-{name}")
        print(name,flush=True)


def oscillator(folder,i,index=17):
    # Measure the engine's excitation frequency, not a perceived pitch
    # estimate from a contact lasting only a few cycles.
    job,raw,states = previous(folder,i)
    tap = job["phonemes"][index]
    a,b = tap["startFrame"],tap["endFrame"]
    context = plan(job,states,a-1,b+1)
    origin = context["pcm"]["startFrame"]
    f0 = {}
    pulse = continuous.glottal_pulse
    def watch(*args,**kwargs):
        local = sys._getframe(1).f_locals
        frame = local["frame"]
        if a-1 <= frame <= b:
            f0[frame] = local["hz"]
        return pulse(*args,**kwargs)
    continuous.glottal_pulse = watch
    try:
        profile = ("compact-unrounded","extended")[i]
        result = continuous.render(context,job["capabilities"],continuous.PROFILES[profile])
    finally:
        continuous.glottal_pulse = pulse
    audio = base64.b64decode(result["audio"])
    offset = job["pcm"]["startFrame"]
    assert audio[2*(a-1-origin):2*(b+1-origin)]==raw[2*(a-1-offset):2*(b+1-offset)]
    cents = [1200*math.log2(f0[t]/440) for t in range(a-1,b+1)]
    steps = [v-u for u,v in zip(cents,cents[1:])]
    print(i,folder.name,a,b,cents[:2],cents[-2:],max(map(abs,steps)),flush=True)
    return steps


def gates(root):
    job,_,_ = previous(root/"revised",1)
    notes = {n["id"]:n for n in job["notes"]}
    left,right = job["phonemes"][16:18]
    a,b = left["resolvedNoteId"],right["resolvedNoteId"]
    curves = {a:dict(interpolation="step",points=[dict(frame=notes[a]["startFrame"],value=25)]),
              b:dict(interpolation="linear",points=[dict(frame=notes[b]["startFrame"],value=-20)])}
    def offsets(l,r,lanes,enabled):
        return continuous._pre_note_bend(l,r,notes,lanes,{"ɾ"},full_tap=enabled)
    for delta in (-12,-3,0,3,12):
        notes[b]["midi"] = notes[a]["midi"]+delta
        for width in range(1,577):
            cut = right["endFrame"]-width
            l,r = dict(left,endFrame=cut),dict(right,startFrame=cut)
            assert offsets(l,r,{},True)==(-100*delta,0.)
            bend = -100*delta+45
            expected = (bend,-20) if abs(bend)<=1200 else (0.,0.)
            assert offsets(l,r,curves,True)==expected
            assert offsets(dict(l,endFrame=cut-1),r,curves,True)==(0.,0.)
            if width==576:
                assert offsets(l,r,curves,True)==offsets(l,r,curves,False)
    print("2880 gate and interval pairs",flush=True)


def arrival(raw,edge,midi):
    # A single 24 ms window. Later windows would overlap the following rest.
    x = samples(raw)
    start = edge+480
    u = x[start:start+1152]
    power = sum(v*v for v in u)
    period = 48000/(440*2**((midi-69)/12))
    def corr(lag):
        v = x[start+lag:start+lag+len(u)]
        return sum(a*b for a,b in zip(u,v))/math.sqrt(power*sum(a*a for a in v))
    r = {k:corr(k) for k in range(round(.9*period),round(1.1*period)+1)}
    best = max(r,key=r.get)
    assert r[best]>.8 and min(r)<best<max(r)
    shift = .5*(r[best-1]-r[best+1])/(r[best-1]-2*r[best]+r[best+1])
    return 1200*math.log2(period/(best+shift))


def verify(root,source):
    for i in (0,1):
        j,x,_ = previous(root/"base",i)
        k,y,_ = previous(root/"revised",i)
        assert {f for f in j if j[f]!=k[f]}=={"capabilities","requestId"}
        assert j["capabilities"]["range"]==k["capabilities"]["range"]
        tap = j["phonemes"][17]
        a,b = tap["startFrame"],tap["endFrame"]
        origin = j["pcm"]["startFrame"]
        pos = a-origin
        measured = arrival(y,b-origin,j["notes"][11]["midi"])
        assert abs(measured-(0 if not i else -20)) < .5
        assert x[:2*pos]==y[:2*pos] and x[2*pos:2*(b-origin)]!=y[2*pos:2*(b-origin)]
        cuts = (a-384,a,a+100,b-1,b,b+480)
        parts = [excerpt(root/"revised",i,l,r,command(i))[0] for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts)==y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
    left,right,mix = [samples(read(root/"extended-revised"/f"{n}.wav")) for n in ("0","1","mix")]
    assert all((u+v)//2 == m for u,v,m in zip(left,right,mix,strict=True))
    listening(root,len(mix),pos)

    data = json.loads(source)
    curves = data["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    curves[-1]["points"][0]["value"] = 15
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
    (root/"tap.ostf").write_bytes(source)
    render_pair(root,source)
    gates(root)
    for i in (0,1):
        before = oscillator(root/"base",i)
        after = oscillator(root/"revised",i)
        assert before[0]>140 and max(map(abs,after)) < 1
        assert abs(after[0]) < .01 and abs(after[-1]) < .01
    verify(root,source)
