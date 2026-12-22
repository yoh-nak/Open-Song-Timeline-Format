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


def high(samples):
    kernel=[math.comb(16,i)/65536 for i in range(17)]
    return [samples[i]-sum(c*v for c,v in zip(kernel,samples[i-8:i+9]))
            for i in range(8,len(samples)-8)]


def reduce_pair(x,y,mix):
    """Apply a single smoothed high-band cut per intersection, no added delay."""
    n=len(mix)
    if n<=576:
        return 0.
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


def smooth(t):
    t=max(0.,min(1.,t))
    return t*t*(3-2*t)


def centered(values,radius):
    total=[0.]
    for value in values:
        total.append(total[-1]+value)
    for i in range(len(values)):
        a,b=max(0,i-radius),min(i+radius+1,len(values))
        yield (total[b]-total[a])/(b-a)


def friction_band(samples):
    """Symmetric Hann-windowed 4–10 kHz bandpass at 48 kHz."""
    def low(f,i):
        return 2*f/48000 if not i else math.sin(math.tau*f*i/48000)/(math.pi*i)
    taps=[(low(10000,i)-low(4000,i))*(.5+.5*math.cos(math.pi*i/16))
          for i in range(-16,17)]
    return [sum(c*v for c,v in zip(taps,samples[i-16:i+17]))
            for i in range(16,len(samples)-16)]


def reduce_local(x,y,mix,*,focused=False):
    """Follow short changes in reinforcement. Return peak applied coefficient."""
    n=len(mix)
    if n<=576:
        return 0.
    detector=friction_band if focused else high
    u,v=detector(x),detector(y)
    powers=[centered([t*t for t in band],192)
            for band in (u,v,[a+b for a,b in zip(u,v)])]
    depth=[]
    for left,right,both in zip(*powers):
        strong=max(left,right)
        gain=smooth((math.sqrt(max(0.,strong))-64)/64)
        depth.append(gain*min(.45,1-math.sqrt(strong/both)) if both>strong else 0.)
    margin=16 if focused else 8
    ramp=min(384,(n-2*margin)//3)
    length=smooth((n-576)/576)
    peak=0.
    for i,(h,amount) in enumerate(zip(detector(mix),centered(depth,96)),margin):
        cut=amount*length*smooth(min(i-margin,n-margin-1-i)/ramp)
        peak=max(peak,cut)
        mix[i]=max(-32768,min(32767,round(mix[i]-cut*h)))
    return peak


def pair(lead,backing,*,local=False,focused=False):
    info,_,before=combine(lead,backing,voice_ends=True)
    origin=info["pcm"]["startFrame"]
    if focused:
        info["sibilantDetector"]="focus-4-10k-v1"
    elif local:
        info["sibilantDetector"]="local-peak-v1"
    after=before.copy()
    info["sibilantOverlaps"]=[]
    for a,b in overlaps(lead[0],backing[0]):
        start,end=a-origin,b-origin
        if not 0<=start<end<=min(len(lead[1]),len(backing[1]))//2:
            raise ValueError("invalid /s/ range")
        x,y=(struct.unpack_from(f"<{end-start}h",stem[1],2*start) for stem in (lead,backing))
        part=before[start:end]
        amount=reduce_local(x,y,part,focused=focused) if local or focused else reduce_pair(x,y,part)
        after[start:end]=part
        info["sibilantOverlaps"].append(dict(startFrame=a,endFrame=b,amount=amount))
    return info,before,after


def audition(root,*,local=False):
    takes={s:previous_by_voice(root/s/"edit") for s in ("compact","extended")}
    for lead,a in takes.items():
        for lower,b in takes.items():
            info,x,y=pair(a["voice.lead"],b["voice.lower"],local=local)
            folder=root/("local" if local else "paired")/(lead+"-"+lower)
            folder.mkdir(parents=True,exist_ok=True)
            save(folder/"mix.wav",y)
            (folder/"placement.json").write_text(json.dumps(info,indent=2)+"\n",encoding="utf8")
            for name,data in (("before",x),("after",y)):
                scale=2048/rms(data)
                save(folder/(name+".wav"),[round(v*scale) for v in data])


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("root",type=Path)
    parser.add_argument("--local",action="store_true")
    args=parser.parse_args()
    audition(args.root,local=args.local)
