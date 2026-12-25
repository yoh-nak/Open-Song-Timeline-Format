"""Inspect the contribution of release air near the 60 ms vowel threshold."""
from unittest.mock import patch

from check_legato import rms
from check_linked_breath import fixture
from ostf_sdk import _singing as engine


def check():
    for phone in ("m","ɑ"):
        raw,options = fixture(phone,144)
        plan = dict(engine._plan(raw,["lead"],**options), independentAttacks=True,
                    previewDynamics={"lead":dict(attackDb=3,releaseDb=6)},
                    previewVibrato={"lead":dict(rateHz=5.5,depthCents=25)})
        row = plan["events"][2 if phone=="m" else 1]
        vowel = row["vowelFrame"]
        for singer in ("warm","bright"):
            cast = {"lead":singer}
            for request in (20,180):
                wet = dict(plan,previewBreath={"lead":dict(durationMs=request,amount=.9)})
                def render(p):
                    return engine._render_frames(p,cast,vowel-120,row["end"]-vowel+240)
                levels = []
                for size in (1439,1440,1441,1450,1560,1680,1800,1920):
                    row["end"] = vowel+size
                    dry = render(plan)
                    current = render(wet)
                    with patch.object(engine,"_release_strength",return_value=1.):
                        previous = render(wet)
                    count = min(request*24,size//3)
                    def residual(samples):
                        return rms([x-y for x,y in zip(samples,dry)][-120-count:-120])
                    a,b = residual(previous),residual(current)
                    assert current[:-120-count] == dry[:-120-count]
                    assert not any(current[-121:])
                    if size < 1440:
                        assert a == b == 0
                    if size == 1440:
                        assert a > 100 and b == 0
                    if size == 1441:
                        assert b < 1
                    if size == 1920:
                        assert current == previous
                    if size >= 1450:
                        levels.append(b/a)
                    if size == 1680:
                        assert engine._render_frames(wet,cast,row["end"]-401,512) == current[-521:-9]
                print(phone,singer,request,[round(x,4) for x in levels],flush=True)
                assert all(abs(x-y)<.01 for x,y in zip(levels,(.00128,.15625,.5,.84375,1.),strict=True))


if __name__ == "__main__":
    check()
