"""Optional mix-only attenuation of coincident vowel peaks before lead /s/."""
import json
import math
from pathlib import Path
import struct
import sys
import wave

from connected_si import rms
from reuse import previous_by_voice


def _smooth(t):
    t=min(1,max(0,t))
    return t*t*(3-2*t)


def blend(lead,lower,starts):
    mix=[(a+b)//2 for a,b in zip(lead,lower,strict=True)]
    for end in starts:
        if end<2880 or end>len(mix):
            raise ValueError("release outside complete duet")
        start=end-2880
        power=[0]
        cross=[0]
        for a,b in zip(lead[start:end],lower[start:end]):
            power.append(power[-1]+a*a+b*b)
            cross.append(cross[-1]+2*a*b)
        # First estimate local excess power, then smooth its attenuation.
        depth=[]
        for i in range(2880):
            l,r=max(0,i-240),min(2880,i+240)
            p=power[r]-power[l]
            ratio=max(0,cross[r]-cross[l])/max(1,p)
            depth.append(min(1.5,5*math.log10(1+ratio)))
        total=[0.]
        for value in depth:
            total.append(total[-1]+value)
        for i in range(2880):
            l,r=max(0,i-192),min(2880,i+192)
            gain=(total[r]-total[l])/(r-l)
            w=_smooth(i/720)*_smooth((2879-i)/384)
            mix[start+i]=round(mix[start+i]*10**(-w*gain/20))
    return mix


def combine(voice,backing):
    j,pcm,_=voice
    k,lower,_=backing
    if (j["voice"]["id"]!="voice.lead" or k["voice"]["id"]!="voice.lower"
            or j["sourceSha256"]!=k["sourceSha256"] or j["pcm"]!=k["pcm"]
            or len(pcm)!=len(lower) or j["pcm"]["rateHz"]!=48000):
        raise ValueError("expected the same score, origin, format, body and tail")
    origin=j["pcm"]["startFrame"]
    starts=[q["startFrame"]-origin for p,q in zip(j["phonemes"],j["phonemes"][1:])
            if p["symbol"] in ("a","e","i","o","u","ɯ") and q["symbol"]=="s"
            and p["endFrame"]==q["startFrame"] and p["endFrame"]-p["startFrame"]>=2880
            and all(f["alphabet"]=="ipa" and f.get("namespace") is None for f in (p,q))]
    if not starts:
        raise ValueError("no eligible vowel before /s/")
    count=len(pcm)//2
    x,y=(struct.unpack(f"<{count}h",raw) for raw in (pcm,lower))
    original=[(a+b)//2 for a,b in zip(x,y)]
    adjusted=blend(x,y,starts)
    info=dict(sourceSha256=j["sourceSha256"],requestIds=[j["requestId"],k["requestId"]],
              pcm=dict(j["pcm"],frameCount=count),bodyFrameCount=j["pcm"]["frameCount"],
              divisor=2,releaseEndFrames=[origin+a for a in starts])
    return info,original,adjusted


def save(path,samples):
    with wave.open(str(path),"wb") as stream:
        stream.setparams((1,2,48000,0,"NONE","NONE"))
        stream.writeframes(struct.pack(f"<{len(samples)}h",*samples))


def audition(root):
    takes={s:previous_by_voice(root/s/"edit") for s in ("compact","extended")}
    for lead,a in takes.items():
        for lower,b in takes.items():
            info,x,y=combine(a["voice.lead"],b["voice.lower"])
            dest=root/"balance"/(lead+"-"+lower)
            dest.mkdir(parents=True,exist_ok=True)
            save(dest/"mix.wav",y)
            (dest/"placement.json").write_text(json.dumps(info,indent=2)+"\n",encoding="utf8")
            for name,data in (("before",x),("after",y)):
                scale=2048/rms(data)
                save(dest/(name+".wav"),[round(v*scale) for v in data])


if __name__=="__main__":
    audition(Path(sys.argv[1]))
