"""Scoped semantic validation for Core song references."""

from dataclasses import dataclass, field
from math import isfinite
import re

from typing import Callable, Literal

from . import _require_count, ArtifactIdentity, ByteSequence, Diagnostic, MAX_SAFE_INTEGER, SdkError
from ._core import CoreInspection, _inspect_core_value, inspect_core
from ._core_references import (_inspect_notation, inspect_core_vocal_references, inspect_draft_entity_refs,
                               inspect_interchange, inspect_interchange_targets)
from ._json import parse_json


@dataclass(frozen=True, slots=True)
class CoreInterchangeInspection:
    core: CoreInspection
    required_resource_ids: tuple[str, ...]
    deferred_targets: tuple[str, ...]


def validate_core_interchange(source: bytes | bytearray, max_byte_length: int) -> CoreInterchangeInspection:
    """Validate Interchange references and declared digests without opening source URIs."""
    original = ByteSequence.capture(source, max_byte_length)
    root = _object(parse_json(original.copy_bytes()))
    core = _inspect_core_value(original, root)
    return CoreInterchangeInspection(core, tuple(sorted(inspect_interchange(root))), inspect_interchange_targets(root))


@dataclass(frozen=True, slots=True)
class CoreSongReferenceInspection:
    core: CoreInspection
    scope: str = field(default="core-song-references", init=False)


def _object(value: object) -> dict[str, object]:
    if not isinstance(value, dict):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Core reference owner or target object.")
    return value


def _index(values: object, spend: Callable[[], None] | None = None) -> set[str]:
    if not isinstance(values, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Core target array.")
    ids: set[str] = set()
    for value in values:
        if spend is not None:
            spend()
        identifier = _object(value).get("id")
        if not isinstance(identifier, str) or not identifier or identifier in ids:
            raise SdkError("SDK.INVALID_STRUCTURE", "Missing or ambiguous Core target ID.")
        ids.add(identifier)
    return ids


def _resolve(identifier: object, targets: set[str]) -> str:
    if not isinstance(identifier, str) or identifier not in targets:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Song reference does not point to a declared Core target.")
    return identifier


def validate_core_song_references(source: bytes | bytearray, max_byte_length: int) -> CoreSongReferenceInspection:
    """Validate Core song-to-melody and song-to-lyric-document references."""
    core = inspect_core(source, max_byte_length)
    root = _object(parse_json(core.original.copy_bytes()))
    _validate_song_reference_value(root)
    return CoreSongReferenceInspection(core)


@dataclass(frozen=True, slots=True)
class CoreVocalReferenceInspection:
    core: CoreInspection
    document_ids: tuple[str, ...]
    voice_ids: tuple[str, ...]
    scope: str = field(default="core-vocal-references", init=False)


def validate_core_vocal_references(source: bytes | bytearray, max_byte_length: int) -> CoreVocalReferenceInspection:
    """Validate Core lyric and voice references independently of Special Tracks."""
    original = ByteSequence.capture(source, max_byte_length)
    root = _object(parse_json(original.copy_bytes()))
    version = root.get("version")
    if version not in ("5.4.0", "6.0.0-draft.1", "6.0.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected Core 5.4.0, 6.0.0-draft.1 or 6.0.0.")
    core = _inspect_core_value(original, root, version)
    documents, voices = inspect_core_vocal_references(root)
    return CoreVocalReferenceInspection(core, tuple(documents), tuple(voices))


@dataclass(frozen=True, slots=True)
class CoreSpecialTrackReferenceInspection:
    core: CoreInspection
    scope: str = field(default="core-special-track-references", init=False)


def validate_core_special_track_references(source: bytes | bytearray, max_byte_length: int) -> CoreSpecialTrackReferenceInspection:
    """Validate local Special Tracks targets in a baseline Core."""
    core = inspect_core(source, max_byte_length)
    root = _object(parse_json(core.original.copy_bytes()))
    _inspect_core_special_track_references(root)
    return CoreSpecialTrackReferenceInspection(core)


def _inspect_core_special_track_references(root: dict[str, object]) -> None:
    if "specialTracks" not in root:
        return
    profile = _object(root["specialTracks"])
    tracks = profile.get("tracks")
    if profile.get("profileVersion") != "1.0.0" or not isinstance(tracks, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected Special Tracks 1.0.0 declarations.")
    special_ids = _index([profile, *tracks])
    documents, voices = inspect_core_vocal_references(root)

    def check_ids(values, path):
        if not isinstance(values, list):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Core declaration array.")
        owners = [_object(row) for row in values]
        for index, row in enumerate(owners):
            if isinstance(row.get("id"), str) and row["id"] in special_ids:
                raise SdkError("SDK.INVALID_STRUCTURE", f"Special Tracks ID collides with {path}/{index}/id.")
        return owners

    for field_name in ("soundSlots", "resources", "drumKits", "contributors", "takeGroups", "ensembleInteractions"):
        check_ids(root.get(field_name, []), f"/{field_name}")
    for owner, fields in (("timeline", ("sections", "keyChanges")), ("harmony", ("chords", "scales")),
                          ("lyrics", ("documents", "voices", "phrases", "units", "alignments")), ("midi", ("buses",)),
                          ("song", ("alternateTitles", "credits", "genres", "moods")), ("provenance", ("records",)),
                          ("presentation", ("roleDefinitions",)), ("phraseLibrary", ("templates", "instances")),
                          ("generation", ("processes",))):
        if owner in root:
            for field_name in fields:
                check_ids(_object(root[owner]).get(field_name, []), f"/{owner}/{field_name}")
    song = _object(root["song"])
    if "scale" in song:
        scale_id = _object(song["scale"]).get("id")
        if isinstance(scale_id, str) and scale_id in special_ids:
            raise SdkError("SDK.INVALID_STRUCTURE", "Special Tracks ID collides with /song/scale/id.")
    if "clipChoices" in root:
        groups = check_ids(_object(root["clipChoices"]).get("groups", []), "/clipChoices/groups")
        for index, group in enumerate(groups):
            check_ids(group.get("candidates", []), f"/clipChoices/groups/{index}/candidates")
    for ti, track in enumerate(check_ids(root["tracks"], "/tracks")):
        track_path = f"/tracks/{ti}"
        check_ids(track.get("directions", []), f"{track_path}/directions")
        for ci, clip in enumerate(check_ids(track["clips"], f"{track_path}/clips")):
            clip_path = f"{track_path}/clips/{ci}"
            for field_name in ("notes", "midiEvents"):
                check_ids(clip.get(field_name, []), f"{clip_path}/{field_name}")
            performances = check_ids(clip.get("vocalPerformances", []), f"{clip_path}/vocalPerformances")
            for pi, performance in enumerate(performances):
                for field_name in ("phonemeEvents", "pitchCurves", "expressionCurves", "techniques", "breathEvents"):
                    check_ids(performance.get(field_name, []), f"{clip_path}/vocalPerformances/{pi}/{field_name}")
    for index, plan in enumerate(check_ids(root.get("performancePlans", []), "/performancePlans")):
        check_ids(plan.get("visits", []), f"/performancePlans/{index}/visits")
    vocal_tracks = {row["id"] for row in tracks if row.get("kind") == "vocal"}
    declared_voices: set[str] = set()

    def require_targets(values, accepts, field_name):
        if (not isinstance(values, list) or not values or any(not isinstance(item, str) or not item for item in values)
                or len(set(values)) != len(values)):
            raise SdkError("SDK.INVALID_STRUCTURE", f"Invalid Special Tracks {field_name} list.")
        if not all(accepts(item) for item in values):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Unresolved Special Tracks {field_name} target.")

    for row in tracks:
        kind = row.get("kind")
        if kind == "lyrics":
            document_id = row.get("documentId")
            if not isinstance(document_id, str) or document_id not in documents:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "Special Tracks lyric document does not resolve.")
            if "voiceIds" in row:
                require_targets(row["voiceIds"], lambda identifier: voices.get(identifier, {}).get("documentId") == document_id,
                                "voiceIds")
        elif kind == "vocal":
            voice_id = row.get("voiceId")
            if not isinstance(voice_id, str) or voice_id not in voices:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "Special Tracks vocal Voice does not resolve.")
            if voice_id in declared_voices:
                raise SdkError("SDK.INVALID_STRUCTURE", "Voice has multiple Vocal declarations.")
            declared_voices.add(voice_id)
        elif kind == "chorus":
            require_targets(row.get("memberTrackIds"), vocal_tracks.__contains__, "memberTrackIds")
        else:
            raise SdkError("SDK.INVALID_STRUCTURE", "Unknown Special Tracks declaration kind.")


def inspect_native_core_draft(source: bytes | bytearray, max_byte_length: int) -> CoreInspection:
    """Inspect draft Core metadata and Song references, retaining exact input bytes."""
    return _inspect_native_core_version(source, max_byte_length, "6.0.0-draft.1")


def inspect_native_core_candidate(source: bytes | bytearray, max_byte_length: int) -> CoreInspection:
    """Inspect candidate Core metadata and Song references, retaining exact input bytes."""
    return _inspect_native_core_version(source, max_byte_length, "6.0.0")


def _inspect_native_core_version(source: bytes | bytearray, max_byte_length: int, version: str) -> CoreInspection:
    original = ByteSequence.capture(source, max_byte_length)
    root = _object(parse_json(original.copy_bytes()))
    return _inspect_native_core_value(original, root, version)


def _inspect_edition_core(original: ByteSequence) -> CoreInspection:
    root = _object(parse_json(original.copy_bytes()))
    if root.get("version") == "6.0.0":
        return _inspect_native_core_value(original, root, "6.0.0")
    if root.get("version") == "5.4.0":
        return _inspect_core_value(original, root, "5.4.0")
    if not isinstance(root.get("version"), str):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Core version string.")
    raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0 or 6.0.0.")


def _inspect_native_core_value(original: ByteSequence, root: dict, version: str) -> CoreInspection:
    inspection = _inspect_core_value(original, root, version)
    _validate_song_reference_value(root)
    if version == "6.0.0":
        if "specialTracks" in root:
            _inspect_core_special_track_references(root)
        else:
            inspect_core_vocal_references(root)
        inspect_interchange(root)
        inspect_draft_entity_refs(root)
        if "notation" in root:
            _inspect_notation(root)
    return inspection


@dataclass(frozen=True, slots=True)
class CoreResourceStructureDiagnostic:
    pointer: str
    keyword: str


@dataclass(frozen=True, slots=True)
class CoreResourceStructureInspection:
    core: CoreInspection
    diagnostics: tuple[CoreResourceStructureDiagnostic, ...]
    scope: str = field(default="core-resource-structure", init=False)


def _core_resource_declarations(rows: list) -> dict[str, dict]:
    problems = _inspect_resource_rows(rows, "core")
    if problems:
        raise SdkError("SDK.INVALID_STRUCTURE", f"Invalid Core resource at {problems[0].pointer}: {problems[0].keyword}.")
    by_id = {row["id"]: row for row in rows}
    if len(rows) != len(by_id):
        raise SdkError("SDK.INVALID_STRUCTURE", "Ambiguous Core resource ID.")
    return by_id


def inspect_supplied_core_resource(
    source: bytes | bytearray, resource_id: str, supplied: bytes | bytearray, max_score_bytes: int, max_resource_bytes: int,
) -> dict[str, object]:
    """Match host-supplied bytes to one standalone Core resource without opening its URI."""
    score = ByteSequence.capture(source, max_score_bytes)
    root = _object(parse_json(score.copy_bytes()))
    if root.get("version") not in ("5.4.0", "6.0.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected standalone OSTF Core 5.4.0 or 6.0.0.")
    _inspect_core_value(score, root, root["version"])
    declarations = _core_resource_declarations(root["resources"])
    if not isinstance(resource_id, str) or resource_id not in declarations:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a declared Core resource ID.")
    declaration = declarations[resource_id]
    declared_sha256 = declaration.get("sha256")
    captured = ByteSequence.capture(supplied, max_resource_bytes)
    identity = captured.identify()
    if declared_sha256 is not None and identity.sha256 != declared_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Supplied bytes differ from the declared Core resource SHA-256.")
    return {"resourceId": resource_id, "uri": declaration["uri"], "kind": declaration["kind"],
            "declaredSha256": declared_sha256, "scoreIdentity": score.identify().as_dict(),
            "identity": identity.as_dict(), "bytes": captured}


