"""Measure level reversals while native i changes to y on a pitch slide."""
import base64
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_mixed_entries import frequency
from check_reentry_slide import phrase
from check_voice_choices import encode
from continuous import EXTENDED, render
from mixed_entries import FULL
from negotiate import run
from reuse import previous

SWEEP = FULL + ["--syllable-slide"]
BLEND = SWEEP + ["--vowel-blend"]
TIMES = list(range(-35, 6, 5))


def levels(x, split):
    db = [20*math.log10(rms(x[split+t*48-240:split+t*48+240])/32768) for t in TIMES]
    # Ignore the net change between vowels. Count only reversals in level.
    excess = sum(abs(a-b) for a, b in zip(db, db[1:]))-abs(db[-1]-db[0])
    return dict(dbfs=db, excessDb=excess)


def verify(root):
    def save(label, data, cmd=BLEND, prior=None):
        return run(data, root / label, FULL, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {"ms": TIMES}
    for name, midi in (("down", 71), ("up", 73)):
        data = phrase(midi)
        (root / (name+".ostf")).write_bytes(data)
        old = name+"-sweep"
        save(old, data, SWEEP)
        modes = save(name, data, prior=old)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        a, b = matched(root, (old, name)).values()
        job, pcm, states = previous(root / name, 0)
        control = previous(root / old, 0)[0]
        assert previous(root / name, 1)[1] == previous(root / old, 1)[1]
        for key in ("sourceSha256", "notes", "phonemes", "units", "pitchCurves", "pcm", "tempos"):
            assert job[key] == control[key]
        assert [e["symbol"] for e in job["phonemes"][4:]] == ["i", "y", "ɛ"]
        assert states[5]["frame"] == 156000
        split = 156000-job["pcm"]["startFrame"]
        assert a[:split-1440] == b[:split-1440]
        before, after = levels(a, split), levels(b, split)
        print(name, before, after, flush=True)
        assert after["excessDb"] < .5*before["excessDb"]
        assert min(after["dbfs"]) > min(before["dbfs"])-1
        assert max(map(abs, b)) < 32767
        for offset, target in ((-4800, 523.25), (4800, 440*2**((midi-69)/12))):
            assert abs(frequency(b, split+offset, target)-target) < 1
        next_split = states[6]["frame"]-job["pcm"]["startFrame"]
        second = [levels(x, next_split) for x in (a, b)]
        assert second[1]["excessDb"] < .5*second[0]["excessDb"]
        metrics[name] = dict(sweep=before, blend=after, nextSweep=second[0], nextBlend=second[1])
        for i in (5, 6):
            frame = states[i]["frame"]
            offset = frame-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-offset)
            suffix = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            result = render(suffix, job["capabilities"], EXTENDED)
            assert base64.b64decode(result["audio"]) == pcm[2*offset:]
            assert result["checkpoints"] == states[i:]
    modes = save("partial", phrase(73), prior="down")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "up", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "up/mix.wav").read_bytes()
    # Equal vowels, a gap, short gates and private namespaces keep the old path.
    left, right = job["phonemes"][4:6]
    for fields in (dict(symbol="i"), dict(startFrame=156001), dict(endFrame=156600), dict(namespace="private")):
        pair = [dict(left, startFrame=146400), dict(right, endFrame=165600) | fields]
        shape = dict(job["pcm"], startFrame=146400, frameCount=pair[-1]["endFrame"]-146400)
        trial = dict(job, pcm=shape, phonemes=pair)
        outputs = [render(dict(trial, capabilities=caps), caps, EXTENDED)["audio"]
                   for caps in (control["capabilities"], job["capabilities"])]
        assert outputs[0] == outputs[1]
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified pitch, four resumes, unchanged harmony, partial mix and excluded joins")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
