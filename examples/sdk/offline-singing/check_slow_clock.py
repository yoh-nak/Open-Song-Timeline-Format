"""Check absolute sample rounding when a tempo drop splits anticipatory nasals."""
from fractions import Fraction
import json
import math
from pathlib import Path
import secrets
import sys
import wave

from check_back_crossing import blind, check_pack, check_page, estimate, page
from check_duet_clock import NAME, encode, engine, excerpt, previous, run, same, samples, score, trace


def slow(edited):
    data = json.loads(score(edited, edited))
    changes = data["timeline"]["tempoChanges"]
    changes[2:4] = [dict(at=5184, bpm=137), dict(at=5424, bpm=89), dict(at=5551, bpm=200)]
    return encode(data)


def exact(tick):
    # 48 kHz / 960 PPQ. Accumulate rational durations, round once at the endpoint.
    return sum(Fraction(3000*max(0, min(tick, end)-begin), bpm)
               for begin, end, bpm in ((0, 4968, 100), (4968, 5184, 200), (5184, 5424, 137),
                                       (5424, 5551, 89), (5551, 8640, 200), (8640, 15360, 120)))


def render(root):
    root.mkdir(parents=True)
    for name in ("base", "edit", "fresh"):
        data = slow(name != "base")
        (root/f"{name}.ostf").write_bytes(data)
        reports = run(data, root/name, engine(True), strict=True, mix=True,
                      reuse=root/"base" if name == "edit" else None)
        print(name, [r["mode"] for r in reports], flush=True)
    run(slow(True), root/"off", engine(False), strict=True, mix=True)


def check_endpoints(job):
    for events, start, end in ((job["notes"], "startTick", "endTick"),
                               (job["phonemes"], "start_tick", "end_tick")):
        for e in events:
            assert e["startFrame"] == round(exact(e[start]))
            assert e["endFrame"] == round(exact(e[end]))
    for curve in job["pitchCurves"]:
        for point in curve["points"]:
            assert point["frame"] == round(exact(point["at"]+960))


def check_timing(job):
    check_endpoints(job)
    n = job["phonemes"][22]
    # Rounding the two pieces separately is one sample too long.
    split = round(exact(5424)-exact(n["start_tick"])) + round(exact(5448)-exact(5424))
    assert split == n["endFrame"]-n["startFrame"]+1


def check_voice(folder, i):
    job, pcm, states = previous(folder, i)
    check_timing(job)
    phase = trace(job, states, 22, NAME, pcm)
    start = states[22]["frame"]
    assert start == (156835, 155959)[i]
    arrival = (7600, 6335)[i]
    departure = (8200, 6000)[i]
    pitch = {}
    for frame in range(start+1, 171911):
        k = frame-start
        pitch[frame] = 6900+1200*math.log2((phase[k]-phase[k-1]) % 1 * 48000/440)
        if frame < 158344:
            t = k/(158344-start)
            target = departure+(arrival-departure)*t*t*(3-2*t)
            assert abs(pitch[frame]-target) < .001
    # Compute the inserted pitch knot in ticks, then interpolate in frames.
    if i:
        knot = 6425-25*79/364
        points = [(158344, 6335), (159153, 6425), (161816, knot), (166091, 6400), (171911, 6400)]
    else:
        knot = 7600+200*103/388
        points = [(158344, 7600), (161816, knot), (166091, 7800), (171911, 7800)]
    curve = next(c for c in job["pitchCurves"] if c["targetNoteId"] == job["notes"][11]["id"])
    derived, = [p for p in curve["points"] if p.get("derived")]
    assert derived["frame"] == 161816
    assert abs(derived["value"]+job["notes"][11]["midi"]*100-knot) < .001
    for (a, x), (b, y) in zip(points, points[1:]):
        for frame in range(a, b):
            assert abs(pitch[frame]-(x+(y-x)*(frame-a)/(b-a))) < .001
    z = samples(pcm)
    rows = []
    for frame in (157535, 158344, 159153, 161816, 166091):
        k = frame-job["pcm"]["startFrame"]
        for ms in (9, 12, 16, 20):
            h = 24*ms
            result = estimate(z[k-h:k+h], window_ms=ms)
            if "hz" in result:
                result["errorCents"] = 6900+1200*math.log2(result["hz"]/440)-pitch[frame]
            rows.append(dict(frame=frame, windowMs=ms, phaseCents=pitch[frame], **result))
    return rows, phase


def read(folder, part):
    source = "off" if folder.name == "slow-base" else "edit"
    wav = "mix.wav" if part == "duet" else "0.wav"
    with wave.open(str(folder.parent/source/wav), "rb") as stream:
        stream.setpos(141120-25920)
        return samples(stream.readframes(171911-141120))


def verify(root):
    same(root/"edit", root/"fresh")
    assert (root/"edit.ostf").read_bytes() == (root/"fresh.ostf").read_bytes() == slow(True)
    assert previous(root/"off", 1)[1:] == previous(root/"edit", 1)[1:]
    mix = json.loads((root/"edit/mix.json").read_bytes())
    assert mix["bodyFrameCount"] == 278231
    assert mix["pcm"] == dict(startFrame=25920, frameCount=278711, rateHz=48000,
                              channels=1, format="s16le")
    measurements = {}
    for i in (0, 1):
        report = json.loads((root/"edit"/f"{i}.report.json").read_bytes())
        assert report["mode"] == "partial"
        check_timing(previous(root/"base", i)[0])
        rows, phase = check_voice(root/"edit", i)
        measurements[("lead", "lower")[i]] = rows
        if i == 0:
            before, reference = check_voice(root/"off", i)
            assert phase == reference
            measurements["leadOff"] = before
        print(i, rows[0], rows[12], flush=True)
        edges = (157000, 157535, 158344, 161816, 166091)
        clips = [excerpt(root/"edit", i, a, b, engine(True))[0] for a,b in zip(edges, edges[1:])]
        whole = previous(root/"fresh", i)[1]
        assert b"".join(clips) == whole[2*(edges[0]-25920):2*(edges[-1]-25920)]
    (root/"slow.json").write_bytes(encode(measurements))
    cases = [("slow", "lead"), ("slow", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=read)
    page(root, cases, frames=30791)
    check_pack(root, cases, reader=read, frames=30791)
    check_page(root, cases, frames=30791)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
