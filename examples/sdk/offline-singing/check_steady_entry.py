"""Repeat the same vowel with different breath streams and absolute starts."""
import base64
import json
from pathlib import Path
from statistics import mean,pstdev
import struct
import sys
import wave

from check_phrase_entry import audition
from check_parallel_vowels import rms,samples
from check_sibilant_vowels import db
from continuous import PROFILES
from ostf_sdk._offline_singing import _requests
from parallel_vowels import capabilities,render_balanced


def repeat(j,singer,midi,symbol,mode):
    caps=capabilities(singer,**{mode:True})
    notes=[]
    phones=[]
    for i in range(8):
        start=12000*(i+1)
        note=dict(j["notes"][0],id=f"note.{i}",midi=midi,startFrame=start,endFrame=start+2880)
        notes.append(note)
        phones.append(dict(j["phonemes"][1],id=f"event.{i}",unit_id=f"unit.{i}",symbol=symbol,
                           startFrame=start,endFrame=start+2880,note_id=note["id"],resolvedNoteId=note["id"]))
    job=dict(j,protocol=caps["protocol"],operation="render",capabilities=caps,unsupported=[],
             pcm=dict(j["pcm"],startFrame=12000,frameCount=7*12000+2880),
             notes=notes,phonemes=phones,pitchCurves=[])
    result=render_balanced(job,caps,PROFILES[singer])
    raw=samples(base64.b64decode(result["audio"]))
    assert len(raw)==87360 and max(map(abs,raw))<32767
    return raw,result["checkpoints"]


def check(path,root):
    root.mkdir()
    jobs=list(_requests(path.read_bytes()))
    assert len(jobs)==2
    summary=[]
    for singer in ("compact","extended"):
        for midi in (48,59,69,76):
            for symbol in "aiu":
                data=[[],[]]
                for j in jobs:
                    outputs=[repeat(j,singer,midi,symbol,m) for m in ("phrase_entry","steady_entry")]
                    (before,a),(after,b)=outputs
                    assert a==b
                    for start in range(0,96000,12000):
                        assert before[start+384:start+12000]==after[start+384:start+12000]
                        for rows,(x,_) in zip(data,outputs):
                            rows.append(db(x[start:start+96]))
                    if midi==59 and symbol=="u" and j["voice"]["id"]=="voice.lead":
                        for label,(x,_) in zip(("before","after"),outputs):
                            gain=2048/rms(x)
                            matched=[round(v*gain) for v in x]
                            assert max(map(abs,matched))<32768 and abs(rms(matched)-2048)<.1
                            with wave.open(str(root/f"{singer}-{label}.wav"),"wb") as out:
                                out.setparams((1,2,48000,0,"NONE","NONE"))
                                out.writeframes(struct.pack(f"<{len(x)}h",*matched))
                assert len(set(data[1]))==16
                row=[pstdev(x) for x in data]
                print(singer,midi,symbol,*[round(x,3) for x in row],flush=True)
                assert row[1]<row[0]
                summary.append(row)
    print("mean SD",list(map(mean,zip(*summary))),flush=True)
    audition(path,root,"phrase-entry","steady-entry")


if __name__=="__main__":
    check(Path(sys.argv[1]),Path(sys.argv[2]))
