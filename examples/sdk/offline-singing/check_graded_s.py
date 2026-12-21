"""Measure gain steps at duration boundaries, independently of dry RMS variation."""
import base64
import json
from pathlib import Path
import sys

from check_sibilant_vowels import audition, db, samples
from continuous import PROFILES
from make_transfer import encode
from ostf_sdk._offline_singing import _requests
from parallel_vowels import capabilities, render_balanced


def gains(j,singer,n,length):
    notes=[dict(j["notes"][0],midi=59,startFrame=n,endFrame=n+length)]
    phones=[dict(p,symbol=s,startFrame=a,endFrame=b)
            for p,s,a,b in zip(j["phonemes"],"sa",(0,n),(n,n+length))]
    outputs=[]
    for mode in ("sibilant","balanced","graded_s"):
        caps=capabilities(singer,**{mode:True})
        job=dict(j,protocol=caps["protocol"],operation="render",capabilities=caps,
                 pcm=dict(j["pcm"],startFrame=0,frameCount=n+length),
                 notes=notes,phonemes=phones,pitchCurves=[],unsupported=[])
        result=render_balanced(job,caps,PROFILES[singer])
        x=samples(base64.b64decode(result["audio"]))
        if outputs:
            assert x[n-1:]==dry[n-1:] and x[0]==dry[0] and result["checkpoints"]==points
        else:
            dry,points=x,result["checkpoints"]
        outputs.append(db(x[:n]))
    if n<=288 or n>=3168 or length<=1536:
        assert dry==x
    if 360<=n<=2880 and length>=1920:
        assert outputs[1]==outputs[2]
    return [v-outputs[0] for v in outputs[1:]]


def check(path,root):
    root.mkdir()
    score=json.loads(path.read_bytes())
    # Six ticks at 60 BPM, PPQ 960. Keep the original vowel onset.
    score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][0].update(start=-6,duration=6)
    source=encode(score)
    (root/"pickup.ostf").write_bytes(source)
    j,=[v for v in _requests(source) if v["voice"]["id"]=="voice.lead"]
    for name in ("extended","compact"):
        for axis,edges in (("s",(288,360,2880,3168)),("vowel",(1536,1920))):
            for gate in edges:
                rows=[gains(j,name,t,2880) if axis=="s" else gains(j,name,360,t)
                      for t in (gate-1,gate,gate+1)]
                jumps=[max(abs(u-v) for u,v in zip(col,col[1:])) for col in zip(*rows)]
                print(name,axis,gate,[round(x,5) for x in jumps],flush=True)
                assert jumps[1]<.05
                if gate in (288,2880,1920):
                    assert jumps[0]>.1 and jumps[1]<jumps[0]
    audition(source,root,("balanced","graded-s"))


if __name__=="__main__":
    check(Path(sys.argv[1]),Path(sys.argv[2]))
