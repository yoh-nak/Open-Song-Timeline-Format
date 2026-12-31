"""Bind the existing checked notation converters to worker transactions."""
from importlib.metadata import PackageNotFoundError, version
import json
from hashlib import sha256
from ._musicxml import read_xml, MusicXmlTempoError

from ._json import parse_json
from ._musicxml_container import checked_export, export_mxl, import_score
from ._score_pdf import export_pdf

CORE = "ostf@6.0.0"
XML, MXL, PDF = "musicxml@4.0", "mxl@4.0", "score-pdf@1"
PAIRS = ((XML, CORE), (MXL, CORE), (CORE, XML), (CORE, MXL), (CORE, PDF))


def pdf_version():
    try:
        return version("reportlab")
    except PackageNotFoundError:
        return None


def _options(dst):
    if dst == PDF:
        return ["adoptedPart"]
    return ["fallbackBpm", "chordReference"] if dst == CORE else ["chordReference", "adoptedPart"]


def routes():
    return [dict(source=src, target=dst, options=_options(dst), profile="notation-v1",
                 maxParts=1 if dst == PDF else 8,
                 **(dict(codec="reportlab", codecVersion=pdf_version(),
                         codecInstalled=pdf_version() in ("4.4.9", "4.4.10")) if dst == PDF else {}))
            for src, dst in PAIRS]


def _written_sources(data, score, require):
    """Share the checked multipart projection with the export path."""
    from ._musicxml_parts import _split_scores
    from ._musicxml_tempos import split_steps

    bindings = _plain_score(score, require)
    if bindings:
        data = json.dumps(score, separators=(",", ":")).encode()
    base, steps, marks = split_steps(data)
    return _split_scores(base), bindings, steps or any(marks)


def _written_tracks(data, prefix, require, path):
    """Check the one/two-voice authoring profile, not arbitrary track membership."""
    local = json.loads(data)
    voices = [v["id"] for v in local["notation"]["voices"]]
    ids = [t["id"] for t in local["tracks"]]
    # _notation_melody creates these pairs, including piano and the drum proxy.
    require((voices, ids) in ((["voice"], ["melody"]),
                              (["voice", "lower-voice"], ["melody", "lower"])),
            "unsupported", "PART_TRACKS", path)
    return [prefix + key for key in ids]


def _part_catalog(data, require):
    from ._core_references import _inspect_notation

    checked = parse_json(data)
    score = json.loads(data)
    require(score["format"] == "OSTF" and score["version"] == "6.0.0", "invalid", "BINDING", "/version")
    require(isinstance(score.get("notation"), dict), "unsupported", "WRITTEN_PART_REQUIRED", "/notation")
    parts = score["notation"]["parts"]
    require(isinstance(parts, list) and 1 <= len(parts) <= 8, "unsupported", "PART_COUNT", "/notation/parts")
    _inspect_notation(checked)
    sources = [data] if len(parts) == 1 else _written_sources(data, score, require)[0]
    result, seen, bound = [], set(), set()
    for index, (part, source) in enumerate(zip(parts, sources, strict=True)):
        path = f"/notation/parts/{index}"
        key = part["id"]
        require(isinstance(key, str) and key.strip() and len(key) <= 256 and key not in seen,
                "invalid", "PART_SELECTION", path + "/id")
        seen.add(key)
        prefix = "" if len(parts) == 1 else f"p{index + 1}:"
        ids = _written_tracks(source, prefix, require, path)
        require(len(set(ids)) == len(ids) and bound.isdisjoint(ids), "invalid", "PART_TRACKS", path)
        bound.update(ids)
        result.append(dict(partId=key, trackIds=ids))
    return result


