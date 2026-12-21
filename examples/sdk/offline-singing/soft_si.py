"""Follow soft vowel dynamics through the preceding IPA /s/ on a monitor bus."""
import json
import math
from pathlib import Path
import struct
import sys

from connected_si import encode
from cross_s import render
from paired_mix import pair,smooth
from paired_s import paired
from support_si import bridge,expression,previous_by_voice,rms,save


def phrase():
    song=json.loads(paired())
    for track in song["tracks"]:
        notes=track["clips"][0]["notes"]
        for i,velocity in ((4,48),(5,24 if track["id"]=="lead" else 48),(7,40)):
            notes[i]["velocity"]=velocity
    return encode(song)


def follow(job,dry,wet,rows,*,adaptive=False):
    """Optionally measure each friction core before applying vowel dynamics."""
    result=wet.copy()
    events=[]
    origin=job["pcm"]["startFrame"]
    soft={r["eventId"]:r for r in rows}
    phones=job["phonemes"]
    for i,(s,v) in enumerate(zip(phones,phones[1:])):
        row=soft.get(v["id"])
        if (not row or s["symbol"]!="s" or v["symbol"]!="i"
                or any(p["alphabet"]!="ipa" or p.get("namespace") is not None for p in (s,v))
                or s["endFrame"]!=v["startFrame"] or s["resolvedNoteId"]!=row["noteId"]
                or s["unit_id"]!=v["unit_id"] or s["endFrame"]-s["startFrame"]<(481 if adaptive else 1440)):
            continue
        a,b=s["startFrame"]-origin,v["startFrame"]-origin
        prior=soft.get(phones[i-1]["id"]) if i else None
        if prior and prior["endFrame"]!=s["startFrame"]:
            prior=None
        start=a-480 if prior else a
        if start<0 or b+480>len(dry):
            raise ValueError("invalid soft /si/ span")
        left=prior["gainDb"] if prior else 0.
        right=row["gainDb"]
        core=.7*right
        margin=480
        weight=1.
        if adaptive:
            # Bound analysis to this syllable. Preserve very faint friction and
            # taper the entire change near the ten-millisecond bypass.
            margin=min(480,(b-a)//4)
            level=rms(dry[a+margin:b-margin])
            vowel=rms(dry[b+480:v["endFrame"]-origin-480])
            relative=20*math.log10(max(1.,level)/max(1.,vowel))
            weight=smooth((b-a-480)/240)*smooth((level-64)/192)*smooth((vowel-128)/384)
            weight*=smooth((relative+28)/8)
            if not weight:
                continue
            core=right*(.25+.75*smooth((relative+20)/14))
        for f in range(start,b+480):
            enter=smooth((f-start)/(a+margin-1-start))
            exit_gain=smooth((f-b+margin)/(margin+479))
            db=left+(core-left)*enter+(right-core)*exit_gain
            target=dry[f]*10**(db/20)
            result[f]=round(wet[f]+weight*(target-wet[f])) if adaptive else round(target)
        events.append(dict(eventId=s["id"],noteId=row["noteId"],startFrame=start+origin,
                           consonantFrame=a+origin,vowelFrame=b+origin,endFrame=b+480+origin,
                           priorDb=left,coreDb=core,vowelDb=right))
        if adaptive:
            events[-1].update(weight=weight,relativeDb=relative,marginFrames=margin,
                              coreDb=20*math.log10(1+weight*(10**(core/20)-1)))
    return result,events


def compare(takes,source,*,adaptive=False):
    separate,linked,changes={},{},{}
    for key,(job,pcm,_) in takes.items():
        dry,_=bridge(job,pcm)
        wet,_,rows=expression(job,dry,source)
        adjusted,changes[key]=follow(job,dry,wet,rows,adaptive=adaptive)
        for dest,samples in ((separate,wet),(linked,adjusted)):
            dest[key]=(job,struct.pack(f"<{len(samples)}h",*samples),None)
    # Recalculate the shared sibilant cut from the actual levels on each bus.
    def bus(stems):
        return pair(stems["voice.lead"],stems["voice.lower"],focused=True)[2]
    return changes,bus(separate),bus(linked)


def changed_ranges(x,y,origin):
    """Merge short unchanged runs, including zero crossings, into the edit."""
    spans=[]
    for frame,(a,b) in enumerate(zip(x,y,strict=True),origin):
        if a==b:
            continue
        if not spans or frame-spans[-1][1]>480:
            spans.append([frame,frame+1])
        else:
            spans[-1][1]=frame+1
    return spans


def audition(folder,source):
    takes=previous_by_voice(folder/"edit")
    changes,x,y=compare(takes,source)
    lead=takes["voice.lead"][0]
    audit=dict(sourceSha256=lead["sourceSha256"],startFrame=lead["pcm"]["startFrame"],
               frameCount=len(y),voices=changes)
    audit["mixRanges"]=changed_ranges(x,y,audit["startFrame"])
    (folder/"dynamics.json").write_bytes(encode(audit))
    save(folder/"linked.wav",y)
    for name,data in (("vowels",x),("syllables",y)):
        gain=2048/rms(data)
        save(folder/(name+".wav"),[round(v*gain) for v in data])


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for label in ("original","reverse"):
        folder=root/label
        render(folder,reverse=label=="reverse",source=phrase())
        audition(folder,phrase())
