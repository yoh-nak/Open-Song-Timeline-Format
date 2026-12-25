"""Check voiced closure levels on the timed mixed.ostf fixture across singer changes."""
import math
from unittest.mock import patch

from check_legato import rms
from check_timed_nasal_pitch import OPTIONS, source
from ostf_sdk import _singing as engine
from refresh import PreviewSession


def measure(plan, cast, *, compare_previous=False):
    row = plan["events"][2]
    edge = row["vowelFrame"]
    onset = edge-row["start"]
    pre = row["joinHalfFrames"]
    first = row["start"]-pre-1
    count = edge-first+480
    adjust = engine._brief_nasal_level
    def baseline(length, level, *args):
        if not compare_previous:
            return level
        return max(level, adjust(length, level, *args))

    with patch.object(engine, "_brief_nasal_level", baseline):
        old = engine._render_frames(plan,cast,first,count)
    new = engine._render_frames(plan,cast,first,count)
    assert new[:2] == old[:2] and new[-480:] == old[-480:]
    assert max(map(abs,new)) < 30000
    if onset >= 576 or not plan.get("previewVowelLevel"):
        assert new == old
    else:
        assert engine._render_frames(plan,cast,row["start"]-2,onset+4) == new[pre-1:-478]
    # Compare only the fully closed part against the next 20 ms of vowel.
    duration = math.ceil(onset*engine._SONORANTS[row["phones"][0]][3])
    a,b = (pcm[pre+1:pre+1+duration] for pcm in (old,new))
    reference = rms(new[-480:])
    correlation = sum(x*y for x,y in zip(a,b))/(duration*rms(a)*rms(b))
    assert correlation > .99999
    levels = [20*math.log10(rms(x)/reference) for x in (a,b)]
    assert -1.002 <= levels[1]-levels[0] <= (.002 if compare_previous else 1.502)
    return levels


def check():
    session = PreviewSession()
    for phone in ("m","n"):
        for ticks in (6,8,16,24):
            raw = source(phone,ticks,0,"linear")
            plan = dict(engine._plan(raw,["lead"],**OPTIONS),independentAttacks=True)
            levels = []
            for singer in ("warm","bright"):
                cast = {"lead":singer}
                levels.append(measure(plan,cast))
                if ticks == 6:
                    measure(dict(plan,previewVowelLevel={}),cast)
                    pcm,report = session.render(raw,cast,**OPTIONS)
                    assert report["timedIpa"][2]["vowelFrame"] == 54000
                    assert pcm == engine._render(plan,cast)
            before,after = [abs(a-b) for a,b in zip(*levels)]
            print(phone,ticks,[[round(x,3) for x in pair] for pair in levels],
                  "spread dB",round(before,3),round(after,3),flush=True)
            if ticks < 24:
                assert after < before


if __name__ == "__main__":
    check()
