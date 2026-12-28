"""Rebuild a bounded standalone Core score and check its MusicXML projection."""

from copy import deepcopy
from decimal import Decimal
from hashlib import sha256
import json
import re
from xml.etree import ElementTree as ET

from . import SdkError, _musicxml_drums as drums
from ._musicxml import MusicXmlTempoError, read_metronome, read_xml
from ._musicxml_keys import bind_keys, read_keys, read_interval, report_intervals
from ._notation_melody import _build, _review, _stage_spelling
from ._musicxml_symbols import detach_symbols, restore_symbols
from ._musicxml_tempos import detach_steps, restore_steps
from ._musicxml_export import _export_musicxml, _export_part, _spell_pickup
from ._musicxml_lyrics import read_lines, vocal_data
from ._musicxml_parts import _MAX_PARTS, _check, _join_scores
from ._notation_melody import (_DOTTED, _LIMIT, _VALUES, stage_notation_beams,
                               stage_notation_melody, stage_notation_rests, stage_piano_score)
from ._note_staging import CoreNotePlacement


def _require(condition, message):
    if not condition:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", message)


def _number(value):
    _require(value and re.fullmatch(r"[0-9]{1,9}", value), "Expected a bounded unsigned integer.")
    return int(value)


def _signature(element, depth=0):
    _require(depth <= 12 and not (element.tail or "").strip(), "Unexpected XML nesting or mixed content.")
    text = element.text or ""
    if element.tag not in ("work-title", "part-name", "text"):
        text = text.strip()
    return (element.tag, element.attrib, text, [_signature(child, depth + 1) for child in element])


def _complete_pickup(part, added, part_number):
    """Complete only an explicitly numbered, single-voice implicit opening."""
    bar = part[0]
    if (bar.get("implicit") != "yes" or bar.find("backup") is not None or len(part) < 2
            or not all(m.find("backup") is not None for m in part[1:])):
        return
    notes = bar.findall("note")
    voices = {note.findtext("voice") for note in notes}
    _require(voices in ({"1"}, {"2"}) and bar.find("forward") is None,
             "Expected a single numbered pickup voice without forward jumps.")
    missing = "2" if voices == {"1"} else "1"
    ticks = sum(int(note.findtext("duration")) for note in notes if note.find("chord") is None)
    _require(0 < ticks <= 2880, "Invalid pickup duration.")
    silent = ET.Element("note")
    ET.SubElement(silent, "rest", measure="yes")
    ET.SubElement(silent, "duration").text = str(ticks)
    ET.SubElement(silent, "voice").text = missing
    if bar.findtext("attributes/staves") == "2":
        ET.SubElement(silent, "staff").text = missing
    backup = ET.Element("backup")
    ET.SubElement(backup, "duration").text = str(ticks)
    if missing == "2":
        bar.extend([backup, silent])
    else:
        pos = list(bar).index(notes[0])
        bar[pos:pos] = [silent, backup]
    if added is not None:
        added.append({"partNumber": part_number, "voice": int(missing), "durationTicks": ticks})


def _opening_mark(direction, part_number, conversions):
    """Normalize a plain printed beat without rounding or overriding playback."""
    mark = direction.find("direction-type/metronome")
    if mark is None or (mark.findtext("beat-unit") == "quarter" and mark.find("beat-unit-dot") is None):
        return
    try:
        printed, bpm = read_metronome(mark)
    except MusicXmlTempoError as exc:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", str(exc)) from None
    _require(printed["dots"] <= 1 and printed["beatType"] in ("whole", "half", "quarter", "eighth")
             and not mark.attrib and not (mark.text or "").strip()
             and all(not child.attrib and not len(child) and not (child.tail or "").strip() for child in mark)
             and not (mark.findtext("beat-unit-dot") or "").strip(),
             "Expected a plain opening beat unit with at most one dot.")
    scaled = bpm * 1000000
    _require(scaled.denominator == 1 and 0 < bpm <= 1000,
             "The printed beat cannot be represented as an exact quarter-note tempo.")
    whole, fraction = divmod(scaled.numerator, 1000000)
    token = f"{whole}.{fraction:06d}".rstrip("0").rstrip(".")
    sound = direction.find("sound")
    if sound is not None:
        explicit = sound.get("tempo", "")
        _require(re.fullmatch(r"(?:0|[1-9][0-9]{0,3})(?:\.[0-9]{1,6})?", explicit)
                 and Decimal(explicit) == Decimal(token), "Printed and playback tempos disagree.")
        token = explicit
    mark.find("beat-unit").text = "quarter"
    dot = mark.find("beat-unit-dot")
    if dot is not None:
        mark.remove(dot)
    mark.find("per-minute").text = token
    if conversions is not None:
        conversions.setdefault("normalizedTempoMarks", []).append(
            dict(part=part_number, quarterBpm=token, **printed))