def validate_core_resource_structure(source: bytes | bytearray, max_byte_length: int) -> CoreResourceStructureInspection:
    """Report structural findings for the pinned Core 5.4 resource rows."""
    original = ByteSequence.capture(source, max_byte_length)
    root = _object(parse_json(original.copy_bytes()))
    core = _inspect_core_value(original, root)
    return _inspect_core_resource_structure(core, root["resources"])


def _inspect_core_resource_structure(core: CoreInspection, resources=None) -> CoreResourceStructureInspection:
    if resources is None:
        resources = _object(parse_json(core.original.copy_bytes()))["resources"]
    return CoreResourceStructureInspection(core, _inspect_resource_rows(resources, "core"))


_RESOURCE_ROW_KINDS = {
    "core": ("audio", "midi", "text", "other"),
    "dsp": ("coefficients", "state", "evidence", "other"),
    "expression": ("vocabulary", "calibration", "mapping", "evidence", "other"),
    "reproducibility": ("source", "reference", "output", "recipe", "state", "environment", "evidence", "document", "other"),
    "generation": ("snapshot-project", "engine-state", "parameters", "evidence", "other"),
}


def _structure_keys(value: dict) -> list[str]:
    return sorted(value, key=lambda key: key.encode("utf-16-be", errors="surrogatepass"))


def _pointer_field(key: str) -> str:
    return key.replace("~", "~0").replace("/", "~1")


def _report_closed_fields(value: dict, fields: tuple[str, ...], path: str, report: Callable[[str, str], None]) -> None:
    for key in _structure_keys(value):
        if key not in fields:
            report(f"{path}/{_pointer_field(key)}", "additionalProperties")
    for key in fields:
        if key not in value:
            report(f"{path}/{key}", "required")


def _inspect_decoded_audio(value: dict, path: str, report: Callable[[str, str], None]) -> None:
    fields = ("sampleRateHz", "audioChannels", "frameCount", "sampleConvention", "decoderDescription")
    _report_closed_fields(value, fields, path, report)
    for key, maximum in (("sampleRateHz", 768000), ("frameCount", MAX_SAFE_INTEGER)):
        if key not in value:
            continue
        item = value[key]
        if type(item) is not float or not item.is_integer():
            report(f"{path}/{key}", "type")
        elif item < 1:
            report(f"{path}/{key}", "minimum")
        elif item > maximum:
            report(f"{path}/{key}", "maximum")
    if "audioChannels" in value and (type(value["audioChannels"]) is not float or value["audioChannels"] not in (1, 2)):
        report(f"{path}/audioChannels", "enum")
    if "sampleConvention" in value and value["sampleConvention"] != "normalized-linear-amplitude":
        report(f"{path}/sampleConvention", "const")
    if "decoderDescription" in value:
        if not isinstance(value["decoderDescription"], str):
            report(f"{path}/decoderDescription", "type")
        elif not value["decoderDescription"]:
            report(f"{path}/decoderDescription", "minLength")


def _inspect_extensions(value: dict, path: str, report: Callable[[str, str], None]) -> None:
    for name in _structure_keys(value):
        entry_path = f"{path}/{_pointer_field(name)}"
        if not re.fullmatch(r"[a-z][a-z0-9-]*(?:\.[a-z0-9-]+)+", name):
            report(entry_path, "propertyNames")
        entry = value[name]
        if not isinstance(entry, dict):
            report(entry_path, "type")
            continue
        _report_closed_fields(entry, ("version", "data"), entry_path, report)
        if "version" in entry:
            if not isinstance(entry["version"], str):
                report(f"{entry_path}/version", "type")
            elif not entry["version"]:
                report(f"{entry_path}/version", "minLength")
        if "data" in entry and not isinstance(entry["data"], dict):
            report(f"{entry_path}/data", "type")


_MANIFEST_ASSET_FIELDS = {
    "assets": (("id", "path", "purpose", "sha256", "mediaType", "sizeBytes"), ("license", "copyright")),
    "bindings": (("documentPath", "resourceId", "assetId", "resourceKind"), ()),
    "externalAssets": (("id", "uri", "purpose", "onMissing", "authorizationRequired"), ("sha256",)),
}


def _inspect_manifest_asset_structure(manifest: dict) -> tuple[CoreResourceStructureDiagnostic, ...]:
    diagnostics: list[CoreResourceStructureDiagnostic] = []

    def report(pointer: str, keyword: str) -> None:
        diagnostics.append(CoreResourceStructureDiagnostic(pointer, keyword))

    for section, (required, optional) in _MANIFEST_ASSET_FIELDS.items():
        if section == "externalAssets" and section not in manifest:
            continue
        path = f"/{section}"
        rows = manifest.get(section)
        if not isinstance(rows, list):
            report(path, "type" if section in manifest else "required")
            continue
        fields = required + optional
        for index, row in enumerate(rows):
            base = f"{path}/{index}"
            if not isinstance(row, dict):
                report(base, "type")
                continue
            for key in _structure_keys(row):
                if key not in fields:
                    report(f"{base}/{_pointer_field(key)}", "additionalProperties")
            for key in fields:
                pointer = f"{base}/{key}"
                if key not in row:
                    if key in required:
                        report(pointer, "required")
                    continue
                value = row[key]
                if key == "authorizationRequired":
                    if value is not True:
                        report(pointer, "const")
                elif key == "sizeBytes":
                    if type(value) is not float or not value.is_integer():
                        report(pointer, "type")
                    elif value < 0:
                        report(pointer, "minimum")
                elif not isinstance(value, str):
                    report(pointer, "type")
                elif key in ("path", "documentPath"):
                    if not value:
                        report(pointer, "minLength")
                    elif len(value) > 1024:
                        report(pointer, "maxLength")
                    elif not re.fullmatch(r"(?!/)(?!.*(?:^|/)\.\.?/)(?!.*\\)(?!.*://)[^\x00-\x1f\x7f]+", value):
                        report(pointer, "pattern")
                elif key in ("id", "resourceId", "assetId") and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value):
                    report(pointer, "pattern")
                elif key == "sha256" and not re.fullmatch(r"[a-f0-9]{64}", value):
                    report(pointer, "pattern")
                elif key == "uri" and not value.startswith("https://"):
                    report(pointer, "pattern")
                elif key == "mediaType" and len(value) < 3:
                    report(pointer, "minLength")
                elif key == "purpose" and section == "externalAssets" and not value:
                    report(pointer, "minLength")
                elif key == "purpose" and section == "assets" and value not in (
                    "audioSource", "pluginState", "midi", "preset", "scoreAttachment", "other",
                ):
                    report(pointer, "enum")
                elif key == "onMissing" and value not in ("warn", "fail"):
                    report(pointer, "enum")
                elif key == "resourceKind" and value not in (
                    "coreResource", "productionAsset", "generationResource", "expressionResource",
                    "dspResource", "reproducibilityResource",
                ):
                    report(pointer, "enum")
    return tuple(diagnostics)


_MANIFEST_SCORE_VERSIONS = ("4.3.0", "5.0.0", "5.1.0", "5.2.0", "5.3.0", "5.4.0")
_MANIFEST_DOCUMENT_ROLES = ("productionSession", "distributedSession", "supplement", "metadata",
                            "generation", "expression", "dsp", "reproducibility")
_MANIFEST_COMPANIONS = (
    ("generation", "OSTF-Generative-Music", "generationResource", ("5.3.0", "5.4.0")),
    ("expression", "OSTF-Musical-Expression", "expressionResource", ("5.4.0",)),
    ("dsp", "OSTF-Portable-DSP", "dspResource", ("5.4.0",)),
    ("reproducibility", "OSTF-Reproducibility", "reproducibilityResource", ("5.4.0",)),
)


def _inspect_manifest_companions(manifest: dict, score_version: object, report: Callable[[str, str], None]) -> None:
    documents = manifest.get("documents")
    bindings = manifest.get("bindings")
    counts: dict[str, int] = {}
    for index, row in enumerate(documents if isinstance(documents, list) else []):
        if not isinstance(row, dict):
            continue
        path = f"/documents/{index}"
        by_role = next((rule for rule in _MANIFEST_COMPANIONS if rule[0] == row.get("role")), None)
        by_family = next((rule for rule in _MANIFEST_COMPANIONS if rule[1] == row.get("family")), None)
        if by_role is not None:
            role, family, _, scores = by_role
            counts[role] = counts.get(role, 0) + 1
            if counts[role] > 1:
                report(f"{path}/role", "maxContains")
            if score_version not in scores:
                report(f"{path}/role", "not")
            if "family" in row and row["family"] != family:
                report(f"{path}/family", "const")
        expected = by_role or by_family
        if expected is not None and "version" in row:
            versions = ("1.0.0", "1.1.0") if expected[0] == "generation" else ("1.0.0",)
            if expected[0] == "generation" and by_role is not None and score_version in by_role[3]:
                versions = ("1.1.0",) if score_version == "5.4.0" else ("1.0.0",)
            if row["version"] not in versions:
                report(f"{path}/version", "enum" if len(versions) > 1 else "const")
        family = row.get("family")
        exchange = family == "OSTF-Generation-Exchange"
        supplement = exchange or family in ("OSTF-Implementation-Profile", "OSTF-Lite", "OSTF-Efficient-Exchange")
        role = None
        if by_family is not None:
            role = by_family[0]
        elif supplement:
            role = "supplement"
        elif family == "OSTF-Production-Session":
            role = "productionSession"
        elif isinstance(family, str) and re.fullmatch(r"OSTF-Distributed-Session-0\.[2-7]", family):
            role = "distributedSession"
        if role is not None and "role" in row and row["role"] != role:
            report(f"{path}/role", "const")
        versions = ("1.0.0", "1.1.0") if exchange else ("1.0.0",)
        if supplement and "version" in row and row["version"] not in versions:
            report(f"{path}/version", "enum" if exchange else "const")
    for index, row in enumerate(bindings if isinstance(bindings, list) else []):
        if not isinstance(row, dict):
            continue
        rule = next((item for item in _MANIFEST_COMPANIONS if item[2] == row.get("resourceKind")), None)
        if rule is None:
            continue
        path = f"/bindings/{index}/resourceKind"
        if score_version not in rule[3]:
            report(path, "not")
        if isinstance(documents, list) and rule[0] not in counts:
            report(path, "contains")


def _inspect_manifest_structure(manifest: dict) -> tuple[CoreResourceStructureDiagnostic, ...]:
    diagnostics: list[CoreResourceStructureDiagnostic] = []

    def report(pointer: str, keyword: str) -> None:
        diagnostics.append(CoreResourceStructureDiagnostic(pointer, keyword))

    required = ("packageFormat", "packageVersion", "projectId", "title", "score", "documents", "assets", "bindings")
    optional = ("externalAssets", "metadata", "extensions")
    for key in _structure_keys(manifest):
        if key not in required + optional:
            report(f"/{_pointer_field(key)}", "additionalProperties")
    for key in required[:6]:
        if key not in manifest:
            report(f"/{key}", "required")
    for key in ("metadata", "extensions"):
        if key in manifest and not isinstance(manifest[key], dict):
            report(f"/{key}", "type")
    for key in ("projectId", "title"):
        if key not in manifest:
            continue
        value = manifest[key]
        if not isinstance(value, str):
            report(f"/{key}", "type")
        elif key == "title" and not value:
            report("/title", "minLength")
        elif key == "projectId" and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value):
            report("/projectId", "pattern")
    score = manifest.get("score")
    score_version = score.get("version") if isinstance(score, dict) else None
    if "score" in manifest:
        if not isinstance(score, dict):
            report("/score", "type")
        else:
            _inspect_manifest_descriptor(score, "/score", ("path", "format", "version", "sha256"), (), report)
            if "format" in score and score["format"] != "OSTF":
                report("/score/format", "const")
            if "version" in score and score_version not in _MANIFEST_SCORE_VERSIONS:
                report("/score/version", "enum")
    if "documents" in manifest:
        documents = manifest["documents"]
        if not isinstance(documents, list):
            report("/documents", "type")
        else:
            for index, row in enumerate(documents):
                path = f"/documents/{index}"
                if not isinstance(row, dict):
                    report(path, "type")
                    continue
                _inspect_manifest_descriptor(row, path, ("id", "role", "path", "family", "version", "sha256"),
                                             ("required",), report)
                role = row.get("role")
                if "role" in row and role not in _MANIFEST_DOCUMENT_ROLES:
                    report(f"{path}/role", "enum")
                if score_version not in _MANIFEST_SCORE_VERSIONS or role not in ("productionSession", "distributedSession"):
                    continue
                revision = f"0.{_MANIFEST_SCORE_VERSIONS.index(score_version) + 2}"
                production = role == "productionSession"
                family = "OSTF-Production-Session" if production else f"OSTF-Distributed-Session-{revision}"
                if "family" in row and row["family"] != family:
                    report(f"{path}/family", "const")
                if "version" in row and row["version"] != (f"{revision}.0" if production else revision):
                    report(f"{path}/version", "const")
    _inspect_manifest_companions(manifest, score_version, report)
    return tuple(diagnostics) + _inspect_manifest_asset_structure(manifest)


