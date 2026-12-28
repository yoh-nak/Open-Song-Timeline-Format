"""Bounded two-voice score authoring with exact re-entry."""

from collections.abc import Sequence
from itertools import groupby
from typing import NamedTuple
from math import gcd
import json
import re

from . import ByteSequence, SdkError
from ._core_references import _inspect_notation
from ._json import parse_json
from ._note_staging import CoreNotePlacement

_LIMIT = 1024 * 1024
_VALUES = ((1920, "whole"), (960, "half"), (480, "quarter"), (240, "eighth"), (120, "16th"))
# Duration in Source Ticks -> base value, dot count, onset alignment.
_DOTTED = {1680: ("half", 2, 480), 1440: ("half", 1, 480), 840: ("quarter", 2, 480),
           720: ("quarter", 1, 480), 360: ("eighth", 1, 240)}


def _rational(numerator, denominator=1):
    return {"numerator": numerator, "denominator": denominator}


def _quarters(ticks):
    divisor = gcd(ticks, 480)
    return _rational(ticks // divisor, 480 // divisor)


class _Measure(NamedTuple):
    start: int
    end: int
    order: int
    ends: list[int]
    simple: bool
    tuplet_starts: list[int]


def _meter_map(count, meters, pickup, ending):
    ticks, barline = ending
    if (type(ticks) is not int or ticks < 0 or ticks % 240
            or barline not in ("regular", "light-light", "light-heavy")):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected an eighth-grid ending and a supported right barline.")

    def invalid():
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected 1–64 measures, ordered meters from bar zero, valid beat groups and a shorter eighth-grid pickup.")

    if (type(count) is not int or not 1 <= count <= 64 or not isinstance(meters, (list, tuple))
            or not 1 <= len(meters) <= count or type(pickup) is not int or pickup < 0 or pickup % 240):
        invalid()
    last = -1
    widths = []
    for row in meters:
        if not isinstance(row, (list, tuple)) or len(row) not in (3, 4) or any(type(x) is not int for x in row[:3]):
            invalid()
        m, n, d = row[:3]
        if (not last < m < count or (last == -1 and m != 0)
                or (n, d) not in ((3, 4), (4, 4), (5, 8), (6, 8), (7, 8), (9, 8), (12, 8))):
            invalid()
        if len(row) == 4:
            groups = row[3]
            if (d != 8 or not isinstance(groups, (list, tuple)) or len(groups) > 6
                    or any(type(x) is not int or x not in (2, 3) for x in groups) or sum(groups) != n):
                invalid()
        else:
            groups = [2] * n if d == 4 else {5: [3, 2], 7: [2, 2, 3]}.get(n, [3] * (n // 3))
        widths.append(groups)
        last = m
    bars, timeline = [], []
    start = 0
    for i, row in enumerate(meters):
        m, n, d = row[:3]
        timeline.append({"at": start, "numerator": n, "denominator": d})
        for j in range(m, meters[i + 1][0] if i + 1 < len(meters) else count):
            full = n * 1920 // d
            if not j and pickup >= full:
                invalid()
            closing = ticks if j == count - 1 else 0
            if closing and (closing >= full or (not j and pickup)):
                raise SdkError("SDK.INVALID_ARGUMENT", "Expected a final measure shorter than its meter and separate from the pickup.")
            length = pickup if not j and pickup else closing or full
            offset = 0 if closing else length - full
            ends = []
            tuplet_starts = []
            for width in widths[i]:
                # Only a complete two-eighth group can host a 480-tick tuplet.
                if width == 2 and (length == full or (d == 4 and closing and offset + 480 <= length)):
                    tuplet_starts.append(start + offset)
                offset += width * 240
                if 0 < offset < length:
                    ends.append(offset)
            ends.append(length)
            bars.append(_Measure(start, start + length, j, ends, d == 4 and (length == full or closing > 0), tuplet_starts))
            start += length
    return bars, timeline


def _printed_meter(n, d, groups=None):
    return {"kind": "measured", "groups": [{"beats": groups or [n], "beatType": d}]}


def _tuplet_grid(bars, dual, tuplets):
    grids = {"melody": {}, "lower": {}}
    if tuplets is None:
        return grids
    if (not isinstance(tuplets, (list, tuple)) or len(tuplets) > 512):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected tuplet beats.")
    for row in tuplets:
        if not isinstance(row, (list, tuple)) or len(row) != 3:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected track, tick and division.")
        track, tick, actual = row
        if ((track != "melody" and not (dual and track == "lower")) or type(tick) is not int
                or not any(tick in b.tuplet_starts for b in bars) or type(actual) is not int
                or actual not in (3, 5) or tick in grids[track]):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected one triplet or quintuplet per selected track beat.")
        grids[track][tick] = actual
    return grids


def _spelling(pitch):
    step = "CCDDEFFGGAAB"[pitch % 12]
    sharp = pitch % 12 in (1, 3, 6, 8, 10)
    return {"step": step, "alter": _rational(int(sharp)), "octave": pitch // 12 - 1}


def _invalid_split():
    raise SdkError("SDK.INVALID_ARGUMENT", "Expected distinct grid positions inside existing notes.")


def _split_map(rows):
    if not isinstance(rows, (list, tuple)) or len(rows) > 1024:
        _invalid_split()
    result = {}
    for row in rows:
        if (not isinstance(row, (list, tuple)) or len(row) != 2 or not isinstance(row[0], str)
                or type(row[1]) is not int or row[1] <= 0):
            _invalid_split()
        offsets = result.setdefault(row[0], set())
        if row[1] in offsets:
            _invalid_split()
        offsets.add(row[1])
    return result


def _invalid_rest():
    raise SdkError("SDK.INVALID_ARGUMENT", "Expected separate rests in silent ranges on the selected meter grid.")


def _rest_plans(rows, bars, dual):
    if not isinstance(rows, (list, tuple)) or len(rows) > 1024:
        _invalid_rest()
    result = {"melody": [], "lower": []}
    for row in rows:
        if not isinstance(row, (list, tuple)) or len(row) != 4:
            _invalid_rest()
        track, index, offset, length = row
        if (track != "melody" and not (dual and track == "lower")
                or type(index) is not int or not 0 <= index < len(bars)
                or type(offset) is not int or offset < 0 or offset % 120
                or type(length) is not int or length <= 0
                or bars[index].start + offset + length > bars[index].end):
            _invalid_rest()
        result[track].append((bars[index].start + offset, length))
    for plan in result.values():
        plan.sort(reverse=True)
    return result


def _write_voice(bars, notes, allow_chords, ids, voice_id, dotted, beats, splits, rests, stem=None, cross=None, *, percussion=False):
    if (not isinstance(notes, Sequence)
            or isinstance(notes, (str, bytes, bytearray)) or len(notes) > 512):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected 1–64 bars and at most 512 notes.")
    duration = bars[-1].end
    grid = 120 if dotted else 240
    starts = sorted(beats)
    index = 0
    member_ids = []

    def aligned(tick, step=grid):
        if tick == duration:
            return True
        bar = next(b for b in bars if tick < b.end)
        offset = tick - bar.start
        beat = bar.start + max((end for end in bar.ends if end <= offset), default=0)
        actual = beats.get(beat)
        return (tick - beat) % (480 // actual) == 0 if actual else offset % step == 0

    bass = cross is not None and voice_id == "lower-voice"
    prefix = "" if voice_id == "voice" else voice_id + ":"
    playback = []
    for n in notes:
        if (not isinstance(n, CoreNotePlacement) or not isinstance(n.id, str)
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,95}", n.id) or n.id in ids
                or any(type(x) is not int for x in (n.pitch, n.start_tick, n.end_tick_exclusive))
                or not 0 <= n.pitch <= 127 or not 0 <= n.start_tick < n.end_tick_exclusive <= duration
                or not aligned(n.start_tick) or not aligned(n.end_tick_exclusive)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected unique IDs and pitched ranges on the selected grid inside the score.")
        ids.add(n.id)
        playback.append({"id": n.id, "start": n.start_tick,
                         "duration": n.end_tick_exclusive - n.start_tick, "pitch": n.pitch})
    playback.sort(key=lambda note: (note["start"], note["pitch"]))
    events, spans = [], []
    cursor = 0

    def fill(end, group=()):
        nonlocal cursor, index, member_ids
        # A chord shares a rhythm. Retain which member requested each boundary.
        cuts = {}
        for note in group:
            for offset in splits.pop(note["id"], ()):
                tick = note["start"] + offset
                if tick >= note["start"] + note["duration"] or not aligned(tick, 120):
                    _invalid_split()
                cuts.setdefault(tick, set()).add(note["id"])
        pending = sorted(cuts, reverse=True)
        segment = 0
        while cursor < end:
            if pending and pending[-1] == cursor:
                pending.pop()
            measure = next(b for b in bars if cursor < b.end)
            # At a barline only sustained pitches participate in the next
            # written chord. Their segment numbers and source IDs continue.
            if segment and group and cursor == measure.start:
                group = [n for n in group if n["start"] + n["duration"] > cursor]
            offset = cursor - measure.start
            pos = next(i for i, stop in enumerate(measure.ends) if offset < stop)
            beat = measure.start + (measure.ends[pos - 1] if pos else 0)
            actual = beats.get(beat)
            boundary = starts[index] if index < len(starts) else duration
            # A requested rest must fit in a silent gap outside tuplet beats.
            if rests and rests[-1][0] < cursor:
                _invalid_rest()
            rest = rests.pop()[1] if rests and rests[-1][0] == cursor else None
            if rest and (group or actual):
                _invalid_rest()
            next_rest = rests[-1][0] if rests and not group else end
            remaining = min(next_rest - cursor, (pending[-1] if pending else end) - cursor,
                            measure.end - cursor, boundary - cursor)
            local = offset if measure.simple else cursor - beat
            available = remaining if measure.simple else min(remaining, measure.ends[pos] - offset)
            full_rest = not rest and not group and not offset and remaining == measure.end - measure.start and not actual
            match = _DOTTED.get(available) if dotted and group else None
            if rest:
                if rest > available:
                    _invalid_rest()
                length = rest
                if rest in _DOTTED:
                    value, dots, _ = _DOTTED[rest]
                else:
                    value = next((name for size, name in _VALUES if size == rest), None)
                    if value is None:
                        _invalid_rest()
                    dots = 0
            elif full_rest:
                length, value, dots = remaining, "whole", 0
            elif actual:
                length, value, dots = 480 // actual, "eighth" if actual == 3 else "16th", 0
            elif percussion and group and not segment and available == end-cursor and available in (240, 480, 960, 1920):
                # A mapped hit has one written head. Splitting a syncopation
                # into tied segments would break the one-hit/one-slot binding.
                length, value = next(pair for pair in _VALUES if pair[0] == available)
                dots = 0
            elif match and local % match[2] == 0:
                length, value, dots = available, match[0], match[1]
            else:
                length, value = next((size, name) for size, name in _VALUES if local % size == 0 and size <= available)
                dots = 0
            for note in group or (None,):
                rest_id = ("rest-groupd:" if dotted else "rest-group:") if rest else "rest:"
                identity = f"event:{note['id']}:{segment}" if note else f"{prefix}{rest_id}{cursor}"
                swap = note is not None and cross is not None and note["id"] in cross
                staff_id = "bass" if bass != swap else "staff"
                event = {"id": identity, "kind": "note" if note else "rest", "partId": "part", "staffId": staff_id,
                         "voiceId": voice_id, "measureId": f"bar:{measure.order}", "offsetQuarter": _quarters(offset),
                         "durationQuarter": _quarters(length), "value": {"type": value, "dots": dots}}
                if actual:
                    member_ids.append(identity)
                    event["value"]["timeModification"] = {"actual": actual, "normal": actual - 1}
                if len(group) > 1:
                    event["chordGroup"] = f"{prefix}chord:{cursor}"
                if note and stem and value != "whole":
                    event["stem"] = stem
                if note:
                    event["writtenPitch"] = _spelling(note["pitch"])
                elif full_rest:
                    event["fullMeasureRest"] = True
                events.append(event)
                if note and segment:
                    previous = f"event:{note['id']}:{segment - 1}"
                    tie = "tie:"
                    if note["id"] in cuts.get(cursor, ()):
                        tie = ("splitd:" if dotted else "split:") + str(cursor - note["start"]) + ":"
                    spans.append({"id": tie + identity, "kind": "tie", "tieRole": "both",
                                  "start": {"eventId": previous, "edge": "end"},
                                  "end": {"eventId": identity, "edge": "start"}})
            segment += 1
            cursor += length
            if actual and cursor == beat + 480:
                track = "melody" if voice_id == "voice" else "lower"
                spans.append({"id": f"tuplet:{track}:{beat}", "kind": "tuplet",
                              "start": {"eventId": member_ids[0], "edge": "start"},
                              "end": {"eventId": member_ids[-1], "edge": "end"},
                              "eventIds": member_ids,
                              "tuplet": {"actual": actual, "normal": actual - 1, "actualType": value,
                                         "normalType": value, "bracket": True, "showNumber": "actual"}})
                member_ids = []
                index += 1

    bar_ends = {bar.end for bar in bars}
    for start, members in groupby(playback, key=lambda n: n["start"]):
        group = list(members)
        length = max(n["duration"] for n in group)
        if (start < cursor or len(group) > (8 if allow_chords else 1)
                or any(n["duration"] != length and start + n["duration"] not in bar_ends for n in group)
                or len({n["pitch"] for n in group}) != len(group)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonoverlapping groups of distinct pitches. Early chord releases must fall on barlines.")
        fill(start)
        fill(start + length, group)
    fill(duration)
    if rests:
        _invalid_rest()
    return playback, events, spans



class _BeamPositions(set):
    """Primary breaks keyed by voice and absolute Source Tick, independent of bar and segment IDs."""


def _add_beams(events, spans, beams, bars, capture_breaks=None):
    # A dict replays saved primary membership. A set requests automatic grouping with cuts.
    groups = beams if isinstance(beams, dict) else None

    def saved_group(chord):
        # A newly sustained pitch can become the first head after a barline.
        # Inherit only a single unambiguous group from the surviving members.
        found = {groups[e["id"]] for e in chord if e["id"] in groups}
        return next(iter(found)) if len(found) == 1 else None

    remaining = set(beams) if isinstance(beams, _BeamPositions) else None
    cuts = set(beams) if groups is None and remaining is None else set()
    run = []

    def emit(group, level, hook=None):
        ids = [e["id"] for chord in group for e in chord]
        span = {"id": f"beam:{level}:{len(spans)}", "kind": "beam",
                "start": {"eventId": ids[0], "edge": "start"}, "end": {"eventId": ids[-1], "edge": "end"},
                "eventIds": ids, "beamLevel": level}
        if hook:
            span["beamHook"] = hook
        spans.append(span)

    def flush():
        if len(run) >= 2:
            emit(run, 1)
            i = 0
            while i < len(run):
                if run[i][0]["value"]["type"] != "16th":
                    i += 1
                    continue
                j = i + 1
                while j < len(run) and run[j][0]["value"]["type"] == "16th":
                    j += 1
                emit(run[i:j], 2, None if j > i + 1 else "backward" if i else "forward")
                i = j
        run.clear()

    last_beat = None
    i = 0
    while i < len(events):
        e = events[i]
        i += 1
        chord = [e]
        while e.get("chordGroup") and i < len(events) and events[i].get("chordGroup") == e["chordGroup"]:
            chord.append(events[i])
            i += 1
        if e["kind"] != "note" or e["value"]["type"] not in ("eighth", "16th"):
            flush()
            continue
        q = e["offsetQuarter"]
        bar = bars[int(e["measureId"][4:])]
        tick = q["numerator"] * 480 // q["denominator"]
        beat = e["voiceId"], e["measureId"], next(stop for stop in bar.ends if tick < stop)
        if beat != last_beat:
            flush()
        last_beat = beat
        if run:
            if groups is not None:
                group = saved_group(chord)
                if not group or group != saved_group(run[-1]):
                    if capture_breaks is not None:
                        capture_breaks.add((e["voiceId"], bar.start + tick))
                    flush()
            elif remaining is not None:
                position = e["voiceId"], bar.start + tick
                if position in remaining:
                    remaining.remove(position)
                    flush()
            else:
                cut = next((n["id"] for n in chord if n["id"] in cuts), None)
                if cut:
                    cuts.remove(cut)
                    flush()
        run.append(chord)
    flush()
    if remaining:
        voice, tick = min(remaining, key=lambda pos: (pos[1], pos[0]))
        raise SdkError("SDK.INVALID_ARGUMENT",
                       f"Cannot retain primary beam break in {voice} at Source Tick {tick}.",
                       pointer="/notation/spans")
    if cuts:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a break inside a beam group.")


def _read_jump(marks):
    def position(mark):
        return int(mark["anchor"]["measureId"][4:])

    by_kind = {m["kind"]: m for m in marks}
    back = by_kind.get("da-capo") or by_kind.get("dal-segno")
    if back is None:
        return None
    stop = by_kind.get("fine") or by_kind.get("to-coda")
    return (position(back) + 1, position(stop) + 1 if stop else 0,
            position(by_kind["segno"]) if "segno" in by_kind else None,
            position(by_kind["coda"]) if "coda" in by_kind else None)


def _read_repeats(marks):
    # Re-encoding checks all other navigation fields and the complete playback plan.
    if not isinstance(marks, list) or len(marks) > 256:
        raise ValueError
    rows = []
    i = 0
    while i < len(marks):
        start = int(marks[i]["anchor"]["measureId"][4:])
        back = marks[i + 1]
        stop = int(back["anchor"]["measureId"][4:]) + 1
        i += 2
        if i < len(marks) and marks[i]["kind"] == "ending":
            first = int(marks[i]["anchor"]["measureId"][4:])
            after = int(marks[i + 1]["end"]["measureId"][4:]) + 1
            rows.append((start, stop, 2, first, after))
            i += 2
        else:
            rows.append((start, stop, int(back["repeatCount"])))
    return rows


def _apply_repeats(score, bars, repeats, jump):
    def invalid():
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected ordered disjoint repeat ranges, 2–8 passes and optional paired endings.")

    if not isinstance(repeats, (tuple, list)) or len(repeats) > len(bars):
        invalid()
    if not repeats and jump is None:
        return
    navigation, visits = [], []

    def anchor(m, end=False):
        return {"measureId": f"bar:{m}", "offsetQuarter": _quarters(bars[m].end - bars[m].start if end else 0)}

    def visit(begin, stop):
        # Continuous source ranges keep sustained notes intact at ordinary barlines.
        start = bars[begin].start
        visits.append({"id": f"visit:{len(visits)}", "ordinal": len(visits),
                       "sourceRange": {"start": start, "duration": bars[stop - 1].end - start}, "parts": []})

    cursor = occupied = 0
    for row in repeats:
        if not isinstance(row, (tuple, list)) or len(row) not in (3, 5) or any(type(v) is not int for v in row):
            invalid()
        start, stop, count = row[:3]
        if not occupied <= start < stop <= len(bars) or not 2 <= count <= 8:
            invalid()
        identity = f"repeat:{start}"
        navigation.append({"id": identity, "kind": "repeat-start", "anchor": anchor(start), "status": "resolved"})
        navigation.append({"id": identity + ":back", "kind": "repeat-end", "anchor": anchor(stop - 1, True),
                           "targetId": identity, "repeatCount": count, "status": "resolved"})
        visit(cursor, stop)
        for _ in range(2, count):
            visit(start, stop)
        cursor, occupied = start, stop
        if len(row) == 5:
            first, after = row[3:]
            if count != 2 or not start < first < stop < after <= len(bars):
                invalid()
            for number in (1, 2):
                navigation.append({"id": f"{identity}:ending:{number}", "kind": "ending",
                                   "anchor": anchor(first if number == 1 else stop),
                                   "end": anchor((stop if number == 1 else after) - 1, True),
                                   "passes": [number], "text": f"{number}.",
                                   "endingType": "closed" if number == 1 else "open", "status": "resolved"})
            visit(start, first)
            cursor, occupied = stop, after
    if jump is None:
        visit(cursor, len(bars))
    else:
        after, stop, segno, coda = jump
        begin = 0 if segno is None else segno
        until = stop or len(bars)
        if (any(type(x) is not int for x in (after, stop, begin)) or not 1 <= after <= len(bars)
                or occupied > after or not 0 <= begin < after or begin >= until
                or (stop and stop >= after)
                or (coda is not None and (type(coda) is not int or not stop or not after <= coda < len(bars)))):
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid jump, Segno, Fine or Coda position.")
        if segno is not None:
            navigation.append({"id": "jump:segno", "kind": "segno", "anchor": anchor(segno), "status": "resolved"})
        label = ("D.C." if segno is None else "D.S.") + (" al Coda" if coda is not None else " al Fine" if stop else "")
        navigation.append({"id": "jump:back", "kind": "da-capo" if segno is None else "dal-segno",
                           "anchor": anchor(after - 1, True), **({} if segno is None else {"targetId": "jump:segno"}),
                           "text": label, "status": "resolved"})
        if coda is not None:
            navigation.append({"id": "jump:to", "kind": "to-coda", "anchor": anchor(stop - 1, True),
                               "targetId": "jump:coda", "text": "To Coda", "status": "resolved"})
            navigation.append({"id": "jump:coda", "kind": "coda", "anchor": anchor(coda), "status": "resolved"})
        elif stop:
            navigation.append({"id": "jump:fine", "kind": "fine", "anchor": anchor(stop - 1, True),
                               "text": "Fine", "status": "resolved"})
        visit(cursor, after)
        # On return skip first endings and do not repeat any section again.
        resume = begin
        for row in repeats:
            if len(row) != 5:
                continue
            second, first = row[1], row[3]
            if second <= begin or first >= until:
                continue
            if begin >= first or until <= second:
                raise SdkError("SDK.INVALID_ARGUMENT", "The return cannot start or stop inside a skipped first ending.")
            visit(resume, first)
            resume = second
        visit(resume, until)
        if coda is not None:
            visit(coda, len(bars))
    score["notation"]["navigation"] = navigation
    score["notation"]["performancePlanRefs"] = [{"domain": "core", "type": "performancePlan", "id": "notation-repeat"}]
    score["performancePlans"] = [{"id": "notation-repeat", "mode": "orderedFinite",
                                  "defaultRealization": "fixed", "visits": visits}]


_DYNAMICS = {"pppp", "ppp", "pp", "p", "mp", "mf", "f", "ff", "fff", "ffff", "sfz", "fp"}
_ORNAMENTS = {"trill", "turn", "inverted-turn", "mordent", "inverted-mordent", "shake"}
_ARTICULATIONS = {"staccato", "staccatissimo", "tenuto", "accent", "strong-accent", "detached-legato"}


def _read_graces(events):
    rows = []
    for event in events:
        if "grace" not in event:
            continue
        g = event["grace"]
        p = event.get("soundingPitch", event["writtenPitch"])
        midi = (int(p["octave"]) + 1) * 12 + _NATURAL[_LETTERS.index(p["step"])] + int(p["alter"]["numerator"])
        rows.append((event["id"][6:], g["anchorEventId"][6:].rsplit(":", 1)[0], g["placement"],
                     midi, event["value"]["type"], g["slash"]))
    return rows


def _invalid_grace():
    raise SdkError("SDK.INVALID_ARGUMENT", "Expected unique grace IDs, existing principal notes, placement, MIDI pitch, value and slash.")


def _append_graces(events, rows, attacks, releases, plan):
    ids, orders = set(), {}
    keys, _, interval = plan or ([], [], None)
    displacement = interval[1] + 12 * interval[2] if interval else 0
    for row in rows:
        if not isinstance(row, (tuple, list)) or len(row) != 6:
            _invalid_grace()
        identity, principal, placement, midi, value, slash = row
        if (not isinstance(identity, str) or not re.fullmatch("[A-Za-z0-9][A-Za-z0-9._:-]{0,95}", identity)
                or identity in ids or not isinstance(principal, str) or principal not in attacks
                or placement not in ("before", "after") or type(midi) is not int or not 0 <= midi <= 127
                or value not in ("quarter", "eighth", "16th", "32nd") or type(slash) is not bool):
            _invalid_grace()
        ids.add(identity)
        anchor = (attacks if placement == "before" else releases)[principal]
        key = anchor["id"], placement
        order = orders.get(key, 0)
        orders[key] = order + 1
        measure = int(anchor["measureId"][4:])
        fifths = next((f for m, f in reversed(keys) if m <= measure), 0)
        written = _choose_pitch(midi - displacement, fifths)
        events.append({"id": "grace:" + identity, "kind": "note", "partId": "part",
                       "staffId": anchor["staffId"], "voiceId": anchor["voiceId"], "measureId": anchor["measureId"],
                       "offsetQuarter": anchor["offsetQuarter"], "durationQuarter": _rational(0),
                       "value": {"type": value, "dots": 0}, "writtenPitch": written,
                       **({"soundingPitch": _sounding(written, midi, interval)} if interval else {}),
                       "grace": {"anchorEventId": anchor["id"], "placement": placement, "order": order, "slash": slash}})


_ACCIDENTAL_CODES = ("flat-flat", "flat", "natural", "sharp", "double-sharp")


def _read_courtesy(events):
    rows = []
    for event in events:
        sign = event.get("accidental", {})
        if sign.get("cautionary"):
            enclosure = "parentheses" if sign.get("parentheses") else "bracket" if sign.get("bracket") else "plain"
            if "grace" in event:
                rows.append(("grace", event["id"][6:], enclosure))
            else:
                identity, segment = event["id"][6:].rsplit(":", 1)
                if segment == "0":
                    rows.append(("note", identity, enclosure))
                else:
                    q = event["offsetQuarter"]
                    tick, remainder = divmod(int(q["numerator"]) * 480, int(q["denominator"]))
                    if remainder:
                        raise ValueError
                    rows.append(("tie", identity, enclosure, int(event["measureId"][4:]), tick))
    return rows


def _rebar_courtesy(rows, before, after):
    # A bar number can still exist after a meter edit but point at another tick.
    result = []
    for row in rows:
        if row[0] != "tie":
            result.append(row)
            continue
        _, identity, enclosure, measure, offset = row
        tick = before[measure].start + offset
        bar = next((b for b in after if tick < b.end), None)
        if bar is None:
            raise SdkError("SDK.INVALID_ARGUMENT",
                           f"Courtesy accidental for {identity} at Source Tick {tick} falls outside the score.",
                           pointer="/notation/events")
        result.append(("tie", identity, enclosure, bar.order, tick - bar.start))
    return result


def _apply_courtesy(events, rows):
    def invalid():
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected distinct existing notes, grace notes or tied continuations and valid courtesy enclosures.")

    if not isinstance(rows, (list, tuple)) or len(rows) > 1536:
        invalid()
    if not rows:
        return
    # Segment numbers change when durations are regrouped. Bind to the bar, offset and Core ID.
    targets = {}
    for event in events:
        if event["kind"] != "note":
            continue
        if "grace" in event or event["id"].endswith(":0"):
            targets[event["id"]] = event
        else:
            q = event["offsetQuarter"]
            tick = q["numerator"] * 480 // q["denominator"]
            targets[(event["measureId"], tick, event["id"][6:].rsplit(":", 1)[0])] = event
    for row in rows:
        if not isinstance(row, (list, tuple)) or not row or len(row) not in ((4, 5) if row[0] == "tie" else (3,)):
            invalid()
        kind, identity, enclosure = row[:3]
        if (kind not in ("note", "grace", "tie") or not isinstance(identity, str)
                or enclosure not in ("plain", "parentheses", "bracket")):
            invalid()
        if kind == "tie":
            tick = row[4] if len(row) == 5 else 0
            if type(row[3]) is not int or not 0 <= row[3] < 64 or type(tick) is not int or tick < 0:
                invalid()
            key = (f"bar:{row[3]}", tick, identity)
        else:
            key = f"event:{identity}:0" if kind == "note" else f"grace:{identity}"
        event = targets.get(key)
        if event is None and kind == "tie" and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,95}", identity):
            raise SdkError("SDK.INVALID_ARGUMENT",
                           f"Missing courtesy accidental target for {identity} at bar:{row[3]}, offset {tick} ticks.",
                           pointer="/notation/events")
        if event is None or event.get("accidental", {}).get("cautionary"):
            invalid()
        code = _ACCIDENTAL_CODES[event["writtenPitch"]["alter"]["numerator"] + 2]
        event["accidental"] = {"code": code, "cautionary": True}
        if enclosure != "plain":
            event["accidental"][enclosure] = True


_MULTI_REST_CODE = "ostf:multi-measure-rest"
_MULTI_REST_KEY = "io.github.yoh-nak.ostf.multimeasure-rests"


def _multi_rest_limits(notation):
    blocked = {e["measureId"] for e in notation["events"] if not e.get("fullMeasureRest")}
    boundaries = {int(c["measureId"][4:]) for c in notation.get("attributeChanges", [])}
    for mark in notation.get("navigation", []):
        for point in (mark["anchor"], mark.get("end")):
            if point:
                boundaries.add(int(point["measureId"][4:]) + bool(point["offsetQuarter"]["numerator"]))
    return blocked, boundaries


def _apply_multi_rests(notation, ranges, count, pickup, closing, legacy_encoding):
    def invalid():
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected ordered disjoint ranges of complete silent measures without internal changes or navigation.")

    if not isinstance(ranges, (tuple, list)) or len(ranges) > 32:
        invalid()
    if not ranges:
        return
    blocked, boundaries = _multi_rest_limits(notation)
    groups = []
    previous = 0
    for row in ranges:
        if not isinstance(row, (tuple, list)) or len(row) != 2 or any(type(x) is not int for x in row):
            invalid()
        start, stop = row
        if (start < previous or stop > count or stop - start < 2 or (pickup and not start)
                or (closing and stop == count)):
            invalid()
        ids = []
        for m in range(start, stop):
            if f"bar:{m}" in blocked or (m > start and m in boundaries):
                invalid()
            ids.append(f"bar:{m}")
        if legacy_encoding:
            groups.append(ids)
        else:
            notation["spans"].append({
                "id": f"multi-rest:{start}", "kind": "other", "code": _MULTI_REST_CODE,
                "start": {"measureId": ids[0], "offsetQuarter": _quarters(0)},
                "end": {"measureId": ids[-1], "offsetQuarter": notation["measures"][stop - 1]["durationQuarter"]}})
        previous = stop
    # Preserve existing legacy groups until explicit migration.
    if legacy_encoding:
        notation["extensions"] = {_MULTI_REST_KEY: {"version": "1.0.0", "data": {"groups": groups}}}


def _read_directions(notation, graces, courtesy, rests):
    def note_id(anchor):
        return anchor["eventId"][6:].rsplit(":", 1)[0]

    marks = [(note_id(m["anchor"]), m["code"][5:]) for m in notation.get("marks", [])
             if m["kind"] in ("dynamic", "articulation")]
    symbols = [(note_id(m["anchor"]), m["code"][5:]) for m in notation.get("marks", [])
               if m["kind"] in ("ornament", "fermata", "breath", "caesura")]
    slurs = [(s["id"][5:], note_id(s["start"]), note_id(s["end"]), s["placement"])
             for s in notation["spans"] if s["kind"] == "slur"]
    hairpins = [(note_id(s["start"]), note_id(s["end"]), s["hairpinType"])
                for s in notation["spans"] if s["kind"] == "hairpin"]
    splits = [(s["end"]["eventId"][6:].rsplit(":", 1)[0], int(s["id"].split(":")[1]))
              for s in notation["spans"] if s["kind"] == "tie" and s["id"].startswith(("split:", "splitd:"))]
    groups = notation.get("extensions", {}).get(_MULTI_REST_KEY, {}).get("data", {}).get("groups", [])
    multi_rests = []
    for ids in groups:
        start = int(ids[0][4:])
        multi_rests.append((start, start + len(ids)))
    if not groups:
        multi_rests = [(int(s["start"]["measureId"][4:]), int(s["end"]["measureId"][4:]) + 1)
                       for s in notation["spans"] if s["kind"] == "other" and s.get("code") == _MULTI_REST_CODE]
    return marks, hairpins, symbols, slurs, graces, courtesy, splits, rests, multi_rests, _MULTI_REST_KEY in notation.get("extensions", {})


def _apply_directions(notation, notes, directions, plan):
    def invalid():
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected distinct marks and nonoverlapping hairpins on existing notes in one voice per span.")

    def invalid_phrase():
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected unique symbols and named forward slurs between notes in the same voice.")

    marks, hairpins, symbols, slurs, graces, *_ = directions
    if not isinstance(graces, (tuple, list)) or len(graces) > 512:
        _invalid_grace()
    if (not isinstance(symbols, (tuple, list)) or len(symbols) > 2048
            or not isinstance(slurs, (tuple, list)) or len(slurs) > 1024):
        invalid_phrase()
    if (not isinstance(marks, (list, tuple)) or len(marks) > 2048
            or not isinstance(hairpins, (list, tuple)) or len(hairpins) > 1024):
        invalid()
    if not marks and not hairpins and not symbols and not slurs and not graces:
        return
    by_note = {note.id: note for note in notes}
    attacks, releases = {}, {}
    for event in notation["events"]:
        if event["kind"] == "note":
            identity, segment = event["id"][6:].rsplit(":", 1)
            if segment == "0":
                attacks[identity] = event
            releases[identity] = event
    _append_graces(notation["events"], graces, attacks, releases, plan)
    used = set()
    for row in marks:
        if not isinstance(row, (list, tuple)) or len(row) != 2 or not all(isinstance(x, str) for x in row):
            invalid()
        identity, token = row
        event = attacks.get(identity)
        dynamic = token in _DYNAMICS
        if not event or not (dynamic or token in _ARTICULATIONS):
            invalid()
        key = (event["voiceId"], by_note[identity].start_tick) if dynamic else (token, identity)
        if key in used:
            invalid()
        used.add(key)
        mark = {"id": f"mark:{token}:{identity}", "kind": "dynamic" if dynamic else "articulation",
                "anchor": {"eventId": event["id"], "edge": "start"}, "partId": "part",
                "staffId": event["staffId"], "voiceId": event["voiceId"], "code": "ostf:" + token}
        if dynamic:
            mark["text"] = token
        notation.setdefault("marks", []).append(mark)
    for row in symbols:
        if not isinstance(row, (tuple, list)) or len(row) != 2 or not all(isinstance(x, str) for x in row):
            invalid_phrase()
        identity, token = row
        ornament = token in _ORNAMENTS
        event = (attacks if ornament else releases).get(identity)
        key = token, identity
        if not event or not (ornament or token in ("fermata", "breath", "caesura")) or key in used:
            invalid_phrase()
        used.add(key)
        notation.setdefault("marks", []).append({
            "id": f"mark:{token}:{identity}", "kind": "ornament" if ornament else token,
            "anchor": {"eventId": event["id"], "edge": "start" if ornament else "end"}, "partId": "part",
            "staffId": event["staffId"], "voiceId": event["voiceId"], "code": "ostf:" + token})
    ranges = []
    for row in hairpins:
        if not isinstance(row, (list, tuple)) or len(row) != 3 or not all(isinstance(x, str) for x in row):
            invalid()
        first, last, direction = row
        a = attacks.get(first)
        b = (releases if first == last else attacks).get(last)
        if not a or not b or a["voiceId"] != b["voiceId"] or direction not in ("crescendo", "diminuendo"):
            invalid()
        start = by_note[first].start_tick
        end = by_note[last].end_tick_exclusive if first == last else by_note[last].start_tick
        if start >= end or any(v == a["voiceId"] and start < stop and begin < end for v, begin, stop in ranges):
            invalid()
        ranges.append((a["voiceId"], start, end))
        notation["spans"].append({"id": "hairpin:" + first, "kind": "hairpin",
                                  "start": {"eventId": a["id"], "edge": "start"},
                                  "end": {"eventId": b["id"], "edge": "end" if first == last else "start"},
                                  "hairpinType": direction})
    slur_ids, pairs = set(), set()
    for row in slurs:
        if not isinstance(row, (tuple, list)) or len(row) != 4 or not all(isinstance(x, str) for x in row):
            invalid_phrase()
        identity, first, last, placement = row
        a, b = attacks.get(first), releases.get(last)
        if (not re.fullmatch("[A-Za-z0-9][A-Za-z0-9._:-]{0,95}", identity)
                or identity in slur_ids or (first, last) in pairs or placement not in ("auto", "above", "below")
                or not a or not b or a["voiceId"] != b["voiceId"]
                or by_note[first].start_tick >= by_note[last].start_tick):
            invalid_phrase()
        slur_ids.add(identity)
        pairs.add((first, last))
        notation["spans"].append({"id": "slur:" + identity, "kind": "slur",
                                  "start": {"eventId": a["id"], "edge": "start"},
                                  "end": {"eventId": b["id"], "edge": "end"}, "placement": placement})


def _build(count, notes, allow_chords, lower_voice=None, cross=None, dotted=False, tuplets=None, plan=None, beams=None, meters=None, pickup_ticks=0, ending=(0, "regular"), repeats=(), jump=None, directions=None, legacy=False, capture_breaks=None, *, percussion=False):
    piano = cross is not None
    dual = lower_voice is not None
    if meters is None:
        meters = [(0, 4, 4)]
    bars, timeline = _meter_map(count, meters, pickup_ticks, ending)
    grids = _tuplet_grid(bars, dual, tuplets)
    ids = {"melody", "clip", "lower", "lower-clip"} if dual else {"melody", "clip"}
    splits = _split_map(directions[6] if directions is not None else ())
    rests = _rest_plans(directions[7] if directions is not None else (), bars, dual)
    playback, events, spans = _write_voice(bars, notes, allow_chords, ids, "voice", dotted, grids["melody"], splits, rests["melody"], "up" if dual and not piano else None, cross, percussion=percussion)
    duration = bars[-1].end
    voices = [{"id": "voice", "partId": "part", "defaultStaffId": "staff"}]
    tracks = [{"id": "melody", "name": "Melody", "trackType": "melodic",
               "clips": [{"id": "clip", "start": 0, "duration": duration, "notes": playback}]}]
    if dual:
        lower, written, ties = _write_voice(bars, lower_voice, allow_chords, ids, "lower-voice", dotted, grids["lower"], splits, rests["lower"], None if piano else "down", cross)
        voices.append({"id": "lower-voice", "partId": "part", "defaultStaffId": "bass" if piano else "staff"})
        tracks.append({"id": "lower", "name": "Lower", "trackType": "melodic",
                       "clips": [{"id": "lower-clip", "start": 0, "duration": duration, "notes": lower}]})
        events.extend(written)
        spans.extend(ties)
    if splits:
        _invalid_split()
    if cross and not cross.issubset({n.id for n in (*notes, *lower_voice)}):
        raise SdkError("SDK.INVALID_ARGUMENT", "Unknown cross-staff note ID.")
    notation = {
        "profileVersion": "1.0.0", "id": "notation",
        "parts": [{"id": "part", "name": "Piano" if piano else "Melody", "order": 0}],
        "staves": [{"id": "staff", "partId": "part", "number": 1, "kind": "standard",
                    "initialAttributes": {"clef": {"sign": "G", "line": 2},
                                          "meter": _printed_meter(*meters[0][1:])}}],
        "voices": voices,
        "measures": [{"id": f"bar:{i}", "partId": "part", "order": i, "label": str(i if pickup_ticks else i + 1),
                      **({"implicit": True} if pickup_ticks and not i else {}),
                      "durationQuarter": _quarters(bars[i].end - bars[i].start),
                      **({"rightBarline": ending[1]} if i == count - 1 and ending[1] != "regular" else {})}
                     for i in range(count)],
        "events": events, "spans": spans,
    }
    if piano:
        notation["staves"].append({
            "id": "bass", "partId": "part", "number": 2, "kind": "standard",
            "initialAttributes": {"clef": {"sign": "F", "line": 4},
                                  "meter": _printed_meter(*meters[0][1:])}})
    score = {
        "format": "OSTF", "version": "6.0.0", "ppq": 480, "song": {"title": "Melody"},
        "timeline": {"sections": [], "tempoChanges": [{"at": 0, "bpm": 120}],
                     "meterChanges": timeline, "duration": duration, "barOrigin": pickup_ticks},
        "harmony": {"chords": [], "scales": []},
        "tracks": tracks,
        "soundSlots": [], "lyrics": {"documents": [], "phrases": [], "units": [], "alignments": []},
        "resources": [], "notation": notation,
    }
    all_notes = [*notes, *(lower_voice or ())]
    fifths = _apply_spelling(notation, count, all_notes, plan) if plan is not None else None
    for m, *signature in meters[1:]:
        notation.setdefault("attributeChanges", []).append({
            "id": f"meter:{m}", "partId": "part", "measureId": f"bar:{m}",
            "offsetQuarter": _rational(0), "attributes": {"meter": _printed_meter(*signature)}})
    if beams is not None:
        _add_beams(events, spans, beams, bars, capture_breaks)
    _apply_repeats(score, bars, repeats, jump)
    if directions is not None:
        _apply_directions(notation, all_notes, directions, plan)
    if fifths or (not legacy and directions and directions[4]):
        _apply_accidentals(events, all_notes, fifths or [0] * count, legacy)
    if directions is not None:
        _apply_courtesy(events, directions[5])
        _apply_multi_rests(notation, directions[8], count, pickup_ticks, ending[0], directions[9])
    data = json.dumps(score, separators=(",", ":")).encode()
    _inspect_notation(parse_json(data))
    return data



_LETTERS = "CDEFGAB"
_NATURAL = (0, 2, 4, 5, 7, 9, 11)


def _fifth_shift(interval):
    if interval is None:
        return 0
    d, c, o = interval
    if (any(type(v) is not int for v in interval) or abs(d) > 6 or abs(c) > 11 or abs(o) > 2
            or abs(7 * c - 12 * d) > 7):
        raise SdkError("SDK.INVALID_ARGUMENT", "Unsupported written-to-sounding interval.")
    return 7 * c - 12 * d


def _sounding(written, midi, interval):
    steps, _, octaves = interval
    carry, index = divmod(_LETTERS.index(written["step"]) + steps, 7)
    octave = written["octave"] + carry + octaves
    alter = midi - (octave + 1) * 12 - _NATURAL[index]
    if abs(alter) > 2:
        raise SdkError("SDK.INVALID_ARGUMENT", "Unsupported sounding spelling.")
    return {"step": _LETTERS[index], "alter": _rational(alter), "octave": octave}


def _read_spelling(notation):
    key = notation["staves"][0]["initialAttributes"].get("key")
    t = notation["staves"][0]["initialAttributes"].get("transpose")
    if key is None and t is None:
        return None
    interval = (int(t["diatonic"]), int(t["chromatic"]["numerator"]), int(t["octaveChange"])) if t else None
    keys = [(0, int(key["fifths"]))] if key else []
    for change in notation.get("attributeChanges", []):
        if "key" not in change["attributes"]:
            continue
        keys.append((int(change["measureId"][4:]), int(change["attributes"]["key"]["fifths"])))
    names = [(e["id"][6:-2], e["writtenPitch"]["step"]) for e in notation["events"]
             if e["kind"] == "note" and e["id"].endswith(":0")]
    return keys, names, interval


def _key_alter(step, fifths):
    order = "BEADGCF" if fifths < 0 else "FCGDAEB"
    return (-1 if fifths < 0 else 1) if step in order[:abs(fifths)] else 0


def _choose_pitch(midi, f, wanted=None):
    result = None
    best = 4
    for step, semitone in zip(_LETTERS, _NATURAL):
        if wanted and step != wanted:
            continue
        distance = midi - semitone
        alter = (distance + 2) % 12 - 2
        if abs(alter) > (2 if wanted else 1):
            continue
        rank = (0 if alter == _key_alter(step, f) else 1 if alter == 0
                else 2 if (alter < 0) == (f < 0) else 3)
        if rank < best:
            best = rank
            result = {"step": step, "alter": _rational(alter),
                                     "octave": (distance - alter) // 12 - 1}
    if result is None:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a playable note spelling.")
    return result


def _apply_spelling(notation, count, notes, plan):
    keys, names, interval = plan

    def invalid():
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected ordered keys from bar zero and unique, playable note spellings.")

    if (not isinstance(keys, (list, tuple)) or not isinstance(names, (list, tuple))
            or len(keys) > count or len(names) > len(notes)):
        invalid()
    if not keys and not names and interval is None:
        return
    if not keys and interval is None:
        invalid()
    _fifth_shift(interval)
    displacement = 0
    if interval:
        d, c, o = interval
        displacement = c + 12 * o
        for staff in notation["staves"]:
            staff["initialAttributes"]["transpose"] = {
                "diatonic": d, "chromatic": _rational(c), "octaveChange": o}
    fifths = [0] * count
    last = -1
    for row in keys:
        if not isinstance(row, (tuple, list)) or len(row) != 2:
            invalid()
        measure, value = row
        if (type(measure) is not int or not last < measure < count or (last < 0 and measure != 0)
                or type(value) is not int or abs(value) > 7):
            invalid()
        last = measure
        fifths[measure:] = [value] * (count - measure)
        key = {"kind": "traditional", "fifths": value}
        if not measure:
            for staff in notation["staves"]:
                staff["initialAttributes"]["key"] = key
        else:
            notation.setdefault("attributeChanges", []).append({
                "id": f"key:{measure}", "partId": "part", "measureId": f"bar:{measure}",
                "offsetQuarter": _rational(0), "attributes": {"key": key}})
    selected = {}
    for row in names:
        if (not isinstance(row, (tuple, list)) or len(row) != 2 or not isinstance(row[0], str)
                or not isinstance(row[1], str) or not re.fullmatch("[A-G]", row[1]) or row[0] in selected):
            invalid()
        selected[row[0]] = row[1]
    by_id = {n.id: n for n in notes}
    written = {}
    for event in notation["events"]:
        if event["kind"] != "note":
            continue
        identity, segment = event["id"][6:].rsplit(":", 1)
        if segment != "0":
            event["writtenPitch"] = written[identity]
            if interval:
                event["soundingPitch"] = _sounding(written[identity], by_id[identity].pitch, interval)
            continue
        note = by_id[identity]
        f = fifths[int(event["measureId"][4:])]
        wanted = selected.pop(identity, None)
        pitch = written[identity] = event["writtenPitch"] = _choose_pitch(note.pitch - displacement, f, wanted)
        if interval:
            event["soundingPitch"] = _sounding(pitch, note.pitch, interval)
    if selected:
        invalid()
    return fifths


def _apply_accidentals(events, notes, fifths, legacy):
    by_id = {note.id: note for note in notes}
    attacks = {}
    for event in events:
        grace = event.get("grace")
        if event["kind"] != "note" or (legacy if grace else not event["id"].endswith(":0")):
            continue
        anchor = grace["anchorEventId"] if grace else event["id"]
        note = by_id[anchor[6:].rsplit(":", 1)[0]]
        # Shared tick: departing after-graces, arriving before-graces, then the attack.
        phase = 2 if not grace else 0 if grace["placement"] == "after" else 1
        tick = note.end_tick_exclusive if phase == 0 else note.start_tick
        slot = tick, phase, grace["order"] if grace else 0
        pitch = event["writtenPitch"]
        position = event["measureId"], event["staffId"], pitch["step"], pitch["octave"]
        attacks.setdefault(position, {}).setdefault(slot, []).append(event)
    for (measure, _, step, _octave), times in attacks.items():
        active = _key_alter(step, fifths[int(measure[4:])])
        for _, group in sorted(times.items()):
            alterations = {e["writtenPitch"]["alter"]["numerator"] for e in group}
            for event in group:
                alter = event["writtenPitch"]["alter"]["numerator"]
                if len(alterations) > 1 or active != alter:
                    event["accidental"] = {"code": _ACCIDENTAL_CODES[alter + 2]}
            active = next(iter(alterations)) if len(alterations) == 1 else None


def _review(source, dual, piano, allow_chords, *, include_suggestions=False, capture_breaks=None, percussion=False):
    data = ByteSequence.capture(source, _LIMIT).copy_bytes()
    score = parse_json(data)
    try:
        tracks = score["tracks"]
        if not isinstance(tracks, list) or not 1 <= len(tracks) <= (2 if dual else 1):
            raise ValueError
        prior = []
        for track in tracks:
            old = track["clips"][0]["notes"]
            if not isinstance(old, list) or len(old) > 512:
                raise ValueError
            prior.append([CoreNotePlacement(n["id"], int(n["start"]), int(n["start"] + n["duration"]),
                                            int(n["pitch"])) for n in old])
        courtesy = _read_courtesy(score["notation"]["events"])
        graces = _read_graces(score["notation"]["events"])
        score["notation"]["events"] = [e for e in score["notation"]["events"] if "grace" not in e]
        previous_cross = None
        if piano and len(score["notation"]["staves"]) == 2:
            if len(prior) != 2:
                raise ValueError
            previous_cross = set()
            for event in score["notation"]["events"]:
                default = "staff" if event["voiceId"] == "voice" else "bass"
                if (event["kind"] == "note" and isinstance(event["id"], str)
                        and event["id"].endswith(":0") and event["staffId"] != default):
                    previous_cross.add(event["id"][len("event:"):-2])
        manual = next((s for s in score["notation"]["spans"]
                       if s["kind"] == "tie" and s["id"].startswith(("split:", "splitd:"))), None)
        grouped = [e for e in score["notation"]["events"]
                   if e["kind"] == "rest" and re.match(r"^(lower-voice:)?rest-groupd?:", e["id"])]
        rests = []
        for event in grouped:
            q, d = event["offsetQuarter"], event["durationQuarter"]
            rests.append(("melody" if event["voiceId"] == "voice" else "lower", int(event["measureId"][4:]),
                          int(q["numerator"]) * 480 // int(q["denominator"]),
                          int(d["numerator"]) * 480 // int(d["denominator"])))
        if manual:
            prior_dots = manual["id"].startswith("splitd:")
        elif grouped:
            prior_dots = "rest-groupd:" in grouped[0]["id"]
        else:
            prior_dots = any(e["value"]["dots"] > 0 or (e["value"]["type"] == "16th" and "timeModification" not in e["value"])
                             for e in score["notation"]["events"])
        previous = []
        for span in score["notation"]["spans"]:
            if span["kind"] == "tuplet":
                if not isinstance(span["id"], str):
                    raise ValueError
                _, track_id, tick = span["id"].split(":")
                previous.append((track_id, int(tick), int(span["tuplet"]["actual"])))
        plan = _read_spelling(score["notation"])
        beams = {i: s["id"] for s in score["notation"]["spans"]
                 if s["kind"] == "beam" and s["beamLevel"] == 1 for i in s["eventIds"]}
        changes = [c for c in score["notation"].get("attributeChanges", []) if "meter" in c["attributes"]]
        pickup_ticks = int(score["timeline"]["barOrigin"])
        meters = []
        for i, c in enumerate(score["timeline"]["meterChanges"]):
            m = int(changes[i - 1]["measureId"][4:]) if i else 0
            attrs = changes[i - 1]["attributes"] if i else score["notation"]["staves"][0]["initialAttributes"]
            beats = attrs["meter"]["groups"][0]["beats"]
            signature = (m, int(c["numerator"]), int(c["denominator"]))
            meters.append((*signature, list(map(int, beats))) if len(beats) > 1 else signature)
        measures = score["notation"]["measures"]
        q = measures[-1]["durationQuarter"]
        ticks, remainder = divmod(int(q["numerator"]) * 480, int(q["denominator"]))
        if remainder:
            raise ValueError
        n, d = meters[-1][1:3]
        if ticks == n * 1920 // d or (pickup_ticks and len(measures) == 1):
            ticks = 0
        ending = ticks, measures[-1].get("rightBarline", "regular")
        marks = score["notation"].get("navigation", [])
        if not isinstance(marks, list) or len(marks) > 260:
            raise ValueError
        jump = _read_jump(marks)
        repeats = _read_repeats([m for m in marks if m["kind"] in ("repeat-start", "repeat-end", "ending")])
        directions = _read_directions(score["notation"], graces, courtesy, rests)
        args = (len(score["notation"]["measures"]), prior[0], allow_chords,
                  prior[1] if len(prior) == 2 else None, previous_cross, prior_dots, previous, plan, beams, meters, pickup_ticks, ending, repeats, jump, directions)
        # Only accept earlier grace scores if their original encoding matches exactly.
        if _build(*args, capture_breaks=capture_breaks, percussion=percussion) != data and not (
                graces and not courtesy and _build(*args, legacy=True) == data):
            raise ValueError
        if include_suggestions:
            saved = directions[8]
            blocked, boundaries = _multi_rest_limits(score["notation"])
            blocked.update(f"bar:{m}" for a, b in saved for m in range(a, b))
            result = list(saved)
            stop = len(score["notation"]["measures"]) - bool(ending[0])
            start = int(bool(pickup_ticks))
            for m in range(start, stop + 1):
                skip = f"bar:{m}" in blocked
                if skip or m in boundaries or m == stop:
                    if m - start >= 2:
                        result.append((start, m))
                    start = m + int(skip)
            directions = (*directions[:8], sorted(result), directions[9])
        return len(score["notation"]["measures"]), prior, previous_cross, prior_dots, previous, plan, beams, meters, pickup_ticks, ending, repeats, jump, directions
    except (AttributeError, KeyError, IndexError, TypeError, ValueError, OverflowError, ZeroDivisionError, SdkError):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Only exact melody outputs can be replaced.") from None


def _stage(measure_count, notes, source, allow_chords, lower_voice, cross=None, dotted=None, tuplets=None, meters=None, pickup_ticks=None):
    if dotted is not None and type(dotted) is not bool:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean dotted option.")
    if type(allow_chords) is not bool:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean chord option.")
    plan = None
    beams = None
    ending = (0, "regular")
    repeats = ()
    jump = None
    directions = None
    if source is not None:
        positions = _BeamPositions()
        old_count, prior, _, prior_dots, previous, saved, beams, saved_meters, old_pickup, ending, repeats, jump, directions = _review(
            source, lower_voice is not None, cross is not None, allow_chords, capture_breaks=positions)
        if pickup_ticks is None:
            pickup_ticks = old_pickup
        if meters is None and type(measure_count) is int:
            meters = [row for row in saved_meters if row[0] < measure_count]
        if directions[6] or beams or any(row[0] == "tie" for row in directions[5]):
            before, _ = _meter_map(old_count, saved_meters, old_pickup, ending)
            after, _ = _meter_map(measure_count, meters, pickup_ticks, ending)
            # Regroup an already beamed score when beats move within fixed bars.
            # A former beat boundary is not a manual break.
            fixed_bars = len(before) == len(after) and all(a.end == b.end for a, b in zip(before, after))
            if (directions[6] or (beams and fixed_bars)) and any(
                    a.ends != b.ends or a.simple != b.simple for a, b in zip(before, after)):
                beams = positions
            signs = _rebar_courtesy(directions[5], before, after)
            directions = (*directions[:5], signs, *directions[6:])
        if dotted is None:
            dotted = prior_dots
        if tuplets is None:
            tuplets = previous
        if (saved and type(measure_count) is int and isinstance(notes, Sequence) and len(notes) <= 512
                and (lower_voice is None or (isinstance(lower_voice, Sequence) and len(lower_voice) <= 512))):
            keys, names, interval = saved
            pitches = {n.id: n.pitch for track in prior for n in track}
            keep = {n.id for n in (*notes, *(lower_voice or ())) if isinstance(n, CoreNotePlacement)
                    and isinstance(n.id, str) and pitches.get(n.id) == n.pitch}
            plan = [(m, f) for m, f in keys if m < measure_count], [(i, s) for i, s in names if i in keep], interval
    if pickup_ticks is None:
        pickup_ticks = 0
    return ByteSequence.capture(_build(measure_count, notes, allow_chords, lower_voice, cross, dotted, tuplets, plan, beams, meters, pickup_ticks, ending, repeats, jump, directions), _LIMIT)


def stage_notation_melody(measure_count: int, notes: Sequence[CoreNotePlacement],
                          source: bytes | bytearray | None = None, *, allow_chords: bool = False,
                          lower_voice: Sequence[CoreNotePlacement] | None = None, dotted: bool | None = None,
                          tuplets: Sequence[tuple[str, int, int]] | None = None,
                          meters: Sequence[tuple[int, int, int] | tuple[int, int, int, Sequence[int]]] | None = None,
                          pickup_ticks: int | None = None) -> ByteSequence:
    """Create a melody with optional measure-indexed meters or replace its full note list in an exact prior output. PPQ 480, eighth grid or dotted sixteenth grid. Optional chords, a lower voice and beat-local triplets or quintuplets."""
    return _stage(measure_count, notes, source, allow_chords, lower_voice, dotted=dotted, tuplets=tuplets, meters=meters, pickup_ticks=pickup_ticks)


def stage_piano_score(measure_count: int, right: Sequence[CoreNotePlacement], left: Sequence[CoreNotePlacement],
                      cross_staff_note_ids: Sequence[str], source: bytes | bytearray | None = None, *,
                      dotted: bool | None = None,
                      tuplets: Sequence[tuple[str, int, int]] | None = None,
                      meters: Sequence[tuple[int, int, int] | tuple[int, int, int, Sequence[int]]] | None = None,
                      pickup_ticks: int | None = None) -> ByteSequence:
    """Write one piano part with treble and bass staves. Crossed note IDs change display staff only. Supports dotted values and beat-local triplets or quintuplets."""
    if (left is None or not isinstance(cross_staff_note_ids, Sequence)
            or isinstance(cross_staff_note_ids, (str, bytes, bytearray)) or len(cross_staff_note_ids) > 1024
            or any(not isinstance(key, str) for key in cross_staff_note_ids)
            or len(set(cross_staff_note_ids)) != len(cross_staff_note_ids)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected both hands and a list of unique cross-staff note IDs.")
    return _stage(measure_count, right, source, True, left, set(cross_staff_note_ids), dotted, tuplets, meters, pickup_ticks)


def stage_notation_spelling(source: bytes | bytearray, keys: Sequence[tuple[int, int]],
                            names: Sequence[tuple[str, str]]) -> ByteSequence:
    """Replace printed key signatures and pitch spellings without changing any playback note."""
    return _stage_spelling(source, keys, names)


def _stage_spelling(source, keys, names, interval=None):
    """Build written and sounding pitches together when importing a transposing part."""
    count, prior, cross, dotted, groups, saved, beams, meters, pickup_ticks, ending, repeats, jump, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    if interval is None and saved:
        interval = saved[2]
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups,
                                       (keys, names, interval), beams, meters, pickup_ticks,
                                       ending, repeats, jump, directions), _LIMIT)


def stage_notation_transposition(source: bytes | bytearray, diatonic: int, chromatic: int,
                                 octave_change: int = 0) -> ByteSequence:
    """Set the absolute written-to-sounding interval. Core pitches and note timing remain unchanged."""
    count, prior, cross, dotted, groups, saved, beams, meters, pickup_ticks, ending, repeats, jump, directions = _review(source, True, True, True)
    interval = diatonic, chromatic, octave_change
    previous = saved[2] if saved else None
    shift = _fifth_shift(previous) - _fifth_shift(interval)
    keys = [(m, f + shift) for m, f in saved[0]] if saved else []
    delta = (previous[0] if previous else 0) - diatonic
    prior_names = saved[1] if saved else [(n.id, _spelling(n.pitch)["step"]) for track in prior for n in track]
    names = [(i, _LETTERS[(_LETTERS.index(step) + delta) % 7]) for i, step in prior_names]
    plan = (keys, names, interval) if any(interval) else (keys, names, None) if keys else None
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams, meters, pickup_ticks, ending, repeats, jump, directions), _LIMIT)


def stage_notation_beams(source: bytes | bytearray, break_before: Sequence[str] = ()) -> ByteSequence:
    """Regroup by quarter or dotted-quarter beat, optionally breaking before the specified notation events."""
    if (not isinstance(break_before, Sequence) or isinstance(break_before, (str, bytes, bytearray))
            or len(break_before) > 4096 or any(not isinstance(i, str) for i in break_before)
            or len(set(break_before)) != len(break_before)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected unique notation event IDs.")
    count, prior, cross, dotted, groups, plan, _, meters, pickup_ticks, ending, repeats, jump, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, set(break_before), meters, pickup_ticks, ending, repeats, jump, directions), _LIMIT)


def stage_notation_ending(source: bytes | bytearray, final_bar_ticks: int,
                          right_barline: str = "light-heavy") -> ByteSequence:
    """Set the final measure length and right barline. Zero restores the active meter length."""
    count, prior, cross, dotted, groups, plan, beams, meters, pickup, _, repeats, jump, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams,
                                       meters, pickup, (final_bar_ticks, right_barline), repeats, jump, directions), _LIMIT)


def stage_notation_repeats(source: bytes | bytearray,
                           repeats: Sequence[tuple[int, int, int] | tuple[int, int, int, int, int]]) -> ByteSequence:
    """Replace written repeats and their finite playback plan. An empty list removes repeats and retains any jump."""
    count, prior, cross, dotted, groups, plan, beams, meters, pickup, ending, _, jump, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams,
                                       meters, pickup, ending, repeats, jump, directions), _LIMIT)


