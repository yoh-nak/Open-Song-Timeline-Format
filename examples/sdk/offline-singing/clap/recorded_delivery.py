"""Worker-only interpretation of targeted pitch intent. No score edits."""
from bisect import bisect_right
import json
import math
import re
import struct


def project_delivery(source,voice_id):
    from ostf_sdk._offline_singing import _clock
    doc = json.loads(source)
    clock = _clock(doc)
    seen = set()
    ranges = {}
    controls = {}
    from recorded_dynamics import project_curves
    for track in doc["tracks"]:
        for clip in track.get("clips",[]):
            for perf in clip.get("vocalPerformances",[]):
                curves = project_curves(doc,clip,perf,clock,seen)
                if perf["voiceId"]==voice_id and curves:
                    controls[(track["id"],clip["id"],perf["id"])] = curves
                items = perf.pop("techniques",[])
                if not isinstance(items,list) or len(items)>1024:
                    raise ValueError("invalid technique list")
                for item in items:
                    if (not isinstance(item,dict) or set(item)-{
                            "id","kind","targetNoteId","intensity","start","duration"}
                            or not isinstance(item.get("id"),str)
                            or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}",item["id"])
                            or item["id"] in seen or type(item.get("start")) is not int
                            or type(item.get("duration")) is not int or item["duration"]<=0
                            or type(item.get("intensity",.5)) not in (int,float)
                            or not 0<=item.get("intensity",.5)<=1):
                        raise ValueError("invalid or duplicate vocal technique")
                    seen.add(item["id"])
                    kind = item.get("kind")
                    note = item.get("targetNoteId")
                    if kind not in ("scoop","fall","vibrato","accent") or not isinstance(note,str):
                        raise ValueError("unsupported or untargeted technique: "+item["id"])
                    notes = [n for n in clip["notes"] if n["id"]==note]
                    start = item["start"]
                    end = start+item["duration"]
                    if (len(notes)!=1 or start<notes[0]["start"]
                            or end>notes[0]["start"]+notes[0]["duration"] or end>clip["duration"]):
                        raise ValueError("technique outside target note: "+item["id"])
                    a,b = clock(clip["start"]+start),clock(clip["start"]+end)
                    if b<=a:
                        raise ValueError("collapsed technique: "+item["id"])
                    strength = item.get("intensity",.5)
                    if not strength or perf["voiceId"]!=voice_id:
                        continue
                    if kind!="accent" and any(curve["targetNoteId"]==note for curve in perf.get("pitchCurves",[])):
                        raise ValueError("explicit pitch conflicts with technique: "+item["id"])
                    key = (track["id"],clip["id"],perf["id"],note)
                    parts = ranges.setdefault(key,[])
                    if any(a<right and b>left and kind==other
                           for left,right,other,_ in parts):
                        raise ValueError("overlapping techniques on same control: "+item["id"])
                    parts.append((a,b,kind,strength))
    if not seen:
        return source,{},{}
    return json.dumps(doc,ensure_ascii=False,separators=(",",":")).encode(),ranges,controls


