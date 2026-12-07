"""Source-clock evaluation for bound Musical Expression lanes."""

from math import isfinite
import re

from . import MAX_SAFE_INTEGER, SdkError
from ._json import parse_json
from ._ostfp_host_inventory import inspect_ostfp_host_inventory
from ._package import OstfpInspection


_NORMALIZED = {"energy", "tension", "brightness", "warmth", "density", "complexity",
               "legato", "breathiness", "clarity", "space-width", "freedom"}
_PHYSICAL = {
    "onset-offset-ms": ("milliseconds", -1000, 1000, 0),
    "gate-ratio": ("ratio", 0.01, 16, 1),
    "onsets-per-quarter": ("events-per-quarter", 0, 64, None),
}


def _invalid(message):
    raise SdkError("SDK.INVALID_STRUCTURE", message)


def _row(value):
    if not isinstance(value, dict):
        _invalid("Expected an Expression object.")
    return value


def _rows(value):
    if not isinstance(value, list):
        _invalid("Expected an Expression array.")
    return [_row(item) for item in value]


def _one(values, identifier):
    if not isinstance(identifier, str) or not identifier:
        _invalid("Expected an Expression ID.")
    matches = [item for item in values if item.get("id") == identifier]
    if not matches:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Expression ID: " + identifier)
    if len(matches) != 1:
        _invalid("Duplicate Expression ID: " + identifier)
    return matches[0]


def _tick(value):
    return type(value) in (int, float) and 0 <= value <= MAX_SAFE_INTEGER and int(value) == value


def _bound_expression(project):
    inventory = inspect_ostfp_host_inventory(project)
    descriptor = next((doc for doc in inventory["documents"] if doc["role"] == "expression"), None)
    if descriptor is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "No active Expression document.")
    if descriptor["family"] != "OSTF-Musical-Expression" or descriptor["version"] not in ("1.0.0", "1.1.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported Expression version.")
    document = _row(parse_json(project.read_member(descriptor["path"]).copy_bytes(), require_number_round_trip=True))
    if "extensions" in document and _row(document["extensions"]):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expression extensions require interpretation review.")
    return document, _row(parse_json(project.score.original.copy_bytes())), inventory, descriptor


def sample_expression_source_lane(project: OstfpInspection, lane_id: str, at_tick: int, max_points: int) -> dict:
    """Sample a bound lane before destination selection or interpretation."""
    if not isinstance(lane_id, str) or not lane_id or not _tick(at_tick) or not _tick(max_points):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a lane ID, Source Tick and nonnegative point limit.")
    context = _bound_expression(project)
    return _sample_lane(context, _one(_rows(context[0].get("lanes")), lane_id), at_tick, max_points)


def _check_score_scoped_expression_for_visit_edit(project, max_checks):
    """Verify authored lanes whose clocks and targets are fixed by the unchanged Score."""
    context = _bound_expression(project)
    document, score, _, _ = context
    tracks = _rows(score.get("tracks"))
    vocabulary_checks = sum(1 + len(_rows(vocabulary.get("dimensions"))) for vocabulary in _rows(document.get("vocabularies")))
    track_counts = {}
    for track in tracks:
        identifier = track.get("id")
        if isinstance(identifier, str):
            track_counts[identifier] = track_counts.get(identifier, 0) + 1
    used_lane_ids = set()
    remaining = max_checks - len(tracks)
    lane_fields = {"id", "dimension", "scope", "adherence", "priority", "weight", "interpolation", "points", "instruction", "tags"}
    for lane in _rows(document.get("lanes")):
        identifier = lane.get("id")
        if not _stable_id(identifier) or identifier in used_lane_ids:
            _invalid("Invalid or duplicate Expression lane ID.")
        used_lane_ids.add(identifier)
        scope = _row(lane.get("scope"))
        target, range_ = _row(scope.get("target")), _row(scope.get("range"))
        song_scope = target.get("kind") == "song"
        refs = [] if song_scope else _rows(target.get("refs"))
        if (set(lane) - lane_fields or len(scope) != 2 or len(range_) != 3 or range_.get("kind") != "source-ticks"
                or (len(target) != 1 if song_scope else target.get("kind") != "entities" or len(target) != 2)
                or any(len(ref) != 3 or ref.get("domain") != "core" or ref.get("type") != "track"
                       or not isinstance(ref.get("id"), str) or track_counts.get(ref["id"]) != 1 for ref in refs)):
            _unsupported("Visit Comp edits require Expression lanes on Source Ticks that target the song or existing Core Tracks.")
        remaining -= 1 + len(refs) + vocabulary_checks
        if remaining < 0:
            raise SdkError("SDK.RESOURCE_LIMIT", "Expression Visit dependency check limit exceeded.")
        _sample_lane(context, lane, 0, remaining)
        remaining -= len(lane["points"])


