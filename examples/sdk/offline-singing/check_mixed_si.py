"""Measure /s/ to /i/ in a mixed five-language phrase."""
from pathlib import Path
import sys

from check_mixed_open_mid import previous, score, save, verify, level

FLAGS=["--s-release","--s-onset-level","--s-rise-control","--s-i-entry"]


def rise(raw,start):
    levels=[level(raw,start+i,192) for i in range(0,960,24)]
    return max(b-a for a,b in zip(levels,levels[8:]))


def compare(folder):
    old,x,states=previous(folder/"base",0)
    job,y,revised=previous(folder/"revised",0)
    hiss,vowel=job["phonemes"][3:5]
    assert hiss["symbol"]=="s" and vowel["symbol"]=="i"
    assert hiss["endFrame"]==vowel["startFrame"]==108000
    at=vowel["startFrame"]-job["pcm"]["startFrame"]
    assert old["capabilities"]["timing"]==job["capabilities"]["timing"]
    assert old["notes"]==job["notes"] and old["pitchCurves"]==job["pitchCurves"]
    assert states==revised
    assert x[:2*(at+48)]==y[:2*(at+48)]
    assert x[2*(at+864):]==y[2*(at+864):]
    before,after=rise(x,at),rise(y,at)
    print(folder.name,before,after,flush=True)
    assert after<before-.8
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]


def build(root):
    root.mkdir()
    (root/"mixed-step.ostf").write_bytes(score())
    prior=None
    for profile in ("extended","compact-wide","compact"):
        folder=root/profile if profile!="compact" else root/"mapped"
        folder.mkdir()
        for name in ("base","revised"):
            flags=FLAGS+(["--s-i-rise"] if name=="revised" else [])
            save(folder,name,profile,True,prior,release=True,extra=flags)
            prior=folder/name
        compare(folder)
    flags=FLAGS+["--s-i-rise"]
    save(root,"compact","compact",True,root/"compact-wide/revised",release=True,extra=flags)
    save(root,"fresh","compact",True,release=True,extra=flags)
    verify(root,release=True,entry=True)


if __name__=="__main__":
    build(Path(sys.argv[1]))
