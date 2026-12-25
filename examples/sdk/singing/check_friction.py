"""Japanese fricatives in the internal 24 kHz preview."""
import json
from pathlib import Path
import sys

from check_air import roughness, write_audio
from check_legato import rms
from check_stops import lyric_phrase
from check_voiced import expressive
from refresh import PreviewSession
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _phones, _plan, _render, _render_frames


def stars(ipa=False):
    doc = json.loads(lyric_phrase())
    doc["song"]["title"] = "光降る星に"
    lyrics = doc["lyrics"]
    lyrics["phrases"][0].update(text="光降る星に",pronunciation="ひかりふるほしに")
    for u, kana, symbols in zip(lyrics["units"],"ひかりふるほしに","çi ka ɾi ɸɯ ɾɯ ho ɕi ni".split()):
        u.update(text=kana,pronunciation=kana)
        if ipa:
            u["phonetics"] = [dict(alphabet="ipa",language="ja",symbols=list(symbols))]
        else:
            u.pop("phonetics")
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def check(directory=None):
    raw, explicit = stars(), stars(True)
    plan = expressive(_plan(raw,["lead"]))
    assert not any(e["warning"] for e in plan["events"])
    for kana,symbols in zip("しひふシヒフ",["ɕi","çi","ɸɯ"]*2):
        assert _phones(dict(text="字",pronunciation=kana))[0] == list(symbols)
        assert _phones(dict(text=kana))[0] == list(symbols)
    for alphabet,phone in [("xsampa","s"),("ipa","ʃ"),("ipa","f")]:
        assert _phones(dict(text="し",phonetics=[dict(alphabet=alphabet,symbols=[phone,"i"])]))[2]
    for singer in ("warm","bright"):
        cast = {"lead":singer}
        pcm = _render(plan,cast)
        assert pcm == _render(expressive(_plan(explicit,["lead"])),cast)
        assert len(pcm)==120000 and max(map(abs,pcm)) <= 30000
        for idx in (0,3,6):
            a = plan["events"][idx]["start"]+390
            assert _render_frames(plan,cast,a,2100)==pcm[a:a+2100]
        def single(phones,length=6000):
            row = dict(plan["events"][0],phones=phones,pitch=62,end=length)
            # Compare the underlying oscillator without the deliberately
            # vowel-relative attack and vibrato clocks of the phrase.
            return _render(dict(events=[row],frames=length),cast)
        brightness = []
        for c in "sɕçɸh":
            attack = single([c,"i"])[200:600]
            brightness.append(roughness(attack))
            assert rms(attack)>1000
        print(singer,[round(x,3) for x in brightness])
        assert all(x>y for x,y in zip(brightness,brightness[1:]))
        for c,limit in [("ɕ",2160),("ç",1728),("ɸ",1536)]:
            for length in (600,7500):
                for v in "aiɯeo":
                    x = single([c,v],length)
                    onset = min(length//3,limit)
                    assert x[onset:]==single([v],length)[onset:] and any(x[:onset])
                    assert x[0]==x[-1]==0
        host = PreviewSession()
        controls = dict(vibrato=plan["previewVibrato"],dynamics=plan["previewDynamics"],
                        breath=plan["previewBreath"])
        base,_ = host.render(raw,cast,**controls)
        same,report = host.render(explicit,cast,**controls)
        assert base==same and not report["windows"]
        doc = json.loads(explicit)
        doc["lyrics"]["units"][6]["phonetics"][0]["symbols"] = ["s","i"]
        changed = json.dumps(doc).encode()
        edited,report = host.render(changed,cast,**controls)
        assert report["windows"]==[dict(startFrame=60000,frameCount=15000)]
        assert edited!=same and edited==_render(
            dict(expressive(_plan(changed,["lead"])),independentAttacks=True),cast)
        if directory:
            directory.mkdir(exist_ok=True,parents=True)
            (directory/"stars.ostf").write_bytes(raw)
            (directory/"ipa.ostf").write_bytes(explicit)
            write_audio(directory/(singer+".wav"),pcm)
    print("PASS kana, IPA, five attack differences, 60 vowel tails, partial and incremental PCM")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