def _sample_lane(context, lane, at_tick, max_points):
    document, score, inventory, descriptor = context
    lane_id = lane["id"]
    ref = _row(lane.get("dimension"))
    vocabs = _rows(document.get("vocabularies"))
    vocab = _one(vocabs, ref.get("vocabularyId"))
    dimension_id = ref.get("dimensionId")
    if vocab.get("namespace") != "urn:ostf:expression:basic:1" or vocab.get("version") != "1.0.0" or not isinstance(dimension_id, str):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an inline basic Expression dimension.")
    if any(other is not vocab and other.get("namespace") == vocab["namespace"] and other.get("version") == vocab["version"]
           for other in vocabs):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Vocabulary aliases require definition comparison.")
    dimension = _one(_rows(vocab.get("dimensions")), dimension_id)
    if "resourceId" in vocab or "calibrationResourceId" in dimension:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Referenced vocabulary or calibration requires separate interpretation.")
    relative = dimension_id in _NORMALIZED
    scale = ("normalized", 0, 1, 0.5) if relative else _PHYSICAL.get(dimension_id)
    if scale is None:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported basic Expression dimension.")
    unit, low, high, neutral = scale
    if (dimension.get("quantity") != ("relative-intent" if relative else "physical-target") or dimension.get("unit") != unit
            or type(dimension.get("minimum")) not in (int, float) or dimension["minimum"] != low
            or type(dimension.get("maximum")) not in (int, float) or dimension["maximum"] != high
            or (neutral is None and "neutral" in dimension)
            or (neutral is not None and (type(dimension.get("neutral")) not in (int, float) or dimension["neutral"] != neutral))):
        _invalid("Conflicting basic dimension scale.")
    scope = _row(lane.get("scope"))
    target = _row(scope.get("target"))
    if target.get("kind") == "entities":
        if not isinstance(target.get("refs"), list) or not target["refs"]:
            _invalid("Expected a nonempty Expression target.")
        for ref in target["refs"]:
            entity = _row(ref)
            if any(not isinstance(entity.get(key), str) for key in ("domain", "type", "id")):
                _invalid("Invalid Expression target reference.")
    elif target.get("kind") != "song" or "refs" in target:
        _invalid("Invalid Expression target.")
    range_ = _row(scope.get("range"))
    if range_.get("kind") != "source-ticks":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a Source Tick lane.")
    start, length = range_.get("startTick"), range_.get("durationTicks")
    timeline = _row(score.get("timeline"))
    if (not _tick(start) or not _tick(length) or not length or not _tick(start + length)
            or ("duration" in timeline and (not _tick(timeline["duration"]) or start + length > timeline["duration"]))):
        _invalid("Invalid Expression Source Tick range.")
    mode = lane.get("interpolation")
    if mode not in ("step", "linear"):
        _invalid("Invalid lane interpolation.")
    points = lane.get("points")
    if not isinstance(points, list) or not points:
        _invalid("Expected lane points.")
    if len(points) > max_points:
        raise SdkError("SDK.RESOURCE_LIMIT", "Expression lane exceeds its point budget.")
    previous_tick, previous_value, value = -1, 0, None
    for item in points:
        point = _row(item)
        x, y = point.get("atTick"), point.get("value")
        if (not _tick(x) or x <= previous_tick or (previous_tick == -1 and x != start) or x > start + length
                or type(y) not in (int, float) or not isfinite(y) or not low <= y <= high):
            _invalid("Invalid Expression lane point.")
        if x <= at_tick:
            value = y
        elif 0 <= previous_tick <= at_tick and mode == "linear":
            value = previous_value + (float(y) - previous_value) * (at_tick - previous_tick) / (x - previous_tick)
        previous_tick, previous_value = x, y
    if not start <= at_tick < start + length:
        value = None
    return dict(archiveIdentity=inventory["identity"], expressionSha256=descriptor["sha256"], path=descriptor["path"],
                laneId=lane_id, namespace=vocab["namespace"], vocabularyVersion=vocab["version"], dimensionId=dimension_id,
                unit=unit, atTick=at_tick, value=value, target=target)


