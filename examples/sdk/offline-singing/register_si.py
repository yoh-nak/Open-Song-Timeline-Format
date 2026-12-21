"""Short Spanish /si/ across registers in the two routed assignments."""
import json
from pathlib import Path
import sys

from connected_si import encode
from cross_s import render
from paired_s import paired
from swap_si import audition


def register_score():
    song=json.loads(paired())
    for track in song["tracks"]:
        clip=track["clips"][0]
        phones=clip["vocalPerformances"][0]["phonemeEvents"]
        for k,(pitch,friction,length) in enumerate(((45,20,80),(57,24,96),(69,28,112),(81,24,128))):
            note=clip["notes"][2*k+1]
            s,v=phones[3*k+1:3*k+3]
            note.update(pitch=pitch,duration=length)
            v["duration"]=length
            s.update(start=v["start"]-friction,duration=friction)
            first=phones[3*k]
            first["duration"]=s["start"]-first["start"]
    return encode(song)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for name in ("original","reverse"):
        render(root/name,reverse=name=="reverse",source=register_score())
        audition(root/name)
