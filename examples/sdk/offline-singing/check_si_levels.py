"""Measure positive short-window level changes in isolated engine probes."""
from pathlib import Path
from statistics import mean
import sys

import math,base64,struct,json
from parallel_vowels import capabilities,render_balanced
from continuous import PROFILES
from check_parallel_vowels import rms


def gate(j,singer,midi,mode="join_si",duration=3600,offset=0):
    p,q=j["phonemes"][3:5]
    onset=q["startFrame"]+offset
    a=onset-duration
    phones=[dict(p,startFrame=a,endFrame=onset),dict(q,startFrame=onset,endFrame=onset+7680)]
    note=dict(j["notes"][2],midi=midi,startFrame=onset,endFrame=onset+7680)
    pcm=dict(j["pcm"],startFrame=a,frameCount=onset+7680-a)
    caps=capabilities(singer,**{mode:True})
    job=dict(j,notes=[note],pitchCurves=[],phonemes=phones,pcm=pcm,capabilities=caps)
    raw=base64.b64decode(render_balanced(job,caps,PROFILES[singer])["audio"])
    return struct.unpack(f"<{len(raw)//2}h",raw)


def levels(x,b,width=192):
    return [20*math.log10(max(1,rms(x[b+t:b+t+width]))) for t in range(0,6144-width+1,width)]

def rise(x,b,width):
    levels_db=levels(x,b,width)
    return max(0,max(r-l for l,r in zip(levels_db,levels_db[1:])))


def check(root):
    for singer in ("compact","extended"):
        j=json.loads((root/singer/"edit/0.request.json").read_bytes())
        assert j["voice"]["id"]=="voice.lead"
        for duration,offset in ((3600,0),(6000,8713)):
            rows={width:[] for width in (192,240,384)}
            for midi in range(45,86):
                x,y=[gate(j,singer,midi,mode,duration,offset) for mode in ("join_si","ease_si")]
                assert x[:duration+24]==y[:duration+24] and x[duration+5760:]==y[duration+5760:]
                assert max(map(abs,y))<32767
                for width,data in rows.items():
                    data.append((midi,rise(x,duration,width),rise(y,duration,width)))
            for width,data in rows.items():
                notes,before,after=zip(*data)
                worse=[(m,round(b-a,2)) for m,a,b in data if b-a>.1]
                print(singer,duration,width//48,*[round(v,3) for v in
                      (mean(before),mean(after),max(before),max(after))],worse,flush=True)
                assert mean(after)<mean(before) and max(after)<max(before)


if __name__=="__main__":
    check(Path(sys.argv[1]))
