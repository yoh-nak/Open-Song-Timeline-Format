"""A small tempo edit across the vibrato threshold of a syllable nucleus."""
import json
from pathlib import Path
import sys

from check_tap_fall_decay import (command as base, score as slow, render, previous, arrival,
                                  excerpt, velocity_only, listening, read, samples,
                                  validate_core_vocal_references, encode, run)


def score(prior,bpm,*,authored=False):
    data=json.loads(slow(prior,"i"))
    data["timeline"]["tempoChanges"][-1]=dict(at=10560,bpm=bpm)
    if not authored:
        for track in data["tracks"]:
            curves=track["clips"][0]["vocalPerformances"][0]["pitchCurves"]
            assert curves[-1]["id"].startswith("fall.in.")
            curves.pop()
    source=encode(data)
    validate_core_vocal_references(source,1048576)
    return source


def trace(folder,i):
    j,x,_=previous(folder,i)
    vowel=j["phonemes"][25]
    a=vowel["startFrame"]-j["pcm"]["startFrame"]
    span=vowel["endFrame"]-vowel["startFrame"]
    cents=[arrival(x,a+k*48,j["notes"][15]["midi"]) for k in range(260,min(560,span//48-45),15)]
    print(folder.name,i,span,round(min(cents),2),round(max(cents),2),flush=True)
    return span,cents

def command(i):
    return base(i)+["--nucleus-vibrato"]


def check_ranges(root):
    for i in (0,1):
        short,dry=trace(root/"base",i)
        span,wet=trace(root/"revised",i)
        long,original=trace(root/"long",i)
        edge,at=trace(root/"edge",i)
        mid,half=trace(root/"mid",i)
        assert short==span==28797 and long==edge==28800 and mid==24000
        assert previous(root/"long",i)[1]==previous(root/"edge",i)[1]
        diff=max(abs(a-b) for a,b in zip(wet,at,strict=True))
        print("maximum pitch difference",diff)
        assert diff<.2 and max(dry)-min(dry)<1.5
        assert 0<max(half)-min(half)<max(wet)-min(wet)


def verify(root,prior):
    from continuous import _nucleus_depth
    for name in ("base","revised"):
        velocity_only(score(prior,90.01),root/name,root/f"extended-{name}")
    for i in (0,1):
        j,y,_=previous(root/"revised",i)
        vowel=j["phonemes"][25]
        note=j["notes"][15]
        b=vowel["startFrame"]
        origin=j["pcm"]["startFrame"]
        pos=b-origin
        for width,depth in [(19200,0.),(24000,.5),(28800,1.)]:
            event=dict(vowel,endFrame=b+width)
            assert _nucleus_depth(event,note,None)==depth
            assert not _nucleus_depth(event,note,{})
            assert not _nucleus_depth(dict(event,namespace="other"),note,None)
            assert not _nucleus_depth(event,dict(note,endFrame=b+width),None)
        cuts=(b+11999,b+12480,b+13000,b+20000,b+23517,b+28796,b+28820)
        parts=[excerpt(root/"revised",i,l,r,command(i))[0] for l,r in zip(cuts,cuts[1:])]
        assert b"".join(parts)==y[2*(cuts[0]-origin):2*(cuts[-1]-origin)]
    left,right,mix = [samples(read(root/"extended-revised"/f"{n}.wav")) for n in ("0","1","mix")]
    assert all((u+v)//2 == m for u,v,m in zip(left,right,mix,strict=True))
    listening(root,len(mix),pos)

    data = json.loads(score(prior,90.01))
    curves = data["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    curves.append(json.loads(score(prior,90.01,authored=True))["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"][-1])
    changed = encode(data)
    validate_core_vocal_references(changed,1048576)
    for name,reuse in [("edit",root/"revised"),("fresh",None)]:
        run(changed,root/name,command(0),routes={"voice.lower":command(1)},strict=True,mix=True,reuse=reuse)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (root/"edit"/name).read_bytes()==(root/"fresh"/name).read_bytes()
    assert (root/"edit/1.wav").read_bytes()!=(root/"revised/1.wav").read_bytes()
    for i,mode in enumerate(("reused","partial")):
        assert json.loads((root/"edit"/f"{i}.report.json").read_bytes())["mode"]==mode


    _,pitch=trace(root/"edit",1)
    assert max(abs(c+20) for c in pitch)<1


if __name__=="__main__":
    prior,root=map(Path,sys.argv[1:])
    root.mkdir()
    for name,bpm,cmd in [("base",90.01,base),("long",90,base),("revised",90.01,command),
                         ("edge",90,command),("mid",108,command)]:
        render(score(prior,bpm),root/name,cmd)
    check_ranges(root)
    verify(root,prior)
