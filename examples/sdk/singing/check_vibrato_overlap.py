"""Check overlapping vibrato ramps and a shared phase across timed /m/ and /n/."""
import math
from unittest.mock import patch

from check_timed_nasal_pitch import OPTIONS, source, estimate
from ostf_sdk import _singing as engine


def old_envelope(elapsed, remaining):
    t = min(1.,elapsed/4320,remaining/2640)
    return t*(t*(3-2*t))


def slope_gap(envelope, frames, step=1):
    # At 325 ms the old rise/fall intersection lies exactly at sample 2160.
    at = frames*18//29
    a,b,c = [60*envelope(t,frames-t) for t in (at-step,at,at+step)]
    return abs((c-b)-(b-a))*24/step  # cents per millisecond


def check():
    for span in (3480,5220,6960,12000):
        old = slope_gap(old_envelope,span)
        new = slope_gap(engine._vibrato_envelope,span)
        print("ramp frames",span,"slope gap",round(old,5),round(new,5))
        if span < 6960:
            # A smooth slope converges as the measurement step shrinks.
            assert new < old/100
            assert slope_gap(engine._vibrato_envelope,span,.5) < .51*new
            assert slope_gap(old_envelope,span,.5) > .99*old
        else:
            for t in range(span+1):
                assert engine._vibrato_envelope(t,span-t) == old_envelope(t,span-t)
    errors = []
    for phone in ("m","n"):
        raw = source(phone,6,0,"linear")
        base = engine._plan(raw,["lead"],**OPTIONS)
        left,right = base["events"][1:3]
        edge = right["start"]
        # Isolate a short alignment from the existing timed IPA test. Place
        # the old ramp intersection exactly on the consonant boundary.
        left["start"] = left["vowelFrame"] = edge-6480
        right["end"] = edge+1321
        base.update(events=[left,right],independentAttacks=True)
        for rate in (4,8):
            plan = dict(base,previewVibrato={"lead":dict(rateHz=rate,depthCents=60)})
            for singer in ("warm","bright"):
                cast = {"lead":singer}
                first = edge-1300
                wet = engine._render_frames(plan,cast,first,2500)
                with patch.object(engine,"_vibrato_envelope",old_envelope):
                    old = engine._render_frames(plan,cast,first,2500)
                assert wet != old
                for offset in (-145,-1,60,150):
                    assert engine._render_frames(plan,cast,edge+offset,353) == wet[1300+offset:1653+offset]
                # Estimate from steady vowel PCM on each side of the join.
                for offset in (-850,430):
                    elapsed = 2160+offset
                    u,v = elapsed/4320,(1320-offset)/2640
                    predicted = 60*u*u*(3-2*u)*v*v*(3-2*v)*math.sin(math.tau*rate*elapsed/24000)
                    measured = estimate(wet,1300+offset)+(100 if offset<0 else 0)
                    errors.append(abs(measured-predicted))
                print(phone,rate,singer,"pitch errors",*[round(e,3) for e in errors[-2:]],flush=True)
    assert len(errors) == 16 and max(errors) < 1
    print("peak cents",max(errors))


if __name__ == "__main__":
    check()
