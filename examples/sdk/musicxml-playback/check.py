"""Check the bounded MusicXML sample and replay its expected Visits with the SDK."""

import json
from copy import deepcopy
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree as ET

from ostf_sdk import read_core_visit_note_window
from read_initial_tempo import read_initial_tempo
from read_repeat_order import read_repeat_order


def check(actual, expected, subject):
    if actual != expected:
        raise SystemExit(f"{subject}: expected {expected!r}, got {actual!r}")


def read_navigation(part, repeat_count):
    measures = part.findall("measure")
    opening = measures[0].find("barline[@location='left']/repeat")
    closing = measures[1].find("barline[@location='right']/repeat")
    check((opening.get("direction"), closing.get("direction")), ("forward", "backward"), "repeat directions")
    endings = []
    for measure in measures[1:]:
        start = measure.find("barline[@location='left']/ending")
        end = measure.find("barline[@location='right']/ending")
        check((start.get("type"), end.get("number")), ("start", start.get("number")), "ending pair")
        endings.append({
            "measure": int(measure.get("number")),
            "pass": int(start.get("number")),
            "text": start.text,
            "endingType": {"stop": "closed", "discontinue": "open"}[end.get("type")],
        })
    return {
        "repeatStartMeasure": int(measures[0].get("number")),
        "repeatEndMeasure": int(measures[1].get("number")),
        "repeatCount": repeat_count,
        "endings": endings,
    }


def read_directions(parts, ppq):
    marks = []
    wedges = []
    lengths = {}
    for part in parts:
        divisions = int(part.findtext("measure/attributes/divisions"))
        for measure in part.findall("measure"):
            cursor = 0
            for element in measure:
                if element.tag == "note":
                    cursor += Fraction(int(element.findtext("duration")) * ppq, divisions)
                elif element.tag == "direction":
                    metronome = element.find("direction-type/metronome")
                    if metronome is not None:
                        marks.append((metronome, element.find("sound")))
                    wedge = element.find("direction-type/wedge")
                    if wedge is not None:
                        wedges.append((part.get("id"), int(element.findtext("staff")), element.findtext("voice"),
                                       wedge.get("number"), wedge.get("type"), cursor))
            number = int(measure.get("number"))
            check(cursor, lengths.setdefault(number, cursor), f"measure {number} duration in both parts")
    [(metronome, sound)] = marks
    tempo = {
        "beatType": metronome.findtext("beat-unit"),
        "dots": len(metronome.findall("beat-unit-dot")),
        "perMinute": Fraction(metronome.findtext("per-minute")),
    }
    start, end = wedges
    check(end[:5], (*start[:4], "stop"), "hairpin endpoint scope and number")
    hairpin = dict(zip(("partId", "staff", "voice"), start[:3]))
    hairpin.update(hairpinType=start[4], startTick=start[5], endTick=end[5])
    check(sum(len(part.findall(".//sound")) for part in parts), int(sound is not None), "authored playback instruction count")
    sound_bpm = None
    if sound is not None:
        check(set(sound.attrib), {"tempo"}, "only a playback tempo was authored")
        sound_bpm = Fraction(sound.get("tempo"))
    check(not any(part.findall(".//dynamics") for part in parts), True, "hairpin amplitude endpoints remain unresolved")
    return tempo, sound_bpm, hairpin, lengths


def check_tempo_cases(score, expected):
    ppq = expected["ppq"]
    for case in expected["tempoCases"]:
        variant = deepcopy(score)
        direction = next(
            direction for direction in variant.findall("part/measure/direction")
            if direction.find("direction-type/metronome") is not None
        )
        sound = direction.find("sound")
        if case["soundQuarterBpm"] is None:
            direction.remove(sound)
        else:
            sound.set("tempo", str(case["soundQuarterBpm"]))
        tempo, explicit, _, lengths = read_directions(variant.findall("part"), ppq)
        label = case["id"]
        check(tempo, expected["notation"]["tempo"], f"{label} printed tempo")
        check(explicit, case["soundQuarterBpm"], f"{label} explicit tempo")
        check(tempo["beatType"], "quarter", "fixture beat unit")
        dotted_quarters = sum(Fraction(1, 2 ** dot) for dot in range(tempo["dots"] + 1))
        derived = tempo["perMinute"] * dotted_quarters
        check(derived, expected["derivedPlayback"]["quarterBpmFromPrintedMark"], f"{label} converted BPM")
        selected, source = (derived, "metronome") if explicit is None else (explicit, "sound")
        check((selected, source), (case["selectedQuarterBpm"], case["source"]), f"{label} playback tempo")
        result = read_initial_tempo(ET.tostring(variant, encoding="utf-8"))
        check((Fraction(result["selectedQuarterBpm"]), result["selectedFrom"]), (selected, source), f"{label} adapter result")
        check(result["quarterBpmFromPrintedMark"], str(derived), f"{label} adapter metronome conversion")
        check(result["printedMark"], {**tempo, "perMinute": str(tempo["perMinute"])}, f"{label} adapter printed mark")
        check(result["soundQuarterBpm"], str(explicit) if explicit is not None else None, f"{label} adapter explicit tempo")
        seconds = (lengths[1] / ppq) * 60 / selected
        check(seconds, Fraction(case["firstMeasureSeconds"]), f"{label} first measure duration")


