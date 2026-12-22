"""Keep the English vowel audible until the Spanish /s/ in mixed.ostf."""
from pathlib import Path
import struct
import sys

from check_mixed_open_mid import previous, save, score, level, verify


def compare(folder):
    old,x,states=previous(folder/"base",0)
    job,y,revised=previous(folder/"revised",0)
    vowel,hiss=job["phonemes"][2:4]
    assert vowel["symbol"] in ("ɑ","a") and hiss["symbol"]=="s"
    assert vowel["endFrame"]==hiss["startFrame"]==102000
    assert hiss["endFrame"]==108000
    assert old["capabilities"]["timing"]==job["capabilities"]["timing"]
    assert old["notes"]==job["notes"] and old["pitchCurves"]==job["pitchCurves"]
    assert states==revised
    at=102000-job["pcm"]["startFrame"]
    assert x[:2*(at-288)]==y[:2*(at-288)] and x[2*(at-1):]==y[2*(at-1):]
    def peak(pcm):
        return max(map(abs,struct.unpack_from("<432h",pcm,2*(at-432))))
    assert peak(y)<=peak(x)
    before,after=[level(raw,at-144,144) for raw in (x,y)]
    onset=level(x,at,144)
    print(folder.name,before,after,onset,flush=True)
    assert before+1<after<=onset
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]


def build(root):
    root.mkdir()
    (root/"mixed-step.ostf").write_bytes(score())
    prior=None
    for profile in ("extended","compact-wide","compact"):
        folder=root/profile if profile!="compact" else root/"mapped"
        folder.mkdir()
        for name in ("base","revised"):
            save(folder,name,profile,True,prior,release=name=="revised")
            prior=folder/name
        compare(folder)
    save(root,"compact","compact",True,root/"compact-wide/revised",release=True)
    save(root,"fresh","compact",True,release=True)
    verify(root,release=True)


if __name__=="__main__":
    build(Path(sys.argv[1]))
