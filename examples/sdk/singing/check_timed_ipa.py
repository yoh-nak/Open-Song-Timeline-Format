"""Cross-check authored IPA against the external 48 kHz timing probe."""
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render, _render_frames
from import_smf import convert
from preview import midi
from refresh import PreviewSession

HERE = Path(__file__).resolve().parent
OFFLINE = HERE.parent/"offline-singing"
sys.path.insert(0, str(OFFLINE))
from host import run

CAST = {"lead":"warm", "lower":"bright"}


def source(start=-120, cents=100):
    doc = json.loads((OFFLINE/"duet.ostf").read_bytes())
    doc["timeline"]["tempoChanges"].insert(1,dict(at=900,bpm=80))
    perf = doc["tracks"][0]["clips"][0]["vocalPerformances"][0]
    perf["phonemeEvents"][0].update(start=start,duration=-start)
    perf["pitchCurves"][0]["points"][-1]["value"] = cents
    raw = json.dumps(doc,ensure_ascii=False).encode()
    validate_core_vocal_references(raw, len(raw))
    return raw


def pitch(pcm, center):
    # A harmonic-rich vowel may cross zero several times per cycle.
    x = pcm[center-720:center+720]
    def error(lag):
        return sum((a-b)**2 for a,b in zip(x,x[lag:]))/(len(x)-lag)
    errors = {k:error(k) for k in range(44,121)}
    k = next(k for k in range(45,120) if errors[k] < errors[k-1]
             and errors[k] <= errors[k+1] and errors[k] < 0.02*max(errors.values()))
    a,b,c = errors[k-1],errors[k],errors[k+1]
    return 24000/(k + .5*(a-c)/(a-2*b+c))


def check(directory):
    raw = source()
    tracks = list(CAST)
    plan = _plan(raw, tracks, timed_ipa=True)
    assert plan["timedUnits"] == json.loads(raw)["lyrics"]["units"]
    assert plan["timedUnits"][0]["pronunciation"] == "サ"
    a,b = plan["events"]
    assert a["phones"] == ["s","a"] and b["phones"] == ["a"]
    assert a["start"] == 10500 and b["start"] == a["vowelFrame"] == 12375
    assert a["end"] == b["end"] == 33375
    assert a["pitchCurve"]["points"] == [[12375,0],[21375,50],[33375,100]]
    with TemporaryDirectory() as tmp:
        results = run(raw,Path(tmp)/"external",[sys.executable,"-B",str(OFFLINE/"tone.py")])
        for row,(request,_,data) in zip(plan["events"],results,strict=True):
            assert row["phonemeIds"] == [p["id"] for p in request["phonemes"]]
            assert request["phonemes"][0]["startFrame"] == 2*row["start"]
            assert request["phonemes"][-1]["startFrame"] == 2*row["vowelFrame"]
            assert request["phonemes"][-1]["endFrame"] == 2*row["end"]
            assert len(data) == 2*45750
            blank = 4*(row["start"]-10500)
            assert not any(data[:blank]) and any(data[blank:blank+200])
    for track, base, offsets in [("lead",440,(25,75)), ("lower",220,(0,100))]:
        one = _plan(raw,[track],timed_ipa=True)
        pcm = _render(one,{track:CAST[track]})
        first = one["events"][0]["start"]
        assert not any(pcm[:first]) and any(pcm[first:first+100]) and not any(pcm[33375:])
        for center, cents in zip([16875,27375],offsets):
            hz = pitch(pcm,center)
            print(track,center,round(hz,2))
            assert abs(1200*math.log2(hz/base)-cents) < 3
    session = PreviewSession()
    for data, first in [(raw,10500),(source(-90),10875),(source(-90,50),10875),(raw,10500)]:
        result, report = session.render(data,CAST,timed_ipa=True)
        assert report["timedIpa"][0]["startFrame"] == first
        current = dict(_plan(data,tracks,timed_ipa=True),independentAttacks=True)
        assert result == _render(current,CAST)
        if not report["layoutReset"]:
            assert report["windows"] == [dict(startFrame=min(first,prior),frameCount=33375-min(first,prior))]
        prior = first
    for first in (10400,11200,12100,20800,32100):
        assert _render_frames(current,CAST,first,1450) == result[first:first+1450]
    for bad in [source(-5), source(-400), source(cents=101),
                (HERE/"voices.ostf").read_bytes(), raw.replace(b'"symbol": "s"',b'"symbol": "x"')]:
        try:
            session.render(bad,CAST,timed_ipa=True)
        except ValueError:
            continue
        raise AssertionError("unsupported event accepted")
    assert not session.render(raw, CAST, timed_ipa=True)[1]["windows"]
    try:
        _plan(raw,tracks)
    except ValueError:
        pass
    else:
        raise AssertionError("explicit timing must be opt-in")
    directory.mkdir(parents=True,exist_ok=True)
    score = directory/"lead-in.ostf"
    score.write_bytes(raw)
    seq = midi(json.loads(raw),plan,tracks)
    reopened = json.loads(convert(seq)[0])
    for part in reopened["tracks"]:
        note, = part["clips"][0]["notes"]
        assert note["start"] + part["clips"][0]["start"] == 960 and note["duration"] == 960
    (directory/"notes.mid").write_bytes(seq)
    with wave.open(str(directory/"duet.wav"),"wb") as f:
        f.setparams((1,2,24000,len(result),"NONE","NONE"))
        if sys.byteorder=="big":
            result.byteswap()
        f.writeframes(result.tobytes())
    with TemporaryDirectory() as tmp:
        args = ["--tracks", *tracks, "--timed-ipa"]
        dest = Path(tmp)
        for script, extra in [("preview",["--score",score,"--independent-attacks","--frames","10400","3000"]),
                              ("refresh",[score])]:
            subprocess.run([sys.executable,"-B",HERE/(script+".py"),dest/script,*extra,*args],check=True)
        with wave.open(str(dest/"preview/warm.wav")) as part, wave.open(str(dest/"refresh/000.wav")) as full:
            full.setpos(10400)
            replay = json.loads((dest/"preview/plan.json").read_bytes())
            assert replay["timedUnits"] == plan["timedUnits"]
            clip = _render(replay,dict.fromkeys(tracks,"warm"))
            if sys.byteorder == "big":
                clip.byteswap()
            assert part.readframes(3000) == full.readframes(3000) == clip.tobytes()
    print("PASS 24/48 kHz, voice-local IPA, rests, MIDI, pitch, 5 windows and edits")


if __name__ == "__main__":
    if len(sys.argv)>1:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
