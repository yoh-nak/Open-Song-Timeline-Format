"""Five IPA vowels across 72 to 104 BPM, including checkpoint and edit parity."""
from check_tap_fall import (command as previous_command, excess, previous, run, encode,
                            validate_core_vocal_references, samples, arrival, excerpt,
                            velocity_only, listening, read)
import json
import math
from pathlib import Path
import sys


def score(prior,vowel):
    data=json.loads((prior/"fall.ostf").read_bytes())
    data["timeline"]["tempoChanges"][3]["bpm"]=72
    lyrics=data["lyrics"]
    unit=next(u for u in lyrics["units"] if u["id"]=="syllable.15")
    unit["text"]=unit["pronunciation"]="r"+vowel
    unit["phonetics"][0]["symbols"]=["ɾ",vowel]
    phrase=lyrics["phrases"][2]
    phrase["text"]=phrase["text"].replace("sirena","sir"+vowel+"na")
    for track in data["tracks"]:
        track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][25]["symbol"]=vowel
    source=encode(data)
    validate_core_vocal_references(source,1048576)
    return source


def render(source,folder,cmd):
    run(source,folder,cmd(0),routes={"voice.lower":cmd(1)},strict=True,mix=True)


def command(i):
    return previous_command(i)+["--tap-fall-decay"]


def levels(raw,pos):
    y=samples(raw)
    def level(a,b):
        v=y[pos+48*a:pos+48*b]
        return 10*math.log10(sum(x*x for x in v)/len(v))
    body=level(50,90)
    return level(0,20)-body,level(20,40)-body


def compare(base,revised,v):
    for i in (0,1):
        j,x,_=previous(base,i)
        k,y,_=previous(revised,i)
        assert {f for f in j if j[f]!=k[f]}=={"capabilities","requestId"}
        assert j["capabilities"]["range"]==k["capabilities"]["range"]
        event=j["phonemes"][25]
        assert event["symbol"]==v and event["startFrame"]==312697
        pos=event["startFrame"]-j["pcm"]["startFrame"]
        assert x[:2*pos]==y[:2*pos] and x[2*(pos+3072):]==y[2*(pos+3072):]
        a,b=levels(x,pos)
        c,d=levels(y,pos)
        print(v,i,x==y,*(round(n,4) for n in (a,b,c,d)),flush=True)
        if i==0 and v in "iu":
            assert 0<c<a and abs(d)<.2 and abs(c-d)<abs(a-b)/2
        else:
            assert x==y


def detail(root,source):
    for name in ("base","revised"):
        velocity_only(source,root/name,root/f"extended-{name}")
    for i in (0,1):
        j,y,_=previous(root/"revised",i)
        b=j["phonemes"][25]["startFrame"]
        origin=j["pcm"]["startFrame"]
        pos=b-origin
        measured=arrival(y,pos,j["notes"][15]["midi"])
        print("arrival",i,measured,flush=True)
        assert abs(measured-(0 if not i else -20)) < 1
        cuts=(b-384,b,b+96,b+960,b+3071,b+3072,b+4800)
        parts=[excerpt(root/"revised",i,l,r,command(i))[0] for l,r in zip(cuts,cuts[1:])]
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


if __name__=="__main__":
    prior,root=map(Path,sys.argv[1:])
    root.mkdir()
    for v in "iuoae":
        folder=root/v
        folder.mkdir()
        source=score(prior,v)
        render(source,folder/"base",previous_command)
        render(source,folder/"revised",command)
        compare(folder/"base",folder/"revised",v)
        if v=="i":
            detail(folder,source)
