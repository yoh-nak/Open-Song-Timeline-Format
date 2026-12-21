"""Compare the original curved vowel mix with stronger phase-matched entries."""
from pathlib import Path
import sys

from bend_si import compare,encode,previous_by_voice,rms,save,track
from turn_si import turns,render,audition as baseline
import json


def score_for(kind):
    if kind in ("early","turns"):
        return turns(early=kind=="early")
    if kind!="middle":
        raise ValueError(kind)
    song=json.loads(turns())
    for part in song["tracks"]:
        clip=part["clips"][0]
        for curve in clip["vocalPerformances"][0]["pitchCurves"]:
            points=curve["points"]
            sign=1 if points[1]["value"]>0 else -1
            points[0]["value"]=-50*sign
            points[1]["value"]=55*sign
            shift=(points[1]["at"]-points[0]["at"])//4
            for point in points[1:3]:
                point["at"]-=shift
    return encode(song)


def reinforce(job,samples,events):
    return track(job,samples,events,reinforce=True)


def audition(folder,source):
    if (folder/"paired.ostf").read_bytes()!=source:
        raise ValueError("unexpected turn score")
    takes=previous_by_voice(folder/"edit")
    changes,_,mix=compare(takes,source,processor=reinforce)
    job=takes["voice.lead"][0]
    gain=2048/rms(mix)
    save(folder/"reinforced.wav",[round(v*gain) for v in mix])
    report=dict(sourceSha256=job["sourceSha256"],startFrame=job["pcm"]["startFrame"],
                frameCount=len(mix),voices=changes,gain=gain)
    (folder/"reinforced.json").write_bytes(encode(report))


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for kind in ("early","turns","middle"):
        source=score_for(kind)
        (root/kind).mkdir()
        for label in ("original","reverse"):
            folder=root/kind/label
            render(folder,reverse=label=="reverse",source=source)
            baseline(folder,expected=source)
            audition(folder,source)
