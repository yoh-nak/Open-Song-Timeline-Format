"""Sustained Spanish syllables across three registers and two singer profiles."""
import json
from pathlib import Path
from statistics import mean, pstdev
import sys

from check_evolving_vibrato import POLICY
from check_palatal_flow import compare, samples
from check_unison_phase import (band_levels, band_shift, duet, encode, held_span, interference,
                                mix, render_take, select)
from duet_preview import read_stem, save
from check_vibrato_level import pitch_cents
from reuse import previous


def syllable(vowel, midi):
    data = json.loads(duet(midi))
    text = "m"+vowel
    data["song"]["title"] = data["lyrics"]["phrases"][0]["text"] = text
    unit = data["lyrics"]["units"][0]
    unit.update(text=text, pronunciation=text)
    unit["phonetics"][0].update(language="es", symbols=list(text))
    for track in data["tracks"]:
        clip = track["clips"][0]
        for note in clip["notes"]:
            note["pitch"] = midi
        for phone in clip["vocalPerformances"][0]["phonemeEvents"]:
            if phone["symbol"] == "i":
                phone["symbol"] = vowel
    policy = json.loads(POLICY)
    policy["choices"][0].update(language="es", sourceSymbols=["m"]+[vowel]*3, symbols=list(text))
    return encode(data), encode(policy)


def cases():
    for midi in (60, 76, 67):
        for vowel in "aeiou":
            yield vowel, midi


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    for vowel, midi in cases():
        source, mapping = syllable(vowel, midi)
        folder = root / f"{vowel}{midi}"
        folder.mkdir()
        (folder / "score.ostf").write_bytes(source)
        (folder / "choices.json").write_bytes(mapping)
        print(folder.name, flush=True)
        for k in (0, 2, 1, 3):
            modes = render_take(folder, str(k), source, "5.75", k/4,
                                folder / "0" if k else None, choices=mapping)
            assert modes == ["reused" if k else "full", "full"]


def pitch(raw, midi):
    x = samples(raw)
    contour = [c for i in range(8) for c in pitch_cents(x, 3000+12000*i, midi)]
    rises = [i-a/(b-a) for i, (a, b) in enumerate(zip(contour, contour[1:])) if a <= 0 < b]
    return dict(cents=mean(contour), depth=pstdev(contour),
                hz=100*(len(rises)-1)/(rises[-1]-rises[0]))


def check_case(root, vowel, midi):
    folder = root / f"{vowel}{midi}"
    assert syllable(vowel, midi) == ((folder / "score.ostf").read_bytes(),
                                    (folder / "choices.json").read_bytes())
    paths = [folder / str(i) for i in range(4)]
    index, rows = select(paths, protect_bands=True)
    standard, _ = select(paths)
    assert [row["phase"] for row in rows] == [0, .25, .5, .75]
    assert all(row["windows"] == 197 for row in rows)
    for key in ("spread", "deviation", "maxBandDb"):
        assert rows[index][key] <= rows[0][key]
    assert rows[index]["minimum"] >= rows[0]["minimum"]
    job, lead, _ = previous(paths[0], 0)
    assert [p["symbol"] for p in job["phonemes"]] == ["m"]+[vowel]*3
    assert job["units"][0]["phonetics"][0]["language"] == "es"
    assert [t["bpm"] for t in job["tempos"]] == [120, 60]
    assert job["pcm"]["startFrame"] == 21000 and job["pcm"]["frameCount"] == 135000
    old = previous(paths[0], 1)[1]
    low = previous(paths[index], 1)[1]
    contours = [pitch(raw, midi) for raw in (lead, old, low)]
    pair = [mix(paths[i]) for i in (0, index)]
    assert pair[1] == tuple((x+y)//2 for x, y in zip(samples(lead), samples(low), strict=True))
    if index:
        compare(folder / "comparison.wav", pair)
    print(folder.name, standard, index, [round(rows[i]["spread"], 2) for i in (0, index)],
          [round(row["cents"], 2) for row in contours], flush=True)
    result = dict(standard=standard, selected=index, candidates=rows, pitch=contours)
    (folder / "selection.json").write_bytes(encode(result))
    return result


def audition(folder, result):
    index = result["selected"]
    chosen = folder / str(index)
    base, row = (result["candidates"][k] for k in (0, index))
    lead, raw, _ = previous(chosen, 0)
    lower, pcm, _ = previous(chosen, 1)
    span = held_span(lead, lower)
    x, y = samples(raw), samples(pcm)
    wet = save(chosen, vowels_only=True)
    dry = mix(chosen)
    assert tuple(wet[:3000]) == dry[:3000] and tuple(wet[-11040:]) == dry[-11040:]
    score = interference(x, y, span, output=wet)
    score["bandsDb"] = band_shift(x, y, span, band_levels(x, span), output=wet)
    score["maxBandDb"] = max(map(abs, score["bandsDb"]))
    use = (score["spread"] < row["spread"] and score["deviation"] < row["deviation"]
           and score["minimum"] >= base["minimum"] and score["maxBandDb"] <= base["maxBandDb"])
    result.update(preview=score, usePreview=use)
    if result["standard"] != index:
        compare(folder / "selectors.wav", [mix(folder / str(result["standard"])), dry])
    if use or index:
        compare(folder / "audition.wav", [mix(folder / "0"), wet if use else dry])
        matched = read_stem(folder / "audition.wav")
        assert len(matched) == 294960 and not any(matched[135480:159480])
    print(folder.name, index, use, round((score if use else row)["spread"], 2), flush=True)
    return result


def verify(root):
    rows = {}
    for vowel, midi in cases():
        folder = root / f"{vowel}{midi}"
        result = json.loads((folder / "selection.json").read_bytes())
        lead, before, after = result["pitch"]
        assert max(abs(s["cents"]) for s in (lead, before, after)) < 1
        for key, limit in (("depth", .05), ("hz", .01), ("cents", .05)):
            assert abs(after[key]-before[key]) < limit
        rows[folder.name] = audition(folder, result)
    assert rows["i60"]["standard"] == 1 and rows["i60"]["selected"] == 2
    assert rows["i67"]["selected"] == 2 and rows["i67"]["usePreview"]
    assert rows["i76"]["selected"] == 0 and not rows["i76"]["usePreview"]
    (root / "results.json").write_bytes(encode(rows))


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    for vowel, midi in cases():
        check_case(destination, vowel, midi)
    verify(destination)