def _normalize(root, added=None, part_number=1, conversions=None):
    # Convert divisions exactly. Compare the rest of the XML tree after re-export,
    # including rests, stems, tie endpoints, staff assignments and tuplet markings.
    part = root.find("part")
    definition = root.find("part-list/score-part")
    _require(part is not None and definition is not None and part.get("id")
             and part.get("id") == definition.get("id") and 1 <= len(part) <= 64,
             "Expected one named part with 1–64 measures.")
    definition.set("id", "P1")
    part.set("id", "P1")
    if root.find("work") is None:
        work = ET.Element("work")
        ET.SubElement(work, "work-title").text = definition.findtext("part-name")
        root.insert(0, work)
    opening = part[0]
    explicit_voices = all(note.find("voice") is not None for note in opening.findall("note"))
    attributes = opening.find("attributes")
    _require(attributes is not None, "Expected opening attributes.")
    if attributes.find("clef") is None and attributes.find("staves") is None:
        clef = ET.Element("clef")
        trans = attributes.find("transpose")
        attributes.insert(list(attributes).index(trans) if trans is not None else len(attributes), clef)
        ET.SubElement(clef, "sign").text = "G"
        ET.SubElement(clef, "line").text = "2"
    # A bare playback tempo and a printed quarter mark are both unambiguous.
    # Keep any extra attributes or children visible to the final comparison.
    sound = opening.find("sound")
    if sound is not None:
        position = list(opening).index(sound)
        opening.remove(sound)
        direction = ET.Element("direction")
        mark = ET.SubElement(ET.SubElement(direction, "direction-type"), "metronome")
        ET.SubElement(mark, "beat-unit").text = "quarter"
        ET.SubElement(mark, "per-minute").text = sound.get("tempo")
        direction.append(sound)
        opening.insert(position, direction)
    direction = opening.find("direction")
    if direction is not None:
        _opening_mark(direction, part_number, conversions)
    if direction is not None and direction.find("sound") is None:
        mark = direction.find("direction-type/metronome")
        _require(mark is not None and mark.findtext("beat-unit") == "quarter"
                 and mark.find("beat-unit-dot") is None, "Expected an undotted opening quarter mark.")
        ET.SubElement(direction, "sound", tempo=mark.findtext("per-minute", ""))
    divisions = attributes.find("divisions")
    scale = _number(divisions.text if divisions is not None else None)
    _require(scale > 0, "Missing positive opening divisions.")
    divisions.text = "480"
    for index, bar in enumerate(part):
        _require(bar.tag == "measure", "Expected measures.")
        if index and bar.findall("attributes/divisions"):
            attrs = bar[0]
            _require(attrs.tag == "attributes" and len(attrs) and attrs[0].tag == "divisions"
                     and len(bar.findall("attributes/divisions")) == 1,
                     "Change divisions only at a measure boundary.")
            node = attrs[0]
            _require(not node.attrib and not len(node) and not (node.tail or "").strip()
                     and not attrs.attrib and not (attrs.text or "").strip() and not (attrs.tail or "").strip(),
                     "Unsupported content in a divisions change.")
            scale = _number(node.text)
            _require(0 < scale <= 1000000, "Expected positive divisions up to 1000000.")
            if conversions is not None:
                conversions.setdefault("normalizedDivisions", []).append(
                    dict(part=part_number, measure=index+1, divisions=scale))
            attrs.remove(node)
            if not len(attrs):
                bar.remove(attrs)
        if index and bar.find("attributes/key") is not None:
            # A restated clef at a key change carries no new staff mapping.
            attrs = bar.find("attributes")
            clefs = attrs.findall("clef")
            if clefs:
                _require(list(attrs)[-len(clefs):] == clefs
                         and [_signature(c) for c in clefs] == [_signature(c) for c in attributes.findall("clef")],
                         "Changing the clef at a key change is unsupported.")
                for clef in clefs:
                    attrs.remove(clef)
                if conversions is not None:
                    conversions.setdefault("restatedClefs", []).append(dict(part=part_number, measure=index+1))
        for item in bar:
            if item.tag not in ("note", "backup"):
                continue
            duration = item.find("duration")
            value, remainder = divmod(_number(item.findtext("duration")) * 480, scale)
            _require(not remainder and 0 < value <= 2880, "Duration is outside the 480 PPQ measure grid.")
            duration.text = str(value)
            for lyric in item.findall("lyric"):
                if "number" not in lyric.attrib:
                    lyric.set("number", "1")
            if item.tag == "note" and item.find("voice") is None:
                index = list(item).index(duration) + 1 + len(item.findall("tie")) + len(item.findall("instrument"))
                voice = ET.Element("voice")
                voice.text = "1"
                item.insert(index, voice)
    if explicit_voices:
        _complete_pickup(part, added, part_number)
    return part, definition.findtext("part-name")


