"""Evaluate explicitly selected native Time Maps without rounding or extrapolation."""

from dataclasses import dataclass
from fractions import Fraction

from . import ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._core_references import _rational
from ._json import parse_json
from ._package import inspect_native_ostfp_draft
from ._validation import inspect_native_core_draft
from ._zip import OstfpLimits


@dataclass(frozen=True, slots=True)
class DraftTimeMapEvaluation:
    map_id: str
    from_clock_id: str
    to_clock_id: str
    coordinate: Fraction


def _input(numerator: int, denominator: int) -> Fraction:
    if (type(numerator) is not int or type(denominator) is not int or not -MAX_SAFE_INTEGER <= numerator <= MAX_SAFE_INTEGER
            or not 1 <= denominator <= MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Time Map input coordinate.")
    coordinate = Fraction(numerator, denominator)
    if coordinate.denominator != denominator:
        raise SdkError("SDK.INVALID_STRUCTURE", "Time Map input coordinate must be reduced.")
    return coordinate


def _evaluate(score: ByteSequence, map_id: str, coordinate: Fraction, *, packaged: bool) -> DraftTimeMapEvaluation:
    model = parse_json(score.copy_bytes(), require_number_round_trip=True).get("musicalModel", {})
    time_map = next((entry for entry in model.get("timeMaps", []) if entry["id"] == map_id), None)
    if time_map is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Requested Time Map was not declared.")
    if time_map["status"] != "valid":
        raise SdkError("SDK.STALE_ARTIFACT", "Requested Time Map is not valid.")
    from_clock, to_clock = time_map["fromClockId"], time_map["toClockId"]
    if not packaged and any(clock["id"] in (from_clock, to_clock) and
                            (clock["role"] == "audioAsset" or clock["unit"] == "sampleFrame") for clock in model["clocks"]):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Audio Time Map evaluation requires a bound OSTFP package.")
    anchors = time_map["anchors"]

    def point(index, axis):
        return Fraction(*_rational(anchors[index][axis], f"/musicalModel/timeMaps/{map_id}/anchors/{index}/{axis}", nonnegative=False))

    left, right = 0, len(anchors) - 1
    if not point(left, "source") <= coordinate <= point(right, "source"):
        raise SdkError("SDK.OUT_OF_BOUNDS", "Time Map coordinate falls outside its anchors.")
    while right - left > 1:
        middle = left + (right - left) // 2
        if coordinate < point(middle, "source"):
            right = middle
        else:
            left = middle
    x0, x1 = point(left, "source"), point(right, "source")
    y0, y1 = point(left, "target"), point(right, "target")
    result = y0 + (coordinate - x0) * (y1 - y0) / (x1 - x0)
    return DraftTimeMapEvaluation(map_id, from_clock, to_clock, result)


def evaluate_draft_core_time_map(
    source: bytes | bytearray, max_byte_length: int, map_id: str, numerator: int, denominator: int,
) -> DraftTimeMapEvaluation:
    """Evaluate a verified standalone draft Score's non-audio map."""
    coordinate = _input(numerator, denominator)
    score = inspect_native_core_draft(source, max_byte_length)
    return _evaluate(score.original, map_id, coordinate, packaged=False)


def evaluate_draft_ostfp_time_map(
    source: bytes | bytearray, limits: OstfpLimits, map_id: str, numerator: int, denominator: int,
) -> DraftTimeMapEvaluation:
    """Evaluate a map with the package's verified Production ownership context."""
    coordinate = _input(numerator, denominator)
    project = inspect_native_ostfp_draft(source, limits)
    return _evaluate(project.score.original, map_id, coordinate, packaged=True)
