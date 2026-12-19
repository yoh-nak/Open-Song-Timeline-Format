"""Fast bilingual unison, with a common pitch and separate singer routes."""
from collections import Counter
from copy import deepcopy
from statistics import mean
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys
from unittest.mock import patch

import first_hearing
from check_long_air import compare, db
from duet_preview import read_stem, save
from unison_balance import short_balance
from check_fast_air import command, encode, fast_score, previous, run

WORDS = {"a": ("はなのめ", "ha na no me"), "e": ("へやのね", "he ja no ne"),
         "o": ("ほのかな", "ho no ka na")}


def unison(vowel, bpm):
    phrases = first_hearing.PHRASES.copy()
    phrases[4] = (*WORDS[vowel], "mi ma pa", "mi ma pa")
    with patch.object(first_hearing, "PHRASES", phrases):
        data = json.loads(fast_score(4, (bpm, 200)))
    lead, lower = [t["clips"][0]["notes"] for t in data["tracks"]]
    for left, right in zip(lead, lower, strict=True):
        right["pitch"] = left["pitch"]
    return encode(data)


def prepare(args):
    root, vowel, bpm = args
    dest = root/f"{vowel}-{bpm}"
    dest.mkdir()
    source = unison(vowel, bpm)
    (dest/"song.ostf").write_bytes(source)
    flags = ["--phrase-contour", "--long-air-blend", "--brief-h"]
    for q in range(4):
        options = ["--pulse-phase", str(q/4)] if q else []
        reports = run(source, dest/str(q), command("compact")+flags+options,
                      routes={"voice.lead": command("extended")+flags},
                      strict=True, mix=True, reuse=dest/"0" if q else None)
        assert [r["mode"] for r in reports] == ["reused" if q else "full", "full"]
    print(dest.name, flush=True)


def generate(root):
    root.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, vowel, bpm) for vowel in WORDS for bpm in (160, 240)]))


def verify(root):
    rows = []
    for vowel in WORDS:
        for bpm in (160, 240):
            dest = root/f"{vowel}-{bpm}"
            assert (dest/"song.ostf").read_bytes() == unison(vowel, bpm)
            for q in range(4):
                folder = dest/str(q)
                jobs = [previous(folder, i)[0] for i in (0, 1)]
                assert jobs[1]["capabilities"].get("pulsePhaseCycles", 0.) == q/4
                origin = jobs[0]["pcm"]["startFrame"]
                raw = read_stem(folder/"mix.wav")
                wet = save(folder, short_unison=True)
                report = json.loads((folder/"short-unison.json").read_bytes())
                regions = report["regions"]
                assert len(raw) == len(wet) and len(regions) == 7
                changed = bytearray(len(raw))
                for row in regions:
                    a, b = row["startFrame"]-origin, row["endFrame"]-origin
                    if row["mode"] == "trim":
                        changed[a+144:b-144] = bytes([1])*(b-a-288)
                        assert db(wet[a:b]) < db(raw[a:b])
                assert all(abs(y) <= abs(x) and (active or x == y)
                           for x, y, active in zip(raw, wet, changed, strict=True))
                h, v = jobs[0]["phonemes"][6:8]
                assert h["symbol"] == "h" and v["symbol"] == vowel
                a, b, c = h["startFrame"]-origin, v["startFrame"]-origin, v["endFrame"]-origin
                assert h["endFrame"] == v["startFrame"] and tuple(wet[a:b]) == raw[a:b]
                contrast = [db(z[a:b])-db(z[b:c]) for z in (raw, wet)]
                if not q:
                    assert contrast[1] > contrast[0]
                    compare(dest/"compare.wav", (raw, wet))
                rows.append(dict(vowel=vowel, bpm=bpm, phase=q/4, contrast=contrast,
                                 modes=[r["mode"] for r in regions]))
    for q in range(4):
        group = [r for r in rows if r["phase"] == q/4]
        print(q, Counter(m for r in group for m in r["modes"]),
              list(map(mean, zip(*(r["contrast"] for r in group)))))
    (root/"results.json").write_bytes(encode(rows))


def guards(folder):
    jobs = [previous(folder, i)[0] for i in (0, 1)]
    left, right = [read_stem(folder/f"{i}.wav") for i in (0, 1)]
    dry = read_stem(folder/"mix.wav")
    assert tuple(save(folder, phrase_unison=True)) == dry
    for signal, mode in (([0]*len(left), "insufficient-energy"), (left, "cancellation")):
        wet, report = short_balance(signal, [-v for v in signal], jobs)
        assert not any(wet) and {r["mode"] for r in report["regions"]} == {mode}
    for change in ("bend", "harmony", "private", "offset", "overlap"):
        other = deepcopy(jobs[1])
        p = other["phonemes"][7]
        if change == "bend":
            other["pitchCurves"].append(dict(targetNoteId=p["resolvedNoteId"]))
        elif change == "harmony":
            other["notes"][3]["midi"] -= 3
        elif change == "overlap":
            other["phonemes"].append(dict(p, id="overlap"))
        elif change == "private":
            p["namespace"] = "private"
        else:
            p["startFrame"] += 1
        wet, report = short_balance(left, right, (jobs[0], other))
        a = jobs[0]["phonemes"][7]["startFrame"]-jobs[0]["pcm"]["startFrame"]
        b = p["endFrame"]-jobs[0]["pcm"]["startFrame"]
        assert len(report["regions"]) == 6 and tuple(wet[a:b]) == dry[a:b]
    for other in (dict(jobs[1], sourceSha256="different"),
                  dict(jobs[1], pcm=dict(jobs[1]["pcm"], startFrame=0))):
        try:
            short_balance(left, right, (jobs[0], other))
        except ValueError:
            continue
        raise AssertionError("accepted incompatible stems")


if __name__ == "__main__":
    directory = Path(sys.argv[1])
    generate(directory)
    verify(directory)
    guards(directory/"a-160"/"0")
