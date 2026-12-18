"""Measure pitch inside voiced z with and without a pre-note glide."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_fricative_z import Z, wind
from check_legato import matched
from check_melisma import pitch
from check_voice_choices import encode
from continuous import EXTENDED, render
from negotiate import run
from reuse import previous

SLIDE = Z + ["--z-slide"]


def phrase(midi):
    score = json.loads(wind())
    clip = score["tracks"][0]["clips"][0]
    clip["vocalPerformances"][0]["pitchCurves"] = []
    clip["notes"][1]["pitch"] = midi
    return encode(score)


def contour(samples, start):
    # Two centered 31-sample moving averages suppress high-frequency friction
    # for period estimation only. The WAVs contain the unfiltered render.
    x = samples[start-600:start+9000]
    for _ in range(2):
        x = [sum(x[i-15:i+16])/31 for i in range(15, len(x)-15)]
    return [pitch(x, 540+48*t-480-72, 960) for t in TIMES]


TIMES = [14, 30, 45, 60, 76, 96, 155]


def verify(root):
    def save(label, data, engine=SLIDE, prior=None):
        return run(data, root / label, Z, routes={"voice.lead": engine}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    results = {}
    for name, midi in (("up", 66), ("down", 62)):
        source = phrase(midi)
        (root / (name+".ostf")).write_bytes(source)
        step = name+"-step"
        save(step, source, Z)
        modes = save(name, source, prior=step)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        old, new = matched(root, (step, name)).values()
        job, pcm, states = previous(root / name, 0)
        control = previous(root / step, 0)[0]
        for key in ("sourceSha256", "phonemes", "notes", "pitchCurves", "pcm", "tempos"):
            assert job[key] == control[key]
        assert previous(root / name, 1)[1] == previous(root / step, 1)[1]
        event = job["phonemes"][2]
        start = event["startFrame"]
        assert event["symbol"] == "z" and start == 54000 and event["endFrame"] == 60000
        split = start-job["pcm"]["startFrame"]
        assert old[:split] == new[:split]
        before, after = contour(old, split), contour(new, split)
        results[name] = dict(ms=TIMES, stepHz=before, slideHz=after)
        print(name, [round(v, 2) for v in before], [round(v, 2) for v in after], flush=True)
        target = 440*2**((midi-69)/12)
        assert all((b-a)*(midi-64) > 0 for a, b in zip(after[:5], after[1:6]))
        assert abs(after[0]-329.63) < 7 and abs(after[-1]-target) < 1
        assert abs(before[0]-target) < 5
        shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[2], pcm=shape, phonemes=job["phonemes"][2:])
        answer = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(answer["audio"]) == pcm[2*split:]
        assert answer["checkpoints"] == states[2:]
    (root / "measurements.json").write_bytes(encode(results))
    modes = save("partial", phrase(62), prior="up")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "down", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "down/mix.wav").read_bytes()
    save("curve", wind(), Z)
    save("protected", wind())
    assert (root / "curve/mix.wav").read_bytes() == (root / "protected/mix.wav").read_bytes()
    print("Verified both z resumes, authored curve, unchanged harmony and exact partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
