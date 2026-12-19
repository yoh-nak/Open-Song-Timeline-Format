"""Transpose both singers and compare short high vowels in their sung context."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from check_front_i import BASE, bird, db, encode, levels, matched, pcm_cents, previous, read_stem, samples
from check_phrase_v6 import take
from check_mi_arrival import pulse_positions, suffix

OLD = BASE+["--front-i"]


def transpose(shift, edit=False):
    data = json.loads(bird(edit))
    for track in data["tracks"]:
        for clip in track["clips"]:
            for note in clip["notes"]:
                note["pitch"] += shift
    return encode(data)


def prepare(args):
    root, shift, swap, label = args
    folder = root/f"{shift}{'-swap' if swap else ''}"
    prior = folder/"new" if label == "partial" else None
    flags = OLD if label == "old" else OLD+["--upper-i"]
    modes = take(transpose(shift, label in ("partial", "fresh")), folder/label, flags, swap, prior)
    assert modes == (["partial", "reused"] if prior else ["full", "full"])


def batch(root, label):
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, k, swap, label) for k in (3, 4, 5) for swap in (False, True)]))


def onset(x, a, b):
    # Slide a pair of adjacent 10 ms windows across the boundary in 1 ms steps.
    power = [db(x[a+i*48:a+(i+10)*48]) for i in range(-10, 41)]
    head, body = levels(x[a:b])
    return dict(head=head, body=body, gap=body-head, boundary=head-power[0],
                rise=max(right-left for left, right in zip(power, power[10:])))


def verify_pair(args):
    root, shift, swap = args
    folder = root/f"{shift}{'-swap' if swap else ''}"
    paths = [folder/label for label in ("old", "new")]
    rows = []
    for voice in (0, 1):
        name = "compact" if swap != bool(voice) else "extended"
        (old, raw, points), (job, pcm, states) = [previous(p, voice) for p in paths]
        assert job["capabilities"]["upperI"] and not job["unsupported"]
        assert old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
        assert [s["frame"] for s in points] == [s["frame"] for s in states]
        assert [t["bpm"] for t in job["tempos"]] == [104, 84, 72, 96, 66]
        k, midi = (3, 70+shift) if voice else (15, 72+shift)
        phone = job["phonemes"][k]
        assert phone["symbol"] == "i"
        assert next(n["midi"] for n in job["notes"] if n["id"] == phone["resolvedNoteId"]) == midi
        origin = job["pcm"]["startFrame"]
        assert origin == 24923 and len(raw) == len(pcm) == 2*360292
        assert states[15]["frame"] == 167766 and states[22]["frame"] == 207766
        a, b, c = [states[t]["frame"]-origin for t in (k, k+1, k+2)]
        assert raw[:2*a] == pcm[:2*a]
        next_line = 11 if voice else 25
        offset = 2*(states[next_line]["frame"]-origin)
        assert raw[offset:] == pcm[offset:] and points[next_line:] == states[next_line:]
        x, y = samples(raw), samples(pcm)
        assert max(map(abs, y)) < 32767
        before, after = [onset(t, a, b) for t in (x, y)]
        if midi == 73:
            assert raw == pcm
        else:
            assert 0 < after["rise"] < before["rise"]
            if midi >= 75:
                assert 0 < after["gap"] < before["gap"]
        following = db(y[b:c])-db(x[b:c])
        assert abs(following) < .25
        pitch = [pcm_cents(t, a+2400, midi) for t in (x, y)]
        assert all(abs(p) < .2 and confidence > .98 for p, confidence in pitch)
        if shift == 5:
            assert pulse_positions(suffix(old, points[k], k), raw[2*a:], name) == pulse_positions(
                suffix(job, states[k], k), pcm[2*a:], name)
        rows.append(dict(singer=name, voice=voice, midi=midi, before=before, after=after,
                         pitch=pitch, nextDb=following))
    matched(folder/"duet-ab.wav", [read_stem(p/"mix.wav") for p in paths])
    return rows


def verify(root):
    for shift in (3, 4, 5):
        assert (root/f"bird-{shift}.ostf").read_bytes() == transpose(shift)
    assert (root/"edit-5.ostf").read_bytes() == transpose(5, True)
    for voice in (0, 1):
        assert previous(root/"5/partial", voice) == previous(root/"5/fresh", voice)
    assert (root/"5/partial/mix.wav").read_bytes() == (root/"5/fresh/mix.wav").read_bytes()
    assert (root/"5/new/mix.wav").read_bytes() != (root/"5/fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        tasks = [(root, k, swap) for k in (3, 4, 5) for swap in (False, True)]
        rows = [row for pair in pool.map(verify_pair, tasks) for row in pair]
    (root/"upper-i.json").write_bytes(encode(rows))
    for key in ("gap", "rise", "boundary"):
        print(key, [max(r[version][key] for r in rows if not r["voice"]) for version in ("before", "after")])


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if len(sys.argv) == 2:
        root.mkdir(parents=True)
        for shift in (3, 4, 5):
            (root/f"bird-{shift}.ostf").write_bytes(transpose(shift))
        batch(root, "old")
    if len(sys.argv) == 2 or sys.argv[2:] == ["--after"]:
        batch(root, "new")
        (root/"edit-5.ostf").write_bytes(transpose(5, True))
        with ProcessPoolExecutor(max_workers=2) as pool:
            list(pool.map(prepare, [(root, 5, False, label) for label in ("partial", "fresh")]))
    verify(root)
