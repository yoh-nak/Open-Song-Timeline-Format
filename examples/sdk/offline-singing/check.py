"""Cross-process, sample-based acceptance checks. Run without -O."""
from base64 import b64encode
import json
from pathlib import Path
import struct
import sys
import tempfile
import wave

from host import run
from ostf_sdk._offline_singing import _accept, _clock, _requests

here = Path(__file__).resolve().parent
source = (here / "duet.ostf").read_bytes()


def frequency(samples, a, b):
    crossings = [i for i in range(a, b) if samples[i-1] <= 0 < samples[i]]
    return 48000 * (len(crossings)-1) / (crossings[-1]-crossings[0])


def rejects(fn, *args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("bad input accepted")


def verify(root):
    previous = None
    for name, command in (("tone", [sys.executable, str(here / "tone.py")]),
                          ("harmonic", ["node", str(here / "harmonic.mjs")])):
        results = run(source, root / name, command)
        assert len(results) == 2
        requests = [r for r, _, _ in results]
        if previous:
            assert requests == previous
        previous = requests
        lead = requests[0]
        assert lead["units"][0]["text"] == "さ" and lead["units"][0]["pronunciation"] == "サ"
        assert lead["units"][0]["phonetics"][0]["symbols"] == ["s", "a"]
        assert lead["phonemes"][0]["note_id"] is None
        assert lead["phonemes"][0]["resolvedNoteId"] == "lead.a"
        assert [(p["frame"], p["value"]) for p in lead["pitchCurves"][0]["points"]] == [
            (24000, 0), (36000, 50), (60000, 100)]
        for index, (r, report, raw) in enumerate(results):
            assert r["pcm"] == dict(startFrame=21000, frameCount=39000, channels=1,
                                    rateHz=48000, format="s16le")
            with wave.open(str(root / name / f"{index}.wav"), "rb") as f:
                assert f.getnframes() == 39000 and f.readframes(39000) == raw
            data = struct.unpack("<39000h", raw)
            onset = next(i for i, v in enumerate(data) if v)
            assert onset == (0 if not index and name == "tone" else 3000)
            assert data[3000] and any(data[-20:])
            assert bool(report["diagnostics"]) == (not index and name == "harmonic")
            hz = [frequency(data, i, i+4000) for i in (7000, 25000)]
            expected = (220, 220*2**(1/12)) if index else (440*2**(25/1200), 440*2**(75/1200))
            assert all(abs(a-b) < .6 for a, b in zip(hz, expected))
            print(name, r["voice"]["id"], "first nonzero", onset+21000, "Hz", *map(lambda n: round(n, 2), hz))
            reply = dict(report, audio=b64encode(raw).decode())
            for patch in (dict(requestId="stale"), dict(voiceId="wrong"), dict(audio=""),
                          dict(pcm=dict(r["pcm"], startFrame=0))):
                rejects(_accept, r, dict(reply, **patch))
            if index:
                rejects(_accept, r, dict(reply, audio=b64encode(b"x"+raw[1:]).decode()))
            if report["diagnostics"]:
                rejects(_accept, r, dict(reply, diagnostics=[]))
                rejects(_accept, r, dict(reply, audio=b64encode(b"x"+raw[1:]).decode()))
    unknown = json.loads(source)
    unknown["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][0]["symbol"] = "ʕ"
    for name, cmd in (("tone", [sys.executable, str(here / "tone.py")]),
                      ("harmonic", ["node", str(here / "harmonic.mjs")])):
        _, report, raw = run(json.dumps(unknown).encode(), root / ("unknown-" + name), cmd)[0]
        assert report["diagnostics"][0]["symbol"] == "ʕ" and not any(raw[:6000]) and any(raw[6000:])
    bad = json.loads(source)
    bad["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][0]["duration"] += 1
    rejects(_requests, json.dumps(bad).encode())
    clock = _clock({"ppq": 1920, "timeline": {"tempoChanges": [{"at": 0, "bpm": 120}]}})
    assert [clock(i) for i in (1, 3)] == [12, 38]


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as d:
            verify(Path(d))
