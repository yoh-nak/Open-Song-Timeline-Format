"""Track PCM pitch across two mapped vowels on a marked lyric boundary."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_mapping import SCORE
from check_voice_choices import encode
from continuous import COMPACT, REENTRY_HALF, render
from mixed_entries import sing
from reuse import previous

TIMES = (-36, -18, -9, 0, 9, 18, 36)


def contour(x, split, lags=range(78, 109)):
    # Maximum normalized correlation over a 10 ms window centered on each sample time.
    def estimate(t):
        center = split+t*48
        def corr(lag):
            start = center-240-lag//2
            a, b = x[start:start+480], x[start+lag:start+lag+480]
            return sum(p*q for p, q in zip(a, b))/(480*rms(a)*rms(b))
        values = {lag: corr(lag) for lag in lags}
        lag = max(values, key=values.get)
        left, peak, right = [values[i] for i in (lag-1, lag, lag+1)]
        return 48000/(lag+.5*(left-right)/(left-2*peak+right))
    return [estimate(t) for t in TIMES]


def phrase(midi):
    score = json.loads(SCORE)
    clip = score["tracks"][0]["clips"][0]
    clip["vocalPerformances"][0]["phonemeEvents"][1]["duration"] -= 120
    clip["notes"][3]["pitch"] = midi
    return encode(score)


def verify(root):
    metrics = {"ms": TIMES}
    for label, midi in (("down", 71), ("up", 73)):
        data = phrase(midi)
        (root / (label+".ostf")).write_bytes(data)
        step = label+"-step"
        before = sing(data, root / step)
        after = sing(data, root / label, root / step, slide=True)
        assert [r["mode"] for r in after] == ["full", "reused"]
        assert before[0]["ipaDecisions"] == after[0]["ipaDecisions"]
        assert previous(root / step, 1)[1] == previous(root / label, 1)[1]
        job, pcm, states = previous(root / label, 0)
        old = previous(root / step, 0)[0]
        for key in ("sourceSha256", "notes", "phonemes", "units", "pitchCurves", "pcm", "tempos"):
            assert job[key] == old[key]
        a, b = matched(root, (step, label)).values()
        frame = states[5]["frame"]
        assert frame == 156000
        split = frame-job["pcm"]["startFrame"]
        assert a[:split-REENTRY_HALF] == b[:split-REENTRY_HALF]
        assert 100 < rms(b[split:split+192]) < .65*rms(b[split-2400:split-2208])
        x, y = contour(a, split), contour(b, split)
        metrics[label] = dict(stepHz=x, slideHz=y)
        print(label, [round(f, 2) for f in x], [round(f, 2) for f in y], flush=True)
        assert all((q-p)*(midi-72) > 0 for p, q in zip(y, y[1:]))
        assert abs(y[0]-523.25) < 1 and abs(y[-1]-440*2**((midi-69)/12)) < 1
        assert abs(y[4]-y[2]) < .75*abs(x[4]-x[2])
        shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[5], pcm=shape, phonemes=job["phonemes"][5:])
        answer = render(suffix, job["capabilities"], COMPACT)
        assert base64.b64decode(answer["audio"]) == pcm[2*split:]
        assert answer["checkpoints"] == states[5:]
    modes = sing(phrase(73), root / "partial", root / "down", slide=True)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "up", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "up/mix.wav").read_bytes()
    for i in (2, 3):
        note = job["notes"][i]
        curve = dict(job["pitchCurves"][0], id="authored", targetNoteId=note["id"],
                     points=[dict(frame=note["startFrame"], value=15), dict(frame=note["endFrame"], value=-20)])
        trial = dict(job, pitchCurves=job["pitchCurves"]+[curve])
        outputs = [render(dict(trial, capabilities=caps), caps, COMPACT)["audio"]
                   for caps in (old["capabilities"], job["capabilities"])]
        assert outputs[0] == outputs[1]
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified voiced dip, two resumes, authored curves on either side and exact partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
