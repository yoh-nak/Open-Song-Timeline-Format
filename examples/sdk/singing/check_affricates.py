"""Verify tied IPA tokens, release timing and partial PCM for ち and つ."""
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


def moon(ipa=False):
    doc = json.loads(lyric_phrase())
    doc["song"]["title"] = "月満ちる空に"
    lyrics = doc["lyrics"]
    lyrics["phrases"][0].update(text="月満ちる空に", pronunciation="つきみちるそらに")
    for u, kana, syllable in zip(lyrics["units"],"つきみちるそらに",
                                 "t͡sɯ ki mi t͡ɕi ɾɯ so ɾa ni".split()):
        u.update(text=kana, pronunciation=kana)
        if ipa:
            u["phonetics"] = [dict(alphabet="ipa", language="ja",
                                   symbols=[syllable[:-1],syllable[-1]])]
        else:
            u.pop("phonetics")
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def check(directory=None):
    source, explicit = moon(), moon(True)
    plan = expressive(_plan(source,["lead"]))
    assert not any(e["warning"] for e in plan["events"])
    # A later track uses the legacy noise stream while an earlier track
    # crosses an affricate. A partial render must consume the same draws.
    trio = json.loads(Path(__file__).with_name("voices.ostf").read_bytes())
    for u, c in zip(trio["lyrics"]["units"], ["t͡s","s","t͡ɕ","ɕ"]*2):
        u["phonetics"] = [dict(alphabet="ipa",language="ja",symbols=[c,"i"])]
    cast3 = dict(lead="warm",upper="bright",lower="warm")
    mix = _plan(json.dumps(trio).encode(),list(cast3))
    reference = _render(mix,cast3)
    for at in (360,15400,30600,45120):
        assert _render_frames(mix,cast3,at,720) == reference[at:at+720]
    for kana, c, v in [("ちチ","t͡ɕ","i"),("つツ","t͡s","ɯ")]:
        for symbol in kana:
            assert _phones(dict(text=symbol))[0] == [c,v]
            assert _phones(dict(text="字",pronunciation=symbol))[0] == [c,v]
        for alphabet,tokens in [("ipa",["t",c[-1],v]),("xsampa",[c,v])]:
            assert _phones(dict(text=kana[0],phonetics=[dict(alphabet=alphabet,symbols=tokens)]))[2]
    for singer in ("warm","bright"):
        cast = {"lead":singer}
        pcm = _render(plan,cast)
        assert pcm == _render(expressive(_plan(explicit,["lead"])),cast)
        assert len(pcm)==120000 and max(map(abs,pcm))<=30000
        for index in (0,3):
            start = plan["events"][index]["start"]
            for offset,count in ((340,480),(960,2050)):
                a = start + offset
                assert _render_frames(plan,cast,a,count)==pcm[a:a+count]
        def solo(phones,length):
            event = dict(plan["events"][0],phones=phones,pitch=62,end=length)
            return _render(dict(frames=length,events=[event]),cast)
        values = []
        for c,limit,fraction in [("t͡s",2400,.20),("t͡ɕ",2592,.22)]:
            x = solo([c,"i"],9600)
            first = next(i for i,s in enumerate(x) if s)
            noise = x[800:1400]
            values.append(roughness(noise))
            print(singer,c,first,round(rms(noise)),round(values[-1],3))
            assert abs(first-round(limit*fraction))<=3 and rms(noise)>1000
            for length in (600,7500,9600):
                for v in "aiueoɯɑə":
                    onset = min(limit,length//3)
                    closed = round(onset*fraction)
                    cv = solo([c,v],length)
                    assert not any(cv[:closed]) and any(cv[closed:onset])
                    assert cv[onset:]==solo([v],length)[onset:]
        assert values[0]>values[1]
        host = PreviewSession()
        controls = dict(vibrato=plan["previewVibrato"], dynamics=plan["previewDynamics"],
                        breath=plan["previewBreath"])
        original,_ = host.render(source,cast,**controls)
        same,report = host.render(explicit,cast,**controls)
        assert original==same and report["windows"]==[]
        doc = json.loads(explicit)
        doc["lyrics"]["units"][3]["phonetics"][0]["symbols"] = ["ɕ","i"]
        edit = json.dumps(doc).encode()
        updated,report = host.render(edit,cast,**controls)
        assert report["windows"]==[dict(startFrame=30000,frameCount=15000)]
        assert updated!=original and updated==_render(
            dict(expressive(_plan(edit,["lead"])),independentAttacks=True),cast)
        if directory:
            directory.mkdir(parents=True,exist_ok=True)
            (directory/"moon.ostf").write_bytes(source)
            (directory/"ipa.ostf").write_bytes(explicit)
            write_audio(directory/(singer+".wav"),pcm)
    print("PASS closure, 96 vowel tails, IPA replay, windows and edit")


if __name__=="__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