def _read_notes(part, piano, lines, rests, names, displacement, technical):
    segments = {}
    voices = [[], []]
    pending = {}
    cross = []
    groups = []
    meters = []
    pickup = start = 0
    dual = dotted = False
    for index, bar in enumerate(part):
        meter = bar.find("attributes/time")
        if meter is not None:
            beats = (meter.findtext("beats") or "").split("+")
            _require(len(beats) <= 6, "Too many beat groups.")
            beats = [_number(b) for b in beats]
            unit = _number(meter.findtext("beat-type"))
            signature = (index, sum(beats), unit)
            meters.append((*signature, beats) if len(beats) > 1 else signature)
        _require(meters, "An opening time signature is required.")
        cursor = start
        previous = None
        hand = 0
        first_end = None
        for item in bar:
            if item.tag == "backup":
                _require(hand == 0 and int(item.findtext("duration")) == cursor - start,
                         "Only a full-measure backup between two voices is supported.")
                first_end = cursor
                dual = True
                cursor, previous, hand = start, None, 1
            if item.tag != "note":
                continue
            _require(item.findtext("voice") == str(hand + 1), "Expected voices 1 and optionally 2.")
            chord = item.find("chord") is not None
            _require(not chord or previous is not None, "Chord has no preceding note.")
            onset = previous if chord else cursor
            end = onset + int(item.findtext("duration"))
            _require(not chord or end == cursor, "Chord members must have equal gates.")
            cursor = end
            previous = onset if item.find("pitch") is not None else None
            modification = item.find("time-modification")
            if modification is not None and item.find("notations/tuplet[@type='start']") is not None:
                groups.append(("lower" if hand else "melody", onset, _number(modification.findtext("actual-notes"))))
            # A dotted pickup rest spells elapsed time and says nothing about
            # whether the writer used dotted rhythm for the following pitches.
            pickup_rest = not index and bar.get("implicit") == "yes" and item.find("rest[@measure='no']") is not None
            if not pickup_rest and (item.find("dot") is not None or item.findtext("type") == "16th" and modification is None):
                dotted = True
            if previous is None:
                rest = item.find("rest")
                if rest is not None and rest.get("measure") is None and modification is None:
                    rests.append(("lower" if hand else "melody", index, onset - start, end - onset))
                continue
            step = item.findtext("pitch/step")
            _require(step in tuple("CDEFGAB"), "Invalid pitch step.")
            alter = item.findtext("pitch/alter", "0")
            _require(alter in ("-2", "-1", "0", "1", "2"), "Expected an integral pitch alteration within two semitones.")
            pitch = ((_number(item.findtext("pitch/octave")) + 1) * 12
                     + "C D EF G A B".index(step) + int(alter) + displacement)
            _require(0 <= pitch <= 127, "Sounding pitch falls outside MIDI range.")
            key = hand, pitch
            if item.find("tie[@type='stop']") is not None:
                old = pending.pop(key, None)
                _require(old is not None and old[2] == onset, "Tie does not continue a matching note.")
                old[2] = end
                row = old
            else:
                _require(len(voices[hand]) < 512 and key not in pending, "Too many notes or unclosed tie.")
                name = f"xml{hand + 1}.{len(voices[hand])}"
                row = [name, onset, end, pitch]
                voices[hand].append(row)
                names.append((name, step))
                read_lines(item, name, lines)
                if piano and item.findtext("staff") != str(hand + 1):
                    cross.append(name)
            segment = segments.get(row[0], 0)
            segments[row[0]] = segment + 1
            tech = item.find("notations/technical")
            if tech is not None:
                value = {}
                fingers = [element.text for element in tech.findall("fingering")]
                if fingers:
                    value["fingerings"] = fingers
                for tag, field in (("string", "stringNumber"), ("fret", "fret")):
                    if tech.find(tag) is not None:
                        text = tech.findtext(tag)
                        _require(re.fullmatch(r"[0-9]{1,3}", text), "Invalid string or fret.")
                        value[field] = int(text)
                technical[f"event:{row[0]}:{segment}"] = value
            if item.find("tie[@type='start']") is not None:
                pending[key] = row
        if not index and bar.get("implicit") == "yes":
            _require(first_end is None or cursor == first_end, "Pickup voices have different durations.")
            pickup = cursor - start
        start = cursor
    _require(not pending, "Unclosed tie.")
    upper, lower = [[CoreNotePlacement(*row) for row in voice] for voice in voices]
    options = dict(dotted=dotted, tuplets=groups, meters=meters, pickup_ticks=pickup)
    if piano:
        result = stage_piano_score(len(part), upper, lower, cross, **options)
    else:
        result = stage_notation_melody(len(part), upper, lower_voice=lower if dual else None, allow_chords=True, **options)
    if pickup:
        _spell_pickup(part[0], pickup, meters[0][1:])
    return result