def _inspect_manifest_descriptor(row: dict, path: str, required: tuple[str, ...], optional: tuple[str, ...],
                                 report: Callable[[str, str], None]) -> None:
    for key in _structure_keys(row):
        if key not in required + optional:
            report(f"{path}/{_pointer_field(key)}", "additionalProperties")
    for key in required:
        pointer = f"{path}/{key}"
        if key not in row:
            report(pointer, "required")
            continue
        if key in ("format", "role") or (key == "version" and path == "/score"):
            continue
        value = row[key]
        if not isinstance(value, str):
            report(pointer, "type")
        elif key in ("family", "version", "path") and not value:
            report(pointer, "minLength")
        elif key == "path" and len(value) > 1024:
            report(pointer, "maxLength")
        elif key == "path" and not re.fullmatch(r"(?!/)(?!.*(?:^|/)\.\.?/)(?!.*\\)(?!.*://)[^\x00-\x1f\x7f]+", value):
            report(pointer, "pattern")
        elif key == "id" and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value):
            report(pointer, "pattern")
        elif key == "sha256" and not re.fullmatch(r"[a-f0-9]{64}", value):
            report(pointer, "pattern")
    if "required" in optional and "required" in row and not isinstance(row["required"], bool):
        report(f"{path}/required", "type")


def _inspect_production_asset_rows(assets: list) -> tuple[CoreResourceStructureDiagnostic, ...]:
    diagnostics: list[CoreResourceStructureDiagnostic] = []
    required = ("id", "purpose", "uri", "sha256")
    audio_fields = ("sampleRateHz", "frameCount", "audioChannels")
    allowed = required + ("mediaType", "byteLength") + audio_fields

    def report(pointer: str, keyword: str) -> None:
        diagnostics.append(CoreResourceStructureDiagnostic(pointer, keyword))

    for index, row in enumerate(assets):
        path = f"/assets/{index}"
        if not isinstance(row, dict):
            report(path, "type")
            continue
        for key in _structure_keys(row):
            if key not in allowed:
                report(f"{path}/{_pointer_field(key)}", "additionalProperties")
        audio = row.get("purpose") == "audioSource"
        for key in (required + audio_fields + ("mediaType",) if audio else required):
            if key not in row:
                report(f"{path}/{key}", "required")
        for key in allowed:
            if key not in row:
                continue
            pointer = f"{path}/{key}"
            value = row[key]
            if key in audio_fields and not audio:
                report(pointer, "not")
            if key == "byteLength" or key in audio_fields:
                if type(value) is not float or not value.is_integer():
                    report(pointer, "type")
                elif key == "audioChannels":
                    if value not in (1, 2):
                        report(pointer, "enum")
                elif value < (0 if key == "byteLength" else 1):
                    report(pointer, "minimum")
                elif (key == "sampleRateHz" and value > 768000) or (key == "frameCount" and value > MAX_SAFE_INTEGER):
                    report(pointer, "maximum")
            elif not isinstance(value, str):
                report(pointer, "type")
            elif key == "purpose" and value not in ("pluginState", "renderedAudio", "other", "audioSource"):
                report(pointer, "enum")
            elif key in ("id", "uri", "mediaType") and not value:
                report(pointer, "minLength")
            elif key == "id" and re.search(r"[\t-\r \u00a0\u1680\u2000-\u200a\u2028\u2029\u202f\u205f\u3000\ufeff]", value):
                report(pointer, "pattern")
            elif key == "sha256" and not re.fullmatch(r"[0-9a-f]{64}", value):
                report(pointer, "pattern")
    return tuple(diagnostics)


def _inspect_resource_rows(
    resources, family: Literal["core", "dsp", "expression", "reproducibility", "generation"],
) -> tuple[CoreResourceStructureDiagnostic, ...]:
    diagnostics: list[CoreResourceStructureDiagnostic] = []
    required = ("id", "kind", "uri") if family == "core" else ("id", "kind", "uri", "sha256", "byteLength", "mediaType")
    fields = required + (("name", "sha256") if family == "core" else ("description",))
    if family in ("generation", "reproducibility"):
        fields += ("extensions",)
    if family == "reproducibility":
        fields += ("dependencies", "decodedAudio")
    kinds = _RESOURCE_ROW_KINDS[family]

    def report(pointer: str, keyword: str) -> None:
        diagnostics.append(CoreResourceStructureDiagnostic(pointer, keyword))

    for index, row in enumerate(resources):
        pointer = f"/resources/{index}"
        if not isinstance(row, dict):
            report(pointer, "type")
            continue
        for key in _structure_keys(row):
            if key not in fields:
                report(f"{pointer}/{_pointer_field(key)}", "additionalProperties")
        for key in fields:
            path = f"{pointer}/{key}"
            if key not in row:
                if key in required:
                    report(path, "required")
                continue
            item = row[key]
            if key == "byteLength":
                if type(item) is not float or not item.is_integer():
                    report(path, "type")
                elif item < 0:
                    report(path, "minimum")
                elif item > MAX_SAFE_INTEGER:
                    report(path, "maximum")
            elif key in ("decodedAudio", "extensions"):
                if not isinstance(item, dict):
                    report(path, "type")
                elif key == "decodedAudio":
                    _inspect_decoded_audio(item, path, report)
                else:
                    _inspect_extensions(item, path, report)
            elif key == "dependencies":
                if not isinstance(item, list):
                    report(path, "type")
                else:
                    ids = [value for value in item if isinstance(value, str)]
                    if len(set(ids)) != len(ids):
                        report(path, "uniqueItems")
                    for position, value in enumerate(item):
                        if not isinstance(value, str):
                            report(f"{path}/{position}", "type")
                        elif not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value):
                            report(f"{path}/{position}", "pattern")
            elif not isinstance(item, str):
                report(path, "type")
            elif key == "id" and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", item):
                report(path, "pattern")
            elif key == "kind" and item not in kinds:
                report(path, "enum")
            elif key in ("uri", "mediaType") and not item:
                report(path, "minLength")
            elif key == "description" and family in ("generation", "reproducibility") and not item:
                report(path, "minLength")
            elif key == "sha256" and not re.fullmatch(r"[0-9a-f]{64}", item):
                report(path, "pattern")
            if (key == "mediaType" and family == "generation" and row.get("kind") == "snapshot-project"
                    and item != "application/vnd.ostf-project+zip"):
                report(path, "const")
    return tuple(diagnostics)


def _validate_song_reference_value(root: dict[str, object]) -> None:
    song = _object(root.get("song"))
    tracks = _index(root.get("tracks"))
    documents = _index(_object(root.get("lyrics")).get("documents"))
    primary = _resolve(song["primaryMelodyTrackId"], tracks) if "primaryMelodyTrackId" in song else None
    if "melodyTrackIds" in song:
        raw_ids = song["melodyTrackIds"]
        if not isinstance(raw_ids, list):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected a melody track ID array.")
        ids = [_resolve(identifier, tracks) for identifier in raw_ids]
        if len(set(ids)) != len(ids) or (primary is not None and primary not in ids):
            raise SdkError("SDK.INVALID_STRUCTURE", "Duplicate melody track ID or primary track absent from the melody list.")
    if "primaryLyricDocumentId" in song:
        _resolve(song["primaryLyricDocumentId"], documents)


@dataclass(frozen=True, slots=True)
class CoreMigrationResource:
    pointer: str
    id: str | None
    kind: str | None
    uri: str | None
    sha256: str | None


@dataclass(frozen=True, slots=True)
class CoreMigrationBlocker:
    code: str
    pointer: str | None = None


@dataclass(frozen=True, slots=True)
class CoreMigrationSource:
    original: ByteSequence
    identity: ArtifactIdentity
    format: str
    version: str
    inventory_status: str
    inspection: CoreInspection | None
    song_reference_diagnostic: Diagnostic | None
    resources: tuple[CoreMigrationResource, ...]
    blockers: tuple[CoreMigrationBlocker, ...]
    special_track_diagnostic: Diagnostic | None = None


def inspect_core_migration_source(source: bytes | bytearray, max_byte_length: int) -> CoreMigrationSource:
    """Preserve standalone Core bytes and inspect version, resources and supported references."""
    original = ByteSequence.capture(source, max_byte_length)
    root = _object(parse_json(original.copy_bytes()))
    version = root.get("version")
    if root.get("format") != "OSTF" or not isinstance(version, str) or not version:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a standalone OSTF version declaration.")
    inspection = _inspect_core_value(original, root) if version == "5.4.0" else None
    resources = []
    blockers = []
    declared = root.get("resources")
    for i, raw in enumerate(declared if isinstance(declared, list) else []):
        entry = _object(raw)
        pointer = f"/resources/{i}"
        parts = (entry.get(key) for key in ("id", "kind", "uri", "sha256"))
        resources.append(CoreMigrationResource(pointer, *(value if isinstance(value, str) else None for value in parts)))
        blockers.append(CoreMigrationBlocker("standalone-resource-unverified", pointer))
    diagnostic = None
    special_track_diagnostic = None
    if inspection is not None:
        blockers.extend(_core_take_migration_blockers(root))
        try:
            _validate_song_reference_value(root)
        except SdkError as error:
            diagnostic = error.diagnostic
            blockers.append(CoreMigrationBlocker("song-references-unverified", "/song"))
        try:
            if "specialTracks" in root:
                _inspect_core_special_track_references(root)
            else:
                inspect_core_vocal_references(root)
        except SdkError as error:
            if "specialTracks" in root:
                special_track_diagnostic = error.diagnostic
                blockers.append(CoreMigrationBlocker("special-track-references-unverified", "/specialTracks"))
            else:
                blockers.append(CoreMigrationBlocker("vocal-references-unverified", error.pointer or ""))
    else:
        blockers.append(CoreMigrationBlocker("source-version-unsupported", "/version"))
    blockers.append(CoreMigrationBlocker("target-format-not-finalized"))
    return CoreMigrationSource(
        original, original.identify(), "OSTF", version, "core-metadata" if inspection is not None else "declared-only",
        inspection, diagnostic, tuple(resources), tuple(blockers), special_track_diagnostic,
    )

TakeSelectionDiagnosticCode = Literal[
    "invalid-history-sequence", "invalid-history-comp-id", "invalid-live-policy",
    "duplicate-live-comp", "unresolved-live-comp", "invalid-live-weight", "zero-live-weight",
]


