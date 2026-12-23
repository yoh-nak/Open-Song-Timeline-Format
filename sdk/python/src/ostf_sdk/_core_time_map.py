"""Read the authored tempo and meter maps for a DAW's musical timeline."""

from dataclasses import dataclass

from . import ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._json import parse_json
from ._package import _placement_tempos
from ._validation import _inspect_edition_core


@dataclass(frozen=True, slots=True)
class CoreTempoPoint:
    """Source Tick and exact reduced quarter-note BPM fraction."""

    source_tick: int
    bpm_numerator: str
    bpm_denominator: str


@dataclass(frozen=True, slots=True)
class CoreMeterPoint:
    """Source Tick, time signature and optional authored denominator-unit groups."""

    source_tick: int
    numerator: int
    denominator: int
    beat_groups: tuple[int, ...] | None


@dataclass(frozen=True, slots=True)
class CoreTempoMeterMap:
    """The two independent maps on one original Score Tick clock."""

    ppq: int
    duration_ticks: int | None
    bar_origin: int | None
    tempos: tuple[CoreTempoPoint, ...]
    meters: tuple[CoreMeterPoint, ...]


def _integer(value: object, minimum: int, maximum: int) -> bool:
    return type(value) is float and minimum <= value <= maximum and value.is_integer()


def read_core_tempo_meter_map(
    source: bytes | bytearray, max_input_bytes: int, max_points: int,
) -> CoreTempoMeterMap:
    """Read the ordered step tempos and meters authored in a Core 5.4 or 6.0 score."""
    if type(max_points) is not int or not 1 <= max_points <= MAX_SAFE_INTEGER:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a positive safe tempo and meter point limit.")
    original = ByteSequence.capture(source, max_input_bytes)
    inspection = _inspect_edition_core(original)
    score = parse_json(original.copy_bytes())
    timeline = score["timeline"]
    tempos, meters = timeline["tempoChanges"], timeline["meterChanges"]
    if len(tempos) + len(meters) > max_points:
        raise SdkError("SDK.RESOURCE_LIMIT", "The tempo and meter maps exceed the point limit.", pointer="/timeline")
    for index, point in enumerate(tempos):
        if not isinstance(point, dict) or point.keys() != {"at", "bpm"}:
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected one authored step-tempo point.",
                           pointer=f"/timeline/tempoChanges/{index}")
    try:
        time_points = _placement_tempos(score, original)
    except SdkError as error:
        if error.diagnostic.code != "SDK.INVALID_STRUCTURE":
            raise
        raise SdkError("SDK.INVALID_STRUCTURE", error.diagnostic.message, pointer="/timeline/tempoChanges") from error
    result_meters = []
    previous = -1
    for index, point in enumerate(meters):
        pointer = f"/timeline/meterChanges/{index}"
        if (not isinstance(point, dict) or not {"at", "numerator", "denominator"} <= point.keys()
                or point.keys() - {"at", "numerator", "denominator", "beatGroups"}
                or not _integer(point["at"], previous + 1, MAX_SAFE_INTEGER)
                or not _integer(point["numerator"], 1, 64)
                or type(point["denominator"]) is not float or point["denominator"] not in (1, 2, 4, 8, 16, 32, 64)):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected an ordered, valid meter point.", pointer=pointer)
        groups = point.get("beatGroups")
        if "beatGroups" in point and (not isinstance(groups, list) or not 1 <= len(groups) <= 64
                                     or any(not _integer(group, 1, 64) for group in groups)
                                     or sum(groups) != point["numerator"]):
            raise SdkError("SDK.INVALID_STRUCTURE", "Beat groups must sum to the meter numerator.",
                           pointer=pointer + "/beatGroups")
        previous = int(point["at"])
        result_meters.append(CoreMeterPoint(previous, int(point["numerator"]), int(point["denominator"]),
                                            None if groups is None else tuple(map(int, groups))))
    if not result_meters or result_meters[0].source_tick != 0:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a meter map starting at Source Tick zero.",
                       pointer="/timeline/meterChanges")
    for key in ("duration", "barOrigin"):
        if key in timeline and not _integer(timeline[key], 0, MAX_SAFE_INTEGER):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected an unsigned integer timeline field.",
                           pointer=f"/timeline/{key}")
    return CoreTempoMeterMap(
        inspection.ppq, int(timeline["duration"]) if "duration" in timeline else None,
        int(timeline["barOrigin"]) if "barOrigin" in timeline else None,
        tuple(CoreTempoPoint(at, str(bpm.numerator), str(bpm.denominator)) for at, bpm in time_points),
        tuple(result_meters),
    )
