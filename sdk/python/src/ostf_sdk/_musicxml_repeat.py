"""Bounded MusicXML repeat imports against explicitly mapped Core measures."""

from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
import json
from typing import Literal, NotRequired, TypedDict

from . import ByteSequence, MAX_SAFE_INTEGER
from ._json import _append_validated_root_array_member
from ._lite import ConversionResult
from ._musicxml import CORE_LIMIT, MAX_BYTES, TempoError
from ._musicxml_repeat_navigation import read_repeat_order
from ._musicxml_tempo import NOTATION_ID, is_json_integer
from ._validation import inspect_native_core_candidate, read_core_visit_note_window


class _RepeatPreviewFields(TypedDict):
    sourceSha256: str
    baseSha256: str
    mappingSha256: str
    notationPartId: str
    action: Literal["insert", "reuse"]
    ppq: int
    performanceDurationTicks: int
    measureRanges: list[dict[str, object]]
    plan: dict[str, object]
    diagnostics: NotRequired[list[dict[str, object]]]


class MusicXmlRepeatPreview(_RepeatPreviewFields):
    """Review a proposed finite plan and the exact XML, Core and mapping inputs."""

    kind: Literal["MusicXMLRepeatImportPreview"]


def require(condition, code, message):
    if not condition:
        raise TempoError(code, message)


def read_document(source, code):
    def unique(rows):
        result = dict(rows)
        require(len(result) == len(rows), code, "Duplicate JSON member.")
        return result

    def reject_constant(_token):
        raise TempoError(code, "Expected a finite JSON number.")

    try:
        return json.loads(source.decode("utf-8"), object_pairs_hook=unique, parse_constant=reject_constant)
    except (ValueError, RecursionError) as error:
        if isinstance(error, TempoError):
            raise
        raise TempoError(code, "Expected bounded UTF-8 JSON.") from error


def read_mapping(source, labels):
    mapping = read_document(source, "invalid-repeat-mapping")
    require(isinstance(mapping, dict) and set(mapping) == {"notationPartId", "measures"}
            and isinstance(mapping["notationPartId"], str) and NOTATION_ID.fullmatch(mapping["notationPartId"])
            and isinstance(mapping["measures"], list),
            "invalid-repeat-mapping", "Supply a Notation part ID and an ordered list of measure mappings.")
    rows = mapping["measures"]
    require(len(rows) == len(labels), "invalid-repeat-mapping", "Map every MusicXML measure once, in written order.")
    for label, row in zip(labels, rows, strict=True):
        require(isinstance(row, dict) and set(row) == {"musicXmlMeasure", "notationMeasureId", "coreSectionId"}
                and row["musicXmlMeasure"] == label
                and all(isinstance(row[key], str) and NOTATION_ID.fullmatch(row[key])
                        for key in ("notationMeasureId", "coreSectionId")),
                "invalid-repeat-mapping", f"MusicXML measure {label} needs explicit Notation and Core section IDs.")
    for key in ("notationMeasureId", "coreSectionId"):
        require(len({row[key] for row in rows}) == len(rows),
                "invalid-repeat-mapping", f"Each {key} can be used only once.")
    return mapping


