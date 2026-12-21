"""Probe saved high descending ah requests with the /s/ release enabled."""
import base64
from pathlib import Path
import sys

from check_mixed_open_mid import continuous, level, previous, plan


def check(folder,profile):
    job,pcm,points=previous(folder,0)
    boundary=102000
    at=boundary-job["pcm"]["startFrame"]
    a,b=boundary-432,boundary+144
    part=plan(job,points,a,b)
    # Request-level probe only. The full CLI example negotiates lookahead.
    caps=dict(part["capabilities"],linkedSRelease=True)
    def excerpt(enabled):
        out=continuous.render(part,dict(caps,openSRelease=enabled),continuous.PROFILES[profile])
        pos=boundary-part["pcm"]["startFrame"]
        return base64.b64decode(out["audio"])[2*(pos-432):2*(pos+144)]
    x,y=excerpt(False),excerpt(True)
    assert x==pcm[2*(at-432):2*(at+144)]
    assert x[:288]==y[:288] and x[862:]==y[862:]
    before,after=[level(raw,288,144) for raw in (x,y)]
    onset=level(x,432,144)
    print(profile,before,after,onset,flush=True)
    if profile=="extended":
        assert before+4<after<onset
    else:
        assert x==y
    # The optional long-vowel path must not change the short-vowel rule.
    for duration in (19,22,35,49,50,75,100):
        left,right=bytearray(x),bytearray(x)
        continuous._support_before_s(left,432,48*duration,6000)
        continuous._support_before_s(right,432,48*duration,6000,open_vowel=True)
        assert left==right


if __name__=="__main__":
    root=Path(sys.argv[1])
    for profile in ("extended","compact-wide","compact"):
        check(root/profile if profile=="compact" else root/profile/"revised",profile)
