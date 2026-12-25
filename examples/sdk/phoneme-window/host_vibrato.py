"""Bake an explicit host vibrato into a new OSTF linear cents curve."""
from bisect import bisect_left
import math

from ostf_sdk._offline_singing import _clock


def vibrato_curve(score, clip, note, curve_id, *, rate_hz, depth_cents,
                  delay_ms=100, rise_ms=100, release_ms=100):
    """Return a detached curve. Never merge, erase or replace authored pitch."""
    return _sample(score,clip,note,curve_id,rate_hz,depth_cents,delay_ms,rise_ms,release_ms,None)


class PitchRangeError(ValueError):
    """An explicit host limit was exceeded at a clip-relative tick."""
    def __init__(self, curve_id, at, cents):
        self.curve_id, self.at, self.cents = curve_id, at, cents
        super().__init__(f"{curve_id} at tick {at}: {cents} cents outside [-100, 100]")


def overlay_vibrato(score, clip, note, curve_id, *, rate_hz, depth_cents,
                    delay_ms=100, rise_ms=100, release_ms=100):
    """Return a replacement candidate with the same ID. Keep the input for undo."""
    curve = _authored(clip,note,curve_id)
    return _sample(score,clip,note,curve_id,rate_hz,depth_cents,delay_ms,rise_ms,release_ms,curve)


def overlay_phrase_vibrato(score, clip, curve_ids, *, rate_hz, depth_cents,
                           delay_ms=100, rise_ms=100, release_ms=100):
    """Return ordered replacements for contiguous notes in one performance."""
    ids = list(curve_ids)
    if len(ids)<2 or len(set(ids)) != len(ids):
        raise ValueError("expected distinct ordered curve IDs")
    selected = [c for p in clip["vocalPerformances"] for c in p.get("pitchCurves",[])
                if c["id"] in ids]
    if len(selected)!=len(ids) or not any(
            set(ids) <= {c["id"] for c in p.get("pitchCurves",[])} for p in clip["vocalPerformances"]):
        raise ValueError("expected one performance")
    targets = {c["id"]: c["targetNoteId"] for c in selected}
    notes = {note["id"]:note for note in clip["notes"]}
    if len(notes)!=len(clip["notes"]) or any(targets[k] not in notes for k in ids):
        raise ValueError("ambiguous phrase notes")
    group = [notes[targets[k]] for k in ids]
    bases = [_authored(clip,n,k) for n,k in zip(group,ids)]
    for i,(left,right) in enumerate(zip(group,group[1:])):
        if left["start"]+left["duration"] != right["start"]:
            raise ValueError("phrase notes must touch")
        if (100*left["pitch"]+bases[i]["points"][-1]["value"] !=
                100*right["pitch"]+bases[i+1]["points"][0]["value"]):
            raise ValueError("authored pitch discontinuity")
    span = (clip["start"]+group[0]["start"],
            clip["start"]+group[-1]["start"]+group[-1]["duration"])
    return [_sample(score,clip,n,k,rate_hz,depth_cents,delay_ms,rise_ms,release_ms,b,span)
            for n,k,b in zip(group,ids,bases)]


def _authored(clip,note,curve_id):
    matches = [c for perf in clip["vocalPerformances"] for c in perf.get("pitchCurves",[])
               if c["id"] == curve_id or c["targetNoteId"] == note["id"]]
    if len(matches) != 1:
        raise ValueError("expected one unambiguous authored curve")
    curve = matches[0]
    if (curve["id"] != curve_id or curve["targetNoteId"] != note["id"]
            or curve.get("unit") != "cents" or curve.get("interpolation") != "linear"
            or set(curve) != {"id","targetNoteId","unit","interpolation","points"}):
        raise ValueError("expected an unextended linear cents curve for the target")
    points = curve["points"]
    if not isinstance(points,list) or len(points)<2:
        raise ValueError("missing pitch points")
    last = -1
    for point in points:
        if (not isinstance(point,dict) or set(point) != {"at","value"}
                or type(point["at"]) is not int or point["at"] <= last
                or type(point["value"]) not in (float,int) or not math.isfinite(point["value"])):
            raise ValueError("invalid authored pitch point")
        if not -100 <= point["value"] <= 100:
            raise PitchRangeError(curve_id,point["at"],point["value"])
        last = point["at"]
    if points[0]["at"] != note["start"] or last != note["start"]+note["duration"]:
        raise ValueError("pitch must span the full note")
    return curve


def _sample(score,clip,note,curve_id,rate_hz,depth_cents,delay_ms,rise_ms,release_ms,base,span=None):
    for value, low, high in ((rate_hz,2,9), (depth_cents,0,100), (delay_ms,0,30000),
                             (rise_ms,20,2000), (release_ms,20,2000)):
        if type(value) not in (float,int) or not low <= value <= high:
            raise ValueError("invalid vibrato control")
    if not isinstance(curve_id,str) or not curve_id or note not in clip["notes"]:
        raise ValueError("invalid curve or target")
    for perf in clip["vocalPerformances"]:
        for curve in perf.get("pitchCurves",[]):
            if curve is base:
                continue
            if curve["targetNoteId"] == note["id"] or curve["id"] == curve_id:
                raise ValueError("existing pitch curve")
    frame = _clock(score, rate=48000)
    start = clip["start"] + note["start"]
    end = start + note["duration"]
    first, stop = span or (start,end)
    origin = frame(first)
    duration = frame(stop)-origin
    if not 48*(delay_ms+rise_ms+release_ms) <= duration <= 32*48000:
        raise ValueError("vibrato envelope does not fit")
    # Sample every 8 ms and include tempo knots explicitly. Phase uses elapsed
    # audio time, while the stored points use clip-relative score ticks.
    ticks = {start,end}
    ticks.update(t["at"] for t in score["timeline"]["tempoChanges"] if start<t["at"]<end)
    if base:
        knots = base["points"]
        ticks.update(clip["start"]+pt["at"] for pt in knots)
        index = 0
    grid = range(start,end+1)
    initial = frame(start)-origin
    for offset in range((initial//384+1)*384,frame(end)-origin,384):
        ticks.add(start+bisect_left(grid,origin+offset,key=frame))

    def smooth(x):
        x = min(1,max(0,x))
        return x*x*(3-2*x)

    points = []
    last = initial-1
    for tick in sorted(ticks):
        elapsed = frame(tick)-origin
        if not 0 < elapsed-last <= 768:
            raise ValueError("insufficient pitch clock resolution")
        last = elapsed
        active = elapsed/48-delay_ms
        env = smooth(active/rise_ms)*smooth((duration-elapsed)/(48*release_ms))
        value = depth_cents*env*math.sin(math.tau*rate_hz*active/1000)
        at = tick-clip["start"]
        value = round(value,5)
        if base:
            while knots[index+1]["at"] < at:
                index += 1
            a,b = knots[index:index+2]
            # OSTF linear interpolation is in tick space, even across tempo changes.
            authored = b["value"] if at == b["at"] else (
                a["value"] + (b["value"]-a["value"])*(at-a["at"])/(b["at"]-a["at"]))
            value += authored
            if not -100 <= value <= 100:
                raise PitchRangeError(curve_id,at,value)
        points.append(dict(at=at,value=value))
    if base and depth_cents == 0:
        return dict(base,points=[dict(p) for p in base["points"]])
    return dict(id=curve_id,targetNoteId=note["id"],unit="cents",interpolation="linear",points=points)
