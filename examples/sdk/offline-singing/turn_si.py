"""Pitch scoops, reversals and releases over short and sustained Spanish /si/."""
import json
from pathlib import Path

from bend_si import audition,encode,render,score


def turns(*,early=False):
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
            if early:
                peak=20 if i==3 else 16
            points=[(0,-70*sign),(peak,35*sign),(peak+32,0)]
            if i==9:
                points.append((length-120,0))
            points.append((length,-90*sign))
            curves.append(dict(id="turn."+note["id"],targetNoteId=note["id"],unit="cents",
                               interpolation="linear",points=[dict(at=start+t,value=v) for t,v in points]))
    return encode(song)


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("--early",action="store_true",help="Turn at 12.5 ms instead of 25 ms")
    args=parser.parse_args()
    root=args.folder
    source=turns(early=args.early)
    root.mkdir()
    for name in ("original","reverse"):
        folder=root/name
        render(folder,reverse=name=="reverse",source=source)
        audition(folder,expected=source)
