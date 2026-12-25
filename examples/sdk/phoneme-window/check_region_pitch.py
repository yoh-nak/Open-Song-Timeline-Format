"""Compare independently measured PCM with score targets after singer and lyric edits."""
import json
import math
from pathlib import Path
import random
import struct
import sys

from check_region_events import fixture, render_score_region
from check_bound_singer import cast
from region_pitch import measure_region_pitch, _period
from check_air_valley import preview


def controls():
    for hz in (90,110,220,440,880):
        x=[round(8000*math.sin(math.tau*hz*i/48000)) for i in range(2880)]
        result=_period(x)
        assert result["status"]=="estimated" and abs(1200*math.log2(result["measuredHz"]/hz))<.2
    assert _period([120]*2880)["status"]=="flat"
    rng=random.Random(36)
    assert _period([rng.randint(-10000,10000) for _ in range(2880)])["status"]=="uncertain"


def check(root):
    controls()
    source,saved,bank=fixture()
    root.mkdir(parents=True)
    metrics={}
    frames=[30000,48000,84000,132000,180000,228000]
    for label,opts,picks in (("original",bank,None),("edited",bank,saved),
                             ("switched",cast("compact-wide"),saved)):
        region,_=render_score_region(source,start=21000,end=252480,event_plan=True,
                                     saved_pronunciation=picks,**opts)
        metrics[label]={}
        for voice,stem in region["stems"].items():
            rows=measure_region_pitch(region,voice,frames)
            metrics[label][voice]=rows
            print(label,voice,[(r["ipa"],round(r["errorCents"],3) if "errorCents" in r
                                else r["status"]) for r in rows],flush=True)
            assert all(r["status"]=="estimated" and abs(r["errorCents"])<2 for r in rows)
            assert [r["targetHz"] for r in rows]==[r["targetHz"] for r in metrics["original"][voice]]
        lead=region["stems"]["voice.lead"]
        lower=region["stems"]["voice.lower"]
        if label=="edited":
            unchanged=lower["audio"]
            edited=lead["audio"]
        if label=="switched":
            assert lower["audio"]==unchanged and lead["audio"]!=edited
        preview(root/(label+".wav"),struct.unpack("<231480h",lead["audio"]))
    assert [metrics[k]["voice.lead"][2]["ipa"] for k in metrics]==["o","ɑ","ɑ"]
    assert [metrics[k]["voice.lower"][2]["ipa"] for k in metrics]==["o","a","a"]
    assert [metrics[k]["voice.lead"][3]["ipa"] for k in metrics]==["a","i","i"]
    edge=measure_region_pitch(region,"voice.lead",[22000,24000,36000,60000,107999,252001])
    assert [r["status"] for r in edge]==["non-vowel","window-crosses-boundary",
        "window-crosses-boundary","window-crosses-boundary","non-vowel","no-event"]
    assert all("measuredHz" not in r for r in edge)
    # Replace exactly one 60 ms observation with a tone an octave above its score.
    data=bytearray(lead["audio"])
    position=228000-21000-1440
    struct.pack_into("<2880h",data,2*position,
                     *(round(8000*math.sin(math.tau*880*i/48000)) for i in range(2880)))
    probe=dict(region,stems={"voice.lead":dict(lead,audio=bytes(data))})
    octave,=measure_region_pitch(probe,"voice.lead",[228000])
    assert abs(octave["errorCents"]-1200)<.2
    for invalid in ([],[True],[20999],[252480],[30000]*65):
        try:
            measure_region_pitch(region,"voice.lead",invalid)
        except ValueError:
            continue
        raise AssertionError(invalid)
    (root/"pitch.json").write_text(json.dumps(dict(measurements=metrics,edges=edge,octave=octave),
                                             ensure_ascii=False,indent=2),encoding="utf8")
    print("PASS",flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
