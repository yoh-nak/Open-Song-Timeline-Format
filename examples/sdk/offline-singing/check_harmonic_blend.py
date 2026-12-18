"""Compare swept and blended formants during an authored high bend."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_high_join import level
from check_native_curve import measure
from check_mixed_curve import SUPPORT, phrase
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import run
from reuse import previous


def band(x, edge):
    levels = []
    for ms in range(-45, 16, 3):
        midi = 79+ms*(.002 if ms < 0 else .001)
        harmonics = [level(x, edge+ms*48, midi+12*math.log2(n)) for n in range(2, 6)]
        levels.append(10*math.log10(sum(10**(v/10) for v in harmonics)))
    return levels


def edge_change(x, edge):
    # A discontinuity in the extra upper bank creates a short third-difference
    # spike. Compare the switch and its two following differences to the prior 10 ms.
    def change(i):
        return abs(x[i]-3*x[i-1]+3*x[i-2]-x[i-3])
    return [max(change(i) for i in range(edge-480, edge-1)),
            max(change(i) for i in range(edge-1, edge+3))]


def evaluate(x, y, split):
    a, b = measure(x, split), measure(y, split)
    bands = [band(z, split) for z in (x, y)]
    spans = [max(row)-min(row) for row in bands]
    print("H2-H5 span dB", spans, flush=True)
    assert spans[1] < spans[0] and spans[1] < 2.5
    assert max(b["f0Db"])-min(b["f0Db"]) < 3
    assert abs(b["contrastDb"][-1]-b["contrastDb"][0]) > 10
    assert max(abs(b["contrastDb"][i]-a["contrastDb"][i]) for i in (0, -1)) < 1
    targets = (7880, 7890.4, 7897, 7900, 7901.5, 7904.8, 7910)
    assert max(abs(p-q) for p, q in zip(b["cents"], targets, strict=True)) < 6
    return dict(spanDb=spans, bandDb=bands, after=b)


def verify(root):
    source = phrase()
    (root / "mixed-bends.ostf").write_bytes(source)
    results = {}
    for name in ("extended", "compact-wide"):
        def save(label, data=source, join=True, prior=None):
            cmd = BASE+[name]+OPTIONS+SUPPORT+["--curve-join"]+(["--vowel-blend"] if join else [])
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
        assert max(map(abs, y)) < 32767
        compare(root / (name+"-ab.wav"), (x, y))
        results[name] = evaluate(x, y, split)
        prior, peak = edge_change(y, split)
        assert peak <= prior
        results[name]["edgeChange"] = [prior, peak]
        # Renderer-only reverse probe, independent of the authored lyrics.
        phones = list(job["phonemes"])
        phones[4], phones[5] = dict(phones[4], symbol="y"), dict(phones[5], symbol="i")
        reverse = [render(dict(req, phonemes=phones), req["capabilities"], PROFILES[name])
                   for req in (old, job)]
        u, v = [samples(base64.b64decode(r["audio"])) for r in reverse]
        results[name+"-reverse"] = evaluate(u, v, split)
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
        assert updated[1] != pcm
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
