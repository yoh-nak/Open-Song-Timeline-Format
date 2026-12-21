"""Mix-only de-essing for simultaneous IPA /s/ spans in a verified duet."""
import json
import math
from pathlib import Path
import struct
import sys

from connected_mix import combine,previous_by_voice,rms,save


def overlaps(j,k):
    def gates(job):
        return [(p["startFrame"],p["endFrame"]) for p in job["phonemes"]
                if p["alphabet"]=="ipa" and p.get("namespace") is None and p["symbol"]=="s"]
    lower=iter(gates(k))
    other=next(lower,None)
    for a,b in gates(j):
        while other and other[0]<b:
            left,right=max(a,other[0]),min(b,other[1])
            if left<right:
                yield left,right
            if other[1]>b:
                break
            other=next(lower,None)


def reduce_pair(x,y,mix):
    """Apply a single smoothed high-band cut per intersection, no added delay."""
    n=len(mix)
    if n<=576:
        return 0.
    # Symmetric 17-tap binomial low pass. The residual is the detector band.
    kernel=[math.comb(16,i)/65536 for i in range(17)]
    def high(samples):
        return [samples[i]-sum(c*v for c,v in zip(kernel,samples[i-8:i+9]))
                for i in range(8,n-8)]
    u,v=high(x),high(y)
    strongest=max(sum(t*t for t in u),sum(t*t for t in v))
    combined=sum((a+b)**2 for a,b in zip(u,v))
    if combined<=strongest or strongest<64**2*n:
        return 0.
    # Keep some reinforcement. Never amplify a cancelled or weak pair.
    amount=min(.45,1-math.sqrt(strongest/combined))*min(1,(n-576)/576)
    ramp=min(384,(n-16)//3)
    for i,h in enumerate(high(mix),8):
        t=min(1,(i-8)/ramp,(n-9-i)/ramp)
        mix[i]=round(mix[i]-amount*t*t*(3-2*t)*h)
    return amount


def pair(lead,backing):
    info,_,before=combine(lead,backing,voice_ends=True)
    origin=info["pcm"]["startFrame"]
    after=before.copy()
    info["sibilantOverlaps"]=[]
    for a,b in overlaps(lead[0],backing[0]):
        start,end=a-origin,b-origin
        if not 0<=start<end<=min(len(lead[1]),len(backing[1]))//2:
            raise ValueError("invalid /s/ range")
        x,y=(struct.unpack_from(f"<{end-start}h",stem[1],2*start) for stem in (lead,backing))
        part=before[start:end]
        amount=reduce_pair(x,y,part)
        after[start:end]=part
        info["sibilantOverlaps"].append(dict(startFrame=a,endFrame=b,amount=amount))
    return info,before,after


def audition(root):
    takes={s:previous_by_voice(root/s/"edit") for s in ("compact","extended")}
    for lead,a in takes.items():
        for lower,b in takes.items():
            info,x,y=pair(a["voice.lead"],b["voice.lower"])
            folder=root/"paired"/(lead+"-"+lower)
            folder.mkdir(parents=True,exist_ok=True)
            save(folder/"mix.wav",y)
            (folder/"placement.json").write_text(json.dumps(info,indent=2)+"\n",encoding="utf8")
            for name,data in (("before",x),("after",y)):
                scale=2048/rms(data)
                save(folder/(name+".wav"),[round(v*scale) for v in data])


if __name__=="__main__":
    audition(Path(sys.argv[1]))
