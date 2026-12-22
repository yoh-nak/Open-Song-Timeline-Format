"""Preview and stage a bounded MusicXML tempo edit against Core."""

import hashlib
import json
import re
from decimal import Decimal, localcontext
from fractions import Fraction
from typing import TypedDict

from . import ByteSequence
from ._json import _array_value_tokens, _object_field_token
from ._lite import ConversionResult
from ._musicxml import CORE_LIMIT, MAX_BYTES, TempoError, inspect_initial_tempo
from ._validation import inspect_native_core_candidate


NOTATION_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}")


class MusicXmlInitialTempoPreview(TypedDict):
    """Review data and exact identities for the two opening tempo inputs."""

    baseSha256: str
    sourceSha256: str
    source: dict[str, object]
    diagnostics: list[dict[str, object]]
    playback: dict[str, object]
    notation: dict[str, object]


def _validated_inputs(xml, score, measure_id, mark_id):
    if not isinstance(xml, (bytes, bytearray)) or not isinstance(score, (bytes, bytearray)):
        raise TempoError("invalid-input", "Expected MusicXML and Core byte sequences.")
    if any(value is not None and not isinstance(value, str) for value in (measure_id, mark_id)):
        raise TempoError("invalid-input", "Specify the measure and mark IDs as strings.")
    if len(xml) > MAX_BYTES or len(score) > CORE_LIMIT:
        raise TempoError("input-limit", "The MusicXML or Core input exceeds the preview limits.")
    return bytes(xml), bytes(score)


def preview_musicxml_initial_tempo(
    xml: bytes | bytearray, score: bytes | bytearray, *,
    measure_id: str | None = None, mark_id: str | None = None,
) -> MusicXmlInitialTempoPreview:
    """Preview a MusicXML 4.0 opening tempo edit against OSTF Core 6.0.0."""
    xml, score = _validated_inputs(xml, score, measure_id, mark_id)
    return plan_initial_tempo(xml, score, measure_id=measure_id, mark_id=mark_id)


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
    if bpm > 1000:
        raise TempoError("tempo-out-of-range", "Core playback tempo cannot exceed 1000 BPM.")
    changes = core["timeline"]["tempoChanges"]
    if any(type(change) is not dict or not is_json_integer(change.get("at")) or change["at"] < 0 for change in changes):
        raise TempoError("invalid-tempo-map", "Existing tempo events need nonnegative integer source ticks.")
    if any(type(change.get("bpm")) not in (Decimal, int) or not 0 < change["bpm"] <= 1000 for change in changes):
        raise TempoError("invalid-tempo-map", "Each saved playback tempo must be above 0 and at most 1000 BPM.")
    origin = [change for change in changes if change["at"] == 0]
    if len(origin) > 1:
        raise TempoError("playback-conflict", "The score already has multiple tempo changes at tick 0.")
    if origin:
        if origin[0]["bpm"] != bpm:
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


def plan_initial_tempo(xml, score, *, measure_id=None, mark_id=None) -> MusicXmlInitialTempoPreview:
    """Plan one paired change, or fail without returning a partial plan."""
    source, diagnostics = inspect_initial_tempo(xml)
    inspect_native_core_candidate(score, CORE_LIMIT)
    core = json.loads(score, parse_float=Decimal)
    return {
        "baseSha256": hashlib.sha256(score).hexdigest(),
        "sourceSha256": hashlib.sha256(xml).hexdigest(),
        "source": source,
        "diagnostics": diagnostics,
        "playback": plan_playback(core, source),
        "notation": plan_notation(core, source, measure_id, mark_id),
    }


def prepend_item(text, parent, field, item):
    array = _object_field_token(text, parent, field)
    separator = "," if next(_array_value_tokens(text, array), None) is not None else ""
    offset = array.end()
    return text[:offset] + item + separator + text[offset:]


def stage_mark(text, proposal, marks_present):
    tempo = proposal["tempo"]
    fields = {key: proposal[key] for key in ("kind", "code", "anchor")}
    fields["id"] = proposal["markId"]
    printed = json.dumps({"beatType": tempo["beatType"], "dots": tempo["dots"]}, separators=(",", ":"))
    # The plan was recomputed from the source. Preserve its exact decimal JSON number.
    printed = printed[:-1] + ',"perMinute":' + tempo["perMinuteDecimal"] + "}"
    item = json.dumps(fields, separators=(",", ":"))[:-1] + ',"tempo":' + printed + "}"
    notation = _object_field_token(text, 0, "notation")
    if marks_present:
        return prepend_item(text, notation.start(), "marks", item)
    offset = notation.end()
    return text[:offset] + '"marks":[' + item + '],' + text[offset:]