def stage_notation_jump(source: bytes | bytearray, jump_after: int, return_stop: int = 0,
                        segno: int | None = None, coda: int | None = None) -> ByteSequence:
    """Set one D.C. or D.S. return with optional Fine or Coda. Zero clears the jump."""
    count, prior, cross, dotted, groups, plan, beams, meters, pickup, ending, repeats, _, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    jump = (jump_after, return_stop, segno, coda)
    if type(jump_after) is int and type(return_stop) is int and jump == (0, 0, None, None):
        jump = None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams,
                                       meters, pickup, ending, repeats, jump, directions), _LIMIT)


def stage_notation_marks(source: bytes | bytearray, marks: Sequence[tuple[str, str]],
                         hairpins: Sequence[tuple[str, str, str]]) -> ByteSequence:
    """Replace dynamics, articulations and hairpins by note ID without changing playback notes."""
    count, prior, cross, dotted, groups, plan, beams, meters, pickup, ending, repeats, jump, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams,
                                       meters, pickup, ending, repeats, jump, (marks, hairpins, *directions[2:])), _LIMIT)


def stage_notation_phrasing(source: bytes | bytearray, symbols: Sequence[tuple[str, str]],
                            slurs: Sequence[tuple[str, str, str, str]]) -> ByteSequence:
    """Replace slurs, ornaments, fermatas, breaths and caesuras while retaining dynamics and playback notes."""
    count, prior, cross, dotted, groups, plan, beams, meters, pickup, ending, repeats, jump, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams,
                                       meters, pickup, ending, repeats, jump, (*directions[:2], symbols, slurs, *directions[4:])), _LIMIT)


