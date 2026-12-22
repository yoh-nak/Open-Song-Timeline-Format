"""Select either edge independently, then vary the duration of all three vowels."""
from pathlib import Path
import base64
import sys

from check_light_chain import previous, suffix, continuous


def check(folder,label):
    job,_,states=previous(folder/"revised",0)
    part=suffix(job,states[4],4)
    def render(request,ids,on):
        caps=dict(job["capabilities"],briefLight=on,
                  lightReattackEvents=["a.lead."+str(i) for i in ids])
        out=continuous.render(request,caps,continuous.PROFILES[label])
        return base64.b64decode(out["audio"]),out["checkpoints"]
    def toggled(request,ids):
        x,a=render(request,ids,False)
        y,b=render(request,ids,True)
        assert a==b
        return x,y
    def pitch(enabled):
        pulse=continuous.glottal_pulse
        hz=[]
        def watch(*args,**kwargs):
            local=sys._getframe(1).f_locals
            if 108000<=local["frame"]<118800:
                hz.append(local["hz"])
            return pulse(*args,**kwargs)
        continuous.glottal_pulse=watch
        try:
            render(part,[3,4],enabled)
        finally:
            continuous.glottal_pulse=pulse
        assert len(hz)==10800
        return hz
    assert pitch(False)==pitch(True)
    for ids in ([],[3],[4],[3,4]):
        x,y=toggled(part,ids)
        for i,at in ((3,3600),(4,6600)):
            assert (x[2*(at-120):2*(at+120)]!=y[2*(at-120):2*(at+120)])==(i in ids)
    for duration in (2400,2880,3600,4320,4799,4800,6000):
        notes=[dict(n) for n in part["notes"]]
        phones=[dict(p) for p in part["phonemes"]]
        for i,p in enumerate(phones):
            a=108000+i*duration
            p.update(startFrame=a,endFrame=a+duration)
            notes[i+2].update(startFrame=a,endFrame=a+duration)
        request=dict(part,notes=notes,phonemes=phones)
        x,y=toggled(request,[3,4])
        if duration>=4800:
            assert x==y
        elif duration<=4320:
            assert x!=y
        if duration==4799:
            assert max(abs(a-b) for a,b in zip(memoryview(x).cast("h"),memoryview(y).cast("h")))<=1
        for i in (1,2,3):
            center=2*(i*duration-duration//2)
            assert x[center-96:center+96]==y[center-96:center+96]
        print(label,duration,flush=True)


if __name__=="__main__":
    for label in ("extended","compact"):
        check(Path(sys.argv[1])/label,label)
