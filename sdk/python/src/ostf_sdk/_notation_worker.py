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


def _adopted(data, score, choice, require, original):
    """Select only a host-confirmed written part. Never infer a staff from performance notes."""
    from ._musicxml_parts import _split_scores
    from ._musicxml_tempos import split_steps

    path = "/options/adoptedPart"
    require(isinstance(choice, dict) and set(choice) - {"tablature"} == {"scoreSha256", "revision", "partId", "trackIds"},
            "invalid", "ADOPTED_PART", path)
    digest = choice["scoreSha256"]
    require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
            "invalid", "SCORE_DIGEST", path+"/scoreSha256")
    require(digest == sha256(original).hexdigest(), "stale", "SCORE_CHANGED", path+"/scoreSha256")
    for key in ("revision", "partId"):
        value = choice[key]
        require(isinstance(value, str) and value.strip() and len(value) <= 256, "invalid", "ADOPTED_PART", path+"/"+key)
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
        base, steps, marks = split_steps(data)
        selected = _split_scores(base)[index]
        prefix = f"p{index+1}:"
        if steps or any(marks):
            local = json.loads(selected)
            local["timeline"] = score["timeline"]
            local["harmony"] = score["harmony"]
            selected = json.dumps(local, separators=(",", ":")).encode()
    expected = [prefix + t["id"] for t in json.loads(selected)["tracks"]]
    require(sorted(ids) == sorted(expected), "unsupported", "PART_TRACKS", path+"/trackIds")
    return selected, len(parts)-1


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
            data, excluded = _adopted(data, score, options["adoptedPart"], require,
                                      source if original_score is None else original_score)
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
                    require("notehead" not in event and ("stem" not in event or matched),
                            "unsupported", "PRINT_MARK", f"/notation/events/{i}")
        if dst == PDF:
            require(pdf_version() in ("4.4.9", "4.4.10"), "unsupported", "CODEC_REQUIRED", "/target")
            payload, report = export_pdf(data, tablature=tab, adopted="adoptedPart" in options)
        elif tab:
            from ._notation_tab import paired_xml
            from ._musicxml_container import pack_checked
            xml, report = checked_export(data, chord_reference=reference)
            payload = paired_xml(xml, tab, require)
            report.update(outputSha256=sha256(payload).hexdigest(), alternateStaffChecked=True)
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
        defaults = _written_defaults(root, require)
        single = xml
        if root.find(".//staff-type[.='alternate']") is not None:
            from ._notation_tab import primary, paired_xml, validate, check_reconstruction
            from copy import deepcopy
            single, tab = primary(deepcopy(root), require, defaults)
        elif defaults:
            from xml.etree import ElementTree as ET
            single = ET.tostring(root, encoding="utf-8", xml_declaration=True)
        payload, report = import_score(single, fallback_bpm=options.get("fallbackBpm"), chord_reference=reference)
        if tab:
            validate(json.loads(payload)["notation"], tab, require)
            restored, _ = checked_export(payload, chord_reference=reference)
            rebuilt = paired_xml(restored, tab, require)
            if check_reconstruction(xml, rebuilt, require, root, defaults):
                report.update(xmlFormattingChanged=True, reconstructedXmlSha256=sha256(rebuilt).hexdigest())
            report.update(tablature=tab, alternateStaffChecked=True, sourceSha256=sha256(data).hexdigest())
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
                      selectedScoreSha256=sha256(data).hexdigest(), excludedParts=excluded)
        if excluded:
            warnings.append(dict(code="EXCLUDED_PARTS", path="/notation/parts"))
            losses.append("unselected parts")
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