def check_sdk_visits(expected, route, visits):
    """Play representative notes at the start of each measure in the derived Visit order."""
    ppq = expected["ppq"]
    bar_ticks = 2 * ppq
    pitch_by_measure = {1: 72, 2: 76, 3: 77}
    score = {
        "format": "OSTF", "version": "6.0.0", "ppq": ppq,
        "song": {"title": "Two endings"},
        "timeline": {
            "duration": 3 * bar_ticks,
            "sections": [],
            "tempoChanges": [{"at": 0, "bpm": expected["authoredPlayback"]["quarterBpm"]}],
            "meterChanges": [{"at": 0, "numerator": 2, "denominator": 4}],
        },
        "harmony": {"chords": [], "scales": []}, "soundSlots": [], "resources": [],
        "lyrics": {"documents": [], "phrases": [], "units": [], "alignments": []},
        "tracks": [{
            "id": "flute", "name": "Flute", "trackType": "melodic",
            "clips": [{
                "id": "measures", "start": 0, "duration": 3 * bar_ticks,
                "notes": [
                    {"id": f"bar-{measure}", "start": (measure - 1) * bar_ticks, "duration": ppq, "pitch": pitch}
                    for measure, pitch in pitch_by_measure.items()
                ],
            }],
        }],
        "performancePlans": [route["corePerformancePlan"]],
    }
    gates = read_core_visit_note_window(
        json.dumps(score).encode(), route["corePerformancePlan"]["id"], 0, route["performanceDurationTicks"], 65536, 2000,
    )
    check(
        [(gate.note.id, gate.note.start_tick, gate.performance_start_tick, gate.performance_end_tick) for gate in gates],
        [(f"bar-{visit['measure']}", visit["sourceTick"], visit["performanceTick"], visit["performanceTick"] + ppq)
         for visit in visits],
        "finite Core Visit playback",
    )


def main():
    directory = Path(__file__).parent
    expected = json.loads((directory / "expected.json").read_text(encoding="utf-8"))
    score = ET.parse(directory / "two-endings.musicxml").getroot()
    check((score.tag, score.get("version")), ("score-partwise", "4.0"), "MusicXML root")
    parts = score.findall("part")
    check([part.get("id") for part in parts], ["P1", "P2"], "fixture parts")
    notation = expected["notation"]
    tempo, sound_bpm, hairpin, lengths = read_directions(parts, expected["ppq"])
    check(tempo, notation["tempo"], "printed tempo")
    check(sound_bpm, expected["authoredPlayback"]["quarterBpm"], "explicit playback tempo")
    check(hairpin, notation["hairpin"], "scoped hairpin")
    playback = expected["derivedPlayback"]
    check_tempo_cases(score, expected)
    check([hairpin["partId"]], playback["affectedPartIds"], "affected parts")
    check(playback["hairpinStatus"], "unresolved", "hairpin playback status")
    # The released fixture authored times="2" inside a first ending. Use a
    # separate in-memory copy without that attribute for the strict reader.
    corrected = deepcopy(score)
    for closing in corrected.findall("part/measure/barline/repeat[@direction='backward']"):
        check(closing.attrib.pop("times"), "2", "released fixture repeat count")
    route = read_repeat_order(ET.tostring(corrected, encoding="utf-8"), ppq=expected["ppq"])
    for part in parts:
        check(read_navigation(part, route["repeat"]["count"]), notation["navigation"],
              f"navigation in {part.get('id')}")
    performance_tick = 0
    visits = []
    for label, visit in zip(route["playbackMeasureOrder"], route["corePerformancePlan"]["visits"], strict=True):
        measure = int(label)
        source_range = visit["sourceRange"]
        check(source_range["duration"], lengths[measure], f"fixture measure {measure} duration")
        visits.append({"measure": measure, "sourceTick": source_range["start"], "performanceTick": performance_tick})
        performance_tick += source_range["duration"]
    check(visits, playback["visits"], "expected Visits")
    check_sdk_visits(expected, route, visits)
    print("MusicXML fixture: notation, three tempo cases, scoped hairpin and four Core Visits passed.")


if __name__ == "__main__":
    main()
