"""A late backing entrance, internal rests and independent voice ends."""
import json
from pathlib import Path
import sys

from connected_si import encode,host,phrase


def staggered():
    song=json.loads(phrase())
    clip=song["tracks"][1]["clips"][0]
    notes=clip["notes"]
    phones=clip["vocalPerformances"][0]["phonemeEvents"]
    notes.pop()
    phones.pop()
    song["lyrics"]["alignments"]=[a for a in song["lyrics"]["alignments"] if a["noteIds"]!=["lower.9"]]
    # Tick ranges on the clip clock. Keep the authored words and shared tempo map.
    for i,a,b in [(0,320,480),(4,1920,2160),(5,2464,2880),(6,3180,3360),(8,3840,4160)]:
        for events in (notes,phones):
            events[i].update(start=a,duration=b-a)
    return encode(song)


def render(root):
    root.mkdir()
    source=staggered()
    (root/"staggered.ostf").write_bytes(source)
    prior=json.loads(source)
    prior["tracks"][1]["clips"][0]["notes"][6]["pitch"]+=2
    initial=encode(prior)
    (root/"prior.ostf").write_bytes(initial)
    for singer in ("compact","extended"):
        folder=root/singer
        folder.mkdir()
        def take(label,score,previous=None):
            return host(score,folder/label,singer,"connected-s",previous,voice_ends=True)
        before=take("base",initial)
        edit=take("edit",source,folder/"base")
        full=take("full",source)
        for key,(report,x,j) in edit.items():
            print(singer,key,report["mode"],report.get("resumedAt"),report["outputPcm"],flush=True)
            assert x==full[key][1] and report["checkpoints"]==full[key][0]["checkpoints"]
        assert before["voice.lead"][1]==edit["voice.lead"][1]
        assert edit["voice.lead"][0]["mode"]=="reused"
        assert edit["voice.lower"][0]["mode"]=="partial"
        assert (folder/"edit/mix.wav").read_bytes()==(folder/"full/mix.wav").read_bytes()


if __name__=="__main__":
    render(Path(sys.argv[1]))
