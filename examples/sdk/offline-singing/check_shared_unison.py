"""Check sample-identical /s/ transitions with bilingual phrases at two tempi."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from check_stop_routes import phrase, encode, compare, read_stem, db
from check_mixed_unison import take
from unison_mix import _pair, _shared_window, choose_short, write_mix


def farewell():
    score = json.loads(phrase(True))
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "mi mano、さよなら"
    for event, bpm in zip(score["timeline"]["tempoChanges"], (200, 160), strict=True):
        event["bpm"] = bpm
    for unit, kana, reading, ipa in zip(score["lyrics"]["units"][3:], "さよなら", "サヨナラ",
                                        ("sa", "jo", "na", "ɾa"), strict=True):
        unit.update(text=kana, pronunciation=reading,
                    phonetics=[dict(language="ja", alphabet="ipa", symbols=list(ipa))])
    for track in score["tracks"]:
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events[6:], "sajonaɾa", strict=True):
            event["symbol"] = symbol
    return encode(score)


def render(args):
    dest, data = args
    dest.mkdir()
    (dest/"song.ostf").write_bytes(data)
    for n in range(16):
        modes = take(data, dest/str(n), n/4, dest/"0" if n else None)
        assert modes == ["reused" if n else "full", "full"]
    print(dest.name, flush=True)


def generate(root):
    root.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(render, [(root/"nasal", phrase(True)), (root/"farewell", farewell())]))


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    # Isolated matches, short runs and matches outside the phone cannot qualify.
    assert _shared_window([1]*192, [1]*95+[2]+[1]*96, 0, 191) is None
    assert _shared_window([1]*192, [1]*95+[2]+[1]*96, 0, 192) == (96, 192)
    for case in ("nasal", "farewell"):
        dest = root/case
        before = after = transitions = 0
        for q in range(0, 16, 2):
            paths = [dest/str(q)]+[dest/str(n) for n in range(16) if n != q]
            folder = output/f"{case}-{q}"
            report = write_mix(folder, paths, shared=True)
            wave = read_stem(folder/"unison.wav")
            whole, prior = choose_short(paths, mixed=True)
            original = prior["candidates"][prior["index"]]
            losses = set(original["cancellations"])
            before += len(losses)
            assert report["format"] == "shared-unison-selection/1"
            if "join" not in report:
                assert tuple(whole) == wave
                after += len(losses)
                print(case, q, sorted(losses), "whole", flush=True)
                continue
            transitions += 1
            join = report["join"]
            assert set(join["cancellations"]) < losses and join["minimumRatio"] >= original["minimumRatio"]
            after += len(join["cancellations"])
            first, second = [paths[i] for i in join["indices"]]
            jobs, _, x = _pair(first)
            y = _pair(second)[2]
            assert not any(j["unsupported"] for j in jobs)
            origin = report["pcm"]["startFrame"]
            a, cut, b = [join[k]-origin for k in ("startFrame", "cutFrame", "endFrame")]
            assert join["symbol"] == "s" and min(cut-a, b-cut) >= 48
            assert x[a:b] == y[a:b] and join["maxDeltaPCM16"] == 0
            assert all(any(p["symbol"] == "s" and p["startFrame"] <= origin+a
                           and origin+b <= p["endFrame"] for p in job["phonemes"]) for job in jobs)
            assert wave[:b] == read_stem(first/"short-unison.wav")[:b]
            assert wave[a:] == read_stem(second/"short-unison.wav")[a:]
            base = read_stem(paths[0]/"short-unison.wav")
            shifts = []
            for p in join["phones"]:
                if p["protected"]:
                    start, end = p["startFrame"]-origin, p["endFrame"]-origin
                    shifts.append(abs(db(wave[start:end])-db(base[start:end])))
            assert max(shifts) <= 1
            compare(folder/"compare.wav", (whole, wave))
            pair = read_stem(folder/"compare.wav")
            assert abs(db(pair[:len(wave)])-db(pair[-len(wave):])) < .001
            print(case, q, sorted(losses), join["cancellations"], b-a, max(shifts), flush=True)
        expected = (10, 2, 6) if case == "nasal" else (7, 4, 2)
        assert (before, after, transitions) == expected
        print("total", case, before, after, transitions, flush=True)


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    generate(directory)
    verify(directory, directory/"checks")
