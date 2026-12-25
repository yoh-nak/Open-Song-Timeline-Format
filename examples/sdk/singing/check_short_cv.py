"""Short consonants. Hold gate, oscillator and vowel fixed while checking the attack."""
import json
from pathlib import Path
import sys

from check_air import write_audio
from check_legato import rms
from check_stops import lyric_phrase
from check_timed_ipa import source as timed_source
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render, _render_frames
from refresh import PreviewSession

PHONES = ("p","t","k","b","d","ɡ","t͡s","t͡ɕ","s","h","ɕ","ç","ɸ","m","n","l","ɾ")


def probe(phone, length=600, pitch=48):
    row = dict(track="lead",note="n",start=0,end=length,pitch=pitch,phones=[phone,"a"] if phone else ["a"])
    return dict(events=[row],frames=length,independentAttacks=True)


def phrase():
    doc = json.loads(lyric_phrase())
    doc["song"]["title"] = "月と星の下"
    lyrics = doc["lyrics"]
    lyrics["phrases"][0].update(text="月と星の下",pronunciation="つきとほしのした")
    notes = doc["tracks"][0]["clips"][0]["notes"]
    for i,(note,u,kana) in enumerate(zip(notes,lyrics["units"],"つきとほしのした",strict=True)):
        note.update(start=i*192,duration=[48,96,40,144,60,144,72,192][i])
        u.update(text=kana,pronunciation=kana)
        u.pop("phonetics")
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw

def check(directory=None):
    from unittest.mock import patch
    from ostf_sdk._singing import _attack_frames, _onset_frames
    raw = phrase()
    plan = dict(_plan(raw,["lead"]),independentAttacks=True)
    assert not any(e["warning"] for e in plan["events"])
    timed = _plan(timed_source(-11),["lead"],timed_ipa=True)
    row, = timed["events"]
    assert row["vowelFrame"] - row["start"] == 206
    for voice in ("warm","bright"):
        cast = {"lead":voice}
        for c in PHONES:
            p = probe(c)
            x = _render(p,cast)
            with patch("ostf_sdk._singing._attack_frames", return_value=192):
                old = _render(p,cast)
            assert rms(x[:120]) > rms(old[:120]) > 0
            assert old[192:] == x[192:] and x[200:] == _render(probe(None),cast)[200:]
            assert x[0] == x[-1] == 0 and max(map(abs,x)) <= 30000
            if c in ("p","t","k","s","m"):
                print(voice,c,round(rms(old[:120])),round(rms(x[:120])))
            if c in ("p","t","k","t͡s","t͡ɕ"):
                assert not any(x[:30])
            assert _render_frames(p,cast,24,256) == x[24:280]
            assert _attack_frames(c,1680) == 192
            assert _attack_frames(c,192) >= 48
        for length in (600,750,1200,2400,3600,6000):
            for pitch in (36,84):
                short = probe("t",length,pitch)
                onset = _onset_frames(short["events"][0])
                assert onset == min(length//3,1680)
                sound = _render(short,cast)
                assert sound[onset:] == _render(probe(None,length,pitch),cast)[onset:]
        pcm = _render(plan,cast)
        lead = _render(timed,cast)
        with patch("ostf_sdk._singing._attack_frames",return_value=192):
            before = _render(plan,cast)
            prior = _render(timed,cast)
        assert not any(lead[:row["start"]])
        assert lead[row["start"]:row["vowelFrame"]] != prior[row["start"]:row["vowelFrame"]]
        assert lead[row["vowelFrame"]:] == prior[row["vowelFrame"]:]
        assert _render_frames(timed,cast,row["start"]+40,500) == lead[row["start"]+40:row["start"]+540]
        assert pcm != before
        for e in plan["events"]:
            a,b = e["start"],e["end"]
            assert pcm[a+192:b] == before[a+192:b]
        if directory:
            directory.mkdir(parents=True,exist_ok=True)
            (directory/"moon.ostf").write_bytes(raw)
            write_audio(directory/(voice+"-before.wav"),before[:24000])
            write_audio(directory/(voice+".wav"),pcm[:24000])
    host = PreviewSession()
    host.render(raw,{"lead":"warm"})
    doc = json.loads(raw)
    doc["lyrics"]["units"][2]["pronunciation"] = "こ"
    edit = json.dumps(doc,ensure_ascii=False).encode()
    result, report = host.render(edit,{"lead":"warm"})
    assert report["windows"] == [dict(startFrame=6000,frameCount=625)]
    assert result == _render(dict(_plan(edit,["lead"]),independentAttacks=True),{"lead":"warm"})
    print("PASS 17 onsets, 2 timbres, 6 lengths, timed IPA, vowels, window and pitch extremes")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
