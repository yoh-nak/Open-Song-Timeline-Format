"""Bounded metadata inspection of standalone OSTF Core 5.4.0."""

from dataclasses import dataclass
from typing import Literal
import re
from ._core_references import inspect_draft_core_references

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._json import (
    _insert_validated_nested_string, _remove_validated_nested_string, _replace_validated_nested_string, parse_json,
)

_ROOT_FIELDS = frozenset("""
    format version ppq song timeline harmony tracks soundSlots lyrics resources
    extensions drumKits contributors document relativePhrases generation presentation
    phraseLibrary clipChoices localization provenance midi ensembleInteractions
    performancePlans takeGroups musicalModel notation interchange specialTracks
""".split())
@dataclass(frozen=True, slots=True)
class CoreInspection:
    original: ByteSequence
    format: str
    version: str
    title: str
    ppq: int


def inspect_core(source: bytes | bytearray, max_byte_length: int) -> CoreInspection:
    """Inspect Core metadata and retain exact bytes, or raise SdkError."""
    original = ByteSequence.capture(source, max_byte_length)
    root = parse_json(original.copy_bytes())
    return _inspect_core_value(original, root)


def _inspect_core_value(original: ByteSequence, root: object, version: str = "5.4.0") -> CoreInspection:
    if (not isinstance(root, dict) or not isinstance(root.get("format"), str)
            or not isinstance(root.get("version"), str)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected Core format and version fields.")
    if root["format"] != "OSTF" or root["version"] != version:
        pointer = "/format" if root["format"] != "OSTF" else "/version"
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Expected OSTF Core {version}.", pointer=pointer)
    if root.keys() - _ROOT_FIELDS:
        raise SdkError("SDK.INVALID_STRUCTURE", "Core contains an undeclared root field.")
    song, ppq = root.get("song"), root.get("ppq")
    if (type(ppq) is not float or not ppq.is_integer() or not 1 <= ppq <= 960000
            or not isinstance(song, dict) or not isinstance(song.get("title"), str)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected song.title and integer ppq in [1, 960000].")
    _require_arrays(root, ("tracks", "soundSlots", "resources"))
    _require_arrays(root.get("timeline"), ("sections", "tempoChanges", "meterChanges"))
    _require_arrays(root.get("harmony"), ("chords", "scales"))
    _require_arrays(root.get("lyrics"), ("documents", "phrases", "units", "alignments"))
    if version == "6.0.0-draft.1":
        _inspect_draft_timeline(root["timeline"])
        _inspect_draft_tracks(root["tracks"], root["soundSlots"])
        inspect_draft_core_references(root)
    return CoreInspection(original, "OSTF", version, song["title"], int(ppq))


_TRACK_FIELDS = frozenset("id name role instrument enabled clips trackType preferredView soundSource localizedNames drumKitId midi directions performanceRequirements".split())
_CLIP_FIELDS = frozenset("id name start duration enabled notes localizedNames midiEvents vocalPerformances".split())
_NOTE_FIELDS = frozenset("id start duration pitch soundSlotId velocity enabled releaseVelocity probability velocityDeviation pitchRole channel".split())


def _inspect_draft_tracks(tracks: list[object], sound_slots: list[object]) -> None:
    def invalid(path):
        return SdkError("SDK.INVALID_STRUCTURE", f"Invalid draft Score structure at {path}.")

    def valid_id(value):
        return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value) is not None

    def integer(value, minimum, maximum=MAX_SAFE_INTEGER):
        return type(value) is float and value.is_integer() and minimum <= value <= maximum

    def shape(value, fields):
        return isinstance(value, dict) and value.keys() <= fields

    slots = set()
    for index, slot in enumerate(sound_slots):
        identifier = slot.get("id") if isinstance(slot, dict) else None
        if not valid_id(identifier) or identifier in slots:
            raise invalid(f"/soundSlots/{index}/id")
        slots.add(identifier)
    for ti, track in enumerate(tracks):
        track_path = f"/tracks/{ti}"
        if (not shape(track, _TRACK_FIELDS) or not valid_id(track.get("id")) or not isinstance(track.get("name"), str)
                or not isinstance(track.get("clips"), list) or ("enabled" in track and type(track["enabled"]) is not bool)
                or ("trackType" in track and track["trackType"] not in ("melodic", "drum", "mixed"))
                or ("drumKitId" in track and (not valid_id(track["drumKitId"]) or track.get("trackType") == "melodic"))):
            raise invalid(track_path)
        for ci, clip in enumerate(track["clips"]):
            clip_path = f"{track_path}/clips/{ci}"
            if (not shape(clip, _CLIP_FIELDS) or not valid_id(clip.get("id")) or not integer(clip.get("start"), 0)
                    or not integer(clip.get("duration"), 1) or not isinstance(clip.get("notes"), list)
                    or ("enabled" in clip and type(clip["enabled"]) is not bool)
                    or ("midiEvents" in clip and not isinstance(clip["midiEvents"], list))
                    or ("vocalPerformances" in clip and (not isinstance(clip["vocalPerformances"], list) or not clip["vocalPerformances"]))):
                raise invalid(clip_path)
            for ni, note in enumerate(clip["notes"]):
                note_path = f"{clip_path}/notes/{ni}"
                if (not shape(note, _NOTE_FIELDS) or not valid_id(note.get("id")) or not integer(note.get("start"), -clip["start"])
                        or not integer(clip["start"] + note["start"], 0) or not integer(note.get("duration"), 1)
                        or ("pitch" in note) == ("soundSlotId" in note)
                        or ("pitch" in note and not integer(note["pitch"], 0, 127))
                        or ("soundSlotId" in note and (not valid_id(note["soundSlotId"]) or "pitchRole" in note))
                        or ("pitchRole" in note and note["pitchRole"] not in ("musical", "fixedTrigger"))
                        or ("enabled" in note and type(note["enabled"]) is not bool)
                        or ("velocity" in note and not integer(note["velocity"], 1, 127))
                        or ("releaseVelocity" in note and not integer(note["releaseVelocity"], 0, 127))
                        or ("channel" in note and not integer(note["channel"], 1, 16))
                        or ("probability" in note and (type(note["probability"]) is not float or not 0 <= note["probability"] <= 1))
                        or ("velocityDeviation" in note and (not integer(note["velocityDeviation"], -126, 126)
                            or "velocity" not in note or not integer(note["velocity"] + note["velocityDeviation"], 1, 127)))):
                    raise invalid(note_path)
                if "soundSlotId" in note and note["soundSlotId"] not in slots:
                    raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Undeclared Sound Slot at {note_path}/soundSlotId.")


def _inspect_draft_timeline(timeline: dict[str, object]) -> None:
    def invalid():
        return SdkError("SDK.INVALID_STRUCTURE", "Invalid draft Score Timeline entry.")

    def tick(value, minimum=0, maximum=MAX_SAFE_INTEGER):
        return type(value) is float and value.is_integer() and minimum <= value <= maximum

    def shape(value, required, optional=()):
        return isinstance(value, dict) and set(required) <= value.keys() <= set(required) | set(optional)

    if (not shape(timeline, ("sections", "tempoChanges", "meterChanges"), ("keyChanges", "duration", "barOrigin"))
            or any(key in timeline and not tick(timeline[key]) for key in ("duration", "barOrigin"))
            or ("keyChanges" in timeline and not isinstance(timeline["keyChanges"], list))):
        raise invalid()
    tempos, meters = timeline["tempoChanges"], timeline["meterChanges"]
    if not tempos or not meters:
        raise invalid()
    for tempo in tempos:
        if not shape(tempo, ("at", "bpm")) or not tick(tempo["at"]) or type(tempo["bpm"]) is not float or not 0 < tempo["bpm"] <= 1000:
            raise invalid()
    for meter in meters:
        if (not shape(meter, ("at", "numerator", "denominator"), ("beatGroups",)) or not tick(meter["at"])
                or not tick(meter["numerator"], 1, 64) or type(meter["denominator"]) is not float
                or meter["denominator"] not in (1, 2, 4, 8, 16, 32, 64)):
            raise invalid()
        if "beatGroups" in meter:
            groups = meter["beatGroups"]
            if not isinstance(groups, list) or not 1 <= len(groups) <= 64 or not all(tick(group, 1, 64) for group in groups) or sum(groups) != meter["numerator"]:
                raise invalid()
    for section in timeline["sections"]:
        if (not shape(section, ("id", "name", "start", "duration"), ("role", "localizedNames"))
                or any(not isinstance(section[key], str) or not section[key] for key in ("id", "name"))
                or not tick(section["start"]) or not tick(section["duration"], 1, MAX_SAFE_INTEGER - section["start"])
                or ("role" in section and not isinstance(section["role"], str))
                or ("localizedNames" in section and not isinstance(section["localizedNames"], dict))):
            raise invalid()


@dataclass(frozen=True, slots=True)
class CoreTitleEditPreview:
    original_identity: ArtifactIdentity
    result_identity: ArtifactIdentity
    previous_title: str
    next_title: str
    changed_pointers: tuple[Literal["/song/title"], ...]


def preview_core_title_edit(source: bytes | bytearray, title: str, max_byte_length: int) -> CoreTitleEditPreview:
    """Preview the exact standalone Core bytes that a title edit would produce."""
    _require_core_title(title)
    core = inspect_core(source, max_byte_length)
    result = _title_edited_bytes(core, title, max_byte_length)
    original_identity = core.original.identify()
    changed = result is not core.original
    result_identity = result.identify() if changed else original_identity
    return CoreTitleEditPreview(
        original_identity, result_identity, core.title, title, ("/song/title",) if changed else ())


def _require_core_title(title: str, field: str = "title") -> None:
    if not isinstance(title, str) or re.search(r"[\ud800-\udfff]", title):
        raise SdkError("SDK.INVALID_ARGUMENT", f"Expected a Unicode scalar string for the Core {field}.")


def _title_edited_bytes(core: CoreInspection, title: str, max_byte_length: int) -> ByteSequence:
    if title == core.title:
        return core.original
    if len(title) > max_byte_length:
        raise SdkError("SDK.RESOURCE_LIMIT", "Core title exceeds the byte limit.")
    return _replace_validated_nested_string(core.original.copy_bytes(), "song", "title", title, max_byte_length)


def replace_core_title(
    source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int,
) -> ByteSequence:
    """Produce a standalone Core revision with only the /song/title token changed."""
    return _replace_core_song_string(source, expected, "title", title, max_byte_length)


def replace_candidate_core_title(
    source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int,
) -> ByteSequence:
    """Produce a candidate Core revision with only the /song/title token changed."""
    return _replace_core_song_string(source, expected, "title", title, max_byte_length, version="6.0.0")


def set_candidate_core_subtitle(
    source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str | None, max_byte_length: int,
) -> ByteSequence:
    """Set the subtitle of a standalone candidate Core, or remove it with None."""
    return _replace_core_song_string(source, expected, "subtitle", "" if subtitle is None else subtitle, max_byte_length,
                                     action="remove" if subtitle is None else "set", version="6.0.0")


@dataclass(frozen=True, slots=True)
class CoreSubtitleEditPreview:
    original_identity: ArtifactIdentity
    result_identity: ArtifactIdentity
    previous_subtitle: str
    next_subtitle: str
    changed_pointers: tuple[Literal["/song/subtitle"], ...]


@dataclass(frozen=True, slots=True)
class CoreSubtitlePresenceEditPreview:
    original_identity: ArtifactIdentity
    result_identity: ArtifactIdentity
    previous_subtitle: str | None
    next_subtitle: str | None
    changed_pointers: tuple[Literal["/song/subtitle"], ...]


def preview_core_subtitle_edit(
    source: bytes | bytearray, subtitle: str, max_byte_length: int,
) -> CoreSubtitleEditPreview:
    """Preview replacement of an existing standalone Core subtitle."""
    return _preview_subtitle_change(source, subtitle, max_byte_length, "replace")


def preview_core_subtitle_addition(
    source: bytes | bytearray, subtitle: str, max_byte_length: int,
) -> CoreSubtitlePresenceEditPreview:
    """Preview insertion of a missing subtitle."""
    preview = _preview_subtitle_change(source, subtitle, max_byte_length, "add")
    return CoreSubtitlePresenceEditPreview(
        preview.original_identity, preview.result_identity, None, subtitle, preview.changed_pointers)


def preview_core_subtitle_removal(
    source: bytes | bytearray, max_byte_length: int,
) -> CoreSubtitlePresenceEditPreview:
    """Preview deletion of an existing subtitle."""
    preview = _preview_subtitle_change(source, "", max_byte_length, "remove")
    return CoreSubtitlePresenceEditPreview(
        preview.original_identity, preview.result_identity, preview.previous_subtitle, None, preview.changed_pointers)


def _preview_subtitle_change(
    source: bytes | bytearray, subtitle: str, max_byte_length: int, action: Literal["add", "replace", "remove"],
) -> CoreSubtitleEditPreview:
    _require_core_title(subtitle, "subtitle")
    core = inspect_core(source, max_byte_length)
    previous_subtitle, result = _subtitle_edited_bytes(core, subtitle, max_byte_length, action=action)
    original_identity = core.original.identify()
    changed = result is not core.original
    return CoreSubtitleEditPreview(
        original_identity, result.identify() if changed else original_identity,
        previous_subtitle, subtitle, ("/song/subtitle",) if changed else ())


def replace_core_subtitle(
    source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int,
) -> ByteSequence:
    """Replace an existing original-language subtitle in standalone Core."""
    return _replace_core_song_string(source, expected, "subtitle", subtitle, max_byte_length)


def add_core_subtitle(
    source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int,
) -> ByteSequence:
    """Insert an original-language subtitle when the field is absent."""
    return _replace_core_song_string(source, expected, "subtitle", subtitle, max_byte_length, action="add")


def remove_core_subtitle(
    source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int,
) -> ByteSequence:
    """Delete an existing original-language subtitle."""
    return _replace_core_song_string(source, expected, "subtitle", "", max_byte_length, action="remove")


def _replace_core_song_string(
    source: bytes | bytearray, expected: ArtifactIdentity, field: Literal["title", "subtitle"],
    value: str, max_byte_length: int, *, action: Literal["add", "replace", "remove", "set"] = "replace",
    version: Literal["5.4.0", "6.0.0"] = "5.4.0",
) -> ByteSequence:
    _require_core_title(value, field)
    original = ByteSequence.capture(source, max_byte_length)
    core = _inspect_core_value(original, parse_json(original.copy_bytes()), version)
    if (not isinstance(expected, ArtifactIdentity) or not isinstance(expected.sha256, str)
            or re.fullmatch(r"[0-9a-f]{64}", expected.sha256) is None
            or type(expected.byte_length) is not int or not 0 <= expected.byte_length <= MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a SHA-256 and byte length for the original Core.")
    if core.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", f"Original Core identity does not match the {field} edit.")
    if field == "title":
        result = _title_edited_bytes(core, value, max_byte_length)
    else:
        _, result = _subtitle_edited_bytes(core, value, max_byte_length, action=action)
    if version == "6.0.0" and result is not core.original:
        _require_candidate_metadata_extension_review(original.copy_bytes())
    return result


def _require_candidate_metadata_extension_review(data: bytes) -> None:
    root = parse_json(data)
    extensions = root.get("extensions") if isinstance(root, dict) else None
    if not isinstance(extensions, dict):
        return
    for extension in extensions.values():
        if not isinstance(extension, dict) or extension.get("status") != "current":
            continue
        dependencies = extension.get("dependencies")
        if isinstance(dependencies, dict) and dependencies.get("scope") == "document":
            raise SdkError("SDK.UNSUPPORTED_FORMAT",
                           "Candidate Score metadata edit requires review of a current document-dependent Core extension.")


def _subtitle_edited_bytes(
    core: CoreInspection, subtitle: str, max_byte_length: int,
    *, action: Literal["add", "replace", "remove", "set"] = "replace",
) -> tuple[str, ByteSequence]:
    data = core.original.copy_bytes()
    root = parse_json(data)
    song = root.get("song") if isinstance(root, dict) else None
    if action == "add" or (action == "set" and isinstance(song, dict) and "subtitle" not in song):
        if isinstance(song, dict) and "subtitle" in song:
            raise SdkError("SDK.INVALID_ARGUMENT", "Core already has a subtitle.")
        if len(subtitle) > max_byte_length:
            raise SdkError("SDK.RESOURCE_LIMIT", "Core subtitle exceeds the byte limit.")
        return "", _insert_validated_nested_string(data, "song", "title", "subtitle", subtitle, max_byte_length)
    if not isinstance(song, dict) or "subtitle" not in song:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Core subtitle edit requires an existing subtitle.")
    if not isinstance(song["subtitle"], str):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected song.subtitle to be a string.")
    previous_subtitle = song["subtitle"]
    if action == "remove":
        return previous_subtitle, _remove_validated_nested_string(data, "song", "subtitle", max_byte_length)
    if subtitle == previous_subtitle:
        return previous_subtitle, core.original
    if len(subtitle) > max_byte_length:
        raise SdkError("SDK.RESOURCE_LIMIT", "Core subtitle exceeds the byte limit.")
    return previous_subtitle, _replace_validated_nested_string(data, "song", "subtitle", subtitle, max_byte_length)


def _require_arrays(value: object, fields: tuple[str, ...]) -> None:
    if not isinstance(value, dict) or not all(isinstance(value.get(field), list) for field in fields):
        raise SdkError("SDK.INVALID_STRUCTURE", "A required Core collection is missing or is not an array.")
