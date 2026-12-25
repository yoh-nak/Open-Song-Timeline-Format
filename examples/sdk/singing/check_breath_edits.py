"""Measure release-air continuity on overlapping samples after a timing edit."""
import math
import zlib
from unittest.mock import patch

from check_linked_breath import fixture
from ostf_sdk import _singing as engine
from refresh import PreviewSession


def correlation(a, b):
    return sum(x*y for x,y in zip(a,b,strict=True))/math.sqrt(sum(x*x for x in a)*sum(y*y for y in b))


def check():
    seed = engine._release_seed("lead",0)
    assert seed != engine._release_seed("lower",0)
    for i in range(120001):
        if i in (1,17,511,54000,120000):
            assert engine._release_seed("lead",i) == seed
        seed = (1664525*seed+1013904223) & 0xffffffff

    def residual(phone, ticks, singer, ms):
        raw, opts = fixture(phone,ticks)
        plan = dict(engine._plan(raw,["lead"],**opts),independentAttacks=True,
                    previewVibrato={"lead":dict(rateHz=5.5,depthCents=25)})
        row = plan["events"][2 if phone=="n" else 1]
        end = row["end"]
        length = min(24*ms,(end-row["vowelFrame"])//3)
        start = end-length
        # The same absolute interval for all three edits. Exclude filter
        # startup, low mix coefficients and the final amplitude fade.
        first = row["vowelFrame"]+144*25-840
        cast = {"lead":singer}
        dry = engine._render_frames(plan,cast,first,480)
        wet = dict(plan,previewBreath={"lead":dict(durationMs=ms,amount=.9)})
        with patch.object(engine,"_release_seed",return_value=zlib.crc32(b"lead",end)):
            old = engine._render_frames(wet,cast,first,480)
        new = engine._render_frames(wet,cast,first,480)
        assert engine._render_frames(wet,cast,first+47,257) == new[47:304]
        def isolate(pcm):
            # Remove the attenuated voiced component from the actual PCM.
            air = []
            for i,(x,y) in enumerate(zip(dry,pcm)):
                t = (first+i-start)/(length-1)
                mix = .9*t*t*(3-2*t)
                air.append((y-(1-mix)*x)/mix)
            return air
        return isolate(old),isolate(new)

    results = []
    for phone in ("ɑ","n"):
        for singer in ("warm","bright"):
            for ms in (40,180):
                base = residual(phone,144,singer,ms)
                for ticks in (143,145):
                    edit = residual(phone,ticks,singer,ms)
                    previous,current = [correlation(x,y) for x,y in zip(base,edit)]
                    assert abs(previous) < .5 and current > .999
                    results.append((previous,current))
    session = PreviewSession()
    cast = {"lead":"warm"}
    breath = {"lead":dict(durationMs=180,amount=.9)}
    original = None
    for ticks in (144,145,143,144):
        raw,opts = fixture("n",ticks)
        rendered,report = session.render(raw,cast,**opts,breath=breath)
        plan = dict(engine._plan(raw,["lead"],**opts),independentAttacks=True,previewBreath=breath)
        assert rendered == engine._render(plan,cast)
        assert not any(rendered[54000+ticks*25:78000])
        if original is None:
            original = rendered
        else:
            assert (rendered == original) == (ticks == 144)
    # Reassign the same track without changing score or breath parameters.
    for singer, expected in (("bright", 95100), ("bright", 0), ("warm", 95100)):
        cast = {"lead": singer}
        rendered, report = session.render(raw, cast, **opts, breath=breath)
        assert rendered == engine._render(plan, cast)
        assert (rendered == original) == (singer == "warm")
        assert not any(rendered[57600:78000])
        assert report["renderedFrames"] == expected
        assert report["windows"] == ([
            dict(startFrame=10500, frameCount=47100),
            dict(startFrame=78000, frameCount=48000),
        ] if expected else [])
    print("PASS partial edits, singer changes, silence and exact undo")
    for group in zip(*results):
        print("correlation",len(group),min(group),max(group),flush=True)


if __name__ == "__main__":
    check()
