"""Recheck the written joint preview against the phase-first listening example."""
import json
import math
from pathlib import Path
import sys

from check_palatal_flow import compare, rms, samples
from check_unison_vowels import cases, mix, pitch
from duet_preview import read_stem, save
from reuse import previous
from unison_balance import band_levels, band_shift, held_span, interference
from unison_mix import choose, write_mix


def verify_case(source, destination, prior, midi):
    report = json.loads((destination / "unison.json").read_bytes())
    folders = [source / str(i) for i in range(4)]
    assert len(report["candidates"]) == 4
    assert report["controlIndex"] == prior["selected"]
    control = folders[prior["selected"]]
    baseline = prior["candidates"][0]
    if prior["usePreview"]:
        old = read_stem(control / "vowels.wav")
        expected = prior["preview"]
    else:
        old = mix(control)
        expected = prior["candidates"][prior["selected"]]
    folder = folders[report["index"]]
    lead, raw, _ = previous(folder, 0)
    lower, pcm, _ = previous(folder, 1)
    assert (lead, raw) == previous(control, 0)[:2]
    assert report["leadRequestId"] == lead["requestId"]
    assert report["lowerRequestId"] == lower["requestId"]
    assert report["sourceSha256"] == lead["sourceSha256"] == lower["sourceSha256"]
    assert report["phase"] == lower["capabilities"].get("pulsePhaseCycles", 0)
    assert report["pcm"] == dict(lead["pcm"], frameCount=135480)
    assert report["pcm"]["startFrame"] == 21000
    assert [t["bpm"] for t in lead["tempos"]] == [120, 60]
    dry = mix(folder)
    after = read_stem(destination / "unison.wav")
    assert len(after) == len(dry) and max(map(abs, after)) < 32767
    assert after[:3000] == dry[:3000] and after[-11040:] == dry[-11040:]
    x, y = samples(raw), samples(pcm)
    span = held_span(lead, lower)
    assert span == (27000, 123000)
    measured = interference(x, y, span, output=after)
    for key, value in measured.items():
        assert math.isclose(report["after"][key], value)
    bands = band_shift(x, y, span, band_levels(x, span), output=after)
    assert math.isclose(report["after"]["maxBandDb"], max(map(abs, bands)))
    assert max(map(abs, bands)) <= baseline["maxBandDb"] + 1e-10
    assert measured["minimum"] >= baseline["minimum"] - 1e-10
    for key in ("spread", "deviation"):
        assert math.isclose(report["control"][key], expected[key])
        assert measured[key] <= expected[key] + 1e-10
    lower_pitch = pitch(pcm, midi)
    assert abs(lower_pitch["cents"]) < 1
    assert abs(lower_pitch["hz"]-prior["pitch"][1]["hz"]) < .01
    if after != old:
        compare(destination / "comparison.wav", [old, after])
        pair = read_stem(destination / "comparison.wav")
        assert len(pair) == 294960 and not any(pair[135480:159480])
        assert abs(rms(pair[:135480])-rms(pair[159480:])) < 1
    if source.name == "o76":
        held = save(folders[0], balanced_hold=True)
        prior_range = interference(samples(previous(folders[0], 0)[1]),
                                   samples(previous(folders[0], 1)[1]), span, output=held)
        assert measured["spread"] < prior_range["spread"]-2
        compare(destination / "shelf-comparison.wav", [held, after])
    print(source.name, report["index"], report["mode"], round(expected["spread"], 3),
          round(measured["spread"], 3), flush=True)
    return expected["spread"]-measured["spread"]


def verify(source, destination):
    prior = json.loads((source / "results.json").read_bytes())
    differences = {}
    for vowel, midi in cases():
        name = f"{vowel}{midi}"
        differences[name] = verify_case(source / name, destination / name, prior[name], midi)
    assert differences["i60"] > 1.5
    try:
        choose([source / "i60/0", source / "o60/1"])
    except ValueError as error:
        assert "incompatible" in str(error)
    else:
        raise AssertionError("different lyrics accepted")
    print("Improved by more than 0.1 dB", sum(v > .1 for v in differences.values()))


if __name__ == "__main__":
    source, destination = map(Path, sys.argv[1:])
    for vowel, midi in cases():
        name = f"{vowel}{midi}"
        write_mix(destination / name, [source / name / str(i) for i in range(4)])
    verify(source, destination)
