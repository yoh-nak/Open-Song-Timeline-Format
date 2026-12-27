"""Offline WAV dynamics. Curves are evaluated in clip ticks, then baked once."""
from bisect import bisect_right
import re
import struct


def project_curves(doc,clip,perf,clock,seen):
    curves = perf.pop("expressionCurves",[])
    if not isinstance(curves,list) or len(curves)>1025:
        raise ValueError("invalid expression curve list")
    controls = {}
    changes = [t["at"]-clip["start"] for t in doc["timeline"]["tempoChanges"]]
    total = 0
    for curve in curves:
        if (not isinstance(curve,dict) or set(curve)-{
                "parameter","id","points","interpolation","targetNoteId"}
                or not isinstance(curve.get("id"),str)
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}",curve["id"])
                or curve["id"] in seen):
            raise ValueError("invalid or duplicate expression ID")
        seen.add(curve["id"])
        if curve.get("parameter")!="dynamics":
            raise ValueError("unsupported recorded expression: "+curve["id"])
        target = curve.get("targetNoteId")
        if "targetNoteId" in curve and not isinstance(target,str):
            raise ValueError("invalid dynamics target")
        if target in controls:
            raise ValueError("duplicate dynamics scope")
        start,end = -clip["start"],clip["duration"]
        if target is not None:
            matches = [n for n in clip["notes"] if n["id"]==target]
            if len(matches)!=1:
                raise ValueError("unknown dynamics target")
            start = matches[0]["start"]
            end = min(end,start+matches[0]["duration"])
        points = curve.get("points")
        mode = curve.get("interpolation")
        if mode not in ("linear","step") or not isinstance(points,list) or not points:
            raise ValueError("invalid dynamics curve")
        total += len(points)
        if total>16384:
            raise ValueError("too many dynamics points")
        frames,values = [],[]
        def add(tick,value):
            frame = clock(clip["start"]+tick)
            if frames and frame<=frames[-1]:
                raise ValueError("unordered or collapsed dynamics points")
            frames.append(frame)
            values.append(value)
        for point in points:
            if (not isinstance(point,dict) or set(point)!={"at","value"}
                    or type(point["at"]) is not int or not start<=point["at"]<=end
                    or type(point["value"]) not in (float,int) or not 0<=point["value"]<=1):
                raise ValueError("invalid dynamics point")
            t,v = point["at"],point["value"]
            if frames and mode=="linear":
                for change in changes[bisect_right(changes,last):]:
                    if change>=t:
                        break
                    add(change,previous+(v-previous)*(change-last)/(t-last))
            add(t,v)
            last,previous = t,v
        controls[target] = frames,values,mode
    return controls


def bind_curves(job,controls):
    ids = {n["id"] for n in job["notes"]}
    if set(controls)-ids-{None}:
        raise ValueError("dynamics target outside selected voice")
    for note in job["notes"]:
        note["_dynamics"] = (controls.get(note["id"]),controls.get(None))


def _value(curve,frame):
    if curve is None:
        return None
    frames,values,mode = curve
    if len(frames)==1:
        return values[0]
    if frame<frames[0] or frame>frames[-1]:
        return None
    i = bisect_right(frames,frame)-1
    if mode=="step" or frame==frames[i]:
        return values[i]
    return values[i]+(values[i+1]-values[i])*(frame-frames[i])/(frames[i+1]-frames[i])


def apply_dynamics(pcm,origin,note):
    local,shared = note.get("_dynamics",(None,None))
    if local is None and shared is None:
        return pcm
    out = bytearray(pcm)
    for frame in range(origin,note["endFrame"]):
        gain = _value(local,frame) if frame>=note["startFrame"] else None
        if gain is None:
            gain = _value(shared,frame)
        if gain is not None and gain!=1:
            pos = 2*(frame-origin)
            x = struct.unpack_from("<h",pcm,pos)[0]
            struct.pack_into("<h",out,pos,round(x*gain))
    return out
