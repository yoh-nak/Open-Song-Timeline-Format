"""A duet with early, late, simultaneous and touching /s/ gates."""
import json
from pathlib import Path
import sys

from connected_si import encode,host,phrase


def paired():
    song=json.loads(phrase())
    clip=song["tracks"][1]["clips"][0]
    notes=clip["notes"]
    phones=clip["vocalPerformances"][0]["phonemeEvents"]
    pairs=[(300,444),(1368,1488),(2280,2400),(3360,3480),(4152,4248)]
    events=[]
    for index,(a,b) in enumerate(pairs):
        i=2*index
        left,right=phones[i:i+2]
        end=960*(index+1) if index<4 else 4680
        left["duration"]=a-left["start"]
        notes[i]["duration"]=b-notes[i]["start"]
        for item in (notes[i+1],right):
            item.update(start=b,duration=end-b)
        events.extend((left,dict(id=f"s.lower.{i+1}",unitId=right["unitId"],
                                 alphabet="ipa",symbol="s",start=a,duration=b-a),right))
    clip["vocalPerformances"][0]["phonemeEvents"]=events
    return encode(song)


def render(root):
    root.mkdir()
    source=paired()
    (root/"paired.ostf").write_bytes(source)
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
