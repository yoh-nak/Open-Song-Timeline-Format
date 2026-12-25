"""Measure 24 kHz preview timing against independent SMF reads and the 48 kHz clock."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from import_smf import convert
from preview import midi, midi_tempos
from refresh import PreviewSession
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._offline_singing import _clock
from ostf_sdk._singing import _plan, _render, _render_frames

HERE = Path(__file__).resolve().parent
TRACKS = ["lead","upper","lower"]
CHANGES = [(0,120),(480,80),(960,150),(2880,120)]
LINKS = [(t,t+"0",t+"1",100) for t in TRACKS]


def source(changes=CHANGES):
    doc = json.loads((HERE/"voices.ostf").read_bytes())
    doc["timeline"]["tempoChanges"] = [dict(at=t,bpm=b) for t,b in changes]
    return json.dumps(doc,ensure_ascii=False).encode()


def check(directory):
    raw = source()
    validate_core_vocal_references(raw,len(raw))
    doc = json.loads(raw)
    plan = _plan(raw, TRACKS, vowel_links=LINKS)
    expected = [0,15000,24600,34200,46200,58200,70200,82200,94200]
    assert plan["frames"] == expected[-1]
    assert [item["startFrame"] for item in plan["tempoMap"]] == [0,6000,15000,34200]
    for track in TRACKS:
        rows = [e for e in plan["events"] if e["track"] == track]
        assert [e["start"] for e in rows] == expected[:-1]
        assert [e["end"] for e in rows] == expected[1:]
        assert rows[1]["joinHalfFrames"] == 1200
    assert [_clock(doc)(i*960) for i in range(9)] == [2*t for t in expected]
    # Rounding a previously rounded 48 kHz frame would miss by one sample.
    fractional = json.loads(source([(0,123),(202,120)]))
    assert _clock(fractional)(202) == 4927
    assert _plan(json.dumps(fractional).encode(),["lead"])["tempoMap"][1]["startFrame"] == 2463
    assert midi_tempos(fractional["timeline"])[0] == dict(at=0, microsecondsPerQuarter=487805, rounded=True)
    maximum = source([(i,120) for i in range(256)])
    assert _plan(maximum,["lead"])["frames"] == 96000
    for bad in [[],[(1,120)],[(0,120),(480,80),(480,90)],[(0,120),(960,100),(480,120)],
                [(0,120),(7680,80)],[(0,True)],[(0,120),(480,0)],[(i,120) for i in range(257)]]:
        try:
            _plan(source(bad),["lead"])
        except ValueError:
            continue
        raise AssertionError(bad)
    try:
        midi_tempos(dict(tempoChanges=[dict(at=0,bpm=3)]))
    except ValueError as error:
        assert "SMF range" in str(error)
    else:
        raise AssertionError("unrepresentable MIDI tempo")
    directory.mkdir(parents=True, exist_ok=True)
    score = directory/"steps.ostf"
    score.write_bytes(raw)
    sequence = midi(doc,plan,TRACKS)
    (directory/"steps.mid").write_bytes(sequence)
    reopened, report = convert(sequence)
    assert [item["elapsedMicroseconds"] for item in report["tempoMap"]] == [
        [0,1],[250000,1],[625000,1],[1425000,1]]
    assert json.loads(reopened)["timeline"]["tempoChanges"] == doc["timeline"]["tempoChanges"]
    reread = _plan(reopened,["t1","t2","t3"])
    def gates(p):
        return [(e["start"],e["end"],e["pitch"],e["text"]) for e in p["events"]]
    assert gates(reread) == gates(plan)

    cast = dict(lead="warm", upper="bright", lower="warm")
    session = PreviewSession()
    vibrato = {"lead":dict(rateHz=5,depthCents=18)}
    def render(data):
        pcm, changes = session.render(data,cast,vibrato=vibrato,vowel_links=LINKS)
        p = dict(_plan(data,TRACKS,vowel_links=LINKS), independentAttacks=True,previewVibrato=vibrato)
        assert pcm == _render(p,cast)
        return pcm, changes["windows"]
    pcm, _ = render(raw)
    plan.update(independentAttacks=True,previewVibrato=vibrato)
    for start in [5800,14400,15200,34000]:
        assert _render_frames(plan,cast,start,960) == pcm[start:start+960]
    # Swap the first two half beats. Note boundaries stay fixed.
    same, windows = render(source([(0,80),(480,120),*CHANGES[2:]]))
    assert same == pcm and not windows
    # Move only the first note boundary, with the same end tick and total length.
    changed, windows = render(source([(0,150),(960,96),(1920,150),(2880,120)]))
    assert windows == [dict(startFrame=0,frameCount=24600)]
    assert changed[:24600] != pcm[:24600] and changed[24600:] == pcm[24600:]
    with wave.open(str(directory/"steps.wav"),"wb") as out:
        out.setparams((1,2,24000,len(pcm),"NONE","NONE"))
        if sys.byteorder == "big":
            pcm.byteswap()
        out.writeframes(pcm.tobytes())
    with TemporaryDirectory() as tmp:
        dest = Path(tmp)/"cli"
        subprocess.run([sys.executable,"-B",HERE/"preview.py",dest,"--score",score,
                        "--tracks",*TRACKS,"--frames","14500","1000"],check=True)
        saved = json.loads((dest/"plan.json").read_bytes())
        assert saved["tempoMap"] == plan["tempoMap"]
        assert saved["midiTempoMap"] == midi_tempos(doc["timeline"])
        assert (dest/"voices.mid").read_bytes() == sequence
        with wave.open(str(dest/"warm.wav")) as f:
            assert f.getnframes() == 1000
    print("PASS 3 tracks, 24 MIDI gates, 4 tempo events, 94200 frames, 4 windows, edit",windows)


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
