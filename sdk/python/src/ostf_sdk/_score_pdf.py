"""Experimental A4 treble and mapped percussion scores. ReportLab is optional and loaded only on export."""

from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
import os
import re
from pathlib import Path

from . import SdkError
from ._json import parse_json
from ._musicxml_export import _score
from ._notation_melody import stage_notation_melody
from ._note_staging import CoreNotePlacement


def _require(ok, reason):
    if not ok:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", reason)


def _written(data):
    # Recognition candidates intentionally omit notation. Only reconstruct the
    # exact single-track SDK profile, never guess a meter or drop other tracks.
    parse_json(data)
    source = json.loads(data)
    if isinstance(source, dict) and "notation" in source:
        return data, False
    try:
        bars, extra = divmod(source["timeline"]["duration"], 1920)
        rows = source["tracks"][0]["clips"][0]["notes"]
        notes = [CoreNotePlacement(n["id"], n["start"], n["start"] + n["duration"], n["pitch"]) for n in rows]
        _require(not extra and 1 <= bars <= 64, "Expected complete 4/4 bars.")
        rebuilt = stage_notation_melody(bars, notes).copy_bytes()
        plain = json.loads(rebuilt)
        del plain["notation"]
        _require(json.dumps(plain, sort_keys=True) == json.dumps(source, sort_keys=True),
                 "Expected the unmodified recognition candidate profile.")
        return rebuilt, True
    except (KeyError, TypeError, ValueError, IndexError, OverflowError):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a written score or a recognition candidate.") from None


def _clef(c, x, y):
    # Scale the original curves from examples/sdk/score-recognition/generate.py.
    c.saveState()
    c.translate(x, y)
    c.scale(.71, .71)
    c.translate(-47, -60)
    p = c.beginPath()
    p.moveTo(51, 64)
    for curve in [(37, 62, 39, 81, 51, 80), (67, 80, 64, 56, 45, 60),
                  (25, 65, 38, 85, 48, 95), (58, 106, 47, 126, 44, 107),
                  (42, 93, 58, 43, 48, 43), (40, 41, 40, 49, 43, 49)]:
        p.curveTo(*curve)
    c.setLineWidth(2)
    c.drawPath(p)
    c.circle(43, 49, 2.3, fill=1, stroke=0)
    c.restoreState()


def _rest(c, x, y, value):
    if value in ("half", "whole"):
        c.rect(x-4, y+(14 if value == "half" else 17.5), 8, 3.5, stroke=0, fill=1)
    elif value == "quarter":
        p = c.beginPath()
        p.moveTo(x-2, y+25)
        for dx, dy in [(3, 19), (-1, 14), (3, 9), (-2, 11)]:
            p.lineTo(x+dx, y+dy)
        p.curveTo(x-6, y+11, x-4, y+6, x, y+4)
        c.setLineWidth(1.9)
        c.drawPath(p)
    elif value == "16th":
        c.setLineWidth(1.1)
        for dx, dy in ((0, 0), (-2, -7)):
            c.circle(x-2+dx, y+22+dy, 1.8, fill=1, stroke=0)
            c.bezier(x-2+dx, y+21+dy, x+dx, y+19+dy, x+2+dx, y+21+dy, x+4+dx, y+23+dy)
        c.line(x+4, y+23, x-2, y+3)
    else:
        c.setLineWidth(1)
        c.circle(x-2, y+18, 1.8, fill=1, stroke=0)
        c.bezier(x-2, y+17, x, y+15, x+2, y+17, x+4, y+19)
        c.line(x+4, y+19, x, y+6)


