"""Unequal vowel lengths and a two-voice phrase with a tempo change."""
import base64
import json
from pathlib import Path
import sys

from check_brief_vowels import audition, levels, reversal, samples
from continuous import PROFILES, render
from make_transfer import _fixture_ppq, encode
from ostf_sdk._offline_singing import _requests
from parallel_vowels import capabilities


def pair_audio(job,singer,mode,pair,left,right):
    caps=capabilities(singer,**{mode:True})
    notes=[dict(v,midi=59,startFrame=a,endFrame=b)
           for v,(a,b) in zip(job["notes"],[(0,left),(left,left+right)])]
    phones=[dict(p,symbol=s,startFrame=n["startFrame"],endFrame=n["endFrame"])
            for p,s,n in zip(job["phonemes"],pair,notes)]
    j=dict(job,protocol=caps["protocol"],operation="render",capabilities=caps,unsupported=[],
           pcm=dict(job["pcm"],startFrame=0,frameCount=left+right),notes=notes,phonemes=phones,pitchCurves=[])
    return base64.b64decode(render(j,caps,PROFILES[singer])["audio"])


def check(root):
    root.mkdir()
    score=json.loads(Path(__file__).with_name("mixed.ostf").read_bytes())
    _fixture_ppq(score,240)
    score["ppq"]=960
    # Keep the first and last vowels long, with a rapid pair in between.
    score["timeline"]["tempoChanges"]=[dict(at=t,bpm=b) for t,b in ((0,60),(480,250),(960,60))]
    source=encode(score)
    (root/"mixed-lengths.ostf").write_bytes(source)
    job,=[v for v in _requests(source) if v["voice"]["id"]=="voice.lower"]
    print([p["endFrame"]-p["startFrame"] for p in job["phonemes"]],flush=True)
    for a,b in [(60,160),(160,60),(160,30),(72,120),(120,36),(84,160),(96,160)]:
        totals=[0.,0.]
        for singer in ("extended","compact"):
            for pair in ("ai","ia","ei","ie","ou","uo","ae","io"):
                def audio(mode):
                    return pair_audio(job,singer,mode,pair,48*a,48*b)
                standard=audio("brief")
                adaptive=audio("adaptive")
                if a<=60 or b<=30:
                    assert adaptive==audio("rapid")
                elif a>=96 and b>=48:
                    assert adaptive==standard
                for i,raw in enumerate((standard,adaptive)):
                    totals[i]+=reversal(levels(samples(raw),48*a))
        print(a,b,[round(v/16,4) for v in totals],flush=True)
        if a==60:
            assert totals[1]<totals[0]
    audition(root,score,("brief","adaptive","rapid"))


if __name__=="__main__":
    check(Path(sys.argv[1]))
