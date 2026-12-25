"""Measure prevoicing, burst and vowel retention for /b d ɡ/."""
import json
from pathlib import Path
import sys

from check_air import write_audio
from check_breath import periodicity
from check_legato import rms, source_bytes
from check_stops import lyric_phrase
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _phones, _plan, _render


def song():
    doc = json.loads(lyric_phrase())
    doc["song"]["title"] = "僕の歌声だ"
    lyrics = doc["lyrics"]
    lyrics["phrases"][0].update(text="僕の歌声だ", pronunciation="ぼくのうたごえだ")
    for u, kana, symbols in zip(lyrics["units"],"ぼくのうたごえだ","bo kɯ no ɯ ta ɡo e da".split()):
        u.update(text=kana, pronunciation=kana,
                 phonetics=[dict(alphabet="ipa",language="ja",symbols=list(symbols))])
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def expressive(plan):
    return dict(plan,previewVibrato={"lead":dict(rateHz=5.5,depthCents=20)},
                previewDynamics={"lead":dict(attackDb=3,releaseDb=6)},
                previewBreath={"lead":dict(durationMs=170,amount=.7)})


def check(directory=None):
    source = song()
    plan = expressive(_plan(source, ["lead"]))
    assert not any(row["warning"] for row in plan["events"])
    doc = json.loads(source)
    for i in (0,5,7):
        doc["lyrics"]["units"][i].pop("phonetics")
    kana = expressive(_plan(json.dumps(doc).encode(), ["lead"]))
    for c, chars, vowels in [("b","ばびぶべぼバビブベボ","aiɯeo"),
                             ("d","だでどダデド","aeo"),("ɡ","がぎぐげごガギグゲゴ","aiɯeo")]:
        for k,v in zip(chars,vowels*2):
            assert _phones(dict(text="字",pronunciation=k))[0] == [c,v]
    for k in "ぢづヂヅ":
        assert _phones(dict(text=k))[2]
    for alphabet,c in [("ipa","g"),("xsampa","b")]:
        assert _phones(dict(text="ば",phonetics=[dict(alphabet=alphabet,symbols=[c,"a"])]))[2]

    for singer in ("warm","bright"):
        cast = {"lead":singer}
        pcm = _render(plan,cast)
        assert pcm == _render(kana,cast) == _render(plan,cast)
        assert len(pcm)==120000 and max(map(abs,pcm)) <= 30000
        isolated = dict(plan, independentAttacks=True)
        reference = _render(isolated,cast)
        rows = plan["events"]
        # Swap only the first consonant, including a fricative that consumes
        # noise. All later syllables must retain their exact PCM.
        for replacement in (["o"], ["s","o"], ["p","o"]):
            events = [dict(rows[0],phones=replacement)] + rows[1:]
            edited = _render(dict(isolated,events=events),cast)
            cut = rows[0]["end"]
            assert reference[:cut] != edited[:cut] and reference[cut:] == edited[cut:]
        tied = dict(expressive(_plan(source_bytes(), ["lead"])), independentAttacks=True)
        a,b = tied["events"][-2:]
        joined = tied["events"][:-2] + [dict(a,end=b["end"],endTick=b["endTick"])]
        assert _render(tied,cast) == _render(dict(tied,events=joined),cast)
        def single(phones, pitch=62, length=6000):
            row = dict(plan["events"][0],phones=phones,pitch=pitch,end=length)
            return _render(dict(frames=length,events=[row]),cast)
        for c, paired in zip("bdɡ","ptk"):
            x = single([c,"a"])
            silent = single([paired,"a"])
            assert not any(silent[:240])
            assert rms(x[100:240]) > 500
            correlation = periodicity(x[192:540],62)
            assert correlation > .98
            print(singer,c,round(rms(x[192:540])),round(correlation,4))
            for pitch,length in [(48,600),(62,6000),(76,6000)]:
                for vowel in "aiueoɯɑə":
                    data = single([c,vowel],pitch,length)
                    tail = min(1680,length//3)
                    assert data[tail:] == single([vowel],pitch,length)[tail:]
                    assert max(map(abs,data)) <= 30000 and data[0]==data[-1]==0
        if directory:
            directory.mkdir(exist_ok=True,parents=True)
            (directory/"voice.ostf").write_bytes(source)
            write_audio(directory/(singer+".wav"),pcm)
            write_audio(directory/(singer+"-isolated.wav"),reference)
    print("PASS 26 kana, periodic closure, 144 vowel tails and repeatable phrase")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
