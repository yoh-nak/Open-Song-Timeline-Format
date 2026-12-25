"""Short releases at unchanged note gates, including a split sustain and timed IPA."""
import json
from pathlib import Path
import sys
from unittest.mock import patch

from check_air import write_audio
from check_short_cv import probe, phrase, rms
from check_timed_ipa import source as timed_source
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render, _render_frames, _tail_fade_frames
from preview import midi
from refresh import PreviewSession


def blue(last=48):
    doc = json.loads(phrase())
    doc["song"]["title"] = "青い空の下"
    lyrics = doc["lyrics"]
    lyrics["phrases"][0].update(text="青い空の下",pronunciation="あおいそらのした")
    notes = doc["tracks"][0]["clips"][0]["notes"]
    for i,(u,n,kana,length) in enumerate(zip(lyrics["units"],notes,"あおいそらのした",
            [144,48,60,96,40,144,48,last], strict=True)):
        u.update(text=kana,pronunciation=kana)
        n.update(start=i*168,duration=length)
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def control(plan,cast):
    with patch("ostf_sdk._singing._tail_fade_frames",return_value=288):
        return _render(plan,cast)


def check(directory=None):
    raw = blue()
    p = dict(_plan(raw,["lead"]),independentAttacks=True)
    assert not any(e["warning"] for e in p["events"])
    # Keep the lead-in long and the authored vowel exactly 600 frames.
    doc = json.loads(timed_source())
    perf = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]
    perf["phonemeEvents"][1]["duration"] = 32
    timed_raw = json.dumps(doc).encode()
    validate_core_vocal_references(timed_raw,len(timed_raw))
    timed = _plan(timed_raw,["lead"],timed_ipa=True)
    event, = timed["events"]
    assert event["end"] - event["vowelFrame"] == 600
    assert _tail_fade_frames([event],0,{}) == 150
    # One long vowel with an explicitly linked 25 ms final subdivision.
    hold = dict(p["events"][0],end=3000,endTick=192)
    segment = dict(hold,end=2400,endTick=152)
    final = dict(hold,start=2400,beginTick=152,joinPrevious=True)
    controls = dict(frames=3600,independentAttacks=True,
                    previewBreath={"lead":dict(durationMs=20,amount=.5)},
                    previewDynamics={"lead":dict(attackDb=3,releaseDb=4)})
    for voice in ("warm","bright"):
        cast = {"lead":voice}
        # Test the last discrete step into silence at low, middle and high F0.
        endings = []
        for pitch in (36,60,84):
            for vowel in "aiueoɯɑəyɛ":
                short = probe(None,600,pitch)
                short["events"][0]["phones"] = [vowel]
                samples = _render(short,cast)
                assert samples[-1] == 0
                endings.append(abs(samples[-2]))
        assert max(endings) <= 4
        print(voice,"largest final step",max(endings))
        for n in (600,750,960,1152,1680):
            plan = probe("t",n,48)
            before = control(plan,cast)
            after = _render(plan,cast)
            print(voice,n,round(rms(before[-288:])),round(rms(after[-288:])))
            assert before[:-288] == after[:-288]
            assert after[-1] == 0 and abs(after[-2]) <= 4
            if n<1152:
                assert rms(after[-288:]) > rms(before[-288:])
            else:
                assert after == before
        assert _render(dict(controls,events=[hold]),cast) == _render(dict(controls,events=[segment,final]),cast)
        changed = dict(final,pitch=hold["pitch"]+2)
        linked = dict(controls,events=[segment,changed])
        new = _render(linked,cast)
        assert new[:2712] == control(linked,cast)[:2712]
        assert new[2712:3000] != control(linked,cast)[2712:3000]
        assert not any(new[3000:])
        lead = _render(timed,cast)
        assert lead[:event["end"]-288] == control(timed,cast)[:event["end"]-288]
        assert not any(lead[event["end"]:])
        assert _render_frames(timed,cast,event["end"]-210,500)==lead[event["end"]-210:event["end"]+290]
        pcm, old = _render(p,cast), control(p,cast)
        for i,e in enumerate(p["events"]):
            start,end = e["start"],e["end"]
            limit = p["events"][i+1]["start"] if i<7 else p["frames"]
            assert pcm[start:end-288] == old[start:end-288]
            assert not any(pcm[end-1:limit])
            assert _render_frames(p,cast,end-265,355)==pcm[end-265:end+90]
        if directory:
            directory.mkdir(parents=True,exist_ok=True)
            (directory/"blue.ostf").write_bytes(raw)
            (directory/"notes.mid").write_bytes(midi(json.loads(raw),p,["lead"]))
            write_audio(directory/(voice+".wav"),pcm[:21000])
            write_audio(directory/(voice+"-before.wav"),old[:21000])
    host = PreviewSession()
    host.render(raw,cast)
    edited = blue(40)
    result, report = host.render(edited,cast)
    assert report["windows"] == [dict(startFrame=18375,frameCount=750)]
    assert result == _render(dict(_plan(edited,["lead"]),independentAttacks=True),cast)
    print("PASS 5 gates, split sustain, pitched link, timed vowel, rests, windows and shortened note")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
