"""Bind the existing checked notation converters to worker transactions."""
from importlib.metadata import PackageNotFoundError, version
import json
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
        return []
    return ["fallbackBpm", "chordReference"] if dst == CORE else ["chordReference"]


def routes():
    return [dict(source=src, target=dst, options=_options(dst), profile="notation-v1",
                 maxParts=1 if dst == PDF else 8,
                 **(dict(codec="reportlab", codecVersion=pdf_version(),
                         codecInstalled=pdf_version() in ("4.4.9", "4.4.10")) if dst == PDF else {}))
            for src, dst in PAIRS]


def convert(src, dst, data, require, options):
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
        if dst == PDF:
            require(pdf_version() in ("4.4.9", "4.4.10"), "unsupported", "CODEC_REQUIRED", "/target")
            payload, report = export_pdf(data)
        else:
            payload, report = {XML: checked_export, MXL: export_mxl}[dst](data, chord_reference=reference)
        losses = (["editable data", "audio", "performance"] if dst == PDF else
                  ["source IDs", "clip layout", "audio", "performance"])
    else:
        require(len(data) <= 1048576, "limit", "SCORE_SIZE", "/")
        require(data.startswith(b"PK") == (src == MXL), "invalid", "CONTAINER", "/source")
        if src == XML:
            try:
                read_xml(data)
            except MusicXmlTempoError as exc:
                require(False, "invalid" if exc.code == "invalid-xml" else "unsupported", "CONTENT", "/")
        payload, report = import_score(data, fallback_bpm=options.get("fallbackBpm"), chord_reference=reference)
        require(json.loads(payload)["version"] == "6.0.0", "failed", "BINDING", "/target")
        losses = list(report.get("regenerated", ["IDs", "480 PPQ", "clip layout"]))
    require(report.get("structureChecked" if dst == PDF else "projectionChecked") is True,
            "failed", "UNCHECKED", "/target")
    report.update(profile="notation-v1", notPreserved=losses)
    warnings = [dict(code="PRINT_ONLY" if dst == PDF else "NOTATION_PROJECTION", path="/")]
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
