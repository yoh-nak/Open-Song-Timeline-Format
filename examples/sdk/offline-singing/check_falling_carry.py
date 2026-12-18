"""Compare wide downward carries in two native voices and an approved fallback."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from blind_phrase import encode, song, take
from check_carry_focus import sing
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_wind_sustain import track
from continuous import PROFILES, render
from reuse import previous

NAMES = ("extended", "compact", "compact-wide")


def descent():
    score = json.loads(song())
    notes = score["tracks"][0]["clips"][0]["notes"]
    notes[2]["pitch"], notes[3]["pitch"] = 76, 65
    return encode(score)


def prepare(root):
    data = descent()
    (root / "fall.ostf").write_bytes(data)
    prior = None
    for name in NAMES:
        dirs = [root / (name+"-"+mode) for mode in ("before", "after")]
        for dest, falling in zip(dirs, (False, True)):
            reports = sing(data, dest, name, "focus", prior, falling=falling)
            if prior:
                assert [r["mode"] for r in reports] == ["full", "reused"]
                assert previous(dest, 1) == previous(prior, 1)
            prior = dest
        for part in ("lead", "duet"):
            compare(root / f"{name}-{part}-ab.wav", [take(d, part) for d in dirs])


def measure(x, a, b):
    edge = 18000
    # Cover the entire extended slide with 10 ms steps from -90 through +30 ms.
    contour = track(x, edge-1440, b, a)+track(x, edge, b, a)[-3:]
    steps = [u-v for u, v in zip(contour, contour[1:])]
    # Fixed 12 ms windows avoid assuming the same glide duration in both renders.
    def level(t):
        at = edge+t*48-288
        energy = sum(v*v*(1-math.cos(math.tau*k/576)) for k, v in enumerate(x[at:at+576]))
        return 10*math.log10(energy/576/32768**2)
    levels = [level(t) for t in range(-90, 31, 5)]
    return dict(maxStep=max(map(abs, steps)), rangeDb=max(levels)-min(levels), contour=contour)


def probes(job, name):
    part = deepcopy(job)
    part["phonemes"] = part["phonemes"][:6]
    part["pcm"]["frameCount"] = 24000

    def pair(probe):
        out = []
        for enabled in (False, True):
            caps = dict(job["capabilities"], fallingCarry=enabled)
            result = render(probe, caps, PROFILES[name])
            out.append(samples(base64.b64decode(result["audio"])))
        return out

    rows = []
    for a, b in ((76, 69), (72, 65), (79, 69), (74, 67), (76, 72), (65, 58), (69, 76)):
        part["notes"][2]["midi"], part["notes"][3]["midi"] = a, b
        x, y = pair(part)
        if a-b <= 4 or a <= 67:
            assert x == y
            continue
        row = [measure(z, a, b) for z in (x, y)]
        assert row[1]["maxStep"] < row[0]["maxStep"]
        rows.append(dict(midi=[a, b], measures=row))
    part["notes"][2]["midi"], part["notes"][3]["midi"] = 76, 65
    for guard in ("curve", "short", "gap", "namespace"):
        probe = deepcopy(part)
        left, right = probe["phonemes"][3:5]
        if guard == "curve":
            probe["pitchCurves"] = [dict(probe["pitchCurves"][0], targetNoteId=right["resolvedNoteId"],
                                         points=[dict(frame=42000, value=15)])]
        elif guard == "short":
            probe["phonemes"][2]["endFrame"] = left["startFrame"] = 38160
        elif guard == "gap":
            left["endFrame"] -= 48
        else:
            right["namespace"] = "external"
        x, y = pair(probe)
        assert x == y, guard
    return rows


def verify(root):
    metrics = {}
    for name in NAMES:
        old, raw, _ = previous(root / (name+"-before"), 0)
        job, pcm, states = previous(root / (name+"-after"), 0)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "tempos", "pcm"):
            assert job[key] == old[key]
        assert job["capabilities"]["timing"]["lookaheadFrames"] >= 3456
        assert job["phonemes"][4]["startFrame"] == 42000
        assert job["phonemes"][5]["startFrame"] == 45600
        assert job["phonemes"][6]["startFrame"] == 48000
        x, y = samples(raw), samples(pcm)
        assert x[:12000] == y[:12000] and x[71520-24000:] == y[71520-24000:]
        assert max(map(abs, y)) < 32767
        rows = [measure(z, 76, 65) for z in (x, y)]
        print(name, [(r["maxStep"], r["rangeDb"]) for r in rows], flush=True)
        assert rows[1]["maxStep"] < .85*rows[0]["maxStep"]
        assert rows[1]["rangeDb"] < 2
        assert all(abs(r["contour"][0]-76) < .05 and abs(r["contour"][-1]-65) < .05 for r in rows)
        for k in (3, 4):
            reply = render(suffix(job, states[k], k), job["capabilities"], PROFILES[name])
            offset = states[k]["frame"]-job["pcm"]["startFrame"]
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
        metrics[name] = dict(join=rows, probes=probes(job, name))
    edited = json.loads(descent())
    edited["tracks"][0]["clips"][0]["notes"][16]["pitch"] += 1
    data = encode(edited)
    modes = sing(data, root / "partial", "extended", "focus", root / "extended-after", falling=True)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing(data, root / "fresh", "extended", "focus", falling=True)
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