def map_ranges(core, timing, mapping):
    notation = core.get("notation", {})
    part_id = mapping["notationPartId"]
    measures = {measure["id"]: measure for measure in notation.get("measures", []) if measure["partId"] == part_id}
    section_rows = core["timeline"]["sections"]
    sections = {section["id"]: section for section in section_rows}
    require(len(sections) == len(section_rows), "repeat-target-measure", "Core section IDs must be unique.")
    duration = core["timeline"].get("duration")
    require(is_json_integer(duration) and duration > 0, "repeat-target-clock", "Core needs a positive timeline duration.")
    previous_order = None
    origin = None
    ranges = []
    for row, authored in zip(mapping["measures"], timing["measureRanges"], strict=True):
        label = row["musicXmlMeasure"]
        measure = measures.get(row["notationMeasureId"])
        section = sections.get(row["coreSectionId"])
        require(measure is not None and measure.get("nonControlling", False) is False and section is not None,
                "repeat-target-measure", f"Measure {label}: select a controlling Notation measure and an existing Core section.")
        order = measure.get("order")
        require(is_json_integer(order) and 0 <= order <= MAX_SAFE_INTEGER
                and (previous_order is None or order == previous_order + 1),
                "repeat-target-order", f"Measure {label}: mapped Notation measures must be contiguous in written order.")
        previous_order = order
        span = measure.get("durationQuarter")
        require(isinstance(span, dict) and all(is_json_integer(span.get(key)) and 0 < span[key] <= MAX_SAFE_INTEGER
                                               for key in ("numerator", "denominator")),
                "repeat-target-clock", f"Measure {label}: Notation needs a positive rational duration.")
        quarter_length = Fraction(int(span["numerator"]), int(span["denominator"]))
        start, length = section["start"], section["duration"]
        source = authored["sourceRange"]
        require(is_json_integer(start) and is_json_integer(length) and start >= 0 and start + length <= duration,
                "repeat-target-clock", f"Measure {label}: the mapped Core section must fit the declared timeline.")
        if origin is None:
            origin = int(start)
        require(quarter_length * timing["ppq"] == length == source["duration"] and start - origin == source["start"],
                "repeat-target-clock", f"Measure {label}: MusicXML, Notation and Core section ranges disagree.")
        ranges.append({**row, "sourceRange": {"start": int(start), "duration": int(length)}})
    return origin, ranges


def _plan_repeat_import(xml, score, mapping_source, *, plan_id):
    require(len(xml) <= MAX_BYTES and len(score) <= CORE_LIMIT and len(mapping_source) <= MAX_BYTES,
            "input-limit", "The MusicXML, Core or mapping input exceeds the preview limits.")
    require(isinstance(plan_id, str) and NOTATION_ID.fullmatch(plan_id),
            "invalid-repeat-plan-id", "Supply a valid Performance Plan ID.")
    checked = inspect_native_core_candidate(score, CORE_LIMIT)
    core = json.loads(score, parse_float=Decimal)
    timing = read_repeat_order(xml, ppq=checked.ppq)
    mapping = read_mapping(mapping_source, timing["writtenMeasureOrder"])
    origin, ranges = map_ranges(core, timing, mapping)
    plan = timing["corePerformancePlan"]
    plan["id"] = plan_id
    for visit in plan["visits"]:
        visit["sourceRange"]["start"] += origin
    existing = [row for row in core.get("performancePlans", []) if row["id"] == plan_id]
    require(not existing or existing == [plan], "repeat-plan-conflict", "A different Performance Plan already uses this ID.")
    return {
        "kind": "MusicXMLRepeatImportPreview",
        "sourceSha256": sha256(xml).hexdigest(), "baseSha256": sha256(score).hexdigest(),
        "mappingSha256": sha256(mapping_source).hexdigest(), "notationPartId": mapping["notationPartId"],
        "action": "reuse" if existing else "insert", "ppq": timing["ppq"],
        "performanceDurationTicks": timing["performanceDurationTicks"], "measureRanges": ranges, "plan": plan,
        **({"diagnostics": timing["diagnostics"]} if "diagnostics" in timing else {}),
    }


def require_reviewed_repeat_inputs(xml, score, mapping, accepted):
    require(isinstance(accepted, dict), "repeat-preview-mismatch", "Supply the accepted repeat preview object.")
    require(len(xml) <= MAX_BYTES and len(score) <= CORE_LIMIT and len(mapping) <= MAX_BYTES,
            "input-limit", "The MusicXML, Core or mapping input exceeds the preview limits.")
    for field, data, name in (("sourceSha256", xml, "source"), ("baseSha256", score, "base"),
                              ("mappingSha256", mapping, "mapping")):
        require(accepted.get(field) == sha256(data).hexdigest(), f"{name}-changed", f"The {name} bytes changed after preview.")


