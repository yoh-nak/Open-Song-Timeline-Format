"""Opt-in monitor gain for weak upper-register /i/ after /s/."""
import hashlib
import struct
import json
from velocity_host import soften
import math
from pathlib import Path
import sys

from swap_si import bridge,monitor,previous_by_voice,rms,save,smooth


def support(job,stem,*,protected=()):
    """Use one bounded gain per vowel. Leave the friction and first 5 ms alone."""
    output=stem.copy()
    changes=[]
    phones=job["phonemes"]
    notes={n["id"]:n for n in job["notes"]}
    curved={c.get("targetNoteId") for c in job["pitchCurves"]}
    origin=job["pcm"]["startFrame"]
    for ref,s,v in zip(phones,phones[1:],phones[2:]):
        if (ref["symbol"] not in ("a","e","i","o","u","ɯ")
                or (s["symbol"],v["symbol"])!=("s","i")
                or any(p["alphabet"]!="ipa" or p.get("namespace") is not None for p in (ref,s,v))
                or ref["endFrame"]!=s["startFrame"] or s["endFrame"]!=v["startFrame"]
                or ref["endFrame"]-ref["startFrame"]<2880
                or not 480<=s["endFrame"]-s["startFrame"]<=4800):
            continue
        note=notes.get(v["resolvedNoteId"])
        if (not note or note["id"] in protected or note["midi"]<=64 or note["id"] in curved or None in curved
                or note["startFrame"]!=v["startFrame"] or note["endFrame"]!=v["endFrame"]):
            continue
        r,a,b=[p["startFrame"]-origin for p in (s,v)]+[v["endFrame"]-origin]
        if not 2880<=r<a<b<=len(stem):
            raise ValueError("invalid vowel support range")
        if b-a<2400:
            continue
        reference=rms(stem[r-2880:r-480])
        level=rms(stem[a:b])
        if level<256 or reference<=level:
            continue
        deficit=20*math.log10(reference/level)
        db=min(9.,.7*max(0.,deficit-4))*smooth((note["midi"]-64)/8)
        gain=min(10**(db/20),30000/max(map(abs,stem[a:b])))
        if gain<=1:
            continue
        for i in range(a+240,b):
            shape=smooth(min((i-a-240)/480,(b-1-i)/384))
            output[i]=round(stem[i]*(1+(gain-1)*shape))
        changes.append(dict(noteId=note["id"],startFrame=a+origin,endFrame=b+origin,
                            gainDb=20*math.log10(gain),deficitDb=deficit))
    return output,changes


def join_soft(stem,adjusted,rows,origin,selected):
    """Interpolate dB only between two explicitly selected touching soft vowels."""
    ordered=sorted(rows,key=lambda r:r["startFrame"])
    for left,right in zip(ordered,ordered[1:]):
        if (left["endFrame"]!=right["startFrame"] or left["noteId"] not in selected
                or right["noteId"] not in selected):
            continue
        edge=right["startFrame"]-origin
        for i in range(edge-480,edge+480):
            t=(i-edge+480)/959
            db=left["gainDb"]+(right["gainDb"]-left["gainDb"])*t*t*(3-2*t)
            adjusted[i]=round(stem[i]*10**(db/20))
        right["joinedFrom"]=left["noteId"]


def expression(job,stem,source,*,joined=()):
    """Resolve authored velocities from the exact score behind the receipt."""
    if hashlib.sha256(source).hexdigest()!=job["sourceSha256"]:
        raise ValueError("score does not match rendered source")
    track,=[t for t in json.loads(source)["tracks"] if t["id"]==job["voice"]["trackId"]]
    clip,=[c for c in track["clips"] if c["id"]==job["clipId"]]
    notes={n["id"]:n for n in clip["notes"]}
    raw=struct.pack(f"<{len(stem)}h",*stem)
    wet,rows=soften(job,notes,raw)
    protected={row["noteId"] for row in rows}
    adjusted,events=support(job,stem,protected=protected)
    for row in rows:
        a=row["startFrame"]-job["pcm"]["startFrame"]
        b=row["endFrame"]-job["pcm"]["startFrame"]
        adjusted[a:b]=struct.unpack_from(f"<{b-a}h",wet,2*a)
    if joined:
        selected={n for t,c,n in joined if t==track["id"] and c==clip["id"]}
        join_soft(stem,adjusted,rows,job["pcm"]["startFrame"],selected)
    return adjusted,events,rows


def mix(takes,*,source=None,joined=()):
    info,_,before=monitor(takes)
    after=before.copy()
    info["vowelSupport"]={}
    for key,(job,pcm,_) in takes.items():
        stem,_=bridge(job,pcm)
        if source is None:
            adjusted,events=support(job,stem)
        else:
            adjusted,events,rows=expression(job,stem,source,joined=joined)
            if rows:
                info.setdefault("softNotes",{})[key]=rows
        info["vowelSupport"][key]=events
        for i,(x,y) in enumerate(zip(stem,adjusted)):
            after[i]+=(y-x)/2
    if max(map(abs,after))>32767:
        raise ValueError("monitor requires more headroom")
    return info,before,[round(v) for v in after]


def audition(folder):
    info,x,y=mix(previous_by_voice(folder/"edit"),source=(folder/"paired.ostf").read_bytes())
    (folder/"support.json").write_text(json.dumps(info,indent=2)+"\n",encoding="utf8")
    save(folder/"supported.wav",y)
    for name,data in (("prior",x),("lifted",y)):
        gain=2048/rms(data)
        save(folder/(name+".wav"),[round(v*gain) for v in data])


if __name__=="__main__":
    for name in ("original","reverse"):
        audition(Path(sys.argv[1])/name)