def _adopted(data, score, choice, require, original):
    """Select only a host-confirmed written part. Never infer a staff from performance notes."""
    path = "/options/adoptedPart"
    require(isinstance(choice, dict) and set(choice) - {"tablature"} in (
                {"scoreSha256", "revision", "partId", "trackIds"},
                {"scoreSha256", "revision", "partId", "trackId"}),
            "invalid", "ADOPTED_PART", path)
    digest = choice["scoreSha256"]
    require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
            "invalid", "SCORE_DIGEST", path+"/scoreSha256")
    require(digest == sha256(original).hexdigest(), "stale", "SCORE_CHANGED", path+"/scoreSha256")
    for key in ("revision", "partId"):
        value = choice[key]
        require(isinstance(value, str) and value.strip() and len(value) <= 256, "invalid", "ADOPTED_PART", path+"/"+key)
    if "trackId" in choice:
        require(isinstance(choice["trackId"], str) and choice["trackId"].strip(),
                "invalid", "PART_TRACKS", path+"/trackId")
    else:
        ids = choice["trackIds"]
        require(isinstance(ids, list) and ids and all(isinstance(i, str) and i for i in ids)
                and len(ids) == len(set(ids)), "invalid", "PART_TRACKS", path+"/trackIds")
    require(isinstance(score.get("notation"), dict), "unsupported", "WRITTEN_PART_REQUIRED", "/notation")
    parts = score["notation"]["parts"]
    matches = [i for i, part in enumerate(parts) if part["id"] == choice["partId"]]
    require(len(matches) == 1, "unsupported", "PART_SELECTION", path+"/partId")
    index = matches[0]
    if len(parts) == 1:
        selected, prefix = data, ""
    else:
        # Only the checked multipart profile defines these prefixes. Display
        # names and track ordinals alone are not a binding.
        sources, bindings, restore_timeline = _written_sources(data, score, require)
        selected = sources[index]
        prefix = f"p{index+1}:"
        if restore_timeline:
            local = json.loads(selected)
            local["timeline"] = score["timeline"]
            local["harmony"] = score["harmony"]
            selected = json.dumps(local, separators=(",", ":")).encode()
        if bindings and bindings[index]:
            local = json.loads(selected)
            _attach(local, [bindings[index]], require)
            selected = json.dumps(local, separators=(",", ":")).encode()
    if "trackId" in choice:
        expected = _written_tracks(selected, prefix, require, path+"/trackId")
        require(choice["trackId"] in expected, "unsupported", "PART_TRACKS", path+"/trackId")
    else:
        expected = _written_tracks(selected, prefix, require, path+"/trackIds")
        require(sorted(ids) == sorted(expected), "unsupported", "PART_TRACKS", path+"/trackIds")
    return selected, len(parts)-1, expected


def _pitched_binding(key, name, channel, require):
    import re
    require(isinstance(key, str) and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.-]{0,63}", key)
            and key != "P1" and isinstance(name, str) and name.strip() and len(name) <= 256
            and all(ord(c) >= 32 and ord(c) not in (65534, 65535) for c in name),
            "unsupported", "PITCHED_INSTRUMENT", "/notation/instruments")
    require(type(channel) is int and 1 <= channel <= 16,
            "invalid", "MIDI_CHANNEL", "/tracks/0/midi/channel")
    return dict(id=key, name=name, channel=channel)


def _take_instrument(root, require):
    """Keep unassigned parts in place. Never associate instruments by display name."""
    definitions = root.findall("part-list/score-part")
    if not any(
            d.find("midi-instrument") is not None for d in definitions):
        return None
    path = "/score-partwise/part-list/score-part"
    require(1 <= len(definitions) == len(root.findall("part")) <= 8,
            "unsupported", "PITCHED_INSTRUMENT", path)
    used = {p.get("id") for p in definitions} | {f"P{i+1}" for i in range(len(definitions))}
    result = []
    for i, (part, body) in enumerate(zip(definitions, root.findall("part")), 1):
        if body.find(".//unpitched") is not None:
            for instrument in part.findall("score-instrument"):
                key = instrument.get("id")
                require(key and key not in used, "unsupported", "PITCHED_INSTRUMENT", f"{path}[{i}]")
                used.add(key)
            result.append(None)
            continue
        if part.find("midi-instrument") is None:
            result.append(None)
            continue
        item = _take_definition(part, require, f"{path}[{i}]")
        require(item["id"] not in used, "invalid", "PITCHED_INSTRUMENT", f"{path}[{i}]")
        used.add(item["id"])
        result.append(item)
    return result if any(result) else None


def _take_definition(part, require, path):
    require([child.tag for child in part] == ["part-name", "score-instrument", "midi-instrument"],
            "unsupported", "PITCHED_INSTRUMENT", path)
    _, instrument, midi = part
    key = instrument.get("id")
    for node, field in ((instrument, "instrument-name"), (midi, "midi-channel")):
        require(node.attrib == {"id": key} and len(node) == 1 and node[0].tag == field
                and not node[0].attrib and not len(node[0]) and not (node.text or "").strip()
                and not (node.tail or "").strip() and not (node[0].tail or "").strip(),
                "unsupported", "PITCHED_INSTRUMENT", path+"/"+node.tag)
    text = midi[0].text or ""
    require(text in {str(i) for i in range(1, 17)}, "invalid", "MIDI_CHANNEL",
            path+"/midi-instrument/midi-channel")
    require(key != part.get("id"), "invalid", "PITCHED_INSTRUMENT", path)
    result = _pitched_binding(key, instrument[0].text, int(text), require)
    part.remove(instrument)
    part.remove(midi)
    return result


