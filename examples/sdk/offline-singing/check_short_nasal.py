"""Short m/n with receiving notes displaced by a semitone."""
import base64
from copy import deepcopy
from pathlib import Path
import sys
import tempfile

from check_palatal_flow import compare, samples
from check_short_tap import contour, stream
from check_tap_curve import BENT, SMOOTH, bent, verify_edits
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def check(root):
    data = bent(stream("さめたなら", "サメタナラ", ("sa", "me", "ta", "na", "ɾa"),
                       (56, 36, 48, 32, 48, 0)), 32)
    (root / "short.ostf").write_bytes(data)
    candidate = BENT + ["--nasal-curve"]

    def save(label, cmd, source=data, prior=None):
        return run(source, root / label, SMOOTH, routes={"voice.lead": cmd}, strict=True, mix=True,
                   reuse=root / prior if prior else None)

    results = {}
    for name, label in (("extended", "after"), ("compact-wide", "wide")):
        save(label, [name if arg == "extended" else arg for arg in candidate],
             prior="after" if label == "wide" else None)
        job, pcm, _ = previous(root / label, 0)
        assert previous(root / label, 1)[1] == previous(root / "after", 1)[1]
        # Reconstruct the previous engine's initial state without reusing checkpoints.
        old = deepcopy(job)
        caps = old["capabilities"]
        caps.pop("nasalEntry")
        caps["engineId"] = caps["engineId"].replace("-nasalclose2-", "-nasalclose-")
        caps.pop("nasalFlow")
        caps["engineId"] = caps["engineId"].replace("-nasalblend2-", "-nasalblend-")
        fmt = caps["range"]["stateFormat"]
        assert fmt.endswith("+nasal-curve/2")
        caps["range"]["stateFormat"] = fmt[:-1]+"1"
        caps.pop("nasalRestPitch")
        caps.pop("wideNasalSlide")
        caps.pop("fullShortNasalSlide")
        caps.pop("briefNasalLevel")
        caps.pop("nasalCycleLevel")
        caps["engineId"] = caps["engineId"].replace("-nasalcurve5-restpitch/", "-nasalcurve/")
        x = samples(base64.b64decode(render(old, caps, PROFILES[name])["audio"]))
        y = samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        results[name] = []
        for i, start, end, target in ((2, 35100, 36000, 69), (6, 46400, 48000, 64)):
            event = job["phonemes"][i]
            assert (event["startFrame"], event["endFrame"]) == (start, end)
            a, b = start-origin, end-origin
            before, after = contour(x, a, b), contour(y, a, b)
            print(name, i, before, after, flush=True)
            assert abs(after[1]-after[0]) < .6
            assert abs(after[3]-66.5) < .8
            assert abs(after[5]-target) < .4 and abs(after[6]-target) < .25
            assert all((q-p)*(target-66.5) > 0 for p, q in zip(after[1:5], after[2:6]))
            results[name].append(dict(frames=b-a, before=before, after=after))
        # The same transition must also work without any departing curve.
        plain = deepcopy(job)
        for curve in plain["pitchCurves"]:
            for point in curve["points"]:
                point["value"] = 0
        flat = render(plain, job["capabilities"], PROFILES[name])
        omitted = render(dict(plain, pitchCurves=[]), job["capabilities"], PROFILES[name])
        assert flat["audio"] == omitted["audio"]
    verify_edits(root, data, save, candidate)
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
