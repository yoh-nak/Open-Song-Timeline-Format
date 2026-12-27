"""Explicit breath placement shared by the offline voice workers."""
import json


def separate_breaths(source, score, voice, ids):
    """Keep the authored score intact. Only the reference vocal job omits breath markers."""
    from copy import deepcopy
    import re
    from ostf_sdk._offline_singing import _clock

    dry = deepcopy(score)
    spans, seen = [], set()
    clock = _clock(score)
    changed = False
    for track in dry["tracks"]:
        for clip in track.get("clips", []):
            for perf in clip.get("vocalPerformances", []):
                events = perf.pop("breathEvents", [])
                if not isinstance(events, list) or len(events) > 1024:
                    raise ValueError("invalid breath list")
                for event in events:
                    changed = True
                    if (not isinstance(event, dict) or set(event)-{"id","start","duration","kind","intensity"}
                            or type(event.get("id")) is not str
                            or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}",event["id"])
                            or event["id"] in seen or perf["voiceId"] not in ids
                            or event.get("kind") not in ("inhale","exhale")
                            or type(event.get("start")) is not int or type(event.get("duration")) is not int
                            or event["duration"] <= 0 or type(event.get("intensity",.5)) not in (float,int)
                            or not 0 <= event.get("intensity",.5) <= 1):
                        raise ValueError("invalid or duplicate breath event")
                    seen.add(event["id"])
                    if perf["voiceId"] != voice or not clip.get("enabled",True) or not event.get("intensity",.5):
                        continue
                    start = clip["start"]+event["start"]
                    end = start+event["duration"]
                    if start < 0 or end > score["timeline"]["duration"]:
                        raise ValueError("breath outside score: "+event["id"])
                    a,b = clock(start),clock(end)
                    if not 4 <= b-a <= 480000:
                        raise ValueError("unsupported breath duration: "+event["id"])
                    spans.append((a,b,event["id"],dict(event,start=start)))
    spans.sort()
    for left,right in zip(spans,spans[1:]):
        if left[1] > right[0]:
            raise ValueError("overlapping breaths: "+left[2]+", "+right[2])
    return (json.dumps(dry,ensure_ascii=False,separators=(",",":")).encode() if changed else source), spans


def place_breaths(score,voice,spans,origin,pcm):
    from ostf_sdk._breath import render_breaths
    from ostf_sdk._offline_singing import _clock

    first = min(origin,spans[0][0])
    end = max(origin+len(pcm)//2,spans[-1][1])
    if end-first > 60*48000:
        raise ValueError("voice with breaths exceeds 60 seconds")
    data = bytearray(2*(end-first))
    data[2*(origin-first):2*(origin-first)+len(pcm)] = pcm
    layer, issues = render_breaths(voice,[span[3] for span in spans],_clock(score),first,end-first)
    if issues:
        raise ValueError("breath conflict: "+str(issues[0]))
    for a,b,name,_ in spans:
        region = slice(2*(a-first),2*(b-first))
        if any(data[region]):
            raise ValueError("breath overlaps rendered voice: "+name)
        data[region] = layer[region]
    return first,bytes(data)
