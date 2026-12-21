"""Audition delayed vibrato as explicit score curves on the mixed.ostf duet."""
import json
import math
from pathlib import Path
import sys

from approach_preview import approach
from check_stored_ticks import frame
from make_transfer import encode
from ostf_sdk._offline_singing import _requests

HERE=Path(__file__).resolve().parent


def ease(t):
    t=max(0.,min(1.,t))
    return t*t*(3-2*t)


def previews(source):
    # Never infer permission to edit an existing curve from its ID or shape.
    authored={c["targetNoteId"] for j in _requests(source) for c in j["pitchCurves"]}
    plain=approach(source)
    score=json.loads(plain)
    for j in _requests(plain):
        clip,=[c for track in score["tracks"] for c in track["clips"] if c["id"]==j["clipId"]]
        perf,=[p for p in clip["vocalPerformances"] if p["id"]==j["performanceId"]]
        curves=perf["pitchCurves"]
        lower=j["voice"]["id"]=="voice.lower"
        for note in j["notes"]:
            key=note["id"]
            if key in authored:
                continue
            events=[p for p in j["phonemes"] if p["resolvedNoteId"]==key and
                    p["alphabet"]=="ipa" and p.get("namespace") is None and p["symbol"] in "aeiouɯɑyɛ"]
            if len(events)!=1:
                continue
            vowel=events[0]
            if vowel["start_tick"]!=note["startTick"]:
                continue
            generated=next((c for c in curves if c["targetNoteId"]==key),None)
            offset=j["clipStartTick"]
            end=min(note["endTick"],vowel["end_tick"])
            if generated:
                end=min(end,offset+generated["points"][1]["at"])
            stop=frame(end,score)
            if stop-note["startFrame"]<28800:
                continue
            # Sample in clip ticks, but evolve phase in seconds even across tempo changes.
            points=[]
            for tick in range(note["startTick"],end,8):
                sample=frame(tick,score)
                t=(sample-note["startFrame"])/48000
                left=(stop-sample)/48000
                envelope=ease((t-.2)/.18)*ease((left-.06)/.12)
                phase=(4.85 if lower else 5.15)*t+.10*t*t+(.31 if lower else 0)
                cents=(13 if lower else 17)*envelope*math.sin(math.tau*phase)
                points.append(dict(at=tick-offset,value=round(cents,5)))
            if generated:
                generated["points"]=points+generated["points"][1:]
            else:
                points.append(dict(at=end-offset,value=0))
                curves.append(dict(id="sustain."+key,targetNoteId=key,unit="cents",
                                   interpolation="linear",points=points))
    return plain,encode(score)


def write(root):
    root.mkdir()
    score=json.loads((HERE/"mixed.ostf").read_bytes())
    score["timeline"]["tempoChanges"]=[dict(at=t,bpm=b) for t,b in
                                       ((0,75),(1440,54.5),(2400,63.75),(4080,55))]
    for track in score["tracks"]:
        clip=track["clips"][0]
        clip["notes"][3]["duration"]-=240
        clip["vocalPerformances"][0]["phonemeEvents"][-2]["duration"]-=240
    source=encode(score)
    plain,moving=previews(source)
    for name,data in (("source",source),("plain",plain),("moving",moving)):
        (root/(name+".ostf")).write_bytes(data)


if __name__=="__main__":
    write(Path(sys.argv[1]))
