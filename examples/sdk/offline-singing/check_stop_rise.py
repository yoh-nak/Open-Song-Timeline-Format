"""Measure short aspiration and voicing in two assignments of the wind duet."""
from concurrent.futures import ProcessPoolExecutor
import math
import json
from pathlib import Path
import sys

from check_mi_arrival import matched, pcm_cents, previous, pulse_positions, read_stem, samples, suffix
from check_stop_closure import generate, prepare
from continuous import _ease_voiced_rise
from wind_song import encode, wind


EDGES = {7: 48000, 9: 74400, 16: 110400, 22: 153600}
BEFORE = ("--stop-closure",)
AFTER = BEFORE+("--voiced-rise",)


def short_notes(root):
    song = json.loads(wind())
    for track in song["tracks"]:
        clip = track["clips"][0]
        phones = clip["vocalPerformances"][0]["phonemeEvents"]
        # All three gates are in the 100 bpm segment, 30 frames per tick.
        for note, phone, ticks in [(5, 9, 96), (9, 16, 120), (13, 22, 80)]:
            clip["notes"][note]["duration"] = phones[phone]["duration"] = ticks
    source = encode(song)
    (root/"short.ostf").write_bytes(source)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, label, BEFORE, AFTER, source) for label in ("short", "old-short")]))


def steps(x, edge):
    powers = [sum(v*v for v in x[a:a+384]) for a in range(edge, edge+1920, 384)]
    return [10*math.log10(b/a) for a, b in zip(powers, powers[1:])]


def later_rise(x, edge):
    # Adjacent 4 ms windows starting at 10..56 ms, shifted by 1 ms.
    powers = [sum(v*v for v in x[i:i+192]) for i in range(edge+480, edge+2881, 48)]
    return max(10*math.log10(b/a) for a, b in zip(powers, powers[4:]))


def check_short(root):
    for v in (0, 1):
        _, raw, points = previous(root/"old-short", v)
        job, pcm, states = previous(root/"short", v)
        assert states == points
        for k, ms in [(9, 60), (16, 75), (22, 50)]:
            event = job["phonemes"][k]
            assert event["startFrame"] == EDGES[k] == states[k]["frame"]
            assert event["endFrame"]-event["startFrame"] == ms*48
            a = event["startFrame"]-job["pcm"]["startFrame"]
            b = a+ms*48
            x, y = (samples(data)[a:b] for data in (raw, pcm))
            assert x[:288] == y[:288] and x[-1152:] == y[-1152:]
            if ms == 50:
                assert x == y
            elif ms == 60 or not v:
                assert steps(y, 0)[0] < steps(x, 0)[0]
    matched(root/"short-ab.wav", [read_stem(root/lab/"mix.wav") for lab in ("old-short", "short")])


def measure(args):
    root, swap, voice, name = args
    old, raw, points = previous(root/("old"+swap), voice)
    job, pcm, states = previous(root/("new"+swap), voice)
    assert points == states and not job["unsupported"]
    assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
    assert job["capabilities"]["gradualRise"]
    assert old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    origin = job["pcm"]["startFrame"]
    assert origin == 21600 and len(raw) == len(pcm) == 2*211680
    assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]
    a, b = samples(raw), samples(pcm)
    prior = bytearray(raw)
    notes = {n["id"]: n for n in job["notes"]}
    rows = []
    cursor = 0
    for k, at in EDGES.items():
        event = job["phonemes"][k]
        assert states[k]["frame"] == at == event["startFrame"], (k, states[k]["frame"])
        edge = at-origin
        assert a[cursor:edge+288] == b[cursor:edge+288]
        cursor = edge+3072
        assert all(x*y >= 0 and abs(y) <= abs(x) for x, y in zip(a[edge:cursor], b[edge:cursor]))
        before, after = steps(a, edge), steps(b, edge)
        assert 0 < after[0] < before[0] and max(map(abs, after[1:])) < 2
        midi = notes[event["resolvedNoteId"]]["midi"]
        pitches = [pcm_cents(x, edge+1200, midi) for x in (a, b)]
        assert min(c for _, c in pitches) > .99 and abs(pitches[0][0]-pitches[1][0]) < .5
        # Recreate /1 from the unprocessed stem. These four gates all had
        # full strength, with 12 ms of incoming air on /k/ and 8 ms on /t/.
        _ease_voiced_rise(prior, edge, event["endFrame"]-at, (12 if k == 9 else 8)*48)
        prior_pcm = samples(prior)
        rows.append(dict(voice=voice, singer=name, frame=at, before=before, after=after, pitch=pitches,
                         prior=steps(prior_pcm, edge), later=[later_rise(t, edge) for t in (a, prior_pcm, b)]))
    assert a[cursor:] == b[cursor:]
    # Re-enter directly on the vowel after /t/, without the consonant in the request.
    offset = 2*(states[7]["frame"]-origin)
    assert pulse_positions(suffix(old, points[7], 7), raw[offset:], name) == pulse_positions(
        suffix(job, states[7], 7), pcm[offset:], name)
    return rows, prior


def verify(root):
    check_short(root)
    for length, air in [(2400, 384), (4800, 288), (4800, 720)]:
        control = b"\x00\x08"*384+b"\x00\x30"*(length-384)
        out = bytearray(control)
        _ease_voiced_rise(out, 0, length, air, gradual=True)
        assert out == control
    tasks = []
    for swap, names in [("", ("extended", "compact-wide")), ("-swap", ("compact-wide", "extended"))]:
        mixes = [read_stem(root/(label+swap)/"mix.wav") for label in ("old", "new")]
        matched(root/f"wind{swap}-ab.wav", mixes)
        clips = [[], []]
        for frame in EDGES.values():
            edge = frame-21600
            for clip, mix in zip(clips, mixes):
                clip.extend(mix[edge-3840:edge+7200])
                clip.extend([0]*4800)
        matched(root/f"rise{swap}-ab.wav", clips)
        tasks.extend((root, swap, i, name) for i, name in enumerate(names))
    for voice in (0, 1):
        assert previous(root/"partial", voice) == previous(root/"fresh", voice)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(measure, tasks))
    rows = [row for result, _ in results for row in result]
    for i, swap in [(0, ""), (2, "-swap")]:
        left, right = (samples(results[n][1]) for n in (i, i+1))
        prior = [(a+b)//2 for a, b in zip(left, right, strict=True)]
        matched(root/f"recovery{swap}-ab.wav", [prior, read_stem(root/("new"+swap)/"mix.wav")])
    peaks = [max(r["later"][i] for r in rows) for i in range(3)]
    print("4 ms", peaks)
    assert peaks[2] < peaks[1]
    assert max(max(r["after"][1:]) for r in rows) < 1
    (root/"rise.json").write_bytes(encode(rows))
    for key in ("before", "prior", "after"):
        print(key, max(r[key][0] for r in rows), max(abs(x) for r in rows for x in r[key][1:]))
    print("pitch delta", max(abs(r["pitch"][0][0]-r["pitch"][1][0]) for r in rows),
          "confidence", min(c for r in rows for _, c in r["pitch"]))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if sys.argv[2:] != ["--verify"]:
        generate(root, BEFORE, AFTER)
        short_notes(root)
    verify(root)
