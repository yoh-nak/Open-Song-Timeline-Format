"""Check closely spaced step points and legacy linear curves."""
import base64
from pathlib import Path
import sys

from check_rest_m_opening import continuous, previous, plan


def check(folder,label):
    job,_,_=previous(folder/"revised",0)
    curve,=job["pitchCurves"]
    note=job["notes"][-1]
    start=note["startFrame"]
    profile=continuous.PROFILES[label]
    # Repeated switches within the 100 ms envelope, including the release.
    offsets=[0,97,103,118,122,161,248,280,288]
    cents=[0,400,-200,250,0,-400,200,0,0]
    points=[dict(frame=start+50*t,value=c) for t,c in zip(offsets,cents)]
    caps=job["capabilities"]
    for mode in ("linear","step"):
        full=dict(job,pitchCurves=[dict(curve,interpolation=mode,points=points)])
        reference=continuous.render(full,dict(caps,midVowelStep=False),profile)
        result=continuous.render(full,caps,profile)
        assert reference["checkpoints"]==result["checkpoints"]
        if mode=="linear":
            assert reference["audio"]==result["audio"]
            continue
        assert reference["audio"]!=result["audio"]
        origin=job["pcm"]["startFrame"]
        raw=base64.b64decode(result["audio"])
        for first,last in ((97,103),(118,161),(248,288)):
            a=start+50*first-1
            b=min(note["endFrame"],start+50*last+1)
            part=plan(full,result["checkpoints"],a,b)
            rendered=continuous.render(part,caps,profile)
            skip=a-part["pcm"]["startFrame"]
            assert (base64.b64decode(rendered["audio"])[2*skip:2*(skip+b-a)]
                    ==raw[2*(a-origin):2*(b-origin)])
    print(folder.parent.name,label,"linear unchanged, 3 step excerpts exact",flush=True)


if __name__=="__main__":
    for vowel in "eo":
        for label in ("compact","extended"):
            check(Path(sys.argv[1])/vowel/label,label)