def _check_preview(xml, score, expected_source_sha256, expected_base_sha256, measure_id, mark_id):
    if len(xml) > MAX_BYTES or len(score) > CORE_LIMIT:
        raise TempoError("input-limit", "The MusicXML or Core input exceeds the preview limits.")
    xml, score = bytes(xml), bytes(score)
    if hashlib.sha256(xml).hexdigest() != expected_source_sha256:
        raise TempoError("source-changed", "The MusicXML bytes changed after the preview.")
    if hashlib.sha256(score).hexdigest() != expected_base_sha256:
        raise TempoError("base-changed", "The Core bytes changed after the preview.")

    return xml, score, plan_initial_tempo(xml, score, measure_id=measure_id, mark_id=mark_id)


def _apply_preview(xml, score, plan, measure_id):
    playback, notation = plan["playback"], plan["notation"]
    if playback["action"] == "reuse" and notation["action"] != "insert":
        return score

    text = score.decode("utf-8")
    if playback["action"] == "insert":
        timeline = _object_field_token(text, 0, "timeline")
        item = '{"at":0,"bpm":' + playback["bpmDecimal"] + "}"
        text = prepend_item(text, timeline.start(), "tempoChanges", item)
    if notation["action"] == "insert":
        marks_present = "marks" in json.loads(score)["notation"]
        text = stage_mark(text, notation, marks_present)
    candidate = text.encode("utf-8")

    # Reopen the candidate through the SDK and check that another preview reuses both values.
    reopened = plan_initial_tempo(xml, candidate, measure_id=measure_id)
    if (reopened["playback"]["action"] != "reuse"
            or reopened["notation"]["action"] not in ("reuse", "none")
            or reopened["notation"].get("markId") != notation.get("markId")):
        raise TempoError("candidate-mismatch", "The reopened Core did not retain the staged tempo and mark.")
    return candidate


def stage_initial_tempo(
    xml: bytes, score: bytes, *, expected_source_sha256: str, expected_base_sha256: str,
    measure_id: str | None = None, mark_id: str | None = None,
) -> bytes:
    """Return validated Core bytes while leaving the original XML and Core intact."""
    xml, score, plan = _check_preview(
        xml, score, expected_source_sha256, expected_base_sha256, measure_id, mark_id,
    )
    return _apply_preview(xml, score, plan, measure_id)


def stage_initial_tempo_result(
    xml: bytes, score: bytes, *, expected_source_sha256: str, expected_base_sha256: str,
    measure_id: str | None = None, mark_id: str | None = None, allow_omissions: bool = False,
) -> ConversionResult:
    """Try the ConversionResult envelope for the bounded opening tempo operation."""
    if type(allow_omissions) is not bool:
        raise TempoError("invalid-omission-policy", "Specify a boolean for the omission policy.")
    xml, score, plan = _check_preview(
        xml, score, expected_source_sha256, expected_base_sha256, measure_id, mark_id,
    )
    losses = plan["diagnostics"]
    report = {
        "scope": "opening-tempo",
        "policy": "allow-loss" if allow_omissions else "strict",
        "source": {"format": "MusicXML", "version": "4.0", "sha256": plan["sourceSha256"], "byteLength": len(xml)},
        "base": {"format": "OSTF", "version": "6.0.0", "sha256": plan["baseSha256"], "byteLength": len(score)},
        "losses": losses,
    }
    if losses and not allow_omissions:
        return ConversionResult("rejected", None, report)
    candidate = ByteSequence.capture(_apply_preview(xml, score, plan, measure_id), CORE_LIMIT)
    identity = candidate.identify()
    report["output"] = {
        "format": "OSTF", "version": "6.0.0", "sha256": identity.sha256, "byteLength": identity.byte_length,
    }
    return ConversionResult("partial" if losses else "complete", candidate, report)


def stage_musicxml_initial_tempo(
    xml: bytes | bytearray, score: bytes | bytearray, *,
    expected_source_sha256: str, expected_base_sha256: str,
    measure_id: str | None = None, mark_id: str | None = None, allow_omissions: bool = False,
) -> ConversionResult:
    """Stage the reviewed opening tempo edit, refusing reported omissions by default."""
    xml, score = _validated_inputs(xml, score, measure_id, mark_id)
    if any(not isinstance(value, str) or re.fullmatch(r"[0-9a-f]{64}", value) is None
           for value in (expected_source_sha256, expected_base_sha256)):
        raise TempoError("invalid-input", "Use the lowercase SHA-256 values from the preview.")
    return stage_initial_tempo_result(
        xml, score, expected_source_sha256=expected_source_sha256, expected_base_sha256=expected_base_sha256,
        measure_id=measure_id, mark_id=mark_id, allow_omissions=allow_omissions,
    )
