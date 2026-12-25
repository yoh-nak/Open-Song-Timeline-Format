"""Compare phase-continuous vowel-to-nasal joins against independent attacks."""
import math
from pathlib import Path
import sys
from check_vowel_level import sea
from check_air import write_audio
from check_legato import pitch, rms
from ostf_sdk._singing import _link_nasals, _plan, _render, _render_frames
from refresh import PreviewSession

LINKS = [("lead", f"lead{i}", f"lead{i+1}") for i in (3,4)]
OPTIONS = dict(vowel_links=[("lead",f"lead{i}",f"lead{i+1}",120) for i in (0,1,2,5,6)],
               vowel_level={"lead":1})


def measure(pcm, edge):
    center = rms(pcm[edge-120:edge+120])
    sides = (rms(pcm[edge-960:edge-480])+rms(pcm[edge+480:edge+960]))/2
    return 20*math.log10(center/sides)


def check(folder):
    folder.mkdir(parents=True,exist_ok=True)
    raw = sea()
    (folder/"sea.ostf").write_bytes(raw)
    before = dict(_plan(raw, ["lead"], **OPTIONS),independentAttacks=True)
    after = dict(_plan(raw, ["lead"], **OPTIONS, nasal_links=LINKS),independentAttacks=True)
    assert [(r["start"],r["end"],r["phones"]) for r in before["events"]] == [
        (r["start"],r["end"],r["phones"]) for r in after["events"]]
    for name in ("warm","bright"):
        cast = {"lead":name}
        dry,wet = _render(before,cast),_render(after,cast)
        assert len(dry)==len(wet)==120000 and wet[:59424]==dry[:59424]
        for edge in (60000,75000):
            a,b = measure(dry,edge),measure(wet,edge)
            print(name,edge,round(a,3),round(b,3), "step",abs(wet[edge]-wet[edge-1]))
            assert -3 < b < 1 and a < -10
            assert abs(wet[edge]-wet[edge-1]) <= max(abs(wet[i]-wet[i-1]) for i in range(edge+1,edge+480))
            assert _render_frames(after,cast,edge-241,511)==wet[edge-241:edge+270]
            assert _render_frames(after,cast,edge+23,513)==wet[edge+23:edge+536]
        expressive = dict(after,previewVibrato={"lead":dict(rateHz=5,depthCents=18)},
                          previewDynamics={"lead":dict(attackDb=3,releaseDb=4)})
        assert _render_frames(expressive,cast,59981,16000)==_render(expressive,cast)[59981:75981]
        session = PreviewSession()
        assert session.render(raw,cast,**OPTIONS)[0]==dry
        changed,report = session.render(raw,cast,**OPTIONS,nasal_links=LINKS)
        assert changed==wet and len(report["nasalLinks"])==2
        assert session.render(raw,cast,**OPTIONS)[0]==dry
        write_audio(folder/(name+"-before.wav"),dry)
        write_audio(folder/(name+"-after.wav"),wet)
        import wave
        import struct
        for version in ("before","after"):
            with wave.open(str(folder/(name+"-"+version+".wav"))) as w:
                assert w.getframerate()==24000 and w.getnframes()==120000
                audio = struct.unpack("<120000h", w.readframes(120000))
                assert abs(rms(audio)-3000)<0.01
        for edge,low,high in ((60000,67,65),(75000,65,64)):
            start,mid,end = [pitch(audio,edge+i) for i in (-840,-288,360)]
            assert abs(start-low)<.01 and abs(end-high)<.01 and end<mid<start
            print(name, edge, "MIDI", [round(v,3) for v in (start,mid,end)])
    rows = [dict(row) for row in before["events"]]
    rows[3]["soundEndTick"] = rows[4]["beginTick"]-1
    try:
        _link_nasals(rows, LINKS)
    except ValueError:
        pass
    else:
        raise AssertionError("linked across a silent tick")
    for invalid in ([LINKS[0]]*2, [("lead","lead0","lead1")], [("lead","lead2","lead4")]):
        try:
            _plan(raw,["lead"],nasal_links=invalid)
        except ValueError:
            continue
        raise AssertionError("invalid nasal link accepted")


if __name__=="__main__":
    check(Path(sys.argv[1]))
