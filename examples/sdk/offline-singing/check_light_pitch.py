"""Check the pitch trajectory and event scope of a light reattack."""
import base64
from pathlib import Path
import subprocess
import sys

from check_light_reattack import EVENT, previous
from check_mixed_open_mid import continuous,plan


def trace(folder,profile):
    job,pcm,states=previous(folder,0)
    a,b=154560,157536
    part=plan(job,states,a,b)
    pulse=continuous.glottal_pulse
    hz={}
    def watch(*args,**kwargs):
        local=sys._getframe(1).f_locals
        if a<=local["frame"]<b:
            hz[local["frame"]]=local["hz"]
        return pulse(*args,**kwargs)
    continuous.glottal_pulse=watch
    try:
        out=continuous.render(part,job["capabilities"],continuous.PROFILES[profile])
    finally:
        continuous.glottal_pulse=pulse
    skip=a-part["pcm"]["startFrame"]
    pos=a-job["pcm"]["startFrame"]
    assert base64.b64decode(out["audio"])[2*skip:2*(skip+b-a)]==pcm[2*pos:2*(pos+b-a)]
    assert len(hz)==b-a
    return hz


def check(root):
    proc=subprocess.run([sys.executable,continuous.__file__,"--light-reattack="+EVENT],
                        input=b"",capture_output=True)
    assert proc.returncode and b"requires the same EVENT_ID" in proc.stderr
    for profile in ("extended","compact-wide"):
        folder=root/profile
        base=trace(folder/"base",profile)
        assert base==trace(folder/"revised",profile)
        print(profile,len(base),"oscillator frames unchanged",flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]))
