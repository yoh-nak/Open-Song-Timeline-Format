"""Measure a one-frame duration edit across the former tap thresholds."""
import base64
import json
from pathlib import Path
import struct
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_tap_carry import CARRY
from check_tap_r import SH, TAP, sky
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import run
from reuse import previous

SMOOTH = TAP + ["--tap-smooth"]


def phrase(midi):
    score = json.loads(sky(midi))
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[1]["duration"] = 916
    events[2].update(start=916, duration=44)
    return encode(score)


def probe(job, width):
    # Synthetic frame-domain stress case, with a common onset and vowel release.
    left, tap, vowel = job["phonemes"][1:4]
    cut = 60000-width
    events = [dict(left, startFrame=42000, endFrame=cut), dict(tap, startFrame=cut),
              dict(vowel, endFrame=69600)]
    shape = dict(job["pcm"], startFrame=42000, frameCount=27600)
    result = render(dict(job, phonemes=events, pcm=shape), job["capabilities"], EXTENDED)
    return struct.unpack("<18000h", base64.b64decode(result["audio"])[:36000])


def delta(job, width):
    a, b = probe(job, width-1), probe(job, width)
    return rms([x-y for x, y in zip(a[-4800:], b[-4800:])])


def verify(root):
    def save(label, data, engine=SMOOTH, prior=None):
        return run(data, root / label, SH, routes={"voice.lead": engine}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {}
    for name, midi, width in (("level", 64, 2208), ("rise", 66, 1728)):
        data = phrase(midi)
        (root / (name+".ostf")).write_bytes(data)
        old = name+"-step"
        save(old, data, CARRY)
        modes = save(name, data, prior=old)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        a, b = matched(root, (old, name)).values()
        job, pcm, states = previous(root / name, 0)
        control = previous(root / old, 0)[0]
        assert previous(root / old, 1)[1] == previous(root / name, 1)[1]
        for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "pcm", "tempos"):
            assert job[key] == control[key]
        start = 57800-job["pcm"]["startFrame"]
        assert a[:start-864] == b[:start-864] and a[start:start+2200] != b[start:start+2200]
        assert abs(pitch(b, start+7000)-440*2**((midi-69)/12)) < 1
        for i, frame in ((2, 57800), (3, 60000)):
            assert states[i]["frame"] == frame
            split = frame-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
            suffix = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            result = render(suffix, job["capabilities"], EXTENDED)
            assert base64.b64decode(result["audio"]) == pcm[2*split:]
            assert result["checkpoints"] == states[i:]
        before = delta(control, width)
        after = [delta(job, width+i) for i in (-1, 0, 1)]
        print(name, before, after, flush=True)
        assert max(after) < before*.04
        metrics[name] = dict(frame=width, before=before, after=after)
        for duration in (200, 6000):
            assert probe(control, duration) == probe(job, duration)
    bounds = {str(ms): delta(job, 48*ms) for ms in (6, 12, 20, 28, 52, 60, 220, 250)}
    print("bounds", bounds, flush=True)
    assert max(bounds.values()) < 150
    metrics["bounds"] = bounds
    modes = save("partial", phrase(66), prior="level")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "rise", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "rise/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified tap boundaries, protected short and long gates, resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