def _lanes(score, index):
    prefix = f"p{index+1}:" if len(score["notation"]["parts"]) > 1 else ""
    return [(i, t) for i, t in enumerate(score["tracks"]) if t["id"].startswith(prefix)]


def _attach(score, bindings, require):
    notation = score["notation"]
    require(len(bindings) == len(notation["parts"]), "failed", "READBACK", "/notation/parts")
    percussion = {item["id"]: item for item in notation.get("instruments", [])}
    notation["instruments"] = []
    for index, binding in enumerate(bindings):
        if not binding:
            notation["instruments"].extend(percussion[key] for key in notation["parts"][index].get("instrumentIds", []))
        else:
            notation["instruments"].append(dict(id=binding["id"], name=binding["name"]))
            notation["parts"][index]["instrumentIds"] = [binding["id"]]
            for _, track in _lanes(score, index):
                track["midi"] = dict(mode="singleChannel", channel=binding["channel"])


def _plain_score(score, require):
    notation = score.get("notation", {})
    if "instruments" not in notation or all(t.get("trackType") == "drum" for t in score["tracks"]):
        return None
    items = notation["instruments"]
    parts = notation["parts"]
    path = "/notation/instruments"
    require(isinstance(items, list) and 1 <= len(parts) <= 8 and 1 <= len(items) <= 128*len(parts),
            "unsupported", "PITCHED_INSTRUMENT", path)
    require(len(score["tracks"]) <= 2*len(parts), "unsupported", "ROUTING", "/tracks")
    used = {f"P{i+1}" for i in range(len(parts))}
    bindings = []
    percussion = []
    pos = 0
    for index, part in enumerate(parts):
        lanes = _lanes(score, index)
        if len(lanes) == 1 and lanes[0][1].get("trackType") == "drum":
            ids = part.get("instrumentIds")
            require(isinstance(ids, list) and 1 <= len(ids) <= 128, "unsupported", "PITCHED_INSTRUMENT", path)
            for key in ids:
                require(isinstance(key, str) and key not in used and pos < len(items) and items[pos]["id"] == key,
                        "unsupported", "PITCHED_INSTRUMENT", path)
                percussion.append(items[pos])
                used.add(key)
                pos += 1
            bindings.append(None)
            continue
        if "instrumentIds" not in part:
            require(all("midi" not in t for _, t in lanes), "unsupported", "ROUTING", f"/notation/parts/{index}")
            bindings.append(None)
            continue
        require(pos < len(items) and lanes, "unsupported", "PITCHED_INSTRUMENT", path)
        item = items[pos]
        pos += 1
        require(isinstance(item, dict) and set(item) == {"id", "name"}
                and part["instrumentIds"] == [item["id"]] and isinstance(item["id"], str)
                and item["id"] not in used, "unsupported", "PITCHED_INSTRUMENT", path)
        used.add(item["id"])
        routing = lanes[0][1].get("midi")
        for i, track in lanes:
            require(track.get("trackType") == "melodic" and isinstance(routing, dict)
                    and set(routing) == {"mode", "channel"} and routing["mode"] == "singleChannel"
                    and track.get("midi") == routing and type(track["midi"]["channel"]) is int,
                    "unsupported", "ROUTING", f"/tracks/{i}/midi")
            del track["midi"]
        bindings.append(_pitched_binding(item["id"], item["name"], routing["channel"], require))
        del part["instrumentIds"]
    require(pos == len(items), "unsupported", "PITCHED_INSTRUMENT", path)
    if percussion:
        notation["instruments"] = percussion
    else:
        del notation["instruments"]
    return bindings if any(bindings) else None


