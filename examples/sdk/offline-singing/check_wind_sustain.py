"""Measure two explicit long vowels across lyric units in the wind duet."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_blue_sky import matched_mix
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, render
from reuse import previous
from wind_song import encode, sing, wind, wind_sustains


def track(x, edge, low, high):
    """Local period fit centered on each measurement, bounded to this score."""
    def hz(n):
        return 440*2**((n-69)/12)

    lo, hi = round(48000/hz(high))-10, round(48000/hz(low))+12

    def estimate(center):
        def error(k):
            t = center-336-k//2
            return sum((x[p]-x[p+k])**2 for p in range(t, t+672))
        k = min(range(lo, hi), key=error)
        assert lo < k < hi-1
        a, b, c = [error(lag) for lag in (k-1, k, k+1)]
        return 69+12*math.log2(48000/(k+.5*(a-c)/(a-2*b+c))/440)

    return [estimate(edge+48*t) for t in range(-60, 31, 10)]


def verify(root):
    source = wind()
    (root / "wind.ostf").write_bytes(source)
    changed = json.loads(source)
    events = changed["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[2]["symbol"] = "u"
    events[5]["start"] += 1
    assert wind_sustains(encode(changed))["voice.lead"] == []
    sing(source, root / "before", "extended")
    modes = sing(source, root / "after", "extended", root / "before", sustain=True)
    assert [m["mode"] for m in modes] == ["full", "full"]
    matched_mix(root)
    metrics = {}
    for i, profile in enumerate(("extended", "compact-wide")):
        old, raw, _ = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert old[key] == job[key]
        x, y = samples(raw), samples(pcm)
        compare(root / (profile+"-ab.wav"), [x, y])
        origin = job["pcm"]["startFrame"]
        # The 50–80 ms onset reference includes the first 3 ms of the slide.
        onset = 24000-origin
        slide = 30000-origin-2304
        assert x[:onset] == y[:onset]
        assert max(abs(u-v) for u, v in zip(x[onset:slide], y[onset:slide])) <= 1
        assert x[onset+2880:slide] == y[onset+2880:slide]
        rows = metrics[profile] = []
        for n, k, frame in ((0, 2, 30000), (2, 5, 42000)):
            edge = frame-origin
            assert job["phonemes"][k]["startFrame"] == frame
            a, b = [note["midi"] for note in job["notes"][n:n+2]]
            traces = [track(z, edge, a, b) for z in (x, y)]
            steps = [max(abs(v-u) for u, v in zip(t, t[1:])) for t in traces]
            levels = [[db(z, edge+t*48, 960) for t in range(-60, 40, 20)] for z in (x, y)]
            print(profile, frame, steps, levels[1], flush=True)
            assert steps[1] < .65*steps[0]
            assert abs(traces[1][0]-a) < .05 and abs(traces[1][-1]-b) < .05
            assert max(levels[1])-min(levels[1]) < 1.5
            rows.append(dict(frame=frame, midi=traces, maxStep=steps, dbfs=levels))
            part = suffix(job, states[k], k)
            result = render(part, job["capabilities"], PROFILES[profile])
            assert base64.b64decode(result["audio"]) == pcm[2*edge:]
            assert result["checkpoints"] == states[k:]
    for name in ("compact", "compact-wide"):
        reports = sing(source, root / name, name, root / "after", sustain=True)
        assert [r["mode"] for r in reports] == ["full", "reused"]
        assert previous(root / name, 1) == previous(root / "after", 1)
        job, raw, _ = previous(root / name, 0)
        assert job["phonemes"][2]["symbol"] == ("u" if name == "compact" else "ɯ")
        for edge, a, b in ((8400, 62, 65), (20400, 64, 65)):
            t = track(samples(raw), edge, a, b)
            assert max(abs(v-u) for u, v in zip(t, t[1:])) < .4*(b-a)
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][11]["pitch"] -= 2
    data = encode(edited)
    modes = sing(data, root / "partial", "extended", root / "after", sustain=True)
    assert [m["mode"] for m in modes] == ["partial", "reused"]
    sing(data, root / "fresh", "extended", sustain=True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
