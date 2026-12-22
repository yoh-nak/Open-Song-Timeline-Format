"""A lighter explicit syllable boundary for native /i/ to /y/."""
from pathlib import Path
import sys

from check_mixed_open_mid import previous, score, save, level, verify
from check_mixed_si import FLAGS

EVENT="a.lead.3"
NATIVE=["--reattack="+EVENT,"--reentry-slide","--reattack-support","--wide-reentry-slide",
        "--slide-landing","--close-reattack","--brief-reattack","--reattack-core"]


def build(root):
    root.mkdir()
    (root/"mixed-step.ostf").write_bytes(score())
    prior=None
    for profile in ("extended","compact-wide"):
        folder=root/profile
        folder.mkdir()
        for name in ("base","revised"):
            flags=FLAGS+["--s-i-rise"]+NATIVE
            if name=="revised":
                flags+=["--light-reattack="+EVENT]
            save(folder,name,profile,True,prior,release=True,extra=flags)
            prior=folder/name
            print(profile,name,flush=True)
    for name in ("compact","fresh"):
        save(root,name,"compact",True,prior if name=="compact" else None,
             release=True,extra=FLAGS+["--s-i-rise"])


def check(root):
    for profile in ("extended","compact-wide"):
        folder=root/profile
        j,x,states=previous(folder/"base",0)
        k,y,revised=previous(folder/"revised",0)
        assert k["capabilities"]["lightReattackEvents"]==[EVENT]
        assert j["capabilities"]["engineId"]!=k["capabilities"]["engineId"]
        assert j["capabilities"]["timing"]==k["capabilities"]["timing"]
        assert states==revised
        assert [p["symbol"] for p in k["phonemes"][4:6]]==["i","y"]
        assert k["phonemes"][5]["id"]==EVENT
        at=k["phonemes"][5]["startFrame"]-k["pcm"]["startFrame"]
        # Vowel-level processing rebalances the full 30 ms overlap.
        assert x[:2*(at-1440)]==y[:2*(at-1440)]
        assert x[2*(at+1536):]==y[2*(at+1536):]
        ref=(level(y,at-1920,192)+level(y,at+1920,192))/2
        deep,light=[ref-level(raw,at,192) for raw in (x,y)]
        print(profile,"dip (dB)",deep,light,flush=True)
        assert 3<light<6 and 3<deep-light<6
    job,_,_=previous(root/"compact",0)
    assert [p["symbol"] for p in job["phonemes"][4:6]]==["i","i"]
    assert "lightReattackEvents" not in job["capabilities"]
    verify(root,reattack=True)


if __name__=="__main__":
    root=Path(sys.argv[1])
    build(root)
    check(root)
