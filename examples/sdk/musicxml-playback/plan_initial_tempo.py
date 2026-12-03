"""Preview a MusicXML initial-tempo import against an existing Core score."""

import argparse
import hashlib
import json
import re
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

from ostf_sdk import SdkError, inspect_native_core_candidate

from read_initial_tempo import MAX_BYTES, TempoError, read_initial_tempo


CORE_LIMIT = 8 * 1024 * 1024
NOTATION_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}")


def exact_bpm(token):
    ratio = Fraction(token)
    with localcontext() as context:
        # The source reader accepts 32-character decimals and at most three dots.
        context.prec = 80
        bpm = Decimal(ratio.numerator) / ratio.denominator
    approximate = float(bpm)
    if not 0 < bpm <= 9007199254740991 or approximate == 0:
        raise TempoError("tempo-out-of-range", "The tempo is outside the Core reader's numeric range.")
    if approximate.is_integer() and bpm != int(approximate):
        raise TempoError("tempo-out-of-range", "The Core reader would round this tempo to an integer.")
    return bpm


def is_json_integer(value):
    return type(value) is int or (type(value) is Decimal and value == value.to_integral_value())


def plan_playback(core, source):
    bpm = exact_bpm(source["selectedQuarterBpm"])
    changes = core["timeline"]["tempoChanges"]
    if any(type(change) is not dict or not is_json_integer(change.get("at")) or change["at"] < 0 for change in changes):
        raise TempoError("invalid-tempo-map", "Existing tempo events need nonnegative integer source ticks.")
    origin = [change for change in changes if change["at"] == 0]
    if len(origin) > 1:
        raise TempoError("playback-conflict", "The score already has multiple tempo changes at tick 0.")
    if origin:
        existing = origin[0].get("bpm")
        if type(existing) not in (Decimal, int) or existing <= 0:
            raise TempoError("invalid-tempo-map", "The saved tempo at tick 0 needs a positive numeric BPM.")
        if existing != bpm:
            raise TempoError("playback-conflict", "The saved tempo at tick 0 differs from the MusicXML playback value.")
    return {"action": "reuse" if origin else "insert", "at": 0, "bpmDecimal": format(bpm, "f")}


def at_measure_opening(anchor, measure_id, events):
    if "eventId" in anchor:
        event = events[anchor["eventId"]]
        if event["measureId"] != measure_id or event["offsetQuarter"]["numerator"] != 0:
            return False
        return anchor["edge"] == "start" or event["durationQuarter"]["numerator"] == 0
    return anchor["measureId"] == measure_id and anchor["offsetQuarter"]["numerator"] == 0


def plan_notation(core, source, measure_id, mark_id):
    printed = source["printedMark"]
    if printed is None:
        return {"action": "none"}
    notation = core.get("notation", {})
    measure = next((row for row in notation.get("measures", []) if row["id"] == measure_id), None)
    if measure is None or not is_json_integer(measure.get("order")) or measure["order"] != 0:
        raise TempoError("target-measure", "Specify the existing Notation measure ID at order 0 in the mapped part.")

    per_minute = exact_bpm(printed["perMinute"])
    tempo = {"beatType": printed["beatType"], "dots": printed["dots"], "perMinute": per_minute}
    anchor = {"measureId": measure_id, "offsetQuarter": {"numerator": 0, "denominator": 1}}
    events = {event["id"]: event for event in notation["events"]}
    matches = [
        mark for mark in notation.get("marks", [])
        if mark.get("kind") == "tempo" and at_measure_opening(mark["anchor"], measure_id, events)
    ]
    if matches:
        if len(matches) != 1:
            raise TempoError("notation-conflict", "Multiple existing tempo marks occur at the target opening.")
        mark = matches[0]
        saved_tempo = mark.get("tempo")
        if (mark["anchor"] != anchor or mark.get("code") != "ostf:metronome"
                or saved_tempo != tempo or not is_json_integer(saved_tempo.get("dots"))
                or type(saved_tempo.get("perMinute")) not in (int, Decimal) or mark.get("visible", True) is not True
                or any(key in mark for key in ("partId", "staffId", "voiceId"))):
            raise TempoError("notation-conflict", "An existing mark at the target opening is different or differently scoped.")
        return {"action": "reuse", "markId": mark["id"], "anchor": anchor}

    if not mark_id or NOTATION_ID.fullmatch(mark_id) is None:
        raise TempoError("mark-id", "Supply a valid ID for the new Notation mark.")
    if mark_id == notation["id"] or any(
        row.get("id") == mark_id
        for collection in notation.values() if isinstance(collection, list)
        for row in collection if isinstance(row, dict)
    ):
        raise TempoError("mark-id-conflict", "The requested ID is already in use in Notation.")
    return {
        "action": "insert", "markId": mark_id, "anchor": anchor, "code": "ostf:metronome", "kind": "tempo",
        "tempo": {"beatType": tempo["beatType"], "dots": tempo["dots"], "perMinuteDecimal": format(per_minute, "f")},
    }


def plan_initial_tempo(xml, score, *, measure_id=None, mark_id=None):
    """Plan one paired change, or fail without returning a partial plan."""
    source = read_initial_tempo(xml)
    inspect_native_core_candidate(score, CORE_LIMIT)
    core = json.loads(score, parse_float=Decimal)
    return {
        "baseSha256": hashlib.sha256(score).hexdigest(),
        "sourceSha256": hashlib.sha256(xml).hexdigest(),
        "source": source,
        "playback": plan_playback(core, source),
        "notation": plan_notation(core, source, measure_id, mark_id),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("musicxml", type=Path)
    parser.add_argument("score", type=Path)
    parser.add_argument("--measure-id")
    parser.add_argument("--mark-id")
    args = parser.parse_args()
    try:
        with args.musicxml.open("rb") as source, args.score.open("rb") as score:
            plan = plan_initial_tempo(source.read(MAX_BYTES + 1), score.read(CORE_LIMIT + 1),
                                      measure_id=args.measure_id, mark_id=args.mark_id)
    except (OSError, SdkError, TempoError) as error:
        parser.exit(2, json.dumps({"code": getattr(error, "code", "input-read"), "message": str(error)}) + "\n")
    print(json.dumps(plan, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
