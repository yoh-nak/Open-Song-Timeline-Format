"""Logical-value expansion of OSTF Lite 1.0.0 to Core 5.4.0."""

from dataclasses import dataclass
import json
from math import gcd
import re
from typing import Callable, Literal, NoReturn

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError, _require_count
from ._json import parse_json
from ._package import inspect_ostfp
from ._zip import OstfpLimits


@dataclass(frozen=True, slots=True)
class LiteExpansion:
    original: ByteSequence
    core: dict[str, object]


def expand_lite_bytes(source: bytes | bytearray, max_byte_length: int, max_events: int) -> LiteExpansion:
    """Expand bounded Lite UTF-8 bytes while retaining the exact original artifact."""
    original = ByteSequence.capture(source, max_byte_length)
    return LiteExpansion(original, expand_lite(parse_json(original.copy_bytes(), require_number_round_trip=True), max_events))


@dataclass(frozen=True, slots=True)
class LiteConversionLocations:
    source_uri: str
    output_uri: str


@dataclass(frozen=True, slots=True)
class LiteCoreConversion:
    original: ByteSequence
    output: ByteSequence
    source_identity: ArtifactIdentity
    output_identity: ArtifactIdentity
    report: dict[str, object] | None = None


def convert_lite_to_core(
    source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int,
    *, locations: LiteConversionLocations | None = None,
) -> LiteCoreConversion:
    """Serialize a Lite expansion and identify both exact artifacts."""
    _require_count(max_output_bytes, "max_output_bytes")
    expansion = expand_lite_bytes(source, max_input_bytes, max_events)
    return _identify_conversion(expansion.original, _encode_conversion_json(expansion.core, max_output_bytes),
                                "expand", "application/json", locations)


def convert_core_to_lite(
    source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int,
    *, locations: LiteConversionLocations | None = None,
) -> LiteCoreConversion:
    """Convert standalone Core bytes to Lite after exact logical round-trip validation."""
    _require_count(max_output_bytes, "max_output_bytes")
    original = ByteSequence.capture(source, max_input_bytes)
    lite = _collapse_artifact(original, original, max_events, "application/json", locations)
    return _identify_conversion(original, _encode_conversion_json(lite, max_output_bytes),
                                "collapse", "application/json", locations)


LiteOmittedSongField = Literal["subtitle", "description", "languages"]


def project_core_to_lite(
    source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int,
    omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...],
    locations: LiteConversionLocations,
) -> LiteCoreConversion:
    """Project standalone Core to Lite with explicitly authorized Song metadata omissions."""
    _require_count(max_output_bytes, "max_output_bytes")
    _require_count(max_events, "max_events")
    _require_projection_options(omit_song_fields, locations)
    original = ByteSequence.capture(source, max_input_bytes)
    try:
        lite, losses = _project_song_metadata(original, max_events, omit_song_fields, locations.source_uri)
    except LiteCollapseError as exc:
        _attach_refusal(exc, original, "application/json", locations, omit_song_fields)
        raise
    return _identify_conversion(original, _encode_conversion_json(lite, max_output_bytes),
                                "collapse", "application/json", locations, losses)


