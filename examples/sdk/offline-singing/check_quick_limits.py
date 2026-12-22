"""Check both limits of the light close-vowel extension at frame resolution."""
import base64
from copy import deepcopy
from pathlib import Path
import sys

from check_quick_light import previous, continuous, suffix


def check(folder,label):
    old=previous(folder/"base",0)[0]["capabilities"]
    job,_,states=previous(folder/"revised",0)
    current=job["capabilities"]
    profile=continuous.PROFILES[label]
    for width in (1919,1920,2399,2400,3000):
        part=deepcopy(suffix(job,states[4],4))
        for seq in (part["notes"][-2:],part["phonemes"][-2:]):
            seq[0]["endFrame"]=seq[1]["startFrame"]=111600+width
        def render(caps):
            return continuous.render(part,caps,profile)
        a,b=render(old),render(current)
        assert (a["audio"]!=b["audio"])==(1920<=width<2400)
        if not 1920<=width<2400:
            assert a["checkpoints"]==b["checkpoints"]
            continue
        assert render(dict(current,lightReattackEvents=[]))["audio"]==render(
            dict(old,lightReattackEvents=[]))["audio"]
        for i in (1,2):
            resume=suffix(part,b["checkpoints"][i],i)
            result=continuous.render(resume,current,profile)
            offset=resume["pcm"]["startFrame"]-part["pcm"]["startFrame"]
            assert base64.b64decode(result["audio"])==base64.b64decode(b["audio"])[2*offset:]
            try:
                continuous.render(resume,old,profile)
            except ValueError as exc:
                assert "invalid reattack duration" in str(exc)
            else:
                raise AssertionError("v1 accepted sub-50 ms reattack state")
    print(label,"frame limits and v1 rejection verified",flush=True)


if __name__=="__main__":
    for label in ("extended","compact"):
        check(Path(sys.argv[1])/label,label)