def stage_notation_grace_notes(source: bytes | bytearray,
                               graces: Sequence[tuple[str, str, str, int, str, bool]]) -> ByteSequence:
    """Replace ordered grace notes without moving or shortening the principal notes."""
    count, prior, cross, dotted, groups, plan, beams, meters, pickup, ending, repeats, jump, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams,
                                       meters, pickup, ending, repeats, jump, (*directions[:4], graces, *directions[5:])), _LIMIT)


def stage_notation_courtesy_accidentals(source: bytes | bytearray,
                                        courtesy: Sequence[tuple[str, str, str] | tuple[str, str, str, int] |
                                                           tuple[str, str, str, int, int]]) -> ByteSequence:
    """Replace courtesy accidentals on principal and grace notes without changing pitch."""
    count, prior, cross, dotted, groups, plan, beams, meters, pickup, ending, repeats, jump, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams,
                                       meters, pickup, ending, repeats, jump, (*directions[:5], courtesy, *directions[6:])), _LIMIT)


def stage_notation_splits(source: bytes | bytearray, splits: Sequence[tuple[str, int]]) -> ByteSequence:
    """Replace manual notation splits while keeping each playback note intact."""
    positions = _BeamPositions()
    count, prior, cross, dotted, groups, plan, _, meters, pickup, ending, repeats, jump, directions = _review(source, True, True, True, capture_breaks=positions)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, positions,
                                       meters, pickup, ending, repeats, jump, (*directions[:6], splits, *directions[7:])), _LIMIT)