def _note(c, x, y, pos, value, accidental, *, head_only=False, cross=False):
    h = y + 3.5 * pos
    c.setLineWidth(.85)
    for line in range(-2, pos-1, -2) if pos < 0 else range(10, pos+1, 2):
        c.line(x-7, y+line*3.5, x+7, y+line*3.5)
    if accidental is not None:
        c.setLineWidth(.8)
        c.line(x-13, h-(7 if accidental else 3), x-13, h+7)
        c.line(x-10, h-7, x-10, h+(7 if accidental else 3))
        for dy in (-3, 2):
            c.setLineWidth(1.5)
            extra = 1.7 if accidental else 0
            c.line(x-13-extra, h+dy, x-10+extra, h+dy+1.5)
    c.saveState()
    c.translate(x, h)
    if cross:
        # An open outline distinguishes longer values even with a cross head.
        if value in ("half", "whole"):
            c.setLineWidth(1)
            c.ellipse(-4.6, -3.4, 4.6, 3.4, fill=0, stroke=1)
            dx, dy = 3, 2.4
        else:
            dx, dy = 4, 3
        c.setLineWidth(1.35)
        c.line(-dx, -dy, dx, dy)
        c.line(-dx, dy, dx, -dy)
    else:
        c.rotate(0 if value == "whole" else 20)
        c.setLineWidth(1.45)
        c.ellipse(-4.2, -2.7, 4.2, 2.7, fill=1, stroke=1)
        if value in ("half", "whole"):
            c.setFillColorRGB(1, 1, 1)
            c.ellipse(-3.1, -1.6, 3.1, 1.6, fill=1, stroke=0)
    c.restoreState()
    if not head_only:
        _stem(c, x, y, pos, pos, value)


def _stem(c, x, y, low, high, value, direction=0):
    if value != "whole":
        sign = direction or (1 if low + high < 8 else -1)
        h = y + 3.5 * (low if sign > 0 else high)
        stem = x + sign*4
        tip = h + sign*((29 if value == "16th" else 24) + 3.5*(high-low))
        c.setLineWidth(.95)
        c.line(stem, h, stem, tip)
        if value in ("eighth", "16th"):
            c.setLineWidth(1.6)
            for i in range(2 if value == "16th" else 1):
                start = tip - 6*i*sign
                c.bezier(stem, start, stem+1, start-6*sign, stem+9, start-6*sign, stem+5, start-15*sign)


def _tie(c, left, right, h, pos, direction=0):
    sign = direction or (-1 if pos < 4 else 1)
    c.setLineWidth(.95)
    c.bezier(left, h+sign*4, left+5, h+sign*10, right-5, h+sign*10, right, h+sign*4)


def _font(text, metrics):
    if text.isascii():
        return "Times-Roman"
    from reportlab.pdfbase.ttfonts import TTFont, TTFError
    default = Path(os.environ.get("WINDIR", "/nonexistent")) / "Fonts" / "meiryo.ttc"
    path = Path(os.environ.get("OSTF_PDF_FONT", default))
    _require(path.is_file(), "Set OSTF_PDF_FONT to an embeddable TrueType font for non-ASCII text.")
    try:
        font = TTFont("ScoreText", str(path))
    except (OSError, TTFError):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Set OSTF_PDF_FONT to a readable embeddable TrueType font.") from None
    _require(all(font.face.charToGlyph.get(ord(ch)) for ch in text), "Missing text glyph in OSTF_PDF_FONT.")
    metrics.registerFont(font)
    return font.fontName


def _level(event):
    if event["kind"] == "unpitched":
        # The percussion clef does not establish pitch. Use only MusicXML's
        # five-line display coordinates, never the kit's MIDI note number.
        display = event["unpitched"]
        pos = (display["displayOctave"]-4)*7 + "CDEFGAB".index(display["displayStep"])-2
        _require(-4 <= pos <= 12, "Percussion head outside the supported display range.")
        return pos
    pitch = event["writtenPitch"]
    pos = (pitch["octave"]-4)*7 + "CDEFGAB".index(pitch["step"])-2
    _require(-4 <= pos <= 12, "PDF treble range is A3 to C6.")
    return pos


