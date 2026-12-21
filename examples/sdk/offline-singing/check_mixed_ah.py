"""English /ɑ/ and mapped /a/ before the Spanish anticipatory /s/."""
import math
from pathlib import Path
import sys

from check_mixed_open_mid import previous, save, score, span, verify
from check_held_slide_level import measure


def compare(folder,profile,*,depth=400):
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
    if profile=="extended" and depth<0:
        assert x==y
    else:
        assert after<before
    hz=measure(folder/"revised",profile)
    error=max(abs(1200*math.log2(hz[f]/880)-(depth if 72050<=f<84050 else 0))
              for f in range(60000,102000))
    print(profile,"oscillator error (cents)",error,flush=True)
    assert error<1e-6


def build(root,*,fall=False):
    depth=-400 if fall else 400
    root.mkdir()
    (root/"mixed-step.ostf").write_bytes(score(depth,english=True))
    prior=None
    for profile in ("extended","compact-wide","compact"):
        folder=root/profile if profile!="compact" else root/"mapped"
        folder.mkdir()
        for name in ("base","revised"):
            save(folder,name,profile,fall or name=="revised",prior,english=True,
                 depth=depth,relative=fall and name=="revised")
            prior=folder/name
    save(root,"compact","compact",True,root/"compact-wide/revised",english=True,depth=depth,relative=fall)
    save(root,"fresh","compact",True,english=True,depth=depth,relative=fall)


def check(root,*,fall=False):
    depth=-400 if fall else 400
    for profile in ("extended","compact-wide","compact"):
        compare(root/profile if profile!="compact" else root/"mapped",profile,depth=depth)
    verify(root,english=True,depth=depth,profiles=("compact-wide","compact") if fall else None)


if __name__=="__main__":
    root=Path(sys.argv[1])
    fall=sys.argv[2:]==["--fall"]
    build(root,fall=fall)
    check(root,fall=fall)
