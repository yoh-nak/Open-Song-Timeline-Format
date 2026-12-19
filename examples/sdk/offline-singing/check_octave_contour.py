from pathlib import Path
import sys
import json
from statistics import mean

from check_palatal_flow import samples
from check_s_inflection import pitch_error
from duet_preview import read_stem
from octave_preview import bands_ok, save, search, select
from wind_song import encode

from first_hearing import PHRASES, command, previous, run, score


def prepare(root, output):
    output.mkdir(parents=True, exist_ok=False)
    for name in ("compact", "extended"):
        cmd = command(name)+["--phrase-contour"]
        for i in range(len(PHRASES)):
            label = f"{i}-{name}"
            prior = root/label
            job = previous(prior, 1)[0]

            def render_lower(index, phase):
                alt = output/(label if not index else f"{label}-alt{index}")
                lower = cmd+["--pulse-phase", str(phase)]
                reports = run(score(i), alt, cmd, routes={job["voice"]["id"]: lower},
                              strict=True, mix=True, reuse=prior)
                assert [r["mode"] for r in reports] == ["reused", "full"]
                return alt

            folder, trials = search(prior, render_lower)
            (output/f"{label}-trials.json").write_bytes(encode(trials))
            print(label, folder.name, trials[-1], flush=True)


def verify(root, output):
    centers, ends, reports = [], [], []
    for name in ("compact", "extended"):
        for i in range(len(PHRASES)):
            label = f"{i}-{name}"
            base, alt = root/label, output/label
            trials = json.loads((output/f"{label}-trials.json").read_bytes())
            assert 1 <= len(trials) <= 9 and not any(t["selected"] for t in trials[:-1])
            for index in range(1, len(trials)):
                extra = output/f"{label}-alt{index}"
                if extra.exists():
                    assert not select(base, alt)[1]["selected"]
                    alt = extra
            folder = output/(label+"-preview")
            report = save(base, alt, folder)
            reports.append(report)
            assert report["startFrame"] == 21600 and report["frameCount"] == 65280
            assert report["takes"][0]["phase"] == 0 and report["takes"][1]["phase"] == trials[-1]["phase"]
            x, y = report["takes"]
            assert len(y["bands"]["vowels"]) == 7
            assert bands_ok(x["bands"], y["bands"]) and not bands_ok(y["bands"], x["bands"])
            assert not bands_ok(None, y["bands"]) and not bands_ok(x["bands"], None)
            assert y["release"]["rmsDb"] <= x["release"]["rmsDb"]
            assert y["phrase"]["worstDb"] > x["phrase"]["worstDb"]
            assert y["phrase"]["rmsDb"] < x["phrase"]["rmsDb"]
            if i == 5:
                assert report["selected"] and x["release"]["worstDb"] < -6
                assert y["release"]["worstDb"] > -1
            selected = alt if report["selected"] else base
            job, pcm, _ = previous(selected, 1)
            assert [t["bpm"] for t in job["tempos"]] == [120, 100]
            low, lead = samples(pcm), samples(previous(base, 0)[1])
            mix = read_stem(folder/"selected.wav")
            assert all(v == (a+b)//2 for v, a, b in zip(mix, lead, low, strict=True))
            if report["selected"]:
                assert mix == read_stem(alt/"mix.wav")
            for p, note in zip(job["phonemes"][1::2], job["notes"], strict=True):
                mid = (p["startFrame"]+p["endFrame"])//2-21600
                centers.append(abs(pitch_error(low, mid-720, note["midi"])))
            ends.append(pitch_error(low, job["phonemes"][-1]["endFrame"]-21600-1728,
                                    job["notes"][-1]["midi"]))
    assert len(centers) == 112 and max(centers) < 1
    assert sum(r["selected"] for r in reports) == 16
    print("center max and end mean", max(centers), mean(ends), flush=True)
    for pick in (0, 1, None):
        rows = [r["takes"][r["selected"] if pick is None else pick] for r in reports]
        print("bands", mean(r["bands"]["meanAbsDb"] for r in rows),
              max(r["bands"]["maxAbsDb"] for r in rows), flush=True)
        print(pick, min(r["phrase"]["worstDb"] for r in rows),
              mean(r["phrase"]["rmsDb"] for r in rows),
              min(r["release"]["worstDb"] for r in rows), flush=True)
    try:
        select(root/"0-compact", output/"1-compact")
    except ValueError:
        pass
    else:
        raise AssertionError("accepted a different score")
    # Pin the chosen lower phase through an edit, without changing the lead.
    data = json.loads(score(5))
    data["tracks"][1]["clips"][0]["notes"][-1]["pitch"] += 2
    cmd = command("extended")+["--phrase-contour"]
    routes = {"voice.lower": cmd+["--pulse-phase", "0.125"]}
    edit, fresh = output/"edit", output/"fresh"
    modes = run(encode(data), edit, cmd, routes=routes, strict=True, mix=True, reuse=output/"5-extended")
    assert [r["mode"] for r in modes] == ["reused", "partial"]
    run(encode(data), fresh, cmd, routes=routes, strict=True, mix=True)
    assert previous(edit, 1) == previous(fresh, 1)
    assert (edit/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()


if __name__ == "__main__":
    root, output = map(Path, sys.argv[1:])
    prepare(root, output)
    verify(root, output)
