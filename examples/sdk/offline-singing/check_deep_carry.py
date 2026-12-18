"""Compare large F4 to C5 dips with identical score, timing and lower stem."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from blind_phrase import encode, song, take
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_upper_carry import harmonics, normalized_track, span, supported, sweep
from check_wind_sustain import track
from continuous import PROFILES, render
from reuse import previous


def high_song():
    score = json.loads(song())
    score["tracks"][0]["clips"][0]["notes"][3]["pitch"] = 72
    return encode(score)


def prepare(root):
    data = high_song()
    (root / "high.ostf").write_bytes(data)
    for name in ("extended", "compact"):
        before, after = root / (name+"-before"), root / (name+"-after")
        supported(data, before, name)
        modes = supported(data, after, name, before, deep=True)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        assert previous(before, 1) == previous(after, 1)
        compare(root / (name+"-duet-ab.wav"), [take(p, "duet") for p in (before, after)])


def sustained(job, states, name):
    # Renderer-only frame probe, separate from the unmodified score checks.
    part = deepcopy(suffix(job, states[4], 4))
    part["phonemes"] = part["phonemes"][:1]
    part["phonemes"][0]["endFrame"] = part["notes"][3]["endFrame"] = 56400
    part["pcm"]["frameCount"] = 14400
    result = render(part, job["capabilities"], PROFILES[name])
    return samples(base64.b64decode(result["audio"]))


def check_return(old, baseline, job, states, name):
    before, after = sustained(old, baseline, name), sustained(job, states, name)
    assert before[8640:] == after[8640:] and max(map(abs, after)) < 32767
    windows = [db(after, t*48, 960) for t in range(0, 180, 20)]
    largest = max(abs(a-b) for a, b in zip(windows, windows[1:]))
    assert largest < 1.2
    return dict(levelDbfs=windows, maxStepDb=largest)


def verify(root):
    metrics = {}
    for name in ("extended", "compact"):
        old, raw, baseline = previous(root / (name+"-before"), 0)
        job, pcm, states = previous(root / (name+"-after"), 0)
        for field in ("sourceSha256", "units", "notes", "phonemes", "tempos", "pitchCurves", "pcm"):
            assert old[field] == job[field]
        caps = job["capabilities"]
        assert caps["range"]["stateFormat"].endswith("+upper-carry/2")
        assert old["capabilities"]["timing"] == caps["timing"]
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), [x, y])
        edge = 42000-job["pcm"]["startFrame"]
        assert x[:edge-2304+1] == y[:edge-2304+1] and x[edge+3600-1:] == y[edge+3600-1:]
        assert max(map(abs, y)) < 32767
        ranges = [span(z, edge, 65, 72) for z in (x, y)]
        ratios = [harmonics(z, edge, 440*2**.25) for z in (x, y)]
        left, right = [normalized_track(z, edge, 72) for z in (x, y)]
        normalized = 100*max(abs(a-b) for a, b in zip(left, right))
        traces = [track(z, edge, 65, 72) for z in (x, y)]
        cents = 100*max(abs(a-b) for a, b in zip(*traces))
        print(name, ranges, ratios, cents, normalized, flush=True)
        assert ranges[1] < 3 < ranges[0] and abs(ratios[0]-ratios[1]) < .02
        assert normalized < 1 and max(abs(t[-1]-72) for t in traces) < .01
        assert all((a > 0)-(a < 0) == (b > 0)-(b < 0) for a, b in zip(x, y))
        assert all(a == b for i, (a, b) in enumerate(zip(baseline, states, strict=True)) if i != 4)
        result = render(suffix(job, states[4], 4), caps, PROFILES[name])
        assert base64.b64decode(result["audio"]) == pcm[2*edge:]
        assert result["checkpoints"] == states[4:]
        metrics[name] = dict(rangeDb=ranges, harmonicsDb=ratios, maxPitchDeltaCents=cents,
                             normalizedDeltaCents=normalized,
                             sustained=check_return(old, baseline, job, states, name),
                             sweep=sweep(job, old["capabilities"], name))
    edited = json.loads(high_song())
    edited["tracks"][0]["clips"][0]["notes"][16]["pitch"] += 1
    data = encode(edited)
    modes = supported(data, root / "partial", "extended", root / "extended-after", deep=True)
    assert [m["mode"] for m in modes] == ["partial", "reused"]
    supported(data, root / "fresh", "extended", deep=True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        prepare(folder)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            prepare(Path(folder))
            verify(Path(folder))