def _require_projection_options(omit_song_fields, locations):
    if (not isinstance(omit_song_fields, (list, tuple)) or not 1 <= len(omit_song_fields) <= 3
            or any(key not in ("subtitle", "description", "languages") for key in omit_song_fields)
            or len(set(omit_song_fields)) != len(omit_song_fields)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Specify distinct Song subtitle, description, or languages fields to omit.")
    if not isinstance(locations, LiteConversionLocations) or any(
        not isinstance(uri, str) or not uri for uri in (locations.source_uri, locations.output_uri)
    ):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonempty source and output artifact URI strings.")


def _project_song_metadata(score, max_events, omit_song_fields, document_path):
    root = parse_json(score.copy_bytes(), require_number_round_trip=True)
    if not isinstance(root, dict):
        raise LiteCollapseError("", "outside-subset")
    if not isinstance(root.get("song"), dict):
        raise LiteCollapseError("/song" if "song" in root else "", "outside-subset")
    song = dict(root["song"])
    losses: list[dict[str, object]] = []
    for key in omit_song_fields:
        value = song.get(key)
        if key == "languages":
            valid = (isinstance(value, list) and all(isinstance(tag, str) and tag for tag in value)
                     and len({tag.lower() for tag in value}) == len(value))
        else:
            valid = isinstance(value, str)
        if not valid:
            raise SdkError("SDK.INVALID_ARGUMENT", f"Requested omission requires a valid existing Song field: {key}.")
        del song[key]
        losses.append({
            "code": "unsupported-field", "documentPath": document_path, "pointer": f"/song/{key}",
            "severity": "information-loss", "description": f"Explicitly omitted Song {key} for Lite projection.",
        })
    return collapse_to_lite({**root, "song": song}, max_events), losses


def convert_ostfp_to_lite(
    source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int,
    *, locations: LiteConversionLocations | None = None,
) -> LiteCoreConversion:
    """Pass None to retain the project identity, or explicitly identify a dispensable wrapper."""
    return _collapse_package(source, limits, wrapper_project_id, max_output_bytes, max_events, locations)


def project_ostfp_to_lite(
    source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str, max_output_bytes: int, max_events: int,
    omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...],
    locations: LiteConversionLocations,
) -> LiteCoreConversion:
    """Export a dispensable score-only project as Lite and locate authorized omissions inside its score member."""
    _require_projection_options(omit_song_fields, locations)
    if not isinstance(wrapper_project_id, str) or not wrapper_project_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Specify the dispensable wrapper project ID.")
    return _collapse_package(source, limits, wrapper_project_id, max_output_bytes, max_events, locations,
                             tuple(omit_song_fields))


def _collapse_package(source, limits, wrapper_project_id, max_output_bytes, max_events, locations, omit_song_fields=()):
    _require_count(max_output_bytes, "max_output_bytes")
    if wrapper_project_id is not None and (not isinstance(wrapper_project_id, str) or not wrapper_project_id):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected None or a nonempty wrapper-only project ID.")
    _require_count(max_events, "max_events")
    package = inspect_ostfp(source, limits)
    manifest = parse_json(package.read_member("manifest.json").copy_bytes())
    if not isinstance(manifest, dict):
        raise LiteCollapseError("", "outside-subset", "manifest.json")
    issues: list[LiteCollapseIssue] = []
    if manifest.get("projectId") != wrapper_project_id:
        issues.append(LiteCollapseIssue("/projectId", "outside-subset"))
    if manifest.get("title") != package.score.title:
        issues.append(LiteCollapseIssue("/title", "different-value"))
    for key in ("documents", "assets", "bindings", "externalAssets"):
        if manifest.get(key):
            issues.append(LiteCollapseIssue(f"/{key}", "source-member"))
    for key in ("metadata", "extensions"):
        if key in manifest:
            issues.append(LiteCollapseIssue(f"/{key}", "source-member"))
    if len(package.member_paths) != 3 and not issues:
        issues.append(LiteCollapseIssue("", "outside-subset"))
    findings = [LiteCollapseIssue(issue.pointer, issue.reason, "manifest.json") for issue in issues]
    media_type = "application/vnd.ostf-project+zip"
    lite = None
    losses = []
    truncated = False
    try:
        if omit_song_fields:
            lite, losses = _project_song_metadata(package.score.original, max_events, omit_song_fields, package.score_path)
        else:
            lite = collapse_to_lite(parse_json(package.score.original.copy_bytes(), require_number_round_trip=True), max_events)
    except LiteCollapseError as exc:
        findings.extend(LiteCollapseIssue(issue.pointer, issue.reason, package.score_path) for issue in exc.issues)
        truncated = exc.truncated
    except SdkError:
        if not findings:
            raise
    for descriptor in manifest["documents"]:
        if len(findings) >= _MAX_COLLAPSE_ISSUES:
            truncated = True
            break
        findings.append(LiteCollapseIssue("", "source-member", descriptor["path"]))
    if findings:
        first = findings[0]
        refusal = LiteCollapseError(first.pointer, first.reason, first.document_path,
                                    tuple(findings[:_MAX_COLLAPSE_ISSUES]),
                                    truncated or len(findings) > _MAX_COLLAPSE_ISSUES)
        _attach_refusal(refusal, package.original, media_type, locations, omit_song_fields)
        raise refusal
    if lite is None:
        raise SdkError("SDK.INVALID_STRUCTURE", "Missing Lite conversion candidate.")
    return _identify_conversion(package.original, _encode_conversion_json(lite, max_output_bytes),
                                "collapse", media_type, locations, losses)


