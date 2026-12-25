"""Measure the RMS of joined vowels in actual 24 kHz output."""
import math
from pathlib import Path
import sys
from unittest.mock import patch

from check_vowel_level import sea
from check_air import write_audio
from check_curve_links import source, LINKS, CAST
from check_legato import rms
from ostf_sdk._singing import _plan, _render, _render_frames
from refresh import PreviewSession


def pair(a, b, low, high, amount=1):
    rows = [dict(track="lead",note="left",start=0,end=6000,phones=[a],pitch=low),
            dict(track="lead",note="right",start=6000,end=12000,phones=[b],pitch=high,
                 joinPrevious=True,joinHalfFrames=1440)]
    return dict(events=rows,frames=12000,previewVowelLevel={"lead":amount})


def previous(plan, cast):
    with patch("ostf_sdk._singing._join_gain",lambda bounds, t: 1.):
        return _render(plan,cast)


def deviation(pcm, low, high):
    def level(at, key):
        half = round(4*24000/(440*2**((key-69)/12)))
        return rms(pcm[at-half:at+half])
    sides = (level(3000, low)+level(9000,high))/2
    return 20*math.log10(level(6000,(low+high)/2)/sides)


def check(directory=None):
    raw = sea()
    links = [("lead",f"lead{i}",f"lead{i+1}",120) for i in (0,1,2,5,6)]
    phrase = dict(_plan(raw,["lead"],vowel_links=links,vowel_level={"lead":1}),
                  independentAttacks=True)
    if directory:
        directory.mkdir(parents=True,exist_ok=True)
        (directory/"sea.ostf").write_bytes(raw)
    for singer in ("warm","bright"):
        cast = {"lead":singer}
        for a,b,l,h in [('ɑ','y',66,66),('a','i',60,60),('ɑ','y',60,72),
                        ('a','i',62,67),('i','a',69,63),('i','ɛ',60,60),('ɑ','i',62,66)]:
            plan = pair(a,b,l,h)
            dry, wet = previous(plan,cast), _render(plan,cast)
            before, after = deviation(dry,l,h), deviation(wet,l,h)
            print(singer,a,b,l,h,round(before,3),round(after,3))
            assert before < -1 and abs(after)<.08
            assert dry[:4560]==wet[:4560] and dry[7440:]==wet[7440:]
            assert max(map(abs,wet))<30000
            for first in (4300,5700,6100,7300):
                assert _render_frames(plan,cast,first,640)==wet[first:first+640]
        for plan in (pair("a","a",60,60),pair("a","i",60,62,0)):
            assert _render(plan,cast)==previous(plan,cast)
        dry, wet = previous(phrase,cast), _render(phrase,cast)
        assert len(wet)==120000 and dry!=wet
        if directory:
            write_audio(directory/(singer+"-before.wav"),dry)
            write_audio(directory/(singer+".wav"),wet)
    session = PreviewSession()
    raw = source()
    last = None
    for amount in (0,1,.5,.5,0):
        settings = dict(timed_ipa=True,vowel_links=LINKS,vowel_level={"lead":amount})
        pcm,report = session.render(raw,CAST,**settings)
        plan = dict(_plan(raw,list(CAST),**settings),independentAttacks=True)
        assert pcm==_render(plan,CAST)
        if amount==.5 and last==.5:
            assert not report["windows"]
        last = amount


if __name__=="__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
