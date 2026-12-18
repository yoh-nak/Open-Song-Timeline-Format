"""Check a complete two-voice Japanese phrase at three tempos."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile
import wave

from blue_sky import IPA, STARTS, duet, score
from check_join import rms
from check_legato import matched
from check_mixed_entries import frequency
from check_release_bridge import dip
from check_voice_choices import encode
from continuous import P_RELEASE, PROFILES, T_RELEASE, render
from reuse import previous


def frame(at):
    # Independent 48 kHz calculation at 960 PPQ, relative to the clip.
    tick = at+960
    return 25*min(tick, 2400)+30*max(0, min(tick, 5760)-2400)+max(0, tick-5760)*75//2


def matched_mix(root):
    pairs = []
    for name in ("before", "after"):
        with wave.open(str(root / name / "mix.wav"), "rb") as stream:
            assert stream.getparams()[:4] == (1, 2, 48000, 211680)
            pairs.append(struct.unpack("<211680h", stream.readframes(211680)))
    target = min(map(rms, pairs))
    output = []
    for name, x in zip(("before", "after"), pairs):
        scale = target/rms(x)
        y = [round(v*scale) for v in x]
        assert abs(rms(y)-target) < 1 and max(map(abs, y)) < 32767
        raw = struct.pack("<211680h", *y)
        output.append(raw)
        with wave.open(str(root / (name+"-duet.wav")), "wb") as stream:
            stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
            stream.writeframes(raw)
    with wave.open(str(root / "duet-ab.wav"), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        stream.writeframes(output[0]+bytes(48000)+output[1])


def verify(root):
    data = score()
    (root / "blue-sky.ostf").write_bytes(data)
    duet(root / "before", False, source=data)
    reports = duet(root / "after", prior=root / "before", source=data)
    assert [r["mode"] for r in reports] == ["full", "full"]
    matched(root, ("before", "after"))
    matched_mix(root)
    metrics = {}
    for i, name in enumerate(("extended", "compact-wide")):
        job, pcm, states = previous(root / "after", i)
        old, raw, _ = previous(root / "before", i)
        for key in ("sourceSha256", "notes", "units", "pitchCurves", "phonemes", "tempos", "pcm"):
            assert job[key] == old[key]
        assert not job["unsupported"] and not reports[i]["diagnostics"]
        origin = job["pcm"]["startFrame"]
        assert origin == 21600 and job["pcm"]["frameCount"] == 211200
        a, b = (struct.unpack("<211680h", z) for z in (raw, pcm))
        assert max(map(abs, b)) < 32767
        for start, stop in ((67200, 71520), (139200, 146400)):
            assert not any(b[start-origin:stop-origin])
        events = job["phonemes"]
        assert len(events) == len(states) == 31
        for note, ipa, start in zip(job["notes"], IPA, STARTS, strict=True):
            phones = [e for e in events if e["resolvedNoteId"] == note["id"]]
            assert "".join(e["symbol"] for e in phones) == ipa
            assert phones[-1]["startFrame"] == note["startFrame"] == frame(start)
            if len(phones) == 2:
                assert phones[0]["startFrame"] < phones[0]["endFrame"] == frame(start)
            for e in phones:
                assert rms(b[e["startFrame"]-origin:e["endFrame"]-origin]) > 100
        points = job["pitchCurves"][0]["points"]
        assert [(p["frame"], p["value"]) for p in points] == [
            (48000, 0), (60000, 20), (63600, 25), (67200, 0)]
        assert points[1]["derived"]
        hz = 440*2**((job["notes"][4]["midi"]-69+.2)/12)
        measured = frequency(b, 60000-origin-1200, hz)
        assert abs(measured-hz) < .5
        note = job["notes"][-1]
        final = 440*2**((note["midi"]-69)/12)
        at = note["startFrame"]-origin
        assert abs(frequency(b, at+4800, final)-final) < .5
        cents = [1200*math.log2(frequency(b, at+t, final)/final) for t in range(19200, 30000, 1200)]
        assert -30 < min(cents) < -8 and 8 < max(cents) < 30
        dips = []
        for x in (a, b):
            rows = []
            for e in events[:10:2]:
                length = P_RELEASE if e["symbol"] == "p" else T_RELEASE
                end = e["endFrame"]-origin
                rows.append(dip(x[end-length:end]))
            dips.append(sum(rows)/len(rows))
        metrics[name] = dict(bendHz=measured, finalCents=[min(cents), max(cents)], meanDipDb=dips)
        print(name, metrics[name], flush=True)
        assert dips[1] < dips[0]
        for k in (10, 23, 30):
            first = states[k]["frame"]
            offset = first-origin
            body = dict(job["pcm"], startFrame=first, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[k], phonemes=events[k:], pcm=body)
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][-2]["pitch"] -= 2
    changed = encode(edited)
    modes = duet(root / "partial", prior=root / "after", source=changed)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    duet(root / "fresh", source=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified two singers, 18 aligned notes, bends, rests, releases, vibrato and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