def _stable_id(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value) is not None


def _numeric(value):
    return type(value) in (int, float) and isfinite(value)


def _unsupported(message):
    raise SdkError("SDK.UNSUPPORTED_FORMAT", message)


def _map_velocity(mapping, value):
    knots = _rows(mapping.get("knots"))
    if len(knots) < 2 or any(not _numeric(k.get("input")) or not _numeric(k.get("output")) for k in knots):
        _invalid("Expected finite Expression knots.")
    if any(a["input"] >= b["input"] for a, b in zip(knots, knots[1:])):
        _invalid("Invalid Expression knot order.")
    if mapping.get("interpolation") not in ("step", "linear") or mapping.get("outsideDomain") not in ("reject", "clamp"):
        _invalid("Unknown Expression mapping rule.")
    if mapping.get("rounding") != "nearest-ties-to-even":
        return "domain-violation"
    low, high = knots[0]["input"], knots[-1]["input"]
    if not low <= value <= high and mapping["outsideDomain"] == "reject":
        return "outside-mapping-domain"
    output = knots[-1]["output"]
    if value <= low:
        output = knots[0]["output"]
    elif value < high:
        for a, b in zip(knots, knots[1:]):
            if value <= b["input"]:
                output = a["output"]
                if value == b["input"]:
                    output = b["output"]
                elif mapping["interpolation"] == "linear":
                    output += (float(b["output"]) - output) * (value - a["input"]) / (float(b["input"]) - a["input"])
                break
    velocity = round(output) if isfinite(output) else 0
    return velocity if 1 <= velocity <= 127 else "domain-violation"


