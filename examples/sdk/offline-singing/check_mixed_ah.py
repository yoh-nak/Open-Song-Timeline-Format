"""English /ɑ/ and mapped /a/ before the Spanish anticipatory /s/."""
import math
from pathlib import Path
import sys

from check_mixed_open_mid import previous, save, score, span, verify
from check_held_slide_level import measure


def compare(folder,profile):
    original,x,states=previous(folder/"base",0)
    job,y,revised=previous(folder/"revised",0)
    vowel,fricative=job["phonemes"][2:4]
    assert vowel["symbol"]==("a" if profile=="compact" else "ɑ")
    assert fricative["symbol"]=="s"
    assert vowel["endFrame"]==fricative["startFrame"]==102000
    assert job["notes"][1]["endFrame"]==108000
    origin=job["pcm"]["startFrame"]
    at=vowel["startFrame"]-origin
    end=vowel["endFrame"]-origin
    assert states==revised and original["phonemes"]==job["phonemes"]
    assert x[:2*at]==y[:2*at] and x[2*end:]==y[2*end:]
    before,after=span(x,at),span(y,at)
    print(profile,before,after,flush=True)
    assert after<before
    hz=measure(folder/"revised",profile)
    error=max(abs(1200*math.log2(hz[f]/880)-(400 if 72050<=f<84050 else 0))
              for f in range(60000,102000))
    print(profile,"oscillator error (cents)",error,flush=True)
    assert error<1e-6


def build(root):
    root.mkdir()
    (root/"mixed-step.ostf").write_bytes(score(english=True))
    prior=None
    for profile in ("extended","compact-wide","compact"):
        folder=root/profile if profile!="compact" else root/"mapped"
        folder.mkdir()
        for name in ("base","revised"):
            save(folder,name,profile,name=="revised",prior,english=True)
            prior=folder/name
    save(root,"compact","compact",True,root/"compact-wide/revised",english=True)
    save(root,"fresh","compact",True,english=True)


def check(root):
    for profile in ("extended","compact-wide","compact"):
        compare(root/profile if profile!="compact" else root/"mapped",profile)
    verify(root,english=True)


if __name__=="__main__":
    root=Path(sys.argv[1])
    build(root)
    check(root)
