"""Measure short aspiration and voicing in two assignments of the wind duet."""
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys

from check_mi_arrival import matched, pcm_cents, previous, pulse_positions, read_stem, samples, suffix
from check_stop_closure import generate
from continuous import _ease_voiced_rise
from wind_song import encode


EDGES = {7: 48000, 9: 74400, 16: 110400, 22: 153600}


def steps(x, edge):
    powers = [sum(v*v for v in x[a:a+384]) for a in range(edge, edge+1920, 384)]
    return [10*math.log10(b/a) for a, b in zip(powers, powers[1:])]


def measure(args):
    root, swap, voice, name = args
    old, raw, points = previous(root/("old"+swap), voice)
    job, pcm, states = previous(root/("new"+swap), voice)
    assert points == states and not job["unsupported"]
    assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
    assert job["capabilities"]["voicedRise"]
    assert old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    origin = job["pcm"]["startFrame"]
    assert origin == 21600 and len(raw) == len(pcm) == 2*211680
    assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]
    a, b = samples(raw), samples(pcm)
    notes = {n["id"]: n for n in job["notes"]}
    rows = []
    cursor = 0
    for k, at in EDGES.items():
        event = job["phonemes"][k]
        assert states[k]["frame"] == at == event["startFrame"], (k, states[k]["frame"])
        edge = at-origin
        assert a[cursor:edge+288] == b[cursor:edge+288]
        cursor = edge+1728
        assert all(x*y >= 0 and abs(y) <= abs(x) for x, y in zip(a[edge:cursor], b[edge:cursor]))
        before, after = steps(a, edge), steps(b, edge)
        assert 0 < after[0] < before[0] and max(map(abs, after[1:])) < 2
        midi = notes[event["resolvedNoteId"]]["midi"]
        pitches = [pcm_cents(x, edge+1200, midi) for x in (a, b)]
        assert min(c for _, c in pitches) > .99 and abs(pitches[0][0]-pitches[1][0]) < .5
        rows.append(dict(voice=voice, singer=name, frame=at, before=before, after=after, pitch=pitches))
    assert a[cursor:] == b[cursor:]
    # Re-enter directly on the vowel after /t/, without the consonant in the request.
    offset = 2*(states[7]["frame"]-origin)
    assert pulse_positions(suffix(old, points[7], 7), raw[offset:], name) == pulse_positions(
        suffix(job, states[7], 7), pcm[offset:], name)
    return rows


def verify(root):
    for length, air in [(2400, 384), (4800, 288), (4800, 720)]:
        control = b"\x00\x08"*384+b"\x00\x30"*(length-384)
        out = bytearray(control)
        _ease_voiced_rise(out, 0, length, air)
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
        rows = [row for result in pool.map(measure, tasks) for row in result]
    (root/"rise.json").write_bytes(encode(rows))
    for key in ("before", "after"):
        print(key, max(r[key][0] for r in rows), max(abs(x) for r in rows for x in r[key][1:]))
    print("pitch delta", max(abs(r["pitch"][0][0]-r["pitch"][1][0]) for r in rows),
          "confidence", min(c for r in rows for _, c in r["pitch"]))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if sys.argv[2:] != ["--verify"]:
        generate(root, ("--stop-closure",), ("--stop-closure", "--voiced-rise"))
    verify(root)