def _instrument_xml(xml, binding, require):
    from xml.etree import ElementTree as ET
    tree = read_xml(xml)
    parts = tree.findall("part-list/score-part")
    require(len(parts) == len(binding), "failed", "READBACK", "/score-partwise/part-list")
    for part, item in zip(parts, binding):
        if item:
            for tag, field, value in (("score-instrument", "instrument-name", item["name"]),
                                      ("midi-instrument", "midi-channel", str(item["channel"]))):
                ET.SubElement(ET.SubElement(part, tag, id=item["id"]), field).text = value
    output = ET.tostring(tree, encoding="utf-8", xml_declaration=True)
    require(len(output) <= 1048576, "limit", "SCORE_SIZE", "/")
    replay = read_xml(output)
    require(_take_instrument(replay, require) == binding and ET.tostring(replay) == ET.tostring(read_xml(xml)),
            "failed", "READBACK", "/score-partwise/part-list")
    return output


def _written_defaults(root, require):
    """Spell exact non-tuplet durations on the private worker projection."""
    from xml.etree import ElementTree as ET
    values = {1920: "whole", 960: "half", 480: "quarter", 240: "eighth", 120: "16th"}
    spells = {base * factor // 4: (name, dots) for base, name in values.items()
              for dots, factor in enumerate((4, 6, 7))}
    changes = {}
    for part_index, part in enumerate(root.findall("part"), 1):
        if part.find(".//unpitched") is not None:
            continue  # The percussion profile already handles its own defaults.
        divisions = None
        for bar_index, bar in enumerate(part.findall("measure"), 1):
            note_index = 0
            for item in bar:
                if item.tag == "note":
                    note_index += 1
                if item.tag == "attributes" and item.find("divisions") is not None:
                    divisions = item.findtext("divisions")
                if item.tag != "note" or item.find("type") is not None or item.find("rest[@measure='yes']") is not None:
                    continue
                if item.find("pitch") is None and item.find("rest") is None:
                    continue
                path = f"/score-partwise/part[{part_index}]/measure[{bar_index}]/note[{note_index}]"
                duration = item.findtext("duration")
                voice = item.find("voice")
                require(voice is not None and all(item.find(k) is None for k in
                        ("grace", "cue", "dot", "time-modification", "notations/tuplet"))
                        and all(isinstance(t, str) and t.isascii() and t.isdigit() and 1 <= len(t) <= 9
                                for t in (duration, divisions)) and 0 < int(divisions) <= 1000000,
                        "unsupported", "NOTE_VALUE", path)
                ticks, remainder = divmod(int(duration)*480, int(divisions))
                require(not remainder and ticks in spells, "unsupported", "NOTE_VALUE", path)
                name, dots = spells[ticks]
                at = list(item).index(voice)+1
                value = ET.Element("type")
                value.text = name
                item.insert(at, value)
                for _ in range(dots):
                    item.insert(at+1, ET.Element("dot"))
                changes.setdefault("firstInferredType", path)
                changes["inferredTypeCount"] = changes.get("inferredTypeCount", 0)+1
    return changes


