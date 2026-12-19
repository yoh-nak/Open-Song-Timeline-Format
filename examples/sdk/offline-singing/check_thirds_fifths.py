"""Measure alternating thirds and fifths on the bilingual first-hearing scores."""
from collections import defaultdict
import json
from statistics import mean
from pathlib import Path
import sys

from check_palatal_flow import samples
from check_s_inflection import pitch_error
from octave_preview import save, select
from first_hearing import PHRASES, command, encode, previous, run, score

INTERVALS = ((4, 3, 7, 4, 3, 4, 7), (7, 3, 3, 7, 3, 4, 3))


def harmony(i):
    data = json.loads(score(i))
    lead, lower = [track["clips"][0]["notes"] for track in data["tracks"]]
    for x, y, gap in zip(lead, lower, INTERVALS[i % 2], strict=True):
        y["pitch"] = x["pitch"]-gap
    return encode(data)


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    for i in range(len(PHRASES)):
        source = harmony(i)
        (root/f"{i}.ostf").write_bytes(source)
        for name in ("compact", "extended"):
            cmd = command(name)+["--phrase-contour"]
            base = root/f"{i}-{name}"
            run(source, base, cmd, strict=True, mix=True)
            lower = cmd+["--pulse-phase", str(1/12)]
            reports = run(source, root/f"{i}-{name}-shift", cmd, routes={"voice.lower": lower},
                          strict=True, mix=True, reuse=base)
            assert [r["mode"] for r in reports] == ["reused", "full"]
            print(i, name, flush=True)


def verify(root):
    intervals = defaultdict(list)
    chosen = []
    for i in range(len(PHRASES)):
        assert (root/f"{i}.ostf").read_bytes() == harmony(i)
        for name in ("compact", "extended"):
            label = f"{i}-{name}"
            base, alt = root/label, root/(label+"-shift")
            output = root/(label+"-preview")
            report = save(base, alt, output, harmony=True)
            pick = report["selected"]
            if pick:
                chosen.append(label)
            assert report["startFrame"] == 21600 and report["frameCount"] == 65280
            selected = alt if pick else base
            assert (output/"selected.wav").read_bytes() == (selected/"mix.wav").read_bytes()
            a, b = [previous(selected, k) for k in range(2)]
            assert [t["bpm"] for t in a[0]["tempos"]] == [120, 100]
            assert a[0]["tempos"] == b[0]["tempos"]
            x, y = samples(a[1]), samples(b[1])
            old, new = report["takes"]
            assert new["phase"] == 1/12 and old["phase"] == 0
            if pick:
                assert new["release"]["rmsDb"] <= old["release"]["rmsDb"]
                assert new["bands"]["maxAbsDb"] <= old["bands"]["maxAbsDb"]
            for p, high, low, gap, u, v in zip(a[0]["phonemes"][1::2], a[0]["notes"], b[0]["notes"],
                                             INTERVALS[i % 2], old["intervals"], new["intervals"], strict=True):
                assert gap == u["semitones"] == v["semitones"] == high["midi"]-low["midi"]
                assert u["phonemeId"] == v["phonemeId"] == p["id"]
                mid = (p["startFrame"]+p["endFrame"])//2-21600-720
                error = pitch_error(x, mid, high["midi"])-pitch_error(y, mid, low["midi"])
                intervals[gap].append((u["rmsDb"], v["rmsDb"], (u, v)[pick]["rmsDb"], abs(error)))
            if i == 3 and name == "compact":
                assert not pick and new["phrase"]["worstDb"] < -2.5
            if i == 6 and name == "compact":
                assert pick and old["phrase"]["worstDb"] < -2 and new["phrase"]["worstDb"] > -1
    print("chosen", chosen, flush=True)
    for gap, rows in sorted(intervals.items()):
        old, raw, selected, errors = zip(*rows)
        print(gap, len(rows), mean(old), mean(raw), mean(selected), max(errors), flush=True)
        assert max(errors) < 1
    assert sum(map(len, intervals.values())) == 112
    try:
        select(root/"6-compact", root/"6-compact-shift")
    except ValueError:
        pass
    else:
        raise AssertionError("default octave mode accepted thirds")
    # Edit the penultimate lower pitch, keeping the selected phase fixed.
    data = json.loads(harmony(6))
    data["tracks"][1]["clips"][0]["notes"][-2]["pitch"] += 1
    cmd = command("compact")+["--phrase-contour"]
    routes = {"voice.lower": cmd+["--pulse-phase", str(1/12)]}
    edit, fresh = root/"edit", root/"fresh"
    reports = run(encode(data), edit, cmd, routes=routes, strict=True, mix=True, reuse=root/"6-compact-shift")
    assert [r["mode"] for r in reports] == ["reused", "partial"]
    run(encode(data), fresh, cmd, routes=routes, strict=True, mix=True)
    for k in (0, 1):
        assert previous(edit, k) == previous(fresh, k)
    assert (edit/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
