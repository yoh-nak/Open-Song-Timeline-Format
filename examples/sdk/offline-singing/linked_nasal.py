"""Matched, blinded comparisons of a sung fourth through /n/ in both directions."""
import json
import math
from pathlib import Path
import secrets
import sys

from blind_phrase import blind
from blind_turn import page
from check_linked_s import db, edited, encode, engine, previous, read_stem, run, samples, score
from check_short_u import trace

PROFILES = ("extended","compact")
DIRECTIONS = ("up","down")
CASES = [(name+"-"+direction,part) for name in PROFILES for direction in DIRECTIONS
         for part in ("lead","duet")]


def phrase(direction, edit=False):
    data = json.loads(edited() if edit else score())
    if direction=="down":
        for track in data["tracks"]:
            a,b = track["clips"][0]["notes"][1:3]
            a["pitch"],b["pitch"] = b["pitch"],a["pitch"]
    return encode(data)


def command(name, revised=True):
    cmd = engine(name)+["--linked-s-release"]
    if revised:
        cmd += ["--nasal-n-support","--nasal-curve","--linked-no","--falling-no"]
    return cmd


def take(folder,part):
    return read_stem(folder/("mix.wav" if part=="duet" else "0.wav"))


def measure(folder,name,voice):
    job,raw,states = previous(folder,voice)
    positions = trace(job,states,3,name,raw)
    frames = [p["frame"] for p in states]
    assert frames[4:6]==[20600,22200]
    start,end = frames[4]-frames[3],frames[5]-frames[3]
    target = 440*2**((job["notes"][2]["midi"]-69)/12)
    def cents(i):
        return 1200*math.log2(((positions[i]-positions[i-1])%1)*48000/target)
    curve = [cents(i) for i in range(start-1,end+1)]
    # Project onto the actual moving glottal phase rather than a constant
    # frequency. This is an amplitude proxy, not a perceptual rating.
    x = samples(raw)[frames[3]-job["pcm"]["startFrame"]:]
    section = range(start+240,start+960)
    weights = [.5-.5*math.cos(math.tau*i/(len(section)-1)) for i in range(len(section))]
    def harmonic(n):
        z = sum(w*x[i]*complex(math.cos(math.tau*n*positions[i]),math.sin(math.tau*n*positions[i]))
                for i,w in zip(section,weights))
        return 20*math.log10(2*abs(z)/(32768*sum(weights)))
    return dict(peakStepCents=max(abs(b-a) for a,b in zip(curve,curve[1:])),
                startCents=curve[0],middleCents=curve[801],endCents=curve[-1],
                nasalVsVowelDb=db(x[start+240:start+960])-db(x[end+1200:end+2400]),
                harmonicDb=[harmonic(i) for i in (1,2,3)])


def generate(root):
    root.mkdir(parents=True)
    rows = []
    for direction in DIRECTIONS:
        data = phrase(direction)
        (root/(direction+".ostf")).write_bytes(data)
        for name in PROFILES:
            prefix = name+"-"+direction
            base,new = [root/(prefix+"-"+mode) for mode in ("base","revised")]
            run(data,base,command(name,False),strict=True,mix=True)
            reports = run(data,new,command(name),strict=True,mix=True,reuse=base)
            assert [r["mode"] for r in reports]==["full","full"]
            for voice in (0,1):
                a,b = [previous(folder,voice)[0] for folder in (base,new)]
                for key in ("sourceSha256","phonemes","notes","pitchCurves","pcm"):
                    assert a[key]==b[key]
                assert a["capabilities"]["range"]["stateFormat"]!=b["capabilities"]["range"]["stateFormat"]
                old,after = [measure(folder,name,voice) for folder in (base,new)]
                rows.append(dict(name=name,direction=direction,voice=voice,before=old,after=after))
                departure = -500 if direction=="up" else 500
                assert abs(old["peakStepCents"]-500)<.001 and after["peakStepCents"]<.48
                assert abs(after["startCents"]-departure)<.001 and abs(after["endCents"])<.001
                assert abs(after["middleCents"]-departure/2)<1
                print(prefix,voice,round(old["nasalVsVowelDb"],2),round(after["nasalVsVowelDb"],2),flush=True)
            if direction=="up":
                edit,fresh = root/(prefix+"-edit"),root/(prefix+"-fresh")
                change = phrase(direction,True)
                reports = run(change,edit,command(name),strict=True,mix=True,reuse=new)
                assert [r["mode"] for r in reports]==["partial","partial"]
                run(change,fresh,command(name),strict=True,mix=True)
                for i in (0,1):
                    assert previous(edit,i)==previous(fresh,i)
                assert (edit/"mix.wav").read_bytes()==(fresh/"mix.wav").read_bytes()
    (root/"measurements.json").write_bytes(encode(rows))
    blind(root,secrets.randbits(63),cases=CASES,reader=take)
    page(root,CASES,frames=51680)


if __name__=="__main__":
    generate(Path(sys.argv[1]))
