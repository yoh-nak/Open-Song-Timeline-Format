"""Check level, pitch and checkpoint continuity after descending /ɾ/."""
import math
import struct

from check_wide_tap_slide import command as wide
from continuous import _settle_tap_fall
import json
from pathlib import Path
import sys

from check_full_tap_slide import (arrival, command as narrow, encode, excerpt, listening,
                                  previous, read, run, samples, validate_core_vocal_references,
                                  velocity_only, oscillator)

def command(i,enabled=True):
    return wide(i)+(["--tap-fall"] if enabled else [])


def controls():
    for duration,body,strength in [(4320,1000,1),(6000,10,1),(6000,2000,1),(6000,1000,0)]:
        audio = bytearray(struct.pack("<h",1500)*960+struct.pack("<h",body)*(duration-960))
        original = bytes(audio)
        _settle_tap_fall(audio,0,duration,strength)
        assert audio == original


def excess(raw,pos):
    y = samples(raw)
    def power(a,b):
        v=y[pos+48*a:pos+48*b]
        return sum(x*x for x in v)/len(v)
    return 10*math.log10(power(0,20)/power(50,90))


def render_pair(root,source):
    for name,wide in [("base",False),("revised",True)]:
        folder = root/name
        run(source,folder,command(0,wide),routes={"voice.lower":command(1,wide)},strict=True,mix=True)
        velocity_only(source,folder,root/f"extended-{name}")
        print(name,flush=True)


def verify(root,source):
    for i in (0,1):
        j,x,_ = previous(root/"base",i)
        k,y,_ = previous(root/"revised",i)
        assert {f for f in j if j[f]!=k[f]}=={"capabilities","requestId"}
        assert k["capabilities"]["range"]["stateFormat"]==j["capabilities"]["range"]["stateFormat"]+"+tap-fall/1"
        tap = j["phonemes"][24]
        a,b = tap["startFrame"],tap["endFrame"]
        origin = j["pcm"]["startFrame"]
        pos = b-origin
        assert x[:2*pos]==y[:2*pos] and x[2*(pos+3072):]==y[2*(pos+3072):]
        before,after = excess(x,pos),excess(y,pos)
        print(i,before,after,flush=True)
        assert 0 < after < before-.1
        measured = arrival(y,b-origin,j["notes"][15]["midi"])
        assert abs(measured-(0 if not i else -20)) < 1
        cuts = (b-384,b,b+100,b+960,b+3071,b+3072,b+4800)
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
    source = (prior/"fall.ostf").read_bytes()
    controls()
    render_pair(root,source)
    verify(root,source)
