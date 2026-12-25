"""Check phrase gain across explicit /m/ and /n/ links on short boundary vowels."""
import math
import json
from refresh import PreviewSession
from ostf_sdk import validate_core_vocal_references

from check_legato import rms
from check_timed_nasal_pitch import source, OPTIONS
from ostf_sdk import _singing as engine


def probe(phone, ticks, attack, singer):
    raw = source(phone,ticks,0,"linear")
    plan = engine._plan(raw,["lead"],**OPTIONS)
    # Isolate the existing join. A 30 ms phrase-edge vowel puts the
    # consonant inside the ramp rather than its steady-state plateau.
    left,right = plan["events"][1:3]
    edge = right["start"]
    onset = right["vowelFrame"]-edge
    left["start"] = left["vowelFrame"] = edge-(720 if attack else 18000)
    right["end"] = edge+onset+(18000 if attack else 720)
    right["joinHalfFrames"] = min(right["joinHalfFrames"],(edge-left["start"])//3)
    plan.update(events=[left,right],independentAttacks=True)
    cast = {"lead":singer}
    dynamics = {"lead":dict(attackDb=12 if attack else 0,releaseDb=0 if attack else 12)}
    shaped = dict(plan,previewDynamics=dynamics)
    start,count = edge-192,onset+384
    dry = engine._render_frames(plan,cast,start,count)
    wet = engine._render_frames(shaped,cast,start,count)
    hold = math.ceil(onset*engine._SONORANTS[phone][3])
    core = slice(192,192+hold)
    loss = 20*math.log10(rms(dry[core])/rms(wet[core]))
    # Reconstruct the expected filter from quantized dry PCM. The warmup
    # precedes the join, away from both the attack and release fades.
    begin,end,rise,fall,up,down = engine._phrase_dynamics([left,right],dynamics)[1]
    state = 0.
    errors = []
    for i,sample in enumerate(dry):
        frame = start+i
        t = 1-(frame-begin)/rise if attack else 1-(end-frame)/fall
        t = min(1.,max(0.,t))
        db = (up if attack else down)*t*t*(3-2*t)
        state = sample + (state-sample)*.045*db
        if i >= 160:
            errors.append(abs(wet[i]-state*10**(-db/20)))
    assert engine._render_frames(shaped,cast,edge-1,onset+2)==wet[191:193+onset]
    assert max(errors) <= 1 and loss > 9
    return loss,max(errors)


def check_edits():
    doc = json.loads(source("n",6,-100,"step"))
    perf = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]
    perf["phonemeEvents"][4]["duration"] = 30
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    session = PreviewSession()
    cast = {"lead":"bright"}
    options = dict(OPTIONS, vibrato={"lead":dict(rateHz=5,depthCents=18)})
    dry = session.render(raw,cast,**options)[0]
    for release in (6,12,0):
        dynamics = {"lead":dict(attackDb=0,releaseDb=release)}
        wet,report = session.render(raw,cast,dynamics=dynamics,**options)
        plan = dict(engine._plan(raw,["lead"],**OPTIONS),independentAttacks=True,
                    previewVibrato=options["vibrato"],previewDynamics=dynamics)
        assert wet == engine._render(plan,cast)
        assert report["timedIpa"][2]["vowelFrame"] == 54000
        assert (wet == dry) == (release == 0)
        assert not any(wet[54750:78000])
        if release:
            assert rms(wet[53850:53910]) < rms(dry[53850:53910])*.65
    print("PASS linked nasal release, vibrato, rest, edits and undo")


def check():
    for phone in ("m","n"):
        for attack in (True,False):
            results = [probe(phone,ticks,attack,singer)
                       for ticks in (6,16,70) for singer in ("warm","bright")]
            print(phone,"attack" if attack else "release",
                  "dB", [round(a,3) for a,b in results],
                  "peak error",round(max(b for a,b in results),3),flush=True)


if __name__ == "__main__":
    check()
    check_edits()
