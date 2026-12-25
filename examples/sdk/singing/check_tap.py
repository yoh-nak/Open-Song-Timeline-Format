"""Measure one voiced contact and test kana/IPA and incremental playback."""
import json
from pathlib import Path
import sys

from check_air import write_audio
from check_legato import rms
from check_stops import lyric_phrase
from check_voiced import expressive
from refresh import PreviewSession
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _phones, _plan, _render, _render_frames


def petals(explicit=False):
    doc = json.loads(lyric_phrase())
    doc["song"]["title"] = "さくらの花びら"
    lyrics = doc["lyrics"]
    lyrics["phrases"][0].update(text="さくらの花びら", pronunciation="さくらのはなびら")
    for u, kana, tokens in zip(lyrics["units"], "さくらのはなびら", "sa kɯ ɾa no ha na bi ɾa".split()):
        u.update(text=kana,pronunciation=kana)
        if explicit:
            u["phonetics"] = [dict(alphabet="ipa",language="ja",symbols=list(tokens))]
        else:
            u.pop("phonetics")
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def check(directory=None):
    kana, ipa = petals(), petals(True)
    plan = expressive(_plan(kana,["lead"]))
    assert not any(e["warning"] for e in plan["events"])
    assert ["".join(e["phones"]) for e in plan["events"]] == "sa kɯ ɾa no ha na bi ɾa".split()
    for consonant, syllables, vowels in [
            ("ɾ","らりるれろラリルレロ","aiɯeo"), ("m","まみむめもマミムメモ","aiɯeo"),
            ("n","なにぬねのナニヌネノ","aiɯeo"), ("s","さすせそサスセソ","aɯeo"),
            ("h","はへほハヘホ","aeo")]:
        for ch,v in zip(syllables,vowels*2):
            assert _phones(dict(text="字",pronunciation=ch))[0] == [consonant,v]
    for unsupported in ("しゃ","ひゃ","ふぁ","っ","りゃ"):
        assert _phones(dict(text=unsupported))[2]
    assert _phones(dict(text="ら",phonetics=[dict(alphabet="ipa",symbols=["r","a"])]))[2]
    for singer in ("warm","bright"):
        cast = {"lead":singer}
        pcm = _render(plan,cast)
        assert pcm == _render(expressive(_plan(ipa,["lead"])),cast)
        assert _render_frames(plan,cast,15300,1200) == pcm[15300:16500]
        def isolated(phones, pitch=62, length=6000):
            note = dict(plan["events"][0], phones=phones,pitch=pitch,end=length)
            return _render(dict(frames=length,events=[note]),cast)
        for pitch in (48,62,76):
            x = isolated(["ɾ","a"],pitch)
            levels = [rms(x[i:i+96]) for i in (200,375,660)]
            print(singer,pitch,[round(v) for v in levels])
            assert 0 < levels[1] < .45 * min(levels[0],levels[2])
            assert x[:1008] != isolated(["l","a"],pitch)[:1008]
            for v in "aiɯeo":
                for length in (600,6000):
                    a,b = isolated(["ɾ",v],pitch,length),isolated([v],pitch,length)
                    end = min(1008,length//3)
                    assert a[end:]==b[end:] and any(a[:end])
        host = PreviewSession()
        options = dict(vibrato=plan["previewVibrato"], dynamics=plan["previewDynamics"],
                       breath=plan["previewBreath"])
        first,_ = host.render(kana,cast,**options)
        same, report = host.render(ipa,cast,**options)
        assert same == first and report["windows"] == []
        doc = json.loads(ipa)
        doc["lyrics"]["units"][2]["phonetics"][0]["symbols"] = ["l","a"]
        edited = json.dumps(doc).encode()
        updated,report = host.render(edited,cast,**options)
        assert report["windows"] == [dict(startFrame=15000,frameCount=15000)]
        assert updated != first and updated == _render(
            dict(expressive(_plan(edited,["lead"])),independentAttacks=True),cast)
        if directory:
            directory.mkdir(exist_ok=True,parents=True)
            (directory/"petals.ostf").write_bytes(kana)
            (directory/"ipa.ostf").write_bytes(ipa)
            write_audio(directory/(singer+".wav"),pcm)
    print("PASS 44 kana, tap, 60 vowel tails, range and pronunciation edit")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
