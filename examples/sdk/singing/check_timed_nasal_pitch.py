"""Timed IPA nasal onset regression using the existing mixed.ostf note gates."""
import json
import math
from unittest.mock import patch

from check_early_release import SOURCE
from ostf_sdk import _singing as engine, validate_core_vocal_references
from refresh import PreviewSession

OPTIONS = dict(timed_ipa=True, nasal_links=[("lead","lead.1","lead.2")],
               vowel_level={"lead":1})


def source(phone, ticks, cents, mode):
    doc = json.loads(SOURCE)
    perf = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]
    events = perf["phonemeEvents"]
    events[2]["duration"] = 960-ticks
    events[3].update(symbol=phone, start=1920-ticks, duration=ticks)
    perf["pitchCurves"].append(dict(id="curve.test", targetNoteId="lead.2", unit="cents",
        interpolation=mode, points=[dict(at=1920,value=cents),dict(at=2400,value=cents),
                                    dict(at=2880,value=0)]))
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def estimate(data, center):
    # Period around the third note of the existing lead track.
    x = data[center-192:center+192]
    def error(lag):
        return sum((a-b)**2 for a,b in zip(x,x[lag:]))/(len(x)-lag)
    k = min(range(39,54), key=error)
    a,b,c = [error(i) for i in (k-1,k,k+1)]
    hz = 24000/(k+.5*(a-c)/(a-2*b+c))
    return 1200*math.log2(hz/440)-300


def check():
    errors = []
    for phone,mode,cents in (("m","linear",100),("n","step",-100)):
        for ticks in (8,70,144):
            raw = source(phone,ticks,cents,mode)
            plan = dict(engine._plan(raw,["lead"],**OPTIONS), independentAttacks=True)
            row = plan["events"][2]
            edge = row["vowelFrame"]
            assert row["phones"] == [phone,"i"]
            assert edge == 54000 and edge-row["start"] == ticks*25
            width = min(ticks*25,576)
            assert engine._nasal_pitch_entry(row,ticks*25) == (width,cents)
            for singer in ("warm","bright"):
                cast = {"lead":singer}
                first = edge-900
                with patch.object(engine,"_nasal_pitch_entry",return_value=(0,0.)):
                    old = engine._render_frames(plan,cast,first,1800)
                new = engine._render_frames(plan,cast,first,1800)
                assert old[:901-width] == new[:901-width]
                assert old[901-width:900] != new[901-width:900]
                assert new[680:1120] == engine._render_frames(plan,cast,edge-220,440)
                errors.append(abs(estimate(new,1450)-cents))
                # The 16 ms estimator window ends before the first vowel sample.
                before, after = estimate(old,708), estimate(new,708)
                print(phone,ticks,singer,"vowel cents",round(estimate(new,1450),3),
                      "last 16ms",round(before,2),round(after,2))
                assert abs(after-cents) < abs(before-cents)
    print("max error",max(errors))
    assert max(errors) < 1
    session = PreviewSession()
    for cents,singer in [(0,"warm"),(100,"warm"),(100,"bright"),(-100,"bright")]:
        raw = source("n",70,cents,"linear")
        cast = {"lead":singer}
        pcm,report = session.render(raw,cast,**OPTIONS)
        assert report["timedIpa"][2]["vowelFrame"] == 54000
        plan = dict(engine._plan(raw,["lead"],**OPTIONS),independentAttacks=True)
        assert pcm == engine._render(plan,cast)
    plain = engine._plan(raw,["lead"],timed_ipa=True)
    assert engine._nasal_pitch_entry(plain["events"][2],1750) == (0,0.)
    print("PASS pitch edits, singer change and non-linked control")


if __name__ == "__main__":
    check()