def _split_member(note, lengths, types):
    """Check each member's own spelling before replacing its duration and dots."""
    remaining = sum(lengths)
    _require(int(note.findtext("duration")) == remaining, "Chord members must have equal gates.")
    dots = note.findall("dot")
    _require(types.get(remaining) == (note.findtext("type"), len(dots)),
             "Written value does not match the unsplit duration.")
    # Dots are the only source elements removed during subdivision.
    # Do not discard positioning, mixed content or unexpected children.
    start = list(note).index(note.find("type")) + 1
    _require(note[start:start + len(dots)] == dots and all(
        not dot.attrib and not len(dot) and not (dot.text or "").strip() for dot in dots
    ), "Expected plain dots immediately after the written type.")
    pieces = []
    for index, length in enumerate(lengths):
        first = index == 0
        remaining -= length
        piece = deepcopy(note)
        piece.find("duration").text = str(length)
        value, dot_count = types[length]
        piece.find("type").text = value
        piece[start:start + len(dots)] = [ET.Element("dot") for _ in range(dot_count)]
        if not first:
            for lyric in piece.findall("lyric"):
                piece.remove(lyric)
        kinds = ([] if first else ["stop"]) + (["start"] if remaining else [])
        marking = ET.Element("notations")
        for offset, kind in enumerate(kinds, list(piece).index(piece.find("duration")) + 1):
            piece.insert(offset, ET.Element("tie", type=kind))
            ET.SubElement(marking, "tied", type=kind)
        # An unsplit note's playing indication belongs to its attack only.
        original = piece.find("notations")
        if original is not None and first:
            # Preserve the wrapper, including its position and text, for strict replay.
            original[:0] = list(marking)
        else:
            if original is not None:
                piece.remove(original)
            piece.insert(len(piece) - len(piece.findall("lyric")), marking)
        pieces.append(piece)
    return pieces


