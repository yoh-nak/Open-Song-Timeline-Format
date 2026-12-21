"""Four different high turns with two otherwise identical velocity settings."""
import json
from pathlib import Path
import sys

from high_s import audition,encode,phrase,save
from connected_si import read
from rotate_s import render
from shift_s import limited


def score(velocity):
    if velocity not in (24,80):
        raise ValueError("expected velocity 24 or 80")
    song=json.loads(phrase())
    for part in song["tracks"]:
        clip=part["clips"][0]
        sign=1 if part["id"]=="lead" else -1
        curves=clip["vocalPerformances"][0]["pitchCurves"]
        for i,curve,peak,depth,initial in zip((3,5,7,9),curves,(22,28,30,20),
                                               (35,65,45,75),(-30,-60,-80,-40),strict=True):
            n=clip["notes"][i]
            n.update(pitch=81,velocity=velocity)
            pts=curve["points"]
            pts[0]["value"]=sign*initial
            pts[1].update(at=n["start"]+peak,value=sign*depth)
    return encode(song)


def generate(root,velocity):
    source=score(velocity)
    folder=root/str(velocity)
    folder.mkdir(parents=True)
    for label in ("original","reverse"):
        take=folder/label
        render(take,reverse=label=="reverse",source=source)
        audition(take,source,dense=True)
        audition(take,source,dense=True,local=limited)


def listen(root):
    # Recover the stem mix level from the logged monitor gain, then use
    # the same gain for both excerpts so the velocity contrast survives.
    for label in ("original","reverse"):
        clips=[]
        for velocity in (24,80):
            folder=root/str(velocity)/label
            gain=json.loads((folder/"local.json").read_bytes())["gain"]
            clips.append([v/gain for v in read(folder/"local.wav")])
        scale=24000/max(abs(v) for clip in clips for v in clip)
        output=[round(v*scale) for v in clips[0]]+[0]*24000+[round(v*scale) for v in clips[1]]
        save(root/(label+"-levels.wav"),output)


if __name__=="__main__":
    for v in (24,80):
        generate(Path(sys.argv[1]),v)
    listen(Path(sys.argv[1]))