def _collapse_artifact(
    original: ByteSequence, score: ByteSequence, max_events: int, media_type: str,
    locations: LiteConversionLocations | None,
) -> dict[str, object]:
    try:
        return collapse_to_lite(parse_json(score.copy_bytes(), require_number_round_trip=True), max_events)
    except LiteCollapseError as exc:
        _attach_refusal(exc, original, media_type, locations)
        raise


def _attach_refusal(
    error: "LiteCollapseError", original: ByteSequence, media_type: str,
    locations: LiteConversionLocations | None, omit_song_fields=(),
) -> None:
    if not isinstance(locations, LiteConversionLocations) or not isinstance(locations.source_uri, str) or not locations.source_uri:
        return
    identity = original.identify()
    requested = "Requested Song omissions: " + ", ".join(omit_song_fields) + ". " if omit_song_fields else ""
    error.report = {
        "format": "OSTF-Lite-Conversion-Report", "version": "1.0.0", "direction": "collapse",
        "policy": "allow-loss" if requested else "strict", "basis": "implementation-report", "status": "rejected",
        "source": {"uri": locations.source_uri, "sha256": identity.sha256,
                   "byteLength": identity.byte_length, "mediaType": media_type},
        "losses": [{"code": _refusal_loss_code(issue, issue.document_path or error.document_path),
                    "documentPath": issue.document_path or error.document_path or locations.source_uri, "pointer": issue.pointer,
                    "severity": "not-representable", "description": ("Lite projection: " if requested else "Strict Lite collapse: ") + issue.reason + "."}
                   for issue in error.issues],
        "identityMappings": [],
        "details": requested + ("Evidence is bounded: additional issues were detected." if error.truncated else
                    "Includes observed structural refusal evidence; unexamined conditions may exist."),
    }


def _refusal_loss_code(issue: "LiteCollapseIssue", path: str | None) -> str:
    pointer, reason = issue.pointer, issue.reason
    if reason == "source-member" and path is not None and pointer == "":
        return "unsupported-companion"
    if path == "manifest.json" and pointer == "/documents":
        return "unsupported-companion"
    if path == "manifest.json" and pointer == "/projectId":
        return "identity-change"
    if path == "manifest.json" and pointer == "/title" and reason == "different-value":
        return "unsupported-field"
    if reason == "source-member" and pointer == "/notation":
        return "notation-data"
    if reason == "source-member" and re.fullmatch(r"/tracks/[0-9]+/clips/[0-9]+/midiEvents", pointer):
        return "midi-expression"
    if pointer == "/ppq":
        return "timebase-change"
    if pointer.endswith("/id") and reason == "different-value":
        return "identity-change"
    if reason == "array-length" and re.fullmatch(r"/lyrics/(documents|phrases|units|alignments)", pointer):
        return "lyrics-structure"
    if re.match(r"^/timeline/(tempoChanges|meterChanges)(/|$)", pointer):
        return "meter-or-tempo-change"
    if reason == "outside-subset":
        if pointer == "/tracks":
            return "multiple-tracks"
        if re.match(r"^/timeline/sections(/|$)", pointer):
            return "section-structure"
        if re.match(r"^/harmony/chords(/|$)", pointer):
            return "chord-structure"
        if re.search(r"/notes/[0-9]+/(start|duration)$", pointer):
            return "timing-not-representable"
        if re.search(r"/notes/[0-9]+/(pitch|velocity)$", pointer):
            return "note-properties"
    return "unsupported-field" if reason == "source-member" else "unknown-required-semantics"