def _expand_ties(part, replay):
    """Compare simultaneous attacks in segment order, preserving each source pitch."""
    types = {ticks: (name, 0) for ticks, name in _VALUES}
    types.update({ticks: (name, dots) for ticks, (name, dots, _) in _DOTTED.items()})
    count = 0
    for bar, written in zip(part, replay):
        expanded = []
        index = 0
        while index < len(bar):
            start = index
            index += 1
            while index < len(bar) and bar[index].tag == "note" and bar[index].find("chord") is not None:
                index += 1
            group = bar[start:index]
            pos = len(expanded)
            if (pos >= len(written) or written[pos].find("tie[@type='start']") is None
                    or any(note.tag != "note" or note.find("pitch") is None
                           or any(note.find(tag) is not None for tag in ("tie", "time-modification"))
                           or any(n.attrib or len(n) != 1 or n[0].tag != "technical"
                                  for n in note.findall("notations"))
                           for note in group)):
                expanded.extend(group)
                continue
            # Only the segment lengths come from re-export. The final XML check
            # still compares every member, chord marker, staff, stem and lyric.
            remaining = int(group[0].findtext("duration"))
            lengths = []
            while remaining:
                _require(pos + len(group) <= len(written), "Tie would cross a bar.")
                target = written[pos]
                length = _number(target.findtext("duration"))
                _require(target.tag == "note" and length in types and length <= remaining,
                         "Invalid tie subdivision.")
                lengths.append(length)
                remaining -= length
                pos += len(group)
            _require(len(lengths) > 1, "Expected a within-bar subdivision.")
            members = [_split_member(note, lengths, types) for note in group]
            for segment in zip(*members, strict=True):
                expanded.extend(segment)
            count += len(group)
        bar[:] = expanded
    return count


def _rest_ticks(quarter):
    ticks, remainder = divmod(quarter["numerator"] * 480, quarter["denominator"])
    _require(not remainder, "Rest is outside the 480 PPQ grid.")
    return ticks


def _restore_beams(part, score, *, percussion=False):
    """Infer primary breaks from MusicXML, then require exact beam replay at both levels."""
    beamed = part.find(".//beam") is not None
    # Review the ordinary pitched rhythm first, including any explicit rest
    # boundaries. Only the private kit projection can replace automatic ties.
    split = percussion and any(s["kind"] == "tie" for s in score["notation"]["spans"])
    if not beamed and not split:
        return score
    source = json.dumps(score, separators=(",", ":")).encode()
    if split:
        count, prior, cross, dotted, groups, plan, _, meters, pickup, ending, repeats, jump, directions = _review(
            source, False, False, True)

        def regroup(cuts):
            return json.loads(_build(count, prior[0], True, None, cross, dotted, groups, plan, cuts,
                                     meters, pickup, ending, repeats, jump, directions, percussion=True))
    else:
        def regroup(cuts):
            return json.loads(stage_notation_beams(source, sorted(cuts)).copy_bytes())

    if not beamed:
        return regroup(None)
    automatic = regroup(set())["notation"]
    # Position by measure and voice, not XML IDs. Ignore following chord members.
    incoming = set()
    for bar, measure in zip(part, automatic["measures"], strict=True):
        tick = 0
        for item in bar:
            if item.tag == "backup":
                tick = 0
            elif item.tag == "note" and item.find("chord") is None:
                if item.findtext("beam[@number='1']") in ("continue", "end"):
                    incoming.add((measure["id"], item.findtext("voice"), tick))
                tick += int(item.findtext("duration"))
    events = {e["id"]: e for e in automatic["events"]}
    cuts = []
    for span in automatic["spans"]:
        if span["kind"] != "beam" or span["beamLevel"] != 1:
            continue
        previous = None
        for index, key in enumerate(span["eventIds"]):
            event = events[key]
            chord = event.get("chordGroup")
            if index and (chord is None or chord != previous):
                position = (event["measureId"], "1" if event["voiceId"] == "voice" else "2",
                            _rest_ticks(event["offsetQuarter"]))
                if position not in incoming:
                    cuts.append(key)
            previous = chord
    return regroup(set(cuts))


def _complete_stems(part, replay):
    """Use the replay's default only where the source leaves direction open."""
    count = 0
    for note, expected in zip(part.findall("measure/note"), replay.findall("measure/note")):
        stem = expected.find("stem")
        if stem is None or note.find("pitch") is None or note.find("stem") is not None:
            continue
        # The final tree comparison still checks every supplied element and attribute.
        note.insert(list(expected).index(stem), deepcopy(stem))
        count += 1
    return count


