"""Read the initial tempo for the bounded MusicXML adapter draft."""

import re
from fractions import Fraction
from xml.etree import ElementTree as ET


MAX_BYTES = 1024 * 1024
CORE_LIMIT = 8 * 1024 * 1024
BEAT_IN_QUARTERS = {
    "whole": Fraction(4), "half": Fraction(2), "quarter": Fraction(1),
    "eighth": Fraction(1, 2), "16th": Fraction(1, 4),
}
DECIMAL = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)")
XML_ENCODING = re.compile(r"<\?xml\s[^?]*\bencoding\s*=\s*['\"]([^'\"]+)['\"]")


class MusicXmlTempoError(ValueError):
    """A diagnostic from the bounded MusicXML opening tempo operation."""

    code: str

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


TempoError = MusicXmlTempoError
PARTWISE_DOCTYPE = re.compile(
    r"(?P<prolog>(?:<\?xml[ \t\r\n][^?]*\?>)?[ \t\r\n]*)"
    r"<!DOCTYPE[ \t\r\n]+score-partwise[ \t\r\n]+PUBLIC[ \t\r\n]+"
    r"(['\"])-//Recordare//DTD MusicXML 4\.0 Partwise//EN\2[ \t\r\n]+"
    r"(['\"])https?://www\.musicxml\.org/dtds/partwise\.dtd\3[ \t\r\n]*>"
)


def read_xml(source):
    if len(source) > MAX_BYTES:
        raise TempoError("input-limit", "The XML exceeds the 1 MiB input limit.")
    try:
        text = source.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise TempoError("unsupported-document", "The input must be UTF-8 XML.") from error
    encoding = XML_ENCODING.match(text)
    # Remove only the recognized declaration from the parser input. The caller
    # still uses the original bytes for size and conversion identity checks.
    doctype = PARTWISE_DOCTYPE.match(text)
    if doctype:
        text = doctype["prolog"] + text[doctype.end():]
    if (encoding and encoding[1].lower() != "utf-8") or re.search(r"<!DOCTYPE|<!ENTITY", text):
        raise TempoError("unsupported-document", "Use UTF-8 XML with no entity declarations and only the optional standard MusicXML 4.0 Partwise DOCTYPE.")
    try:
        score = ET.fromstring(text)
    except ET.ParseError as error:
        raise TempoError("invalid-xml", str(error)) from error
    if score.tag != "score-partwise" or score.get("version") != "4.0":
        raise TempoError("unsupported-document", "Use an unnamespaced MusicXML 4.0 score-partwise document.")
    return score


def tempo_direction(score):
    tempos = set(score.iter("metronome"))
    tempos.update(sound for sound in score.iter("sound") if "tempo" in sound.attrib)
    if not tempos:
        raise TempoError("tempo-absent", "No metronome or sound tempo declaration was found.")

    part = score.find("part")
    measure = part.find("measure") if part is not None else None
    sites = []
    if measure is not None:
        for position, child in enumerate(measure, 1):
            if child.tag in ("note", "backup", "forward"):
                break
            if child.tag != "direction":
                continue
            marks = child.findall("direction-type/metronome")
            sounds = child.findall("sound[@tempo]")
            if marks or sounds:
                sites.append((position, child, marks, sounds))
    if len(sites) > 1:
        raise TempoError("tempo-multiple", "The first measure contains competing initial tempo directions.")
    if not sites:
        raise TempoError("tempo-outside-scope", "Every tempo must be in the same initial direction of the first part.")

    position, direction, marks, sounds = sites[0]
    if set(marks + sounds) != tempos:
        raise TempoError("tempo-outside-scope", "A tempo declaration occurs outside the initial direction.")
    if len(marks) > 1 or len(sounds) > 1:
        raise TempoError("tempo-multiple", "The initial direction contains competing tempo declarations.")
    scope = {"partId": part.get("id"), "measure": measure.get("number"), "measureChild": position}
    if not scope["partId"] or not scope["measure"]:
        raise TempoError("invalid-location", "The tempo source needs a part ID and measure number.")
    sound = sounds[0] if sounds else None
    if any(direction.find(tag) is not None for tag in ("offset", "voice", "staff")) or (
        sound is not None and (sound.find("offset") is not None or "time-only" in sound.attrib)
    ):
        raise TempoError("tempo-outside-scope", "Offset, voice, staff and per-pass tempos are outside this profile.")
    return scope, direction, marks[0] if marks else None, sound


def positive_decimal(raw, error_code):
    token = raw.strip() if raw is not None else ""
    if len(token) > 32 or DECIMAL.fullmatch(token) is None:
        raise TempoError(error_code, "Use a single decimal value of at most 32 characters.")
    value = Fraction(token)
    if value <= 0:
        raise TempoError(error_code, "Use a positive tempo. Pauses and other tempo commands need a separate mapping.")
    return token, value


def read_metronome(mark):
    children = [child.tag for child in mark]
    dots = children.count("beat-unit-dot")
    beat = mark.findtext("beat-unit")
    if (children != ["beat-unit", *["beat-unit-dot"] * dots, "per-minute"]
            or beat not in BEAT_IN_QUARTERS or dots > 3
            or mark.get("print-object", "yes") != "yes"):
        raise TempoError("unsupported-metronome", "Use one visible numeric mark with a supported beat unit and up to three dots.")
    token, per_minute = positive_decimal(mark.findtext("per-minute"), "unsupported-metronome")
    beat_length = BEAT_IN_QUARTERS[beat] * (2 - Fraction(1, 2 ** dots))
    return {"beatType": beat, "dots": dots, "perMinute": token}, per_minute * beat_length


def inspect_initial_tempo(source):
    """Return the advisory timing result and diagnostics for the selected direction."""
    locator, direction, mark, sound = tempo_direction(read_xml(source))
    printed, derived = read_metronome(mark) if mark is not None else (None, None)
    explicit, selected = (
        positive_decimal(sound.get("tempo"), "unsupported-sound-tempo")
        if sound is not None else (None, derived)
    )
    timing = {
        "location": locator,
        "sourceTick": 0,
        "printedMark": printed,
        "quarterBpmFromPrintedMark": str(derived) if derived is not None else None,
        "soundQuarterBpm": explicit,
        "selectedQuarterBpm": str(selected),
        "selectedFrom": "sound" if explicit is not None else "metronome",
    }
    diagnostics = []
    for direction_index, child in enumerate(direction, 1):
        if child.tag == "sound" and (len(child) or any(child is not sound or name != "tempo" for name in child.attrib)):
            diagnostics.append({
                "code": "sound-content-not-imported",
                "severity": "info",
                "sourceLocation": {
                    **locator, "directionChild": direction_index, "typeChild": 0, "element": "sound",
                },
            })
        if child.tag != "direction-type":
            continue
        for type_index, element in enumerate(child, 1):
            code = "direction-element-not-imported"
            if element is mark:
                unrepresented = (
                    any(entry not in (("print-object", "yes"), ("parentheses", "no")) for entry in element.attrib.items())
                    or any(item.attrib or len(item) for item in element)
                )
                if not unrepresented:
                    continue
                code = "metronome-content-not-imported"
            diagnostics.append({
                "code": code,
                "severity": "info",
                "sourceLocation": {
                    **locator, "directionChild": direction_index,
                    "typeChild": type_index, "element": element.tag,
                },
            })
    return timing, diagnostics


def read_initial_tempo(source):
    """Return one advisory timing result. The caller keeps the original XML."""
    timing, _ = inspect_initial_tempo(source)
    return timing