def require_matching_repeat_preview(accepted, preview):
    try:
        accepted_text = json.dumps(accepted, sort_keys=True, allow_nan=False)
    except (TypeError, ValueError, RecursionError) as error:
        raise TempoError("repeat-preview-mismatch", "The accepted preview is not JSON data.") from error
    require(accepted_text == json.dumps(preview, sort_keys=True),
            "repeat-preview-mismatch", "The accepted preview does not match the recomputed plan.")


def _apply_repeat_preview(xml, score, mapping, *, plan_id, preview):
    candidate = score
    if preview["action"] == "insert":
        plan = preview["plan"]
        if "performancePlans" in json.loads(score):
            candidate = _append_validated_root_array_member(score, "performancePlans", plan, CORE_LIMIT).copy_bytes()
        else:
            offset = len(score) - len(score.lstrip(b" \t\r\n")) + 1
            field = json.dumps({"performancePlans": [plan]}, separators=(",", ":")).encode()[1:-1]
            candidate = ByteSequence.capture(score[:offset] + field + b"," + score[offset:], CORE_LIMIT).copy_bytes()
    reopened = _plan_repeat_import(xml, candidate, mapping, plan_id=plan_id)
    require(reopened["action"] == "reuse", "repeat-candidate-mismatch", "The reopened Core did not retain the planned Visits.")
    read_core_visit_note_window(candidate, plan_id, 0, preview["performanceDurationTicks"], CORE_LIMIT, 100000)
    return candidate


def _repeat_inputs(xml, score, mapping):
    inputs = (xml, score, mapping)
    require(all(isinstance(value, (bytes, bytearray)) for value in inputs),
            "invalid-input", "Expected MusicXML, Core and measure mapping byte sequences.")
    require(len(xml) <= MAX_BYTES and len(score) <= CORE_LIMIT and len(mapping) <= MAX_BYTES,
            "input-limit", "The MusicXML, Core or mapping input exceeds the preview limits.")
    return bytes(xml), bytes(score), bytes(mapping)


def preview_musicxml_repeat(
    xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str,
) -> MusicXmlRepeatPreview:
    """Review one finite repeat with exact MusicXML, Notation and Core measure ranges."""
    xml, score, mapping = _repeat_inputs(xml, score, mapping)
    return _plan_repeat_import(xml, score, mapping, plan_id=plan_id)


def stage_musicxml_repeat(
    xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *,
    plan_id: str, accepted: MusicXmlRepeatPreview, allow_omissions: bool = False,
) -> ConversionResult:
    """Stage the accepted repeat plan and report the input and candidate identities."""
    xml, score, mapping = _repeat_inputs(xml, score, mapping)
    require(type(allow_omissions) is bool, "invalid-input", "Expected a boolean omission policy.")
    require_reviewed_repeat_inputs(xml, score, mapping, accepted)
    preview = _plan_repeat_import(xml, score, mapping, plan_id=plan_id)
    require_matching_repeat_preview(accepted, preview)
    losses = preview.get("diagnostics", [])
    report = {
        "scope": "repeat-plan",
        "source": {"format": "MusicXML", "version": "4.0", "sha256": sha256(xml).hexdigest(), "byteLength": len(xml)},
        "base": {"format": "OSTF", "version": "6.0.0", "sha256": sha256(score).hexdigest(), "byteLength": len(score)},
        "mapping": {"sha256": sha256(mapping).hexdigest(), "byteLength": len(mapping)},
        "losses": losses,
    }
    if losses and not allow_omissions:
        return ConversionResult("rejected", None, report)
    output = _apply_repeat_preview(xml, score, mapping, plan_id=plan_id, preview=preview)
    candidate = ByteSequence.capture(output, CORE_LIMIT)
    report["output"] = {"format": "OSTF", "version": "6.0.0", **candidate.identify().as_dict()}
    return ConversionResult("partial" if losses else "complete", candidate, report)
