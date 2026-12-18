"""Measure short-window RMS changes on both sides of a voiced fricative."""
import base64
import math
from pathlib import Path
import sys
import tempfile

from check_fricative_z import kaza
from check_join import rms
from check_mapping import COMPACT
from check_legato import matched
from check_sibilant import band_share
from check_voice_choices import encode
from check_z_slide import SLIDE, contour, phrase
from continuous import EXTENDED, render
from negotiate import run
from reuse import previous

BLEND = SLIDE + ["--z-blend"]


def levels(x, split):
    # Adjacent non-overlapping 5 ms windows aligned to the z onset.
    trace = [20*math.log10(rms(x[i:i+240])/32768)
             for i in range(split-1440, split+7440, 240)]
    def jump(values):
        return max(abs(a-b) for a, b in zip(values, values[1:]))

    def sliding_peak(center):
        # Repeat with a 1 ms stride to cover all five window alignments.
        db = [20*math.log10(rms(x[i:i+240])/32768)
              for i in range(center-1440, center+1201, 48)]
        return max(abs(a-b) for a, b in zip(db, db[5:]))

    return dict(attack=jump(trace[:12]), release=jump(trace[-12:]), dbfs=trace,
                slidingAttack=sliding_peak(split), slidingRelease=sliding_peak(split+6000))


def verify(root):
    def save(label, data, engine=BLEND, prior=None):
        return run(data, root / label, SLIDE, routes={"voice.lead": engine}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    results = {}
    for name, midi in (("up", 66), ("down", 62)):
        source = phrase(midi)
        (root / (name+".ostf")).write_bytes(source)
        step = name+"-control"
        save(step, source, SLIDE)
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
        assert old[:split-864] == new[:split-864]
        assert old[split+1056:split+4464] == new[split+1056:split+4464]
        assert old[split+6000:] == new[split+6000:]
        before, after = levels(old, split), levels(new, split)
        print(name, [(k, round(before[k], 2), round(after[k], 2)) for k in ("attack", "release")],
              [round(v, 1) for v in after["dbfs"]], flush=True)
        for key in ("attack", "release"):
            assert after[key] < before[key] and after[key] < 3
        for key in ("slidingAttack", "slidingRelease"):
            assert after[key] < before[key]
        high = band_share(new[split+2400:split+3360])
        assert high > .05
        hz = contour(new, split)
        assert abs(hz[-1]-440*2**((midi-69)/12)) < 1
        assert all((b-a)*(midi-64) > 0 for a, b in zip(hz[:5], hz[1:6]))
        results[name] = dict(control=before, blend=after, highShare=high, hz=hz)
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
    compact = COMPACT + ["--glottal", "--velar-k", "--fricative-z", "--z-blend"]
    save("short", kaza(4), compact)
    job, pcm, states = previous(root / "short", 0)
    assert job["phonemes"][2]["startFrame"] == 77800
    assert job["phonemes"][3]["startFrame"] == 78000
    assert job["capabilities"]["range"]["stateFormat"].endswith("+z-blend/1")
    print("Verified unchanged friction core, vowel, harmony, exact resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
