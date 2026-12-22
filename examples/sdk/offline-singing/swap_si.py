"""Compare two assignments and soften measured /si/ gaps in the monitor mix."""
import json
from pathlib import Path
import struct
import sys

from cross_s import render
from paired_mix import friction_band,pair,previous_by_voice,rms,save,smooth


def bridge(job,raw):
    """Return a monitor stem and absolute boundaries without changing engine PCM."""
    x=struct.unpack(f"<{len(raw)//2}h",raw)
    y=list(x)
    edges=[]
    for s,v in zip(job["phonemes"],job["phonemes"][1:]):
        duration=s["endFrame"]-s["startFrame"]
        if ((s["symbol"],v["symbol"])!=("s","i") or s["endFrame"]!=v["startFrame"]
                or any(p["alphabet"]!="ipa" or p.get("namespace") is not None for p in (s,v))
                or duration<=480 or v["endFrame"]-v["startFrame"]<960):
            continue
        t=v["startFrame"]-job["pcm"]["startFrame"]
        if not duration<=t<=len(x)-960:
            raise ValueError("invalid /si/ boundary")
        core=rms(x[t-480:t-96])
        gap=rms(x[t-24:t+24])
        attack=rms(x[t:t+240])
        if core<128 or gap>=.35*core or attack<.25*core:
            continue
        # A weak vowel can still need friction across a short /s/ edge.
        # Fade back to the original eligibility for longer consonants.
        short=1-smooth((duration-900)/60)
        weight=short*smooth((attack/core-.25)/.5)+(1-short)*float(attack>=core)
        if not weight:
            continue
        strength=smooth((.35-gap/core)/.2)*weight*smooth((duration-480)/120)
        # Reuse a single earlier band of friction, with 2 ms in and 5 ms out.
        offset=min(928,duration-32)
        tail=friction_band(x[t-offset:t-offset+368])
        scale=strength*min(1.,.48*core/max(1.,rms(tail)))
        depth=strength*min(.35,max(0.,1-2.5*core/attack))
        for i in range(-96,576):
            air=tail[i+96]*scale*smooth((96+i)/96 if i<0 else 1-i/240) if i<240 else 0.
            y[t+i]=round(x[t+i]*(1-depth*smooth(i/48)*smooth((576-i)/384))+air)
        edges.append(v["startFrame"])
    return y,edges


def monitor(takes):
    args=takes["voice.lead"],takes["voice.lower"]
    info,_,before=pair(*args,focused=True)
    after=before.copy()
    info["bridges"]={}
    for job,raw,_ in args:
        data,edges=bridge(job,raw)
        info["bridges"][job["voice"]["id"]]=edges
        for i,(old,) in enumerate(struct.iter_unpack("<h",raw)):
            after[i]+=(data[i]-old)/2
    if any(abs(v)>32767 for v in after):
        raise ValueError("monitor requires more headroom")
    return info,before,[round(v) for v in after]


def audition(root):
    info,x,y=monitor(previous_by_voice(root/"edit"))
    (root/"bridges.json").write_text(json.dumps(info,indent=2)+"\n",encoding="utf8")
    save(root/"monitor.wav",y)
    for name,data in (("direct",x),("joined",y)):
        gain=2048/rms(data)
        save(root/(name+".wav"),[round(v*gain) for v in data])


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for label in ("original","reverse"):
        render(root/label,reverse=label=="reverse")
        audition(root/label)