def _inspect_saved_take_selection(
    group: dict[str, object], has_comp: Callable[[str], bool], spend: Callable[[], None] | None = None,
    audit: Callable[[TakeSelectionDiagnosticCode, str], None] | None = None,
) -> tuple[str, dict[str, float]]:
    def issue(code: TakeSelectionDiagnosticCode, pointer: str) -> None:
        if audit is None:
            raise SdkError("SDK.INVALID_STRUCTURE", f"Take selection {code} at {pointer}.")
        audit(code, pointer)

    history = group.get("takeSelectionHistory", [])
    if not isinstance(history, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Take selection history array.")
    previous = -1.0
    for i, value in enumerate(history):
        if spend is not None:
            spend()
        entry = _object(value)
        sequence, comp_id = entry.get("sequence"), entry.get("compId")
        if (not isinstance(sequence, float) or not sequence.is_integer()
                or not 0 <= sequence <= MAX_SAFE_INTEGER or sequence <= previous):
            issue("invalid-history-sequence", f"/takeSelectionHistory/{i}/sequence")
        else:
            previous = sequence
        if "compId" not in entry or (comp_id is not None and (not isinstance(comp_id, str) or not comp_id)):
            issue("invalid-history-comp-id", f"/takeSelectionHistory/{i}/compId")

    policy = _object(group.get("liveSelection", {"mode": "fixed"}))
    mode = policy.get("mode")
    candidates: dict[str, float] = {}
    if mode == "fixed" or mode == "manual":
        if "candidates" in policy:
            issue("invalid-live-policy", "/liveSelection/candidates")
        return mode, candidates
    if mode != "cycle" and mode != "random" and mode != "weighted":
        issue("invalid-live-policy", "/liveSelection/mode")
        return "fixed", candidates
    raw = policy.get("candidates")
    if not isinstance(raw, list) or not raw:
        issue("invalid-live-policy", "/liveSelection/candidates")
        return mode, candidates
    seen: set[str] = set()
    for i, value in enumerate(raw):
        if spend is not None:
            spend()
        entry = _object(value)
        path = f"/liveSelection/candidates/{i}"
        identifier = entry.get("compId")
        if not isinstance(identifier, str) or not has_comp(identifier):
            issue("unresolved-live-comp", path + "/compId")
            continue
        if identifier in seen:
            issue("duplicate-live-comp", path + "/compId")
            continue
        seen.add(identifier)
        weight = entry.get("weight") if mode == "weighted" else 1.0
        if (not isinstance(weight, float) or not isfinite(weight) or weight < 0
                or (mode != "weighted" and "weight" in entry)):
            issue("invalid-live-weight", path + "/weight")
            continue
        candidates[identifier] = weight
    if mode == "weighted" and len(candidates) == len(raw) and not any(weight > 0 for weight in candidates.values()):
        issue("zero-live-weight", "/liveSelection/candidates")
    return mode, candidates


TakeGroupReferenceCode = Literal[
    "duplicate-section-id", "unresolved-section-anchor", "section-anchor-outside-group",
    "invalid-section-anchor-range", "duplicate-take-id", "unresolved-parent-take", "cyclic-parent-take",
]
_ReferenceAudit = Callable[[TakeGroupReferenceCode, str], None]


def _reference_issue(audit: _ReferenceAudit | None, code: TakeGroupReferenceCode, pointer: str) -> None:
    if audit is None:
        raise SdkError("SDK.INVALID_STRUCTURE", f"Take Group {code} at {pointer}.")
    audit(code, pointer)


def _take_range(start: object, duration: object) -> tuple[int, int] | None:
    if (not isinstance(start, float) or not start.is_integer() or not 0 <= start <= MAX_SAFE_INTEGER
            or not isinstance(duration, float) or not duration.is_integer() or not 1 <= duration <= MAX_SAFE_INTEGER - int(start)):
        return None
    return int(start), int(start) + int(duration)


def _take_group_anchor_check(
    score: dict[str, object], spend: Callable[[], None],
) -> Callable[[dict[str, object], tuple[int, int] | None, _ReferenceAudit | None], None]:
    sections: dict[str, dict[str, object] | None] | None = None

    def check(group: dict[str, object], bounds: tuple[int, int] | None, audit: _ReferenceAudit | None) -> None:
        nonlocal sections
        if "sectionId" not in group:
            return
        if sections is None:
            sections = {}
            values = _object(score.get("timeline")).get("sections")
            if not isinstance(values, list):
                raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Section array.")
            for value in values:
                spend()
                section = _object(value)
                identifier = section.get("id")
                if not isinstance(identifier, str) or not identifier:
                    raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Section ID.")
                sections[identifier] = None if identifier in sections else section
        identifier = group["sectionId"]
        if not isinstance(identifier, str) or identifier not in sections:
            _reference_issue(audit, "unresolved-section-anchor", "/sectionId")
            return
        section = sections[identifier]
        if section is None:
            _reference_issue(audit, "duplicate-section-id", "/sectionId")
            return
        section_range = _take_range(section.get("start"), section.get("duration"))
        group_range = bounds if bounds is not None else _take_range(group.get("startTick"), group.get("durationTicks"))
        if section_range is None or group_range is None:
            _reference_issue(audit, "invalid-section-anchor-range", "/sectionId")
            return
        if section_range[0] >= group_range[1] or section_range[1] <= group_range[0]:
            _reference_issue(audit, "section-anchor-outside-group", "/sectionId")

    return check


def _index_takes(
    group: dict[str, object], spend: Callable[[], None], audit: _ReferenceAudit | None = None,
) -> dict[str, dict[str, object]]:
    takes: dict[str, dict[str, object]] = {}
    parents: dict[str, tuple[object, str]] = {}
    values = group.get("takes")
    if not isinstance(values, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Take array.")
    for i, value in enumerate(values):
        spend()
        take = _object(value)
        identifier = take.get("id")
        if not isinstance(identifier, str) or not identifier:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Take ID.")
        if identifier in takes:
            _reference_issue(audit, "duplicate-take-id", f"/takes/{i}/id")
            continue
        takes[identifier] = take
        if "parentTakeId" in take:
            parents[identifier] = (take["parentTakeId"], f"/takes/{i}/parentTakeId")
    for identifier in takes:
        current = identifier
        chain: set[str] = set()
        while current in parents:
            spend()
            chain.add(current)
            parent, pointer = parents.pop(current)
            if not isinstance(parent, str) or parent not in takes:
                _reference_issue(audit, "unresolved-parent-take", pointer)
                break
            if parent in chain:
                _reference_issue(audit, "cyclic-parent-take", pointer)
                break
            current = parent
    return takes


TakeIntervalCode = Literal[
    "invalid-group-interval", "overlapping-take-groups", "unresolved-candidate",
    "candidate-outside-group", "overlapping-take-candidates", "unmanaged-material-overlap",
    "invalid-comp-region-interval", "comp-map-gap", "comp-map-overlap", "comp-map-outside-group",
    "unresolved-comp-source", "comp-source-outside-candidate", "invalid-comp-region-kind", "comp-silence-source",
    "comp-output-presence", "comp-silent-metadata", "unresolved-comp-output", "comp-output-outside-group",
    "duplicate-managed-material", "saved-material-flag", "overlapping-comp-outputs", "comp-output-note-id-conflict", "unresolved-comp-note-link",
    "duplicate-comp-note-link", "comp-note-in-silence", "invalid-comp-output-note-interval",
]
_LocatedRange = tuple[int, int, str]
_LocatedMaterial = tuple[_LocatedRange | None, object, dict[str, object]]


def _audit_take_intervals(
    root: dict[str, object], audio: bool, spend: Callable[[], None],
    report: Callable[[TakeIntervalCode, str], None],
) -> None:
    group_key = "audioTakeGroups" if audio else "takeGroups"
    member_key = "audioRegionIds" if audio else "clipIds"
    output_key = "outputAudioRegionIds" if audio else "outputClipIds"
    source_key = "audioRegionId" if audio else "clipId"
    owner_key = "channelId" if audio else "trackId"

    def array(value: object) -> list[object]:
        if not isinstance(value, list):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Take interval array.")
        return value

    groups = array(root.get(group_key, []))
    if not groups:
        return
    owners: dict[str, tuple[list[_LocatedRange], dict[str, _LocatedMaterial | None], set[str]]] = {}
    for value in groups:
        spend()
        identifier = _object(value).get(owner_key)
        if isinstance(identifier, str) and identifier not in owners:
            owners[identifier] = ([], {}, set())

    def add(value: object, owner_id: object, pointer: str) -> None:
        if not isinstance(owner_id, str) or owner_id not in owners:
            return
        item = _object(value)
        identifier = item.get("id")
        if not isinstance(identifier, str):
            return
        _, material, _ = owners[owner_id]
        bounds = (_take_range(item.get("startTick"), item.get("durationTicks")) if audio
                  else _take_range(item.get("start"), item.get("duration")))
        location = (*bounds, pointer) if bounds is not None else None
        saved_flag = item.get("mute" if audio else "enabled")
        material[identifier] = None if identifier in material else (location, saved_flag, item)

    if audio:
        for i, value in enumerate(array(root.get("audioRegions", []))):
            spend()
            add(value, _object(value).get("channelId"), f"/audioRegions/{i}")
    else:
        for i, value in enumerate(array(root.get("tracks"))):
            spend()
            track = _object(value)
            owner_id = track.get("id")
            if not isinstance(owner_id, str) or owner_id not in owners:
                continue
            for j, clip in enumerate(array(track.get("clips"))):
                spend()
                add(clip, owner_id, f"/tracks/{i}/clips/{j}")

    def check_overlap(entries: list[_LocatedRange], code: TakeIntervalCode) -> None:
        entries.sort(key=lambda entry: entry[0])
        previous_end = 0
        for start, end, pointer in entries:
            spend()
            if start < previous_end:
                report(code, pointer)
            previous_end = max(previous_end, end)

    for i, value in enumerate(groups):
        spend()
        group = _object(value)
        path = f"/{group_key}/{i}"
        owner_id = group.get(owner_key)
        bounds = _take_range(group.get("startTick"), group.get("durationTicks"))
        if bounds is None:
            report("invalid-group-interval", path)
        if not isinstance(owner_id, str) or owner_id not in owners:
            continue
        ranges, material, managed = owners[owner_id]
        if bounds is not None:
            ranges.append((*bounds, path))
        members_by_take: dict[str, set[str] | None] = {}
        source_notes: set[str] = set()
        scanned_candidates: set[str] = set()
        for j, value in enumerate(array(group.get("takes"))):
            spend()
            take = _object(value)
            take_id = take.get("id")
            members: set[str] = set()
            if isinstance(take_id, str):
                members_by_take[take_id] = None if take_id in members_by_take else members
            intervals: list[_LocatedRange] = []
            for k, identifier in enumerate(array(take.get(member_key))):
                spend()
                pointer = f"{path}/takes/{j}/{member_key}/{k}"
                if isinstance(identifier, str):
                    members.add(identifier)
                    if identifier in managed:
                        report("duplicate-managed-material", pointer)
                    managed.add(identifier)
                item = material.get(identifier) if isinstance(identifier, str) else None
                if item is not None and item[1] is not audio:
                    report("saved-material-flag", pointer)
                if not audio and item is not None and isinstance(identifier, str) and identifier not in scanned_candidates:
                    scanned_candidates.add(identifier)
                    for value in array(item[2].get("notes")):
                        spend()
                        note_id = _object(value).get("id")
                        if isinstance(note_id, str):
                            source_notes.add(note_id)
                if item is None or item[0] is None:
                    report("unresolved-candidate", pointer)
                    continue
                start, end, _ = item[0]
                if bounds is not None and (start < bounds[0] or end > bounds[1]):
                    report("candidate-outside-group", pointer)
                intervals.append((start, end, pointer))
            check_overlap(intervals, "overlapping-take-candidates")
        for j, value in enumerate(array(group.get("comps"))):
            spend()
            comp = _object(value)
            comp_pointer = f"{path}/comps/{j}"
            output_pointer = f"{comp_pointer}/{output_key}"
            outputs = array(comp.get(output_key))
            output_intervals: list[_LocatedRange] = []
            note_clips: list[tuple[_LocatedRange, dict[str, object]]] = []
            active = group.get("activeCompId")
            expected_flag = None
            if isinstance(active, str) or ("activeCompId" in group and active is None):
                selected = active is not None and active == comp.get("id")
                expected_flag = not selected if audio else selected
            for k, identifier in enumerate(outputs):
                spend()
                pointer = f"{output_pointer}/{k}"
                if isinstance(identifier, str):
                    if identifier in managed:
                        report("duplicate-managed-material", pointer)
                    managed.add(identifier)
                item = material.get(identifier) if isinstance(identifier, str) else None
                if item is not None and expected_flag is not None and item[1] is not expected_flag:
                    report("saved-material-flag", pointer)
                if item is None or item[0] is None:
                    report("unresolved-comp-output", pointer)
                    continue
                start, end, _ = item[0]
                if bounds is not None and (start < bounds[0] or end > bounds[1]):
                    report("comp-output-outside-group", pointer)
                if not audio:
                    output_intervals.append((start, end, pointer))
                    note_clips.append((item[0], item[2]))
            if not audio:
                check_overlap(output_intervals, "overlapping-comp-outputs")
            map_pointer = f"{comp_pointer}/compRegions"
            has_source = False
            silence: list[tuple[int, int]] = []
            cursor = bounds[0] if bounds is not None else None
            for k, value in enumerate(array(comp.get("compRegions"))):
                spend()
                entry = _object(value)
                pointer = f"{map_pointer}/{k}"
                interval = _take_range(entry.get("startTick"), entry.get("durationTicks"))
                if interval is None:
                    report("invalid-comp-region-interval", pointer)
                elif bounds is not None and cursor is not None:
                    if interval[0] < bounds[0] or interval[1] > bounds[1]:
                        report("comp-map-outside-group", pointer)
                    if interval[0] > cursor:
                        report("comp-map-gap", pointer + "/startTick")
                    if interval[0] < cursor:
                        report("comp-map-overlap", pointer + "/startTick")
                    cursor = max(cursor, interval[1])
                kind = entry.get("kind")
                if kind == "source":
                    has_source = True
                    take_id = entry.get("takeId")
                    source_members = members_by_take.get(take_id) if isinstance(take_id, str) else None
                    identifier = entry.get(source_key)
                    if source_members is None:
                        report("unresolved-comp-source", pointer + "/takeId")
                    else:
                        candidate = material.get(identifier) if isinstance(identifier, str) and identifier in source_members else None
                        if candidate is None or candidate[0] is None:
                            report("unresolved-comp-source", pointer + "/" + source_key)
                        elif interval is not None and (interval[0] < candidate[0][0] or interval[1] > candidate[0][1]):
                            report("comp-source-outside-candidate", pointer)
                elif kind == "silence":
                    if not audio and interval is not None:
                        silence.append(interval)
                    if "takeId" in entry:
                        report("comp-silence-source", pointer + "/takeId")
                    if source_key in entry:
                        report("comp-silence-source", pointer + "/" + source_key)
                else:
                    report("invalid-comp-region-kind", pointer + "/kind")
            if bounds is not None and cursor is not None and cursor < bounds[1]:
                report("comp-map-gap", map_pointer)
            if bool(outputs) != has_source:
                report("comp-output-presence", output_pointer)
            metadata_key = "transitions" if audio else "noteLinks"
            if not has_source and metadata_key in comp and array(comp[metadata_key]):
                report("comp-silent-metadata", f"{comp_pointer}/{metadata_key}")
            if not audio:
                output_notes: set[str] = set()
                silence.sort()
                for (clip_start, _, clip_pointer), clip in note_clips:
                    for k, value in enumerate(array(clip.get("notes"))):
                        spend()
                        note = _object(value)
                        pointer = f"{clip_pointer}/notes/{k}"
                        note_id = note.get("id")
                        if isinstance(note_id, str):
                            if note_id in source_notes or note_id in output_notes:
                                report("comp-output-note-id-conflict", pointer + "/id")
                            output_notes.add(note_id)
                        probability = note.get("probability")
                        if not silence or note.get("enabled") is False or (isinstance(probability, float) and probability == 0):
                            continue
                        local = note.get("start")
                        gate = (_take_range(float(clip_start + int(local)), note.get("duration"))
                                if isinstance(local, float) and local.is_integer() and abs(local) <= MAX_SAFE_INTEGER else None)
                        if gate is None:
                            report("invalid-comp-output-note-interval", pointer)
                            continue
                        for start, end in silence:
                            spend()
                            if gate[1] <= start:
                                break
                            if gate[0] < end:
                                report("comp-note-in-silence", pointer)
                                break
                pairs: set[tuple[str, str]] = set()
                for k, value in enumerate(array(comp.get("noteLinks", []))):
                    spend()
                    link = _object(value)
                    pointer = f"{comp_pointer}/noteLinks/{k}"
                    source_id, output_id = link.get("sourceNoteId"), link.get("outputNoteId")
                    if not isinstance(source_id, str) or source_id not in source_notes:
                        report("unresolved-comp-note-link", pointer + "/sourceNoteId")
                    if not isinstance(output_id, str) or output_id not in output_notes:
                        report("unresolved-comp-note-link", pointer + "/outputNoteId")
                    if isinstance(source_id, str) and isinstance(output_id, str):
                        key = (source_id, output_id)
                        if key in pairs:
                            report("duplicate-comp-note-link", pointer)
                        pairs.add(key)

    for ranges, material, managed in owners.values():
        check_overlap(ranges, "overlapping-take-groups")
        unmanaged: list[_LocatedRange] = []
        for identifier, item in material.items():
            spend()
            if identifier not in managed and item is not None and item[0] is not None:
                unmanaged.append(item[0])
        index = 0
        for start, end, pointer in sorted(unmanaged, key=lambda entry: entry[0]):
            spend()
            while index < len(ranges) and ranges[index][1] <= start:
                spend()
                index += 1
            if index < len(ranges) and ranges[index][0] < end:
                report("unmanaged-material-overlap", pointer)


ClipChoiceDiagnosticCode = Literal[
    "invalid-clip-choice-status", "invalid-clip-choice-id", "duplicate-clip-choice-id",
    "empty-clip-choice-group", "unresolved-clip-choice-selection", "duplicate-clip-choice-clip",
    "unresolved-clip-choice-clip", "ambiguous-clip-choice-clip",
    "clip-choice-take-conflict", "clip-choice-shared-across-groups",
    "invalid-clip-choice-dependencies", "invalid-clip-choice-dependency-ref", "duplicate-clip-choice-dependency-ref",
    "unresolved-clip-choice-dependency", "ambiguous-clip-choice-dependency",
]


_CLIP_DEPENDENCY_TYPES = frozenset((
    "section", "track", "clip", "note", "chord", "scale", "soundSlot", "drumKit", "lyricDocument",
    "lyricPhrase", "lyricUnit", "lyricAlignment", "resource", "genre", "contributor", "credit",
    "alternateTitle", "mood", "keyChange", "phraseTemplate", "phraseInstance", "clipChoiceGroup",
    "clipCandidate", "roleDefinition", "generationProcess", "provenanceRecord", "midiBus", "midiEvent",
    "lyricVoice", "trackDirection", "ensembleInteraction", "performancePlan", "performanceVisit",
))


def _audit_clip_choice_dependencies(
    root: dict[str, object], choices: dict[str, object], spend: Callable[[], None],
    report: Callable[["CoreTakeGroupDiagnostic"], None],
) -> None:
    base = "/clipChoices/dependencies"
    raw = choices.get("dependencies")
    if not isinstance(raw, dict):
        report(CoreTakeGroupDiagnostic("invalid-clip-choice-dependencies", base))
        return
    scope, refs = raw.get("scope"), raw.get("refs")
    if scope in ("document", "none"):
        if "refs" in raw:
            report(CoreTakeGroupDiagnostic("invalid-clip-choice-dependencies", base + "/refs"))
        return
    if scope != "objects" or not isinstance(refs, list) or not refs:
        field = "/refs" if scope == "objects" else "/scope"
        report(CoreTakeGroupDiagnostic("invalid-clip-choice-dependencies", base + field))
        return
    current = choices.get("status") == "current"
    pointers: dict[tuple[str, str], str] = {}
    kinds: set[str] = set()
    for i, value in enumerate(refs):
        spend()
        pointer = f"{base}/refs/{i}"
        if not isinstance(value, dict):
            report(CoreTakeGroupDiagnostic("invalid-clip-choice-dependency-ref", pointer))
            continue
        kind, identifier = value.get("type"), value.get("id")
        if not isinstance(kind, str) or kind not in _CLIP_DEPENDENCY_TYPES or not isinstance(identifier, str) or not identifier:
            report(CoreTakeGroupDiagnostic("invalid-clip-choice-dependency-ref", pointer))
            continue
        key = (kind, identifier)
        if key in pointers:
            report(CoreTakeGroupDiagnostic("duplicate-clip-choice-dependency-ref", pointer))
            continue
        pointers[key] = pointer
        if current:
            kinds.add(kind)
    if not current or not pointers:
        return
    counts: dict[tuple[str, str], int] = {}

    def scan(owner: dict[str, object], field: str, kind: str,
             descend: Callable[[dict[str, object]], None] | None = None) -> None:
        if field not in owner or (kind not in kinds and descend is None):
            return
        for row in _record_array(owner[field]):
            spend()
            identifier = row.get("id")
            if isinstance(identifier, str) and (kind, identifier) in pointers:
                key = (kind, identifier)
                counts[key] = counts.get(key, 0) + 1
            if descend is not None:
                descend(row)

    def scan_clip(clip: dict[str, object]) -> None:
        scan(clip, "notes", "note")
        scan(clip, "midiEvents", "midiEvent")

    clips = bool(kinds & {"clip", "note", "midiEvent"})

    def scan_track(track: dict[str, object]) -> None:
        scan(track, "directions", "trackDirection")
        if clips:
            scan(track, "clips", "clip", scan_clip)

    def scan_plan(plan: dict[str, object]) -> None:
        scan(plan, "visits", "performanceVisit")

    def scan_group(group: dict[str, object]) -> None:
        scan(group, "candidates", "clipCandidate")

    if kinds & {"section", "keyChange"} and "timeline" in root:
        timeline = _object(root["timeline"])
        scan(timeline, "sections", "section")
        scan(timeline, "keyChanges", "keyChange")
    if kinds & {"chord", "scale"} and "harmony" in root:
        harmony = _object(root["harmony"])
        scan(harmony, "chords", "chord")
        scan(harmony, "scales", "scale")
    lyric_fields = (
        ("documents", "lyricDocument"), ("phrases", "lyricPhrase"), ("units", "lyricUnit"),
        ("alignments", "lyricAlignment"), ("voices", "lyricVoice"),
    )
    if any(kind in kinds for _, kind in lyric_fields) and "lyrics" in root:
        lyrics = _object(root["lyrics"])
        for field, kind in lyric_fields:
            scan(lyrics, field, kind)
    metadata_fields = (
        ("resources", "resource"), ("soundSlots", "soundSlot"), ("drumKits", "drumKit"),
        ("contributors", "contributor"), ("ensembleInteractions", "ensembleInteraction"),
    )
    for field, kind in metadata_fields:
        scan(root, field, kind)

    nested_fields = (
        ("song", "genres", "genre"), ("song", "moods", "mood"), ("song", "credits", "credit"),
        ("song", "alternateTitles", "alternateTitle"), ("presentation", "roleDefinitions", "roleDefinition"),
        ("phraseLibrary", "templates", "phraseTemplate"), ("phraseLibrary", "instances", "phraseInstance"),
        ("generation", "processes", "generationProcess"), ("provenance", "records", "provenanceRecord"),
        ("midi", "buses", "midiBus"),
    )
    for container, field, kind in nested_fields:
        if kind in kinds and container in root:
            scan(_object(root[container]), field, kind)
    scan(root, "tracks", "track", scan_track if clips or "trackDirection" in kinds else None)
    scan(root, "performancePlans", "performancePlan", scan_plan if "performanceVisit" in kinds else None)
    scan(choices, "groups", "clipChoiceGroup", scan_group if "clipCandidate" in kinds else None)
    for key, pointer in pointers.items():
        spend()
        if counts.get(key, 0) == 0:
            report(CoreTakeGroupDiagnostic("unresolved-clip-choice-dependency", pointer + "/id"))
        elif counts[key] > 1:
            report(CoreTakeGroupDiagnostic("ambiguous-clip-choice-dependency", pointer + "/id"))


def _require_core_note_edit_extension_review(root, byte_length, track_id, clip_id, changed_notes):
    """Check current extension dependencies before changing direct Notes and their owners."""
    extensions = root.get("extensions")
    if isinstance(extensions, dict) and changed_notes:
        checks = byte_length

        def spend():
            nonlocal checks
            checks -= 1
            if checks < 0:
                raise SdkError("SDK.RESOURCE_LIMIT", "Core extension dependency check limit exceeded.")

        changed = {"note": changed_notes, "clip": {clip_id}, "track": {track_id}}
        for namespace, extension in extensions.items():
            if not isinstance(extension, dict) or extension.get("status") != "current":
                continue
            dependencies = extension.get("dependencies")
            scope = dependencies.get("scope") if isinstance(dependencies, dict) else None
            if scope == "none":
                continue
            key = namespace.replace("~", "~0").replace("/", "~1")

            def review(_finding=None):
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Note edit requires review of a current Core extension dependency.",
                               pointer=f"/extensions/{key}")

            if scope != "objects":
                review()
            _audit_clip_choice_dependencies(root, extension, spend, review)
            for ref in dependencies["refs"]:
                kind = ref["type"]
                # The dependency audit resolved these objects, and direct Note edits preserve them.
                if kind in ("section", "chord"):
                    continue
                if kind not in changed or ref["id"] in changed[kind]:
                    review()


def _audit_clip_choices(
    root: dict[str, object], spend: Callable[[], None], report: Callable[["CoreTakeGroupDiagnostic"], None],
) -> None:
    if "clipChoices" not in root:
        return
    choices = _object(root["clipChoices"])
    current = choices.get("status") == "current"
    if not current and choices.get("status") not in ("stale", "unverified"):
        report(CoreTakeGroupDiagnostic("invalid-clip-choice-status", "/clipChoices/status"))
    _audit_clip_choice_dependencies(root, choices, spend, report)
    groups = _record_array(choices.get("groups"))
    if not groups:
        return
    clip_counts: dict[str, int] = {}
    for track in _record_array(root.get("tracks")):
        spend()
        for clip in _record_array(track.get("clips")):
            spend()
            identifier = clip.get("id")
            if isinstance(identifier, str):
                clip_counts[identifier] = clip_counts.get(identifier, 0) + 1
    managed: set[str] = set()

    def add_managed(values: object) -> None:
        if not isinstance(values, list):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected managed Clip IDs.")
        for identifier in values:
            spend()
            if isinstance(identifier, str):
                managed.add(identifier)

    for group in _record_array(root.get("takeGroups", [])):
        spend()
        for take in _record_array(group.get("takes")):
            spend()
            add_managed(take.get("clipIds"))
        for comp in _record_array(group.get("comps")):
            spend()
            add_managed(comp.get("outputClipIds"))

    def register(identifier: object, identifiers: set[str], pointer: str) -> None:
        if not isinstance(identifier, str) or not identifier:
            report(CoreTakeGroupDiagnostic("invalid-clip-choice-id", pointer))
        elif identifier in identifiers:
            report(CoreTakeGroupDiagnostic("duplicate-clip-choice-id", pointer))
        else:
            identifiers.add(identifier)

    group_ids: set[str] = set()
    memberships: dict[str, int] = {}
    for i, group in enumerate(groups):
        spend()
        path = f"/clipChoices/groups/{i}"
        register(group.get("id"), group_ids, path + "/id")
        candidates = _record_array(group.get("candidates"))
        if not candidates:
            report(CoreTakeGroupDiagnostic("empty-clip-choice-group", path + "/candidates"))
        candidate_ids: set[str] = set()
        members: set[str] = set()
        for j, candidate in enumerate(candidates):
            spend()
            candidate_path = f"{path}/candidates/{j}"
            register(candidate.get("id"), candidate_ids, candidate_path + "/id")
            values = candidate.get("clipIds")
            if not isinstance(values, list):
                raise SdkError("SDK.INVALID_STRUCTURE", "Expected Clip Choice Clip IDs.")
            seen: set[str] = set()
            for k, identifier in enumerate(values):
                spend()
                pointer = f"{candidate_path}/clipIds/{k}"
                if not isinstance(identifier, str) or not identifier:
                    report(CoreTakeGroupDiagnostic("invalid-clip-choice-id", pointer))
                    continue
                if identifier in seen:
                    report(CoreTakeGroupDiagnostic("duplicate-clip-choice-clip", pointer))
                seen.add(identifier)
                count = clip_counts.get(identifier)
                if count is None and current:
                    report(CoreTakeGroupDiagnostic("unresolved-clip-choice-clip", pointer))
                if count is not None and count > 1:
                    report(CoreTakeGroupDiagnostic("ambiguous-clip-choice-clip", pointer))
                if identifier in managed:
                    report(CoreTakeGroupDiagnostic("clip-choice-take-conflict", pointer))
                owner = memberships.setdefault(identifier, i)
                if identifier not in members and owner != i:
                    report(CoreTakeGroupDiagnostic("clip-choice-shared-across-groups", pointer))
                members.add(identifier)
        selected = group.get("selectedCandidateId")
        if ("selectedCandidateId" not in group or (selected is not None
                and (not isinstance(selected, str) or not selected or (current and selected not in candidate_ids)))):
            report(CoreTakeGroupDiagnostic("unresolved-clip-choice-selection", path + "/selectedCandidateId"))


VisitOverrideCode = Literal[
    "duplicate-visit-override", "unresolved-finite-visit", "invalid-visit-source",
    "visit-override-outside-group", "unresolved-visit-comp",
]


@dataclass(frozen=True, slots=True)
class CoreTakeGroupDiagnostic:
    code: Literal["invalid-id", "duplicate-id", "unresolved-track", "unresolved-active-comp"] | TakeSelectionDiagnosticCode | TakeGroupReferenceCode | TakeIntervalCode | VisitOverrideCode | ClipChoiceDiagnosticCode
    pointer: str


@dataclass(frozen=True, slots=True)
class CoreTakeGroupInspection:
    core: CoreInspection
    diagnostics: tuple[CoreTakeGroupDiagnostic, ...]
    scope: str = field(default="core-take-group-identities", init=False)


def _core_take_migration_blockers(root: dict[str, object]) -> tuple[CoreMigrationBlocker, ...]:
    if "takeGroups" not in root and "clipChoices" not in root:
        return ()
    try:
        return tuple(CoreMigrationBlocker(row.code, row.pointer) for row in _audit_core_take_groups(root, 100000))
    except SdkError as error:
        return (CoreMigrationBlocker(error.diagnostic.code, error.pointer or ""),)


def _inspect_core_take_group_identities(
    root: dict[str, object], track_ids: set[str],
    report: Callable[[CoreTakeGroupDiagnostic], None], spend: Callable[[], None], audit_selection: bool = False,
) -> list[tuple[dict[str, object], str, dict[str, dict[str, object]], str | None]]:
    raw = root.get("takeGroups", [])
    if not isinstance(raw, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected /takeGroups to be an array.")
    group_ids: set[str] = set()
    check_anchor = _take_group_anchor_check(root, spend)
    override_ranges: dict[tuple[str, str], list[tuple[int, int]]] = {}
    result = []
    for i, value in enumerate(raw):
        spend()
        path = f"/takeGroups/{i}"
        group = _object(value)
        identifier, track_id = group.get("id"), group.get("trackId")
        if not isinstance(identifier, str) or not identifier:
            report(CoreTakeGroupDiagnostic("invalid-id", path + "/id"))
        elif identifier in group_ids:
            report(CoreTakeGroupDiagnostic("duplicate-id", path + "/id"))
        else:
            group_ids.add(identifier)
        if not isinstance(track_id, str) or track_id not in track_ids:
            report(CoreTakeGroupDiagnostic("unresolved-track", path + "/trackId"))
        values = group.get("comps")
        if not isinstance(values, list):
            raise SdkError("SDK.INVALID_STRUCTURE", f"Expected {path}/comps to be an array.")
        comps: dict[str, dict[str, object]] = {}
        for j, value in enumerate(values):
            spend()
            comp = _object(value)
            comp_id = comp.get("id")
            pointer = f"{path}/comps/{j}/id"
            if not isinstance(comp_id, str) or not comp_id:
                report(CoreTakeGroupDiagnostic("invalid-id", pointer))
            elif comp_id in comps:
                report(CoreTakeGroupDiagnostic("duplicate-id", pointer))
            else:
                comps[comp_id] = comp
        saved = group.get("activeCompId")
        if "activeCompId" not in group or (saved is not None and (not isinstance(saved, str) or saved not in comps)):
            report(CoreTakeGroupDiagnostic("unresolved-active-comp", path + "/activeCompId"))
        if audit_selection:
            def report_reference(code: TakeGroupReferenceCode, pointer: str) -> None:
                report(CoreTakeGroupDiagnostic(code, path + pointer))

            check_anchor(group, None, report_reference)
            _index_takes(group, spend, report_reference)
            bounds = _take_range(group.get("startTick"), group.get("durationTicks"))
            if "visitSelections" in group and bounds is not None:
                def report_override(code: VisitOverrideCode, index: int, suffix: str, _identifier: str) -> None:
                    report(CoreTakeGroupDiagnostic(code, f"{path}/visitSelections/{index}{suffix}"))

                _saved_visit_comp_overrides(root, group, bounds, override_ranges, spend, report_override, set(comps))

            def report_selection(code: TakeSelectionDiagnosticCode, pointer: str) -> None:
                report(CoreTakeGroupDiagnostic(code, path + pointer))

            _inspect_saved_take_selection(group, comps.__contains__, spend, report_selection)
        if isinstance(track_id, str) and (saved is None or isinstance(saved, str)):
            result.append((group, track_id, comps, saved))
    return result


def validate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection:
    """Validate group IDs, owner references, local Comp IDs and saved selections in an OSTF 5.4 Score."""
    core = inspect_core(source, max_byte_length)
    return _inspect_core_take_groups(core, max_checks)


def validate_candidate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection:
    """Validate inherited Take Group and Clip Choice semantics in a candidate Core Score."""
    return _inspect_core_take_groups(inspect_native_core_candidate(source, max_byte_length), max_checks)


def _inspect_core_take_groups(core: CoreInspection, max_checks: int) -> CoreTakeGroupInspection:
    root = _object(parse_json(core.original.copy_bytes()))
    return CoreTakeGroupInspection(core, _audit_core_take_groups(root, max_checks))


def _audit_core_take_groups(root: dict[str, object], max_checks: int) -> tuple[CoreTakeGroupDiagnostic, ...]:
    return _collect_take_diagnostics(root, _take_group_budget(max_checks))


def _take_group_budget(max_checks: int) -> Callable[[], None]:
    if type(max_checks) is not int or not 0 <= max_checks <= MAX_SAFE_INTEGER:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe Take Group check limit.")
    checks = 0

    def spend() -> None:
        nonlocal checks
        if checks >= max_checks:
            raise SdkError("SDK.RESOURCE_LIMIT", "Take Group validation limit exceeded.")
        checks += 1

    return spend


def _collect_take_diagnostics(root: dict[str, object], spend: Callable[[], None]) -> tuple[CoreTakeGroupDiagnostic, ...]:
    diagnostics: list[CoreTakeGroupDiagnostic] = []
    _inspect_core_take_group_identities(root, _index(root.get("tracks"), spend), diagnostics.append, spend, audit_selection=True)
    _audit_take_intervals(root, False, spend, lambda code, pointer: diagnostics.append(CoreTakeGroupDiagnostic(code, pointer)))
    _audit_clip_choices(root, spend, diagnostics.append)
    return tuple(diagnostics)


def _invalid_visit(message: str) -> SdkError:
    return SdkError("SDK.INVALID_STRUCTURE", message)


def _record_array(value: object) -> list[dict[str, object]]:
    if not isinstance(value, list):
        raise _invalid_visit("Expected a record array.")
    return [_object(item) for item in value]


def _visit_id_string(value: object) -> str:
    if not isinstance(value, str) or not value:
        raise _invalid_visit("Expected a Visit reference ID.")
    return value


def _visit_integer_in(value: float, minimum: int, maximum: int) -> bool:
    return (type(value) is int or type(value) is float and value.is_integer()) and minimum <= value <= maximum

def _unique_visit_record(
    values: object, identifier: str, spend: Callable[[], None] | None = None,
) -> dict[str, object]:
    matches = []
    for value in _record_array(values):
        if spend is not None:
            spend()
        if value.get("id") == identifier:
            matches.append(value)
    if len(matches) != 1:
        raise _invalid_visit("Missing or ambiguous finite Visit source reference.")
    return matches[0]


class _FiniteVisitReferenceError(SdkError):
    def __init__(self, field: str, message: str) -> None:
        super().__init__("SDK.INVALID_STRUCTURE", message)
        self.field = field


def _finite_visit(
    score: dict[str, object], plan_id: str, visit_id: str, *, spend: Callable[[], None] | None = None,
) -> tuple[dict[str, object], dict[str, object]]:
    def resolve(values: object, identifier: str, field: str) -> dict[str, object]:
        try:
            return _unique_visit_record(values, identifier, spend)
        except SdkError as error:
            if error.diagnostic.code != "SDK.INVALID_STRUCTURE":
                raise
            raise _FiniteVisitReferenceError(field, str(error)) from error

    plan = resolve(score.get("performancePlans", []), plan_id, "/performancePlanId")
    if plan.get("mode") != "orderedFinite":
        raise _FiniteVisitReferenceError("/performancePlanId", "Expected a finite Performance Plan.")
    return plan, resolve(plan.get("visits"), visit_id, "/visitId")


def _ordered_finite_visits(plan, spend=None):
    visits = plan.get("visits")
    if not isinstance(visits, list):
        return []
    by_ordinal = {}
    for visit in visits:
        if spend is not None:
            spend()
        ordinal = visit.get("ordinal") if isinstance(visit, dict) else None
        if (type(ordinal) is not float or not ordinal.is_integer()
                or not 0 <= ordinal < len(visits) or ordinal in by_ordinal):
            raise SdkError("SDK.INVALID_STRUCTURE", "Visit ordinals must be unique and contiguous from zero.")
        by_ordinal[int(ordinal)] = visit
    return [by_ordinal[index] for index in range(len(visits))]


def _visit_tick_range(start: object, length: object) -> tuple[int, int]:
    if (not isinstance(start, float) or not isinstance(length, float)
            or not _visit_integer_in(start, 0, MAX_SAFE_INTEGER) or not _visit_integer_in(length, 1, MAX_SAFE_INTEGER)
            or length > MAX_SAFE_INTEGER - start):
        raise _invalid_visit("Invalid source Tick interval.")
    return int(start), int(start) + int(length)


def _visit_source_ranges(
    score: dict[str, object], visit: dict[str, object], spend: Callable[[], None] | None = None,
) -> list[tuple[int, int]]:
    segments: list[tuple[int, int]] = []
    section_ids = visit.get("sourceSectionIds")
    if "sourceRange" in visit and "sourceSectionIds" not in visit:
        source = _object(visit["sourceRange"])
        segments.append(_visit_tick_range(source.get("start"), source.get("duration")))
    elif "sourceRange" not in visit and isinstance(section_ids, list) and section_ids:
        by_id = {}
        for section in _record_array(_object(score.get("timeline")).get("sections")):
            if spend is not None:
                spend()
            identifier = _visit_id_string(section.get("id"))
            if identifier in by_id:
                raise _invalid_visit("Ambiguous source Section ID.")
            by_id[identifier] = section
        for value in section_ids:
            if spend is not None:
                spend()
            section = by_id.get(_visit_id_string(value))
            if section is None:
                raise _invalid_visit("Visit source Section does not exist.")
            segments.append(_visit_tick_range(section.get("start"), section.get("duration")))
    else:
        raise _invalid_visit("Expected exactly one source selector for the Visit.")
    if "timeline" in score and "duration" in (timeline := _object(score["timeline"])):
        timeline_end = timeline["duration"]
        if not isinstance(timeline_end, float) or not _visit_integer_in(timeline_end, 0, MAX_SAFE_INTEGER):
            raise _invalid_visit("Invalid source Timeline duration.")
        for _, end in segments:
            if spend is not None:
                spend()
            if end > timeline_end:
                raise _invalid_visit("Visit source segment exceeds the Timeline duration.")
    ordered = sorted(segments)
    for left, right in zip(ordered, ordered[1:]):
        if spend is not None:
            spend()
        if right[0] < left[1]:
            raise _invalid_visit("Overlapping Visit source segments.")

    return segments


def _saved_visit_comp_overrides(
    score: dict[str, object], group: dict[str, object], bounds: tuple[int, int],
    override_ranges: dict[tuple[str, str], list[tuple[int, int]]], spend: Callable[[], None],
    audit: Callable[[VisitOverrideCode, int, str, str], None] | None = None, comp_ids: set[str] | None = None,
) -> dict[tuple[str, str], str | None]:
    overrides: dict[tuple[str, str], str | None] = {}
    for index, entry in enumerate(_record_array(group.get("visitSelections", []))):
        spend()
        key = (_visit_id_string(entry.get("performancePlanId")), _visit_id_string(entry.get("visitId")))
        comp_id = None if "compId" in entry and entry["compId"] is None else _visit_id_string(entry.get("compId"))
        if key in overrides:
            if audit is None:
                raise _invalid_visit("Duplicate saved Visit Comp override.")
            audit("duplicate-visit-override", index, "", key[1])
            continue
        overrides[key] = comp_id
        if audit is not None and comp_ids is not None and comp_id is not None and comp_id not in comp_ids:
            audit("unresolved-visit-comp", index, "/compId", comp_id)
        ranges = override_ranges.get(key)
        if ranges is None:
            try:
                _, target_visit = _finite_visit(score, *key, spend=spend)
            except _FiniteVisitReferenceError as error:
                if audit is None:
                    raise
                audit("unresolved-finite-visit", index, error.field, key[0] if error.field == "/performancePlanId" else key[1])
                continue
            try:
                ranges = _visit_source_ranges(score, target_visit, spend)
            except SdkError as error:
                if audit is None or error.diagnostic.code != "SDK.INVALID_STRUCTURE":
                    raise
                audit("invalid-visit-source", index, "/visitId", key[1])
                continue
            override_ranges[key] = ranges
        for start_tick, end_tick in ranges:
            spend()
            if bounds[0] < end_tick and start_tick < bounds[1]:
                break
        else:
            if audit is None:
                raise _invalid_visit("Saved Visit Comp override does not intersect its Take Group.")
            audit("visit-override-outside-group", index, "/visitId", key[1])
    return overrides




@dataclass(frozen=True, slots=True)
class CoreWindowNote:
    track_id: str
    clip_id: str
    id: str
    start_tick: int
    end_tick: int
    pitch: int | None
    sound_slot_id: str | None
    velocity: int | None
    probability: float


def read_core_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int,
                          max_checks: int, track_id: str | None = None, clip_id: str | None = None) -> list[CoreWindowNote]:
    """Read eligible saved Score notes on the source clock, in track/clip/note order."""
    _require_count(start_tick, "start_tick")
    _require_count(end_tick, "end_tick")
    if (end_tick < start_tick or track_id is not None and (not isinstance(track_id, str) or not track_id)
            or clip_id is not None and (not isinstance(clip_id, str) or not clip_id or track_id is None)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected an ordered source-tick range and optional track/clip IDs.")
    spend = _take_group_budget(max_checks)
    root = _note_window_score(source, max_input_bytes, spend)
    return _collect_window_notes(root, start_tick, end_tick, track_id, clip_id, spend)


def _note_window_score(source, max_input_bytes, spend):
    original = ByteSequence.capture(source, max_input_bytes)
    root = _object(parse_json(original.copy_bytes()))
    _inspect_native_core_value(original, root, "6.0.0")
    if "clipChoices" in root:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Clip Choices are outside this query.")
    issues = _collect_take_diagnostics(root, spend)
    if issues:
        raise SdkError("SDK.INVALID_STRUCTURE", issues[0].code, pointer=issues[0].pointer)
    return root


def _collect_window_notes(root, start_tick, end_tick, track_id, clip_id, spend, comp_outputs=()):
    slots = _index(root["soundSlots"], spend)
    seen_clips, seen_notes = set(), set()

    def unique(value, seen):
        if not isinstance(value, str) or not value or value in seen:
            raise SdkError("SDK.INVALID_STRUCTURE", "Missing or duplicate Core Clip or Note ID.")
        seen.add(value)
        return value

    def enabled(row):
        value = row.get("enabled", True)
        if type(value) is not bool:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid enabled flag.")
        return value

    found_track, found_clip = track_id is None, clip_id is None
    result = []
    for track in _record_array(root["tracks"]):
        spend()
        owner = track["id"]
        match_track = track_id is None or track_id == owner
        found_track |= match_track
        track_enabled = enabled(track)
        for clip in _record_array(track.get("clips")):
            spend()
            clip_key = unique(clip.get("id"), seen_clips)
            match_clip = match_track and (clip_id is None or clip_id == clip_key)
            found_clip |= match_clip
            clip_enabled = enabled(clip) or clip_key in comp_outputs
            span = _take_range(clip.get("start"), clip.get("duration"))
            if span is None:
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Core Clip interval.")
            for note in _record_array(clip.get("notes")):
                spend()
                identifier = unique(note.get("id"), seen_notes)
                note_enabled = enabled(note)
                if not _visit_integer_in(note.get("start"), -span[0], MAX_SAFE_INTEGER - span[0]):
                    raise SdkError("SDK.INVALID_STRUCTURE", "Invalid note onset.")
                start = int(span[0] + note["start"])
                if not _visit_integer_in(note.get("duration"), 1, MAX_SAFE_INTEGER - start):
                    raise SdkError("SDK.INVALID_STRUCTURE", "Invalid note duration.")
                end = start + int(note["duration"])
                pitch, slot, velocity = note.get("pitch"), note.get("soundSlotId"), note.get("velocity")
                probability = note.get("probability", 1)
                if (("pitch" in note) == ("soundSlotId" in note)
                        or "pitch" in note and not _visit_integer_in(pitch, 0, 127)
                        or "soundSlotId" in note and (not isinstance(slot, str) or slot not in slots)
                        or "velocity" in note and not _visit_integer_in(velocity, 1, 127)
                        or type(probability) not in (float, int) or not 0 <= probability <= 1):
                    raise SdkError("SDK.INVALID_STRUCTURE", "Invalid note destination, velocity or probability.")
                if (match_clip and track_enabled and clip_enabled and note_enabled and probability > 0
                        and start_tick < end_tick and start < end_tick and end > start_tick):
                    result.append(CoreWindowNote(owner, clip_key, identifier, start, end,
                                                 None if pitch is None else int(pitch), slot,
                                                 None if velocity is None else int(velocity), probability))
    if not found_track or not found_clip:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Track or Clip does not resolve in the requested scope.")
    return result


@dataclass(frozen=True, slots=True)
class CoreVisitNote:
    """An authored note occurrence in one finite Visit. The source note keeps its full gate."""
    visit_id: str
    note: CoreWindowNote
    performance_start_tick: int
    performance_end_tick: int


def read_core_visit_note_window(source: bytes | bytearray, plan_id: str, start_tick: int, end_tick: int,
                                max_input_bytes: int, max_checks: int) -> list[CoreVisitNote]:
    """Find gates overlapping a half-open performance window for fixed tracks in a resolved finite plan."""
    _require_count(start_tick, "start_tick")
    _require_count(end_tick, "end_tick")
    if not isinstance(plan_id, str) or not plan_id or end_tick < start_tick:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a plan ID and ordered performance-tick range.")
    spend = _take_group_budget(max_checks)
    root = _note_window_score(source, max_input_bytes, spend)
    return _visit_window_notes(root, plan_id, start_tick, end_tick, spend)


def _visit_window_notes(root, plan_id, start_tick, end_tick, spend):
    """Resolve notes from a parsed score after take-group and clip-choice checks."""
    plan = _unique_visit_record(root.get("performancePlans", []), plan_id, spend)
    from ._native_session import _index_plan_tracks, _inspect_plan_parts
    fallback = plan.get("defaultRealization")
    if plan.get("mode") != "orderedFinite":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "An orderedFinite plan is required.")
    if fallback not in ("fixed", "silent", "unspecified"):
        raise SdkError("SDK.INVALID_STRUCTURE", "Unknown default realization.")
    tracks = None
    visits = _ordered_finite_visits(plan, spend)
    if not visits:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected at least one Visit.")
    outputs = {}
    for group in _record_array(root.get("takeGroups", [])):
        selections = {}
        for entry in _record_array(group.get("visitSelections", [])):
            spend()
            if entry["performancePlanId"] == plan_id:
                selections[entry["visitId"]] = entry["compId"]
        for comp in _record_array(group["comps"]):
            for clip_id in comp["outputClipIds"]:
                spend()
                outputs[clip_id] = (comp["id"], group["activeCompId"], selections)
    notes = _collect_window_notes(root, 0, MAX_SAFE_INTEGER, None, None, spend, outputs)
    result = []
    seen = set()
    position = 0
    for visit in visits:
        visit_id = _visit_id_string(visit.get("id"))
        if visit_id in seen:
            raise SdkError("SDK.INVALID_STRUCTURE", "Duplicate Visit ID.")
        seen.add(visit_id)
        ranges = _visit_source_ranges(root, visit, spend)
        overrides = {}
        if not isinstance(visit.get("parts"), list):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Visit Parts array.")
        if visit["parts"] or fallback == "unspecified":
            if tracks is None:
                tracks = _index_plan_tracks(root.get("tracks"), spend)
            segments = [{"sourceStartTick": start, "durationTicks": end - start} for start, end in ranges]
            for part in _inspect_plan_parts(visit, segments, tracks, spend):
                if part["realization"] == "open":
                    raise SdkError("SDK.UNSUPPORTED_FORMAT", "Open Visit Part requires an external realization.")
                overrides[part["trackId"]] = part["realization"]
            if fallback == "unspecified" and len(overrides) != len(tracks):
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit leaves a track realization unspecified.")
        i = 0
        while i < len(ranges):
            start, end = ranges[i]
            i += 1
            while i < len(ranges) and ranges[i][0] == end:
                end = ranges[i][1]
                i += 1
            next_position = position + (end - start)
            if next_position > MAX_SAFE_INTEGER:
                raise SdkError("SDK.INVALID_STRUCTURE", "Performance Tick overflow.")
            if position < end_tick and start_tick < next_position and start_tick < end_tick:
                for note in notes:
                    spend()
                    if overrides.get(note.track_id, fallback) != "fixed" or not start <= note.start_tick < end:
                        continue
                    if note.clip_id in outputs:
                        comp, saved, selections = outputs[note.clip_id]
                        if selections.get(visit_id, saved) != comp:
                            continue
                    attack = position + (note.start_tick - start)
                    release = position + (min(end, note.end_tick) - start)
                    if attack < end_tick and release > start_tick:
                        result.append(CoreVisitNote(visit_id, note, attack, release))
            position = next_position
    return sorted(result, key=lambda item: item.performance_start_tick)


@dataclass(frozen=True, slots=True)
class CoreWindowAlignment:
    """An authored lyric link with complete ID lists in stored order."""

    id: str
    unit_ids: tuple[str, ...]
    note_ids: tuple[str, ...]
    voice_id: str | None = None


@dataclass(frozen=True, slots=True)
class CoreLyricWindow:
    """Selected gates, complete intersecting lyric groups and authored unit texts."""

    notes: list[CoreWindowNote]
    alignments: list[CoreWindowAlignment]
    unit_text: dict[str, str]


def read_core_lyric_window(source: bytes | bytearray, track_id: str, start_tick: int, end_tick: int,
                           max_input_bytes: int, max_checks: int) -> CoreLyricWindow:
    """Read saved note gates and lyric groups for a half-open Source Tick interval on one track."""
    _require_count(start_tick, "start_tick")
    _require_count(end_tick, "end_tick")
    if not isinstance(track_id, str) or not track_id or end_tick < start_tick:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a track ID and ordered nonnegative source ticks.")
    spend = _take_group_budget(max_checks)
    root = _note_window_score(source, max_input_bytes, spend)
    notes = _collect_window_notes(root, start_tick, end_tick, track_id, None, spend)
    selected = {note.id for note in notes}
    lyrics = root["lyrics"]
    _index(lyrics["alignments"], spend)
    alignments = []
    needed = set()
    for group in lyrics["alignments"]:
        # The score reader has resolved the authored ID lists and optional voice.
        touches = False
        for identifier in group["noteIds"]:
            spend()
            if identifier in selected:
                touches = True
        if not touches:
            continue
        for identifier in group["unitIds"]:
            spend()
            needed.add(identifier)
        alignments.append(CoreWindowAlignment(group["id"], tuple(group["unitIds"]), tuple(group["noteIds"]),
                                              group.get("voiceId")))
    text = {}
    for unit in lyrics["units"]:
        spend()
        if unit["id"] in needed:
            if not isinstance(unit.get("text"), str):
                raise SdkError("SDK.INVALID_STRUCTURE", "Expected authored lyric unit text.")
            text[unit["id"]] = unit["text"]
    return CoreLyricWindow(notes, alignments, text)


@dataclass(frozen=True, slots=True)
class CoreWindowPhoneme:
    """A written phoneme gate with its original clip offset and complete interval on the score."""

    id: str
    unit_id: str
    alphabet: str
    symbol: str
    clip_offset_tick: int
    start_tick: int
    end_tick: int
    note_id: str | None = None
    namespace: str | None = None
    order: int | None = None


def read_core_phoneme_window(source: bytes | bytearray, voice_id: str, clip_id: str, start_tick: int,
                             end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreWindowPhoneme]:
    """Read explicitly timed phonemes in one voice and clip over a half-open Source Tick window."""
    _require_count(start_tick, "start_tick")
    _require_count(end_tick, "end_tick")
    if not all(isinstance(key, str) and key for key in (voice_id, clip_id)) or end_tick < start_tick:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected voice and clip IDs and ordered nonnegative source ticks.")
    spend = _take_group_budget(max_checks)
    root = _note_window_score(source, max_input_bytes, spend)

    voice = _selected_window_record(root["lyrics"].get("voices", []), voice_id, spend)
    track = _selected_window_record(root["tracks"], voice["trackId"], spend)
    clip = _selected_window_record(track["clips"], clip_id, spend)
    if not _visit_integer_in(clip.get("start"), 0, MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid clip start.")
    results = []
    orders = {}
    for performance in _record_array(clip.get("vocalPerformances", [])):
        spend()
        if performance["voiceId"] != voice_id:
            continue
        for event in _record_array(performance.get("phonemeEvents", [])):
            spend()
            offset, duration = event.get("start"), event.get("duration")
            alphabet, symbol = event.get("alphabet"), event.get("symbol")
            namespace, order = event.get("namespace"), event.get("order")
            if (not _visit_integer_in(offset, -MAX_SAFE_INTEGER, MAX_SAFE_INTEGER)
                    or not _visit_integer_in(duration, 1, MAX_SAFE_INTEGER)
                    or alphabet not in ("ipa", "xsampa", "arpabet", "other") or not isinstance(symbol, str) or not symbol
                    or (alphabet == "other" or "namespace" in event) and (not isinstance(namespace, str) or not namespace)
                    or "order" in event and not _visit_integer_in(order, -MAX_SAFE_INTEGER, MAX_SAFE_INTEGER)):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid phoneme timing, alphabet, symbol, namespace or order.")
            begin = int(clip["start"]) + int(offset)
            end = begin + int(duration)
            if begin < 0 or end > MAX_SAFE_INTEGER:
                raise SdkError("SDK.INVALID_STRUCTURE", "Phoneme interval exceeds the supported source clock.")
            order = int(order) if order is not None else None
            seen = orders.setdefault(begin, set())
            if seen and ((order is None) != (None in seen) or order is not None and order in seen):
                raise SdkError("SDK.INVALID_STRUCTURE", "Same-tick orders must be all absent or all distinct.")
            seen.add(order)
            if start_tick < end_tick and begin < end_tick and end > start_tick:
                results.append(CoreWindowPhoneme(event["id"], event["unitId"], alphabet, symbol, int(offset),
                                                 begin, end, event.get("noteId"), namespace, order))
    return sorted(results, key=lambda item: (item.start_tick, item.order or 0))


def _selected_window_record(rows, identifier, spend):
    matches = []
    for row in _record_array(rows):
        spend()
        if row.get("id") == identifier:
            matches.append(row)
    if not matches:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Unknown voice, track or clip in this scope.")
    if len(matches) > 1:
        raise SdkError("SDK.INVALID_STRUCTURE", "Ambiguous voice, track or clip ID.")
    return matches[0]


@dataclass(frozen=True, slots=True)
class CoreWindowMidiEvent:
    """One saved point in a MIDI editor, including the message's original wire values."""

    id: str
    type: str
    clip_offset_tick: int
    start_tick: int
    order: int | None = None
    channel: int | None = None
    target_note_id: str | None = None
    controller: int | None = None
    value: int | None = None
    program: int | None = None
    value14: int | None = None
    pitch: int | None = None


_MIDI_DATA_RANGES = {
    "controlChange": {"controller": (0, 119), "value": (0, 127)},
    "channelMode": {"controller": (120, 127), "value": (0, 127)},
    "programChange": {"program": (0, 127)},
    "pitchBend": {"value14": (0, 16383)},
    "channelPressure": {"value": (0, 127)},
    "polyPressure": {"pitch": (0, 127), "value": (0, 127)},
}


def read_core_midi_event_window(source: bytes | bytearray, track_id: str, clip_id: str, start_tick: int,
                                end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreWindowMidiEvent]:
    """Read saved MIDI control messages in one clip at source positions in [start_tick, end_tick)."""
    _require_count(start_tick, "start_tick")
    _require_count(end_tick, "end_tick")
    if not all(isinstance(key, str) and key for key in (track_id, clip_id)) or end_tick < start_tick:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected track and clip IDs and ordered nonnegative source ticks.")
    spend = _take_group_budget(max_checks)
    root = _note_window_score(source, max_input_bytes, spend)
    track = _selected_window_record(root["tracks"], track_id, spend)
    clip = _selected_window_record(track["clips"], clip_id, spend)
    if not _visit_integer_in(clip.get("start"), 0, MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid clip start.")
    events = _record_array(clip.get("midiEvents", []))
    _index(events, spend)
    result = []
    note_ids = None
    for event in events:
        spend()
        for key in ("id", "targetNoteId"):
            if key in event and (not isinstance(event[key], str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", event[key])):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid MIDI event or target ID.")
        kind = event.get("type")
        if not isinstance(kind, str) or kind not in _MIDI_DATA_RANGES:
            raise SdkError("SDK.INVALID_STRUCTURE", "Unknown MIDI event type.")
        ranges = _MIDI_DATA_RANGES[kind]
        def number_field(key, low, high):
            value = event.get(key)
            if not _visit_integer_in(value, low, high):
                raise SdkError("SDK.INVALID_STRUCTURE", f"Invalid MIDI field: {key}")
            return int(value)
        offset = number_field("start", -MAX_SAFE_INTEGER, MAX_SAFE_INTEGER)
        tick = int(clip["start"]) + offset
        if not 0 <= tick <= MAX_SAFE_INTEGER:
            raise SdkError("SDK.INVALID_STRUCTURE", "MIDI event outside the supported source clock.")
        allowed = {"id", "type", "start", "order", "channel", *ranges}
        values = {key: number_field(key, low, high) for key, (low, high) in ranges.items()}
        if "channel" in event:
            values["channel"] = number_field("channel", 1, 16)
        if "order" in event:
            values["order"] = number_field("order", -MAX_SAFE_INTEGER, MAX_SAFE_INTEGER)
        target = None
        if "targetNoteId" in event and kind not in ("programChange", "channelMode"):
            allowed.add("targetNoteId")
            if note_ids is None:
                note_ids = set()
                for owner in _record_array(root["tracks"]):
                    spend()
                    for owned_clip in _record_array(owner["clips"]):
                        spend()
                        ids = _index(owned_clip["notes"], spend)
                        if note_ids.intersection(ids):
                            raise SdkError("SDK.INVALID_STRUCTURE", "Ambiguous MIDI target note ID.")
                        note_ids.update(ids)
            target = _resolve(event["targetNoteId"], note_ids)
        if event.keys() - allowed:
            raise SdkError("SDK.INVALID_STRUCTURE", "Unexpected fields in stored MIDI event.")
        if start_tick <= tick < end_tick:
            result.append(CoreWindowMidiEvent(event["id"], kind, offset, tick, target_note_id=target, **values))
    return sorted(result, key=lambda row: (row.start_tick, 1 if row.order is None else row.order))
