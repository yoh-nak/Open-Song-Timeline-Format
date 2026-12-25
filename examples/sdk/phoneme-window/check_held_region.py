"""Same pitch /mi/ split across a tempo change, on two host-selected profiles."""
from pathlib import Path
import json
import sys
from check_bound_singer import cast, HOST
from check_high_join import score
from check_air_valley import preview
from copy import deepcopy
from reuse import previous
from check_stop_ending import suffix
from continuous import render as synth, PROFILES
import base64
from xsampa_host import render_score_region, render
from region_pitch import measure_held_vibrato, measure_region_vibrato
import struct


def options(name):
    opts=cast(name)
    flags="--legato --nasal-m --high-vowels --high-join --vibrato --vibrato-level --vibrato-join".split()
    opts["default"].extend(flags)
    opts["routes"]["voice.lower"].extend(flags)
    return opts


def guards(region,voice,ids):
    for key,value in (("startFrame",60001),("unitId","other"),("noteMidi",78),
                      ("requestedIPA","a"),("language","other"),("noteOffsetFrames",1),
                      ("resolvedNoteId","lead.0"),("curveId","manual"),("noteEndFrame",108001)):
        bad=deepcopy(region)
        bad["stems"][voice]["events"][2][key]=value
        try:
            measure_held_vibrato(bad,voice,ids,50400)
        except ValueError:
            continue
        raise AssertionError(key)
    for selection in (ids[:1],ids[::-1],ids[::2],[ids[0],ids[0]]):
        try:
            measure_held_vibrato(region,voice,selection,50400)
        except ValueError:
            continue
        raise AssertionError(selection)


def check(root):
    root.mkdir(parents=True)
    voice="voice.lead"
    metrics={}
    for singer in ("extended","compact-wide"):
        opts=options(singer)
        def take(one):
            result,_=render_score_region(score(single=one),start=21000,end=156480,event_plan=True,**opts)
            return result
        a,b=take(False),take(True)
        x,y=[r["stems"][voice]["audio"] for r in (a,b)]
        assert x==y and len(x)==270960
        assert a["stems"]["voice.lower"]["audio"]==b["stems"]["voice.lower"]["audio"]
        render(score(),root/singer,**opts)
        job,pcm,states=previous(root/singer,0)
        assert x==pcm
        for i,edge in ((2,60000),(3,108000)):
            assert states[i]["frame"]==edge
            reply=synth(suffix(job,states[i],i),job["capabilities"],PROFILES[singer])
            assert base64.b64decode(reply["audio"])==pcm[2*(edge-21000):]
            assert reply["checkpoints"]==states[i:]
        preview(root/(singer+".wav"),struct.unpack("<135480h",x))
        metrics[singer]=[]
        print(singer,"single, split and both suffixes matched",flush=True)
        ids=["vowel.0","vowel.1","vowel.2"]
        guards(a,voice,ids)
        original=deepcopy(a)
        for start,edge in ((50400,60000),(86880,108000)):
            result=measure_held_vibrato(a,voice,ids,start)
            control=measure_region_vibrato(b,voice,start)
            assert result["status"]==control["status"]=="estimated"
            assert result["rateHz"]==control["rateHz"] and 5<=result["rateHz"]<=5.6
            assert result["observedPeakCents"]==control["observedPeakCents"]
            assert 21<result["observedPeakCents"]<24
            for row,ref in zip(result["observations"],control["observations"],strict=True):
                assert row["measuredHz"]==ref["measuredHz"]
                assert row["eventId"]==ids[int(row["frame"]>=60000)+int(row["frame"]>=108000)]
            assert any(r["frame"]==edge and r["status"]=="estimated" for r in result["observations"])
            metrics[singer].append(result)
            print(start,[(r.get("status"),r.get("rateHz"),r.get("observedPeakCents")) for r in (result,control)],flush=True)
        assert original==a
    (root/"held.json").write_text(json.dumps(metrics,indent=2),encoding="utf8")


if __name__=="__main__":
    check(Path(sys.argv[1]))
