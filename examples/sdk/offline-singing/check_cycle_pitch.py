"""Compare equivalent /i/ pitch controls with and without the /s/ history."""
import base64
import json
from pathlib import Path
import struct
import sys

from check_approach import pitch
from parallel_vowels import PROFILES,render_balanced,_si_period


def check(root):
    for tag in ("compact","extended"):
        j=json.loads((root/tag/"edit/0.request.json").read_bytes())
        n=j["notes"][2]
        midi=n["midi"]
        p,q=j["phonemes"][3:5]
        a,b,end=p["startFrame"],q["startFrame"],q["endFrame"]
        j.update(notes=[n],pitchCurves=[],phonemes=[p,q],pcm=dict(j["pcm"],startFrame=a,frameCount=end-a))
        def render():
            reply=render_balanced(j,j["capabilities"],PROFILES[tag])
            return base64.b64decode(reply["audio"]),reply["checkpoints"][1]
        x,point=render()
        nominal=_si_period(j,q)
        n["midi"]+=2
        j["pitchCurves"]=[dict(targetNoteId=n["id"],interpolation="linear",points=[dict(frame=t,value=-200) for t in (b,end)])]
        assert _si_period(j,q)==nominal
        y,other=render()
        for raw in (x,y):
            samples=struct.unpack(f"<{len(raw)//2}h",raw)
            errors=[abs(pitch(samples,b-a+t,midi)) for t in range(4800,19201,2400)]
            print(tag,max(errors))
            assert max(errors)<1
        j.update(phonemes=[q],resume=point,pcm=dict(j["pcm"],startFrame=b,frameCount=end-b))
        z=base64.b64decode(render_balanced(j,j["capabilities"],PROFILES[tag])["audio"])
        print(tag,"same history",x[2*(b-a):]==z,"equal states",point==other,"same consonant",x[:2*(b-a)]==y[:2*(b-a)])
        assert x[2*(b-a):]==z


if __name__=="__main__":
    check(Path(sys.argv[1]))
