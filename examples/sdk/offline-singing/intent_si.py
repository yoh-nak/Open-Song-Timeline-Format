"""Exercise velocity and linear cents curves in both routed assignments."""
import json
from pathlib import Path
import sys

from connected_si import encode
from cross_s import render
from register_si import register_score
from support_si import audition


def score():
    song=json.loads(register_score())
    for track in song["tracks"]:
        clip=track["clips"][0]
        note=clip["notes"][5]
        start=note["start"]
        clip["vocalPerformances"][0]["pitchCurves"].append(dict(
            id="bend."+note["id"],targetNoteId=note["id"],unit="cents",interpolation="linear",
            points=[dict(at=start,value=-60),dict(at=start+note["duration"],value=60)]))
        if track["id"]=="lead":
            note["velocity"]=48
        else:
            clip["notes"][7]["velocity"]=64
    return encode(song)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for name in ("original","reverse"):
        folder=root/name
        render(folder,reverse=name=="reverse",source=score())
        audition(folder)
