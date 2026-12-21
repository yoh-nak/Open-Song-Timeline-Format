"""Optional mix-only attenuation of coincident vowel peaks before lead /s/."""
import json
import math
from pathlib import Path
import struct
import sys
import wave

from connected_si import rms
from reuse import previous_by_voice,validate_bodies


def _smooth(t):
    t=min(1,max(0,t))
    return t*t*(3-2*t)


def _spans(job):
    """Merge touching phone gates but leave rests and the engine tail out."""
    origin=job["pcm"]["startFrame"]
    merged=[]
    for phone in job["phonemes"]:
        a,b=phone["startFrame"]-origin,phone["endFrame"]-origin
        if not 0<=a<b<=job["pcm"]["frameCount"] or (merged and a<merged[-1][1]):
            raise ValueError("expected ordered non-overlapping phone gates")
        if merged and a==merged[-1][1]:
            merged[-1]=(merged[-1][0],b)
        else:
            merged.append((a,b))
    return merged


def blend(lead,lower,starts,spans=None):
    mix=[(a+b)//2 for a,b in zip(lead,lower,strict=True)]
    # Each overlap gets its own analysis. Even a short rest breaks the filter.
    for end in starts:
        if end<2880 or end>len(mix):
            raise ValueError("release outside complete duet")
        start=end-2880
        for a,b in (spans if spans is not None else [(start,end)]):
            left,right=max(a,start),min(b,end)
            if left>=right:
                continue
            size=right-left
            power=[0]
            cross=[0]
            for x,y in zip(lead[left:right],lower[left:right]):
                power.append(power[-1]+x*x+y*y)
                cross.append(cross[-1]+2*x*y)
            # First estimate local excess power, then smooth its attenuation.
            total=[0.]
            for i in range(size):
                l,r=max(0,i-240),min(size,i+240)
                p=power[r]-power[l]
                ratio=max(0,cross[r]-cross[l])/max(1,p)
                total.append(total[-1]+min(1.5,5*math.log10(1+ratio)))
            for i in range(size):
                k=left+i
                l,r=max(0,i-192),min(size,i+192)
                gain=(total[r]-total[l])/(r-l)
                w=_smooth((k-start)/720)*_smooth((end-1-k)/384)
                if spans is not None:
                    w*=_smooth((k-a)/192)*_smooth((b-1-k)/192)
                mix[k]=round(mix[k]*10**(-w*gain/20))
    return mix


def combine(voice,backing,*,voice_ends=False):
    j,pcm,_=voice
    k,lower,_=backing
    if (j["voice"]["id"]!="voice.lead" or k["voice"]["id"]!="voice.lower"
            or j["sourceSha256"]!=k["sourceSha256"]
            or j["pcm"]["rateHz"]!=48000 or j["pcm"]["channels"]!=1 or j["pcm"]["format"]!="s16le"
            or (not voice_ends and len(pcm)!=len(lower))):
        raise ValueError("expected the same score, origin, format, body and tail")
    validate_bodies([j,k],voice_ends)
    for job,raw in ((j,pcm),(k,lower)):
        if len(raw)!=2*(job["pcm"]["frameCount"]+job["capabilities"]["timing"]["tailFrames"]):
            raise ValueError("wrong body or tail length")
    origin=j["pcm"]["startFrame"]
    starts=[q["startFrame"]-origin for p,q in zip(j["phonemes"],j["phonemes"][1:])
            if p["symbol"] in ("a","e","i","o","u","ɯ") and q["symbol"]=="s"
            and p["endFrame"]==q["startFrame"] and p["endFrame"]-p["startFrame"]>=2880
            and all(f["alphabet"]=="ipa" and f.get("namespace") is None for f in (p,q))]
    if not starts:
        raise ValueError("no eligible vowel before /s/")
    count=max(len(pcm),len(lower))//2
    x,y=(struct.unpack(f"<{count}h",raw.ljust(2*count,b"\0")) for raw in (pcm,lower))
    original=[(a+b)//2 for a,b in zip(x,y)]
    adjusted=blend(x,y,starts,_spans(k) if voice_ends else None)
    info=dict(sourceSha256=j["sourceSha256"],requestIds=[j["requestId"],k["requestId"]],
              pcm=dict(j["pcm"],frameCount=count),bodyFrameCount=max(j["pcm"]["frameCount"],k["pcm"]["frameCount"]),
              divisor=2,releaseEndFrames=[origin+a for a in starts])
    if voice_ends:
        info["stems"]=[dict(voiceId=job["voice"]["id"],bodyFrameCount=job["pcm"]["frameCount"],
                            frameCount=len(raw)//2) for job,raw in ((j,pcm),(k,lower))]
    return info,original,adjusted


def save(path,samples):
    with wave.open(str(path),"wb") as stream:
        stream.setparams((1,2,48000,0,"NONE","NONE"))
        stream.writeframes(struct.pack(f"<{len(samples)}h",*samples))


def audition(root,*,voice_ends=False):
    takes={s:previous_by_voice(root/s/"edit") for s in ("compact","extended")}
    for lead,a in takes.items():
        for lower,b in takes.items():
            info,x,y=combine(a["voice.lead"],b["voice.lower"],voice_ends=voice_ends)
            dest=root/"balance"/(lead+"-"+lower)
            dest.mkdir(parents=True,exist_ok=True)
            save(dest/"mix.wav",y)
            (dest/"placement.json").write_text(json.dumps(info,indent=2)+"\n",encoding="utf8")
            for name,data in (("before",x),("after",y)):
                scale=2048/rms(data)
                save(dest/(name+".wav"),[round(v*scale) for v in data])


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("root",type=Path)
    parser.add_argument("--voice-ends",action="store_true",help="use verified independent ends and lower phone spans")
    args=parser.parse_args()
    audition(args.root,voice_ends=args.voice_ends)
