"""Bounded high /sa/ correction on the three-register offline fixture."""
import cmath
import math
from pathlib import Path
import sys

from register_sa import compare,encode,previous_by_voice,save,score
from rotate_s import adaptive
from bend_si import cycle_sample,smooth,rms


def align(wave,note,curve,*,scale=None):
    """Bounded intra-vowel phase correction for the 48 kHz high /a/ fixture."""
    if note["midi"]!=81 or len(wave)<1600:
        return wave
    pts=curve["points"]
    phase=0.
    z=[]
    segment=0
    for i in range(1600):
        f=note["startFrame"]+i
        while f>=pts[segment+1]["frame"]:
            segment+=1
        p,q=pts[segment:segment+2]
        cents=p["value"]+(q["value"]-p["value"])*(f-p["frame"])/(q["frame"]-p["frame"])
        z.append(wave[i]*cmath.exp(-1j*phase))
        phase+=math.tau*880*2**(cents/1200)/48000
    def probe(t):
        return sum(z[t+j]*(1+math.cos(math.pi*j/84)) for j in range(-84,85))
    ref=probe(1200)
    knots=[probe(t) for t in range(180,1441,60)]
    if min(map(abs,[ref]+knots))<84*64:
        return wave
    offsets=[-cmath.phase(v*ref.conjugate())*48000/(880*math.tau) for v in knots]
    if max(map(abs,offsets))>6:
        return wave
    out=wave[:]
    previous=179
    for i in range(180,1440):
        j,u=divmod(i-180,60)
        shift=offsets[j]+(offsets[j+1]-offsets[j])*u/60
        shift*=smooth((i-180)/120)*smooth((1439-i)/300)
        if scale is not None:
            shift*=scale[i]
        position=i+shift
        if not previous<position<1440:
            return wave
        previous=position
        out[i]=round(cycle_sample(wave,0,position,len(wave)))
    if max(map(abs,out))>32767:
        return wave
    for t in range(0,1201,120):
        baseline=rms(wave[t:t+240])
        if abs(rms(out[t:t+240])-baseline)>.05*baseline:
            return wave
    return out


def correct(job,samples,events):
    result,changes=adaptive(job,samples,events)
    for row in changes:
        if row.get("vowelSymbol")!="a" or row.get("status")!="blended":
            continue
        note=next(n for n in job["notes"] if n["id"]==row["noteId"])
        if note["midi"]!=81 or note["endFrame"]-note["startFrame"]<1600:
            continue
        curve=next(c for c in job["pitchCurves"] if c["id"]==row["curveId"])
        start=note["startFrame"]-job["pcm"]["startFrame"]
        wave=result[start:start+1600]
        out=align(wave,note,curve)
        result[start:start+1600]=out
        row["phaseAdjusted"]=out!=wave
        row["phaseWindow"]=[note["startFrame"]+180,note["startFrame"]+1440]
        row["outputRms"]=rms(out[:480])
    return result,changes


def audition(folder):
    source=score(81)
    if (folder/"paired.ostf").read_bytes()!=source:
        raise ValueError("expected the high register score")
    takes=previous_by_voice(folder/"edit")
    changes,_,mix=compare(takes,source,processor=correct)
    gain=2048/rms(mix)
    job=takes["voice.lead"][0]
    report=dict(sourceSha256=job["sourceSha256"],startFrame=job["pcm"]["startFrame"],
                frameCount=len(mix),voices=changes,gain=gain)
    (folder/"aligned.json").write_bytes(encode(report))
    save(folder/"aligned.wav",[round(v*gain) for v in mix])


if __name__=="__main__":
    for label in ("original","reverse"):
        audition(Path(sys.argv[1])/"81"/label)
