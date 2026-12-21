"""Compare performed pitch, authored dynamics and exact routed resume output."""
import json
import math
from pathlib import Path
import sys

from check_approach import pitch
from connected_si import read
from intent_si import score
from support_si import bridge,expression,mix,previous_by_voice,rms,support


def check(folder):
    source=(folder/"paired.ostf").read_bytes()
    assert source==score()
    takes=previous_by_voice(folder/"edit")
    info,x,y=mix(takes,source=source)
    assert (info,x,y)==mix(previous_by_voice(folder/"full"),source=source)
    assert info==json.loads((folder/"support.json").read_bytes())
    assert y==read(folder/"supported.wav") and len(y)==162480
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"]
    assert reports[1]["resumedAt"]==100800
    for name,data in (("prior",x),("lifted",y)):
        gain=2048/rms(data)
        saved=read(folder/(name+".wav"))
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    for key,(job,pcm,_) in takes.items():
        lead=key=="voice.lead"
        raw,_=bridge(job,pcm)
        wet,boost,soft=expression(job,raw,source)
        assert soft==info["softNotes"][key] and boost==info["vowelSupport"][key]
        assert [r["noteId"] for r in boost]==(["lead.7"] if lead else [])
        row,=soft
        assert (row["noteId"],row["velocity"],row["gainDb"])==(
            ("lead.5",48,-6) if lead else ("lower.7",64,-4))
        if not lead:
            assert "lower.7" in [e["noteId"] for e in support(job,raw)[1]]
        a,b=row["startFrame"]-28800,row["endFrame"]-28800
        gain=20*math.log10(rms(wet[a+480:b-480])/rms(raw[a+480:b-480]))
        assert abs(gain-row["gainDb"])<.001
        assert wet[a]==raw[a] and wet[b-1]==raw[b-1]
        curve,=job["pitchCurves"]
        assert curve["targetNoteId"]==("lead.5" if lead else "lower.5")
        assert [(p["frame"],p["value"]) for p in curve["points"]]==[(100800,-60),(105000,60)]
        points=[pitch(wet,72000+t,69) for t in (840,2100,3360)]
        assert all(abs(f-target)<2.1 for f,target in zip(points,(-36,0,36)))
        assert wet[:72000]==raw[:72000]
        if not lead:
            assert wet[:a]==raw[:a] and wet[b:]==raw[b:]
        print(folder.name,key,round(gain,5),points)
        try:
            expression(job,raw,source+b" ")
        except ValueError as e:
            assert "score does not match" in str(e)
        else:
            raise AssertionError("accepted stale source")


if __name__=="__main__":
    for label in ("original","reverse"):
        check(Path(sys.argv[1])/label)
