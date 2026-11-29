"""Source-clock evaluation for bound Musical Expression lanes."""

from math import isfinite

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


def sample_expression_source_lane(project: OstfpInspection, lane_id: str, at_tick: int, max_points: int) -> dict:
    """Sample a bound lane before destination selection or interpretation."""
    if not isinstance(lane_id, str) or not lane_id or not _tick(at_tick) or not _tick(max_points):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a lane ID, Source Tick and nonnegative point limit.")
    inventory = inspect_ostfp_host_inventory(project)
    descriptor = next((doc for doc in inventory["documents"] if doc["role"] == "expression"), None)
    if descriptor is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "No active Expression document.")
    if descriptor["family"] != "OSTF-Musical-Expression" or descriptor["version"] not in ("1.0.0", "1.1.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported Expression version.")
    document = _row(parse_json(project.read_member(descriptor["path"]).copy_bytes()))
    if "extensions" in document and _row(document["extensions"]):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expression extensions require interpretation review.")
    lane = _one(_rows(document.get("lanes")), lane_id)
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
    timeline = _row(_row(parse_json(project.score.original.copy_bytes())).get("timeline"))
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