def _import_part(root, data, normalized=False, added=None, conversions=None):
    if normalized:
        part, name = root.find("part"), root.findtext("part-list/score-part/part-name")
    else:
        part, name = _normalize(root, added, conversions=conversions)
    _signature(root)  # Reject mixed content before any spelling changes.
    piano = part.findtext("measure/attributes/staves") == "2"
    sound = part.find("measure/direction/sound")
    bpm = sound.get("tempo", "") if sound is not None else ""
    _require(re.fullmatch(r"(?:0|[1-9][0-9]{0,3})(?:\.[0-9]{1,6})?", bpm) and 0 < Decimal(bpm) <= 1000,
             "Expected an opening playback tempo in (0, 1000] with up to six decimal places.")
    lines = []
    rests = []
    names = []
    keys = read_keys(part)
    interval = read_interval(part)
    displacement = interval[1] + 12 * interval[2] if interval else 0
    technical = {}
    rhythm, drum_data = drums.read(root, part)
    staged = _read_notes(rhythm, piano, lines, rests, names, displacement, technical).copy_bytes()
    score = json.loads(staged)
    if rests:
        # Preserve the existing Core bytes when the automatic rests already match.
        # Explicit groups change only the spelling of silent gaps in one voice.
        automatic = {(event["voiceId"], event["measureId"], _rest_ticks(event["offsetQuarter"]),
                      _rest_ticks(event["durationQuarter"]))
                     for event in score["notation"]["events"]
                     if event["kind"] == "rest" and not event.get("fullMeasureRest")}
        custom = [(track, bar, offset, length) for track, bar, offset, length in rests
                  if ("voice" if track == "melody" else "lower-voice", f"bar:{bar}", offset, length)
                  not in automatic]
        if custom:
            score = json.loads(stage_notation_rests(staged, custom).copy_bytes())
    score = _restore_beams(part, score, percussion=bool(drum_data))
    if keys or interval:
        source = json.dumps(score, separators=(",", ":")).encode()
        signatures = [(bar, value[0]) for bar, value in keys.items()]
        try:
            score = json.loads(_stage_spelling(source, signatures, names, interval).copy_bytes())
        except SdkError as error:
            if error.diagnostic.code != "SDK.INVALID_ARGUMENT":
                raise
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Cannot represent the written or sounding pitch.") from None
        bind_keys(score, keys)
    for event in score["notation"]["events"]:
        if event["id"] in technical:
            event["technical"] = technical.pop(event["id"])
    _require(not technical, "Unbound technical marking.")
    if lines:
        score["notation"]["lyrics"] = lines
        score["lyrics"] = vocal_data(score, lines)
    if drum_data:
        drums.bind(score, drum_data)
    score["song"]["title"] = root.findtext("work/work-title")
    score["notation"]["parts"][0]["name"] = name
    # Insert the validated decimal token without a binary floating-point round trip.
    result = json.dumps(score, separators=(",", ":")).replace('"bpm":120', '"bpm":' + bpm, 1).encode()
    _require(len(result) <= _LIMIT, "Reconstructed score exceeds 1 MiB.")
    reopened, _ = _export_part(result)
    replay = ET.fromstring(reopened)
    splits = _expand_ties(part, replay.find("part"))
    stems = 0
    if not piano and len(score["tracks"]) == 2:
        stems = _complete_stems(part, replay.find("part"))
    if part.find(".//beam") is not None:
        def beam_rows(tree):
            return [[_signature(beam) for beam in note.findall("beam")] for note in tree.findall(".//note")]
        _require(beam_rows(root) == beam_rows(replay),
                 "MusicXML beam positions, levels or hooks cannot be reproduced. No output written.")
    _require(_signature(root) == _signature(replay),
             "MusicXML contains notation or structure the SDK cannot reproduce. No output written.")
    return result, {"reportVersion": 1, "operation": "import-musicxml", "musicXmlVersion": "4.0",
                    "measures": len(part), "voices": len(score["tracks"]), "staves": 2 if piano else 1,
                    "sourceSha256": sha256(data).hexdigest(), "outputSha256": sha256(result).hexdigest(),
                    "regenerated": ["IDs", "480 PPQ", "SDK clip layout"], "projectionChecked": True,
                    **({"keySignatureCount": len(keys)} if keys else {}),
                    **({"addedStemCount": stems} if stems else {}),
                    **({"percussionInstruments": len(drum_data[0])} if drum_data else {}),
                    "splitNoteCount": splits}


