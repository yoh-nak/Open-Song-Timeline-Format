"""Compare gain-only upper sustains against the unchanged bilingual listening control."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from blind_phrase import command, encode, render_pair, song, take
from check_low_carry import levels
from check_nasal_n import amplitude
from check_palatal_flow import compare, samples
from check_wind_sustain import track
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from check_stop_ending import suffix
from wind_song import lead_choices


def supported(data, dest, name, prior=None, *, deep=False):
    lead = command(name, "lead", True)+["--upper-carry"]
    if deep:
        lead.append("--deep-carry")
    return run(data, dest, command("compact-wide", "lower", True),
               routes={"voice.lead": lead},
               voice_choices={"voice.lead": lead_choices(data)}, strict=True, mix=True, reuse=prior)


def prepare(root):
    data = song()
    (root / "ana.ostf").write_bytes(data)
    for name in ("extended", "compact"):
        before, after = root / (name+"-before"), root / (name+"-after")
        render_pair(data, before, name, True)
        modes = supported(data, after, name, before)
        assert [m["mode"] for m in modes] == ["full", "reused"]
        assert previous(before, 1) == previous(after, 1)
        compare(root / (name+"-duet-ab.wav"), [take(p, "duet") for p in (before, after)])


def harmonics(x, edge, hz=440):
    segment = x[edge+480:edge+2400]
    power = [amplitude(segment, hz*k)**2 for k in range(1, 9)]
    return 10*math.log10(sum(power[1:])/power[0])


def span(x, edge, a, b):
    values = levels(x, edge, a, b)
    return max(values)-min(values)


def normalized_track(x, edge, arrival=69):
    """Remove slow amplitude changes before comparing the same local periods."""
    y = list(x)
    for i in range(edge-3600, edge+2160):
        energy = sum(v*v for v in x[i-120:i+120])
        y[i] = x[i]/math.sqrt(max(1, energy))
    return track(y, edge, 65, arrival)


def sweep(job, old, name):
    part = deepcopy(job)
    part["phonemes"] = part["phonemes"][:6]
    part["pcm"]["frameCount"] = 24000
    rows = []
    for a, b in ((53, 57), (65, 65), (69, 65), (60, 69), (62, 67), (65, 67), (65, 68),
                 (65, 69), (65, 70), (65, 71), (65, 72), (67, 69), (67, 72), (69, 72), (69, 76)):
        part["notes"][2]["midi"] = a
        part["notes"][3]["midi"] = b
        pair = []
        for caps in (old, job["capabilities"]):
            result = render(part, caps, PROFILES[name])
            pair.append(samples(base64.b64decode(result["audio"])))
        ranges = [span(x, 18000, a, b) for x in pair]
        if pair[0] != pair[1]:
            assert ranges[1] < ranges[0] and a < b
        if a >= b or b in (57, 76):
            assert pair[0] == pair[1]
        rows.append(dict(midi=[a, b], rangeDb=ranges, changed=pair[0] != pair[1]))
    return rows


def verify(root):
    metrics = {}
    for name in ("extended", "compact"):
        old, raw, baseline = previous(root / (name+"-before"), 0)
        job, pcm, states = previous(root / (name+"-after"), 0)
        for field in ("sourceSha256", "units", "notes", "phonemes", "tempos", "pitchCurves", "pcm"):
            assert old[field] == job[field]
        assert old["capabilities"]["timing"] == job["capabilities"]["timing"]
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), [x, y])
        edge = 42000-job["pcm"]["startFrame"]
        assert x[:edge-2304+1] == y[:edge-2304+1] and x[edge+2880-1:] == y[edge+2880-1:]
        assert max(map(abs, y)) < 32767
        ranges = [span(z, edge, 65, 69) for z in (x, y)]
        ratios = [harmonics(z, edge) for z in (x, y)]
        traces = [track(z, edge, 65, 69) for z in (x, y)]
        cents = 100*max(abs(a-b) for a, b in zip(*traces))
        left, right = [normalized_track(z, edge) for z in (x, y)]
        normalized = 100*max(abs(a-b) for a, b in zip(left, right))
        print(name, ranges, ratios, cents, normalized, flush=True)
        assert normalized < .1
        assert ranges[1] < 1.7 < ranges[0] and abs(ratios[0]-ratios[1]) < .01
        # During the slide the period estimator weights loud cycles more
        # strongly. Check the actual zero crossings and oscillator phase too.
        assert all((a > 0)-(a < 0) == (b > 0)-(b < 0) for a, b in zip(x, y))
        assert all(base64.b64decode(a["state"])[:8] == base64.b64decode(b["state"])[:8]
                   for a, b in zip(baseline, states, strict=True))
        assert max(abs(t[-1]-69) for t in traces) < .01
        assert max(abs(a-b) for a, b in zip(traces[0][-3:], traces[1][-3:])) < .001
        result = render(suffix(job, states[4], 4), job["capabilities"], PROFILES[name])
        assert base64.b64decode(result["audio"]) == pcm[2*edge:]
        assert result["checkpoints"] == states[4:]
        # The earlier /a/ needs no lift in either register. Both modes
        # must agree on the serialized zero, not only the resulting PCM.
        caps = job["capabilities"]
        fmt = caps["range"]["stateFormat"].replace("+upper-carry/1", "+low-carry/1+upper-carry/1")
        both = dict(caps, range=dict(caps["range"], stateFormat=fmt))
        combined = render(job, both, PROFILES[name])
        assert base64.b64decode(combined["audio"]) == pcm and combined["checkpoints"] == states
        metrics[name] = dict(rangeDb=ranges, harmonicsDb=ratios, maxPitchDeltaCents=cents,
                             normalizedDeltaCents=normalized,
                             sweep=sweep(job, old["capabilities"], name))
    edited = json.loads(song())
    edited["tracks"][0]["clips"][0]["notes"][16]["pitch"] += 1
    changed = encode(edited)
    modes = supported(changed, root / "partial", "extended", root / "extended-after")
    assert [m["mode"] for m in modes] == ["partial", "reused"]
    supported(changed, root / "fresh", "extended")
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