def interpret_expression_velocity(project: OstfpInspection, interpretation_id: str, report_id: str, max_points: int, permits) -> dict:
    """Evaluate one source-clock note velocity mapping after the host checks bound constraints."""
    if not _stable_id(interpretation_id) or not _stable_id(report_id) or not _tick(max_points) or not callable(permits):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected interpretation and report IDs, a point limit and a host review.")
    context = _bound_expression(project)
    document, score, inventory, descriptor = context
    if any(r.get("id") == report_id for r in _rows(document.get("reports", []))):
        _invalid("Expression report ID already exists.")
    plan = _one(_rows(document.get("interpretations")), interpretation_id)
    mappings = _rows(plan.get("mappings"))
    if len(mappings) != 1:
        _unsupported("Expected a single velocity mapping.")
    mapping = mappings[0]
    destination = _row(mapping.get("destination"))
    entity = _row(destination.get("entity"))
    if destination.get("parameter") != "note-velocity" or entity.get("domain") != "core" or entity.get("type") != "note":
        _unsupported("Expected a Core note-velocity destination.")
    at, clip_id, note_id = mapping.get("atTick"), entity.get("ownerId"), entity.get("id")
    if not _tick(at) or not all(_stable_id(i) for i in (mapping.get("id"), clip_id, note_id)):
        _invalid("Invalid note mapping identity or tick.")

    def result(reason, lanes, value=None):
        evaluation = dict(mappingId=mapping["id"], status="proposed" if reason is None else "unresolved",
                          contributingLaneIds=[lane["id"] for lane in lanes], reasonCodes=[] if reason is None else [reason])
        if value is not None:
            evaluation["value"] = value
        return dict(archiveIdentity=inventory["identity"], expressionSha256=descriptor["sha256"],
                    report=dict(id=report_id, interpretationId=interpretation_id, basis="implementation-report",
                                evaluations=[evaluation]))

    tracks = _rows(score.get("tracks"))
    track_ids = [track.get("id") for track in tracks]
    if not all(_stable_id(i) for i in track_ids) or len(set(track_ids)) != len(tracks):
        _invalid("Invalid or ambiguous Score track IDs.")
    owners = [(t, c) for t in tracks for c in _rows(t.get("clips", [])) if c.get("id") == clip_id]
    if len(owners) != 1:
        return result("missing-target", [])
    track, clip = owners[0]
    notes = [n for n in _rows(clip.get("notes", [])) if n.get("id") == note_id]
    if len(notes) != 1:
        return result("missing-target", [])
    if not _tick(clip.get("start")) or not _tick(notes[0].get("start")) or not _tick(clip["start"] + notes[0]["start"]):
        _invalid("Invalid Core Note onset.")
    if at != clip["start"] + notes[0]["start"]:
        return result("scope-mismatch", [])
    ids = plan.get("sourceLaneIds")
    if not isinstance(ids, list) or not ids or not all(_stable_id(i) for i in ids) or len(set(ids)) != len(ids):
        _invalid("Invalid sourceLaneIds.")
    if len(ids) > 16:
        raise SdkError("SDK.RESOURCE_LIMIT", "At most sixteen selected lanes are supported.")
    active, remaining = [], max_points
    dimension, lanes = _row(mapping.get("dimension")), _rows(document.get("lanes"))
    for lane_id in ids:
        lane = _one(lanes, lane_id)
        ref = _row(lane.get("dimension"))
        if any(ref.get(k) != dimension.get(k) for k in ("vocabularyId", "dimensionId")):
            _unsupported("Expected one dimension for all selected lanes.")
        sample = _sample_lane(context, lane, at, remaining)
        remaining -= len(lane["points"])
        target = sample["target"]
        contains = target["kind"] == "song"
        if not contains:
            for ref in _rows(target.get("refs")):
                if ref.get("domain") != "core" or ref.get("type") != "track" or "ownerId" in ref:
                    _unsupported("Expected a song or Core Track selector.")
                if ref.get("id") not in track_ids:
                    return result("missing-target", [])
                contains |= ref["id"] == track["id"]
        if (lane.get("adherence") not in ("required", "preferred") or not _tick(lane.get("priority")) or lane["priority"] > 10000
                or "weight" in lane and (not _numeric(lane["weight"]) or lane["weight"] <= 0)):
            _invalid("Invalid Expression lane precedence.")
        if contains and sample["value"] is not None:
            active.append(dict(id=lane_id, value=sample["value"], required=lane["adherence"] == "required",
                               priority=lane["priority"], weight=lane.get("weight", 1)))
    if not active:
        return result("no-active-lane", [])
    policy = plan.get("resolutionPolicy")
    if policy not in ("highest-priority", "reject-conflict", "weighted-average"):
        _invalid("Invalid resolution policy.")
    contributors = [lane for lane in active if lane["required"]]
    conflict = "conflicting-required"
    if not contributors:
        contributors = active
        if policy == "highest-priority":
            priority = max(lane["priority"] for lane in active)
            contributors = [lane for lane in active if lane["priority"] == priority]
        conflict = "priority-tie" if policy == "highest-priority" else "conflicting-values"
    value = contributors[0]["value"]
    if any(lane["value"] != value for lane in contributors):
        if conflict == "conflicting-required" or policy != "weighted-average":
            return result(conflict, contributors)
        scale = max(lane["weight"] for lane in contributors)
        total = weights = 0.0
        for lane in contributors:
            weight = lane["weight"] / scale
            weights += weight
            total += weight * lane["value"]
        value = total / weights
    velocity = _map_velocity(mapping, value)
    if isinstance(velocity, str):
        return result(velocity, contributors)
    review = dict(archiveSha256=inventory["identity"]["sha256"], trackId=track["id"], clipId=clip_id, noteId=note_id,
                  atTick=at, velocity=velocity)
    if permits(review) is not True:
        return result("protected-or-strict-constraint", contributors)
    return result(None, contributors, velocity)