def stage_notation_rests(source: bytes | bytearray, rests: Sequence[tuple[str, int, int, int]]) -> ByteSequence:
    """Replace written rest groups without changing playback notes."""
    count, prior, cross, dotted, groups, plan, beams, meters, pickup, ending, repeats, jump, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams,
                                       meters, pickup, ending, repeats, jump, (*directions[:7], rests, *directions[8:])), _LIMIT)


def stage_notation_multi_measure_rests(source: bytes | bytearray, ranges: Sequence[tuple[int, int]]) -> ByteSequence:
    """Replace multi-measure rest display ranges without removing measures or changing playback."""
    count, prior, cross, dotted, groups, plan, beams, meters, pickup, ending, repeats, jump, directions = _review(source, True, True, True)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams,
                                       meters, pickup, ending, repeats, jump, (*directions[:8], ranges, directions[9])), _LIMIT)


def read_notation_multi_measure_rests(source: bytes | bytearray, include_suggestions: bool = False) -> tuple[tuple[int, int], ...]:
    """Read the validated multi-measure rest ranges for display in written order."""
    if not isinstance(include_suggestions, bool):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a boolean suggestion option.")
    return tuple(_review(source, True, True, True, include_suggestions=include_suggestions)[-1][8])


def export_notation_multi_measure_rests(source: bytes | bytearray, target: str,
                                       allow_display_loss: bool = False) -> tuple[ByteSequence | None, tuple[str, ...]]:
    """Export multi-measure rests for a selected edition and report display loss."""
    if target not in ("d6-113", "ostf-6.0.0") or not isinstance(allow_display_loss, bool):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a rest display target and boolean loss consent.")
    count, prior, cross, dotted, groups, plan, beams, meters, pickup, ending, repeats, jump, directions = _review(source, True, True, True)
    if not directions[8] or (target == "d6-113" and not directions[9]):
        return ByteSequence.capture(source, _LIMIT), ()
    if target == "ostf-6.0.0":
        result = stage_notation_multi_measure_rests(source, []) if allow_display_loss else None
        return result, ("OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS",)
    lower = prior[1] if len(prior) == 2 else None
    return ByteSequence.capture(_build(count, prior[0], True, lower, cross, dotted, groups, plan, beams,
                                       meters, pickup, ending, repeats, jump, (*directions[:9], False)), _LIMIT), ()
