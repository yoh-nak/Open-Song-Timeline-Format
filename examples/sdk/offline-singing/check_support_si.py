"""Measure register support and verify exact passthrough outside target vowels."""
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_approach import pitch
from connected_si import read
from register_si import register_score
from support_si import bridge,mix,previous_by_voice,rms,support


def check(folder):
    assert (folder/"paired.ostf").read_bytes()==register_score()
    edit=previous_by_voice(folder/"edit")
    info,before,after=mix(edit)
    assert (info,before,after)==mix(previous_by_voice(folder/"full"))
    assert info==json.loads((folder/"support.json").read_bytes())
    assert before==read(folder/"monitor.wav") and after==read(folder/"supported.wav")
    assert info["pcm"]["startFrame"]==28800 and len(after)==162480
    for name,data in (("prior",before),("lifted",after)):
        gain=2048/rms(data)
        saved=read(folder/(name+".wav"))
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    windows=[]
    for key,(job,pcm,_) in edit.items():
        x,_=bridge(job,pcm)
        y,changes=support(job,x)
        assert changes==info["vowelSupport"][key] and len(changes)==2
        last=0
        for k,midi in ((2,69),(3,81)):
            ref,s,v=job["phonemes"][3*k:3*k+3]
            r,a,b=s["startFrame"]-28800,v["startFrame"]-28800,v["endFrame"]-28800
            assert changes[k-2]["noteId"]==v["resolvedNoteId"]
            assert x[last:a+241]==y[last:a+241] and x[b-1]==y[b-1]
            last=b
            windows.append((a+241,b-1))
            base=rms(x[r-2880:r-480])
            levels=[20*math.log10(rms(z[a:b])/base) for z in (x,y)]
            assert levels[0]<levels[1]<-4
            assert max(map(abs,y[a:b]))<=30000
            start,center=[[pitch(z,t,midi) for z in (x,y)] for t in (a+720,(a+b)//2)]
            assert max(map(abs,start+center))<1 and center[0]==center[1]
            print(folder.name,key,midi,[round(n,3) for n in levels],start,center)
            for case in ("rest","curve","namespace","quiet","peak"):
                j=deepcopy(job)
                w=x.copy()
                if case=="rest":
                    j["phonemes"][3*k]["endFrame"]-=1
                elif case=="curve":
                    j["pitchCurves"]=[dict(targetNoteId=v["resolvedNoteId"])]
                elif case=="namespace":
                    j["phonemes"][3*k+2]["namespace"]="custom"
                elif case=="quiet":
                    w[a:b]=[0]*(b-a)
                else:
                    w[a+800]=32000
                assert support(j,w)[0][a:b]==w[a:b]
            # A deliberate reduction in the input must still sound quieter in RMS.
            soft=x.copy()
            soft[a:b]=[round(sample*.6) for sample in x[a:b]]
            softer=support(job,soft)[0]
            assert rms(softer[a:b])<rms(y[a:b])
        assert x[last:]==y[last:]
    last=0
    for left,right in sorted(windows):
        assert before[last:left]==after[last:left] and before[left:right]!=after[left:right]
        last=max(last,right)
    assert before[last:]==after[last:]


if __name__=="__main__":
    for label in ("original","reverse"):
        check(Path(sys.argv[1])/label)
