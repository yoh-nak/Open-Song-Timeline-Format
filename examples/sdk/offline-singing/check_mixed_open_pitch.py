"""Check the oscillator against the score after switching the lead singer."""
import base64
import math
from pathlib import Path
import sys

from check_mixed_open_mid import continuous, previous, plan


def trace(folder,profile):
    job,pcm,states=previous(folder,0)
    a,b=204000,252000
    part=plan(job,states,a,b)
    original=continuous.glottal_pulse
    hz={}
    def watch(*args,**kwargs):
        local=sys._getframe(1).f_locals
        hz[local["frame"]]=local["hz"]
        return original(*args,**kwargs)
    continuous.glottal_pulse=watch
    try:
        out=continuous.render(part,part["capabilities"],continuous.PROFILES[profile])
    finally:
        continuous.glottal_pulse=original
    skip=a-part["pcm"]["startFrame"]
    origin=job["pcm"]["startFrame"]
    assert (base64.b64decode(out["audio"])[2*skip:2*(skip+b-a)]
            ==pcm[2*(a-origin):2*(b-origin)])
    error=max(abs(1200*math.log2(hz[f]/880)-(400 if 216050<=f<228050 else 0))
              for f in range(a,b))
    print(profile,error,flush=True)
    assert error<1e-6


if __name__=="__main__":
    root=Path(sys.argv[1])
    for profile in ("extended","compact-wide","compact"):
        trace(root/profile if profile=="compact" else root/profile/"revised",profile)