def apply_delivery(job,ranges,controls=None,*,delivery_depth=1.):
    """Sum independent linear pitch lanes at their combined breakpoints."""
    if type(delivery_depth) not in (int,float) or not 0<=delivery_depth<=1:
        raise ValueError("deliveryDepth must be a number in [0,1]")
    if controls:
        from recorded_dynamics import bind_curves
        scope = (job["voice"]["trackId"],job["clipId"],job["performanceId"])
        if set(controls)!={scope}:
            raise ValueError("unresolved dynamics scope")
        bind_curves(job,controls[scope])
    for note in job["notes"]:
        key = (job["voice"]["trackId"],job["clipId"],job["performanceId"],note["id"])
        parts = ranges.pop(key,[])
        if not parts:
            continue
        if note["endFrame"]-note["startFrame"]>192000:
            raise ValueError("recorded technique exceeds note limit")
        lanes = {}
        phones = [p for p in job["phonemes"] if p["resolvedNoteId"]==note["id"]]
        for a,b,kind,strength in sorted(parts):
            if kind=="accent":
                if not phones:
                    raise ValueError("missing accent vowel: "+note["id"])
                left = max(a,phones[-1]["startFrame"])
                right = min(b,phones[-1]["endFrame"])
                if right-left<1440:
                    raise ValueError("accent needs 30 ms of vowel: "+note["id"])
                if delivery_depth:
                    note.setdefault("_accents",[]).append((left,right,strength*delivery_depth))
                continue
            active = False
            if b-a<960 or (kind=="vibrato" and b-a<=4320):
                raise ValueError("technique too short: "+note["id"])
            values = lanes.setdefault(kind, {note["startFrame"]:0.,note["endFrame"]:0.})
            if a>note["startFrame"]:
                values[a-1] = 0.
            values[b] = 0.
            for frame in range(a,b,96):
                t = (frame-a)/48000
                remaining = (b-frame)/48000
                if kind=="vibrato":
                    amount = max(0.,min(1.,(t-.09)/.14,remaining/.03))
                    cents = 65*amount*math.sin(math.tau*5.4*t)
                elif kind=="scoop":
                    cents = -140*max(0.,1-t/.12)**2
                else:
                    tail = min(.16,.45*(b-a)/48000)
                    cents = -180*max(0.,1-remaining/tail)**2
                if kind=="scoop" and a>note["startFrame"]:
                    cents *= min(1.,t/.01)
                if kind!="vibrato" and b<note["endFrame"]:
                    cents *= min(1.,remaining/.01)
                values[frame] = (strength*delivery_depth)*cents
                if (phones and phones[-1]["startFrame"]<=frame<phones[-1]["endFrame"]
                        and cents!=0):
                    active = True
            if not active:
                raise ValueError("no pitch modulation inside recorded vowel: "+note["id"])
        if not delivery_depth or not lanes:
            continue
        # Interpolate before summation. Never insert zero into a different
        # gesture at a boundary or assume all 2 ms grids have the same phase.
        values = {}
        knots = sorted({frame for lane in lanes.values() for frame in lane})
        for kind in ("scoop","vibrato","fall"):
            if kind not in lanes:
                continue
            lane = lanes[kind]
            frames = sorted(lane)
            for frame in knots:
                if frame in lane:
                    cents = lane[frame]
                else:
                    i = bisect_right(frames,frame)
                    left,right = frames[i-1],frames[i]
                    cents = lane[left]+(lane[right]-lane[left])*(frame-left)/(right-left)
                values[frame] = values.get(frame,0.)+cents
        job["pitchCurves"].append(dict(targetNoteId=note["id"],interpolation="linear",
                                       points=[dict(frame=k,value=v) for k,v in sorted(values.items())]))
    if ranges:
        raise ValueError("unresolved recorded technique")


def apply_accents(pcm,origin,accents):
    '''Scale only the voiced interval, with 5 ms fades and a 75 ms decay.'''
    if not accents:
        return pcm
    out = bytearray(pcm)
    for left,right,strength in accents:
        offset = 2*(left-origin)
        length = right-left
        if offset<0 or offset+2*length>len(out):
            raise ValueError("accent outside PCM")
        # Limit the whole boost to available headroom, without clipping peaks.
        depth = .38*strength
        weights = []
        for i in range(length):
            edge = min(1.,i/240,(length-1-i)/240)
            weight = edge*edge*(3-2*edge)*math.exp(-i/3600)
            x = struct.unpack_from("<h",out,offset+2*i)[0]
            if x and weight:
                limit = 32767 if x>0 else 32768
                depth = min(depth,(limit/abs(x)-1)/weight)
            weights.append((x,weight))
        changed = False
        for i,(x,weight) in enumerate(weights):
            y = round(x*(1+depth*weight))
            changed |= y!=x
            struct.pack_into("<h",out,offset+2*i,y)
        if not changed:
            raise ValueError("silent accent or insufficient headroom")
    return out
