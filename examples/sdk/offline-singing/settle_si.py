"""Offline /i/ entry support using phase-aligned cycles from the same vowel."""
import math
from pathlib import Path
import struct
import sys

from adaptive_si import score
from soft_si import bridge,changed_ranges,encode,expression,follow,pair,previous_by_voice,rms,save,smooth


def settle(job,samples,events):
    result=samples.copy()
    notes={n["id"]:n for n in job["notes"]}
    curved={c.get("targetNoteId") for c in job["pitchCurves"]}
    phones=job["phonemes"]
    changes=[]
    for event in events:
        key=event["noteId"]
        note=notes[key]
        if key in curved or None in curved or note["startFrame"]!=event["vowelFrame"]:
            continue
        a=note["startFrame"]-job["pcm"]["startFrame"]
        period=48000/(440*2**((note["midi"]-69)/12))
        delay=period*math.ceil(672/period)
        whole=int(delay)
        fraction=delay-whole
        size=720
        v=next((p for p in phones if p["startFrame"]==note["startFrame"]
                and p["resolvedNoteId"]==key and p["symbol"]=="i"),None)
        if not v or min(note["endFrame"],v["endFrame"])-note["startFrame"]<size+whole+1:
            continue
        x=samples[a:a+size]
        future=[samples[i]*(1-fraction)+samples[i+1]*fraction
                for i in range(a+whole,a+whole+size)]
        u,w=x[240:],future[240:]
        if min(rms(u),rms(w))<128:
            continue
        similarity=sum(p*q for p,q in zip(u,w))/math.sqrt(sum(p*p for p in u)*sum(q*q for q in w))
        # Fade out as the 20 ms reference approaches two cycles.
        strength=.75*smooth((similarity-.9)/.08)*smooth((480-period)/96)
        if not strength:
            continue
        for i in range(72,size):
            weight=strength*smooth((i-72)/120)*smooth((size-1-i)/336)
            target=future[i]*smooth(i/192)
            result[a+i]=round(x[i]+weight*(target-x[i]))
        changes.append(dict(noteId=key,startFrame=note["startFrame"]+72,
                            endFrame=note["startFrame"]+size,delayFrames=delay,strength=strength))
    return result,changes


def compare(takes,source,*,processor=settle):
    before,after,changes={},{},{}
    for key,(job,pcm,_) in takes.items():
        dry,_=bridge(job,pcm)
        wet,_,rows=expression(job,dry,source)
        x,events=follow(job,dry,wet,rows,adaptive=True)
        y,changes[key]=processor(job,x,events)
        for dest,data in ((before,x),(after,y)):
            dest[key]=(job,struct.pack(f"<{len(data)}h",*data),None)
    def bus(stems):
        return pair(stems["voice.lead"],stems["voice.lower"],focused=True)[2]
    return changes,bus(before),bus(after)


def audition(folder):
    source=(folder/"paired.ostf").read_bytes()
    if source!=score():
        raise ValueError("expected the adaptive /si/ fixture")
    takes=previous_by_voice(folder/"edit")
    changes,x,y=compare(takes,source)
    job=takes["voice.lead"][0]
    origin=job["pcm"]["startFrame"]
    audit=dict(sourceSha256=job["sourceSha256"],startFrame=origin,frameCount=len(y),
               voices=changes,mixRanges=changed_ranges(x,y,origin))
    (folder/"entry.json").write_bytes(encode(audit))
    save(folder/"entry.wav",y)
    for name,data in (("prior",x),("settled",y)):
        gain=2048/rms(data)
        save(folder/(name+".wav"),[round(v*gain) for v in data])


if __name__=="__main__":
    for label in ("original","reverse"):
        audition(Path(sys.argv[1])/label)
