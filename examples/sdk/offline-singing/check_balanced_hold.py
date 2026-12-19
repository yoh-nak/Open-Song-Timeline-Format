"""Verify residual unison beating and spectral balance on four held syllables."""
import json
from pathlib import Path
import sys

from check_palatal_flow import compare, samples
from check_unison_phase import encode, mix, render_take
from check_unison_vowels import syllable
from duet_preview import read_stem, save
from reuse import previous
from unison_balance import _lowpass, band_levels, band_shift, held_span, interference


CASES = (("i", 76), ("o", 76), ("u", 76), ("a", 67))


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    for vowel, midi in CASES:
        label = f"{vowel}{midi}"
        source, choices = syllable(vowel, midi)
        (root / (label+".ostf")).write_bytes(source)
        (root / (label+".json")).write_bytes(choices)
        render_take(root, label, source, "5.75", 0, choices=choices)
    source, choices = syllable("i", 76)
    score = json.loads(source)
    score["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    edit = encode(score)
    (root / "edit.ostf").write_bytes(edit)
    for label, prior in (("edit", root / "i76"), ("fresh", None)):
        modes = render_take(root, label, edit, "5.75", 0, prior, choices=choices)
        assert modes == (["partial", "reused"] if prior else ["full", "full"])


def verify(root):
    impulse = [0]*121
    impulse[60] = 841
    assert _lowpass(impulse) == [max(0, 29-abs(i-60)) for i in range(121)]
    for vowel, midi in CASES:
        label = f"{vowel}{midi}"
        folder = root / label
        (a, l, _), (b, r, _) = [previous(folder, i) for i in range(2)]
        x, y = samples(l), samples(r)
        span = held_span(a, b)
        assert span == (27000, 123000) and [t["bpm"] for t in a["tempos"]] == [120, 60]
        dry = mix(folder)
        wet = save(folder, balanced_hold=True)
        assert tuple(wet) == read_stem(folder / "balanced-hold.wav")
        assert tuple(wet[:3000]) == dry[:3000] and tuple(wet[-11040:]) == dry[-11040:]
        assert len(wet) == 135480 and max(map(abs, wet)) < 32767
        report = json.loads((folder / "balanced-hold.json").read_bytes())
        assert report["requestIds"] == [a["requestId"], b["requestId"]]
        assert report["pcm"]["startFrame"] == 21000 and report["pcm"]["frameCount"] == len(wet)
        assert report["mode"] == "shelf" and report["amount"] == (.5 if vowel == "o" else 1.)
        assert -.15 <= report["gain"] <= .18
        for name, signal in (("before", dry), ("after", wet)):
            row = report[name]
            assert row["windows"] == 197
            measured = interference(x, y, span, output=signal)
            assert all(row[k] == measured[k] for k in measured)
            shifts = band_shift(x, y, span, band_levels(x, span), output=signal)
            assert row["bandsDb"] == shifts and row["maxBandDb"] == max(map(abs, shifts))
        before, after = report["before"], report["after"]
        assert after["spread"] < before["spread"]-2
        assert after["minimum"] >= before["minimum"]
        assert after["deviation"] < before["deviation"]
        assert after["maxBandDb"] <= before["maxBandDb"]
        print(label, [(row["spread"], row["maxBandDb"]) for row in (before, after)], flush=True)
        compare(root / (label+".wav"), [dry, wet])
    for i in range(2):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    for label in ("edit", "fresh"):
        folder = root / label
        assert tuple(save(folder, balanced_hold=True)) == mix(folder)
        assert json.loads((folder / "balanced-hold.json").read_bytes())["mode"] == "ineligible"
    assert mix(root / "edit") == mix(root / "fresh")


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
