"""Compare two optional long-vowel blends on the same verified duet renders."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from check_held_unison import CASES, encode, generate, matched, pcm_cents, previous, read_stem, save
from check_mi_arrival import level
from unison_balance import band_levels, band_shift, interference


def attack_step(signal, a):
    values = [level(signal, a+t*48) for t in range(15, 111)]
    return max(abs(p-q) for p, q in zip(values, values[5:]))


def measure(args):
    root, k, swap = args
    folder = root/f"{k}{'-swap' if swap else ''}"/"new"
    files = [folder/f"{name}.wav" for name in ("0", "1", "mix")]
    left, right, dry = [read_stem(p) for p in files]
    plain = save(folder, held_unison=True)
    detail = save(folder, held_detail=True)
    assert [read_stem(p) for p in files] == [left, right, dry]
    assert list(read_stem(folder/"held-detail.wav")) == detail
    report = json.loads((folder/"held-detail.json").read_bytes())
    assert report["format"] == "held-detail-preview/1"
    assert report["requestIds"] == [previous(folder, i)[0]["requestId"] for i in (0, 1)]
    row, = report["regions"]
    if k < 4:
        assert plain == detail and row["mode"] == ("blend" if not k and not swap else "unchanged")
        return
    assert row["mode"] == "detail"
    assert abs(row["residualLeadWeight"]-.5) < abs(row["leadWeight"]-.5)
    a, b = 196176, 251176
    assert plain[:a+960] == detail[:a+960] and plain[b-28:] == detail[b-28:]
    assert not any(detail[b:b+1000]) and max(map(abs, detail)) < 32767
    span = (a+4800, b)
    base, wet = [interference(left, right, span, output=z) for z in (plain, detail)]
    assert base == row["blend"] and wet == row["after"]
    assert wet["minimum"] >= base["minimum"]-.6 and wet["minimum"] > -3
    steps = [attack_step(z, a) for z in (plain, detail)]
    assert all(abs(p-q) < 1e-8 for p, q in zip(steps, row["attackStepDb"], strict=True))
    assert steps[0]-steps[1] >= .02
    for region in ((a+960, a+4800), span):
        lead = band_levels(left, region)
        old, new = [max(map(abs, band_shift(left, right, region, lead, output=z))) for z in (plain, detail)]
        assert new < old
    pitch = [pcm_cents(detail, i, 62+k) for i in range(a+14400, b-3840, 960)]
    assert all(abs(p) < 26 and c > .98 for p, c in pitch)
    matched(folder.parent/"detail-ab.wav", [plain, detail])
    clips = []
    for z in (plain, detail):
        clip = z[a-4800:b+1000]
        for i in range(240):
            clip[i] = round(clip[i]*i/240)
        clips.append(clip)
    matched(folder.parent/"vowel-ab.wav", clips)
    print(k, swap, steps, wet["minimum"], flush=True)
    return dict(shift=k, swap=swap, region=row)


def verify(root):
    with ProcessPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(measure, [(root, k, swap) for k, swap in CASES]))
    assert save(root/"5/partial", held_detail=True) == save(root/"5/fresh", held_detail=True)
    assert (root/"5/new/held-detail.wav").read_bytes() != (root/"5/fresh/held-detail.wav").read_bytes()
    try:
        save(root/"5/new", held_detail=True, held_unison=True)
    except ValueError as exc:
        assert "one held preview" in str(exc)
    else:
        raise AssertionError("incompatible previews accepted")
    (root/"detail.json").write_bytes(encode([r for r in results if r]))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