def _identify_conversion(
    original: ByteSequence, output: ByteSequence, direction: Literal["expand", "collapse"],
    source_media_type: str, locations: LiteConversionLocations | None, losses: list[dict[str, object]] | None = None,
) -> LiteCoreConversion:
    source_identity, output_identity = original.identify(), output.identify()
    if locations is None:
        return LiteCoreConversion(original, output, source_identity, output_identity)
    if not isinstance(locations, LiteConversionLocations) or any(
        not isinstance(uri, str) or not uri for uri in (locations.source_uri, locations.output_uri)
    ):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonempty source and output artifact URI strings.")

    def artifact(uri: str, identity: ArtifactIdentity, media_type: str) -> dict[str, object]:
        return {"uri": uri, "sha256": identity.sha256, "byteLength": identity.byte_length, "mediaType": media_type}

    report = {
        "format": "OSTF-Lite-Conversion-Report", "version": "1.0.0", "direction": direction,
        "policy": "allow-loss" if losses else "strict", "basis": "implementation-report", "status": "completed",
        "source": artifact(locations.source_uri, source_identity, source_media_type),
        "output": artifact(locations.output_uri, output_identity, "application/json"),
        "losses": losses or [], "identityMappings": [],
        **({"details": "Omit only the specified Song metadata, then require strict logical round-trip."} if losses else {}),
    }
    return LiteCoreConversion(original, output, source_identity, output_identity, report)


