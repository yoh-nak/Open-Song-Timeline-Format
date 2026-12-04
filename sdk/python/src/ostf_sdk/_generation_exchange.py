"""Bounded exact-byte inspection for Generation Exchange 1.1 project artifacts."""

from base64 import b64decode
from binascii import Error as Base64Error
from bisect import bisect_right
from dataclasses import dataclass
from fractions import Fraction
import json
from math import isfinite
import re
from struct import iter_unpack, unpack
from threading import Lock
from typing import Callable

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError, _require_count
from ._json import (
    _append_validated_root_array_member, _equal_json, _resolve_pointer, _scoped_decimal_ratio, _scoped_decimal_reader, parse_json,
)
from ._package import OstfpInspection, _closed_musical_snapshot_documents, _source_tempos, inspect_edition_ostfp, inspect_native_ostfp_candidate, inspect_ostfp
from ._validation import _finite_visit, _ordered_finite_visits, _visit_source_ranges
from ._zip import OstfpLimits, _write_stored_ostfp
from ._zip_path import zip_path_key
from ._efficient_checkpoint_storage import EfficientCheckpointStorage, EfficientCheckpointWrite, save_efficient_checkpoint


def _require_identity(actual: ArtifactIdentity, sha256: object, byte_length: object) -> None:
    if type(byte_length) is float and byte_length.is_integer():
        byte_length = int(byte_length)
    if (
        not isinstance(sha256, str) or re.fullmatch(r"[0-9a-f]{64}", sha256) is None
        or type(byte_length) is not int or not 1 <= byte_length <= MAX_SAFE_INTEGER
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a positive safe byte length and lowercase SHA-256.")
    if actual.byte_length != byte_length or actual.sha256 != sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Exact bytes do not match the declared artifact identity.")


@dataclass(frozen=True, slots=True)
class GenerationProjectArtifactInspection:
    archive_identity: ArtifactIdentity
    project: OstfpInspection


def inspect_generation_project_artifact(
    descriptor: object, source: bytes | bytearray, limits: OstfpLimits,
) -> GenerationProjectArtifactInspection:
    """Inspect the ProjectArtifact descriptor from submit or candidate publication."""
    if (
        not isinstance(descriptor, dict) or descriptor.keys() != {"byteLength", "mediaType", "sha256", "uri"}
        or not isinstance(descriptor["uri"], str) or not descriptor["uri"]
        or descriptor["mediaType"] != "application/vnd.ostf-project+zip"
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange ProjectArtifact fields.")
    sha256, byte_length = descriptor["sha256"], descriptor["byteLength"]
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    archive_identity = original.identify()
    _require_identity(archive_identity, sha256, byte_length)
    return GenerationProjectArtifactInspection(archive_identity, inspect_ostfp(original.copy_bytes(), limits))


def verify_generation_request_member(
    artifact: GenerationProjectArtifactInspection, path: str,
    request_sha256: object, request_byte_length: object,
) -> ByteSequence:
    """Corroborate the exact Request bytes at a caller-selected package member path."""
    member = artifact.project.read_member(path)
    _require_identity(member.identify(), request_sha256, request_byte_length)
    return member


@dataclass(frozen=True, slots=True)
class GenerationScopeAnchor:
    role: str
    selection_index: int
    range_index: int
    domain: object
    start_tick: object
    performance_plan_id: object
    visit_id: object
    asset_id: object
    start_frame: object
    status: str


@dataclass(frozen=True, slots=True)
class GenerationResourceBinding:
    source: str
    pointer: str
    id: object
    status: str
    bytes: ByteSequence | None = None


@dataclass(frozen=True, slots=True)
class GenerationSubmitBinding:
    original: ByteSequence
    request_bytes: ByteSequence
    request_identity: ArtifactIdentity
    project: GenerationProjectArtifactInspection
    base_context: OstfpInspection
    active_context_status: str
    scope_anchors: tuple[GenerationScopeAnchor, ...]
    resource_bindings: tuple[GenerationResourceBinding, ...]


def inspect_generation_submit_binding(
    message: bytes | bytearray, max_message_bytes: int, max_request_bytes: int,
    project_source: bytes | bytearray, limits: OstfpLimits, request_path: str,
) -> GenerationSubmitBinding:
    """Check frozen Submit bytes and the independently obtained request project."""
    _require_count(max_request_bytes, "max_request_bytes")
    original = ByteSequence.capture(message, max_message_bytes)
    root = parse_json(original.copy_bytes(), require_number_round_trip=True)
    if (
        not isinstance(root, dict) or root.get("protocol") != "OSTF-Generation-Exchange"
        or root.get("protocolVersion") != "1.1.0" or root.get("operation") != "submit"
        or not isinstance(root.get("payload"), dict)
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Generation Exchange 1.1 Submit.")
    payload = root["payload"]
    encoded = payload.get("requestBytesBase64")
    if (
        not isinstance(encoded, str) or len(encoded) < 4 or len(encoded) % 4
        or re.search(r"[^A-Za-z0-9+/=]", encoded)
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected padded standard Base64 request bytes.")
    padding = 2 if encoded.endswith("==") else int(encoded.endswith("="))
    first_padding = encoded.find("=")
    if first_padding >= 0 and first_padding != len(encoded) - padding:
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Base64 padding.")
    if len(encoded) // 4 * 3 - padding > max_request_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Decoded Request exceeds max_request_bytes.")
    try:
        decoded = b64decode(encoded, validate=True)
    except Base64Error as exc:
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Base64 request bytes.") from exc
    request_bytes = ByteSequence.capture(decoded, max_request_bytes)
    identity = request_bytes.identify()
    _require_identity(identity, payload.get("requestSha256"), payload.get("requestByteLength"))
    request = parse_json(request_bytes.copy_bytes(), require_number_round_trip=True)
    if not isinstance(request, dict) or not _equal_json(request, payload.get("request")):
        raise SdkError("SDK.INVALID_STRUCTURE", "Frozen Request must match the inline Request object.")
    project = inspect_generation_project_artifact(payload.get("requestProject"), project_source, limits)
    verify_generation_request_member(project, request_path, identity.sha256, identity.byte_length)
    parent = project.project
    path, document = _generation_companion(parent)
    if not _equal_json(request, _unique_record(document.get("requests"), "id", request.get("id"))):
        raise SdkError("SDK.STALE_ARTIFACT", "Stored Request does not match the frozen Submit.")
    capability = _unique_record(document.get("engines"), "id", request.get("engineCapabilityId"))
    _unique_record(capability.get("offers"), "id", request.get("offerId"))
    base_id = request.get("baseContextId")
    _, base = _resolve_context(parent, path, document, base_id, limits)
    active_id = document.get("activeContextId")
    active = base if active_id == base_id else _resolve_context(parent, path, document, active_id, limits)[1]
    return GenerationSubmitBinding(
        original, request_bytes, identity, project, base, _compare_active_context(parent, active),
        _inspect_scope_anchors(request, base),
        _inspect_generation_resources(parent, path, document, request, "request"),
    )


def _object(value: object) -> dict:
    if not isinstance(value, dict):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Generation Exchange object.")
    return value


def _unique_record(value: object, key: str, identifier: object) -> dict:
    entries = [_object(entry) for entry in value] if isinstance(value, list) else []
    matches = [entry for entry in entries if entry.get(key) == identifier]
    if not isinstance(identifier, str) or not identifier or len(matches) != 1:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected one matching generation record.")
    return matches[0]


def _generation_companion(project: OstfpInspection) -> tuple[str, dict]:
    manifest = _object(parse_json(project.read_member("manifest.json").copy_bytes()))
    descriptor = _unique_record(manifest.get("documents"), "role", "generation")
    path = descriptor.get("path")
    if not isinstance(path, str) or descriptor.get("version") != "1.1.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a Generative Music 1.1 companion.")
    return path, _object(parse_json(project.read_member(path).copy_bytes(), require_number_round_trip=True))


def _inspect_generation_resources(
    project: OstfpInspection, path: str, document: dict, view: dict, kind: str,
) -> tuple[GenerationResourceBinding, ...]:
    def items(name: str) -> list[dict]:
        value = view.get(name)
        return [_object(item) for item in value] if isinstance(value, list) else []

    references: list[tuple[str, object]] = []

    def add_list(pointer: str, value: object) -> None:
        if isinstance(value, list):
            references.extend((f"{pointer}/{index}", identifier) for index, identifier in enumerate(value))

    def add_field(pointer: str, owner: dict, field: str) -> None:
        if field in owner:
            references.append((pointer, owner[field]))

    def add_continuity(pointer: str, owner: dict) -> None:
        if "continuity" in owner:
            add_list(f"{pointer}/continuity/stateResourceIds", _object(owner["continuity"]).get("stateResourceIds"))

    if kind == "request":
        for i, item in enumerate(items("conditioning")):
            add_list(f"/conditioning/{i}/resourceIds", item.get("resourceIds"))
        for i, item in enumerate(items("constraints")):
            add_field(f"/constraints/{i}/parametersResourceId", item, "parametersResourceId")
            add_continuity(f"/constraints/{i}", item)
        if "reproducibility" in view:
            contract = _object(view["reproducibility"])
            add_list("/reproducibility/parametersResourceIds", contract.get("parametersResourceIds"))
            add_field("/reproducibility/environmentResourceId", contract, "environmentResourceId")
    else:
        for i, item in enumerate(items("outputs")):
            add_list(f"/outputs/{i}/resourceIds", item.get("resourceIds"))
        for i, item in enumerate(items("assessments")):
            add_list(f"/assessments/{i}/evidenceResourceIds", item.get("evidenceResourceIds"))
        for i, item in enumerate(items("editabilityClaims")):
            if "evidence" in item:
                add_list(f"/editabilityClaims/{i}/evidence/resourceIds", _object(item["evidence"]).get("resourceIds"))
        for i, item in enumerate(items("continuityResults")):
            add_continuity(f"/continuityResults/{i}", item)
    engines = document.get("engines")
    capability_id = view.get("engineCapabilityId")
    for i, value in enumerate(engines if isinstance(engines, list) else []):
        capability = _object(value)
        if not isinstance(capability_id, str) or capability.get("id") != capability_id or "engine" not in capability:
            continue
        engine = _object(capability["engine"])
        add_list(f"/engines/{i}/engine/configurationResourceIds", engine.get("configurationResourceIds"))
        add_field(f"/engines/{i}/engine/environmentResourceId", engine, "environmentResourceId")
    resources = document.get("resources")
    declared = {resource["id"] for resource in map(_object, resources)} if isinstance(resources, list) else set()
    findings = []
    for pointer, identifier in references:
        source = "companion" if pointer.startswith("/engines/") else kind
        if not isinstance(identifier, str) or identifier not in declared:
            findings.append(GenerationResourceBinding(source, pointer, identifier, "undeclared"))
            continue
        try:
            data = project.resolve_resource(path, "generationResource", identifier)
        except SdkError as error:
            if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
                raise
            findings.append(GenerationResourceBinding(source, pointer, identifier, "unbound"))
        else:
            findings.append(GenerationResourceBinding(source, pointer, identifier, "bound", data))
    return tuple(findings)


def _resolve_context(
    project: OstfpInspection, path: str, document: dict, identifier: object, limits: OstfpLimits,
) -> tuple[ByteSequence, OstfpInspection]:
    context = _unique_record(document.get("contexts"), "id", identifier)
    resource_id = context.get("projectResourceId")
    if not isinstance(resource_id, str):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a context projectResourceId.")
    bytes_ = project.resolve_resource(path, "generationResource", resource_id)
    return bytes_, _inspect_context(bytes_, context, limits)


@dataclass(frozen=True, slots=True)
class GenerationOutputPointer:
    document: str
    pointer: str
    resolved: bool


@dataclass(frozen=True, slots=True)
class GenerationOutputEntity:
    domain: object
    type: object
    id: object
    owner_id: object
    status: str


@dataclass(frozen=True, slots=True)
class GenerationOutputRange:
    domain: object
    start_tick: object
    duration_ticks: object
    performance_plan_id: object
    visit_id: object
    asset_id: object
    start_frame: object
    frame_count: object
    status: str


@dataclass(frozen=True, slots=True)
class GenerationAudioDependency:
    source_type: str
    source_id: str
    source_owner_id: str | None
    field: str
    index: int | None
    target_domain: object
    target_type: object
    target_id: object
    target_owner_id: object
    status: str
    expected_sha256: object = None
    actual_sha256: object = None


@dataclass(frozen=True, slots=True)
class GenerationScoreDependency:
    source_domain: str
    source_type: str
    source_id: object
    field: str
    index: int | None
    target: GenerationOutputEntity


@dataclass(frozen=True, slots=True)
class GenerationOutputSelection:
    output_id: object
    requirement_id: object
    required: bool
    complete_required: bool
    status: str
    pointers: tuple[GenerationOutputPointer, ...]
    entities: tuple[GenerationOutputEntity, ...]
    ranges: tuple[GenerationOutputRange, ...]
    coverage_status: str
    audio_dependencies: tuple[GenerationAudioDependency, ...]
    score_dependencies: tuple[GenerationScoreDependency, ...]


@dataclass(frozen=True, slots=True)
class GenerationCandidateBinding:
    original: ByteSequence
    artifact: GenerationProjectArtifactInspection
    published_at_sequence: int
    candidate_id: str
    job_id: str
    request_id: str
    request_sha256: str
    base_context_bytes: ByteSequence
    output_context_bytes: ByteSequence
    base_context: OstfpInspection
    output_context: OstfpInspection
    active_context_status: str
    base_context_status: str
    output_selections: tuple[GenerationOutputSelection, ...]
    missing_required_output_ids: tuple[object, ...]
    resource_bindings: tuple[GenerationResourceBinding, ...]


def _inspect_context(bytes_: ByteSequence, context: dict, limits: OstfpLimits) -> OstfpInspection:
    snapshot = inspect_ostfp(bytes_.copy_bytes(), limits)
    _check_context_pins(snapshot, context)
    return snapshot


def _check_context_pins(snapshot: OstfpInspection, context: dict) -> None:
    manifest = _object(parse_json(snapshot.read_member("manifest.json").copy_bytes()))
    documents = [_object(document) for document in manifest.get("documents", [])]
    production_sha256 = next(
        (document["sha256"] for document in documents if document.get("role") == "productionSession"), None,
    )
    score = snapshot.read_member(snapshot.score_path).identify()
    if (
        score.sha256 != context.get("scoreSha256")
        or production_sha256 != context.get("productionSha256")
        or (production_sha256 is None and "productionSha256" in context)
    ):
        raise SdkError("SDK.STALE_ARTIFACT", "Context Score or Production does not match the declared identity.")
    if any(document.get("role") in ("generation", "reproducibility") for document in documents):
        raise SdkError("SDK.INVALID_STRUCTURE", "A musical context cannot contain native generation or reproducibility history.")
    if (
        snapshot.required_opaque_document_paths or snapshot.unresolved_external_asset_ids or snapshot.unbound_resources
        or any(use.status != "bound" for use in snapshot.resource_uses)
    ):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Context contains an unsupported or unresolved musical dependency.")


@dataclass(frozen=True, slots=True)
class BaselineGenerationContext:
    output: ByteSequence
    output_identity: ArtifactIdentity
    snapshot: ByteSequence
    snapshot_identity: ArtifactIdentity
    score_identity: ArtifactIdentity


def author_baseline_generation_context(
    source: bytes | bytearray, limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str,
    max_document_bytes: int,
) -> BaselineGenerationContext:
    """Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot."""
    return _author_bound_baseline_generation_context(inspect_ostfp(source, limits), identifier, context_id, snapshot_uri, max_document_bytes)


def _author_bound_baseline_generation_context(snapshot, identifier, context_id, snapshot_uri, max_document_bytes):
    if (any(not isinstance(value, str) or re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value) is None
            for value in (identifier, context_id)) or not isinstance(snapshot_uri, str) or not snapshot_uri.strip()):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected document and context IDs and a snapshot locator.")
    documents = _closed_musical_snapshot_documents(snapshot)
    snapshot_identity = snapshot.original.identify()
    score_identity = snapshot.score.original.identify()
    production = next((document for document in documents if document["role"] == "productionSession"), None)
    production_pin = {} if production is None else {"productionSha256": production["sha256"]}
    resource = {"id": "context-project", "kind": "snapshot-project", "uri": snapshot_uri,
                **snapshot_identity.as_dict(), "mediaType": "application/vnd.ostf-project+zip"}
    context = {"id": context_id, "projectResourceId": resource["id"], "scoreSha256": score_identity.sha256, **production_pin}
    value = {"profile": "OSTF-Generative-Music", "profileVersion": "1.1.0", "id": identifier,
             "score": {"formatVersion": "5.4.0", "sha256": score_identity.sha256}, **production_pin,
             "activeContextId": context_id, "resources": [resource], "contexts": [context]}
    output = ByteSequence.capture(json.dumps(value, separators=(",", ":")).encode("utf-8"), max_document_bytes)
    return BaselineGenerationContext(output, output.identify(), snapshot.original, snapshot_identity, score_identity)


@dataclass(frozen=True, slots=True)
class BaselineGenerationContextAttachment:
    original: ByteSequence
    output: ByteSequence
    output_identity: ArtifactIdentity
    snapshot_identity: ArtifactIdentity
    inspection: OstfpInspection


def attach_baseline_generation_context(
    parent_source: bytes | bytearray, parent_limits: OstfpLimits,
    snapshot_source: bytes | bytearray, snapshot_limits: OstfpLimits, *,
    identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int,
    document_path: str, snapshot_path: str, asset_id: str,
) -> BaselineGenerationContextAttachment:
    """Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent."""
    parent = inspect_ostfp(parent_source, parent_limits)
    snapshot = inspect_ostfp(snapshot_source, snapshot_limits)
    context = _author_bound_baseline_generation_context(snapshot, identifier, context_id, snapshot_uri, max_document_bytes)
    manifest_member = parent.read_member("manifest.json")
    manifest = _object(parse_json(manifest_member.copy_bytes()))
    if (not isinstance(document_path, str) or not isinstance(snapshot_path, str) or not isinstance(asset_id, str)
            or re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", asset_id) is None):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a valid snapshot asset ID and two member paths.")
    keys = {zip_path_key(path) for path in parent.member_paths}
    document_key, snapshot_key = zip_path_key(document_path), zip_path_key(snapshot_path)
    if (document_key in keys or snapshot_key in keys or document_key == snapshot_key
            or any(value["role"] == "generation" or value["id"] == identifier for value in manifest["documents"])
            or any(value["id"] == asset_id for value in manifest["assets"])):
        raise SdkError("SDK.INVALID_ARGUMENT", "Generation attachment collides with existing paths, IDs or role.")
    _require_matching_generation_context(parent, snapshot)
    limit = parent_limits.max_expanded_bytes
    additions = (
        ("documents", {"id": identifier, "path": document_path, "role": "generation", "family": "OSTF-Generative-Music",
                       "version": "1.1.0", "sha256": context.output_identity.sha256}),
        ("assets", {"id": asset_id, "path": snapshot_path, "purpose": "other", "mediaType": "application/vnd.ostf-project+zip",
                    "sha256": context.snapshot_identity.sha256, "sizeBytes": context.snapshot_identity.byte_length}),
        ("bindings", {"documentPath": document_path, "resourceKind": "generationResource",
                      "resourceId": "context-project", "assetId": asset_id}),
    )
    updated_manifest = manifest_member
    for field, value in additions:
        updated_manifest = _append_validated_root_array_member(updated_manifest.copy_bytes(), field, value, limit)
    reserved = {"mimetype", "manifest.json", parent.score_path}
    trailing = [(path, parent.read_member(path)) for path in parent.member_paths if path not in reserved]
    trailing.extend(((document_path, context.output), (snapshot_path, context.snapshot)))
    output = _write_stored_ostfp(parent.score_path, parent.read_member("mimetype"), updated_manifest,
                                parent.score.original, trailing, parent_limits)
    inspection = inspect_ostfp(output.copy_bytes(), parent_limits)
    document = _object(parse_json(inspection.read_member(document_path).copy_bytes()))
    _, resolved = _resolve_context(inspection, document_path, document, document["activeContextId"], snapshot_limits)
    _require_matching_generation_context(inspection, resolved)
    return BaselineGenerationContextAttachment(parent.original, inspection.original, inspection.original.identify(),
                                               context.snapshot_identity, inspection)


@dataclass(frozen=True, slots=True)
class BaselineActiveGenerationContextDiagnostic:
    code: str
    message: str
    document_path: str
    pointer: str


@dataclass(frozen=True, slots=True)
class BaselineActiveGenerationContextValidation:
    status: str
    diagnostics: tuple[BaselineActiveGenerationContextDiagnostic, ...] = ()
    document_path: str | None = None
    context_id: str | None = None
    snapshot_identity: ArtifactIdentity | None = None
    scope: str = "baseline-active-generation-context"


def validate_baseline_active_generation_context(
    source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits,
) -> BaselineActiveGenerationContextValidation:
    """Validate the selected active context without requiring an exchange request."""
    return _inspect_baseline_active_generation_context(inspect_ostfp(source, limits), snapshot_limits)


def _inspect_baseline_active_generation_context(
    project: OstfpInspection, snapshot_limits: OstfpLimits,
) -> BaselineActiveGenerationContextValidation:
    return _inspect_active_generation_context(project, snapshot_limits, "baseline-active-generation-context")


def inspect_edition_generation_context(project: OstfpInspection, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation:
    """Check the exact history-free musical snapshot declared by a full edition Generation document."""
    if project.score.version != "6.0.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTFP 2.0.0.")
    return _inspect_active_generation_context(project, snapshot_limits, "edition-active-generation-context")


def _inspect_active_generation_context(project: OstfpInspection, snapshot_limits: OstfpLimits, scope: str) -> BaselineActiveGenerationContextValidation:
    manifest = _object(parse_json(project.read_member("manifest.json").copy_bytes()))
    descriptor = next((row for row in manifest["documents"] if row["role"] == "generation"), None)
    if descriptor is None:
        return BaselineActiveGenerationContextValidation("absent", scope=scope)
    document_path = descriptor["path"]
    document = _object(parse_json(project.read_member(document_path).copy_bytes()))
    pointer = "/activeContextId"
    musical_roles = ("productionSession", "expression", "dsp")
    try:
        if scope == "edition-active-generation-context" and (descriptor["family"], descriptor["version"]) != ("OSTF-Generative-Music", "1.2.0"):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Active snapshot validation requires Generative Music 1.2.0.")
        context = _unique_record(document.get("contexts"), "id", document.get("activeContextId"))
        index = next(i for i, row in enumerate(document["contexts"]) if row["id"] == context["id"])
        pointer = f"/contexts/{index}/projectResourceId"
        resource = _unique_record(document.get("resources"), "id", context.get("projectResourceId"))
        if resource.get("kind") != "snapshot-project" or resource.get("mediaType") != "application/vnd.ostf-project+zip":
            raise SdkError("SDK.INVALID_STRUCTURE", "Active context must reference a snapshot-project ZIP.")
        member = project.resolve_resource(document_path, "generationResource", context["projectResourceId"])
        inspect = inspect_edition_ostfp if scope == "edition-active-generation-context" else inspect_ostfp
        snapshot = inspect(member.copy_bytes(), snapshot_limits)
        _check_context_pins(snapshot, context)
        if snapshot.history and snapshot.history.entries:
            raise SdkError("SDK.INVALID_STRUCTURE", "Musical snapshots must be history-free.")
        snapshot_manifest = _object(parse_json(snapshot.read_member("manifest.json").copy_bytes()))
        if any(row["role"] not in musical_roles for row in snapshot_manifest["documents"]):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Snapshot contains a companion outside the supported musical owners.")
        owners = {project.score_path, *(row["path"] for row in manifest["documents"] if row["role"] in musical_roles)}
        bound_assets = {row["assetId"] for row in snapshot_manifest["bindings"]}
        if (any(item.document_path in owners for item in project.unbound_resources)
                or any(row["id"] not in bound_assets for row in snapshot_manifest["assets"])):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Active musical context contains unresolved resources or unowned assets.")
        _require_matching_generation_context(project, snapshot)
        return BaselineActiveGenerationContextValidation("match", document_path=document_path,
                                                         context_id=context["id"], snapshot_identity=member.identify(), scope=scope)
    except SdkError as error:
        diagnostic = BaselineActiveGenerationContextDiagnostic(error.diagnostic.code, str(error), document_path, pointer)
        return BaselineActiveGenerationContextValidation("invalid", (diagnostic,), document_path, scope=scope)


def _require_matching_generation_context(parent, snapshot):
    state = _compare_active_context(parent, snapshot)
    if state != "match":
        raise SdkError("SDK.UNRESOLVED_RESOURCE" if state == "unsupported" else "SDK.STALE_ARTIFACT",
                       "Generation snapshot does not match the parent's active musical state.")


def _musical_projection(snapshot: OstfpInspection, *, require_closed_manifest: bool = True) -> tuple[dict, dict, bool]:
    manifest = _object(parse_json(snapshot.read_member("manifest.json").copy_bytes()))
    owners = {snapshot.score_path: "score"}
    documents = {"score": manifest["score"]["sha256"]}
    for document in manifest.get("documents", []):
        role = document.get("role")
        if role in ("productionSession", "expression", "dsp"):
            owners[document["path"]] = role
            documents[role] = tuple(document[key] for key in ("id", "family", "version", "sha256"))
    assets = {asset["id"]: asset for asset in manifest.get("assets", [])}
    bindings = {}
    for binding in manifest.get("bindings", []):
        owner = owners.get(binding["documentPath"])
        if owner is None:
            continue
        asset = assets[binding["assetId"]]
        bindings[(owner, binding["resourceKind"], binding["resourceId"])] = tuple(
            asset[key] for key in ("sha256", "sizeBytes", "mediaType", "purpose")
        )
    supported = (
        not snapshot.required_opaque_document_paths
        and (not require_closed_manifest or not snapshot.unresolved_external_asset_ids)
        and not any(use.document_path in owners for use in snapshot.unbound_resources)
        and not any(use.document_path in owners and use.status != "bound" for use in snapshot.resource_uses)
    )
    return documents, bindings, supported


def _compare_active_context(parent: OstfpInspection, snapshot: OstfpInspection) -> str:
    # External descriptors have no owner. Musical owners still require bound internal bytes.
    left_documents, left_bindings, left_supported = _musical_projection(parent, require_closed_manifest=False)
    right_documents, right_bindings, right_supported = _musical_projection(snapshot)
    if not left_supported or not right_supported:
        return "unsupported"
    return "match" if (left_documents, left_bindings) == (right_documents, right_bindings) else "mismatch"


def _count(value: object) -> bool:
    return type(value) in (int, float) and 0 <= value <= MAX_SAFE_INTEGER and value == int(value)


def _inspect_wave_samples(data: ByteSequence, *, allow_float: bool) -> tuple[int, int, int, int, int, bool] | None:
    if data.byte_length < 12:
        return None
    riff, size, wave = unpack("<4sI4s", data.copy_range(0, 12, 16))
    if riff != b"RIFF" or wave != b"WAVE" or size != data.byte_length - 8:
        return None
    format_ = None
    data_size = None
    data_offset = None
    offset = 12
    for _ in range(4096):
        if offset == data.byte_length:
            break
        if data.byte_length - offset < 8:
            return None
        kind, size = unpack("<4sI", data.copy_range(offset, 8, 16))
        start = offset + 8
        offset = start + size + size % 2
        if offset > data.byte_length:
            return None
        if kind == b"fmt ":
            if format_ is not None or size < 16:
                return None
            encoding, channels, rate, byte_rate, alignment, bits = unpack("<HHIIHH", data.copy_range(start, 16, 16))
            if (
                channels not in (1, 2) or not rate or bits not in (8, 16, 24, 32)
                or alignment != channels * bits // 8 or byte_rate != rate * alignment
            ):
                return None
            floating_point = encoding == 3
            if encoding == 0xFFFE:
                if size < 40:
                    return None
                extension_size, valid_bits, mask, subtype = unpack(
                    "<HHI16s", data.copy_range(start + 16, 24, 24)
                )
                # The PCM and IEEE float subtypes differ in the first GUID field.
                floating_point = subtype == bytes.fromhex("0300000000001000800000aa00389b71")
                if (not 22 <= extension_size <= size - 18 or valid_bits != bits
                        or (subtype != bytes.fromhex("0100000000001000800000aa00389b71") and not floating_point)
                        or (mask and mask.bit_count() != channels)):
                    return None
            elif encoding != 1 and not floating_point:
                return None
            if floating_point and (not allow_float or bits != 32):
                return None
            format_ = channels, rate, alignment, bits, floating_point
        elif kind == b"data":
            if format_ is None or data_size is not None:
                return None
            data_size = size
            data_offset = start
    if offset != data.byte_length or format_ is None or data_size is None or data_offset is None:
        return None
    channels, rate, alignment, bits, floating_point = format_
    return None if data_size % alignment else (data_size // alignment, channels, rate, bits, data_offset, floating_point)


def _inspect_pcm_wave(data: ByteSequence) -> tuple[int, int, int, int, int] | None:
    wave = _inspect_wave_samples(data, allow_float=False)
    return wave[:5] if wave else None


def _signed_wave_pcm_samples(data: bytes, bits: int):
    if bits == 16:
        return (value for value, in iter_unpack("<h", data))
    if bits == 24:
        return (high * 65536 + low for low, high in iter_unpack("<Hb", data))
    if bits == 32:
        return (value for value, in iter_unpack("<i", data))
    raise ValueError("Expected signed PCM16, PCM24 or PCM32 samples.")


def _pcm_wave_frames(data: ByteSequence) -> tuple[int, int, int] | None:
    decoded = _inspect_pcm_wave(data)
    if decoded is None:
        return None
    frame_count, channels, rate, _, _ = decoded
    return frame_count, channels, rate


def _frame_range_status(
    range_: dict, snapshot: OstfpInspection, production_path: str | None,
    read_document: Callable[[str], object], media: dict[str, tuple[int, int, int] | None],
    *, allow_anchor: bool = False,
) -> str:
    asset_id, start, count = range_.get("assetId"), range_.get("startFrame"), range_.get("frameCount")
    if (
        not isinstance(asset_id, str) or not _count(start) or not _count(count)
        or (count == 0 and not allow_anchor) or not _count(start + count) or not production_path
    ):
        return "unresolved"
    production = _object(read_document(production_path))
    assets = production.get("assets")
    if not isinstance(assets, list):
        return "unresolved"
    matches = [asset for asset in map(_object, assets) if asset.get("id") == asset_id and asset.get("purpose") == "audioSource"]
    if len(matches) != 1:
        return "unresolved"
    asset = matches[0]
    frames = asset.get("frameCount")
    if not _count(frames) or start + count > frames:
        return "unresolved"
    if asset_id not in media:
        try:
            media[asset_id] = _pcm_wave_frames(snapshot.resolve_resource(production_path, "productionAsset", asset_id))
        except SdkError as error:
            if error.diagnostic.code == "SDK.UNRESOLVED_RESOURCE":
                return "unresolved"
            raise
    actual = media[asset_id]
    if actual is None:
        return "unsupported"
    return "resolved" if actual == (frames, asset.get("audioChannels"), asset.get("sampleRateHz")) else "unresolved"


def _bound_source_frame_rate(snapshot: OstfpInspection, range_: dict) -> int | str:
    def read(path: str) -> object:
        return parse_json(snapshot.read_member(path).copy_bytes())

    documents = _object(read("manifest.json")).get("documents")
    rows = map(_object, documents) if isinstance(documents, list) else ()
    path = next((item.get("path") for item in rows if item.get("role") == "productionSession"), None)
    media: dict[str, tuple[int, int, int] | None] = {}
    status = _frame_range_status(range_, snapshot, path if isinstance(path, str) else None, read, media)
    if status != "resolved":
        return status
    _, _, sample_rate = media[range_["assetId"]]
    return sample_rate


def _tick_range_status(score: dict, range_: dict, *, allow_anchor: bool = False) -> str:
    domain = range_.get("domain")
    if domain not in ("source-ticks", "performance-ticks"):
        return "unsupported"
    start, duration = range_.get("startTick"), range_.get("durationTicks")
    if not _count(start) or not _count(duration) or not _count(start + duration):
        return "unresolved"
    limit = _object(score.get("timeline")).get("duration")
    if (duration == 0 and not allow_anchor) or not _count(limit):
        return "unsupported"
    end = start + duration
    if domain == "source-ticks":
        return "resolved" if end <= limit else "unresolved"
    plan_id, visit_id = range_.get("performancePlanId"), range_.get("visitId")
    window = _finite_visit_window(score, int(limit), plan_id, visit_id)
    return "resolved" if window is not None and start >= window[0] and end <= window[0] + window[1] else "unresolved"


def _finite_visit_window(
    score: dict, limit: int, plan_id: object, visit_id: object,
) -> tuple[int, int, list[tuple[int, int]]] | None:
    if not isinstance(plan_id, str) or not isinstance(visit_id, str):
        return None
    try:
        plan, visit = _finite_visit(score, plan_id, visit_id)
        offset = length = 0
        segments = []
        for entry in _ordered_finite_visits(plan):
            ranges = _visit_source_ranges(score, entry)
            selected = entry is visit
            if selected:
                segments = ranges
            for a, b in ranges:
                if b > limit:
                    return None
                if selected:
                    length += b - a
                else:
                    offset += b - a
                if not _count(offset + length):
                    return None
            if selected:
                break
        return offset, length, segments
    except SdkError as error:
        if error.diagnostic.code == "SDK.INVALID_STRUCTURE":
            return None
        raise


def _inspect_scope_anchors(request: dict, snapshot: OstfpInspection) -> tuple[GenerationScopeAnchor, ...]:
    scope = _object(request.get("scope"))
    score = _object(parse_json(snapshot.read_member(snapshot.score_path).copy_bytes()))
    evidence = []
    media: dict[str, tuple[int, int, int] | None] = {}
    documents: dict[str, object] = {}

    def read_document(path: str) -> object:
        if path not in documents:
            documents[path] = parse_json(snapshot.read_member(path).copy_bytes())
        return documents[path]

    for role in ("target", "readContext", "protected"):
        raw = scope.get(role)
        selections = [raw] if role == "target" else raw if isinstance(raw, list) else []
        for selection_index, entry in enumerate(selections):
            selection = _object(entry)
            ranges = selection.get("ranges")
            for range_index, value in enumerate(ranges if isinstance(ranges, list) else []):
                range_ = _object(value)
                domain = range_.get("domain")
                length = range_.get("frameCount" if domain == "source-frames" else "durationTicks")
                if not _count(length) or length != 0:
                    continue
                status = "unresolved"
                if (
                    role == "target" and selection.get("contextId") == request.get("baseContextId")
                    and request.get("operation") in ("insert", "continue")
                ):
                    if domain == "source-frames":
                        manifest = _object(read_document("manifest.json"))
                        entries = manifest.get("documents")
                        path = next(
                            (entry.get("path") for entry in map(_object, entries) if entry.get("role") == "productionSession"),
                            None,
                        ) if isinstance(entries, list) else None
                        status = _frame_range_status(
                            range_, snapshot, path if isinstance(path, str) else None,
                            read_document, media, allow_anchor=True,
                        )
                    else:
                        status = _tick_range_status(score, range_, allow_anchor=True)
                evidence.append(GenerationScopeAnchor(
                    role, selection_index, range_index, domain, range_.get("startTick"),
                    range_.get("performancePlanId"), range_.get("visitId"), range_.get("assetId"),
                    range_.get("startFrame"), status,
                ))
    return tuple(evidence)


_CORE_ENTITY_PATHS = {
    "track": ("/tracks",), "section": ("/timeline/sections",), "chord": ("/harmony/chords",),
    "scale": ("/harmony/scales",), "resource": ("/resources",), "soundSlot": ("/soundSlots",),
    "performancePlan": ("/performancePlans",), "visit": ("/performancePlans", "/visits"),
    "takeGroup": ("/takeGroups",), "specialTrack": ("/specialTracks/tracks",),
    "lyricDocument": ("/lyrics/documents",), "lyricPhrase": ("/lyrics/phrases",),
    "lyricUnit": ("/lyrics/units",), "lyricAlignment": ("/lyrics/alignments",), "lyricVoice": ("/lyrics/voices",),
    "clip": ("/tracks", "/clips"), "note": ("/tracks", "/clips", "/notes"),
    "midiEvent": ("/tracks", "/clips", "/midiEvents"),
    "vocalPerformance": ("/tracks", "/clips", "/vocalPerformances"),
}
_PRODUCTION_ENTITY_PATHS = {
    "asset": ("/assets",), "audioRegion": ("/audioRegions",), "channel": ("/channels",),
    "device": ("/devices",), "audioTakeGroup": ("/audioTakeGroups",),
}
_PROFILE_ENTITY_PATHS = {
    "model": ("score", "/musicalModel", {
        "document": (), "object": ("/objects",), "relation": ("/relations",), "clock": ("/clocks",),
        "timeMap": ("/timeMaps",), "occurrence": ("/occurrences",),
    }),
    "notation": ("score", "/notation", {
        "document": (), "part": ("/parts",), "partGroup": ("/partGroups",), "instrument": ("/instruments",),
        "staff": ("/staves",), "voice": ("/voices",), "measure": ("/measures",), "event": ("/events",),
        "attributeChange": ("/attributeChanges",), "mark": ("/marks",), "span": ("/spans",),
        "lyric": ("/lyrics",), "navigation": ("/navigation",), "layout": ("/layouts",),
    }),
    "audio": ("production", "/audioModel", {
        "document": (), "source": ("/sources",), "analysis": ("/analyses",), "hypothesis": ("/hypotheses",),
        "object": ("/objects",), "representation": ("/representations",), "decomposition": ("/decompositions",),
        "editPlan": ("/editPlans",), "render": ("/renders",), "operation": ("/editPlans", "/operations"),
    }),
}
_AUDIO_DEPENDENCIES = {
    "source": {"assetId": "asset", "originalAssetId": "asset", "derivedFromSourceIds": "source"},
    "analysis": {"supersedesAnalysisIds": "analysis", "inputs.*.sourceId": "source",
                 "proxyMaps.*.proxySourceId": "source", "proxyMaps.*.originalSourceId": "source",
                 "engine.configurationAssetId": "asset"},
    "hypothesis": {"analysisId": "analysis"},
    "object": {"analysisId": "analysis", "hypothesisId": "hypothesis", "parentObjectIds": "object",
               "supersedesObjectIds": "object", "sourceRange.sourceId": "source"},
    "representation": {"objectId": "object", "assetId": "asset", "waveform.sourceId": "source",
                       "curve.sourceId": "source", "stft.sourceId": "source", "stft.windowAssetId": "asset",
                       "engine.configurationAssetId": "asset"},
    "decomposition": {"analysisId": "analysis", "hypothesisId": "hypothesis", "processAssetId": "asset",
                      "input.sourceId": "source", "components.*.objectId": "object",
                      "components.*.representationId": "representation"},
    "editPlan": {"inputSourceIds": "source", "analysisIds": "analysis", "hypothesisIds": "hypothesis",
                 "unresolvedObjectIds": "object", "supersedesPlanIds": "editPlan", "operations.*.id": "operation"},
    "operation": {"targetObjectId": "object", "curveRepresentationId": "representation",
                  "maskRepresentationId": "representation", "replacementRepresentationId": "representation",
                  "parametersAssetId": "asset", "engine.configurationAssetId": "asset"},
    "render": {"editPlanId": "editPlan", "coveredAudioRegionIds": "audioRegion", "outputAudioRegionIds": "audioRegion",
               "inputs.*.sourceId": "source", "dataInputs.*.assetId": "asset", "output.sourceId": "source",
               "engine.configurationAssetId": "asset"},
    "audioRegion": {"sourceAssetId": "asset"},
}


def _dependency_fields_at(value: object, pattern: str) -> list[tuple[str, object]]:
    entries = [("", value)]
    for segment in pattern.split("."):
        children = []
        for field, value in entries:
            prefix = field + "." if field else ""
            if segment == "*":
                if isinstance(value, list):
                    children.extend((prefix + str(i), item) for i, item in enumerate(value))
            elif isinstance(value, dict) and segment in value:
                children.append((prefix + segment, value[segment]))
        entries = children
    return entries


def _create_audio_dependency_audit(
    snapshot: OstfpInspection,
    production_path: str | None, production: object,
    resolve_typed: Callable[[dict], GenerationOutputEntity] | None = None,
    manifest: dict | None = None,
) -> Callable[[list[GenerationOutputEntity]], tuple[GenerationAudioDependency, ...]]:
    if not production_path:
        return lambda roots: ()
    audio = _resolve_pointer(production, "/audioModel", None)
    registries: dict[tuple[str, str | None], dict[str, list[dict]]] = {}

    def records(kind: str, owner_id: str | None = None) -> dict[str, list[dict]]:
        key = kind, owner_id
        if key not in registries:
            registry: dict[str, list[dict]] = {}
            paths = _PRODUCTION_ENTITY_PATHS.get(kind) or _PROFILE_ENTITY_PATHS["audio"][2].get(kind, ())
            root = production if kind in _PRODUCTION_ENTITY_PATHS else audio
            entries = _resolve_pointer(root, paths[0], None) if len(paths) == 1 else None
            if kind == "operation" and owner_id is not None:
                plans = records("editPlan").get(owner_id, [])
                if len(plans) == 1:
                    entries = plans[0].get("operations")
            for value in entries if isinstance(entries, list) else []:
                entry = _object(value)
                if isinstance(entry.get("id"), str):
                    registry.setdefault(entry["id"], []).append(entry)
            registries[key] = registry
        return registries[key]

    asset_digests = {asset["id"]: asset["sha256"] for asset in manifest.get("assets", [])} if manifest else {}
    bound_digests = {
        binding["resourceId"]: asset_digests.get(binding["assetId"])
        for binding in manifest.get("bindings", [])
        if binding["documentPath"] == production_path and binding["resourceKind"] == "productionAsset"
    } if manifest else {}

    def digest_for(identifier: object) -> object:
        return bound_digests.get(identifier) if isinstance(identifier, str) else None

    visited = set()

    def audit(roots: list[GenerationOutputEntity]) -> tuple[GenerationAudioDependency, ...]:
        pending = [
            (root.type, root.id, root.owner_id if root.type == "operation" else None) for root in roots
            if root.domain == "audio" and root.status == "resolved"
            and isinstance(root.type, str) and root.type in _AUDIO_DEPENDENCIES and isinstance(root.id, str)
            and (root.type != "operation" or isinstance(root.owner_id, str))
        ]
        findings = []
        while pending:
            source_type, source_id, source_owner_id = pending.pop()
            key = source_type, source_id, source_owner_id
            if key in visited:
                continue
            visited.add(key)
            sources = records(source_type, source_owner_id).get(source_id, [])
            if len(sources) != 1:
                continue
            row = sources[0]

            def pin(
                field: str, expected: object, actual: object, target_type: str, target_id: object,
                *, source_agrees: bool = True,
            ) -> None:
                status = "unresolved"
                if actual is not None and isinstance(expected, str):
                    status = "resolved" if expected == actual and source_agrees else "digest-mismatch"
                findings.append(GenerationAudioDependency(
                    source_type, source_id, source_owner_id, field, None,
                    "core" if target_type == "score" else "production", target_type, target_id, None, status, expected, actual,
                ))

            if manifest is not None:
                if source_type == "source":
                    asset_id = row.get("assetId")
                    pin("assetSha256", row.get("assetSha256"), digest_for(asset_id), "asset", asset_id)
                config = _resolve_pointer(row, "/engine/configurationSha256", None)
                config_id = _resolve_pointer(row, "/engine/configurationAssetId", None)
                if config is not None:
                    pin("engine.configurationSha256", config, digest_for(config_id), "asset", config_id)
                if source_type == "render":
                    pin("scoreSha256", row.get("scoreSha256"), _resolve_pointer(manifest, "/score/sha256", None), "score", snapshot.score_path)
                    for field, value in _dependency_fields_at(row, "inputs.*"):
                        input_ = _object(value)
                        input_id = input_.get("sourceId")
                        input_rows = records("source").get(input_id, []) if isinstance(input_id, str) else []
                        input_source = input_rows[0] if len(input_rows) == 1 else {}
                        asset_id = input_source.get("assetId")
                        expected = input_.get("assetSha256")
                        pin(f"{field}.assetSha256", expected, digest_for(asset_id), "asset", asset_id,
                            source_agrees=expected == input_source.get("assetSha256"))
                    for field, value in _dependency_fields_at(row, "dataInputs.*"):
                        input_ = _object(value)
                        asset_id = input_.get("assetId")
                        pin(f"{field}.assetSha256", input_.get("assetSha256"), digest_for(asset_id), "asset", asset_id)
            if source_type == "object" and resolve_typed is not None:
                related = row.get("relatedEntities")
                references = (
                    [("relatedEntities", index, _object(ref)) for index, ref in enumerate(related)]
                    if isinstance(related, list) else []
                )
                if "musicalObjectId" in row:
                    references.append(("musicalObjectId", None, {"domain": "model", "type": "object", "id": row["musicalObjectId"]}))
                for field, index, reference in references:
                    target = resolve_typed(reference)
                    if (
                        target.status == "resolved" and target.domain == "audio"
                        and isinstance(target.type, str) and isinstance(target.id, str)
                        and (target.type != "operation" or isinstance(target.owner_id, str))
                    ):
                        pending.append((target.type, target.id, target.owner_id if target.type == "operation" else None))
                    findings.append(GenerationAudioDependency(
                        source_type, source_id, source_owner_id, field, index,
                        target.domain, target.type, target.id, target.owner_id, target.status,
                    ))
            for pattern, target_type in _AUDIO_DEPENDENCIES.get(source_type, {}).items():
                target_owner_id = source_id if target_type == "operation" else None
                for field, value in _dependency_fields_at(sources[0], pattern):
                    for index, identifier in enumerate(value if isinstance(value, list) else [value]):
                        status = "unresolved"
                        if isinstance(identifier, str) and len(records(target_type, target_owner_id).get(identifier, [])) == 1:
                            status = "resolved"
                            if target_type == "asset":
                                try:
                                    snapshot.resolve_resource(production_path, "productionAsset", identifier)
                                except SdkError as error:
                                    if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
                                        raise
                                    status = "unbound"
                            else:
                                pending.append((target_type, identifier, target_owner_id))
                        findings.append(GenerationAudioDependency(
                            source_type, source_id, source_owner_id, field, index if isinstance(value, list) else None,
                            "production" if target_type in _PRODUCTION_ENTITY_PATHS else "audio",
                            target_type, identifier, target_owner_id, status,
                        ))
        return tuple(findings)

    return audit


def _index_entities(document: object, collections: tuple[str, ...]) -> dict[str, list[object]]:
    entries = [(document, None)]
    for collection in collections:
        children = []
        for value, _ in entries:
            values = _resolve_pointer(value, collection, None)
            if isinstance(values, list):
                owner = _resolve_pointer(value, "/id", None)
                children.extend((child, owner) for child in values)
        entries = children
    index: dict[str, list[object]] = {}
    for value, owner in entries:
        identifier = _resolve_pointer(value, "/id", None)
        if isinstance(identifier, str):
            index.setdefault(identifier, []).append(None if len(collections) <= 1 else owner)
    return index


_SCORE_DEPENDENCY_FIELDS = {
    ("model", "object"): {"members": ""},
    ("model", "relation"): {"from": "", "to": "", "occurrenceId": "model/occurrence", "timeMapIds": "model/timeMap"},
    ("model", "timeMap"): {"fromClockId": "model/clock", "toClockId": "model/clock", "occurrenceId": "model/occurrence"},
    ("model", "occurrence"): {"performancePlanId": "core/performancePlan", "visitId": "core/visit"},
    ("notation", "document"): {"performancePlanRefs": ""},
    ("notation", "instrument"): {"soundRefs": ""},
    ("notation", "part"): {"instrumentIds": "notation/instrument", "musicalObjectId": "model/object"},
    ("notation", "partGroup"): {"partIds": "notation/part"},
    ("notation", "staff"): {"partId": "notation/part", "initialAttributes.instrumentId": "notation/instrument"},
    ("notation", "voice"): {"partId": "notation/part", "defaultStaffId": "notation/staff"},
    ("notation", "measure"): {"partId": "notation/part", "alignedMeasureIds": "notation/measure"},
    ("notation", "attributeChange"): {"partId": "notation/part", "staffId": "notation/staff",
                                      "measureId": "notation/measure", "attributes.instrumentId": "notation/instrument"},
    ("notation", "event"): {"partId": "notation/part", "staffId": "notation/staff", "voiceId": "notation/voice",
                           "measureId": "notation/measure", "instrumentIds": "notation/instrument",
                           "musicalObjectId": "model/object", "grace.anchorEventId": "notation/event",
                           "unpitched.instrumentId": "notation/instrument"},
    ("notation", "span"): {"eventIds": "notation/event", "parentSpanId": "notation/span", "lyricId": "notation/lyric",
                          "start.eventId": "notation/event", "end.eventId": "notation/event",
                          "start.measureId": "notation/measure", "end.measureId": "notation/measure"},
    ("notation", "mark"): {"partId": "notation/part", "staffId": "notation/staff", "voiceId": "notation/voice",
                          "anchor.eventId": "notation/event", "anchor.measureId": "notation/measure", "harmony.coreRefs": ""},
    ("notation", "navigation"): {"targetId": "notation/navigation", "anchor.eventId": "notation/event",
                                "anchor.measureId": "notation/measure", "end.eventId": "notation/event",
                                "end.measureId": "notation/measure"},
    ("notation", "lyric"): {"eventId": "notation/event"},
    ("notation", "layout"): {"parentLayoutId": "notation/layout", "targetRefs": ""},
}


def _inspect_output_selections(
    request: dict, candidate: dict, snapshot: OstfpInspection,
) -> tuple[tuple[GenerationOutputSelection, ...], tuple[object, ...]]:
    manifest = _object(parse_json(snapshot.read_member("manifest.json").copy_bytes()))
    paths = {"score": snapshot.score_path}
    for entry in manifest.get("documents", []):
        role = "production" if entry.get("role") == "productionSession" else entry.get("role")
        if role in ("production", "dsp", "expression"):
            paths[role] = entry["path"]
    cache: dict[str, object] = {}
    media: dict[str, tuple[int, int, int] | None] = {}

    def read_document(path: str) -> object:
        if path not in cache:
            cache[path] = parse_json(snapshot.read_member(path).copy_bytes())
        return cache[path]

    entity_indices: dict[tuple[str, str], dict[str, list[object]]] = {}
    missing = object()
    requirements = request.get("outputRequirements")
    requirements = [_object(value) for value in requirements] if isinstance(requirements, list) else []
    outputs = candidate.get("outputs")
    outputs = [_object(value) for value in outputs] if isinstance(outputs, list) else []
    def inspect_entity(entity: dict, same_context: bool) -> GenerationOutputEntity:
        domain, kind, identifier = entity.get("domain"), entity.get("type"), entity.get("id")
        profile = _PROFILE_ENTITY_PATHS.get(domain) if isinstance(domain, str) else None
        path_role = "score" if domain == "core" else "production"
        registry = _CORE_ENTITY_PATHS if domain == "core" else _PRODUCTION_ENTITY_PATHS if domain == "production" else {}
        if profile is not None:
            path_role, _, registry = profile
        collections = registry.get(kind) if isinstance(kind, str) else None
        owner_id = entity.get("ownerId")
        status = "unsupported"
        if same_context and collections is not None and (len(collections) > 1 or "ownerId" not in entity or domain == "notation"):
            status = "unresolved"
            path = paths.get(path_role)
            if path and isinstance(identifier, str):
                root = read_document(path)
                source = _resolve_pointer(root, profile[1], missing) if profile is not None else root
                if source is not missing:
                    if profile is not None and _resolve_pointer(source, "/profileVersion", missing) != "1.0.0":
                        status = "unsupported"
                    else:
                        key = domain, kind
                        if key not in entity_indices:
                            entity_indices[key] = _index_entities(source, collections)
                        owners = entity_indices[key].get(identifier)
                        if domain == "notation":
                            namespace_key = "notation", ""
                            if namespace_key not in entity_indices:
                                namespace = {}
                                for lookups in registry.values():
                                    for candidate_id, ids in _index_entities(source, lookups).items():
                                        duplicate = candidate_id in namespace or len(ids) > 1
                                        namespace[candidate_id] = [None, None] if duplicate else [None]
                                entity_indices[namespace_key] = namespace
                            if owners == [None] and entity_indices[namespace_key].get(identifier) == [None] and (
                                "ownerId" not in entity or owner_id == _resolve_pointer(source, "/id", missing)
                            ):
                                status = "resolved"
                        elif domain == "audio" and kind == "operation":
                            plans_key = "audio", "editPlan"
                            if plans_key not in entity_indices:
                                entity_indices[plans_key] = _index_entities(source, ("/editPlans",))
                            if isinstance(owner_id, str) and entity_indices[plans_key].get(owner_id) == [None] and (
                                owners is not None and owners.count(owner_id) == 1
                            ):
                                status = "resolved"
                        elif owners == [owner_id] and (len(collections) <= 1 or isinstance(owner_id, str) and owner_id):
                            status = "resolved"
        return GenerationOutputEntity(domain, kind, identifier, owner_id, status)

    source_rows: dict[tuple[str, str], dict[str, dict]] = {}

    def score_dependencies(
        roots: list[GenerationOutputEntity], visited: set,
        audio_roots: list[GenerationOutputEntity],
    ) -> tuple[GenerationScoreDependency, ...]:
        pending = list(roots)
        findings = []
        while pending:
            source = pending.pop()
            domain, kind, identifier = source.domain, source.type, source.id
            if source.status != "resolved" or domain not in ("model", "notation") or not isinstance(kind, str):
                continue
            fields = _SCORE_DEPENDENCY_FIELDS.get((domain, kind))
            key = domain, kind, identifier
            if fields is None or key in visited:
                continue
            visited.add(key)
            if (domain, kind) not in source_rows:
                _, pointer, types = _PROFILE_ENTITY_PATHS[domain]
                collections = types[kind]
                values = _resolve_pointer(read_document(snapshot.score_path), pointer + (collections[0] if collections else ""), missing)
                rows = [_object(values)] if not collections else map(_object, values) if isinstance(values, list) else ()
                source_rows[(domain, kind)] = {row["id"]: row for row in rows if isinstance(row.get("id"), str)}
            row = source_rows[(domain, kind)].get(identifier)
            if row is None:
                continue
            for pattern, target_type in fields.items():
                for field, value in _dependency_fields_at(row, pattern):
                    for index, entry in enumerate(value if isinstance(value, list) else [value]):
                        if target_type:
                            target_domain, target_kind = target_type.split("/")
                            ref = {"domain": target_domain, "type": target_kind, "id": entry}
                            if target_type == "core/visit":
                                ref["ownerId"] = row.get("performancePlanId")
                        else:
                            ref = _object(entry)
                        target = inspect_entity(ref, True)
                        findings.append(GenerationScoreDependency(
                            domain, kind, identifier, field, index if isinstance(value, list) else None, target,
                        ))
                        if target.status == "resolved" and target.domain == "audio":
                            audio_roots.append(target)
                        else:
                            pending.append(target)
        return tuple(findings)

    def inspect_selection(
        selection: dict,
    ) -> tuple[str, tuple[GenerationOutputPointer, ...], tuple[GenerationOutputEntity, ...], tuple[GenerationOutputRange, ...]]:
        same_context = selection.get("contextId") == candidate.get("outputContextId")
        pointers = []
        targets = selection.get("jsonPointers")
        for value in targets if isinstance(targets, list) else []:
            target = _object(value)
            document, pointer = target.get("document"), target.get("pointer")
            if (
                document not in ("score", "production", "expression", "dsp")
                or not isinstance(pointer, str) or (pointer and not pointer.startswith("/"))
                or re.search(r"~(?![01])", pointer)
            ):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid generation output JSON Pointer.")
            path = paths.get(document) if same_context else None
            if path is not None and path not in cache:
                cache[path] = parse_json(snapshot.read_member(path).copy_bytes())
            resolved = path is not None and _resolve_pointer(cache[path], pointer, missing) is not missing
            pointers.append(GenerationOutputPointer(document, pointer, resolved))
        references = selection.get("entities")
        entities = [inspect_entity(_object(value), same_context) for value in references] if isinstance(references, list) else []
        ranges = []
        intervals = selection.get("ranges")
        for value in intervals if isinstance(intervals, list) else []:
            range_ = _object(value)
            path = snapshot.score_path
            if path not in cache:
                cache[path] = parse_json(snapshot.read_member(path).copy_bytes())
            domain = range_.get("domain")
            status = "unsupported"
            if same_context:
                status = (
                    _frame_range_status(range_, snapshot, paths.get("production"), read_document, media)
                    if domain == "source-frames" else _tick_range_status(_object(cache[path]), range_)
                )
            ranges.append(GenerationOutputRange(
                domain, range_.get("startTick"), range_.get("durationTicks"),
                range_.get("performancePlanId") if domain == "performance-ticks" else None,
                range_.get("visitId") if domain == "performance-ticks" else None,
                range_.get("assetId") if domain == "source-frames" else None,
                range_.get("startFrame") if domain == "source-frames" else None,
                range_.get("frameCount") if domain == "source-frames" else None, status,
            ))
        supported = (
            same_context and all(range_.status != "unsupported" for range_ in ranges)
            and all(entity.status != "unsupported" for entity in entities)
            and ((selection.get("wholeProject") is True and not {"jsonPointers", "entities", "ranges"} & selection.keys())
                 or ("wholeProject" not in selection and bool(pointers or entities or ranges)))
        )
        status = "unsupported"
        if supported:
            resolved = (
                all(pointer.resolved for pointer in pointers) and all(entity.status == "resolved" for entity in entities)
                and all(range_.status == "resolved" for range_ in ranges)
            )
            status = "resolved" if resolved else "unresolved"
        return status, tuple(pointers), tuple(entities), tuple(ranges)

    def selector_keys(pointers, entities, ranges) -> set[tuple]:
        keys = {("pointer", item.document, item.pointer) for item in pointers}
        keys.update(("entity", item.domain, item.type, item.id, item.owner_id) for item in entities)
        keys.update(
            ("range", item.domain, item.asset_id, item.start_frame, item.frame_count) if item.domain == "source-frames"
            else ("range", item.domain, item.start_tick, item.duration_ticks, item.performance_plan_id, item.visit_id)
            for item in ranges
        )
        return keys or {("wholeProject",)}

    bindings = []
    for output in outputs:
        requirement = _unique_record(requirements, "id", output.get("requirementId"))
        status, pointers, entities, ranges = inspect_selection(_object(output.get("selection")))
        coverage = _object(output.get("coverage"))
        covered = coverage.get("covered")
        coverage_status = "unverified"
        if (
            status == "resolved" and coverage.get("status") == "complete"
            and isinstance(requirement.get("granularity"), str)
            and coverage.get("granularity") == requirement.get("granularity")
            and coverage.get("gaps") == [] and isinstance(covered, list) and covered
        ):
            universe_status, *universe = inspect_selection(_object(coverage.get("universe")))
            covered_selections = [inspect_selection(_object(entry)) for entry in covered]
            if universe_status == "resolved" and all(entry[0] == "resolved" for entry in covered_selections):
                covered_keys = set().union(*(selector_keys(*entry[1:]) for entry in covered_selections))
                if selector_keys(*universe) == selector_keys(pointers, entities, ranges) == covered_keys:
                    coverage_status = "corroborated"
        production_path = paths.get("production")
        score_roots = [entity for entity in entities if entity.domain in ("model", "notation")]
        audio_roots = [entity for entity in entities if entity.domain == "audio"]
        score_visited: set = set()
        audio_findings = []
        score_findings = []

        def resolve_typed(reference: dict) -> GenerationOutputEntity:
            target = inspect_entity(reference, True)
            if target.status == "resolved" and target.domain in ("model", "notation"):
                score_roots.append(target)
            return target

        audio_audit = None
        while score_roots or audio_roots:
            score_findings.extend(score_dependencies(score_roots, score_visited, audio_roots))
            score_roots.clear()
            if audio_roots:
                if audio_audit is None:
                    production = read_document(production_path) if production_path else None
                    audio_audit = _create_audio_dependency_audit(snapshot, production_path, production, resolve_typed, manifest)
                audio_findings.extend(audio_audit(audio_roots))
                audio_roots.clear()
        bindings.append(GenerationOutputSelection(
            output.get("id"), requirement.get("id"), requirement.get("priority") == "required",
            requirement.get("coverage") == "complete", status, pointers, entities, ranges, coverage_status,
            tuple(audio_findings), tuple(score_findings),
        ))
    missing_required = tuple(
        requirement.get("id") for requirement in requirements
        if requirement.get("priority") == "required"
        and not any(output.get("requirementId") == requirement.get("id") for output in outputs)
    )
    return tuple(bindings), missing_required


def inspect_generation_candidate_binding(
    message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding,
    expected_job_id: str, project_source: bytes | bytearray, limits: OstfpLimits,
) -> GenerationCandidateBinding:
    """Correlate a candidate notification and resolve its stored context resources."""
    original = ByteSequence.capture(message, max_message_bytes)
    root = _object(parse_json(original.copy_bytes(), require_number_round_trip=True))
    payload = _object(root.get("payload"))
    candidate = _object(payload.get("candidate"))
    candidate_id = candidate.get("id")
    request = _object(parse_json(submit.request_bytes.copy_bytes(), require_number_round_trip=True))
    sequence = payload.get("publishedAtSequence")
    if (
        root.get("protocol") != "OSTF-Generation-Exchange" or root.get("protocolVersion") != "1.1.0"
        or root.get("operation") != "candidate" or not isinstance(candidate_id, str) or not candidate_id
        or type(sequence) not in (int, float)
        or not 1 <= sequence <= MAX_SAFE_INTEGER or sequence != int(sequence)
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Generation Exchange 1.1 candidate publication.")
    if (
        not expected_job_id or payload.get("jobId") != expected_job_id or not isinstance(request.get("id"), str)
        or payload.get("requestId") != request["id"] or candidate.get("requestId") != request["id"]
        or payload.get("requestSha256") != submit.request_identity.sha256
        or not isinstance(request.get("engineCapabilityId"), str) or not isinstance(request.get("offerId"), str)
        or any(candidate.get(key) != request.get(key) for key in ("baseContextId", "engineCapabilityId", "offerId"))
    ):
        raise SdkError("SDK.STALE_ARTIFACT", "Candidate publication does not match the job and frozen Request.")
    artifact = inspect_generation_project_artifact(payload.get("resultProject"), project_source, limits)
    project = artifact.project
    path, document = _generation_companion(project)
    if (
        not _equal_json(candidate, _unique_record(document.get("candidates"), "id", candidate.get("id")))
        or not _equal_json(request, _unique_record(document.get("requests"), "id", request["id"]))
    ):
        raise SdkError("SDK.STALE_ARTIFACT", "Stored Candidate or Request does not match the publication binding.")

    base_bytes, base = _resolve_context(project, path, document, candidate.get("baseContextId"), limits)
    output_bytes, output = _resolve_context(project, path, document, candidate.get("outputContextId"), limits)
    active_id = document.get("activeContextId")
    if active_id == candidate.get("baseContextId"):
        active = base
    elif active_id == candidate.get("outputContextId"):
        active = output
    else:
        _, active = _resolve_context(project, path, document, active_id, limits)
    selections, missing_required = _inspect_output_selections(request, candidate, output)
    return GenerationCandidateBinding(
        original, artifact, int(sequence), candidate_id, expected_job_id, request["id"], submit.request_identity.sha256,
        base_bytes, output_bytes, base, output,
        _compare_active_context(project, active) if active_id == candidate.get("outputContextId") else "mismatch",
        _compare_active_context(submit.base_context, base),
        selections, missing_required, _inspect_generation_resources(project, path, document, candidate, "candidate"),
    )


@dataclass(frozen=True, slots=True)
class GenerationCandidateDiagnostic:
    code: str
    severity: str
    status: str
    output_id: object = None
    requirement_id: object = None
    pointer: str | None = None
    evidence_index: int | None = None


def validate_generation_candidate(binding: GenerationCandidateBinding) -> tuple[GenerationCandidateDiagnostic, ...]:
    """Report local diagnostics while retaining the candidate and its original evidence."""
    diagnostics = [
        GenerationCandidateDiagnostic("missing-required-output", "error", "missing", requirement_id=requirement_id)
        for requirement_id in binding.missing_required_output_ids
    ]
    for status, pointer in (
        (binding.base_context_status, "/baseContextId"), (binding.active_context_status, "/activeContextId"),
    ):
        if status != "match":
            severity = "error" if status == "mismatch" else "warning"
            diagnostics.append(GenerationCandidateDiagnostic("context-projection", severity, status, pointer=pointer))
    for index, item in enumerate(binding.resource_bindings):
        if item.status != "bound":
            diagnostics.append(GenerationCandidateDiagnostic(
                "resource-binding", "error", item.status, pointer=item.pointer, evidence_index=index,
            ))
    for index, output in enumerate(binding.output_selections):
        owner = {"output_id": output.output_id, "requirement_id": output.requirement_id}
        if output.status != "resolved":
            severity = "error" if output.required and output.status == "unresolved" else "warning"
            diagnostics.append(GenerationCandidateDiagnostic(
                "output-selection", severity, output.status, pointer=f"/outputs/{index}/selection", **owner,
            ))
        if output.required and output.complete_required and output.coverage_status != "corroborated":
            diagnostics.append(GenerationCandidateDiagnostic(
                "output-coverage", "warning", output.coverage_status, pointer=f"/outputs/{index}/coverage", **owner,
            ))
        for code, statuses in (
            ("audio-dependency", (item.status for item in output.audio_dependencies)),
            ("score-dependency", (item.target.status for item in output.score_dependencies)),
        ):
            for evidence_index, status in enumerate(statuses):
                if status != "resolved":
                    severity = "warning" if status == "unsupported" else "error"
                    diagnostics.append(GenerationCandidateDiagnostic(code, severity, status, evidence_index=evidence_index, **owner))
    return tuple(diagnostics)


_TERMINAL_JOB_STATES = ("succeeded", "failed", "cancelled")


@dataclass(frozen=True, slots=True)
class GenerationJobProgress:
    phase_id: str
    completed_units: int
    total_units: int
    unit: str


@dataclass(frozen=True, slots=True)
class GenerationJobSnapshot:
    original: ByteSequence
    job_id: str
    request_id: str
    request_sha256: str
    sequence: int
    state: str
    cancellation_requested: bool
    candidate_ids: tuple[str, ...]
    progress: GenerationJobProgress | None


@dataclass(frozen=True, slots=True)
class GenerationSubmission:
    original: ByteSequence
    disposition: str
    job: GenerationJobSnapshot | None


@dataclass(frozen=True, slots=True)
class GenerationJobUpdate:
    status: str
    current: GenerationJobSnapshot
    received: GenerationJobSnapshot


def _job_envelope(original: ByteSequence, operation: str) -> dict:
    root = _object(parse_json(original.copy_bytes(), require_number_round_trip=True))
    if (
        root.get("protocol") != "OSTF-Generation-Exchange" or root.get("protocolVersion") != "1.1.0"
        or root.get("operation") != operation
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Unexpected Generation Exchange operation.")
    return root


@dataclass(frozen=True, slots=True)
class GenerationSubmissionDecision:
    disposition: str
    job_id: str | None = None
    code: str | None = None


class GenerationSubmissionLedger:
    """Local ledger for authoritatively approved submissions in one service namespace."""

    def __init__(self, service_namespace: str) -> None:
        if not isinstance(service_namespace, str) or not service_namespace:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a durable service namespace.")
        self._service_namespace = service_namespace
        self._requests: dict[tuple[str, str], tuple[tuple[ArtifactIdentity, ArtifactIdentity], str]] = {}
        self._keys: dict[tuple[str, str], tuple[tuple[ArtifactIdentity, ArtifactIdentity], str]] = {}
        self._jobs: set[str] = set()
        self._expired: set[str] = set()
        self._state_lost = False
        self._lock = Lock()

    @property
    def service_namespace(self) -> str:
        return self._service_namespace

    def register(self, requester: str, submit: GenerationSubmitBinding, new_job_id: str) -> GenerationSubmissionDecision:
        """Register an approved Submit for an identity authenticated by the host."""
        envelope = _job_envelope(submit.original, "submit")
        idempotency_key = _object(envelope.get("payload")).get("idempotencyKey")
        request = _object(parse_json(submit.request_bytes.copy_bytes(), require_number_round_trip=True))
        request_id = request.get("id")
        if not all(isinstance(value, str) and value for value in (requester, idempotency_key, request_id, new_job_id)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected requester, request, idempotency and proposed job identities.")
        fingerprint = submit.request_identity, submit.project.archive_identity
        key, request_key = (requester, idempotency_key), (requester, request_id)
        with self._lock:
            if self._state_lost:
                return GenerationSubmissionDecision("rejected", code="SERVICE_STATE_LOST")
            by_key = self._keys.get(key)
            if by_key is not None and by_key[0] != fingerprint:
                return GenerationSubmissionDecision("rejected", code="IDEMPOTENCY_CONFLICT")
            by_request = self._requests.get(request_key)
            if by_request is not None and by_request[0] != fingerprint:
                return GenerationSubmissionDecision("rejected", code="REQUEST_ID_CONFLICT")
            prior = by_key or by_request
            if prior is not None:
                if prior[1] in self._expired:
                    return GenerationSubmissionDecision("rejected", code="IDEMPOTENCY_EXPIRED")
                self._keys[key] = prior
                return GenerationSubmissionDecision("replayed", job_id=prior[1])
            if new_job_id in self._jobs:
                raise SdkError("SDK.INVALID_ARGUMENT", "The proposed job ID is already assigned.")
            record = fingerprint, new_job_id
            self._jobs.add(new_job_id)
            self._requests[request_key] = record
            self._keys[key] = record
            return GenerationSubmissionDecision("accepted", job_id=new_job_id)

    def expire(self, job_id: str) -> None:
        with self._lock:
            if job_id not in self._jobs:
                raise SdkError("SDK.INVALID_ARGUMENT", "Unknown job for expiry.")
            self._expired.add(job_id)

    def mark_state_lost(self) -> None:
        with self._lock:
            self._state_lost = True

    def active_job_ids(self) -> tuple[str, ...]:
        with self._lock:
            return tuple(job_id for job_id in self._jobs if job_id not in self._expired)

    def verify_advances_from(self, previous: "GenerationSubmissionLedger") -> None:
        with previous._lock:
            keys, requests, expired = previous._keys.copy(), previous._requests.copy(), previous._expired.copy()
            state_lost = previous._state_lost
        with self._lock:
            if (
                self.service_namespace != previous.service_namespace or (state_lost and not self._state_lost)
                or not expired <= self._expired
                or any(self._keys.get(key) != value for key, value in keys.items())
                or any(self._requests.get(key) != value for key, value in requests.items())
            ):
                raise SdkError("SDK.STALE_ARTIFACT", "Provider ledger would discard or change retained identity or state-loss evidence.")
            if state_lost and len(self._jobs) > len(requests):
                raise SdkError("SDK.STALE_ARTIFACT", "Cannot accept new jobs in a state-lost namespace.")

    def verify_retained_job(self, requester: str, submit: GenerationSubmitBinding, job_id: str) -> None:
        envelope = _job_envelope(submit.original, "submit")
        key = _object(envelope.get("payload")).get("idempotencyKey")
        identity = _object(parse_json(submit.request_bytes.copy_bytes(), require_number_round_trip=True)).get("id")
        with self._lock:
            record = self._keys.get((requester, key))
            request = self._requests.get((requester, identity))
            if (
                record is None or request is not record or record[1] != job_id
                or record[0] != (submit.request_identity, submit.project.archive_identity) or job_id in self._expired
            ):
                raise SdkError("SDK.STALE_ARTIFACT", "Retained job does not match the submission ledger.")

    def checkpoint(self, max_bytes: int) -> ByteSequence:
        with self._lock:
            keys: dict[str, list[str]] = {}
            for (_, key), (_, job_id) in self._keys.items():
                keys.setdefault(job_id, []).append(key)
            jobs = []
            for (requester, request_id), ((request, project), job_id) in self._requests.items():
                jobs.append({
                    "requester": requester, "requestId": request_id, "jobId": job_id,
                    "fingerprint": [request.sha256, request.byte_length, project.sha256, project.byte_length],
                    "keys": keys[job_id], "expired": job_id in self._expired,
                })
            root = {"version": 1, "serviceNamespace": self.service_namespace, "stateLost": self._state_lost, "jobs": jobs}
        return ByteSequence.capture(json.dumps(root, separators=(",", ":")).encode("utf-8"), max_bytes)

    @classmethod
    def restore(cls, service_namespace: str, source: bytes | bytearray, max_bytes: int) -> "GenerationSubmissionLedger":
        ledger = cls(service_namespace)
        root = _object(parse_json(ByteSequence.capture(source, max_bytes).copy_bytes(), require_number_round_trip=True))
        jobs, state_lost = root.get("jobs"), root.get("stateLost")
        if (
            not _count(root.get("version")) or root["version"] != 1 or root.get("serviceNamespace") != service_namespace
            or type(state_lost) is not bool or not isinstance(jobs, list)
        ):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Submission ledger checkpoint header.")
        for raw in jobs:
            row = _object(raw)
            requester, request_id, job_id, fingerprint, expired = (
                row.get(key) for key in ("requester", "requestId", "jobId", "fingerprint", "expired")
            )
            if (
                not all(isinstance(value, str) and value for value in (requester, request_id, job_id))
                or type(expired) is not bool or not isinstance(fingerprint, list) or len(fingerprint) != 4
                or not all(isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) for value in fingerprint[::2])
                or not all(_count(value) and value > 0 for value in fingerprint[1::2])
            ):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Submission ledger record.")
            aliases = _capability_list(row.get("keys"))
            request_key = requester, request_id
            if job_id in ledger._jobs or request_key in ledger._requests:
                raise SdkError("SDK.INVALID_STRUCTURE", "Duplicate job or Request in ledger checkpoint.")
            identities = (
                ArtifactIdentity(fingerprint[0], int(fingerprint[1])), ArtifactIdentity(fingerprint[2], int(fingerprint[3])),
            )
            record = identities, job_id
            ledger._jobs.add(job_id)
            ledger._requests[request_key] = record
            if expired:
                ledger._expired.add(job_id)
            for alias in aliases:
                key = requester, alias
                if key in ledger._keys:
                    raise SdkError("SDK.INVALID_STRUCTURE", "Duplicate submission key in ledger checkpoint.")
                ledger._keys[key] = record
        ledger._state_lost = state_lost
        return ledger


@dataclass(frozen=True, slots=True)
class GenerationCapabilities:
    original_request: ByteSequence
    original_reply: ByteSequence
    coverage: str
    capability_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class GenerationOfferFinding:
    pointer: str
    required: bool
    status: str


@dataclass(frozen=True, slots=True)
class GenerationOfferCorrelation:
    capability_id: object
    offer_id: object
    status: str
    findings: tuple[GenerationOfferFinding, ...] = ()
    resource_ids: tuple[str, ...] = ()


def _capability_list(
    value: object, allowed: tuple[str, ...] | None = None, *, allow_empty: bool = False,
) -> list[str]:
    if (
        not isinstance(value, list) or (not allow_empty and not value)
        or not all(isinstance(entry, str) and entry and (allowed is None or entry in allowed) for entry in value)
        or len(set(value)) != len(value)
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange capability list.")
    return value


def _capability_resource_ids(capability: dict) -> tuple[str, ...]:
    engine = _object(capability.get("engine"))
    ids = list(_capability_list(engine.get("configurationResourceIds", []), allow_empty=True))
    if "environmentResourceId" in engine:
        ids.extend(_capability_list([engine["environmentResourceId"]]))
    return tuple(dict.fromkeys(ids))


def _capability_resources(values: list) -> dict[str, dict]:
    resources = [_object(value) for value in values]
    _capability_list([item.get("id") for item in resources], allow_empty=True)
    for item in resources:
        digest = item.get("sha256")
        if (
            not isinstance(digest, str) or re.fullmatch(r"[0-9a-f]{64}", digest) is None
            or not _count(item.get("byteLength"))
            or not all(isinstance(item.get(key), str) and item[key] for key in ("kind", "mediaType", "uri"))
        ):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid advertised resource descriptor.")
    return {item["id"]: item for item in resources}


def inspect_generation_capabilities(
    request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int,
) -> GenerationCapabilities:
    """Read one explicit discovery exchange and retain its exact request and response."""
    original_request = ByteSequence.capture(request, max_message_bytes)
    original_reply = ByteSequence.capture(reply, max_message_bytes)
    query = _job_envelope(original_request, "capabilitiesRequest")
    response = _job_envelope(original_reply, "capabilitiesResponse")
    message_id = query.get("messageId")
    if not isinstance(message_id, str) or not message_id or response.get("inReplyTo") != message_id:
        raise SdkError("SDK.STALE_ARTIFACT", "Capabilities reply does not identify its request.")
    filters = _object(query.get("payload"))
    if "operations" in filters:
        _capability_list(filters["operations"], ("generate", "regenerate", "continue", "insert", "delete", "transform"))
    if "outputModes" in filters:
        _capability_list(filters["outputModes"], ("audio", "symbolic", "hybrid"))
    if "knownCapabilityIds" in filters:
        _capability_list(filters["knownCapabilityIds"], allow_empty=True)
    payload = _object(response.get("payload"))
    coverage, capabilities, resources = (payload.get(key) for key in ("coverage", "capabilities", "resources"))
    if coverage not in ("complete", "filtered") or not isinstance(capabilities, list) or not isinstance(resources, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid capabilities response.")
    records = [_object(item) for item in capabilities]
    capability_ids = _capability_list([item.get("id") for item in records], allow_empty=True)
    resource_records = _capability_resources(resources)
    for capability in records:
        offers = capability.get("offers")
        if not isinstance(offers, list):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected capability offers.")
        _capability_list([_object(item).get("id") for item in offers])
        if any(identifier not in resource_records for identifier in _capability_resource_ids(capability)):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Advertised capability references a missing resource descriptor.")
    return GenerationCapabilities(original_request, original_reply, coverage, tuple(capability_ids))


def correlate_generation_offer(
    discovery: GenerationCapabilities, submit: GenerationSubmitBinding,
) -> GenerationOfferCorrelation:
    """Corroborate the exact selected capability and one offer against discovery evidence."""
    request = _object(parse_json(submit.request_bytes.copy_bytes(), require_number_round_trip=True))
    response = _object(_job_envelope(discovery.original_reply, "capabilitiesResponse").get("payload"))
    capability_id, offer_id = request.get("engineCapabilityId"), request.get("offerId")
    selected = next((item for item in map(_object, response["capabilities"]) if item.get("id") == capability_id), None)
    if selected is None:
        status = "unconfirmed" if discovery.coverage == "filtered" else "not-advertised"
        return GenerationOfferCorrelation(capability_id, offer_id, status)
    _, document = _generation_companion(submit.project.project)
    stored = _unique_record(document.get("engines"), "id", capability_id)
    if not _equal_json(stored, selected):
        raise SdkError("SDK.STALE_ARTIFACT", "Advertised capability differs from the frozen capability.")
    resource_ids = _verify_capability_resources(selected, response["resources"], document, submit.resource_bindings)
    offer = _unique_record(selected.get("offers"), "id", offer_id)
    base = submit.base_context
    score = parse_json(base.read_member(base.score_path).copy_bytes()) if "maxDurationSeconds" in offer else None
    findings = _inspect_offer_features(request, offer, score, base)
    status = "advertised"
    if any(item.required for item in findings):
        status = "incompatible" if any(item.required and item.status == "incompatible" for item in findings) else "unconfirmed"
    return GenerationOfferCorrelation(capability_id, offer_id, status, findings, resource_ids)


def _verify_capability_resources(
    capability: dict, advertised: list, document: dict, bindings: tuple[GenerationResourceBinding, ...],
) -> tuple[str, ...]:
    available = _capability_resources(advertised)
    ids = _capability_resource_ids(capability)
    declared = document.get("resources")
    stored = {item["id"]: item for item in map(_object, declared)} if isinstance(declared, list) else {}
    bound = {item.id for item in bindings if item.source == "companion" and item.status == "bound"}
    for identifier in ids:
        expected, actual = available.get(identifier), stored.get(identifier)
        if expected is None or actual is None or identifier not in bound:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Capability resource is absent from discovery or the frozen Submit binding.")
        if any(expected[key] != actual.get(key) for key in ("kind", "mediaType", "sha256", "byteLength")):
            raise SdkError("SDK.STALE_ARTIFACT", "Advertised capability resource identity differs from the frozen Submit.")
    return ids


def _compare_draft_decimal_intervals(
    score: bytes, intervals: list[tuple[int, int]], offer: bytes, limit_path: tuple[str | int, ...],
) -> str:
    """Draft arithmetic for caller-selected step-tempo intervals."""
    _, read_ratio = _scoped_decimal_reader(score)
    return _compare_selected_decimal_intervals(read_ratio, intervals, offer, limit_path)


def _compare_selected_decimal_intervals(read_ratio, intervals, offer, limit_path):
    maximum = Fraction(*_scoped_decimal_ratio(offer, limit_path))
    if maximum <= 0:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a positive duration limit.")
    return _compare_duration_fractions(_duration_from_decimal_intervals(read_ratio, intervals), maximum)


def _duration_from_decimal_intervals(read_ratio, intervals):
    if len(intervals) > 128:
        raise SdkError("SDK.RESOURCE_LIMIT", "Exact duration supports up to 128 intervals.")
    if not intervals or any(type(tick_count) is not int or not 0 < tick_count <= MAX_SAFE_INTEGER or
                            type(tempo_index) is not int or not 0 <= tempo_index <= MAX_SAFE_INTEGER
                            for tempo_index, tick_count in intervals):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected intervals with positive Tick counts and nonnegative tempo indices.")
    ppq = Fraction(*read_ratio(("ppq",)))
    if ppq <= 0 or ppq.denominator != 1:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected valid PPQ.")
    duration = Fraction()
    for tempo_index, tick_count in intervals:
        bpm = Fraction(*read_ratio(("timeline", "tempoChanges", tempo_index, "bpm")))
        if not 0 < bpm <= 1000:
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected valid BPM.")
        duration += Fraction(60 * tick_count, ppq.numerator) / bpm
        if max(duration.numerator.bit_length(), duration.denominator.bit_length()) > 2048:
            raise SdkError("SDK.NUMBER_RANGE", "Exact duration accumulation exceeds 2048 bits.")
    return duration


def _compare_duration_fractions(duration: Fraction, maximum: Fraction) -> str:
    if maximum <= 0:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a positive duration limit.")
    elapsed_product = duration.numerator * maximum.denominator
    limit_product = maximum.numerator * duration.denominator
    if max(elapsed_product.bit_length(), limit_product.bit_length()) > 2048:
        raise SdkError("SDK.NUMBER_RANGE", "Exact duration comparison exceeds 2048 bits.")
    return "incompatible" if elapsed_product > limit_product else "within-limit"


def compare_candidate_source_duration_limit(
    score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, start_tick: int, duration_ticks: int,
) -> str:
    """Compare a candidate Score's Source Tick range to the literal decimal Offer limit."""
    source = ByteSequence.capture(score, max_document_bytes)
    limit_bytes = ByteSequence.capture(offer, max_document_bytes)
    value, read_ratio = _scoped_decimal_reader(source.copy_bytes())
    root = _object(value)
    if root.get("format") != "OSTF" or root.get("version") != "6.0.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a candidate OSTF 6.0.0 Score.")
    if (not _count(start_tick) or not _count(duration_ticks) or not duration_ticks or
            not _count(start_tick + duration_ticks)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a positive Source Tick interval.")
    start, end = int(start_tick), int(start_tick) + int(duration_ticks)
    duration = _object(root.get("timeline")).get("duration")
    if not _count(duration) or end > duration:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Source Tick range requires a covering Timeline duration.")
    return _compare_decimal_source_ranges(read_ratio, root, [(start, end)], limit_bytes.copy_bytes(), ("maxDurationSeconds",))


def compare_candidate_frame_duration_limit(
    archive: bytes | bytearray, limits: OstfpLimits, offer: bytes | bytearray, max_document_bytes: int, *,
    asset_id: str, start_frame: int, frame_count: int,
) -> str:
    """Compare Source Frames of bound PCM audio with a literal decimal Offer limit."""
    if (not isinstance(asset_id, str) or not asset_id or not _count(start_frame) or not _count(frame_count)
            or not frame_count or not _count(start_frame + frame_count)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected an audio asset ID and a positive Source Frame interval.")
    limit = Fraction(*_scoped_decimal_ratio(ByteSequence.capture(offer, max_document_bytes).copy_bytes(), ("maxDurationSeconds",)))
    project = inspect_native_ostfp_candidate(archive, limits)
    rate = _bound_source_frame_rate(project, {"assetId": asset_id, "startFrame": start_frame, "frameCount": frame_count})
    if rate == "unsupported":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a supported PCM WAVE source.")
    if rate == "unresolved":
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Source Frame range requires a matching bound audio asset.")
    return _compare_duration_fractions(Fraction(int(frame_count), rate), limit)


def compare_draft_visit_duration_limit(
    score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *,
    performance_plan_id: str, visit_id: str, start_tick: int, duration_ticks: int,
) -> str:
    """Compare a draft finite Visit range to an Offer's literal decimal duration limit."""
    score_bytes = ByteSequence.capture(score, max_document_bytes)
    offer_bytes = ByteSequence.capture(offer, max_document_bytes)
    return _compare_draft_decimal_visit_duration(score_bytes.copy_bytes(), performance_plan_id, visit_id,
                                                start_tick, duration_ticks, offer_bytes.copy_bytes(), ("maxDurationSeconds",))


def _compare_draft_decimal_visit_duration(source, plan_id, visit_id, start, length, offer, limit_path):
    """Resolve one finite Visit's Performance Tick range for the draft decimal comparison."""
    if not _count(start) or not _count(length) or not length or not _count(start + length):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a positive Performance Tick interval.")
    value, read_ratio = _scoped_decimal_reader(source)
    score = _object(value)
    if score.get("format") != "OSTF" or score.get("version") not in ("5.4.0", "6.0.0-draft.1", "6.0.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an OSTF 5.4.0, 6.0.0-draft.1 or 6.0.0 candidate Score.")
    duration = _object(score.get("timeline")).get("duration", MAX_SAFE_INTEGER)
    window = _finite_visit_window(score, int(duration), plan_id, visit_id) if _count(duration) else None
    if window is None or start < window[0] or start + length > window[0] + window[1]:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Performance Tick range does not resolve within the selected Visit.")
    ranges = _selected_visit_source_ranges(window, int(start), int(start) + int(length))
    return _compare_decimal_source_ranges(read_ratio, score, ranges, offer, limit_path)


def _selected_visit_source_ranges(window, start, end):
    offset, _, segments = window
    for a, b in segments:
        next_offset = offset + (b - a)
        lower, upper = max(start, offset), min(end, next_offset)
        if lower < upper:
            yield a + (lower - offset), a + (upper - offset)
        offset = next_offset


def _compare_decimal_source_ranges(read_ratio, score, ranges, offer, limit_path):
    return _compare_selected_decimal_intervals(read_ratio, _decimal_source_intervals(_source_tempos(score), ranges), offer, limit_path)


def _decimal_source_intervals(tempos, ranges):
    if not tempos:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Selected source range has no effective tempo.")
    intervals = []
    tempo_starts = [at for at, _ in tempos]
    for first, last in ranges:
        tempo_index = bisect_right(tempo_starts, first) - 1
        if tempo_index < 0:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Selected source range has no effective tempo.")
        for index in range(tempo_index, len(tempos)):
            at = tempo_starts[index]
            if at >= last:
                break
            next_at = tempo_starts[index + 1] if index + 1 < len(tempos) else last
            tick_count = min(next_at, last) - max(at, first)
            if len(intervals) == 128:
                raise SdkError("SDK.RESOURCE_LIMIT", "Exact duration supports up to 128 intervals.")
            intervals.append((index, int(tick_count)))
    return intervals


def _draft_freeze_frame_counter(score: ByteSequence):
    value, read_ratio = _scoped_decimal_reader(score.copy_bytes())
    root = _object(value)
    timeline_end = _object(root.get("timeline")).get("duration")
    tempos = _source_tempos(root)

    def count_frames(end_tick: int, sample_rate: int) -> int:
        if not _count(timeline_end) or end_tick > timeline_end:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Freeze endpoint requires a covering Timeline duration.")
        duration = _duration_from_decimal_intervals(read_ratio, _decimal_source_intervals(tempos, [(0, end_tick)]))
        frames = (duration.numerator * sample_rate + duration.denominator - 1) // duration.denominator
        if frames > MAX_SAFE_INTEGER:
            raise SdkError("SDK.NUMBER_RANGE", "Freeze frame count exceeds the safe range.")
        return frames

    return count_frames


def _compare_offer_duration(
    request: dict, score: object, limit: object, snapshot: OstfpInspection | None = None,
) -> str:
    if request.get("operation") not in ("transform", "regenerate", "delete"):
        return "unconfirmed"
    target = _resolve_pointer(request, "/scope/target", None)
    if _resolve_pointer(target, "/contextId", None) != request.get("baseContextId"):
        return "unconfirmed"
    duration = _resolve_pointer(score, "/timeline/duration", None)
    ppq = _resolve_pointer(score, "/ppq", None)
    if type(limit) not in (int, float) or not isfinite(limit) or limit <= 0:
        return "unconfirmed"
    maximum = Fraction(limit)
    intervals = []
    if _resolve_pointer(target, "/wholeProject", None) is not True:
        ranges = _resolve_pointer(target, "/ranges", None)
        if (
            not isinstance(ranges, list) or len(ranges) != 1
            or not isinstance(target, dict) or "entities" in target or "jsonPointers" in target
        ):
            return "unconfirmed"
        range_ = _object(ranges[0])
        domain = range_.get("domain")
        if domain == "source-frames":
            frames = range_.get("frameCount")
            if snapshot is None or not _count(frames):
                return "unconfirmed"

            rate = _bound_source_frame_rate(snapshot, range_)
            if not isinstance(rate, int):
                return "unconfirmed"
            return "incompatible" if Fraction(int(frames), rate) > maximum else "within-limit"
        at, length = range_.get("startTick"), range_.get("durationTicks")
        if not _count(at) or not _count(length) or not length or not _count(at + length) or not _count(duration):
            return "unconfirmed"
        start, end = int(at), int(at) + int(length)
        if domain == "source-ticks" and end <= duration:
            intervals.append((start, end))
        elif domain == "performance-ticks":
            window = _finite_visit_window(_object(score), int(duration), range_.get("performancePlanId"), range_.get("visitId"))
            if window is None or start < window[0] or end > window[0] + window[1]:
                return "unconfirmed"
            intervals.extend(_selected_visit_source_ranges(window, int(start), int(end)))
        else:
            return "unconfirmed"
    else:
        if not _count(duration):
            return "unconfirmed"
        intervals.append((0, int(duration)))
    if not _count(ppq) or not ppq:
        return "unconfirmed"
    tempos = _source_tempos(_object(score))
    if not tempos or any(start < tempos[0][0] for start, _ in intervals):
        return "unconfirmed"
    elapsed = Fraction()
    tempo_starts = [at for at, _ in tempos]
    for start, end in intervals:
        first = bisect_right(tempo_starts, start) - 1
        for i in range(first, len(tempos)):
            at, bpm = tempos[i]
            if at >= end:
                break
            next_at = tempos[i + 1][0] if i + 1 < len(tempos) else end
            ticks = min(end, next_at) - max(start, at)
            if ticks <= 0:
                continue
            elapsed += Fraction(60 * ticks, int(ppq)) / bpm
            if elapsed.numerator.bit_length() > 4096 or elapsed.denominator.bit_length() > 4096:
                return "unconfirmed"
            if elapsed > maximum:
                return "incompatible"
    return "within-limit"


def _inspect_offer_features(
    request: dict, offer: dict, score: object = None, snapshot: OstfpInspection | None = None,
) -> tuple[GenerationOfferFinding, ...]:
    def rows(value: object) -> list[dict]:
        return [_object(item) for item in value] if isinstance(value, list) else []

    def supports(values: object, value: object) -> bool:
        return isinstance(values, list) and value in values

    findings = []

    def require(supported: bool, pointer: str, required: bool = True) -> None:
        if not supported:
            findings.append(GenerationOfferFinding(pointer, required, "incompatible"))

    require(supports(offer.get("operations"), request.get("operation")), "/operation")
    require(supports(offer.get("outputModes"), request.get("outputMode")), "/outputMode")
    requested_count, offered_count = request.get("candidateCount"), offer.get("maxCandidateCount")
    require(
        _count(requested_count) and 1 <= requested_count <= 256
        and ("maxCandidateCount" not in offer or (_count(offered_count) and requested_count <= offered_count)),
        "/candidateCount",
    )
    language, languages = _resolve_pointer(request, "/prompt/language", None), offer.get("languages")
    if isinstance(language, str):
        if not isinstance(languages, list) or not languages:
            findings.append(GenerationOfferFinding("/prompt/language", True, "unconfirmed"))
        else:
            require(any(isinstance(tag, str) and tag.lower() == language.lower() for tag in languages), "/prompt/language")
    if "maxDurationSeconds" in offer:
        status = _compare_offer_duration(request, score, offer["maxDurationSeconds"], snapshot)
        if status != "within-limit":
            findings.append(GenerationOfferFinding("/scope/target", True, status))
    for index, item in enumerate(rows(request.get("conditioning"))):
        require(supports(offer.get("conditioningKinds"), item.get("kind")), f"/conditioning/{index}/kind")
    outputs = rows(request.get("outputRequirements"))
    for index, item in enumerate(outputs):
        required = item.get("priority") == "required"
        require(supports(offer.get("outputKinds"), item.get("kind")), f"/outputRequirements/{index}/kind", required)
        require(
            supports(offer.get("granularities"), item.get("granularity")), f"/outputRequirements/{index}/granularity", required,
        )
        if "audioFormat" in item:
            require(
                any(_equal_json(value, item["audioFormat"]) for value in rows(offer.get("audioFormats"))),
                f"/outputRequirements/{index}/audioFormat", required,
            )
    for index, item in enumerate(rows(request.get("editRequirements"))):
        matches = [output for output in outputs if output.get("id") == item.get("outputRequirementId")]
        supported = (
            len(matches) == 1 and supports(offer.get("materialDomains"), item.get("materialDomain"))
            and any(
                edit.get("action") == item.get("action") and supports(edit.get("methods"), item.get("method"))
                and supports(edit.get("granularities"), matches[0].get("granularity"))
                and edit.get("featureId") == item.get("featureId") and edit.get("featureVersion") == item.get("featureVersion")
                for edit in rows(offer.get("editSupport"))
            )
        )
        require(supported, f"/editRequirements/{index}", item.get("priority") == "required")
    for index, item in enumerate(rows(request.get("constraints"))):
        supported = supports(offer.get("constraintKinds"), item.get("kind"))
        required = item.get("priority") == "required"
        require(supported, f"/constraints/{index}/kind", required)
        if supported and item.get("kind") == "custom" and "featureId" in item:
            findings.append(GenerationOfferFinding(f"/constraints/{index}/featureId", required, "unconfirmed"))
    return tuple(findings)


def _job_snapshot(value: object, submit: GenerationSubmitBinding, original: ByteSequence) -> GenerationJobSnapshot:
    job = _object(value)
    request = _object(parse_json(submit.request_bytes.copy_bytes(), require_number_round_trip=True))
    request_id = job.get("requestId")
    if not isinstance(request_id, str) or request_id != request.get("id") or job.get("requestSha256") != submit.request_identity.sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Job Request binding changed.")
    job_id, sequence, state = job.get("jobId"), job.get("sequence"), job.get("state")
    cancelled, candidates, requested_count = job.get("cancellationRequested"), job.get("candidateIds"), request.get("candidateCount")
    diagnostics = job.get("diagnostics")
    if (
        not isinstance(job_id, str) or not job_id or not _count(sequence)
        or state not in ("queued", "running", *_TERMINAL_JOB_STATES)
        or type(cancelled) is not bool or not isinstance(candidates, list)
        or not all(isinstance(identifier, str) and identifier for identifier in candidates)
        or len(set(candidates)) != len(candidates)
        or (sequence == 0 and (state != "queued" or cancelled or candidates))
        or not _count(requested_count) or not 1 <= requested_count <= 256 or len(candidates) > requested_count
        or (state == "succeeded" and len(candidates) != requested_count)
        or (state == "failed" and (not isinstance(diagnostics, list)
                                    or not any(_object(item).get("severity") == "error" for item in diagnostics)))
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange JobSnapshot.")
    progress = None
    if "progress" in job:
        view = _object(job["progress"])
        phase, completed, total, unit = (view.get(key) for key in ("phaseId", "completedUnits", "totalUnits", "unit"))
        if (
            not isinstance(phase, str) or not phase or not _count(completed) or not _count(total)
            or not 1 <= total or completed > total or unit not in ("work", "frames", "candidates")
        ):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange progress.")
        progress = GenerationJobProgress(phase, int(completed), int(total), unit)
    return GenerationJobSnapshot(
        original, job_id, request_id, submit.request_identity.sha256, int(sequence), state, cancelled, tuple(candidates), progress,
    )


def inspect_generation_submission(
    message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding,
) -> GenerationSubmission:
    """Correlate accepted, replayed or rejected Submission to the exact Submit."""
    original = ByteSequence.capture(message, max_message_bytes)
    root = _job_envelope(original, "submission")
    submit_root = _job_envelope(submit.original, "submit")
    payload = _object(root.get("payload"))
    request = _object(parse_json(submit.request_bytes.copy_bytes(), require_number_round_trip=True))
    if not isinstance(submit_root.get("messageId"), str) or root.get("inReplyTo") != submit_root["messageId"]:
        raise SdkError("SDK.STALE_ARTIFACT", "Submission reply does not identify the Submit.")
    disposition = payload.get("disposition")
    if disposition == "rejected":
        diagnostics = payload.get("diagnostics")
        if (
            payload.get("requestId") != request.get("id") or payload.get("requestSha256") != submit.request_identity.sha256
            or not isinstance(diagnostics, list) or not diagnostics
            or {"job", "engineCapability", "offerId"} & payload.keys()
        ):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid rejected Submission binding.")
        return GenerationSubmission(original, disposition, None)
    if disposition not in ("accepted", "replayed") or {"requestId", "requestSha256"} & payload.keys():
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Submission disposition.")
    _, document = _generation_companion(submit.project.project)
    capability = _unique_record(document.get("engines"), "id", request.get("engineCapabilityId"))
    if not _equal_json(capability, payload.get("engineCapability")) or payload.get("offerId") != request.get("offerId"):
        raise SdkError("SDK.STALE_ARTIFACT", "Submission capability or offer changed.")
    job = _job_snapshot(payload.get("job"), submit, original)
    if disposition == "accepted" and job.sequence != 0:
        raise SdkError("SDK.INVALID_STRUCTURE", "Initial acceptance requires sequence zero.")
    return GenerationSubmission(original, disposition, job)


def inspect_generation_job_state(
    message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding,
    previous: GenerationJobSnapshot,
) -> GenerationJobUpdate:
    """Retain the highest bound Job State and distinguish stale delivery from replay."""
    original = ByteSequence.capture(message, max_message_bytes)
    root = _job_envelope(original, "jobState")
    received = _job_snapshot(root.get("payload"), submit, original)
    return _compare_job_state(root.get("payload"), received, submit, previous)


def _compare_job_state(
    value: object, received: GenerationJobSnapshot, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot,
) -> GenerationJobUpdate:
    if received.job_id != previous.job_id:
        raise SdkError("SDK.STALE_ARTIFACT", "Job ID changed.")
    prior_snapshot = _retained_job_value(previous.original)
    prior = _job_snapshot(prior_snapshot, submit, previous.original)
    if received.sequence < previous.sequence:
        return GenerationJobUpdate("stale", previous, received)
    if received.sequence == previous.sequence and _equal_json(value, prior_snapshot):
        return GenerationJobUpdate("replayed", previous, received)
    before, after = prior.progress, received.progress
    progress_changed = (
        before is not None and after is not None and before.phase_id == after.phase_id
        and (before.unit != after.unit or before.total_units != after.total_units or after.completed_units < before.completed_units)
    )
    if (
        received.sequence == previous.sequence or previous.state in _TERMINAL_JOB_STATES or progress_changed
        or (previous.state == "running" and received.state == "queued")
        or (previous.state == "queued" and received.state == "succeeded" and received.sequence == previous.sequence + 1)
        or (previous.cancellation_requested and not received.cancellation_requested)
        or received.candidate_ids[:len(previous.candidate_ids)] != previous.candidate_ids
    ):
        raise SdkError("SDK.STALE_ARTIFACT", "Job State sequence or transition conflicts with the current snapshot.")
    return GenerationJobUpdate("advanced", received, received)


def _retained_job_value(original: ByteSequence) -> object:
    root = _object(parse_json(original.copy_bytes(), require_number_round_trip=True))
    payload = _object(root.get("payload"))
    if root.get("protocol") != "OSTF-Generation-Exchange" or root.get("protocolVersion") != "1.1.0":
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a retained Generation Exchange 1.1 envelope.")
    if root.get("operation") == "jobState":
        return payload
    if root.get("operation") in ("submission", "cancellation"):
        return payload.get("job")
    raise SdkError("SDK.INVALID_STRUCTURE", "Expected a retained Job Snapshot envelope.")


@dataclass(frozen=True, slots=True)
class GenerationCancellationReply:
    original_request: ByteSequence
    disposition: str
    status: str
    current: GenerationJobSnapshot
    received: GenerationJobSnapshot


def inspect_generation_cancellation_reply(
    cancel_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int,
    submit: GenerationSubmitBinding, previous: GenerationJobSnapshot,
) -> GenerationCancellationReply:
    """Correlate a cancellation acknowledgement without projecting a terminal outcome."""
    original_request = ByteSequence.capture(cancel_request, max_message_bytes)
    request = _job_envelope(original_request, "cancel")
    cancel = _object(request.get("payload"))
    message_id, reason = request.get("messageId"), cancel.get("reason")
    if not isinstance(message_id, str) or not message_id or ("reason" in cancel and (not isinstance(reason, str) or not reason)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid cancellation request.")
    if cancel.get("jobId") != previous.job_id or cancel.get("requestSha256") != submit.request_identity.sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Cancellation request does not bind the retained job.")
    original_reply = ByteSequence.capture(reply, max_message_bytes)
    response = _job_envelope(original_reply, "cancellation")
    if response.get("inReplyTo") != message_id:
        raise SdkError("SDK.STALE_ARTIFACT", "Cancellation reply does not identify its request.")
    payload = _object(response.get("payload"))
    received = _job_snapshot(payload.get("job"), submit, original_reply)
    disposition, diagnostics = payload.get("disposition"), payload.get("diagnostics")
    if (
        disposition not in ("requested", "already-terminal", "denied")
        or (disposition == "requested" and (
            received.state in _TERMINAL_JOB_STATES or not received.cancellation_requested or received.sequence < 1
        ))
        or (disposition == "already-terminal" and received.state not in _TERMINAL_JOB_STATES)
        or (disposition == "denied" and (not isinstance(diagnostics, list) or not diagnostics))
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Cancellation disposition conflicts with the returned snapshot.")
    update = _compare_job_state(payload.get("job"), received, submit, previous)
    return GenerationCancellationReply(original_request, disposition, update.status, update.current, update.received)


@dataclass(frozen=True, slots=True)
class GenerationStatusReply:
    original_request: ByteSequence
    reply_binding: str
    status: str
    current: GenerationJobSnapshot
    received: GenerationJobSnapshot


def inspect_generation_status_reply(
    status_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int,
    submit: GenerationSubmitBinding, previous: GenerationJobSnapshot,
) -> GenerationStatusReply:
    """Correlate a polling reply to its actual request and the retained complete snapshot."""
    original_request = ByteSequence.capture(status_request, max_message_bytes)
    request = _job_envelope(original_request, "statusRequest")
    payload = _object(request.get("payload"))
    cursor = payload.get("afterSequence")
    message_id = request.get("messageId")
    if (
        not isinstance(message_id, str) or not message_id
        or ("afterSequence" in payload and (not _count(cursor) or cursor > previous.sequence))
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid status request message ID or cursor.")
    if payload.get("jobId") != previous.job_id or payload.get("requestSha256") != submit.request_identity.sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Status request does not bind the retained job.")
    original_reply = ByteSequence.capture(reply, max_message_bytes)
    response = _job_envelope(original_reply, "jobState")
    sequence = _object(response.get("payload")).get("sequence")
    if ("inReplyTo" in response and response["inReplyTo"] != message_id) or (_count(cursor) and _count(sequence) and sequence < cursor):
        raise SdkError("SDK.STALE_ARTIFACT", "Polling reply does not match the request or its cursor.")
    update = inspect_generation_job_state(original_reply.copy_bytes(), max_message_bytes, submit, previous)
    return GenerationStatusReply(
        original_request, "message-id" if "inReplyTo" in response else "job-and-cursor",
        update.status, update.current, update.received,
    )


@dataclass(frozen=True, slots=True)
class GenerationCandidateCorrelation:
    status: str
    candidate: GenerationCandidateBinding
    job: GenerationJobSnapshot


def correlate_generation_candidate(
    candidate: GenerationCandidateBinding, job: GenerationJobSnapshot, prior: GenerationCandidateBinding | None = None,
) -> GenerationCandidateCorrelation:
    """Corroborate delivery against a retained job without inventing a missing snapshot."""
    if (candidate.job_id, candidate.request_id, candidate.request_sha256) != (job.job_id, job.request_id, job.request_sha256):
        raise SdkError("SDK.STALE_ARTIFACT", "Candidate belongs to a different job or Request.")
    if prior is not None:
        current_payload = _object(_job_envelope(candidate.original, "candidate").get("payload"))
        prior_payload = _object(_job_envelope(prior.original, "candidate").get("payload"))
        if (
            (prior.job_id, prior.request_id, prior.request_sha256, prior.candidate_id, prior.published_at_sequence)
            != (candidate.job_id, candidate.request_id, candidate.request_sha256, candidate.candidate_id, candidate.published_at_sequence)
            or not _equal_json(prior_payload.get("candidate"), current_payload.get("candidate"))
            or prior.artifact.archive_identity != candidate.artifact.archive_identity
        ):
            raise SdkError("SDK.STALE_ARTIFACT", "Candidate redelivery changed immutable publication identity.")
    listed = candidate.candidate_id in job.candidate_ids
    if candidate.published_at_sequence > job.sequence:
        if listed or job.state in _TERMINAL_JOB_STATES:
            raise SdkError("SDK.STALE_ARTIFACT", "Publication sequence conflicts with retained Job State.")
        return GenerationCandidateCorrelation("awaiting-job-state", candidate, job)
    if not listed:
        raise SdkError("SDK.STALE_ARTIFACT", "Job State omits a candidate already claimed as published.")
    return GenerationCandidateCorrelation("listed", candidate, job)


@dataclass(frozen=True, slots=True)
class GenerationJobHistory:
    current: GenerationJobSnapshot
    snapshots: tuple[GenerationJobSnapshot, ...]
    candidates: tuple[GenerationCandidateCorrelation, ...]
    missing_publication_ids: tuple[str, ...]


def inspect_generation_job_history(
    submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...],
    publications: tuple[GenerationCandidateBinding, ...] = (),
) -> GenerationJobHistory:
    """Validate available history without synthesizing missing sequences."""
    entries = []
    for snapshot in snapshots:
        value = _retained_job_value(snapshot.original)
        entries.append((value, _job_snapshot(value, submit, snapshot.original)))
    entries.sort(key=lambda entry: entry[1].sequence)
    retained: list[GenerationJobSnapshot] = []
    phases: dict[str, GenerationJobProgress] = {}
    for value, snapshot in entries:
        if retained and _compare_job_state(value, snapshot, submit, retained[-1]).status == "replayed":
            continue
        progress = snapshot.progress
        if progress is not None:
            before = phases.get(progress.phase_id)
            if before is not None and (
                progress.unit != before.unit or progress.total_units != before.total_units
                or progress.completed_units < before.completed_units
            ):
                raise SdkError("SDK.STALE_ARTIFACT", "Historical progress conflicts within a retained phase.")
            phases[progress.phase_id] = progress
        retained.append(snapshot)
    if not retained:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected at least one retained Job Snapshot.")
    current = retained[-1]
    published: dict[str, GenerationCandidateBinding] = {}
    candidates = []
    for candidate in publications:
        for snapshot in retained[:-1]:
            correlate_generation_candidate(candidate, snapshot)
        candidates.append(correlate_generation_candidate(candidate, current, published.get(candidate.candidate_id)))
        published.setdefault(candidate.candidate_id, candidate)
    return GenerationJobHistory(
        current, tuple(retained), tuple(candidates),
        tuple(identifier for identifier in current.candidate_ids if identifier not in published),
    )


_GENERATION_DIAGNOSTIC_CODES = frozenset({
    "STRUCTURE_INVALID", "FAMILY_UNSUPPORTED", "CAPABILITY_UNSUPPORTED", "RESOURCE_UNAVAILABLE",
    "RESOURCE_HASH_MISMATCH", "CONTEXT_MISMATCH", "REQUEST_ID_CONFLICT", "IDEMPOTENCY_CONFLICT",
    "IDEMPOTENCY_EXPIRED", "SERVICE_STATE_LOST", "JOB_UNKNOWN", "JOB_OWNERSHIP_MISMATCH",
    "SEQUENCE_CONFLICT", "STATE_CONFLICT", "LIMIT_EXCEEDED", "INTERNAL_ERROR",
    "AUTHORIZATION_REQUIRED", "CANCEL_DENIED", "CONTRACT_UNMET",
})


@dataclass(frozen=True, slots=True)
class GenerationWireDiagnostic:
    code: str
    severity: str
    message: str | None
    requirement_ids: tuple[str, ...]
    resource_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class GenerationDiagnosticNotice:
    original: ByteSequence
    message_id: str
    in_reply_to: str | None
    job_id: str | None
    request_sha256: str | None
    diagnostics: tuple[GenerationWireDiagnostic, ...]


def inspect_generation_diagnostic(
    message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding,
    expected_job_id: str | None = None, expected_reply_to: str | None = None,
) -> GenerationDiagnosticNotice:
    """Read a wire diagnostic and bind every identity the sender actually supplied."""
    original = ByteSequence.capture(message, max_message_bytes)
    root = _job_envelope(original, "diagnostic")
    message_id, in_reply_to = root.get("messageId"), root.get("inReplyTo")
    payload = _object(root.get("payload"))
    job_id, digest, diagnostics = (payload.get(key) for key in ("jobId", "requestSha256", "diagnostics"))
    if (
        not isinstance(message_id, str) or not message_id
        or ("inReplyTo" in root and (not isinstance(in_reply_to, str) or not in_reply_to))
        or ("jobId" in payload and (not isinstance(job_id, str) or not job_id or digest is None))
        or ("requestSha256" in payload and (not isinstance(digest, str) or re.fullmatch(r"[0-9a-f]{64}", digest) is None))
        or not isinstance(diagnostics, list) or not diagnostics
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange diagnostic envelope.")
    if (
        (in_reply_to is not None and expected_reply_to is not None and in_reply_to != expected_reply_to)
        or (job_id is not None and expected_job_id is not None and job_id != expected_job_id)
        or (digest is not None and digest != submit.request_identity.sha256)
    ):
        raise SdkError("SDK.STALE_ARTIFACT", "Diagnostic identities do not match the retained exchange.")
    entries = []
    for value in diagnostics:
        record = _object(value)
        code, severity, detail = (record.get(key) for key in ("code", "severity", "message"))
        if (
            not isinstance(code, str) or code not in _GENERATION_DIAGNOSTIC_CODES
            or severity not in ("info", "warning", "error")
            or ("message" in record and (not isinstance(detail, str) or not detail))
        ):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange diagnostic record.")
        entries.append(GenerationWireDiagnostic(
            code, severity, detail,
            tuple(_capability_list(record.get("requirementIds", []), allow_empty=True)),
            tuple(_capability_list(record.get("resourceIds", []), allow_empty=True)),
        ))
    return GenerationDiagnosticNotice(original, message_id, in_reply_to, job_id, digest, tuple(entries))


@dataclass(frozen=True, slots=True)
class GenerationClientJob:
    history: GenerationJobHistory
    diagnostics: tuple[GenerationDiagnosticNotice, ...]


def inspect_generation_client_job(
    submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...],
    publications: tuple[GenerationCandidateBinding, ...],
    diagnostic_messages: tuple[bytes | bytearray, ...], max_diagnostic_bytes: int,
) -> GenerationClientJob:
    """Reconcile locally supplied job evidence without using diagnostics as state transitions."""
    history = inspect_generation_job_history(submit, snapshots, publications)
    diagnostics = tuple(
        inspect_generation_diagnostic(message, max_diagnostic_bytes, submit, history.current.job_id)
        for message in diagnostic_messages
    )
    return GenerationClientJob(history, diagnostics)


@dataclass(frozen=True, slots=True)
class GenerationProviderJob:
    requester: str
    request_path: str
    submit: GenerationSubmitBinding
    history: GenerationJobHistory


@dataclass(frozen=True, slots=True)
class GenerationProviderCheckpoint:
    ledger: GenerationSubmissionLedger
    jobs: tuple[GenerationProviderJob, ...]


def _read_checkpoint_hex(value: object) -> bytes:
    if not isinstance(value, str) or len(value) % 2 or re.search(r"[^0-9a-f]", value):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid checkpoint byte field.")
    return bytes.fromhex(value)


def restore_generation_provider_checkpoint(
    service_namespace: str, source: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits,
) -> GenerationProviderCheckpoint:
    """Restore and recheck original messages and archives in a joint provider checkpoint."""
    root = _object(parse_json(ByteSequence.capture(source, max_bytes).copy_bytes(), require_number_round_trip=True))
    jobs = root.get("jobs")
    if not _count(root.get("version")) or root["version"] != 1 or not isinstance(jobs, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation provider checkpoint.")
    ledger = GenerationSubmissionLedger.restore(service_namespace, _read_checkpoint_hex(root.get("ledger")), max_bytes)
    outstanding = set(ledger.active_job_ids())
    restored = []
    for row in map(_object, jobs):
        requester, path, snapshots, publications = (
            row.get(key) for key in ("requester", "requestPath", "snapshots", "publications")
        )
        if (
            not isinstance(requester, str) or not isinstance(path, str)
            or not isinstance(snapshots, list) or not snapshots or not isinstance(publications, list)
        ):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid retained Generation provider job.")
        submit = inspect_generation_submit_binding(
            _read_checkpoint_hex(row.get("submit")), max_message_bytes, max_message_bytes,
            _read_checkpoint_hex(row.get("project")), limits, path,
        )
        parsed = []
        for value in snapshots:
            original = ByteSequence.capture(_read_checkpoint_hex(value), max_message_bytes)
            parsed.append(_job_snapshot(_retained_job_value(original), submit, original))
        current = inspect_generation_job_history(submit, tuple(parsed)).current
        if current.job_id not in outstanding:
            raise SdkError("SDK.STALE_ARTIFACT", "Unexpected or duplicate retained job.")
        outstanding.remove(current.job_id)
        ledger.verify_retained_job(requester, submit, current.job_id)
        candidates = tuple(
            inspect_generation_candidate_binding(
                _read_checkpoint_hex(item.get("message")), max_message_bytes, submit, current.job_id,
                _read_checkpoint_hex(item.get("project")), limits,
            ) for item in map(_object, publications)
        )
        history = inspect_generation_job_history(submit, tuple(parsed), candidates)
        if history.missing_publication_ids or any(candidate.status != "listed" for candidate in history.candidates):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Retained job and candidate publications must form one complete checkpoint.")
        restored.append(GenerationProviderJob(requester, path, submit, history))
    if outstanding:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Active ledger jobs are missing from the provider checkpoint.")
    return GenerationProviderCheckpoint(ledger, tuple(restored))


def save_generation_provider_checkpoint(
    storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None,
    ledger: GenerationSubmissionLedger, jobs: tuple[GenerationProviderJob, ...],
    max_bytes: int, max_message_bytes: int, limits: OstfpLimits,
) -> EfficientCheckpointWrite:
    """Validate and atomically publish one complete provider checkpoint."""
    encoded_bytes = 0

    def encode(data: ByteSequence) -> str:
        nonlocal encoded_bytes
        encoded_bytes += data.byte_length * 2
        if encoded_bytes > max_bytes:
            raise SdkError("SDK.RESOURCE_LIMIT", "Provider checkpoint exceeds the byte limit.")
        return data.copy_bytes().hex()

    root = {
        "version": 1,
        "ledger": encode(ledger.checkpoint(max_bytes)),
        "jobs": [{
            "requester": job.requester, "requestPath": job.request_path,
            "submit": encode(job.submit.original), "project": encode(job.submit.project.project.original),
            "snapshots": [encode(snapshot.original) for snapshot in job.history.snapshots],
            "publications": [{
                "message": encode(item.candidate.original), "project": encode(item.candidate.artifact.project.original),
            } for item in job.history.candidates],
        } for job in jobs],
    }
    data = ByteSequence.capture(json.dumps(root, separators=(",", ":")).encode("utf-8"), max_bytes)
    next_checkpoint = restore_generation_provider_checkpoint(
        ledger.service_namespace, data.copy_bytes(), max_bytes, max_message_bytes, limits,
    )
    if expected_revision is not None:
        stored = storage.read(storage_key)
        if stored is None or stored.revision != expected_revision:
            return EfficientCheckpointWrite("conflict")
        previous = restore_generation_provider_checkpoint(
            ledger.service_namespace, stored.bytes.copy_bytes(), max_bytes, max_message_bytes, limits,
        )
        next_checkpoint.ledger.verify_advances_from(previous.ledger)
        next_jobs = {job.history.current.job_id: job for job in next_checkpoint.jobs}
        for job in previous.jobs:
            later = next_jobs.get(job.history.current.job_id)
            if later is None:
                if job.history.current.state not in _TERMINAL_JOB_STATES:
                    raise SdkError("SDK.STALE_ARTIFACT", "Cannot expire a retained nonterminal job.")
                continue
            sequences = {snapshot.sequence for snapshot in later.history.snapshots}
            if any(snapshot.sequence not in sequences for snapshot in job.history.snapshots):
                raise SdkError("SDK.STALE_ARTIFACT", "Provider checkpoint would discard a retained Job Snapshot.")
            inspect_generation_job_history(
                later.submit, job.history.snapshots + later.history.snapshots,
                tuple(item.candidate for item in job.history.candidates + later.history.candidates),
            )
    return save_efficient_checkpoint(storage, storage_key, expected_revision, data, max_bytes)


@dataclass(frozen=True, slots=True)
class GenerationProviderSubmitResult:
    state: str
    revision: str | None = None
    reconciled: bool = False
    response: ByteSequence | None = None


def commit_generation_provider_submit(
    storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None,
    service_namespace: str, requester: str, submit: GenerationSubmitBinding, request_path: str,
    proposed_job_id: str, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits,
) -> GenerationProviderSubmitResult:
    """Commit an approved Submit before exposing its acceptance or replay response."""
    saved = storage.read(storage_key)
    if (saved.revision if saved is not None else None) != expected_revision:
        return GenerationProviderSubmitResult("conflict")
    restored = (
        restore_generation_provider_checkpoint(service_namespace, saved.bytes.copy_bytes(), max_bytes, max_message_bytes, limits)
        if saved is not None else GenerationProviderCheckpoint(GenerationSubmissionLedger(service_namespace), ())
    )
    ledger, jobs = restored.ledger, list(restored.jobs)
    envelope = _job_envelope(submit.original, "submit")
    request = _object(parse_json(submit.request_bytes.copy_bytes(), require_number_round_trip=True))
    message_id = envelope.get("messageId")
    if not isinstance(message_id, str) or not message_id or not isinstance(response_message_id, str) or not response_message_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected Submit and response message IDs.")
    decision = ledger.register(requester, submit, proposed_job_id)
    if decision.disposition == "rejected":
        payload = {
            "disposition": "rejected", "requestId": request.get("id"), "requestSha256": submit.request_identity.sha256,
            "diagnostics": [{"code": decision.code, "severity": "error"}],
        }
    else:
        _, document = _generation_companion(submit.project.project)
        capability = _unique_record(document.get("engines"), "id", request.get("engineCapabilityId"))
        prior = next((entry for entry in jobs if entry.history.current.job_id == decision.job_id), None)
        if decision.disposition == "replayed" and prior is None:
            raise SdkError("SDK.STALE_ARTIFACT", "Retained replay job has no durable snapshot.")
        job = _retained_job_value(prior.history.current.original) if prior is not None else {
            "jobId": decision.job_id, "requestId": request.get("id"), "requestSha256": submit.request_identity.sha256,
            "sequence": 0, "state": "queued", "cancellationRequested": False, "candidateIds": [],
        }
        payload = {"disposition": decision.disposition, "job": job, "engineCapability": capability, "offerId": request.get("offerId")}
    response = ByteSequence.capture(json.dumps({
        "protocol": "OSTF-Generation-Exchange", "protocolVersion": "1.1.0", "operation": "submission",
        "messageId": response_message_id, "inReplyTo": message_id, "payload": payload,
    }, separators=(",", ":")).encode("utf-8"), max_message_bytes)
    reply = inspect_generation_submission(response.copy_bytes(), max_message_bytes, submit)
    if reply.job is None:
        return GenerationProviderSubmitResult("rejected", response=response)
    if reply.disposition == "accepted":
        jobs.append(GenerationProviderJob(requester, request_path, submit, inspect_generation_job_history(submit, (reply.job,))))
    write = save_generation_provider_checkpoint(
        storage, storage_key, expected_revision, ledger, tuple(jobs), max_bytes, max_message_bytes, limits,
    )
    return GenerationProviderSubmitResult(
        write.state, write.revision, write.reconciled, response if write.state == "saved" else None,
    )


@dataclass(frozen=True, slots=True)
class GenerationProviderCandidateResult:
    state: str
    revision: str | None = None
    reconciled: bool = False
    publication: ByteSequence | None = None
    job_state: ByteSequence | None = None


def commit_generation_provider_candidate(
    storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str,
    service_namespace: str, requester: str, job_id: str, publication: bytes | bytearray,
    result_project: bytes | bytearray, state_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits,
) -> GenerationProviderCandidateResult:
    """Commit a verified candidate and its next running Job State as one revision."""
    stored = storage.read(storage_key)
    if stored is None or stored.revision != expected_revision:
        return GenerationProviderCandidateResult("conflict")
    restored = restore_generation_provider_checkpoint(
        service_namespace, stored.bytes.copy_bytes(), max_bytes, max_message_bytes, limits,
    )
    retained = next(
        (job for job in restored.jobs if job.requester == requester and job.history.current.job_id == job_id), None,
    )
    if retained is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "No retained job for this requester.")
    if not isinstance(state_message_id, str) or not state_message_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a Job State message ID.")
    submit, history = retained.submit, retained.history
    current = history.current
    candidate = inspect_generation_candidate_binding(publication, max_message_bytes, submit, job_id, result_project, limits)
    prior = next(
        (item.candidate for item in history.candidates if item.candidate.candidate_id == candidate.candidate_id), None,
    )

    def encode_state(payload: object) -> ByteSequence:
        return ByteSequence.capture(json.dumps({
            "protocol": "OSTF-Generation-Exchange", "protocolVersion": "1.1.0", "operation": "jobState",
            "messageId": state_message_id, "payload": payload,
        }, separators=(",", ":")).encode("utf-8"), max_message_bytes)

    if prior is not None:
        correlate_generation_candidate(candidate, current, prior)
        return GenerationProviderCandidateResult(
            "replayed", stored.revision, publication=candidate.original,
            job_state=encode_state(_retained_job_value(current.original)),
        )
    if current.state != "running" or candidate.published_at_sequence != current.sequence + 1:
        raise SdkError("SDK.STALE_ARTIFACT", "New publication must advance a running job by one sequence.")
    if (
        candidate.active_context_status != "match" or candidate.base_context_status != "match"
        or any(resource.status != "bound" for resource in candidate.resource_bindings)
    ):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Publication context or explicit resource closure is unconfirmed.")
    state = encode_state({
        **_object(_retained_job_value(current.original)), "sequence": candidate.published_at_sequence,
        "candidateIds": (*current.candidate_ids, candidate.candidate_id),
    })
    next_snapshot = inspect_generation_job_state(state.copy_bytes(), max_message_bytes, submit, current).current
    updated = inspect_generation_job_history(
        submit, (*history.snapshots, next_snapshot), (*[item.candidate for item in history.candidates], candidate),
    )
    jobs = tuple(
        GenerationProviderJob(job.requester, job.request_path, job.submit, updated) if job is retained else job
        for job in restored.jobs
    )
    write = save_generation_provider_checkpoint(
        storage, storage_key, expected_revision, restored.ledger, jobs, max_bytes, max_message_bytes, limits,
    )
    return GenerationProviderCandidateResult(
        write.state, write.revision, write.reconciled,
        candidate.original if write.state == "saved" else None, state if write.state == "saved" else None,
    )


def respond_generation_provider_job(
    storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str,
    service_namespace: str, requester: str, message: bytes | bytearray, response_message_id: str, allow_cancel: bool,
    max_bytes: int, max_message_bytes: int, limits: OstfpLimits,
) -> GenerationProviderSubmitResult:
    """Reply to a job control request using the authenticated host's requester scope."""
    original = ByteSequence.capture(message, max_message_bytes)
    view = _object(parse_json(original.copy_bytes(), require_number_round_trip=True))
    operation = view.get("operation")
    if (
        operation not in ("statusRequest", "cancel") or not isinstance(requester, str) or not requester
        or not isinstance(response_message_id, str) or not response_message_id
    ):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a job control operation and host identities.")
    request = _job_envelope(original, operation)
    payload = _object(request.get("payload"))
    message_id = request.get("messageId")
    job_id, digest, cursor, reason = (payload.get(key) for key in ("jobId", "requestSha256", "afterSequence", "reason"))
    if (
        not isinstance(message_id, str) or not message_id or not isinstance(job_id, str) or not job_id
        or not isinstance(digest, str) or re.fullmatch(r"[0-9a-f]{64}", digest) is None
        or ("afterSequence" in payload and not _count(cursor))
        or ("reason" in payload and (not isinstance(reason, str) or not reason))
    ):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Generation Exchange job control request.")

    def encode(kind: str, body: object) -> ByteSequence:
        return ByteSequence.capture(json.dumps({
            "protocol": "OSTF-Generation-Exchange", "protocolVersion": "1.1.0", "messageId": response_message_id,
            "inReplyTo": message_id, "operation": kind, "payload": body,
        }, separators=(",", ":")).encode("utf-8"), max_message_bytes)

    stored = storage.read(storage_key)
    if stored is None or stored.revision != expected_revision:
        return GenerationProviderSubmitResult("conflict")
    restored = restore_generation_provider_checkpoint(
        service_namespace, stored.bytes.copy_bytes(), max_bytes, max_message_bytes, limits,
    )
    retained = next((
        job for job in restored.jobs
        if job.requester == requester and job.history.current.job_id == job_id and job.history.current.request_sha256 == digest
    ), None)

    def reply(kind: str, body: object) -> GenerationProviderSubmitResult:
        return GenerationProviderSubmitResult("replied", stored.revision, response=encode(kind, body))

    if retained is None:
        return reply("diagnostic", {"diagnostics": [{"code": "JOB_UNKNOWN", "severity": "error"}]})
    submit, history = retained.submit, retained.history
    current = history.current
    snapshot = _retained_job_value(current.original)
    if operation == "statusRequest":
        if _count(cursor) and cursor > current.sequence:
            return reply("diagnostic", {
                "jobId": job_id, "requestSha256": digest, "diagnostics": [{"code": "SEQUENCE_CONFLICT", "severity": "error"}],
            })
        return reply("jobState", snapshot)
    if current.state in _TERMINAL_JOB_STATES:
        return reply("cancellation", {"disposition": "already-terminal", "job": snapshot})
    if allow_cancel is not True:
        return reply("cancellation", {"disposition": "denied", "job": snapshot,
                                      "diagnostics": [{"code": "CANCEL_DENIED", "severity": "error"}]})
    if current.cancellation_requested:
        return reply("cancellation", {"disposition": "requested", "job": snapshot})
    response = encode("cancellation", {
        "disposition": "requested",
        "job": {**_object(snapshot), "sequence": current.sequence + 1, "cancellationRequested": True},
    })
    update = inspect_generation_cancellation_reply(original.copy_bytes(), response.copy_bytes(), max_message_bytes, submit, current)
    next_history = inspect_generation_job_history(
        submit, (*history.snapshots, update.current), tuple(item.candidate for item in history.candidates),
    )
    jobs = tuple(
        GenerationProviderJob(job.requester, job.request_path, job.submit, next_history) if job is retained else job
        for job in restored.jobs
    )
    write = save_generation_provider_checkpoint(
        storage, storage_key, expected_revision, restored.ledger, jobs, max_bytes, max_message_bytes, limits,
    )
    return GenerationProviderSubmitResult(write.state, write.revision, write.reconciled, response if write.state == "saved" else None)


@dataclass(frozen=True, slots=True)
class GenerationProviderJobStateResult:
    state: str
    revision: str | None = None
    reconciled: bool = False
    job_state: ByteSequence | None = None


def commit_generation_provider_job_state(
    storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str,
    service_namespace: str, requester: str, job_id: str, message: bytes | bytearray,
    max_bytes: int, max_message_bytes: int, limits: OstfpLimits,
) -> GenerationProviderJobStateResult:
    """Commit a trusted worker update. Publication and cancellation use their dedicated operations."""
    stored = storage.read(storage_key)
    if stored is None or stored.revision != expected_revision:
        return GenerationProviderJobStateResult("conflict")
    restored = restore_generation_provider_checkpoint(
        service_namespace, stored.bytes.copy_bytes(), max_bytes, max_message_bytes, limits,
    )
    retained = next((
        job for job in restored.jobs if job.requester == requester and job.history.current.job_id == job_id
    ), None)
    if retained is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "No retained job for this requester.")
    submit, history = retained.submit, retained.history
    current = history.current
    update = inspect_generation_job_state(message, max_message_bytes, submit, current)
    if update.status == "replayed":
        return GenerationProviderJobStateResult("replayed", stored.revision, job_state=update.received.original)
    next_snapshot = update.current
    if (
        update.status != "advanced" or next_snapshot.sequence != current.sequence + 1
        or next_snapshot.cancellation_requested != current.cancellation_requested
        or next_snapshot.candidate_ids != current.candidate_ids
    ):
        raise SdkError("SDK.STALE_ARTIFACT", "Worker update must advance one sequence and retain cancellation and publication state.")
    previous_value = _object(_retained_job_value(current.original))
    next_value = _object(_retained_job_value(next_snapshot.original))
    if _equal_json(previous_value, {**next_value, "sequence": previous_value["sequence"]}):
        raise SdkError("SDK.INVALID_STRUCTURE", "A new sequence requires a changed job snapshot.")
    updated = inspect_generation_job_history(
        submit, (*history.snapshots, next_snapshot), tuple(item.candidate for item in history.candidates),
    )
    jobs = tuple(
        GenerationProviderJob(job.requester, job.request_path, job.submit, updated) if job is retained else job
        for job in restored.jobs
    )
    write = save_generation_provider_checkpoint(
        storage, storage_key, expected_revision, restored.ledger, jobs, max_bytes, max_message_bytes, limits,
    )
    return GenerationProviderJobStateResult(
        write.state, write.revision, write.reconciled, next_snapshot.original if write.state == "saved" else None,
    )


def read_generation_provider_submission(
    storage: EfficientCheckpointStorage, storage_key: str, service_namespace: str,
    requester: str, original_submit: bytes | bytearray, response_message_id: str,
    max_bytes: int, max_message_bytes: int, limits: OstfpLimits,
    *, authorize: Callable[[], bool] | None = None,
) -> ByteSequence | None:
    """Recover the authenticated requester's retained Submission without creating work."""
    def check_authorization() -> None:
        if authorize is not None and authorize() is not True:
            raise SdkError("SDK.STALE_ARTIFACT", "Submission recovery authorization expired or was revoked.")

    check_authorization()
    original = ByteSequence.capture(original_submit, max_message_bytes)
    envelope = _job_envelope(original, "submit")
    message_id = envelope.get("messageId")
    if (not isinstance(requester, str) or not requester or not isinstance(message_id, str) or not message_id
            or not isinstance(response_message_id, str) or not response_message_id):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected an authenticated requester and message IDs.")
    stored = storage.read(storage_key)
    if stored is None:
        check_authorization()
        return None
    restored = restore_generation_provider_checkpoint(
        service_namespace, stored.bytes.copy_bytes(), max_bytes, max_message_bytes, limits,
    )
    retained = next((job for job in restored.jobs if job.requester == requester and job.submit.original == original), None)
    if retained is None:
        check_authorization()
        return None
    request = _object(parse_json(retained.submit.request_bytes.copy_bytes(), require_number_round_trip=True))
    _, document = _generation_companion(retained.submit.project.project)
    capability = _unique_record(document.get("engines"), "id", request.get("engineCapabilityId"))
    response = ByteSequence.capture(json.dumps({
        "protocol": "OSTF-Generation-Exchange", "protocolVersion": "1.1.0", "operation": "submission",
        "messageId": response_message_id, "inReplyTo": message_id,
        "payload": {"disposition": "replayed", "job": _retained_job_value(retained.history.current.original),
                    "engineCapability": capability, "offerId": request.get("offerId")},
    }, separators=(",", ":")).encode(), max_message_bytes)
    inspect_generation_submission(response.copy_bytes(), max_message_bytes, retained.submit)
    check_authorization()
    return response