def _documents(root, added=None, conversions=None):
    """Isolate parts without dropping unrecognized project-level XML."""
    _signature(root)
    parts = root.findall("part")
    definitions = root.find("part-list")
    _check(2 <= len(parts) <= _MAX_PARTS and definitions is not None and len(definitions) == len(parts))
    _check(not definitions.attrib and not (definitions.text or "").strip())
    work = root.find("work")
    _check(list(root) == ([work] if work is not None else []) + [definitions, *parts])
    instrument_ids = [item.get("id") for item in definitions.findall("score-part/score-instrument")]
    ids = set(instrument_ids)
    _check(len(ids) == len(instrument_ids))
    for index, (part, definition) in enumerate(zip(parts, definitions)):
        key = part.get("id")
        _check(key and key not in ids and definition.tag == "score-part" and definition.get("id") == key)
        ids.add(key)
        single = ET.Element(root.tag, root.attrib)
        single.text = root.text
        if work is not None:
            single.append(work)
        ET.SubElement(single, "part-list").append(definition)
        single.append(part)
        if index:
            opening = part.find("measure")
            _check(opening is not None)
            if opening.find("direction") is None and opening.find("sound") is None:
                opening.insert(1, deepcopy(tempo))
        _normalize(single, added, index + 1, conversions)
        if not index:
            work = single.find("work")
            tempo = single.find("part/measure/direction")
            _check(tempo is not None)
        yield single


def _import_musicxml(data, *, fallback_bpm=None, chord_reference=None):
    try:
        root = read_xml(bytes(data))
    except MusicXmlTempoError as error:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", str(error)) from None
    intervals = [read_interval(part) for part in root.findall("part")]
    marks = detach_symbols(root, _signature, intervals, chord_reference)
    # Never repair a malformed or conflicting mark. Only an entirely unmarked
    # score may use a host-supplied quarter-note tempo. Keep raw input for hashes.
    assumed = (fallback_bpm is not None and root.find(".//direction") is None
               and root.find(".//sound") is None and root.find(".//metronome") is None)
    if assumed:
        opening = root.find("part/measure")
        _require(opening is not None and len(opening) and opening[0].tag == "attributes",
                 "A host tempo requires opening measure attributes.")
        opening.insert(1, ET.Element("sound", tempo=str(fallback_bpm)))
    conversions = {}
    steps = detach_steps(root, _signature)
    output, report = _import_root(root, data, conversions)
    if marks[0] and any(v and any(v[:2]) for v in intervals):
        if chord_reference not in ("concert", "written"):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Choose the reference for transposed chords.",
                           pointer="/options/chordReference")
        report["chordReference"] = chord_reference
    report_intervals(report, intervals)
    if steps:
        output = restore_steps(output, steps, report)
    if any(marks):
        output = restore_symbols(output, marks, report)
    report.update(conversions)
    if assumed:
        report["assumedOpeningBpm"] = fallback_bpm
    return output, report


def _import_root(root, data, conversions=None):
    added = []
    if len(root.findall("part")) <= 1:
        output, report = _import_part(root, data, added=added, conversions=conversions)
        if added:
            report["addedPickupRests"] = added
        return output, report
    documents = list(_documents(root, added, conversions))
    results = [_import_part(doc, data, normalized=True) for doc in documents]
    origins = {json.loads(raw)["timeline"]["barOrigin"] for raw, _ in results}
    _require(len(origins) == 1, "MusicXML parts have different pickup durations.")
    output = _join_scores([raw for raw, _ in results])
    xml, _ = _export_musicxml(output)
    reopened = list(_documents(ET.fromstring(xml)))
    _require([_signature(doc) for doc in documents] == [_signature(doc) for doc in reopened],
             "The combined score cannot reproduce all normalized MusicXML parts.")
    report = results[0][1].copy()
    drums = sum(info.get("percussionInstruments", 0) for _, info in results)
    if drums:
        report["percussionInstruments"] = drums
    stems = sum(info.get("addedStemCount", 0) for _, info in results)
    if stems:
        report["addedStemCount"] = stems
    if added:
        report["addedPickupRests"] = added
    report.update(parts=len(results), outputSha256=sha256(output).hexdigest(),
                  voices=sum(info["voices"] for _, info in results),
                  splitNoteCount=sum(info["splitNoteCount"] for _, info in results),
                  staves=sum(info["staves"] for _, info in results))
    return output, report
