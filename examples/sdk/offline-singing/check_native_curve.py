"""Track the i to y change on two singers without substituting IPA."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_high_join import level
from check_mixed_curve import SUPPORT, phrase
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import run
from reuse import previous


def measure(x, split):
    # Compare H2 with H4, using the measured local pitch to center each window.
    path, fundamental, colour = [], [], []
    for ms in (-100, -48, -15, 0, 15, 48, 100):
        center = split+48*ms
        pitch = max(range(7850, 7951, 2), key=lambda p: level(x, center, p/100))
        path.append(pitch)
        fundamental.append(level(x, center, pitch/100))
        colour.append(level(x, center, pitch/100+12)-level(x, center, pitch/100+24))
    return dict(cents=path, f0Db=fundamental, contrastDb=colour)


def verify(root):
    source = phrase()
    (root / "mixed-bends.ostf").write_bytes(source)
    results = {}
    for name in ("extended", "compact-wide"):
        def save(label, data=source, join=True, prior=None):
            cmd = BASE+[name]+OPTIONS+SUPPORT+(["--curve-join"] if join else [])
            return run(data, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        control = name+"-control"
        save(control, join=False)
        modes = save(name, prior=control)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        old, raw, _ = previous(root / control, 0)
        job, pcm, states = previous(root / name, 0)
        for field in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert old[field] == job[field]
        assert [p["symbol"] for p in job["phonemes"][4:6]] == ["i", "y"]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        origin = job["pcm"]["startFrame"]
        split = 156000-origin
        x, y = samples(raw), samples(pcm)
        assert x[:split-1440] == y[:split-1440]
        compare(root / (name+"-ab.wav"), (x, y))
        a, b = measure(x, split), measure(y, split)
        print(name, a, b, flush=True)
        assert max(b["f0Db"])-min(b["f0Db"]) < 4
        assert b["f0Db"][3]-a["f0Db"][3] > 8
        assert b["contrastDb"][-1]-b["contrastDb"][0] > 10
        assert max(abs(b["contrastDb"][i]-a["contrastDb"][i]) for i in (0, -1)) < 1
        targets = (7880, 7890.4, 7897, 7900, 7901.5, 7904.8, 7910)
        assert max(abs(p-q) for p, q in zip(b["cents"], targets, strict=True)) < 6
        results[name] = dict(before=a, after=b)
        part = dict(job, resume=states[5], phonemes=job["phonemes"][5:],
                    pcm=dict(job["pcm"], startFrame=156000, frameCount=job["pcm"]["frameCount"]-split))
        result = render(part, job["capabilities"], PROFILES[name])
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[5:]
        edited = phrase(jump=1)
        modes = save(name+"-partial", edited, prior=name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        updated = previous(root / (name+"-partial"), 0)
        assert updated == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
        separate = render(updated[0], old["capabilities"], PROFILES[name])
        assert base64.b64decode(separate["audio"]) == updated[1]
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
