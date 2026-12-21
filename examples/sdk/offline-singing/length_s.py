"""Short and sustained high vowels with identical onset timing."""
import json
from pathlib import Path
import sys

from high_s import audition,encode,orders,phrase
from rotate_s import render
from rotate_s import audition as baseline


def score(order,ticks):
    if ticks not in (64,128,320):
        raise ValueError("unsupported fixture duration")
    song=json.loads(phrase(order))
    for track in song["tracks"]:
        clip=track["clips"][0]
        note=clip["notes"][7]
        perf=clip["vocalPerformances"][0]
        vowel,=[v for v in perf["phonemeEvents"] if v.get("noteId")==note["id"]]
        curve,=[c for c in perf["pitchCurves"] if c["targetNoteId"]==note["id"]]
        note["duration"]=vowel["duration"]=ticks
        curve["points"][-1]["at"]=note["start"]+ticks
    return encode(song)


def generate(root,ticks):
    folder=root/str(ticks)
    folder.mkdir(parents=True)
    for order in orders():
        source=score(order,ticks)
        (folder/order).mkdir()
        for label in ("original","reverse"):
            take=folder/order/label
            render(take,reverse=label=="reverse",source=source)
            baseline(take,source)
            audition(take,source)
            audition(take,source,dense=True)


if __name__=="__main__":
    for ticks in (64,128,320):
        generate(Path(sys.argv[1]),ticks)
