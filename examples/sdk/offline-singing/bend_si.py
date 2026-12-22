"""Follow linear pitch bends when borrowing later cycles within a soft vowel."""
from bisect import bisect_left
import json
import math
from pathlib import Path
import sys

from adaptive_si import score
from cross_s import render
from settle_si import compare,encode,previous_by_voice,rms,save,settle,smooth


def bent():
    song=json.loads(score())
    for track in song["tracks"]:
        clip=track["clips"][0]
        curves=clip["vocalPerformances"][0]["pitchCurves"]
        for i in (3,5,7):
            note=clip["notes"][i]
            start=note["start"]
            depth=60 if (i==5)==(track["id"]=="lead") else -60
            curves.append(dict(id="bend."+note["id"],targetNoteId=note["id"],
                               unit="cents",interpolation="linear",
                               points=[dict(at=start,value=-depth),
                                       dict(at=start+note["duration"],value=depth)]))
    return encode(song)


def positions(note,curve):
    """Find equal phase at least 14 ms later on a linear cents trajectory."""
    points=curve.get("points",[])
    start=note["startFrame"]
    length=note["endFrame"]-start
    if (curve.get("unit")!="cents" or curve.get("interpolation")!="linear"
            or not isinstance(points,list) or len(points)<2 or length<1440
            or any(not isinstance(p,dict) or type(p.get("frame")) is not int for p in points)):
        return []
    frames=[p["frame"]-start for p in points]
    values=[p.get("value") for p in points]
    if (frames[0]!=0 or frames[-1]!=length
            or any(a>=b for a,b in zip(frames,frames[1:]))
            or any(type(v) not in (int,float) or not -100<=v<=100 for v in values)):
        return []
    cycles=[0.]
    segment=0
    for i in range(min(length-1,2200)):
        while i>=frames[segment+1]:
            segment+=1
        left,right=frames[segment:segment+2]
        first,last=values[segment:segment+2]
        # Phase is continuous even where the pitch slope changes sign.
        cents=first+(last-first)*(i-left)/(right-left)
        cycles.append(cycles[-1]+440*2**((note["midi"]-69+cents/100)/12)/48000)
    count=math.ceil(max(cycles[i+672]-cycles[i] for i in range(720)))
    if cycles[719]+count>=cycles[-1]:
        return []
    result=[]
    for phase in cycles[:720]:
        target=phase+count
        j=bisect_left(cycles,target)
        result.append(j-1+(target-cycles[j-1])/(cycles[j]-cycles[j-1]))
    return result


def cycle_sample(samples,start,pos,length):
    """Four-point Lagrange interpolation, confined to the same vowel."""
    j=int(pos)
    t=pos-j
    left,right=samples[start+j:start+j+2]
    linear=left+(right-left)*t
    if j<1 or j+2>=length:
        return linear
    prev=samples[start+j-1]
    after=samples[start+j+2]
    return linear-t*(1-t)*((2-t)*(prev-2*left+right)+(1+t)*(left-2*right+after))/6


def linear_sample(samples,start,pos,length):
    j=int(pos)
    left,right=samples[start+j:start+j+2]
    return left+(right-left)*(pos-j)


def track(job,samples,events,*,sample=cycle_sample,reinforce=False,contour=False):
    result,changes=settle(job,samples,events)
    if any(not c.get("targetNoteId") for c in job["pitchCurves"]):
        return result,changes
    notes={n["id"]:n for n in job["notes"]}
    for event in events:
        key=event["noteId"]
        curves=[c for c in job["pitchCurves"] if c["targetNoteId"]==key]
        note=notes[key]
        if len(curves)!=1 or event["vowelFrame"]!=note["startFrame"]:
            continue
        symbol=event.get("vowelSymbol","i")
        if symbol not in ("a","e","i","o","u"):
            continue
        if not any(p["resolvedNoteId"]==key and p["symbol"]==symbol and
                   p["alphabet"]=="ipa" and p.get("namespace") is None and
                   ("vowelSymbol" not in event or p["id"]==event["eventId"]) and
                   p["startFrame"]==note["startFrame"] and p["endFrame"]==note["endFrame"]
                   for p in job["phonemes"]):
            continue
        at=positions(note,curves[0])
        if not at:
            continue
        a=note["startFrame"]-job["pcm"]["startFrame"]
        x=samples[a:a+720]
        length=note["endFrame"]-note["startFrame"]
        future=[sample(samples,a,pos,length) for pos in at]
        u,w=x[240:],future[240:]
        if min(rms(u),rms(w))<128:
            continue
        similarity=sum(p*q for p,q in zip(u,w))/(len(u)*rms(u)*rms(w))
        strength=.7*smooth((similarity-.9)/.08)
        if reinforce and len(curves[0]["points"])>2:
            strength=.9*smooth((similarity-.88)/.08)
        fade=336
        if contour and len(curves[0]["points"])>2:
            # Keep the phase-matched cycle through 10 ms, then taper over 5 ms.
            strength=.9*smooth((similarity-.85)/.11)
            fade=240
        if not strength:
            continue
        for i in range(72,720):
            weight=strength*smooth((i-72)/120)*smooth((719-i)/fade)
            result[a+i]=round(x[i]+weight*(future[i]*smooth(i/192)-x[i]))
        if len(curves[0]["points"])>2:
            # Match the entry energy without introducing a step at either edge.
            before,after=rms(x[:480]),rms(result[a:a+480])
            if min(before,after)>=128:
                ratio=before/after
                gain=max(.75,min(1.25,ratio/max(.93,min(1.07,ratio))))
                for i in range(72,720):
                    taper=smooth((i-72)/120)*smooth((719-i)/239)
                    result[a+i]=round(result[a+i]*(1+(gain-1)*taper))
        changes.append(dict(noteId=key,curveId=curves[0]["id"],strength=strength,
                            startFrame=a+72+job["pcm"]["startFrame"],
                            endFrame=a+720+job["pcm"]["startFrame"],
                            firstDelay=at[0],lastDelay=at[-1]-719))
    return result,changes


def audition(folder,*,expected=None):
    source=(folder/"paired.ostf").read_bytes()
    if source!=(bent() if expected is None else expected):
        raise ValueError("expected the bent /si/ score")
    takes=previous_by_voice(folder/"edit")
    _,_,x=compare(takes,source)
    changes,_,y=compare(takes,source,processor=track)
    def linear(job,samples,events):
        return track(job,samples,events,sample=linear_sample)
    _,_,baseline=compare(takes,source,processor=linear)
    job=takes["voice.lead"][0]
    audit=dict(sourceSha256=job["sourceSha256"],startFrame=job["pcm"]["startFrame"],
               frameCount=len(y),voices=changes)
    (folder/"bends.json").write_bytes(encode(audit))
    save(folder/"bends.wav",y)
    for name,data in (("prior",x),("linear",baseline),("tracked",y)):
        gain=2048/rms(data)
        save(folder/(name+".wav"),[round(v*gain) for v in data])


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for name in ("original","reverse"):
        folder=root/name
        render(folder,reverse=name=="reverse",source=bent())
        audition(folder)
