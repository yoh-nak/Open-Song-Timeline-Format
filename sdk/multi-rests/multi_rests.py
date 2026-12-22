"""Read-only OSTF 6.0.0 display analysis, protocol 0.1. No project adoption."""
import argparse
from bisect import bisect_left
from collections import defaultdict
import xml.etree.ElementTree as ET
from fractions import Fraction
from hashlib import sha256
import json
import sys

CODE = "ostf:multi-measure-rest"
LEGACY = "io.github.yoh-nak.ostf.multimeasure-rests"
LOSS = "OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS"
LIMIT = 8 * 1024 * 1024


def require(ok, reason="INVALID_SCORE"):
    if not ok:
        raise ValueError(reason)


def integer(x):
    require(type(x) is int and 0 <= x <= 2**53 - 1, "INVALID_INTEGER")
    return x


def quarter(q):
    return Fraction(integer(q["numerator"]), integer(q["denominator"]))


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "DUPLICATE_KEY")
    return obj


def inspect_rests(source: bytes, *, origin_tick: int, target: str = "d6-113") -> dict:
    """Inspect one contiguous written part starting at an explicitly supplied Source Tick."""
    require(isinstance(source, bytes) and len(source) <= LIMIT, "INPUT_SIZE_OR_TYPE")
    require(target in ("d6-113", "ostf-6.0.0"), "UNKNOWN_TARGET")
    try:
        doc = json.loads(source.decode("utf-8"), object_pairs_hook=unique,
                         parse_constant=lambda _: require(False, "INVALID_NUMBER"))
        result = _inspect(doc, integer(origin_tick), target)
    except (KeyError, TypeError, AttributeError, IndexError, RecursionError, ZeroDivisionError,
            UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError("INVALID_SCORE") from exc
    result["sourceSha256"] = sha256(source).hexdigest()
    return result


def _inspect(doc, origin, target):
    require(doc["format"] == "OSTF" and doc["version"] == "6.0.0", "UNSUPPORTED_VERSION")
    n = doc["notation"]
    require(n["profileVersion"] == "1.0.0" and len(n["parts"]) == 1, "UNSUPPORTED_PART_SCOPE")
    part = n["parts"][0]["id"]
    bars = sorted(n["measures"], key=lambda b: integer(b["order"]))
    require(bars and len({b["order"] for b in bars}) == len(bars), "MEASURE_ORDER")
    ids = [b["id"] for b in bars]
    pos = {key: i for i, key in enumerate(ids)}
    voices = [v["id"] for v in n["voices"]]
    staves = {s["id"] for s in n["staves"]}
    require(voices and staves and len(voices) * len(bars) <= 65536, "VOICE_SCOPE")
    seen = set()
    for field in ("parts", "staves", "voices", "measures", "events", "spans", "navigation",
                  "marks", "attributeChanges", "lyrics"):
        for obj in n.get(field, []):
            key = obj["id"]
            require(isinstance(key, str) and key and key not in seen, "DUPLICATE_OR_INVALID_ID")
            seen.add(key)
            require(obj.get("partId", part) == part, "PART_REFERENCE")
    lengths = [quarter(b["durationQuarter"]) for b in bars]
    ppq = integer(doc["ppq"])
    ticks = [origin]
    for length in lengths:
        duration = length * ppq
        require(duration > 0 and duration.denominator == 1, "INEXACT_SOURCE_TICK")
        ticks.append(integer(ticks[-1] + int(duration)))
    timeline = doc["timeline"]
    require(ticks[-1] <= integer(timeline["duration"]), "OUTSIDE_TIMELINE")
    cuts = defaultdict(set)
    blocked = defaultdict(set)
    issues = defaultdict(dict)
    events = defaultdict(list)
    event_bar = {}
    voice_set = set(voices)
    for e in n["events"]:
        i = pos[e["measureId"]]
        require(e["voiceId"] in voice_set and e["staffId"] in staves, "EVENT_REFERENCE")
        events[i, e["voiceId"]].append(e)
        event_bar[e["id"]] = i

    def location(anchor):
        if "eventId" in anchor:
            return event_bar[anchor["eventId"]], None
        i = pos[anchor["measureId"]]
        offset = quarter(anchor["offsetQuarter"])
        require(offset <= lengths[i], "INVALID_ANCHOR")
        return i, offset

    def boundary(point, reason):
        i, offset = location(point)
        if offset == 0:
            cuts[i].add(reason)
        elif offset == lengths[i]:
            cuts[i+1].add(reason)
        else:
            blocked[i].add(reason)

    for change in n.get("attributeChanges", []):
        attrs = change["attributes"]
        for key in attrs:
            boundary(change, {"key": "KEY_CHANGE", "meter": "METER_CHANGE",
                              "clef": "CLEF_CHANGE"}.get(key, "ATTRIBUTE_CHANGE"))
    for mark in n.get("navigation", []):
        for key in ("anchor", "end"):
            if key in mark:
                boundary(mark[key], "REPEAT" if mark["kind"].startswith("repeat") else "NAVIGATION")
    for mark in n.get("marks", []):
        blocked[location(mark["anchor"])[0]].add("MARK")
    for lyric in n.get("lyrics", []):
        blocked[event_bar[lyric["eventId"]]].add("LYRIC")
    existing = []
    for span in n.get("spans", []):
        a, start = location(span["start"])
        b, end = location(span["end"])
        require(a <= b, "REVERSED_SPAN")
        if span.get("code") == CODE:
            require(span["kind"] == "other" and start == 0 and end == lengths[b]
                    and "eventIds" not in span, "INVALID_GROUP")
            existing.append((a, b+1))
        else:
            blocked[a].add("SPAN")
            blocked[b].add("SPAN")
            for event in span.get("eventIds", []):
                blocked[event_bar[event]].add("SPAN")
    ext = n.get("extensions", {}).get(LEGACY)
    if ext is not None:
        require(not existing and ext["version"] == "1.0.0", "AMBIGUOUS_OR_UNKNOWN_GROUPS")
        for group in ext["data"]["groups"]:
            require(len(group) >= 2, "INVALID_GROUP")
            a = pos[group[0]]
            require(ids[a:a+len(group)] == group, "INVALID_GROUP")
            existing.append((a, a+len(group)))

    # An interior visit edge must remain visible even without a written repeat mark.
    for plan in doc.get("performancePlans", []):
        for visit in plan.get("visits", []):
            span = visit["sourceRange"]
            at = integer(span["start"])
            for point in (at, at + integer(span["duration"])):
                if origin < point < ticks[-1]:
                    index = bisect_left(ticks, point)
                    if ticks[index] == point:
                        cuts[index].add("VISIT_EDGE")
                    else:
                        blocked[index-1].add("VISIT_EDGE")

    meters = timeline["meterChanges"]
    require(meters and meters[0]["at"] == 0 and all(integer(a["at"]) < integer(b["at"])
            for a, b in zip(meters, meters[1:])), "METER_MAP")
    current = 0
    for i, bar in enumerate(bars):
        while current+1 < len(meters) and meters[current+1]["at"] <= ticks[i]:
            current += 1
            cuts[i].add("METER_CHANGE")
        if current+1 < len(meters) and meters[current+1]["at"] < ticks[i+1]:
            blocked[i].add("METER_CHANGE")
        meter = meters[current]
        full = Fraction(4 * integer(meter["numerator"]), integer(meter["denominator"]))
        require(full > 0, "METER_MAP")
        if i == 0 and (bar.get("implicit") or ticks[i] < timeline.get("barOrigin", 0)):
            blocked[i].add("PICKUP")
        elif lengths[i] != full or bar.get("implicit") or bar.get("nonControlling"):
            blocked[i].add("PARTIAL_MEASURE")
        for key, edge in (("leftBarline", i), ("rightBarline", i+1)):
            if bar.get(key, "regular") != "regular":
                cuts[edge].add("BARLINE")
        for v in voices:
            group = events[i, v]
            if not group:
                issues[i][v] = "MISSING_VOICE"
            elif any(e["kind"] != "rest" for e in group):
                issues[i][v] = "NOT_REST"
            elif len(group) != 1 or group[0].get("fullMeasureRest") is not True:
                issues[i][v] = "DIVIDED_OR_UNMARKED_REST"
            else:
                e = group[0]
                if (quarter(e["offsetQuarter"]) or quarter(e["durationQuarter"]) != lengths[i]
                        or e.get("visible") is False or "grace" in e or "timeModification" in e.get("value", {})):
                    issues[i][v] = "INCOMPLETE_REST"
        if issues[i]:
            blocked[i].add("VOICE_MISMATCH" if len(issues[i]) < len(voices) else "NO_FULL_REST")

    def row(a, b):
        return dict(measureIds=ids[a:b], startTick=ticks[a], endTickExclusive=ticks[b])

    saved, candidates, diagnostics = [], [], []
    previous = 0
    for a, b in sorted(existing):
        require(a >= previous and b - a >= 2 and not any(
            blocked[i] or (i > a and cuts[i]) for i in range(a, b)), "INVALID_GROUP")
        previous = b
        saved.append(row(a, b))
        for i in range(a, b):
            blocked[i].add("ALREADY_GROUPED")
        if target == "ostf-6.0.0":
            diagnostics.append(dict(code=LOSS, **row(a, b)))
    start = 0
    for i in range(len(ids)+1):
        if i == len(ids) or cuts[i] or blocked[i]:
            if i-start >= 2:
                candidates.append(row(start, i))
            elif i-start == 1:
                blocked[start].add("TOO_SHORT")
            start = i + int(bool(blocked[i]))
    measures = [dict(measureId=key, startTick=ticks[i], endTickExclusive=ticks[i+1],
                     blocked=sorted(blocked[i]), cutBefore=sorted(cuts[i]), voices=issues[i])
                for i, key in enumerate(ids)]
    return dict(protocol="ostf.multi-rests/0.1", partId=part, ppq=ppq, target=target,
                candidates=candidates, saved=saved, measures=measures, diagnostics=diagnostics)


def inspect_rest_playhead(source: bytes, *, origin_tick: int, plan_id: str,
                          performance_tick: int) -> dict | None:
    """Resolve a fixed playback tick to a saved multi-measure rest, without expanding it."""
    integer(performance_tick)
    report = inspect_rests(source, origin_tick=origin_tick)
    return _rest_at_tick(json.loads(source), report, plan_id, performance_tick)


def _rest_at_tick(doc, report, plan_id, performance_tick):
    origin_tick = report["measures"][0]["startTick"]
    plans = [p for p in doc.get("performancePlans", []) if p.get("id") == plan_id]
    require(isinstance(plan_id, str) and plan_id and len(plans) == 1, "UNKNOWN_PLAN")
    plan = plans[0]
    visits = plan.get("visits")
    require(plan.get("mode") == "orderedFinite" and plan.get("defaultRealization") == "fixed"
            and isinstance(visits, list) and visits, "UNSUPPORTED_PLAN")
    cursor, seen, selected = 0, set(), None
    for index, visit in enumerate(visits):
        key = visit.get("id")
        require(isinstance(key, str) and key and key not in seen
                and type(visit.get("ordinal")) is int and visit["ordinal"] == index
                and visit.get("parts") == [], "UNSUPPORTED_VISIT")
        seen.add(key)
        span = visit["sourceRange"]
        start, length = integer(span["start"]), integer(span["duration"])
        require(length > 0 and origin_tick <= start
                and start + length <= report["measures"][-1]["endTickExclusive"], "VISIT_OUT_OF_RANGE")
        end = integer(cursor + length)
        if cursor <= performance_tick < end:
            selected = (key, start + performance_tick - cursor)
        cursor = end
    if selected is None:
        return None
    visit_id, tick = selected
    group = next((g for g in report["saved"] if g["startTick"] <= tick < g["endTickExclusive"]), None)
    if group is None:
        return None
    bar = next(b for b in report["measures"] if b["startTick"] <= tick < b["endTickExclusive"])
    ids = group["measureIds"]
    return dict(visitId=visit_id, performanceTick=performance_tick, sourceTick=tick,
                measureId=bar["measureId"], tickInMeasure=tick - bar["startTick"],
                measureNumberInRest=ids.index(bar["measureId"]) + 1, measureCount=len(ids),
                measureIds=ids)


def compare_display(before: bytes, after: bytes, *, origin_tick: int) -> list[dict]:
    """Report missing saved groups after reopening the same score, matched by IDs and ticks."""
    original = inspect_rests(before, origin_tick=origin_tick)
    reopened = inspect_rests(after, origin_tick=origin_tick)
    require(original["partId"] == reopened["partId"] and original["ppq"] == reopened["ppq"],
            "INCOMPATIBLE_CLOCK_OR_PART")

    def key(group):
        return tuple(group["measureIds"]), group["startTick"], group["endTickExclusive"]
    retained = {key(g) for g in reopened["saved"]}
    return [dict(code=LOSS, **g) for g in original["saved"] if key(g) not in retained]


def compare_musicxml(score: bytes, xml: bytes, *, origin_tick: int, direction: str) -> list[dict]:
    """Compare display groups for a host-aligned single part in written order."""
    require(direction in ("to-xml", "from-xml"), "UNKNOWN_DIRECTION")
    report = inspect_rests(score, origin_tick=origin_tick)
    require(isinstance(xml, bytes) and len(xml) <= LIMIT, "INPUT_SIZE_OR_TYPE")
    text = xml.decode("utf-8-sig")
    require("<!DOCTYPE" not in text and "<!ENTITY" not in text and "\0" not in text, "UNSUPPORTED_XML")
    try:
        root = ET.fromstring(text)
    except ET.ParseError as exc:
        raise ValueError("INVALID_XML") from exc
    require(root.tag == "score-partwise" and root.get("version") == "4.0"
            and len(root.findall("part")) == 1, "UNSUPPORTED_XML")
    rows = report["measures"]
    measures = root.findall("part/measure")
    require(len(measures) == len(rows), "UNALIGNED_MEASURES")
    actual = {}
    warnings = []
    stop = 0
    for i, bar in enumerate(measures):
        for style in bar.findall("attributes/measure-style"):
            group = style.find("multiple-rest")
            if group is None:
                continue
            require(not style.attrib.get("number") and len(style) == 1, "UNSUPPORTED_MEASURE_STYLE")
            size = int(group.text or "0")
            require(i >= stop and 2 <= size <= len(rows)-i, "INVALID_XML_GROUP")
            stop = i + size
            ids = tuple(row["measureId"] for row in rows[i:stop])
            region = dict(measureIds=list(ids), startTick=rows[i]["startTick"],
                          endTickExclusive=rows[stop-1]["endTickExclusive"])
            actual[ids] = region
            symbols = group.get("use-symbols", "no")
            require(symbols in ("yes", "no"), "INVALID_XML_GROUP")
            if direction == "from-xml" and symbols == "yes":
                warnings.append(dict(code="MUSICXML.MULTIPLE_REST_SYMBOL_STYLE_LOSS", **region))
    require(len(actual) == len(root.findall(".//multiple-rest")), "UNSUPPORTED_MEASURE_STYLE")
    saved = {tuple(g["measureIds"]): g for g in report["saved"]}
    before, after = (saved, actual) if direction == "to-xml" else (actual, saved)
    return warnings + [dict(code=LOSS, **g) for k, g in before.items() if k not in after]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--origin-tick", type=int, required=True)
    parser.add_argument("--target", default="d6-113")
    args = parser.parse_args()
    try:
        print(json.dumps(inspect_rests(sys.stdin.buffer.read(LIMIT+1),
                                       origin_tick=args.origin_tick, target=args.target)))
    except ValueError as error:
        print(json.dumps({"error": str(error)}))
        sys.exit(2)
