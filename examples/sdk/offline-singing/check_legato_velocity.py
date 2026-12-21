"""Measure soft-note junctions against fresh dry renders and separate ramps."""
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from connected_si import encode,read
from cross_s import HERE
from negotiate import run
from paired_s import paired
from remix_si import update
from reuse import previous_by_voice
from support_si import bridge,expression,join_soft,mix,rms


def check(folder,reverse,tmp):
    edits=[(f"lead.{i}",v) for i,v in enumerate((48,48,32,64,72,32),1)]
    score=json.loads(paired())
    for n,(_,v) in zip(score["tracks"][0]["clips"][0]["notes"][1:7],edits,strict=True):
        n["velocity"]=v
    source=encode(score)
    out=tmp/"joined"
    with patch("subprocess.Popen",side_effect=AssertionError("unexpected engine")):
        for extra in ([("lead.1",34)],[("lead.2",128)]):
            try:
                update(folder,"lead","clip.lead","lead.1",48,out,then=extra)
            except ValueError:
                assert not out.exists()
            else:
                raise AssertionError("invalid batch")
        update(folder,"lead","clip.lead","lead.1",48,out,then=edits[1:])
    assert (out/"edited.ostf").read_bytes()==source
    audit=json.loads((out/"remix.json").read_bytes())
    assert [(e["noteId"],e["velocity"]) for e in audit["edits"]]==edits
    selected={(e["trackId"],e["clipId"],e["noteId"]) for e in audit["edits"]}
    a=[sys.executable,str(HERE/"parallel_vowels.py"),"--singer","extended","--connected-s"]
    b=[sys.executable,str(HERE/"continuous.py"),"--singer","compact"]
    if reverse:
        a,b=b,a
    reports=run(source,tmp/"full",a,routes={"voice.lower":b},strict=True,mix=True,voice_ends=True,
                ipa_map=(HERE/"compact.json").read_bytes())
    assert all(r["mode"]=="full" for r in reports)
    fresh=previous_by_voice(tmp/"full")
    info,_,after=mix(fresh,source=source,joined=selected)
    _,_,independent=mix(fresh,source=source)
    assert after==read(out/"monitor.wav") and info["softNotes"]==audit["softNotes"]
    for name,data in (("after",after),("separate",independent)):
        gain=2048/rms(data)
        assert read(out/(name+".wav"))==[round(v*gain) for v in data]
    job,pcm,_=fresh["voice.lead"]
    stem,_=bridge(job,pcm)
    separate,_,_=expression(job,stem,source)
    joined,_,rows=expression(job,stem,source,joined=selected)
    assert [r.get("joinedFrom") for r in rows]==[None,"lead.1",None,"lead.3",None,"lead.5"]
    last=0
    for edge,db in ((57600,-6),(86400,-6),(118800,-5.5)):
        t=edge-28800
        assert independent[last:t-480]==after[last:t-480]
        assert separate[last:t-480]==joined[last:t-480]
        last=t+480
        def level(x):
            return 20*math.log10(rms(x[t-48:t+48])/rms(stem[t-48:t+48]))
        print(reverse,edge,round(level(separate),3),round(level(joined),3))
        assert abs(level(separate))<.25 and abs(level(joined)-db)<.35
    assert independent[last:]==after[last:] and separate[last:]==joined[last:]
    gap=deepcopy(rows[:2])
    gap[0]["endFrame"]-=1
    control=separate.copy()
    join_soft(stem,control,gap,28800,{"lead.1","lead.2"})
    join_soft(stem,control,rows[:2],28800,{"lead.1"})
    assert control==separate


if __name__=="__main__":
    for label in ("original","reverse"):
        with TemporaryDirectory() as temp:
            check(Path(sys.argv[1])/label,label=="reverse",Path(temp))
