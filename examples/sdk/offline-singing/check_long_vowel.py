"""Measure two marked vowel carries in the Japanese/French duet."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_blue_sky import matched_mix
from check_join import rms
from check_palatal_flow import compare, samples
from continuous import PROFILES, _legato, render
from negotiate import run
from reuse import previous
from wind_song import encode, lead_choices, singer, wind

TIMES = (-60, -36, -24, -12, 12)


def connected(name, part):
    command = singer(name)
    for i in (0, 2):
        command += ["--carry-vowel", f"{part}.n{i}.p1", f"{part}.n{i+1}.p0"]
    return command


def contour(x, edge, first, last):
    # Normalized correlation over 12 ms, searching around both notes.
    def estimate(center):
        def correlation(lag):
            start = center-288-lag//2
            a, b = x[start:start+576], x[start+lag:start+lag+576]
            return sum(v*w for v, w in zip(a, b))/(576*rms(a)*rms(b))
        lo = int(48000/max(first, last)*.9)
        hi = int(48000/min(first, last)*1.1)
        corr = {k: correlation(k) for k in range(lo-1, hi+2)}
        lag = max(range(lo, hi+1), key=corr.get)
        a, b, c = (corr[k] for k in (lag-1, lag, lag+1))
        return 48000/(lag+.5*(a-c)/(a-2*b+c))
    return [estimate(edge+48*t) for t in TIMES]


def verify(root):
    data = wind()
    (root / "wind.ostf").write_bytes(data)

    def save(label, name="extended", source=data, prior=None, enabled=True):
        cmd = connected if enabled else lambda profile, part: singer(profile)
        return run(source, root / label, cmd("compact-wide", "lower"),
                   routes={"voice.lead": cmd(name, "lead")}, strict=True, mix=True,
                   voice_choices={"voice.lead": lead_choices(source)}, reuse=root / prior if prior else None)

    save("before", enabled=False)
    assert [r["mode"] for r in save("after", prior="before")] == ["full", "full"]
    save("limited", "compact", enabled=False)
    switched = save("switched", "compact", prior="after")
    assert [r["mode"] for r in switched] == ["full", "reused"]
    assert previous(root / "after", 1) == previous(root / "switched", 1)
    matched_mix(root)
    results = {}
    for i, name, a, b in ((0, "extended", "before", "after"), (1, "compact-wide", "before", "after"),
                           (0, "compact", "limited", "switched")):
        job, pcm, states = previous(root / b, i)
        old, raw, _ = previous(root / a, i)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pitchCurves", "pcm"):
            assert job[key] == old[key]
        x, y = samples(raw), samples(pcm)
        origin = job["pcm"]["startFrame"]
        assert x[:30000-origin-2304] == y[:30000-origin-2304] and x != y
        compare(root / (name+"-ab.wav"), (x, y))
        notes = {n["id"]: n for n in job["notes"]}
        results[name] = []
        for j, split in ((1, 30000), (4, 42000)):
            left, right = job["phonemes"][j:j+2]
            assert left["endFrame"] == right["startFrame"] == split
            assert left["symbol"] == right["symbol"] == ("u" if name == "compact" else "ɯ")
            assert _legato(left, right, notes, {}) == (0, 0)
            assert _legato(left, right, notes, {}, carry=True)[0] == 2304
            for other in (dict(right, symbol="a"), dict(right, startFrame=split+1),
                          dict(right, namespace="local"), dict(right, endFrame=split+100)):
                assert _legato(left, other, notes, {}, carry=True) == (0, 0)
            for e in (left, right):
                assert _legato(left, right, notes, {e["resolvedNoteId"]: {}}, carry=True) == (0, 0)
            hz = [440*2**((notes[e["resolvedNoteId"]]["midi"]-69)/12) for e in (left, right)]
            edge = split-origin
            before, after = [contour(z, edge, *hz) for z in (x, y)]
            print(name, split, [[round(v, 2) for v in row] for row in (before, after)], flush=True)
            assert all(p < q for p, q in zip(after, after[1:]))
            assert abs(after[0]-hz[0]) < .5 and abs(after[-1]-hz[1]) < .5
            assert abs(1200*math.log2(after[2]/math.sqrt(hz[0]*hz[1]))) < 20
            assert max(q-p for p, q in zip(after, after[1:])) < .6*(before[-1]-before[-2])
            spans = []
            for z in (x, y):
                levels = [rms(z[k:k+480]) for k in range(edge-2880, edge+961, 240)]
                spans.append(20*math.log10(max(levels)/min(levels)))
            assert spans[1] < 2 and max(map(abs, y)) < 32767
            results[name].append(dict(frame=split, beforeHz=before, afterHz=after, rangeDb=spans))
            first = states[j+1]["frame"]
            offset = first-origin
            shape = dict(job["pcm"], startFrame=first, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[j+1], pcm=shape, phonemes=job["phonemes"][j+1:])
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[j+1:]
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 3
    changed = encode(edited)
    modes = save("partial", source=changed, prior="after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", source=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    job, raw, _ = previous(root / "partial", 0)
    edge = 42000-job["pcm"]["startFrame"]
    down = contour(samples(raw), edge, 329.63, 293.66)
    print("edited", down)
    assert all(p > q for p, q in zip(down, down[1:]))
    assert abs(down[0]-329.63) < .5 and abs(down[-1]-293.66) < .5
    results["editedHz"] = down
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
