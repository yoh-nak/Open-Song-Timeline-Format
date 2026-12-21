"""Residual filter energy before a rest, with and without the next gate in view."""
import base64
import json
from pathlib import Path
import struct
import sys

from check_wide_held_slide import (source, POLICY, COMPACT, EXTENDED, CONNECTED, encode,
                                   run, previous, listen, validate_core_vocal_references)
from checkpoint_excerpt import plan
import continuous


def save(folder,name,cmd,vowel,enabled,*,gap=120,reuse=None,extra=(),nasal_ticks=0,nasal="m",last_midi=66,bend=None,stepped=False):
    data=json.loads(source(816,60))
    lyrics=data["lyrics"]
    first,second,reading={"e":("め","え","メ"),"o":("も","お","モ")}[vowel]
    lyrics["phrases"][0]["text"]=first+second
    unit=lyrics["units"][0]
    unit.update(text=first,pronunciation=reading)
    unit["phonetics"][0]["symbols"]=["m",vowel]
    lyrics["units"].append(dict(unit,id="after",text=second,pronunciation=second,
                                phonetics=[dict(unit["phonetics"][0],symbols=[vowel])]))
    link=lyrics["alignments"][0]
    link["noteIds"]=link["noteIds"][:2]
    lyrics["alignments"].append(dict(link,id="after.link",noteIds=["lead.2"],unitIds=["after"]))
    for track in data["tracks"]:
        events=track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for e in events:
            if e["symbol"]=="i":
                e["symbol"]=vowel
    clip=data["tracks"][0]["clips"][0]
    events=clip["vocalPerformances"][0]["phonemeEvents"]
    events[3]["unitId"]="after"
    for n,pitch in zip(clip["notes"],(66,79,last_midi),strict=True):
        n["pitch"]=pitch
    for seq,index in [(clip["notes"],1),(events,2)]:
        seq[index]["duration"]=192
        seq[index+1]["start"]=432+gap
    if nasal_ticks:
        kana,kata={"m":(first,reading),"n":{"e":("ね","ネ"),"o":("の","ノ")}[vowel]}[nasal]
        lyrics["phrases"][0]["text"]=first+kana
        lyrics["units"][1].update(text=kana,pronunciation=kata)
        lyrics["units"][1]["phonetics"][0]["symbols"]=[nasal,vowel]
        events[3]["start"]+=nasal_ticks
        clip["notes"][2]["start"]+=nasal_ticks
        events.insert(3,dict(events[3],id="after."+nasal,symbol=nasal,
                             start=432+gap,duration=nasal_ticks))
    if bend is not None:
        note=clip["notes"][2]
        points=(((0,0),(97,bend),(193,0),(288,0)) if stepped else
                ((0,0),(48,0),(144,bend),(240,0),(288,0)))
        clip["vocalPerformances"][0]["pitchCurves"]=[dict(
            id="bend.after",targetNoteId=note["id"],unit="cents",interpolation="step" if stepped else "linear",
            points=[dict(at=note["start"]+t,value=c)
                    for t,c in points])]
    raw=encode(data)
    validate_core_vocal_references(raw,1048576)
    (folder/(name+".ostf")).write_bytes(raw)
    policy=json.loads(POLICY)
    row=policy["choices"][0]
    row.update(sourceSymbols=["m",vowel,vowel],symbols=["m",vowel])
    row["eventIds"].pop()
    for field in row["timing"].values():
        field.pop()
    row["timing"].update(sourceTicks=[840,960,1200,1392],ticks=[840,960,1200,1392])
    flags=CONNECTED+["--held-vibrato-ramp","--wide-held-slide","--held-slide-level",
                     "--held-slide-crest","--high-mid-recovery"]
    run(raw,folder/name,EXTENDED+CONNECTED,
        routes={"voice.lead":cmd+flags+(["--rest-edge"] if enabled else [])+list(extra)},
        strict=True,mix=True,ipa_choices=encode(policy),reuse=reuse)

def verify(folder,label):
    j,x,_=previous(folder/"base",0)
    job,y,states=previous(folder/"revised",0)
    assert job["capabilities"]["timing"]==j["capabilities"]["timing"]
    assert job["capabilities"]["range"]==j["capabilities"]["range"]
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    origin=job["pcm"]["startFrame"]
    cursor=0
    for i in (2,3):
        pos=job["phonemes"][i]["endFrame"]-origin
        assert x[2*cursor:2*(pos-144)]==y[2*cursor:2*(pos-144)]
        print(label,i,struct.unpack_from("<h",x,2*(pos-1))[0],flush=True)
        assert y[2*(pos-1):2*pos]==bytes(2)
        cursor=pos
    assert x[2*cursor:]==y[2*cursor:]
    assert x!=y
    for name in ("revised","long"):
        job,raw,states=previous(folder/name,0)
        edge=job["phonemes"][2]["endFrame"]
        onset=job["phonemes"][3]["startFrame"]
        assert edge==34800 and not any(raw[2*(edge-origin):2*(onset-origin)])
        assert raw[2*(edge-origin-1):2*(edge-origin)]==bytes(2)
        points=(edge-240,edge-143,edge-1,edge,edge+100,onset,onset+96)
        for a,b in zip(points,points[1:]):
            part=plan(job,states,a,b)
            if b==edge:
                assert (len(part["phonemes"])==1)==(name=="long")
            out=continuous.render(part,part["capabilities"],continuous.PROFILES[label])
            skip=a-part["pcm"]["startFrame"]
            assert base64.b64decode(out["audio"])[2*skip:2*(skip+b-a)]==raw[2*(a-origin):2*(b-origin)]
    for filename in ("0.wav","1.wav","mix.wav"):
        assert (folder/"long"/filename).read_bytes()==(folder/"fresh"/filename).read_bytes()
    print([json.loads((folder/"long"/f"{i}.report.json").read_bytes())["mode"] for i in (0,1)],flush=True)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for v in "eo":
        for label,cmd in (("compact",COMPACT),("extended",EXTENDED)):
            folder=root/v/label
            folder.mkdir(parents=True)
            save(folder,"base",cmd,v,False)
            save(folder,"revised",cmd,v,True)
            save(folder,"long",cmd,v,True,gap=720,reuse=folder/"revised")
            save(folder,"fresh",cmd,v,True,gap=720)
            verify(folder,label)
        listen(root/v,frames=43200)
