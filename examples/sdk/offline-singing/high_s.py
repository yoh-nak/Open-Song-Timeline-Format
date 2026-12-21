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


def sliding(wave,note,curve):
    """Hann-window levels at every center from frame 120 through 1560."""
    # The last changed sample is at most 1438. Later windows cancel exactly.
    basis=[]
    phase=0.
    pts=curve["points"]
    for i in range(1680):
        t=note["startFrame"]+i
        p,q=next((p,q) for p,q in zip(pts,pts[1:]) if p["frame"]<=t<=q["frame"])
        cents=p["value"]+(q["value"]-p["value"])*(t-p["frame"])/(q["frame"]-p["frame"])
        basis.append(cmath.exp(-1j*phase))
        phase+=math.tau*880*2**(cents/1200)/48000
    # Split the shifted cosine into two fixed quadratures. Prefix sums
    # keep the cost linear even with a one-sample hop.
    twiddle=[cmath.exp(1j*math.pi*i/120) for i in range(1680)]
    levels=[]
    for h in range(1,6):
        plain,cosine,sine=[0j],[0j],[0j]
        for i,b in enumerate(basis):
            v=wave[i]*b**h
            plain.append(plain[-1]+v)
            cosine.append(cosine[-1]+v*twiddle[i].real)
            sine.append(sine[-1]+v*twiddle[i].imag)
        amplitudes=[]
        for t in range(120,1561):
            a,b=t-120,t+120
            amplitudes.append(abs(plain[b]-plain[a]+twiddle[t].real*(cosine[b]-cosine[a])
                                  +twiddle[t].imag*(sine[b]-sine[a])))
        if h==1:
            fundamental=amplitudes
        else:
            levels.extend(20*math.log10(max(.01,v/max(1.,f))) for v,f in zip(amplitudes,fundamental))
    return levels


def preserve(wave,note,curve,*,measure=spectrum):
    candidate=align(wave,note,curve)
    if candidate==wave:
        return wave,0.,0.
    original=measure(wave,note,curve)
    weights=(k/16 for k in range(16,0,-1)) if measure is sliding else (1.,.75,.5,.25,.125)
    for weight in weights:
        out=[round(a+weight*(b-a)) for a,b in zip(wave,candidate)]
        delta=max(abs(a-b) for a,b in zip(original,measure(out,note,curve)))
        if delta>.5:
            continue
        if all(abs(rms(out[i:i+240])-rms(wave[i:i+240]))<=.05*rms(wave[i:i+240])
               for i in range(0,1201,120)):
            return out,weight,delta
    return wave,0.,0.


def correct(job,samples,events,*,dense=False,local=None):
    if local and not dense:
        raise ValueError("local shift requires sliding windows")
    size=1680 if dense else 1600
    result,changes=adaptive(job,samples,events)
    for row in changes:
        if row.get("vowelSymbol") not in ("a","e","o","u") or row.get("status")!="blended":
            continue
        note=next(n for n in job["notes"] if n["id"]==row["noteId"])
        if note["midi"]!=81 or note["endFrame"]-note["startFrame"]<size:
            continue
        curve=next(c for c in job["pitchCurves"] if c["id"]==row["curveId"])
        start=note["startFrame"]-job["pcm"]["startFrame"]
        wave=result[start:start+size]
        if local:
            out,weight,delta=local(wave,note,curve)
            row["minShiftScale"]=weight
        else:
            out,weight,delta=preserve(wave,note,curve,measure=sliding if dense else spectrum)
            row["phaseWeight"]=weight
        result[start:start+size]=out
        row.update(phaseStatus="applied" if weight else "bypassed",maxHarmonicChangeDb=delta,outputRms=rms(out[:480]))
    return result,changes


def audition(folder,source,*,dense=False,local=None):
    name="local" if local else "sliding" if dense else "high"
    if (folder/"paired.ostf").read_bytes()!=source:
        raise ValueError("unexpected vowel rotation")
    takes=previous_by_voice(folder/"edit")
    def processor(job,samples,events):
        return correct(job,samples,events,dense=dense,local=local)
    changes,_,mix=compare(takes,source,processor=processor)
    job=takes["voice.lead"][0]
    gain=2048/rms(mix)
    report=dict(sourceSha256=job["sourceSha256"],startFrame=job["pcm"]["startFrame"],
                frameCount=len(mix),voices=changes,gain=gain)
    (folder/f"{name}.json").write_bytes(encode(report))
    save(folder/f"{name}.wav",[round(v*gain) for v in mix])


if __name__=="__main__":
    for order in orders():
        for label in ("original","reverse"):
            audition(Path(sys.argv[1])/order/label,phrase(order))
