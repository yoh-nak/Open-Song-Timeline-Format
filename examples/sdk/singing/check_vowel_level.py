"""Measure steady-state PCM and isolate optional per-track vowel compensation."""
import json
import math
from pathlib import Path
from statistics import median
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from check_air import write_audio
from check_legato import rms
from check_early_release import SOURCE, LINKS
from check_short_cv import PHONES, probe
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render, _render_frames, _spectrum
from preview import midi
from refresh import PreviewSession

HERE = Path(__file__).resolve().parent
VOWELS = "aiueoəɯɑyɛ"


def matrix(singer):
    events, theoretical = [], []
    for key in range(36,85):
        for v in VOWELS:
            start = len(events)*2400
            events.append(dict(track="lead",start=start,end=start+2400,pitch=key,phones=[v]))
            weights = _spectrum(v,440*2**((key-69)/12),singer)
            theoretical.append(math.sqrt(sum(x*x for x in weights)/2))
    assert round(median(theoretical),3) == {"warm":.338,"bright":.296}[singer]
    spans = []
    for amount in (0,1):
        plan = dict(frames=len(events)*2400,events=events,independentAttacks=True,
                    previewVowelLevel={"lead":amount})
        pcm = _render(plan,{"lead":singer})
        levels = [rms(pcm[e["start"]+300:e["end"]-300]) for e in events]
        spread = 20*math.log10(max(levels)/min(levels))
        spans.append(spread)
        print(singer,amount,round(spread,3),round(min(levels)),round(max(levels)),max(map(abs,pcm)))
        assert max(map(abs,pcm))<=30000
        if amount==0:
            original = levels
        else:
            assert all(abs(20*math.log10(x/y))<4.51 for x,y in zip(levels,original))
    assert spans[1] < spans[0]*.5


def sea():
    doc = json.loads((HERE/"voices.ostf").read_bytes())
    doc["song"]["title"] = "青い海の上"
    lyrics = doc["lyrics"]
    lyrics["phrases"][0].update(text="青い海の上",pronunciation="あおいうみのうえ")
    for u,kana in zip(lyrics["units"],"あおいうみのうえ",strict=True):
        u.update(text=kana,pronunciation=kana)
        u.pop("phonetics")
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw,len(raw))
    return raw


def check(directory=None):
    raw = sea()
    base = _plan(raw,["lead"])
    balanced = _plan(raw,["lead"],vowel_level={"lead":1})
    assert not any(e["warning"] for e in balanced["events"])
    assert base == _plan(raw,["lead"],vowel_level={"lead":0})
    assert midi(json.loads(raw),base,["lead"]) == midi(json.loads(raw),balanced,["lead"])
    if directory:
        directory.mkdir(parents=True,exist_ok=True)
        (directory/"sea.ostf").write_bytes(raw)
    for singer in ("warm","bright"):
        cast = {"lead":singer}
        original, wet = (_render(p,cast) for p in (base,balanced))
        middle = _render(dict(base,previewVowelLevel={"lead":.5}),cast)
        spreads = []
        for pcm in (original,middle,wet):
            levels = [rms(pcm[t+4500:t+10500]) for t in range(0,120000,15000)]
            spreads.append(20*math.log10(max(levels)/min(levels)))
        print(singer,"sea dB",[round(s,3) for s in spreads])
        assert spreads[0]>spreads[1]>spreads[2]
        shaped = dict(balanced,previewDynamics={"lead":dict(attackDb=6,releaseDb=10)})
        dynamic = _render(shaped,cast)
        assert dynamic[8000:108000] == wet[8000:108000]
        assert rms(dynamic[360:1080]) < .65*rms(wet[360:1080])
        assert rms(dynamic[-1080:-360]) < .5*rms(wet[-1080:-360])
        for phone in PHONES:
            p = probe(phone,6000)
            dry = _render(p,cast)
            matched = _render(dict(p,previewVowelLevel={"lead":1}),cast)
            assert dry[:240] == matched[:240] and dry[2000:5000] != matched[2000:5000]
        if directory:
            write_audio(directory/(singer+"-before.wav"),original)
            write_audio(directory/(singer+"-half.wav"),middle)
            write_audio(directory/(singer+".wav"),wet)
    # Same singer and notes on two tracks. Reusing a gain across tracks would
    # alter both voices. Compare the mixed signal to independently rendered solos.
    cast = dict(lead="warm",lower="warm")
    twin = dict(probe(None,6000),previewVowelLevel={"lead":1})
    other = dict(twin["events"][0],track="lower")
    both = dict(twin,events=twin["events"]+[other])
    left = _render(twin,{"lead":"warm"})
    right = _render(dict(twin,events=[other],previewVowelLevel={}),{"lower":"warm"})
    assert left != right
    assert max(abs(x+y-2*z) for x,y,z in zip(left,right,_render(both,cast)))<=2
    settings = dict(timed_ipa=True,vowel_links=LINKS)
    host = PreviewSession()
    last = None
    for amount in (0,1,.5,.5,0):
        levels = {"lead":amount}
        pcm,report = host.render(SOURCE,cast,**settings,vowel_level=levels)
        p = dict(_plan(SOURCE,list(cast),**settings,vowel_level=levels),independentAttacks=True)
        assert pcm == _render(p,cast)
        if amount:
            assert report["vowelLevel"] == levels
        if amount==1:
            assert report["windows"] == [dict(startFrame=10500,frameCount=115500)]
            for start in (11100,77800,101500):
                assert _render_frames(p,cast,start,1700) == pcm[start:start+1700]
            a = _render(dict(_plan(SOURCE,["lead"],**settings,vowel_level=levels),independentAttacks=True),{"lead":"warm"})
            b = _render(dict(_plan(SOURCE,["lower"],timed_ipa=True),independentAttacks=True),{"lower":"warm"})
            assert max(abs(x+y-2*z) for x,y,z in zip(a,b,pcm))<=2
        if amount==.5 and last==.5:
            assert not report["windows"]
        last = amount
    for invalid in ({"none":1},{"lead":-1},{"lead":1.1},{"lead":True},{"lead":float("nan")},[]):
        try:
            host.render(SOURCE,cast,**settings,vowel_level=invalid)
        except ValueError:
            continue
        raise AssertionError(invalid)
    assert not host.render(SOURCE,cast,**settings)[1]["windows"]
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        score = root/"sea.ostf"
        score.write_bytes(raw)
        args = ["--tracks","lead","--vowel-level","lead","0.8"]
        for name,extra in [("preview",["--score",score,"--frames","24600","4000","--independent-attacks"]),
                           ("refresh",[score])]:
            subprocess.run([sys.executable,"-B",HERE/(name+".py"),root/name,*extra,*args],check=True)
        replay = json.loads((root/"preview/plan.json").read_bytes())
        clip = _render(replay,{"lead":"warm"})
        if sys.byteorder=="big":
            clip.byteswap()
        with wave.open(str(root/"preview/warm.wav")) as part, wave.open(str(root/"refresh/000.wav")) as full:
            full.setpos(24600)
            assert part.readframes(4000)==full.readframes(4000)==clip.tobytes()
    print("PASS dynamics, onsets, track isolation, controls, MIDI, PCM replay, edits and CLI")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
    for voice in ("warm","bright"):
        matrix(voice)
