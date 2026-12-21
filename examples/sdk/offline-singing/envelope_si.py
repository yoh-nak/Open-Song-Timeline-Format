"""Restore the soft onset envelope after phase-matched cycle blending."""
from pathlib import Path
import sys

from bend_si import compare,encode,previous_by_voice,rms,save,smooth
from residual_si import reinforce,score_for


def shape(x,y):
    """Fit three 5 ms RMS targets at 48 kHz with smooth gain between centers."""
    result=y[:]
    for _ in range(4):
        gains=[]
        for i in (0,240,480):
            a,b=rms(x[i:i+240]),rms(result[i:i+240])
            if min(a,b)<128:
                return y
            gains.append(max(.7,min(1.3,a/b)))
        for i in range(73,719):
            if i<144:
                g=1+(gains[0]-1)*smooth((i-72)/72)
            elif i<336:
                g=gains[0]+(gains[1]-gains[0])*smooth((i-144)/192)
            elif i<552:
                g=gains[1]+(gains[2]-gains[1])*smooth((i-336)/216)
            else:
                g=1+(gains[2]-1)*smooth((719-i)/167)
            result[i]*=g
    result=[round(v) for v in result]
    if max(map(abs,result))>32767 or max(map(abs,result))>1.12*max(map(abs,x)):
        return y
    return result



def balance(job,samples,events):
    result,changes=reinforce(job,samples,events)
    eligible={c["id"] for c in job["pitchCurves"] if len(c["points"])>2}
    for row in changes:
        if row.get("curveId") not in eligible:
            continue
        start=row["endFrame"]-job["pcm"]["startFrame"]-720
        original=samples[start:start+720]
        before=result[start:start+720]
        after=shape(original,before)
        result[start:start+720]=after
        row["envelopeApplied"]=after!=before
        row["entryRms"]=[rms(w[:480]) for w in (original,before,after)]
    return result,changes


def audition(folder,source):
    if (folder/"paired.ostf").read_bytes()!=source:
        raise ValueError("unexpected turn score")
    takes=previous_by_voice(folder/"edit")
    changes,_,mix=compare(takes,source,processor=balance)
    job=takes["voice.lead"][0]
    gain=2048/rms(mix)
    save(folder/"balanced.wav",[round(v*gain) for v in mix])
    report=dict(sourceSha256=job["sourceSha256"],startFrame=job["pcm"]["startFrame"],
                frameCount=len(mix),voices=changes,gain=gain)
    (folder/"balanced.json").write_bytes(encode(report))


if __name__=="__main__":
    for kind in ("early","turns","middle"):
        for label in ("original","reverse"):
            audition(Path(sys.argv[1])/kind/label,score_for(kind))
