"""Render bilingual stop and nasal transitions with both singer assignments."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys
from unittest.mock import patch

from check_mixed_unison import song, command, run, save, encode, compare, read_stem, db
from check_short_unison import WORDS
from unison_mix import choose_short, write_mix, _pair, _stop_join


def phrase(nasal):
    ja = ("そのまま", "so no ma ma") if nasal else ("そのたね", "so no ta ne")
    with patch.dict(WORDS, {"o": ja}):
        data = json.loads(song("o", 160, 12))
    data["song"]["title"] = data["lyrics"]["phrases"][0]["text"] = "mi mano、"+ja[0]
    data["lyrics"]["units"][2].update(text="no", pronunciation="no",
        phonetics=[dict(language="es", alphabet="ipa", symbols=["n", "o"])])
    for track in data["tracks"]:
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        events[4]["symbol"], events[5]["symbol"] = "n", "o"
    return encode(data)


def render(args):
    dest, nasal, swap = args
    data = phrase(nasal)
    dest.mkdir()
    (dest/"song.ostf").write_bytes(data)
    flags = ["--phrase-contour", "--long-air-blend", "--brief-h"]
    lead, lower = ("compact", "extended") if swap else ("extended", "compact")
    for n in range(8):
        path = dest/str(n)
        phase = ["--pulse-phase", str(n/8)] if n else []
        logs = run(data, path, command(lower)+flags+phase, routes={"voice.lead": command(lead)+flags},
                   strict=True, mix=True, reuse=dest/"0" if n else None)
        assert [r["mode"] for r in logs] == ["reused" if n else "full", "full"]
        save(path, short_unison=True)
    print(dest.name, flush=True)


def generate(root):
    root.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(render, [(root/name, nasal, swap) for name, nasal, swap in
                              (("t", False, False), ("reverse", False, True), ("nasal", True, False))]))


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    assert (root/"t"/"song.ostf").read_bytes() == (root/"reverse"/"song.ostf").read_bytes()
    for name in ("t", "reverse", "nasal"):
        dest = root/name
        before = after = joined = 0
        for phase in range(8):
            paths = [dest/str(phase)]+[dest/str(i) for i in range(8) if i != phase]
            folder = output/f"{name}-{phase}"
            report = write_mix(folder, paths, closure=True)
            wet = read_stem(folder/"unison.wav")
            whole, prior = choose_short(paths, mixed=True)
            losses = set(prior["candidates"][prior["index"]]["cancellations"])
            before += len(losses)
            assert report["format"] == "closure-unison-selection/1"
            if "join" not in report:
                assert tuple(whole) == wet
                after += len(losses)
                continue
            joined += 1
            join = report["join"]
            assert name != "nasal" and join["symbol"] == "t"
            assert set(join["cancellations"]) < losses
            after += len(join["cancellations"])
            first, last = [paths[i] for i in join["indices"]]
            jobs, lead, x = _pair(first)
            y = _pair(last)[2]
            assert jobs[0]["pcm"] == jobs[1]["pcm"] and not any(j["unsupported"] for j in jobs)
            origin = report["pcm"]["startFrame"]
            a, b = join["startFrame"]-origin, join["endFrame"]-origin
            phone = jobs[1]["phonemes"][10]
            assert phone["symbol"] == "t" and join["endFrame"] == (phone["startFrame"]+phone["endFrame"])//2
            assert b-a == 96 and max(abs(v) for stem in (x, y) for v in stem[a:b]) <= 32
            assert max(abs(x[i]-y[i]) for i in range(a, b)) == join["maxDeltaPCM16"] <= 16
            assert wet[:a] == read_stem(first/"short-unison.wav")[:a]
            assert wet[b:] == read_stem(last/"short-unison.wav")[b:]
            assert db(wet[b:b+120])-db(wet[a:b]) > 30
            compare(folder/"compare.wav", (whole, wet))
            if phase == 0:
                # Equal but loud samples would pass a difference-only check.
                loud = []
                for path in paths:
                    stem = _pair(path)[2]
                    loud.append(stem[:a]+(64,)*(b-a)+stem[b:])
                fallback, info = _stop_join(jobs, lead, loud, whole, prior, closure=True)
                assert fallback is whole and "join" not in info
        print(name, before, after, joined, flush=True)
        if name == "nasal":
            assert before == after > 0 and not joined
        else:
            assert (before, after, joined) == (12, 6, 4)


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    generate(directory)
    verify(directory, directory/"checks")
