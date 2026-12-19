"""Compare whole takes with a single guarded lower-voice stop transition."""
import json
from pathlib import Path
import sys

from check_mixed_unison import compare, db, read_stem
from unison_mix import _pair, _stop_join, choose_short, write_mix


def check(root, output):
    results = json.loads((root/"refined.json").read_bytes())
    coarse = json.loads((root/"results.json").read_bytes())
    output.mkdir(parents=True, exist_ok=False)
    joins = []
    for initial, result in zip(coarse, results, strict=True):
        case = result["case"]
        phase = round(result["baseline"]*8)
        dest = root/case
        paths = [dest/str(phase//2)]
        paths.extend(dest/str(q//2 if q%2 == 0 else f"p{q}") for q in range(8) if q != phase)
        if initial["remaining"]:
            paths.extend(dest/f"s{q}" for q in range(1, 16, 2))
        folder = output/f"{case}-{phase}"
        report = write_mix(folder, paths, stops=True)
        wave = read_stem(folder/"unison.wav")
        whole, prior = choose_short(paths, mixed=True)
        assert report["format"] == "stop-unison-selection/1"
        assert prior["candidates"][prior["index"]]["cancellations"] == result["remaining"]
        if not result["remaining"]:
            assert "join" not in report and tuple(whole) == wave
            continue
        join = report["join"]
        assert report["wholeIndex"] == prior["index"] and "lowerRequestId" not in report
        assert join["minimumRatio"] > .5 and not join["cancellations"]
        offset = report["pcm"]["startFrame"]
        a, b = join["startFrame"]-offset, join["endFrame"]-offset
        first, last = [paths[n] for n in join["indices"]]
        jobs, lead, x = _pair(first)
        y = _pair(last)[2]
        assert any(p["symbol"] == join["symbol"] and p["startFrame"] <= a+offset
                   and b+offset <= p["endFrame"] for p in jobs[1]["phonemes"])
        assert b-a == 192 and join["maxDeltaPCM16"] == max(abs(x[t]-y[t]) for t in range(a, b)) <= 16
        assert wave[:a] == read_stem(first/"short-unison.wav")[:a]
        assert wave[b:] == read_stem(last/"short-unison.wav")[b:]
        for t in range(a, b):
            low, high = sorted(((lead[t]+x[t])//2, (lead[t]+y[t])//2))
            assert low <= wave[t] <= high
        base = read_stem(paths[0]/"short-unison.wav")
        shifts = []
        for p in join["phones"]:
            start, end = p["startFrame"]-offset, p["endFrame"]-offset
            if p["protected"]:
                shifts.append(abs(db(wave[start:end])-db(base[start:end])))
        assert max(shifts) <= 1
        # Force distinct offsets across the eligible window of every take.
        # A mismatch must leave the whole-take signal and attribution intact.
        mismatched = []
        for n, path in enumerate(paths):
            stem = _pair(path)[2]
            mismatched.append(stem[:a]+(n*32,)*(b-a)+stem[b:])
        fallback, info = _stop_join(jobs, lead, mismatched, whole, prior)
        assert fallback is whole and "join" not in info and "lowerRequestId" in info
        compare(folder/"compare.wav", (whole, wave))
        joins.append((case, phase, join["symbol"]))
        print(joins[-1], join["maxDeltaPCM16"], max(shifts), join["minimumRatio"])
    assert joins == [("e", 4, "p"), ("o", 2, "k"), ("o", 6, "k")]
    try:
        choose_short([root/"a"/"0", root/"partial"], stops=True)
    except ValueError:
        return
    raise AssertionError("joined two scores")


if __name__ == "__main__":
    check(Path(sys.argv[1]), Path(sys.argv[2]))
