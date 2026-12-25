"""Evaluate two fixed review rules on separate scores. Never edit an SDK or score."""
import argparse
from dataclasses import replace
from fractions import Fraction
import json
from pathlib import Path

import capability_routes as cr
import check_route_core as core
import route_cross_history as history
from route_history import encode

LITE = "sdk/fixtures/routes-three.ostfl"
MIDI = "examples/sdk/pitch-bend-audition.ostf"
LITE_FEATURE = cr.LOCAL[-1].feature

# Authored before execution, separate from both candidate calculations.
NOTES = [
    ["lite.note.2.1", "lite.clip.2", 4880, 5360, 74, 88],
    ["lite.note.2.2", "lite.clip.2", 4320, 4880, 69, None],
    ["lite.note.2.3", "lite.clip.2", 4880, 5760, 62, 51],
    ["lite.note.3.1", "lite.clip.3", 6000, 7200, 67, 96],
]
MESSAGES = [
    dict(id="bend-up", start=240, startTick=480, type="pitchBend", value14=16383, targetNoteId="held"),
    dict(id="bend-down", start=480, startTick=720, type="pitchBend", value14=0, targetNoteId="held"),
    dict(id="center", start=720, startTick=960, type="pitchBend", value14=8192, targetNoteId="held"),
]


def lite_origins(data):
    score = json.loads(data, parse_float=Fraction)
    bar = 3840 * Fraction(score["meter"])
    origin = 0
    starts = {}
    for i, section in enumerate(score["sections"], 1):
        for j, note in enumerate(section.get("notes", []), 1):
            at = note["at"]
            quarters = Fraction(*at) if isinstance(at, list) else Fraction(at)
            tick = origin + 960 * quarters
            if tick.denominator != 1:
                raise ValueError("nonintegral tick")
            starts[f"lite.note.{i}.{j}"] = int(tick)
        origin += section["bars"] * bar
    return starts


def evaluate(data, feature, offsets, expected):
    if feature == LITE_FEATURE:
        rows = cr.sdk.read_lite_note_window(data, 0, 7200, len(data), 256)
        starts = lite_origins(data)
        def project(row):
            return [row.id, row.clip_id, row.start_tick, row.end_tick, row.pitch, row.velocity]
    elif feature == core.MIDI:
        score = json.loads(data)
        clip = score["tracks"][0]["clips"][0]
        rows = cr.sdk.read_core_midi_event_window(data, "lead", "bend", 0, 1200, len(data), 2000)
        starts = {row.id: clip["start"] + row.clip_offset_tick for row in rows}
        project = core.message
    else:
        raise ValueError("unsupported proposal")
    if len(rows) != len(offsets) or len({r.id for r in rows}) != len(rows):
        raise ValueError("unexpected row count or duplicate identity")
    trial = [replace(row, start_tick=row.start_tick + delta) for row, delta in zip(rows, offsets)]
    corrected = [replace(row, start_tick=starts[row.id]) for row in trial]
    fixed = [replace(row, start_tick=row.start_tick - 1) for row in trial]

    def matches(sequence):
        return encode(list(map(project, sequence))) == encode(expected)

    return dict(feature=feature, sha256=cr.digest(data), rows=len(rows), syntheticOffsets=offsets,
                controlMatches=matches(rows), injectedMatches=matches(trial),
                subtractOneMatches=matches(fixed), candidateMatches=matches(corrected),
                cleanUnchanged=all(row.start_tick == starts[row.id] for row in rows),
                adjusted=[dict(id=a.id, observed=a.start_tick, candidate=b.start_tick)
                          for a, b in zip(trial, corrected) if a.start_tick != b.start_tick])


def fingerprint(data):
    return cr.digest(encode(json.loads(data)))


def check(key, directory=history.STORE):
    replay = history.replay(key, directory)
    if not replay["controlPassed"] or [p["feature"] for p in replay["proposals"]] != [LITE_FEATURE, core.MIDI]:
        raise ValueError("paired review rules required")
    record = history.read(key, directory)
    used = {item["sha256"] for item in record["context"]["inputs"]}
    used.update(fingerprint(data) for _, data, _ in core.lite.fixtures())
    fixture = json.loads(core.FIXTURE.read_bytes())
    score = json.loads((cr.ROOT / fixture["source"]).read_bytes())
    track, = [t for t in score["tracks"] if t["id"] == fixture["trackId"]]
    clip, = [c for c in track["clips"] if c["id"] == fixture["clipId"]]
    original = clip["midiEvents"]
    used.add(cr.digest(encode(score)))
    for case in fixture["windows"]:
        clip["midiEvents"] = case.get("events", original)
        used.add(cr.digest(encode(score)))
    for report in record["reports"].values():
        used.add(report["core"]["sha256"])
        used.update(case["inputSha256"] for case in report["core"]["cases"])
    results = []
    for path, feature, offsets, expected in (
        (LITE, LITE_FEATURE, (3, -2, 0, 5), NOTES),
        (MIDI, core.MIDI, (-4, 0, 2), MESSAGES),
    ):
        data = (cr.ROOT / path).read_bytes()
        if cr.digest(data) in used or fingerprint(data) in used:
            raise ValueError("proposal input reused")
        used.add(fingerprint(data))
        result = evaluate(data, feature, offsets, expected)
        results.append(dict(file=path, **result))
    passed = all(x["controlMatches"] and x["candidateMatches"] and x["cleanUnchanged"]
                 and not x["injectedMatches"] and not x["subtractOneMatches"] for x in results)
    return dict(contract="local-route-holdout/1", record=key, synthetic=True, reviewOnly=True,
                evaluatorSha256=cr.digest(Path(__file__).read_bytes()), results=results, passed=passed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", help="local-cross-history/1 record ID")
    args = parser.parse_args()
    report = check(args.id)
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] else 1)
