"""Isolate the final vowel's breath from a linked nasal or a different vowel."""
import json

from check_timed_nasal_pitch import OPTIONS, source
from check_curve_links import source as curve_source
from ostf_sdk import _singing as engine, validate_core_vocal_references
from refresh import PreviewSession


def fixture(phone, ticks):
    if phone == "ɑ":
        doc = json.loads(curve_source())
        opts = dict(timed_ipa=True, vowel_links=[("lead","lead.a","lead.1",120)])
        index = 2
    else:
        doc = json.loads(source(phone,6,-100,"linear"))
        opts = OPTIONS
        index = 4
    perf = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]
    perf["phonemeEvents"][index]["duration"] = ticks
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw,opts


def check():
    motion = {"lead":dict(rateHz=5.5,depthCents=25)}
    shape = {"lead":dict(attackDb=3,releaseDb=6)}
    breath = {"lead":dict(durationMs=180,amount=.9)}
    for phone in ("m","n","ɑ"):
        for ticks in (30,58,144):
            raw,opts = fixture(phone,ticks)
            plan = dict(engine._plan(raw,["lead"],**opts), independentAttacks=True,
                        previewVibrato=motion,previewDynamics=shape)
            wet_plan = dict(plan,previewBreath=breath)
            row = plan["events"][1 if phone=="ɑ" else 2]
            vowel,end = row["vowelFrame"],row["end"]
            length = (end-vowel)//3
            limit = end-length if length >= 480 else end
            first = vowel-4800
            for singer in ("warm","bright"):
                cast = {"lead":singer}
                dry = engine._render_frames(plan,cast,first,end-first+384)
                wet = engine._render_frames(wet_plan,cast,first,end-first+384)
                early = sum(a!=b for a,b in zip(dry[:limit-first],wet[:limit-first]))
                assert early == 0 and not any(wet[-385:])
                assert (dry != wet) == (length >= 480)
                assert engine._render_frames(wet_plan,cast,limit-127,384) == wet[limit-first-127:limit-first+257]
            print(phone,ticks,"vowel",vowel,end,"breath frames",end-limit,flush=True)

    # Move the release across the 20 ms threshold and undo, on one live session.
    session = PreviewSession()
    cast = {"lead":"warm"}
    initial = None
    for ticks in (58,57,58):
        raw,opts = fixture("n",ticks)
        wet,report = session.render(raw,cast,**opts,vibrato=motion,dynamics=shape,breath=breath)
        plan = dict(engine._plan(raw,["lead"],**opts),independentAttacks=True,
                    previewVibrato=motion,previewDynamics=shape,previewBreath=breath)
        assert wet == engine._render(plan,cast)
        assert report["timedIpa"][2]["vowelFrame"] == 54000
        if initial is None:
            initial = wet
        else:
            assert (initial == wet) == (ticks == 58)
    print("PASS 18 release comparisons, partial windows, duration edits and undo")


if __name__=="__main__":
    check()
