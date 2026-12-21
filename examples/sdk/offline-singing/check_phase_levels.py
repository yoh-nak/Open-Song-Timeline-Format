"""Engine-internal phase perturbations. Hosts must keep checkpoint state opaque."""
from pathlib import Path
import sys
import base64
import json
import math
import struct

from continuous import ONSET_STATE,PROFILES
from parallel_vowels import capabilities,render_balanced
from check_si_levels import rise,rms
from statistics import mean,pstdev


def sweep(folder,singer,midi,phases,mode="cycle_si"):
    j=json.loads((folder/"edit/0.request.json").read_bytes())
    r=json.loads((folder/"edit/0.report.json").read_bytes())
    q=j["phonemes"][4]
    start=q["startFrame"]
    note=dict(j["notes"][2],midi=midi,endFrame=start+7680)
    pcm=dict(j["pcm"],startFrame=start,frameCount=7680)
    point=r["checkpoints"][4]
    state=ONSET_STATE.unpack(base64.b64decode(point["state"]))
    assert state[-1]>=1440
    caps=capabilities(singer,**{mode:True})
    # Only the oscillator phase changes within a mode and pitch.
    for phase in phases:
        resume=dict(point,state=base64.b64encode(ONSET_STATE.pack(phase,*state[1:])).decode())
        job=dict(j,pcm=pcm,capabilities=caps,resume=resume,notes=[note],pitchCurves=[],
                 phonemes=[dict(q,endFrame=start+7680)])
        reply=render_balanced(job,caps,PROFILES[singer])
        raw=base64.b64decode(reply["audio"])
        yield list(struct.unpack(f"<{len(raw)//2}h",raw))


def db(x):
    return 20*math.log10(max(1,rms(x)))


def check(root):
    phases=[(i+.5)/12 for i in range(12)]
    rows=[]
    jumps=[]
    for singer in ("compact","extended"):
        for midi in (*range(41,52),60):
            n=round(48000/(440*2**((midi-69)/12)))
            x,y=[list(sweep(root/singer,singer,midi,phases,mode)) for mode in ("cycle_si","phase_si")]
            for a,b in zip(x,y,strict=True):
                assert a[:24]==b[:24] and a[5*n:]==b[5*n:] and max(map(abs,b))<32767
                if midi==60:
                    assert a==b
                else:
                    jumps.append(rise(b,0,192)-rise(a,0,192))
            if midi==60:
                continue
            row=[pstdev(db(v[:w]) for v in group) for w in (192,n) for group in (x,y)]
            rows.append(row)
            print(singer,midi,*[round(v,3) for v in row],flush=True)
    average=[mean(c) for c in zip(*rows)]
    print("means",average,"worst 4 ms rise difference",max(jumps),flush=True)
    assert average[1]<average[0] and average[3]<average[2]


if __name__=="__main__":
    check(Path(sys.argv[1]))
