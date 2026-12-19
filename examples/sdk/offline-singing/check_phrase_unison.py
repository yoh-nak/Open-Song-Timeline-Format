"""Connected Japanese and Spanish vocals with isolated and harmonized holds."""
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_moon import command, encode, lead_choices, moon
from check_palatal_flow import compare, samples
from duet_preview import read_stem, save
from negotiate import run
from reuse import previous
from unison_balance import _sustains, band_levels, band_shift, interference, phrase_balance


def song(edit=False):
    data = json.loads(moon())
    # Extend three syllables by one bar each. Leave the first tempo change
    # inside み and place the second inside Spanish no.
    timeline = data["timeline"]
    timeline["duration"] += 5760
    timeline["tempoChanges"][2]["at"] = 8640
    for group in (timeline["sections"], data["harmony"]["chords"], data["harmony"]["scales"]):
        group[-1]["duration"] += 5760
    for voice, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        clip["duration"] += 5760
        perf = clip["vocalPerformances"][0]
        for point in perf["pitchCurves"][0]["points"]:
            point["at"] += 1920
        shift = 0
        for i, note in enumerate(clip["notes"]):
            if i in (1, 14):
                note["pitch"] = 67 if i == 1 else (62 if voice and edit else 65)
            note["start"] += shift
            phones = [p for p in perf["phonemeEvents"] if p["noteId"] == note["id"]]
            for phone in phones:
                phone["start"] += shift
            if i in (1, 14, 17):
                note["duration"] += 1920
                phones[-1]["duration"] += 1920
                shift += 1920
    return encode(data)


def prepare(root, source=song, extra_flags=()):
    root.mkdir(parents=True, exist_ok=False)
    flags = ["--oral-opening", "--vibrato-level", *extra_flags]
    for label, singer, prior in (("extended", "extended", None), ("compact", "compact", "extended"),
                                 ("edit", "compact", "compact"), ("fresh", "compact", None)):
        data = source(label in ("edit", "fresh"))
        (root / (label+".ostf")).write_bytes(data)
        choices = lead_choices(data)
        (root / (label+"-lead.json")).write_bytes(choices)
        reports = run(data, root / label, command("compact-wide", True)+flags+["--vibrato-rate", "5.75"],
                      routes={"voice.lead": command(singer, True)+flags}, strict=True, mix=True,
                      voice_choices={"voice.lead": choices}, reuse=root / prior if prior else None)
        modes = [r["mode"] for r in reports]
        print(label, modes, flush=True)
        assert modes == (["full", "reused"] if label == "compact" else
                         ["reused", "partial"] if label == "edit" else ["full", "full"])


def verify(root, source=song, check_regions=None):
    expected = [(30000, 85920, "i", 67), (218400, 288600, "o", 65)]
    outputs = {}
    for label in ("extended", "compact", "edit", "fresh"):
        folder = root / label
        edited = label in ("edit", "fresh")
        assert (root / (label+".ostf")).read_bytes() == source(edited)
        (a, raw, _), (b, pcm, _) = [previous(folder, i) for i in range(2)]
        x, y = samples(raw), samples(pcm)
        dry = read_stem(folder / "mix.wav")
        wet = save(folder, phrase_unison=True)
        assert tuple(wet) == read_stem(folder / "phrase-unison.wav")
        assert len(wet) == len(dry) == 406080 and max(map(abs, wet)) < 32767
        report = json.loads((folder / "phrase-unison.json").read_bytes())
        assert report["requestIds"] == [a["requestId"], b["requestId"]]
        assert report["pcm"] == dict(a["pcm"], frameCount=406080)
        assert a["pcm"]["startFrame"] == 21600 and a["pcm"]["frameCount"] == 405600
        assert [t["bpm"] for t in a["tempos"]] == [120, 100, 80]
        assert [(p["frame"], p["value"]) for p in a["pitchCurves"][0]["points"]] == [
            (103200, 0), (121200, 25), (124800, 0)]
        for job in (a, b):
            assert [(e["symbol"], e["startFrame"]) for e in job["phonemes"]
                    if e["endFrame"] in (30000, 218400)] == [("m", 27600), ("n", 215520)]
        choices = json.loads((folder / "0.report.json").read_bytes())["ipaCandidates"]
        assert [v["candidateRank"] for v in choices] == [1 if label == "extended" else 2]*3
        regions = report["regions"]
        assert [(r["startFrame"], r["endFrame"], r["symbol"], r["midi"]) for r in regions] == (
            expected[:1] if edited else expected)
        if check_regions:
            check_regions(regions, (a, b), (x, y), edited)
        else:
            assert all("eventGroups" not in row for row in regions)
        cursor = 0
        for row in regions:
            start, end = row["startFrame"]-21600, row["endFrame"]-21600
            assert tuple(wet[cursor:start+3840]) == dry[cursor:start+3840]
            cursor = end-10560
            span = start+24000, end-12000
            for key, signal in (("before", dry), ("after", wet)):
                stats = interference(x, y, span, output=signal)
                assert all(row[key][k] == v for k, v in stats.items())
                levels = band_shift(x, y, span, band_levels(x, span), output=signal)
                assert max(map(abs, levels)) == row[key]["maxBandDb"]
            before, after = row["before"], row["after"]
            assert after["spread"] < before["spread"]-1
            assert after["deviation"] < before["deviation"]
            assert after["minimum"] >= before["minimum"]
            assert after["maxBandDb"] <= before["maxBandDb"]
            print(label, row["symbol"], before["spread"], after["spread"], flush=True)
        assert tuple(wet[cursor:]) == dry[cursor:]
        outputs[label] = wet
        if not edited:
            compare(root / (label+".wav"), [dry, wet])
    for i in range(2):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    assert previous(root / "extended", 1) == previous(root / "compact", 1)
    assert outputs["edit"] == outputs["fresh"] != outputs["compact"]
    assert outputs["edit"][:85920-21600] == outputs["compact"][:85920-21600]
    # A bent, private, overlapping or displaced event must not be treated
    # as the same unison, even when its printed lyric is unchanged.
    for case in ("curve", "private", "overlap", "shift"):
        other = deepcopy(b)
        phone = other["phonemes"][3]
        assert phone["symbol"] == "i"
        if case == "curve":
            other["pitchCurves"][0]["targetNoteId"] = phone["resolvedNoteId"]
        elif case == "private":
            phone["namespace"] = "private"
        elif case == "overlap":
            other["phonemes"].append(dict(phone, id="overlapping"))
        else:
            phone["startFrame"] += 1
        assert not (_sustains(a).keys() & _sustains(other).keys())
    quiet, report = phrase_balance(x, [0]*len(y), [a, b])
    assert [r["mode"] for r in report["regions"]] == ["insufficient-energy"]
    assert quiet == [v//2 for v in x]


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
