"""Exercise preview stop consonants using kana readings and explicit IPA."""
import json
from pathlib import Path
import sys

from check_air import roughness, write_audio
from check_legato import rms
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _phones, _plan, _render


def score_bytes():
    doc = json.loads(Path(__file__).with_name("voices.ostf").read_bytes())
    doc["lyrics"]["phrases"][0]["text"] = "ぱたかピキてぷく"
    for u, kana in zip(doc["lyrics"]["units"], "ぱたかピキてぷく"):
        u.pop("phonetics")
        u.update(text=kana, pronunciation=kana)
    for note in doc["tracks"][0]["clips"][0]["notes"]:
        note["pitch"] = 62
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw, len(raw))
    return raw


def lyric_phrase():
    doc = json.loads(Path(__file__).with_name("voices.ostf").read_bytes())
    doc["song"]["title"] = "高い木の上に"
    doc["tracks"] = doc["tracks"][:1]
    lyrics = doc["lyrics"]
    lyrics["voices"] = lyrics["voices"][:1]
    lyrics["alignments"] = [a for a in lyrics["alignments"] if a["voiceId"] == "v.lead"]
    lyrics["documents"][0]["language"] = "ja"
    lyrics["phrases"][0].update(text="高い木の上に", pronunciation="たかいきのうえに")
    notes = doc["tracks"][0]["clips"][0]["notes"]
    tick = 0
    for note, length, unit, kana, symbols in zip(
            notes, (480,480,960,960,480,480,960,2880), lyrics["units"],
            "たかいきのうえに", "ta ka i ki no ɯ e ni".split()):
        note.update(start=tick, duration=length)
        tick += length
        unit.update(text="木" if kana == "き" else kana, pronunciation=kana,
                    phonetics=[dict(alphabet="ipa",language="ja",symbols=list(symbols))])
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw, len(raw))
    return raw


def check(directory=None):
    phrase = lyric_phrase()
    melody = _plan(phrase, ["lead"])
    assert not any(e["warning"] for e in melody["events"])
    melody.update(previewVibrato={"lead":dict(rateHz=5.5,depthCents=20)},
                  previewDynamics={"lead":dict(attackDb=3,releaseDb=6)},
                  previewBreath={"lead":dict(durationMs=170,amount=.7)})
    raw = score_bytes()
    plan = _plan(raw, ["lead"])
    rows = plan["events"]
    assert ["".join(e["phones"]) for e in rows] == "pa ta ka pi ki te pɯ kɯ".split()
    assert not any(e["warning"] for e in rows)
    assert _phones(dict(text="木",pronunciation="き"))[0] == ["k","i"]
    assert _phones(dict(text="ち"))[0] == ["t͡ɕ","i"]
    assert _phones(dict(text="つ"))[0] == ["t͡s","ɯ"]
    for c, letters, vowels in [("p","ぱぴぷぺぽパピプペポ","aiɯeo"),
                               ("t","たてとタテト","aeo"), ("k","かきくけこカキクケコ","aiɯeo")]:
        for kana, v in zip(letters, vowels*2):
            assert _phones(dict(text=kana))[0] == [c,v]
    mixed = json.loads(raw)
    for i,(u,e) in enumerate(zip(mixed["lyrics"]["units"], rows)):
        lang = ("es","en","ja")[i%3]
        u["phonetics"] = [dict(alphabet="ipa",language=lang,symbols=e["phones"])]
    mixed["lyrics"]["units"][0]["pronunciation"] = "た"
    explicit = json.dumps(mixed,ensure_ascii=False).encode()
    validate_core_vocal_references(explicit,len(explicit))
    ipa = _plan(explicit, ["lead"])
    assert ipa["events"][0]["phones"] == ["p","a"]
    assert _phones(dict(text="か",phonetics=[dict(alphabet="xsampa",symbols=["k","a"])]))[2]
    for singer in ("warm","bright"):
        cast = {"lead": singer}
        pcm = _render(plan, cast)
        assert pcm == _render(ipa, cast) == _render(plan,cast)
        assert max(map(abs,pcm)) <= 30000
        def single(phones, duration=6000):
            note = dict(rows[0],phones=phones,end=duration)
            return _render(dict(plan,events=[note],frames=duration),cast)
        bursts = {}
        for c in "ptk":
            x = single([c,"a"])
            first = next(i for i,v in enumerate(x) if v)
            burst = x[first:first+144]
            bursts[c] = roughness(burst)
            print(singer,c,first,round(rms(burst)),round(bursts[c],3))
            assert 240 < first < 390 and rms(burst) > 500
            for v in "aiueoɯɑə":
                for length in (600,6000):
                    onset = min(1680,length//3)
                    cv, vowel = single([c,v],length), single([v],length)
                    assert cv[onset:] == vowel[onset:] and any(cv[:onset])
                    assert cv[0] == cv[-1] == 0
        assert bursts["p"] < bursts["k"] < bursts["t"]
        if directory:
            directory.mkdir(parents=True,exist_ok=True)
            (directory/"tree.ostf").write_bytes(phrase)
            write_audio(directory/(singer+"-tree.wav"), _render(melody,cast))
            (directory/"kana.ostf").write_bytes(raw)
            (directory/"explicit.ostf").write_bytes(explicit)
            write_audio(directory/(singer+".wav"),pcm)
    print("PASS kana, explicit IPA, closure, burst, eight vowel tails and short notes")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
