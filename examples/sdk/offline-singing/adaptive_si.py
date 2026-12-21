"""Compare fixed and level-dependent consonant gain across three octaves."""
import json
from pathlib import Path
import sys

from register_si import register_score
from soft_si import changed_ranges,compare,encode,previous_by_voice,render,rms,save


def score():
    song=json.loads(register_score())
    for track in song["tracks"]:
        notes=track["clips"][0]["notes"]
        for note in notes[1::2]:
            note["velocity"]=32
        notes[4]["velocity"]=48
    return encode(song)


def audition(folder,source):
    takes=previous_by_voice(folder/"edit")
    _,_,fixed=compare(takes,source)
    events,_,adaptive=compare(takes,source,adaptive=True)
    job=takes["voice.lead"][0]
    origin=job["pcm"]["startFrame"]
    audit=dict(sourceSha256=job["sourceSha256"],startFrame=origin,frameCount=len(fixed),
               voices=events,mixRanges=changed_ranges(fixed,adaptive,origin))
    (folder/"levels.json").write_bytes(encode(audit))
    save(folder/"monitor.wav",adaptive)
    for name,data in (("fixed",fixed),("adaptive",adaptive)):
        gain=2048/rms(data)
        save(folder/(name+".wav"),[round(v*gain) for v in data])


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for label in ("original","reverse"):
        folder=root/label
        render(folder,reverse=label=="reverse",source=score())
        audition(folder,score())
