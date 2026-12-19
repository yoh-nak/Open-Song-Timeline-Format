"""Aligned syllables moving from unison into harmony and back, with two pitch curves."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from check_long_air import db
from unison_mix import choose_short, write_mix
from check_short_unison import command, compare, encode, previous, read_stem, run, save, unison

CASES = (("a", 160, 3), ("e", 240, 7), ("o", 160, 12))


def song(vowel, bpm, distance, edit=False):
    data = json.loads(unison(vowel, bpm))
    for voice, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        if voice:
            for note in clip["notes"][2:5]:
                note["pitch"] -= distance
            if edit:
                clip["notes"][-1]["pitch"] -= 3
        target = clip["notes"][3]
        start = target["start"]
        curve = dict(id=target["id"]+".bend", targetNoteId=target["id"], unit="cents",
                     interpolation="linear", points=[dict(at=start, value=0),
                       dict(at=start+120, value=-25 if voice else 30), dict(at=start+224, value=0)])
        clip["vocalPerformances"][0]["pitchCurves"] = [curve]
    return encode(data)


def take(data, path, q, reuse=None):
    flags = ["--phrase-contour", "--long-air-blend", "--brief-h"]
    phase = ["--pulse-phase", str(q/4)] if q else []
    reports = run(data, path, command("compact")+flags+phase,
                  routes={"voice.lead": command("extended")+flags},
                  strict=True, mix=True, reuse=reuse)
    save(path, short_unison=True)
    return [r["mode"] for r in reports]


def prepare(args):
    root, case = args
    dest = root/case[0]
    dest.mkdir()
    data = song(*case)
    (dest/"song.ostf").write_bytes(data)
    for q in range(4):
        modes = take(data, dest/str(q), q, dest/"0" if q else None)
        assert modes == ["reused" if q else "full", "full"]
    print(case, flush=True)


def generate(root):
    root.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, case) for case in CASES]))


def extend(args):
    root, case = args
    dest = root/case[0]
    data = song(*case)
    for n in (1, 3, 5, 7):
        modes = take(data, dest/f"p{n}", n/2, dest/"0")
        assert modes == ["reused", "full"]


def extra(root):
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(extend, [(root, case) for case in CASES]))


def finer(args):
    root, case = args
    dest = root/case[0]
    for n in range(1, 16, 2):
        modes = take(song(*case), dest/f"s{n}", n/4, dest/"0")
        assert modes == ["reused", "full"]


def refine(root):
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(finer, [(root, case) for case in CASES[1:]]))


def verify(root):
    rows = []
    for case in CASES:
        dest = root/case[0]
        assert (dest/"song.ostf").read_bytes() == song(*case)
        paths = [dest/str(n//2 if n%2 == 0 else f"p{n}") for n in range(8)]
        for phase in (0, 2, 4, 6):
            order = [paths[phase]]+[p for p in paths if p != paths[phase]]
            target = dest/f"from-{phase}"
            report = write_mix(target, order, mixed=True)
            chosen = order[report["index"]]
            assert read_stem(target/"unison.wav") == read_stem(chosen/"short-unison.wav")
            assert choose_short(order[:1])[1]["mode"] == "ineligible"
            base = report["candidates"][0]
            selected = report["candidates"][report["index"]]
            assert set(selected["cancellations"]) <= set(base["cancellations"])
            assert selected["minimumRatio"] >= base["minimumRatio"]
            assert [j for j, p in enumerate(selected["phones"]) if p["protected"]] == list(range(4, 10))
            jobs = [previous(chosen, j)[0] for j in (0, 1)]
            assert [job["pitchCurves"][0]["points"][1]["value"] for job in jobs] == [30, -25]
            assert jobs[0]["pcm"] == jobs[1]["pcm"]
            origin = jobs[0]["pcm"]["startFrame"]
            dry, wet = read_stem(chosen/"mix.wav"), read_stem(target/"unison.wav")
            reference = read_stem(order[0]/"short-unison.wav")
            shifts = []
            for phone in selected["phones"]:
                a, b = phone["startFrame"]-origin, phone["endFrame"]-origin
                if phone["protected"]:
                    assert wet[a:b] == dry[a:b]
                    shifts.append(abs(db(wet[a:b])-db(reference[a:b])))
            assert max(shifts) <= 1.
            if report["index"]:
                compare(target/"compare.wav", (reference, wet))
            rows.append(dict(case=case[0], baseline=phase/8, chosen=selected["phase"],
                             initial=base["cancellations"], remaining=selected["cancellations"],
                             maxShift=max(shifts)))
        print(rows[-4:], flush=True)
    assert rows[0]["initial"] == [10, 12] and not rows[0]["remaining"]
    assert rows[5]["chosen"] == .25 and rows[5]["remaining"]
    assert rows[10]["chosen"] == 0 and not rows[10]["remaining"]
    (root/"results.json").write_bytes(encode(rows))


def retry(root):
    results = json.loads((root/"results.json").read_bytes())
    for row in results:
        if not row["remaining"]:
            continue
        dest = root/row["case"]
        phase = round(row["baseline"]*8)
        target = dest/f"fine-{phase}"
        folders = [dest/str(phase//2)]+[dest/f"s{n}" for n in range(1, 16, 2)]
        report = write_mix(target, folders, mixed=True)
        chosen = report["candidates"][report["index"]]
        wet = read_stem(target/"unison.wav")
        assert wet == read_stem(folders[report["index"]]/"short-unison.wav")
        original = read_stem(folders[0]/"short-unison.wav")
        origin = report["pcm"]["startFrame"]
        changes = []
        for phone in chosen["phones"]:
            if phone["protected"]:
                a, b = phone["startFrame"]-origin, phone["endFrame"]-origin
                changes.append(abs(db(wet[a:b])-db(original[a:b])))
        assert max(changes) <= 1.
        assert set(chosen["cancellations"]) <= set(row["remaining"])
        if report["index"]:
            compare(target/"compare.wav", (original, wet))
        row.update(maxShift=max(changes), chosen=chosen["phase"], remaining=chosen["cancellations"])
        print(row["case"], row["baseline"], row["chosen"], row["remaining"], flush=True)
    assert sum(len(r["initial"]) for r in results) == 15
    assert sum(len(r["remaining"]) for r in results) == 4
    (root/"refined.json").write_bytes(encode(results))


def same_pitch(root):
    # Equal MIDI, but only the lead bends on note four.
    score = json.loads(song("a", 160, 0))
    score["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"] = []
    folder = root/"lead-bend"
    take(encode(score), folder, 0)
    wet, report = choose_short([folder], mixed=True)
    phones = report["candidates"][0]["phones"]
    assert [i for i, p in enumerate(phones) if p["protected"]] == [6, 7]
    origin = report["pcm"]["startFrame"]
    a, b = phones[6]["startFrame"]-origin, phones[7]["endFrame"]-origin
    assert tuple(wet[a:b]) == read_stem(folder/"mix.wav")[a:b]


def edited(root):
    base = root/"a"/"0"
    data = song(*CASES[0], edit=True)
    partial, fresh = root/"partial", root/"fresh"
    modes = take(data, partial, 0, base)
    assert modes == ["reused", "partial"]
    take(data, fresh, 0)
    for voice in (0, 1):
        assert previous(partial, voice) == previous(fresh, voice)
    assert read_stem(partial/"short-unison.wav") == read_stem(fresh/"short-unison.wav")
    try:
        choose_short([base, partial], mixed=True)
    except ValueError:
        return
    raise AssertionError("accepted a different score")


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    generate(directory)
    extra(directory)
    verify(directory)
    refine(directory)
    retry(directory)
    edited(directory)
    same_pitch(directory)
