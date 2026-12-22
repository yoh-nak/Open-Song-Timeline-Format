"""Rotate syllables across the same four note positions and both assignments."""
from pathlib import Path
import sys

from s_vowels import compare,encode,phrase,previous_by_voice,process,render,rms,save
import cmath
import math


def orders():
    for i in range(4):
        yield "aeou"[i:]+"aeou"[:i]


def projections(note,curve):
    """Local fundamental against integrated score frequency, at 48 kHz."""
    phase=0.
    basis=[]
    pts=curve["points"]
    segment=0
    for i in range(1440):
        f=note["startFrame"]+i
        while f>=pts[segment+1]["frame"]:
            segment+=1
        p,q=pts[segment:segment+2]
        cents=p["value"]+(q["value"]-p["value"])*(f-p["frame"])/(q["frame"]-p["frame"])
        basis.append(cmath.exp(-2j*math.pi*phase))
        phase+=440*2**((note["midi"]-69+cents/100)/12)/48000
    def window(start,size):
        return [(i,basis[i]*math.sin(math.pi*(i-start)/size)**2) for i in range(start,start+size)]
    width=round(2*48000/(440*2**((note["midi"]-69)/12)))
    return [window(center-width//2,width) for center in (324,444,564,684,1152)]


def component(wave,windows):
    return [sum(wave[i]*w for i,w in window) for window in windows]


def select(note,curve,x,y):
    """Keep the original when the fundamental is weak or the attack is stable."""
    if not 55<=note["midi"]<=96 or min(len(x),len(y))<1440:
        return 0
    windows=projections(note,curve)
    def error(wave):
        z=component(wave,windows)
        if any(abs(v)<len(win)*16 for v,win in zip(z,windows)):
            return math.inf
        return sum(cmath.phase(v*z[-1].conjugate())**2 for v in z[:-1])
    best=error(x)
    if not math.isfinite(best):
        return 0
    weight=0
    for k in (.25,.5,.75,1.):
        candidate=[round(a+k*(b-a)) for a,b in zip(x,y)]
        if abs(rms(candidate[:480])-rms(x[:480]))>=.01*rms(x[:480]):
            continue
        if any(abs(rms(candidate[i:i+240])-rms(x[i:i+240]))>.05*rms(x[i:i+240])
               for i in range(0,481,120)):
            continue
        cost=error(candidate)
        if cost<best:
            best,weight=cost,k
    return weight


def adaptive(job,samples,events):
    result,changes=process(job,samples,events)
    for row in changes:
        if row.get("status")!="blended":
            continue
        n=next(n for n in job["notes"] if n["id"]==row["noteId"])
        curve=next(c for c in job["pitchCurves"] if c["id"]==row["curveId"])
        start=n["startFrame"]-job["pcm"]["startFrame"]
        x=samples[start:start+1440]
        y=result[start:start+1440]
        k=select(n,curve,x,y)
        final=[round(a+k*(b-a)) for a,b in zip(x[:720],y[:720])]
        result[start:start+720]=final
        row["candidateWeight"]=k
        row["candidateRms"]=row.pop("entryRms")
        row["outputRms"]=rms(final[:480])
        if not k:
            row.update(status="unchanged",reason="originalSelected",envelopeApplied=False)
    return result,changes


def audition(folder,source):
    if (folder/"paired.ostf").read_bytes()!=source:
        raise ValueError("unexpected vowel rotation")
    takes=previous_by_voice(folder/"edit")
    previous=compare(takes,source,processor=process)[2]
    changes,_,mix=compare(takes,source,processor=adaptive)
    job=takes["voice.lead"][0]
    report=dict(sourceSha256=job["sourceSha256"],startFrame=job["pcm"]["startFrame"],
                frameCount=len(mix),voices=changes)
    (folder/"selected.json").write_bytes(encode(report))
    for name,data in (("fixed",previous),("selected",mix)):
        gain=2048/rms(data)
        save(folder/(name+".wav"),[round(v*gain) for v in data])


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for order in orders():
        source=phrase(order)
        (root/order).mkdir()
        for label in ("original","reverse"):
            folder=root/order/label
            render(folder,reverse=label=="reverse",source=source)
            audition(folder,source)
