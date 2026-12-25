"""Measure vibrato on the rendered PCM and compare it with the no-depth control."""
from pathlib import Path
import json
import sys
import struct
from check_region_events import fixture, render_score_region
from check_air_valley import preview
from region_pitch import measure_region_vibrato, measure_region_pitch, _modulation
import math


def take(depth, onset, rate):
    raw,_,opts=fixture()
    doc=json.loads(raw)
    for track in doc["tracks"]:
        clip=track["clips"][0]
        clip["duration"]+=960
        clip["notes"][-1]["duration"]+=960
        clip["vocalPerformances"][0]["phonemeEvents"][-1]["duration"]+=960
    opts["default"]+=["--vibrato","--vibrato-depth",str(depth),"--vibrato-onset-ms",
                      str(onset),"--vibrato-rate",str(rate)]
    region,_=render_score_region(json.dumps(doc).encode(),start=21000,end=300480,
                                 event_plan=True,**opts)
    return region


def control():
    # Independent 440 Hz test oscillator, 20-cent peak with no depth ramp.
    phase=0.
    samples=[]
    for i in range(67200):
        phase+=math.tau*440*2**(20*math.sin(math.tau*6*i/48000)/1200)/48000
        samples.append(round(8000*math.sin(phase)))
    gate=dict(startFrame=0,endFrame=len(samples))
    event=dict(gate,requestedIPA="a",noteMidi=69,eventId="tone",unitId="unit",
               scorePitchSegments=[dict(gate,firstCents=0,lastCents=0)])
    stem=dict(events=[event],audio=struct.pack(f"<{len(samples)}h",*samples))
    region=dict(stems={"probe":stem},pcm=dict(startFrame=0,frameCount=len(samples),
                                              channels=1,rateHz=48000,format="s16le"))
    result=measure_region_vibrato(region,"probe",2400)
    wide=_modulation(measure_region_pitch(region,"probe",[2400+960*i for i in range(64)]))
    result["widePeakCents"]=wide["observedPeakCents"]
    assert abs(result["rateHz"]-6)<.03 and 19<result["observedPeakCents"]<21
    assert abs(result["observedPeakCents"]-20)<abs(result["widePeakCents"]-20)
    assert _modulation([dict(r,eventId=str(i)) for i,r in enumerate(result["observations"])])["status"]=="multiple-events"
    assert _modulation([dict(r,errorCents=i) for i,r in enumerate(result["observations"])])["status"]=="uncertain"
    print("control",result["rateHz"],result["observedPeakCents"],flush=True)
    event["scorePitchSegments"][0]["startFrame"]=1500
    assert measure_region_vibrato(region,"probe",2400)["status"]=="incomplete"
    event["scorePitchSegments"][0]["startFrame"]=0
    stem["events"]=[dict(event,endFrame=33600),dict(event,eventId="next",startFrame=33600)]
    # Give the split event its actual clipped note spans.
    for row in stem["events"]:
        row["scorePitchSegments"]=[dict(startFrame=row["startFrame"],endFrame=row["endFrame"],
                                        firstCents=0,lastCents=0)]
    assert measure_region_vibrato(region,"probe",2400)["status"]=="incomplete"
    return result


def check(root):
    root.mkdir(parents=True)
    metrics={"control":control()}
    for label,depth,onset,rate in (("dry",0,160,5),("soft",50,160,5),("full",100,160,5),("late",100,320,6)):
        r=take(depth,onset,rate)
        voice="voice.lead"
        audio=r["stems"][voice]["audio"]
        pcm=struct.unpack(f"<{len(audio)//2}h",audio)
        preview(root/(label+".wav"),pcm)
        if not depth:
            dry=pcm
            lower=r["stems"]["voice.lower"]["audio"]
        else:
            first=next(i+21000 for i,(x,y) in enumerate(zip(dry,pcm)) if x!=y)
            assert 60000+onset*48<=first<60000+(onset+10)*48
            assert pcm[:39000]==dry[:39000]
            assert r["stems"]["voice.lower"]["audio"]==lower
        result=measure_region_vibrato(r,voice,204000+520*48)
        metrics[label]=result
        if depth:
            result["firstDifferentFrame"]=first
            assert result["status"]=="estimated" and abs(result["rateHz"]-rate)<.15
            assert 18*depth/100 < result["observedPeakCents"] < 24*depth/100
        else:
            assert result["status"]=="below-threshold"
        print(label,{k:v for k,v in result.items() if k!="observations"},flush=True)
    assert abs(metrics["full"]["observedPeakCents"]/metrics["soft"]["observedPeakCents"]-2)<.1
    (root/"vibrato.json").write_text(json.dumps(metrics,indent=2),encoding="utf8")


if __name__=="__main__":
    check(Path(sys.argv[1]))