def convert(src, dst, data, require, options, *, original_score=None):
    require(set(options) <= set(_options(dst)),
            "unsupported", "OPTION", "/options")
    reference = options.get("chordReference")
    if "chordReference" in options:
        require(reference in ("concert", "written"), "invalid", "CHORD_REFERENCE", "/options/chordReference")
    if "fallbackBpm" in options:
        tempo = options["fallbackBpm"]
        require(type(tempo) is int and 1 <= tempo <= 1000, "invalid", "TEMPO", "/options/fallbackBpm")
    require(data, "invalid", "EMPTY", "/")
    if src == CORE:
        parse_json(data)
        score = json.loads(data)
        require(score["format"] == "OSTF" and score["version"] == "6.0.0", "invalid", "BINDING", "/version")
        source = data
        tab = None
        if "adoptedPart" in options:
            data, excluded, bound_tracks = _adopted(
                data, score, options["adoptedPart"], require, source if original_score is None else original_score)
            if "tablature" in options["adoptedPart"]:
                from ._notation_tab import validate
                tab = options["adoptedPart"]["tablature"]
                written = json.loads(data)["notation"]
                validate(written, tab, require)
            if dst == PDF:
                notation = json.loads(data)["notation"]
                stems = {}
                if len(notation["voices"]) == 2:
                    stems = dict(zip((v["id"] for v in notation["voices"]), ("up", "down")))
                for i, event in enumerate(notation["events"]):
                    require(tab or not (stems or "chordGroup" in event)
                            or "stringNumber" not in event.get("technical", {}),
                            "unsupported", "TAB_SETTINGS_REQUIRED", f"/notation/events/{i}/technical")
                    matched = (event.get("kind") == "note" and event["value"]["type"] != "whole"
                               and event.get("stem") in ("up", "down")
                               and stems.get(event["voiceId"]) == event["stem"])
                    mapped = event.get("kind") == "unpitched" and event.get("notehead") in ("normal", "x")
                    require(("notehead" not in event or mapped) and ("stem" not in event or matched),
                            "unsupported", "PRINT_MARK", f"/notation/events/{i}")
        selected_digest = sha256(data).hexdigest()
        selected = json.loads(data) if "adoptedPart" in options else score
        binding = _plain_score(selected, require)
        if binding:
            data = json.dumps(selected, separators=(",", ":")).encode()
        if dst == PDF:
            require(pdf_version() in ("4.4.9", "4.4.10"), "unsupported", "CODEC_REQUIRED", "/target")
            payload, report = export_pdf(data, tablature=tab, adopted="adoptedPart" in options)
        elif tab or binding:
            from ._notation_tab import paired_xml
            from ._musicxml_container import pack_checked
            xml, report = checked_export(data, chord_reference=reference)
            payload = paired_xml(xml, tab, require) if tab else xml
            if tab:
                report["alternateStaffChecked"] = True
            if binding:
                payload = _instrument_xml(payload, binding, require)
            report.update(outputSha256=sha256(payload).hexdigest())
            if dst == MXL:
                payload, report = pack_checked(payload, report)
        else:
            payload, report = {XML: checked_export, MXL: export_mxl}[dst](data, chord_reference=reference)
        losses = (["editable data", "audio", "performance"] if dst == PDF else
                  ["source IDs", "clip layout", "audio", "performance"])
    else:
        require(len(data) <= 1048576, "limit", "SCORE_SIZE", "/")
        require(data.startswith(b"PK") == (src == MXL), "invalid", "CONTAINER", "/source")
        from ._musicxml_container import _unpack
        xml = _unpack(data) if src == MXL else data
        try:
            root = read_xml(xml)
        except MusicXmlTempoError as exc:
            require(False, "invalid" if exc.code == "invalid-xml" else "unsupported", "CONTENT", "/")
        tab = None
        binding = _take_instrument(root, require)
        defaults = _written_defaults(root, require)
        single = xml
        if root.find(".//staff-type[.='alternate']") is not None:
            from ._notation_tab import primary, paired_xml, validate, check_reconstruction
            from copy import deepcopy
            single, tab = primary(deepcopy(root), require, defaults)
        elif defaults or binding:
            from xml.etree import ElementTree as ET
            single = ET.tostring(root, encoding="utf-8", xml_declaration=True)
        payload, report = import_score(single, fallback_bpm=options.get("fallbackBpm"), chord_reference=reference)
        if tab:
            validate(json.loads(payload)["notation"], tab, require)
            restored, _ = checked_export(payload, chord_reference=reference)
            rebuilt = paired_xml(restored, tab, require)
            comparison = _instrument_xml(rebuilt, binding, require) if binding else rebuilt
            if xml != comparison and check_reconstruction(xml, rebuilt, require, root, defaults):
                report.update(xmlFormattingChanged=True, reconstructedXmlSha256=sha256(comparison).hexdigest())
            report.update(tablature=tab, alternateStaffChecked=True, sourceSha256=sha256(data).hexdigest())
        if binding:
            score = json.loads(payload)
            _attach(score, binding, require)
            payload = json.dumps(score, separators=(",", ":")).encode()
            require(_plain_score(score, require) == binding, "failed", "READBACK", "/notation/instruments")
        if defaults:
            report.update(defaults, sourceSha256=sha256(data).hexdigest())
        if src == MXL:
            report.update(container="mxl", musicXmlSha256=sha256(xml).hexdigest(), sourceSha256=sha256(data).hexdigest())
        require(json.loads(payload)["version"] == "6.0.0", "failed", "BINDING", "/target")
        losses = list(report.get("regenerated", ["IDs", "480 PPQ", "clip layout"]))
    require(report.get("structureChecked" if dst == PDF else "projectionChecked") is True,
            "failed", "UNCHECKED", "/target")
    report.update(profile="notation-v1", notPreserved=losses)
    warnings = [dict(code="PRINT_ONLY" if dst == PDF else "NOTATION_PROJECTION", path="/")]
    if "adoptedPart" in options:
        if tab:
            report.update(tablature=tab)
            if dst != PDF:
                warnings.append(dict(code="ALTERNATE_STAFF", path="/options/adoptedPart/tablature"))
        report.update(adoptedPart=options["adoptedPart"], sourceSha256=sha256(source).hexdigest(),
                      selectedScoreSha256=selected_digest, excludedParts=excluded)
        if "trackId" in options["adoptedPart"]:
            report["partTrackIds"] = bound_tracks
        if excluded:
            warnings.append(dict(code="EXCLUDED_PARTS", path="/notation/parts"))
            losses.append("unselected parts")
    if binding:
        if len(binding) == 1:
            report["pitchedInstrument"] = binding[0]
        else:
            report["pitchedInstruments"] = [dict(item, part=i) for i, item in enumerate(binding, 1) if item]
        report.update(sourceSha256=sha256(data if src != CORE else source).hexdigest(),
                      outputSha256=sha256(payload).hexdigest())
        if dst == PDF:
            losses.append("instrument definition and MIDI routing")
            warnings.append(dict(code="PRINT_NO_ROUTING", path="/tracks/0/midi"))
    if dst == PDF and report.get("percussionInstruments"):
        losses.append("drum kit assignments and MIDI routing")
        warnings.append(dict(code="PRINT_NO_ROUTING", path="/soundSlots"))
    if report.get("inferredTypeCount"):
        warnings.append(dict(code="INFERRED_NOTE_TYPES", path=report["firstInferredType"]))
        losses.append("omitted written note values")
    if report.get("pairedDefaultStems") or report.get("defaultVerseCount"):
        warnings.append(dict(code="PAIRED_NOTATION_DEFAULTS", path="/score-partwise/part"))
        losses.append("omission of stem or verse defaults")
    if report.get("pairedSourceDivisions"):
        warnings.append(dict(code="TAB_DIVISIONS_NORMALIZED", path="/score-partwise/part/measure[1]/attributes/divisions"))
        losses.append("original paired staff divisions")
    if report.get("implicitZeroCapo"):
        warnings.append(dict(code="IMPLICIT_ZERO_CAPO", path="/score-partwise/part/measure[1]/attributes/staff-details"))
        losses.append("absence of explicit zero capo")
    if src != CORE and tab:
        if report.get("xmlFormattingChanged"):
            warnings.append(dict(code="XML_FORMATTING_CHANGED", path="/score-partwise"))
            losses.append("original XML serialization")
        warnings.append(dict(code="TAB_SETTINGS_IN_REPORT", path="/score-partwise/part/measure[1]/attributes/staff-details"))
        losses.append("alternate staff layout and tuning outside the score")
    if "chordReference" in report:
        warnings.append(dict(code="CHORD_REFERENCE_" + report["chordReference"].upper(),
                             path="/options/chordReference"))
    for row in report.get("transpositions", []):
        path = (f"/score-partwise/part[{row['part']}]/measure[1]/attributes/transpose"
                if src != CORE else f"/notation/parts/{row['part']-1}")
        warnings.append(dict(code="WRITTEN_TO_SOUNDING", path=path))
    for key, code, field in (("restatedClefs", "CLEF_RESTATEMENT", "repeated clef display"),
                             ("normalizedTempoMarks", "TEMPO_UNIT_NORMALIZED", "printed beat unit"),
                             ("normalizedDivisions", "DIVISIONS_NORMALIZED", "source divisions changes")):
        if report.get(key):
            first = report[key][0]
            path = f"/score-partwise/part[{first['part']}]/measure[{first.get('measure', 1)}]"
            warnings.append(dict(code=code, path=path))
            losses.append(field)
    for key, tag in (("chordCount", "harmony"), ("sectionCount", "direction/direction-type/rehearsal")):
        if report.get(key) and src != CORE:
            warnings.append(dict(code="INFERRED_INTERVALS", path=f"/score-partwise/part/measure/{tag}"))
            losses.append(f"original {tag} placement across parts")
    if "assumedOpeningBpm" in report:
        warnings.append(dict(code="ASSUMED_OPENING_TEMPO", path="/score-partwise/part[1]/measure[1]"))
        losses.append("absence of an opening tempo")
    for key, code in (("addedPickupRests", "ADDED_RESTS"), ("addedStemCount", "ADDED_STEMS"),
                      ("splitNoteCount", "SPLIT_NOTES")):
        if report.get(key):
            warnings.append(dict(code=code, path="/notation" if src == CORE else "/score-partwise"))
    return dict(source=src, target=dst, options=options, trackIds=None, warnings=warnings, report=report), payload