def _encode_conversion_json(document: dict[str, object], max_output_bytes: int) -> ByteSequence:
    encoded = bytearray()
    encoder = json.JSONEncoder(ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    for token in encoder.iterencode(document):
        if len(token) > max_output_bytes - len(encoded):
            raise SdkError("SDK.RESOURCE_LIMIT", "Conversion exceeds the output byte limit.")
        chunk = token.encode("utf-8", errors="backslashreplace")
        if len(chunk) > max_output_bytes - len(encoded):
            raise SdkError("SDK.RESOURCE_LIMIT", "Conversion exceeds the output byte limit.")
        encoded.extend(chunk)
    return ByteSequence.capture(encoded, max_output_bytes)


_PPQ = 960


def _invalid(path: str) -> NoReturn:
    raise SdkError("SDK.INVALID_STRUCTURE", f"Invalid Lite value at {path}.")


def _object(value: object, fields: str, path: str) -> dict:
    if not isinstance(value, dict) or value.keys() - set(fields.split()):
        _invalid(path)
    return value


def _string(value: object, path: str, minimum_length: int = 0) -> str:
    if not isinstance(value, str) or len(value) < minimum_length:
        _invalid(path)
    return value


def _integer(value: object, minimum: int, maximum: int, path: str) -> int:
    if (type(value) not in (int, float) or not minimum <= value <= maximum
            or int(value) != value):
        _invalid(path)
    return int(value)


def _array(value: object, path: str) -> list:
    if not isinstance(value, list):
        _invalid(path)
    return value


def _ticks(value: object, minimum: int, path: str) -> int:
    if type(value) in (int, float):
        _integer(value * 4, 0, MAX_SAFE_INTEGER, path)
        return _integer(value * _PPQ, minimum, MAX_SAFE_INTEGER, path)
    pair = _array(value, path)
    if len(pair) != 2:
        _invalid(path)
    numerator = _integer(pair[0], minimum, MAX_SAFE_INTEGER, path)
    denominator = _integer(pair[1], 1, _PPQ, path)
    if _PPQ % denominator:
        _invalid(path)
    return _integer(numerator * (_PPQ // denominator), minimum, MAX_SAFE_INTEGER, path)


def expand_lite(value: object, max_events: int) -> dict[str, object]:
    """Expand a JSON logical value under a caller-selected output event limit."""
    _require_count(max_events, "max_events")
    root = _object(value, "format version title tempo meter key sections melodyName lyrics lyricLanguage", "/")
    if root.get("format") != "OSTF-Lite" or root.get("version") != "1.0.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Lite 1.0.0.")
    song: dict[str, object] = {"title": _string(root.get("title"), "/title")}
    bpm = root.get("tempo", 120)
    if type(bpm) not in (int, float) or not 0 < bpm <= 1000:
        _invalid("/tempo")
    if type(bpm) is float and bpm.is_integer():
        bpm = int(bpm)
    meter = _string(root.get("meter", "4/4"), "/meter")
    if not re.fullmatch(r"(?:[1-9]|[1-5][0-9]|6[0-4])/(?:1|2|4|8|16|32|64)", meter):
        _invalid("/meter")
    numerator, denominator = map(int, meter.split("/"))
    bar_ticks = _PPQ * 4 * numerator // denominator
    if "key" in root:
        label = _string(root["key"], "/key")
        if not re.fullmatch(r"[A-G][#b]?m?", label):
            _invalid("/key")
        song["key"] = {
            "state": "tonal", "tonic": {"step": label[0], "alter": {"#": 1, "b": -1}.get(label[1:2], 0)},
            "mode": "minor" if label.endswith("m") else "major", "label": label,
        }

    sections, chords, clips = [], [], []
    total = events = 0
    has_melody = "melodyName" in root
    melody_name = _string(root.get("melodyName", "Melody"), "/melodyName")
    input_sections = _array(root.get("sections"), "/sections")
    if not input_sections:
        _invalid("/sections")

    def account(count: int) -> None:
        nonlocal events
        if count > max_events - events:
            raise SdkError("SDK.RESOURCE_LIMIT", "Lite expansion exceeds the output event limit.")
        events += count

    account(len(input_sections))
    for i, entry in enumerate(input_sections):
        path = f"/sections/{i}"
        section = _object(entry, "name bars chords notes", path)
        suffix = i + 1
        name = _string(section.get("name"), path + "/name", 1)
        bars = _integer(section.get("bars"), 1, 65536, path + "/bars")
        duration = bars * bar_ticks
        start = total
        total = _integer(start + duration, 0, MAX_SAFE_INTEGER, path + "/bars")
        sections.append({"id": f"lite.section.{suffix}", "name": name, "start": start, "duration": duration})
        pattern = _array(section.get("chords", []), path + "/chords")
        if pattern and bars % len(pattern):
            _invalid(path + "/chords")
        labeled = [(j, _string(label, f"{path}/chords/{j}", 1)) for j, label in enumerate(pattern) if label is not None]
        if labeled:
            account(bars // len(pattern) * len(labeled))
            for base in range(0, bars, len(pattern)):
                for offset, label in labeled:
                    bar = base + offset
                    chords.append({"id": f"lite.chord.{suffix}.{bar + 1}", "start": start + bar * bar_ticks,
                                   "duration": bar_ticks, "label": label})
        input_notes = _array(section.get("notes", []), path + "/notes")
        account(len(input_notes))
        notes = []
        for j, entry_note in enumerate(input_notes):
            note_path = f"{path}/notes/{j}"
            note = _object(entry_note, "at duration pitch velocity", note_path)
            note_start = _ticks(note.get("at"), 0, note_path + "/at")
            gate = _ticks(note.get("duration"), 1, note_path + "/duration")
            if note_start > duration - gate:
                _invalid(note_path + "/duration")
            output_note = {"id": f"lite.note.{suffix}.{j + 1}", "start": note_start, "duration": gate,
                           "pitch": _integer(note.get("pitch"), 0, 127, note_path + "/pitch")}
            if "velocity" in note:
                output_note["velocity"] = _integer(note["velocity"], 1, 127, note_path + "/velocity")
            notes.append(output_note)
        has_melody = has_melody or bool(notes)
        clips.append({"id": f"lite.clip.{suffix}", "start": start, "duration": duration, "notes": notes})

    tracks = []
    if has_melody:
        song.update(primaryMelodyTrackId="lite.melody", melodyTrackIds=["lite.melody"])
        tracks.append({"id": "lite.melody", "name": melody_name, "trackType": "melodic", "clips": clips})
    lyrics: dict[str, object] = {"documents": [], "phrases": [], "units": [], "alignments": []}
    if "lyrics" in root:
        text = _string(root["lyrics"], "/lyrics")
        song["primaryLyricDocumentId"] = "lite.lyrics"
        document = {"id": "lite.lyrics"}
        if "lyricLanguage" in root:
            document["language"] = _string(root["lyricLanguage"], "/lyricLanguage", 1)
        lyrics.update(documents=[document], phrases=[{"id": "lite.lyric.phrase", "documentId": "lite.lyrics", "text": text}])
    elif "lyricLanguage" in root:
        _invalid("/lyricLanguage")
    return {
        "format": "OSTF", "version": "5.4.0", "ppq": _PPQ, "song": song,
        "timeline": {"sections": sections, "tempoChanges": [{"at": 0, "bpm": bpm}],
                     "meterChanges": [{"at": 0, "numerator": numerator, "denominator": denominator}],
                     "duration": total, "barOrigin": 0},
        "harmony": {"chords": chords, "scales": []}, "tracks": tracks,
        "soundSlots": [], "lyrics": lyrics, "resources": [],
    }


LiteCollapseReason = Literal["outside-subset", "source-member", "missing-member", "array-length", "different-value"]


@dataclass(frozen=True, slots=True)
class LiteCollapseIssue:
    pointer: str
    reason: LiteCollapseReason
    document_path: str | None = None


_MAX_COLLAPSE_ISSUES = 64


class LiteCollapseError(SdkError):
    def __init__(
        self, pointer: str, reason: LiteCollapseReason, document_path: str | None = None,
        issues: tuple[LiteCollapseIssue, ...] | None = None, truncated: bool = False,
    ) -> None:
        super().__init__("SDK.UNSUPPORTED_FORMAT", "Core is outside the exact Lite expansion subset.")
        self.pointer = pointer
        self.reason = reason
        self.document_path = document_path
        self.issues = issues if issues is not None else (LiteCollapseIssue(pointer, reason),)
        self.truncated = truncated
        self.report: dict[str, object] | None = None


def _reject_issues(issues: list[LiteCollapseIssue], document_path: str | None = None) -> None:
    if issues:
        first = issues[0]
        raise LiteCollapseError(first.pointer, first.reason, document_path,
                                tuple(issues[:_MAX_COLLAPSE_ISSUES]), len(issues) > _MAX_COLLAPSE_ISSUES)


def collapse_to_lite(value: object, max_events: int) -> dict[str, object]:
    """Collapse a standalone Core JSON value only if re-expansion reproduces it completely."""
    _require_count(max_events, "max_events")

    def reject(pointer: str = "") -> NoReturn:
        raise LiteCollapseError(pointer, "outside-subset")

    def row(value: object) -> dict:
        if not isinstance(value, dict):
            reject()
        return value

    def rows(value: object) -> list[dict]:
        if not isinstance(value, list):
            reject()
        return [row(item) for item in value]

    def safe(value: object, pointer: str) -> int:
        if type(value) not in (int, float) or not 0 <= value <= MAX_SAFE_INTEGER or int(value) != value:
            reject(pointer)
        return int(value)

    def field_path(row: dict, parent: str, key: str) -> str:
        return f"{parent}/{key}" if key in row else parent

    def quarter(tick: int) -> int | float | list[int]:
        if tick % _PPQ == 0:
            return tick // _PPQ
        if tick % 240 == 0:
            return tick / _PPQ
        divisor = gcd(tick, _PPQ)
        return [tick // divisor, _PPQ // divisor]

    root = row(value)
    if root.get("format") != "OSTF" or root.get("version") != "5.4.0":
        reject()
    if root.get("ppq") != _PPQ:
        reject("/ppq" if "ppq" in root else "")
    song = row(root.get("song"))
    timeline = row(root.get("timeline"))
    sections = rows(timeline.get("sections"))
    chords = rows(row(root.get("harmony")).get("chords"))
    tracks = rows(root.get("tracks"))
    meters, tempos = rows(timeline.get("meterChanges")), rows(timeline.get("tempoChanges"))
    if not meters or not tempos:
        reject("/timeline")
    if len(tracks) > 1:
        reject("/tracks")
    meter, tempo = meters[0], tempos[0]
    meter_path = "/timeline/meterChanges/0"
    numerator = safe(meter.get("numerator"), field_path(meter, meter_path, "numerator"))
    denominator = safe(meter.get("denominator"), field_path(meter, meter_path, "denominator"))
    if not 1 <= numerator <= 64:
        reject(meter_path + "/numerator")
    if denominator not in (1, 2, 4, 8, 16, 32, 64):
        reject(meter_path + "/denominator")
    bpm = tempo.get("bpm")
    if type(bpm) not in (int, float) or not 0 < bpm <= 1000:
        reject(field_path(tempo, "/timeline/tempoChanges/0", "bpm"))
    bar_ticks = _PPQ * 4 * numerator // denominator
    clips = rows(tracks[0].get("clips")) if tracks else []
    output: dict[str, object] = {"format": "OSTF-Lite", "version": "1.0.0", "title": song.get("title")}
    if tempos[0].get("bpm") != 120:
        output["tempo"] = tempos[0].get("bpm")
    if (numerator, denominator) != (4, 4):
        output["meter"] = f"{numerator}/{denominator}"
    if "key" in song:
        output["key"] = row(song["key"]).get("label")
    if tracks:
        output["melodyName"] = tracks[0].get("name")
    lyrics = row(root.get("lyrics"))
    phrases, documents = rows(lyrics.get("phrases")), rows(lyrics.get("documents"))
    if phrases and documents:
        output["lyrics"] = phrases[0].get("text")
        if "language" in documents[0]:
            output["lyricLanguage"] = documents[0]["language"]

    chord_index = 0
    events = len(sections) + len(chords)

    def check_events() -> None:
        if events > max_events:
            raise SdkError("SDK.RESOURCE_LIMIT", "Lite collapse exceeds the event limit.")

    check_events()
    output_sections: list[dict[str, object]] = []
    for index, section in enumerate(sections):
        section_path = f"/timeline/sections/{index}"
        start = safe(section.get("start"), field_path(section, section_path, "start"))
        duration = safe(section.get("duration"), field_path(section, section_path, "duration"))
        bars, remainder = divmod(duration, bar_ticks)
        if remainder or not 1 <= bars <= 65536 or start + duration > MAX_SAFE_INTEGER:
            reject(section_path + "/duration")
        result: dict[str, object] = {"name": section.get("name"), "bars": bars}
        labels: dict[int, str] = {}
        while chord_index < len(chords):
            chord = chords[chord_index]
            chord_path = f"/harmony/chords/{chord_index}"
            position = safe(chord.get("start"), field_path(chord, chord_path, "start"))
            if position >= start + duration:
                break
            bar, remainder = divmod(position - start, bar_ticks)
            label = chord.get("label")
            if bar < 0 or remainder or bar in labels:
                reject(chord_path + "/start")
            if not isinstance(label, str) or not label:
                reject(field_path(chord, chord_path, "label"))
            labels[bar] = label
            chord_index += 1
        if labels:
            for period in range(1, bars + 1):
                if bars % period or len(labels) % (bars // period):
                    continue
                # Rotation preserves every occupied bar exactly when the rests repeat too.
                if all(labels.get((bar + period) % bars) == label for bar, label in labels.items()):
                    result["chords"] = [labels.get(bar) for bar in range(period)]
                    break
        if index < len(clips):
            notes = rows(clips[index].get("notes"))
            events += len(notes)
            check_events()
            if notes:
                result_notes = []
                for j, note in enumerate(notes):
                    path = f"/tracks/0/clips/{index}/notes/{j}"
                    onset = safe(note.get("start"), field_path(note, path, "start"))
                    gate = safe(note.get("duration"), field_path(note, path, "duration"))
                    pitch = safe(note.get("pitch"), field_path(note, path, "pitch"))
                    if onset >= duration:
                        reject(path + "/start")
                    if gate < 1 or gate > duration - onset:
                        reject(path + "/duration")
                    if pitch > 127:
                        reject(path + "/pitch")
                    result_note = {"at": quarter(onset), "duration": quarter(gate), "pitch": pitch}
                    if "velocity" in note:
                        velocity = safe(note["velocity"], path + "/velocity")
                        if not 1 <= velocity <= 127:
                            reject(path + "/velocity")
                        result_note["velocity"] = velocity
                    result_notes.append(result_note)
                result["notes"] = result_notes
        output_sections.append(result)
    output["sections"] = output_sections
    issues: list[LiteCollapseIssue] = []
    try:
        expanded = expand_lite(output, max_events)
    except SdkError as exc:
        if exc.diagnostic.code == "SDK.INVALID_STRUCTURE":
            reject()
        raise
    _compare_core(value, expanded, "", issues)
    _reject_issues(issues)
    return output


def _compare_core(source: object, expanded: object, pointer: str, issues: list[LiteCollapseIssue]) -> None:
    if len(issues) > _MAX_COLLAPSE_ISSUES:
        return
    if isinstance(source, list) and isinstance(expanded, list):
        if len(source) != len(expanded):
            issues.append(LiteCollapseIssue(pointer, "array-length"))
            return
        for index, (left, right) in enumerate(zip(source, expanded)):
            if len(issues) > _MAX_COLLAPSE_ISSUES:
                break
            _compare_core(left, right, f"{pointer}/{index}", issues)
        return
    if isinstance(source, dict) and isinstance(expanded, dict):
        for key, value in source.items():
            if len(issues) > _MAX_COLLAPSE_ISSUES:
                return
            if not isinstance(key, str):
                issues.append(LiteCollapseIssue(pointer, "outside-subset"))
                return
            child = pointer + "/" + key.replace("~", "~0").replace("/", "~1")
            if key not in expanded:
                issues.append(LiteCollapseIssue(child, "source-member"))
            else:
                _compare_core(value, expanded[key], child, issues)
        if len(issues) <= _MAX_COLLAPSE_ISSUES and expanded.keys() - source.keys():
            issues.append(LiteCollapseIssue(pointer, "missing-member"))
        return
    both_numbers = type(source) in (int, float) and type(expanded) in (int, float)
    if not ((both_numbers or type(source) is type(expanded)) and source == expanded):
        issues.append(LiteCollapseIssue(pointer, "different-value"))


@dataclass(frozen=True, slots=True)
class ConversionResult:
    """Outcome of a scoped conversion and its operation-specific report."""

    status: Literal["complete", "partial", "rejected"]
    candidate: ByteSequence | None
    report: dict[str, object]


def convert_core_to_lite_result(
    source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int,
    locations: LiteConversionLocations, *,
    omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None = None,
) -> ConversionResult:
    """Return the Lite candidate or the structural refusal report for a Core score."""
    def convert() -> LiteCoreConversion:
        if omit_song_fields is None:
            return convert_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, locations=locations)
        return project_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, omit_song_fields, locations)

    return _lite_conversion_result(locations, convert)


def convert_ostfp_to_lite_result(
    source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int,
    locations: LiteConversionLocations, *,
    omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None = None,
) -> ConversionResult:
    """Return a Lite candidate or the structural refusal report for a project archive."""
    def convert() -> LiteCoreConversion:
        if omit_song_fields is None:
            return convert_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, locations=locations)
        if wrapper_project_id is None:
            raise SdkError("SDK.INVALID_ARGUMENT", "Specify the dispensable wrapper project ID.")
        return project_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events,
                                    omit_song_fields, locations)

    return _lite_conversion_result(locations, convert)


def _lite_conversion_result(
    locations: LiteConversionLocations, convert: Callable[[], LiteCoreConversion],
) -> ConversionResult:
    if not isinstance(locations, LiteConversionLocations) or any(
        not isinstance(uri, str) or not uri for uri in (locations.source_uri, locations.output_uri)
    ):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonempty source and output artifact URI strings.")
    try:
        converted = convert()
    except LiteCollapseError as error:
        if error.report is None:
            raise
        return ConversionResult("rejected", None, error.report)
    report = converted.report
    if report is None:
        raise SdkError("SDK.INVALID_STRUCTURE", "Missing Lite conversion report.")
    return ConversionResult("partial" if report["losses"] else "complete", converted.output, report)
