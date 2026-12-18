"""Compare semivowel level reversals without losing the j versus w contrast."""
import base64
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_palatal_k import front_ratio
from check_semivowels import ALVEOLAR, BOTH, FLAGS, SMOOTH, breeze, pair
from check_voice_choices import encode
from continuous import EXTENDED, PROFILES, SEMIVOWEL_FRAMES, render
from negotiate import run
from reuse import previous


def excess(samples, edge, span):
    windows = [20*math.log10(rms(samples[i:i+480])/32768)
               for i in range(edge-span, edge, 240)]
    return sum(abs(a-b) for a, b in zip(windows, windows[1:]))-abs(windows[-1]-windows[0])


def verify(root):
    def save(label, data, cmd, prior=None):
        return run(data, root / label, ALVEOLAR, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    phrase = SMOOTH+FLAGS
    small = phrase.copy()
    small[small.index("extended")] = "compact"
    cases = {"kaya": (pair("j"), BOTH), "kawa": (pair("w"), BOTH),
             "breeze": (breeze(), phrase), "compact": (breeze(), small)}
    metrics = {}
    for name, (data, cmd) in cases.items():
        old = name+"-sweep"
        (root / (name+".ostf")).write_bytes(data)
        save(old, data, cmd)
        modes = save(name, data, cmd+["--glide-balance"], old)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        a, b = matched(root, (old, name)).values()
        job, pcm, states = previous(root / name, 0)
        control = previous(root / old, 0)[0]
        for key in ("sourceSha256", "units", "notes", "pitchCurves", "phonemes", "tempos", "pcm"):
            assert job[key] == control[key]
        assert previous(root / name, 1)[1] == previous(root / old, 1)[1]
        assert max(map(abs, b)) < 32767
        profile = PROFILES["compact" if name == "compact" else "extended"]
        metrics[name] = {}
        for i, e in enumerate(job["phonemes"]):
            if e["symbol"] not in ("j", "w"):
                continue
            frame = e["endFrame"]
            split = frame-job["pcm"]["startFrame"]
            span = min(SEMIVOWEL_FRAMES, (frame-e["startFrame"])*3//4)
            before, after = (excess(x, split, span) for x in (a, b))
            print(name, e["symbol"], before, after, flush=True)
            metrics[name][e["symbol"]] = [before, after]
            assert after < .6*before
            assert all(rms(b[k:k+480]) > 100 for k in range(split-span, split, 240))
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-split)
            suffix = dict(job, resume=states[i+1], pcm=shape, phonemes=job["phonemes"][i+1:])
            result = render(suffix, job["capabilities"], profile)
            assert base64.b64decode(result["audio"]) == pcm[2*split:]
            assert result["checkpoints"] == states[i+1:]
            if name in ("kaya", "kawa"):
                assert a[:split-span] == b[:split-span]
                metrics[name]["earlyDb"] = front_ratio(b, split-6000)
                assert abs(pitch(b, split+4800)-349.23) < .5
                assert abs(front_ratio(a, split+2400)-front_ratio(b, split+2400)) < .5
                # A 200-frame glide and a gap must retain the original path.
                for width, gap in ((200, 0), (6000, 1)):
                    phones = [dict(e, startFrame=frame-width-gap, endFrame=frame-gap),
                              dict(job["phonemes"][i+1], endFrame=frame+9600)]
                    body = dict(job["pcm"], startFrame=frame-width-gap, frameCount=width+gap+9600)
                    trial = dict(job, pcm=body, phonemes=phones)
                    outputs = [render(dict(trial, capabilities=c), c, EXTENDED)["audio"]
                               for c in (job["capabilities"], control["capabilities"])]
                    assert outputs[0] == outputs[1]
    assert metrics["kaya"]["earlyDb"]-metrics["kawa"]["earlyDb"] > 20
    modes = save("partial", pair("w"), BOTH+["--glide-balance"], "kaya")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    assert previous(root / "partial", 0) == previous(root / "kawa", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "kawa/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified glide balance, harmonic contrast, short and gapped gates, resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
