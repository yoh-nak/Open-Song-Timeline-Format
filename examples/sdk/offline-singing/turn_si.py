"""Pitch scoops, reversals and releases over short and sustained Spanish /si/."""
import json
from pathlib import Path
import sys

from bend_si import audition,encode,render,score


def turns():
    song=json.loads(score())
    for track in song["tracks"]:
        clip=track["clips"][0]
        curves=clip["vocalPerformances"][0]["pitchCurves"]
        lead=track["id"]=="lead"
        for i in (3,5,7,9):
            note=clip["notes"][i]
            if i==9:
                note["pitch"]=62 if lead else 57
            start,length=note["start"],note["duration"]
            sign=1 if lead else -1
            peak=40 if i==3 else 32
            points=[(0,-70*sign),(peak,35*sign),(peak+32,0)]
            if i==9:
                points.append((length-120,0))
            points.append((length,-90*sign))
            curves.append(dict(id="turn."+note["id"],targetNoteId=note["id"],unit="cents",
                               interpolation="linear",points=[dict(at=start+t,value=v) for t,v in points]))
    return encode(song)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for name in ("original","reverse"):
        folder=root/name
        render(folder,reverse=name=="reverse",source=turns())
        audition(folder,expected=turns())
