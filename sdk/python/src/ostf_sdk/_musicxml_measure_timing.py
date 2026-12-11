"""Derive exact Core source ranges for the bounded MusicXML repeat reader."""

from fractions import Fraction

from ._musicxml import DECIMAL, TempoError


MAX_PPQ = 960000
MAX_TICK = (1 << 53) - 1


def measure_value(elements, field, location):
    if len(elements) == 1 and not len(elements[0]):
        token = (elements[0].text or "").strip()
        if len(token) <= 32 and DECIMAL.fullmatch(token):
            value = Fraction(token)
            if value > 0:
                return value
    raise TempoError("invalid-measure-clock", f"{location}: expected one positive decimal {field}.")


def measure_ticks(measure, divisions, ppq, location):
    if measure.get("non-controlling", "no") != "no":
        raise TempoError("timing-outside-scope", f"{location}: independent barlines cannot share one Core range.")
    cursor = end = Fraction(0)
    chord_base = None
    started = False
    for element in measure:
        if element.tag == "attributes":
            declared = element.findall("divisions")
            if declared:
                updated = measure_value(declared, "divisions", location)
                if started and updated != divisions:
                    raise TempoError("timing-outside-scope", f"{location}: divisions changed inside the measure.")
                divisions = updated
        if element.tag not in ("note", "backup", "forward"):
            continue
        durations = element.findall("duration")
        if element.tag == "note" and element.find("grace") is not None:
            if durations:
                raise TempoError("invalid-measure-clock", f"{location}: grace notes cannot advance the written cursor.")
            chord_base = None
            continue
        if divisions is None:
            raise TempoError("invalid-measure-clock", f"{location}: durations need a divisions value.")
        started = True
        duration = measure_value(durations, "duration", location)
        if element.tag == "note" and element.find("chord") is not None:
            if chord_base is None or duration > chord_base:
                raise TempoError("invalid-measure-clock", f"{location}: chord tone needs a preceding note of sufficient duration.")
            continue
        chord_base = duration if element.tag == "note" else None
        cursor += -duration if element.tag == "backup" else duration
        if cursor < 0:
            raise TempoError("invalid-measure-clock", f"{location}: backup crossed the start of the measure.")
        end = max(end, cursor)
    if end == 0:
        raise TempoError("invalid-measure-clock", f"{location}: measure has no positive written duration.")
    ticks = end * ppq / divisions
    if ticks.denominator != 1:
        raise TempoError("timing-off-grid", f"{location}: measure duration is fractional at PPQ {ppq}.")
    return int(ticks), divisions


def core_visit_timing(parts, order, ppq):
    if type(ppq) is not int or not 1 <= ppq <= MAX_PPQ:
        raise TempoError("invalid-ppq", f"Use an integer PPQ from 1 to {MAX_PPQ}.")
    ranges = {}
    for part_index, part in enumerate(parts):
        divisions = None
        start = 0
        for measure in part.findall("measure"):
            label = measure.get("number")
            location = f"Part {part.get('id')}, measure {label}"
            duration, divisions = measure_ticks(measure, divisions, ppq, location)
            source = {"start": start, "duration": duration}
            if part_index == 0:
                ranges[label] = source
            elif ranges[label] != source:
                raise TempoError("timing-conflict", f"{location}: measure range differs from the first part.")
            start += duration
            if start > MAX_TICK:
                raise TempoError("timing-limit", "The source exceeds the Core tick limit.")
    performance_duration = sum(ranges[label]["duration"] for label in order)
    if performance_duration > MAX_TICK:
        raise TempoError("timing-limit", "The expanded playback exceeds the Core tick limit.")
    return {
        "ppq": ppq,
        "measureRanges": [{"measure": label, "sourceRange": source} for label, source in ranges.items()],
        "sourceDurationTicks": start,
        "performanceDurationTicks": performance_duration,
        "corePerformancePlan": {
            "id": "musicxml-repeat", "mode": "orderedFinite", "defaultRealization": "fixed",
            "visits": [{"id": f"visit-{ordinal}", "ordinal": ordinal, "sourceRange": ranges[label].copy(), "parts": []}
                       for ordinal, label in enumerate(order)],
        },
    }
