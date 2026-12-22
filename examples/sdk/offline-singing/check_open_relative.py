"""Probe the English vowel with saved checkpoints from check_mixed_open_mid.py."""
import base64
from pathlib import Path
import sys

from check_mixed_open_mid import previous, continuous, plan, span


def sweep(folder,profile):
    job,_,states=previous(folder,0)
    part=plan(job,states,60000,102000)
    # Isolate the 875 ms vowel for the renderer-only comparison.
    part=dict(part,phonemes=part["phonemes"][:1],pcm=dict(part["pcm"],frameCount=42000))
    assert part["pcm"]["startFrame"]==60000 and part["phonemes"][0]["endFrame"]==102000
    notes=job["notes"].copy()
    notes[1]=dict(notes[1],midi=81)
    for mode in ("step","linear"):
        for depth in (400,-400,200,-200):
            points=[dict(frame=60000+t,value=c)
                    for t,c in ((0,0),(12050,depth),(24050,0),(48000,0))]
            curve=dict(job["pitchCurves"][-1],id="bend",targetNoteId=notes[1]["id"],
                       interpolation=mode,points=points)
            probe=dict(part,notes=notes,pitchCurves=[job["pitchCurves"][0],curve])
            levels=[]
            for enabled,relative in ((False,False),(True,False),(True,True)):
                caps=dict(probe["capabilities"],openVowelBalance=enabled,openRelative=relative)
                out=continuous.render(probe,caps,continuous.PROFILES[profile])
                raw=base64.b64decode(out["audio"])
                levels.append(span(raw,60000-part["pcm"]["startFrame"]))
            print(profile,mode,depth,*levels,flush=True)
            assert levels[2]<=levels[0]+1e-9


if __name__=="__main__":
    root=Path(sys.argv[1])
    for profile in ("extended","compact-wide","compact"):
        folder=root/profile
        sweep(folder if profile=="compact" else folder/"revised",profile)
