"""Restore the soft onset envelope after phase-matched cycle blending."""
from pathlib import Path

from bend_si import compare,encode,previous_by_voice,rms,save,smooth,track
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



def fit(x,y):
    # Fit overlapping windows first, then restore the non-overlapping targets.
    result=y[:]
    for _ in range(4):
        gains=[]
        for i in range(0,481,120):
            a,b=rms(x[i:i+240]),rms(result[i:i+240])
            if min(a,b)<128:
                return y
            gains.append(max(.7,min(1.3,a/b)))
        for i in range(73,719):
            if i<120:
                g=1+(gains[0]-1)*smooth((i-72)/48)
            elif i<600:
                j=i//120-1
                g=gains[j]+(gains[j+1]-gains[j])*smooth((i%120)/120)
            else:
                g=1+(gains[4]-1)*smooth((719-i)/119)
            result[i]*=g
    result=shape(x,[round(v) for v in result])
    if max(map(abs,result))>32767 or max(map(abs,result))>1.10*max(map(abs,x)):
        return shape(x,y)
    return result


def contour(job,samples,events):
    return balance(job,samples,events,overlap=True)


def balance(job,samples,events,*,overlap=False):
    if overlap:
        result,changes=track(job,samples,events,reinforce=True,contour=True)
    else:
        result,changes=reinforce(job,samples,events)
    eligible={c["id"] for c in job["pitchCurves"] if len(c["points"])>2}
    for row in changes:
        if row.get("curveId") not in eligible:
            continue
        start=row["endFrame"]-job["pcm"]["startFrame"]-720
        original=samples[start:start+720]
        before=result[start:start+720]
        after=fit(original,before) if overlap else shape(original,before)
        result[start:start+720]=after
        row["envelopeApplied"]=after!=before
        row["entryRms"]=[rms(w[:480]) for w in (original,before,after)]
    return result,changes


def audition(folder,source,*,overlap=False):
    name="contour" if overlap else "balanced"
    if (folder/"paired.ostf").read_bytes()!=source:
        raise ValueError("unexpected turn score")
    takes=previous_by_voice(folder/"edit")
    changes,_,mix=compare(takes,source,processor=contour if overlap else balance)
    job=takes["voice.lead"][0]
    gain=2048/rms(mix)
    save(folder/f"{name}.wav",[round(v*gain) for v in mix])
    report=dict(sourceSha256=job["sourceSha256"],startFrame=job["pcm"]["startFrame"],
                frameCount=len(mix),voices=changes,gain=gain)
    (folder/f"{name}.json").write_bytes(encode(report))


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("--contour",action="store_true",help="Fit overlapping windows and shorten the cycle fade")
    args=parser.parse_args()
    for kind in ("early","turns","middle"):
        for label in ("original","reverse"):
            audition(args.folder/kind/label,score_for(kind),overlap=args.contour)
