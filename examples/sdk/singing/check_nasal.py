"""Check the standalone mora, adjacent vowel joins, gaps and cache boundaries."""
import json
from pathlib import Path
import sys

from check_air import write_audio
from check_legato import rms, pitch
from check_stops import lyric_phrase
from check_voiced import expressive
from preview import midi
from refresh import PreviewSession
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _phones, _plan, _render, _render_frames


def sky(explicit=False, gap=False, following="い"):
    doc = json.loads(lyric_phrase())
    doc["song"]["title"] = "金色の空に"
    lyrics = doc["lyrics"]
    reading = "きん" + following + "ろのそらに"
    lyrics["phrases"][0].update(text=reading, pronunciation=reading)
    for unit,kana in zip(lyrics["units"],reading):
        unit.update(text=kana,pronunciation=kana)
        unit.pop("phonetics")
    if explicit:
        lyrics["units"][1]["phonetics"] = [dict(alphabet="ipa",language="ja",symbols=["ɴ"])]
    if gap:
        for note in doc["tracks"][0]["clips"][0]["notes"][:2]:
            note["duration"] -= 96
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def check(directory=None):
    source = sky()
    plan = expressive(_plan(source,["lead"]))
    rows = plan["events"]
    assert [r["phones"] for r in rows[:3]] == [["k","i"],["ɴ"],["i"]]
    assert [i for i,r in enumerate(rows) if r.get("joinPrevious")] == [1,2]
    assert not any(r["continuation"] or r["warning"] for r in rows)
    assert midi(json.loads(source),plan,["lead"]).count(b"\xff\x05") == 8
    assert _phones(dict(text="字",pronunciation="ン"))[0] == ["ɴ"]
    assert _phones(dict(text="ん",phonetics=[dict(alphabet="ipa",symbols=["n","a"])]))[0] == ["n","a"]
    for alphabet, symbols in [("xsampa",["N"]),("ipa",["ɴ","a"]),("ipa",["n"])]:
        assert _phones(dict(text="ん",phonetics=[dict(alphabet=alphabet,symbols=symbols)]))[2]
    stop = _plan(sky(following="た"),["lead"])
    assert not stop["events"][2].get("joinPrevious")
    gap = expressive(_plan(sky(gap=True),["lead"]))
    assert not any(r.get("joinPrevious") for r in gap["events"])
    for singer in ("warm","bright"):
        cast = {"lead":singer}
        pcm = _render(plan,cast)
        assert pcm == _render(expressive(_plan(sky(True),["lead"])),cast)
        assert len(pcm)==120000 and max(map(abs,pcm))<=30000
        for t in (7500,15000):
            level = rms(pcm[t-96:t+96])
            print(singer,t,round(level))
            assert level>1000
            assert _render_frames(plan,cast,t-300,780)==pcm[t-300:t+480]
        steady = _render(_plan(source,["lead"]),cast)
        assert abs(pitch(steady,11000)-65)<.1
        separate = _render(gap,cast)
        assert not any(separate[6000:7500]) and not any(separate[13500:15000])
        assert _render_frames(gap,cast,12500,1600)==separate[12500:14100]
        assert not any(_render(stop,cast)[15000:15200])
        opts = dict(vibrato=plan["previewVibrato"],dynamics=plan["previewDynamics"],
                    breath=plan["previewBreath"])
        session = PreviewSession()
        a,_ = session.render(source,cast,**opts)
        b,report = session.render(sky(True),cast,**opts)
        assert a==b and not report["windows"]
        doc = json.loads(sky(True))
        doc["lyrics"]["units"][1]["phonetics"][0]["symbols"]=["a"]
        edited = json.dumps(doc).encode()
        c,report = session.render(edited,cast,**opts)
        assert report["windows"]==[dict(startFrame=0,frameCount=30000)]
        assert a!=c and c==_render(dict(expressive(_plan(edited,["lead"])),independentAttacks=True),cast)
        if directory:
            directory.mkdir(parents=True,exist_ok=True)
            (directory/"sky.ostf").write_bytes(source)
            (directory/"explicit.ostf").write_bytes(sky(True))
            (directory/"rest.ostf").write_bytes(sky(gap=True))
            write_audio(directory/(singer+".wav"),pcm)
            write_audio(directory/(singer+"-rest.wav"),separate)
    print("PASS nasal pitch, IPA, two joins, two rests, stop, MIDI, windows and edit")


if __name__=="__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
