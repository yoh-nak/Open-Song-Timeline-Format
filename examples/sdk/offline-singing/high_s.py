"""High /s/ syllables with bounded changes to relative harmonic levels."""
import cmath
import math
from pathlib import Path
import sys

from peak_sa import adaptive,align,compare,encode,previous_by_voice,rms,save
from rotate_s import orders,phrase


def spectrum(wave,note,curve):
    """H2–H5 relative to H1 in nine overlapping 5 ms windows, floored at -40 dB."""
    ph=0.
    basis=[]
    pts=curve["points"]
    for i in range(1440):
        t=note["startFrame"]+i
        p,q=next((p,q) for p,q in zip(pts,pts[1:]) if p["frame"]<=t<=q["frame"])
        cents=p["value"]+(q["value"]-p["value"])*(t-p["frame"])/(q["frame"]-p["frame"])
        basis.append(cmath.exp(-1j*ph))
        ph+=math.tau*880*2**(cents/1200)/48000
    levels=[]
    for center in range(360,1321,120):
        amps=[abs(sum(wave[center+j]*basis[center+j]**h*(1+math.cos(math.pi*j/120))
                      for j in range(-120,120))) for h in range(1,6)]
        levels.extend(20*math.log10(max(.01,v/max(1.,amps[0]))) for v in amps[1:])
    return levels


def preserve(wave,note,curve):
    candidate=align(wave,note,curve)
    if candidate==wave:
        return wave,0.,0.
    original=spectrum(wave,note,curve)
    for weight in (1.,.75,.5,.25,.125):
        out=[round(a+weight*(b-a)) for a,b in zip(wave,candidate)]
        delta=max(abs(a-b) for a,b in zip(original,spectrum(out,note,curve)))
        if delta>.5:
            continue
        if all(abs(rms(out[i:i+240])-rms(wave[i:i+240]))<=.05*rms(wave[i:i+240])
               for i in range(0,1201,120)):
            return out,weight,delta
    return wave,0.,0.


def correct(job,samples,events):
    result,changes=adaptive(job,samples,events)
    for row in changes:
        if row.get("vowelSymbol") not in ("a","e","o","u") or row.get("status")!="blended":
            continue
        note=next(n for n in job["notes"] if n["id"]==row["noteId"])
        if note["midi"]!=81 or note["endFrame"]-note["startFrame"]<1600:
            continue
        curve=next(c for c in job["pitchCurves"] if c["id"]==row["curveId"])
        start=note["startFrame"]-job["pcm"]["startFrame"]
        wave=result[start:start+1600]
        out,weight,delta=preserve(wave,note,curve)
        result[start:start+1600]=out
        row.update(phaseStatus="applied" if weight else "bypassed",phaseWeight=weight,maxHarmonicChangeDb=delta,outputRms=rms(out[:480]))
    return result,changes


def audition(folder,source):
    if (folder/"paired.ostf").read_bytes()!=source:
        raise ValueError("unexpected vowel rotation")
    takes=previous_by_voice(folder/"edit")
    changes,_,mix=compare(takes,source,processor=correct)
    job=takes["voice.lead"][0]
    gain=2048/rms(mix)
    report=dict(sourceSha256=job["sourceSha256"],startFrame=job["pcm"]["startFrame"],
                frameCount=len(mix),voices=changes,gain=gain)
    (folder/"high.json").write_bytes(encode(report))
    save(folder/"high.wav",[round(v*gain) for v in mix])


if __name__=="__main__":
    for order in orders():
        for label in ("original","reverse"):
            audition(Path(sys.argv[1])/order/label,phrase(order))
