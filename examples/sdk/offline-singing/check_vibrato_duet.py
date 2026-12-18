"""Two sustained voices on a minor third and in unison, with independent clocks."""
import json
from pathlib import Path
from statistics import correlation, mean, pstdev
import sys
import wave

from check_evolving_vibrato import COMPACT, CONNECTED, EVOLVE, EXTENDED, POLICY, score
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_vibrato_level import pitch_cents
from check_voice_choices import encode
from duet_preview import preview, save
from negotiate import run
from reuse import previous


def duet(lower, last=67):
    song = json.loads(score((67, 67, last)))
    song["tracks"][1]["clips"][0]["notes"][0]["pitch"] = lower
    return encode(song)


def prepare(root):
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    mapping = encode(policy)
    (root / "mi.json").write_bytes(mapping)
    for lower in (64, 67):
        data = duet(lower)
        (root / f"{lower}.ostf").write_bytes(data)
        for mode, flags in (("steady", CONNECTED), ("vary", EVOLVE)):
            run(data, root / f"{lower}-{mode}", COMPACT+flags,
                routes={"voice.lead": EXTENDED+flags}, strict=True, mix=True, ipa_choices=mapping)
            print(lower, mode, flush=True)


def mix(folder):
    with wave.open(str(folder / "mix.wav"), "rb") as reader:
        assert reader.getparams()[:4] == (1, 2, 48000, 135480)
        return samples(reader.readframes(135480))


def measure(folder, lower):
    contours, levels = [], []
    for i, midi in enumerate((67, lower)):
        job, raw, _ = previous(folder, i)
        x = samples(raw)
        assert job["pcm"]["startFrame"] == 21000 and job["pcm"]["frameCount"] == 135000
        start = job["notes"][0]["startFrame"]-21000
        assert start == 3000 and job["notes"][0]["midi"] == midi
        contours.append([c for j in range(8) for c in pitch_cents(x, start+j*12000, midi)])
        levels.append([db(x, start+t*48, 1920) for t in range(500, 2461, 10)])
    rates = []
    for contour in contours:
        rises = [i-a/(b-a) for i, (a, b) in enumerate(zip(contour, contour[1:])) if a <= 0 < b]
        rates.append(100*(len(rises)-1)/(rises[-1]-rises[0]))
    audio = mix(folder)
    volume = [db(audio, start+t*48, 1920) for t in range(500, 2461, 10)]
    gap = [a-b for a, b in zip(*levels)]
    return dict(rates=rates, corr=correlation(*contours), tuning=list(map(mean, contours)),
                pitchSD=list(map(pstdev, contours)), level=list(map(mean, levels)),
                balanceSD=pstdev(gap), mixRange=max(volume)-min(volume), mixSD=pstdev(volume))


def arrange(root):
    mapping = (root / "mi.json").read_bytes()
    for lower in (64, 67):
        data = (root / f"{lower}.ostf").read_bytes()
        for rate in ("4.9", "5.75"):
            folder = root / f"{lower}-{rate}"
            reports = run(data, folder, COMPACT+EVOLVE+["--vibrato-rate", rate],
                          routes={"voice.lead": EXTENDED+EVOLVE}, strict=True, mix=True,
                          ipa_choices=mapping, reuse=root / f"{lower}-vary")
            assert [r["mode"] for r in reports] == ["reused", "full"]
            print(lower, rate, measure(folder, lower), flush=True)


def edit_test(root):
    data = duet(67, 69)
    (root / "edit.ostf").write_bytes(data)
    for mode, prior in (("partial", root / "67-5.75"), ("fresh", None)):
        reports = run(data, root / mode, COMPACT+EVOLVE+["--vibrato-rate", "5.75"],
                      routes={"voice.lead": EXTENDED+EVOLVE}, strict=True, mix=True,
                      ipa_choices=(root / "mi.json").read_bytes(), reuse=prior)
        if prior:
            assert [r["mode"] for r in reports] == ["partial", "reused"]


def verify(root):
    x = [1001, -333, 2345, -907]*500
    assert preview(x, [-v for v in x]) == [0]*len(x)
    assert preview(x, [0]*len(x)) == [v//2 for v in x]
    for bad in ([], x[:-1]):
        try:
            preview(x, bad)
        except ValueError:
            pass
        else:
            raise AssertionError("unequal stems accepted")
    for i in (0, 1):
        assert previous(root / "partial", i) == previous(root / "fresh", i)
    assert mix(root / "partial") == mix(root / "fresh")
    assert save(root / "partial") == save(root / "fresh")
    results = {}
    for lower in (64, 67):
        for mode in ("steady", "vary", "4.9", "5.75"):
            folder = root / f"{lower}-{mode}"
            row = measure(folder, lower)
            if mode in ("4.9", "5.75"):
                assert previous(folder, 0) == previous(root / f"{lower}-vary", 0)
                assert abs(row["rates"][1]-float(mode)) < .15
            if mode == "5.75":
                assert abs(row["corr"]) < .2
            assert max(map(abs, row["tuning"])) < 1
            before = mix(folder)
            after = save(folder)
            assert len(after) == len(before) and max(map(abs, after)) < 32767
            volume = [db(after, 3000+t*48, 1920) for t in range(500, 2461, 10)]
            row.update(previewRange=max(volume)-min(volume), previewSD=pstdev(volume))
            if lower == 67:
                assert row["previewRange"] < row["mixRange"]-2
                assert row["previewSD"] < row["mixSD"]
            else:
                assert list(before[27000:123000]) == after[27000:123000]
            print(folder.name, row["rates"], row["mixRange"], row["previewRange"], flush=True)
            if folder.name == "67-vary":
                protected = save(folder, vowels_only=True)
                levels = [db(protected, 3000+t*48, 1920) for t in range(500, 2461, 10)]
                row["protectedRange"] = max(levels)-min(levels)
                assert row["protectedRange"] < row["mixRange"]-2
                assert list(before[-11040:]) == protected[-11040:]
            results[folder.name] = row
            if lower == 67 and mode in ("vary", "5.75"):
                compare(root / f"unison-{mode}.wav", [before, after])
        compare(root / f"rates-{lower}.wav", [mix(root / f"{lower}-{mode}") for mode in ("vary", "5.75")])
    (root / "results.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    prepare(root)
    arrange(root)
    edit_test(root)
    verify(root)