def _voice_columns(events, companions, directions, bar, rest_shifts):
    """Sort attacks by exact written time, leaving sustained notes in their own voice."""
    def onset(e):
        q = e["offsetQuarter"]
        return Fraction(q["numerator"], q["denominator"])

    events.sort(key=lambda e: (onset(e), -directions[e["voiceId"]]))
    columns = {}
    previous = None
    index = -1
    for event in events:
        start = onset(event)
        if previous is None or start != onset(previous):
            index += 1
        else:
            # Move rests by whole staff spaces when the opposite voice
            # extends into their usual position. Keep space for the TAB below.
            def levels(e):
                return [_level(n) for n in companions.get(e["id"], [e])]

            upper = min(levels(previous)) if previous["kind"] != "rest" else None
            lower = max(levels(event)) if event["kind"] != "rest" else None
            crowded = False
            if upper is not None and lower is not None:
                crowded = upper - lower < 2
            elif lower is not None:
                shift = 14 + 7*max(0, (lower-2)//2)
                rest_shifts[previous["id"]] = shift
                crowded = shift > 42
            elif upper is not None:
                shift = 14 + 7*max(0, (6-upper)//2)
                rest_shifts[event["id"]] = -shift
                crowded = shift > 42
            if (crowded or directions[previous["voiceId"]] != 1
                    or directions[event["voiceId"]] != -1):
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Overlapping voice marks in two-voice PDF.",
                               pointer=f"/notation/measures/{bar}")
        columns[event["id"]] = index
        previous = event
    return columns


def _pitch_label(event):
    pitch = event["writtenPitch"]
    alteration = pitch["alter"]["numerator"]
    sign = "#" if alteration >= 0 else "b"
    return pitch["step"] + sign*abs(alteration) + str(pitch["octave"])


def _place_labels(events, companions, columns, directions, fingers, words, above, below):
    """Keep pitch order on the page, independently of chord serialization order."""
    attacks = {}
    for index, event in enumerate(events):
        key = event["id"]
        members = companions.get(key, [event])
        attacks.setdefault(columns.get(key, index), []).extend(members)
        labelled = sorted((e for e in members if e["id"] in words), key=_level, reverse=True)
        for line, member in enumerate(labelled):
            text = words[member["id"]]
            if len(labelled) > 1:
                text = _pitch_label(member) + "  " + text
            below[member["id"]] = (text, line, directions.get(event["voiceId"], 0))
    for members in attacks.values():
        labelled = sorted((e for e in members if e["id"] in fingers), key=_level)
        for line, member in enumerate(labelled):
            text = fingers[member["id"]]
            if sum(note["kind"] == "note" for note in members) > 1:
                text = _pitch_label(member) + "  " + text
            above[member["id"]] = (text, line)


def _kit_beams(score):
    """Use the same chord leaders and beam boundaries as the MusicXML writer."""
    from ._musicxml_export import _beam_marks
    _require(all(s["kind"] == "beam" and s["beamLevel"] in (1, 2) for s in score["spans"]),
             "Only one or two beam levels are supported on a percussion staff.")
    marks = _beam_marks(score)
    plans = {}
    group = []
    secondary = False
    for event in score["events"]:
        key = event["id"]
        if event.get("chordGroup") and group and event["chordGroup"] == group[-1].get("chordGroup"):
            group.append(event)
            continue
        if key not in marks:
            _require(not group, "Interrupted percussion beam.")
            continue
        levels = dict(marks[key])
        primary, lower = levels.get(1), levels.get(2)
        value = event["value"]["type"]
        _require(len(levels) == len(marks[key]) and event["kind"] == "unpitched"
                 and value in ("eighth", "16th") and (lower is not None) == (value == "16th")
                 and primary in (("continue", "end") if group else ("begin",))
                 and (not group or event["measureId"] == group[0]["measureId"]),
                 "Invalid percussion beam membership.")
        _require(lower in (("continue", "end") if secondary else (None, "begin", "forward hook", "backward hook"))
                 and not (primary == "end" and lower == "forward hook")
                 and not (primary == "begin" and lower == "backward hook"),
                 "Invalid secondary percussion beam.")
        secondary = lower in ("begin", "continue")
        group.append(event)
        if primary == "end":
            _require(not secondary, "Open secondary percussion beam.")
            group = []
    _require(not group, "Unclosed percussion beam.")
    events = {e["id"]: e for e in score["events"]}
    for span in score["spans"]:
        if span["beamLevel"] != 1:
            continue
        members = [events[k] for k in span["eventIds"]]
        low, high = min(map(_level, members)), max(map(_level, members))
        sign = 1 if low+high < 8 else -1
        double = any(e["value"]["type"] == "16th" for e in members)
        tip = (high if sign > 0 else low)*3.5 + sign*(28 if double else 24)
        for event in members:
            key = event["id"]
            if key in marks:
                plans[key] = (sign, tip, marks[key])
    _require(len(plans) == len(marks), "Missing primary percussion beam.")
    return plans


def _draw_kit_beam(c, x, y, members, plan, starts):
    sign, tip, marks = plan
    stem = x+4*sign
    extreme = min if sign > 0 else max
    c.setLineWidth(.95)
    c.line(stem, y+3.5*extreme(map(_level, members)), stem, y+tip)
    c.setLineWidth(3)
    for level, mark in marks:
        h = y+tip-sign*5*(level-1)
        if mark == "begin":
            starts[level] = stem
        elif mark == "end":
            c.line(starts.pop(level)-.45, h, stem+.45, h)
        elif mark in ("forward hook", "backward hook"):
            c.line(stem, h, stem+(9 if mark == "forward hook" else -9), h)


def export_pdf(data, *, tablature=None, adopted=False):
    try:
        from reportlab.lib.pagesizes import A4
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfgen.canvas import Canvas
    except ImportError:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "PDF export requires the optional pdf extra (ReportLab).") from None
    raw, rebuilt = _written(data)
    score, lyrics, title, bpm, meters = _score(raw, allow_percussion=True)
    kit = score.get("_midiKeys")
    if kit:
        _require(not tablature and not lyrics, "Unsupported percussion markings.")
    beams = _kit_beams(score) if kit else {}
    beam_starts = {}
    duo = adopted and len(score["voices"]) == 2
    _require(len(score["staves"]) == len(score["parts"]) == 1 and (duo or len(score["voices"]) == 1),
             "Two voices require one adopted treble staff.")
    directions = {}
    if duo:
        directions = dict(zip((v["id"] for v in score["voices"]), (1, -1)))
    _require(all(len(m) == 2 and m[1] == 4 and m[0] in (3, 4) for m in meters.values()),
             "Expected 3/4 or 4/4.")
    _require(kit or all(s["kind"] == "tie" for s in score["spans"]), "PDF tuplets are not supported.")
    starts = set() if kit else {s["start"]["eventId"] for s in score["spans"]}
    stops = {} if kit else {s["end"]["eventId"]: s["start"]["eventId"] for s in score["spans"]}
    words = {}
    for key, lines in lyrics.items():
        _require(len(lines) == 1 and lines[0]["verse"] == "1" and lines[0].get("placement", "below") == "below"
                 and lines[0]["components"][0].get("syllabic", "single") == "single",
                 "Expected one plain lyric below each attack.")
        words[key] = lines[0]["components"][0]["text"]
    part_name = score["parts"][0]["name"]
    marks = {e["id"]: e["technical"] for e in score["events"] if "technical" in e}
    fingers = {key: "/".join(value["fingerings"]) for key, value in marks.items() if "fingerings" in value}
    positions = {key: (str(value["stringNumber"]), "fr. " + str(value["fret"]))
                 for key, value in marks.items() if "stringNumber" in value}
    font = _font(title + part_name + "".join(words.values()) + "".join(fingers.values()), pdfmetrics)
    _require(pdfmetrics.stringWidth(part_name, font, 10) <= 230, "Part name does not fit the page.")
    width, height = A4
    left, right = 46, width-46
    title_size = min(24, (right-left)/max(1, pdfmetrics.stringWidth(title, font, 1)))
    _require(title_size >= 12, "Title does not fit the page.")
    bars = {m["id"]: [] for m in score["measures"]}
    groups = {}
    companions = {}
    values = {"whole", "half", "quarter", "eighth"}
    if kit:
        values.add("16th")
    for e in score["events"]:
        _require(("chordGroup" not in e or adopted) and e["value"]["type"] in values,
                 "Unsupported PDF duration or chord without an adopted part.")
        _require(pdfmetrics.stringWidth(words.get(e["id"], ""), font, 10) <= 24, "Lyric exceeds its column.")
        if "chordGroup" in e:
            group = groups.setdefault(e["chordGroup"], [])
            group.append(e)
            if len(group) > 1:
                continue
            companions[e["id"]] = group
        bars[e["measureId"]].append(e)
    # A chord occupies one column. Keep the bounded engraving profile explicit:
    # adjacent heads and stacked accidentals need horizontal displacement.
    chord_ties = 0
    chord_words = 0
    chord_fingers = 0
    displaced = {}
    for group in groups.values():
        levels = sorted(_level(e) for e in group)
        if kit and any(b-a == 1 for a, b in zip(levels, levels[1:])):
            _require(not group[0]["value"]["dots"] and group[0]["value"]["type"] != "whole",
                     "Adjacent drum heads require an undotted stemmed value.")
            plan = beams.get(group[0]["id"])
            sign = plan[0] if plan else (1 if levels[0]+levels[-1] < 8 else -1)
            previous = None
            for e in sorted(group, key=_level, reverse=sign < 0):
                pos = _level(e)
                if previous is not None and pos-previous == sign:
                    displaced[e["id"]] = 8*sign
                    previous = None
                else:
                    previous = pos
        _require(2 <= len(group) <= 8 and all(b-a >= (1 if kit else 2) for a, b in zip(levels, levels[1:])),
                 "PDF chords need at least a third between heads.")
        _require(all(e["value"] == group[0]["value"] for e in group), "Unsupported chord value.")
        chord_fingers += sum(e["id"] in fingers for e in group)
        chord_words += sum(e["id"] in words for e in group)
        chord_ties += sum(e["id"] in starts for e in group)
    # Equal columns guarantee space for accidentals, flags and lyric text.
    rows = []
    above, below = {}, {}
    columns = {}
    counts = []
    rest_shifts = {}
    for i, events in enumerate(bars.values()):
        # Reserve a full column for each indication, independently of the
        # sounding pitch. Fail before creating a PDF if a bar cannot fit.
        if duo:
            positions_in_bar = _voice_columns(events, companions, directions, i, rest_shifts)
            columns.update(positions_in_bar)
            counts.append(len(set(positions_in_bar.values())))
        else:
            counts.append(len(events))
        _place_labels(events, companions, columns, directions, fingers, words, above, below)
        column = 36 if duo else 32
        if kit and counts[i] > 13:
            column = 27
        for event in events:
            key = event["id"]
            if key in positions and not tablature:
                column = max(column, 25 + pdfmetrics.stringWidth(positions[key][1], "Helvetica", 8))
            for member in companions.get(key, [event]):
                for labels in (above, below):
                    if member["id"] in labels:
                        text = labels[member["id"]][0]
                        column = max(column, 8 + pdfmetrics.stringWidth(text, font, 10))
        minimum = max(110, column*counts[i]+12) + (22 if i in meters else 0)
        _require(minimum <= right-left-30, "Playing indications exceed the available bar width.")
        if not rows or sum(b[2] for b in rows[-1])+minimum > right-left-30:
            rows.append([])
        rows[-1].append((i, events, minimum))
    if len(rows) > 1 and len(rows[-1]) == 1 and len(rows[-2]) >= 3:
        if rows[-2][-1][2] + rows[-1][0][2] <= right-left-30:
            rows[-1].insert(0, rows[-2].pop())
    output = BytesIO()
    c = Canvas(output, pagesize=A4, invariant=1, pageCompression=1)
    c.setTitle(title)
    c.setCreator("Open Song Timeline Format")
    # Only marked systems need extra clearance above the staff. Reserve
    # space below the last system for lyrics and the page number.
    strings = tablature["openStrings"] if tablature else []
    # Both text baselines stay below the lowest possible downward stem.
    depth = 13 + 11*len(strings) if strings else 0
    previous_lyrics = 0
    layout = []
    pages = 0
    y = 0
    for row in rows:
        keys = [m["id"] for _, events, _ in row for e in events for m in companions.get(e["id"], [e])]
        marked = any(k in (above if strings else marks) for k in keys)
        extra_top = 13 * max((above[k][1] for k in keys if k in above), default=0)
        # Keep a stable baseline per voice throughout the system, even when
        # multiple lyric syllables occur on only one chord in that voice.
        extra_upper = 13 * max((below[k][1] for k in keys if k in below and below[k][2] != -1), default=0)
        extra_lower = 13 * max((below[k][1] for k in keys if k in below and below[k][2] == -1), default=0)
        lyric_space = 32 if duo and any(k in below for k in keys) else 0
        lyric_space += extra_upper + extra_lower
        y -= (134 if marked else 112) + depth + (24 if duo else 0) + previous_lyrics + extra_top
        new_page = y < 80 + depth + lyric_space
        if new_page:
            pages += 1
            y = height - (199 if marked else (183 if strings else 174)) - (16 if duo else 0) - extra_top
            _require(y >= 80 + depth + lyric_space, "Playing indications exceed page height.")
        layout.append((pages, new_page, y, lyric_space, extra_upper))
        previous_lyrics = lyric_space
    for row, (page, new_page, y, lyric_space, extra_upper) in zip(rows, layout):
        if new_page:
            if page > 1:
                c.showPage()
            c.setFont(font, title_size)
            c.drawCentredString(width/2, height-63, title)
            c.setFont("Helvetica", 9)
            c.drawString(left, height-91, "Quarter = " + bpm)
            c.setFont(font, 10)
            c.drawRightString(right, height-91, part_name)
            c.setLineWidth(.55)
            c.line(left, height-100, right, height-100)
            c.setFont("Helvetica", 8)
            if strings:
                names = "C C# D D# E F F# G G# A A# B".split()
                tuning = "   ".join(names[k % 12]+str(k//12-1) for k in strings)
                c.drawString(left, height-112, f"TAB   1-{len(strings)}    {tuning}      Capo {tablature['capoFret']}")
            c.drawCentredString(width/2, 32, f"{page}   /   {pages}")
        c.setLineWidth(.55)
        for line in range(5):
            c.line(left, y+7*line, right, y+7*line)
        if kit:
            for offset in (9, 14):
                c.rect(left+offset, y+7, 3, 14, stroke=0, fill=1)
        else:
            _clef(c, left+13, y)
        tab_y = y-52-lyric_space
        if strings:
            c.setFont("Helvetica-Bold", 9)
            c.drawString(left+2, tab_y-3-5.5*(len(strings)-1), "TAB")
            for line in range(len(strings)):
                level = tab_y-line*11
                c.line(left+25, level, right, level)
            c.line(left+25, tab_y, left+25, tab_y-11*(len(strings)-1))
        x = left+30
        scale = (right-x)/sum(b[2] for b in row)
        # Resolve each tie by its explicit event IDs. A single previous x per
        # voice would bind the second chord member to the first at this onset.
        anchors = {}
        last = {e["voiceId"]: e["id"] for _, events, _ in row for e in events}
        for i, events, minimum in row:
            end = x+minimum*scale
            c.setFont("Helvetica", 7)
            c.drawString(x, y+48, score["measures"][i]["label"])
            if i in meters:
                c.setFont("Times-Bold", 18)
                for j, number in enumerate(meters[i]):
                    c.drawCentredString(x+8, y+15-14*j, str(number))
                x += 22
            step = (end-x)/counts[i]
            accidentals = {}
            last_column = None
            for j, attack in enumerate(events):
                column = columns.get(attack["id"], j)
                if column != last_column:
                    accidental_count = 0
                    last_column = column
                cx = x+(column+.5)*step
                chord = companions.get(attack["id"])
                direction = directions.get(attack["voiceId"], 0)
                for event in chord or [attack]:
                    key, value = event["id"], event["value"]["type"]
                    if event["kind"] == "rest":
                        shift = rest_shifts.get(key, 14*direction)
                        if duo and value in ("whole", "half"):
                            baseline = shift + (21 if value == "whole" else 14)
                            if not 0 <= baseline <= 28:
                                c.setLineWidth(.7)
                                c.line(cx-6, y+baseline, cx+6, y+baseline)
                        _rest(c, cx, y+shift, value)
                        pos = 5+shift/3.5
                    else:
                        pos = _level(event)
                        alter = 0 if kit else event["writtenPitch"]["alter"]["numerator"]
                        mark = alter if accidentals.get(pos, 0) != alter and key not in stops else None
                        if key not in stops:
                            accidentals[pos] = alter
                        if mark is not None:
                            accidental_count += 1
                            _require(accidental_count <= 1, "Multiple simultaneous accidentals need extra columns.")
                        _note(c, cx+displaced.get(key, 0), y, pos, value, mark,
                              head_only=duo or bool(chord) or key in beams,
                              cross=bool(kit) and event.get("notehead") == "x")
                        if duo and not chord:
                            _stem(c, cx, y, pos, pos, value, direction)
                        if key in above:
                            text, line = above[key]
                            c.setFont(font, 10)
                            c.drawCentredString(cx, y+(78 if duo else 58)+13*line, text)
                        if strings:
                            pos_info = marks[key]
                            level = tab_y-11*(pos_info["stringNumber"]-1)
                            c.setFillGray(1)
                            c.rect(cx-7, level-5, 14, 10, fill=1, stroke=0)
                            c.setFillGray(0)
                            c.setFont("Helvetica-Bold", 9)
                            c.drawCentredString(cx, level-3, str(pos_info["fret"]))
                        elif key in positions:
                            number, fret = positions[key]
                            left_edge = cx - (16 + pdfmetrics.stringWidth(fret, "Helvetica", 8))/2
                            c.setFont("Helvetica", 8)
                            c.setLineWidth(.65)
                            c.circle(left_edge+6, y+75, 6.3)
                            c.drawCentredString(left_edge+6, y+72, number)
                            c.drawString(left_edge+16, y+72, fret)
                        voice = event["voiceId"]
                        if key in stops:
                            anchor = anchors.get(stops[key], left+22)
                            _tie(c, anchor+4, cx-4, y+pos*3.5, pos, direction)
                        if key in starts:
                            anchors[key] = cx
                            if last[voice] == attack["id"]:
                                _tie(c, cx+4, right-1, y+pos*3.5, pos, direction)
                        if key in below:
                            text, line, _ = below[key]
                            c.setFont(font, 10)
                            baseline = (54 if direction == 1 else 67+extra_upper) if duo else 35
                            c.drawCentredString(cx, y-baseline-13*line, text)
                    for d in range(event["value"]["dots"]):
                        c.circle(cx+8+d*4, y+(pos if pos % 2 else pos+1)*3.5, 1.15, stroke=0, fill=1)
                if attack["id"] in beams:
                    _draw_kit_beam(c, cx, y, chord or [attack], beams[attack["id"]], beam_starts)
                elif chord:
                    levels = [_level(e) for e in chord]
                    _stem(c, cx, y, min(levels), max(levels), value, direction)
            x = end
            c.setLineWidth(.8)
            if i == len(bars)-1:
                c.line(x-4, y, x-4, y+28)
                c.setLineWidth(2.5)
            c.line(x, y, x, y+28)
            if strings:
                c.line(x, tab_y, x, tab_y-11*(len(strings)-1))
    c.save()
    payload = output.getvalue()
    # The pinned writer emits classic cross-references and uncompressed page dictionaries.
    trailer = re.search(rb"startxref\s+([0-9]{1,10})\s+%%EOF\s*\Z", payload)
    _require(payload.startswith(b"%PDF-") and trailer is not None
             and payload.startswith(b"xref", int(trailer[1]))
             and len(re.findall(rb"/Type\s*/Page\b", payload)) == pages,
             "Incomplete PDF or unexpected page count.")
    return payload, dict(reportVersion=1, operation="export-pdf", pages=pages, measures=len(bars),
                         structureChecked=True,
                         **(dict(displacedHeads=len(displaced)) if displaced else {}),
                         **(dict(beamGroups=sum(s["beamLevel"] == 1 for s in score["spans"]),
                                 beamHooks=sum("beamHook" in s for s in score["spans"]),
                                 beamedChords=sum(key in companions for key in beams)) if beams else {}),
                         **(dict(sixteenthEvents=sum(e["value"]["type"] == "16th" for e in score["events"]))
                            if kit and any(e["value"]["type"] == "16th" for e in score["events"]) else {}),
                         **(dict(percussionInstruments=len(kit),
                                 crossHeads=sum(e.get("notehead") == "x" for e in score["events"])) if kit else {}),
                         **(dict(voices=2, onsetColumns=sum(counts)) if duo else {}),
                         **(dict(lyricEvents=len(words)) if duo and words else {}),
                         **(dict(voiceTies=len(starts)) if duo and starts else {}),
                         **(dict(chordTieStarts=chord_ties) if chord_ties else {}),
                         **(dict(chordFingerings=chord_fingers) if chord_fingers else {}),
                         **(dict(chordLyrics=chord_words) if chord_words else {}),
                         **(dict(chordCount=len(groups)) if groups else {}),
                         **(dict(fingeringEvents=len(fingers), stringFretEvents=len(positions)) if marks else {}),
                         notationRebuilt=rebuilt, sourceSha256=sha256(data).hexdigest(),
                         outputSha256=sha256(payload).hexdigest())
