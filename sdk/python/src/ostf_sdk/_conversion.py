"""Explicit conversion from an inspected package to its exact Score member."""

from dataclasses import dataclass, field
from collections.abc import Sequence
from typing import Generic, TypeVar
import json
import re

from . import ArtifactIdentity, ByteSequence, Diagnostic, SdkError, _require_count
from ._generation_exchange import _inspect_context
from ._native_evidence import author_draft_evidence, verify_draft_evidence
from ._package_evidence import CANDIDATE_PACKAGE_EVIDENCE_FAMILY, CANDIDATE_PACKAGE_EVIDENCE_VERSION, build_package_evidence
from ._native_generation import _encode_request, author_draft_generation_request
from ._package import (
    MigrationBlocker, MigrationProfileDeclaration, OstfpInspection, OstfpMigrationSource, inspect_native_ostfp_candidate,
    inspect_native_ostfp_draft, inspect_ostfp,
    inspect_ostfp_migration_source,
    _DRAFT_AUTHORED_DSP_EXAMPLE, _DRAFT_COMPANION_VERSIONS, _companion_needs_draft_migration_review,
    _is_draft_authored_dsp_example, _record, _records, _inspect_declared_resource_registry, _RENDER_SCORE_EDIT_NAMESPACE,
    _rewrite_draft_score_edit_production, _rewrite_draft_score_metadata,
)
from ._json import _append_validated_root_array_member, _insert_validated_nested_string, _omit_validated_root_array_items, _replace_validated_nested_string, _remove_validated_object_field, _rewrite_validated_object_array, parse_json
from ._core import CoreInspection, _inspect_core_value, inspect_core
from ._native_history import NativeHistoryEntry
from ._native_session import (BaselinePreparedSession, _author_bound_baseline_prepared_session, _migrate_prepared_session_snapshot,
                              _PREPARED_SESSION_CANDIDATE_FAMILY, _PREPARED_SESSION_CANDIDATE_VERSION)
from ._validation import (_core_resource_declarations, inspect_core_migration_source, inspect_native_core_candidate, inspect_native_core_draft,
                          validate_core_song_references)
from ._validation import validate_core_special_track_references
from ._zip import OstfpLimits, _write_stored_ostfp
from ._zip_path import zip_path_key

_RENDER_MIGRATION_NAMESPACE = "org.ostf.render-migration"
_RENDER_CANDIDATE_MIGRATION_NAMESPACE = "org.ostf.render-candidate-migration"
_RENDER_PROJECTION_NAMESPACE = "org.ostf.render-baseline-projection"


@dataclass(frozen=True, slots=True)
class NativeOstfpMigrationPlan:
    original: ByteSequence
    history_identity: ArtifactIdentity
    eligible: bool
    blockers: tuple[MigrationBlocker, ...]
    reissue_audio_renders: bool = False
    archive_reproducibility_path: str | None = None
    archive_generation_path: str | None = None
    archive_optional_supplement_path: str | None = None
    target_score_version: str = field(default="6.0.0-draft.1", init=False)
    target_package_version: str = field(default="2.0.0-draft.1", init=False)


def plan_native_ostfp_migration(
    source: OstfpMigrationSource, *, reissue_audio_renders: bool = False, archive_reproducibility_path: str | None = None,
    archive_generation_path: str | None = None,
    archive_optional_supplement_path: str | None = None,
) -> NativeOstfpMigrationPlan:
    """Determine eligibility for the package prototype without writing or rebinding it."""
    if archive_reproducibility_path is not None and not any(
            row.role == "reproducibility" and row.path == archive_reproducibility_path for row in source.profiles):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected an explicitly selected Reproducibility member.")
    if archive_generation_path is not None and not any(
            row.role == "generation" and row.path == archive_generation_path for row in source.profiles):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected an explicitly selected Generation member.")
    if archive_optional_supplement_path is not None:
        project = source.inspection
        if (project is None or archive_optional_supplement_path not in project.opaque_document_paths
                or archive_optional_supplement_path in project.required_opaque_document_paths
                or not any(row.role == "supplement" and row.path == archive_optional_supplement_path for row in source.profiles)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an explicitly selected optional supplement member.")
    return _plan_package_migration(source, reissue_audio_renders is True, archived_path=archive_reproducibility_path,
                                   archived_generation_path=archive_generation_path, archived_supplement_path=archive_optional_supplement_path)


@dataclass(frozen=True, slots=True)
class OstfpMigrationEvidenceBinding:
    asset_id: str
    asset_path: str
    original: ByteSequence


@dataclass(frozen=True, slots=True)
class OstfpMigrationEvidenceResource:
    resource_id: str
    resource_kind: str
    kind: str
    uri: str
    identity: ArtifactIdentity
    media_type: str
    dependencies: tuple[str, ...]
    binding: OstfpMigrationEvidenceBinding | None


@dataclass(frozen=True, slots=True)
class OstfpMigrationEvidence:
    path: str
    original: ByteSequence
    identity: ArtifactIdentity
    resources: tuple[OstfpMigrationEvidenceResource, ...]


@dataclass(frozen=True, slots=True)
class OstfpMigrationEvidenceExtraction:
    plan: NativeOstfpMigrationPlan
    evidence: tuple[OstfpMigrationEvidence, ...]


def extract_ostfp_migration_evidence(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationEvidenceExtraction:
    """Read exact baseline evidence members requiring explicit reissue for draft migration."""
    preflight = inspect_ostfp_migration_source(source, limits)
    plan = plan_native_ostfp_migration(preflight)
    project = preflight.inspection
    if project is None:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an inspectable baseline OSTFP.")
    manifest = _record(parse_json(project.read_member("manifest.json").copy_bytes()))
    descriptors = {row["path"]: row for row in _records(manifest["documents"])}
    assets = {asset.id: asset for asset in preflight.assets}
    bindings = {(row["documentPath"], row["resourceKind"], row["resourceId"]): row["assetId"]
                for row in _records(manifest["bindings"])}
    evidence = []
    for blocker in plan.blockers:
        if blocker.code == "draft-evidence-reissue-required" and blocker.path is not None:
            original = project.read_member(blocker.path)
            kind, registry = _inspect_declared_resource_registry(original, descriptors[blocker.path], False)
            resources = []
            for resource_id, resource in registry.items():
                asset_id = bindings.get((blocker.path, kind, resource_id))
                binding = None if asset_id is None else OstfpMigrationEvidenceBinding(
                    asset_id, assets[asset_id].path, project.resolve_resource(blocker.path, kind, resource_id))
                resources.append(OstfpMigrationEvidenceResource(
                    resource_id, kind, resource["kind"], resource["uri"], ArtifactIdentity(resource["sha256"], int(resource["byteLength"])),
                    resource["mediaType"], tuple(resource.get("dependencies", ())) if kind == "reproducibilityResource" else (),
                    binding))
            evidence.append(OstfpMigrationEvidence(blocker.path, original, original.identify(), tuple(resources)))
    return OstfpMigrationEvidenceExtraction(plan, tuple(evidence))


@dataclass(frozen=True, slots=True)
class HistoricalGenerationContext:
    document_path: str
    context_id: str
    was_active: bool
    project_resource_id: str
    snapshot_identity: ArtifactIdentity | None
    diagnostic: Diagnostic | None


@dataclass(frozen=True, slots=True)
class HistoricalGenerationRequest:
    document_path: str
    request_id: str
    base: HistoricalGenerationContext | None
    diagnostic: Diagnostic | None


@dataclass(frozen=True, slots=True)
class HistoricalGenerationCandidate:
    document_path: str
    candidate_id: str
    request_id: str | None
    base: HistoricalGenerationContext | None
    output: HistoricalGenerationContext | None
    diagnostic: Diagnostic | None


@dataclass(frozen=True, slots=True)
class OstfpGenerationReissuePlan:
    plan: NativeOstfpMigrationPlan
    contexts: tuple[HistoricalGenerationContext, ...]
    requests: tuple[HistoricalGenerationRequest, ...]
    candidates: tuple[HistoricalGenerationCandidate, ...]


def _historical_generation_rows(values: object, kind: str) -> dict[str, dict]:
    result = {}
    for row in _records(values):
        identifier = row.get("id")
        if not isinstance(identifier, str) or not identifier or identifier in result:
            raise SdkError("SDK.INVALID_STRUCTURE", f"Missing or ambiguous historical Generation {kind} ID.")
        result[identifier] = row
    return result


def _historical_context(index: dict[str, HistoricalGenerationContext], identifier: object) -> HistoricalGenerationContext | None:
    return index.get(identifier) if isinstance(identifier, str) else None


def _missing_historical_reference(kind: str) -> Diagnostic:
    return Diagnostic("SDK.UNRESOLVED_RESOURCE", f"Missing historical Generation {kind}.")


def plan_ostfp_generation_reissue(
    source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits,
) -> OstfpGenerationReissuePlan:
    """Inspect historical Generation contexts before any draft evidence is reissued."""
    return _inspect_historical_generation(extract_ostfp_migration_evidence(source, limits), snapshot_limits)


def _inspect_historical_generation(
    extraction: OstfpMigrationEvidenceExtraction, snapshot_limits: OstfpLimits,
) -> OstfpGenerationReissuePlan:
    contexts = []
    requests = []
    candidates = []
    for member in extraction.evidence:
        document = _record(parse_json(member.original.copy_bytes()))
        if document.get("profile") != "OSTF-Generative-Music":
            continue
        resources = {resource.resource_id: resource for resource in member.resources}
        by_context = {}
        for context in _records(document.get("contexts")):
            context_id, resource_id = context.get("id"), context.get("projectResourceId")
            if not isinstance(context_id, str) or not context_id or context_id in by_context or not isinstance(resource_id, str):
                raise SdkError("SDK.INVALID_STRUCTURE", "Missing or ambiguous Generation context identity.")
            resource = resources.get(resource_id)
            diagnostic = None
            try:
                if resource is None or resource.binding is None:
                    raise SdkError("SDK.UNRESOLVED_RESOURCE", "Historical snapshot resource is not bound.")
                if resource.kind != "snapshot-project" or resource.media_type != "application/vnd.ostf-project+zip":
                    raise SdkError("SDK.INVALID_STRUCTURE", "Historical context resource is not declared as an OSTFP.")
                _inspect_context(resource.binding.original, context, snapshot_limits)
            except SdkError as error:
                if error.diagnostic.code == "SDK.INVALID_ARGUMENT":
                    raise
                diagnostic = error.diagnostic
            inspected = HistoricalGenerationContext(member.path, context_id, context_id == document.get("activeContextId"),
                                                    resource_id, resource.identity if resource is not None and resource.binding is not None else None,
                                                    diagnostic)
            contexts.append(inspected)
            by_context[context_id] = inspected
        request_rows = _historical_generation_rows(document.get("requests", []), "request")
        candidate_rows = _historical_generation_rows(document.get("candidates", []), "candidate")
        for request_id, row in request_rows.items():
            base = _historical_context(by_context, row.get("baseContextId"))
            diagnostic = _missing_historical_reference("request base context") if base is None else base.diagnostic
            requests.append(HistoricalGenerationRequest(member.path, request_id, base, diagnostic))
        for candidate_id, row in candidate_rows.items():
            base = _historical_context(by_context, row.get("baseContextId"))
            output = _historical_context(by_context, row.get("outputContextId"))
            request_id = row.get("requestId")
            request = request_rows.get(request_id) if isinstance(request_id, str) else None
            if request is None:
                diagnostic = _missing_historical_reference("candidate request")
            elif base is None or output is None:
                diagnostic = _missing_historical_reference("candidate base or output context")
            elif request.get("baseContextId") != row.get("baseContextId"):
                diagnostic = Diagnostic("SDK.STALE_ARTIFACT", "Historical candidate base differs from its request base.")
            else:
                diagnostic = base.diagnostic or output.diagnostic
            candidates.append(HistoricalGenerationCandidate(member.path, candidate_id,
                              request_id if isinstance(request_id, str) else None, base, output, diagnostic))
    return OstfpGenerationReissuePlan(extraction.plan, tuple(contexts), tuple(requests), tuple(candidates))


@dataclass(frozen=True, slots=True)
class MigratedGenerationContext:
    historical: HistoricalGenerationContext
    migration: "NativeOstfpMigration"
    context: ByteSequence
    context_identity: ArtifactIdentity


def author_migrated_generation_context(
    source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits, *,
    source_context_id: str, context_id: str, max_document_bytes: int,
) -> MigratedGenerationContext:
    """Migrate a verified historical musical snapshot and author a new external draft Context."""
    extraction = extract_ostfp_migration_evidence(source, limits)
    historical = _inspect_historical_generation(extraction, snapshot_limits)
    selected = next((row for row in historical.contexts if row.context_id == source_context_id), None)
    if selected is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Historical Generation context was not found.")
    if selected.diagnostic is not None:
        raise SdkError(selected.diagnostic.code, selected.diagnostic.message)
    if any(row.context_id == context_id for row in historical.contexts):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a new Generation context ID.")
    evidence = next(row for row in extraction.evidence if row.path == selected.document_path)
    resource = next((row for row in evidence.resources if row.resource_id == selected.project_resource_id), None)
    if resource is None or resource.binding is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Historical snapshot resource is not bound.")
    migration = migrate_ostfp_to_native_draft(resource.binding.original.copy_bytes(), snapshot_limits)
    binding = author_draft_evidence(migration.output.copy_bytes(), snapshot_limits, kind="generation-context",
                                   identifier=context_id, history_id="source")
    context = ByteSequence.capture(json.dumps(binding, ensure_ascii=False, separators=(",", ":")).encode("utf-8"),
                                   max_document_bytes)
    return MigratedGenerationContext(selected, migration, context, context.identify())


def inspect_migrated_generation_lineage(
    source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits,
    context: bytes | bytearray, max_context_bytes: int, *,
    candidate_id: str, context_role: str, snapshot_limits: OstfpLimits,
) -> dict[str, object]:
    """Associate fresh draft Context evidence with one explicitly selected historical candidate."""
    return _build_migrated_generation_lineage(source, limits, draft, draft_limits, context, max_context_bytes,
                                              candidate_id, context_role, snapshot_limits)


def _build_migrated_generation_lineage(
    source, limits, draft, draft_limits, context, max_context_bytes, candidate_id, context_role, snapshot_limits,
    new_request_id=None,
) -> dict[str, object]:
    if context_role not in ("base", "output"):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a historical candidate base or output Context.")
    extraction = extract_ostfp_migration_evidence(source, limits)
    historical = _inspect_historical_generation(extraction, snapshot_limits)
    if new_request_id is not None and any(row.request_id == new_request_id for row in historical.requests):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a new Generation request ID.")
    candidate = next((row for row in historical.candidates if row.candidate_id == candidate_id), None)
    if candidate is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Historical Generation candidate was not found.")
    if candidate.diagnostic is not None:
        raise SdkError(candidate.diagnostic.code, candidate.diagnostic.message)
    selected = candidate.base if context_role == "base" else candidate.output
    member = next((row for row in extraction.evidence if row.path == candidate.document_path), None)
    if selected is None or selected.snapshot_identity is None or member is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Historical Context lineage is incomplete.")
    verified = verify_draft_evidence(draft, draft_limits, context, max_context_bytes)
    if verified.binding["kind"] != "generation-context" or any(row.context_id == verified.binding["id"]
                                                               for row in historical.contexts):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a new draft Generation Context.")
    manifest = _record(parse_json(verified.project.read_member("manifest.json").copy_bytes()))
    linkage = verified.binding.get("historicalSource", {})
    if (linkage.get("artifact") != selected.snapshot_identity.as_dict()
            or manifest.get("migration", {}).get("sourceHistoryId") != linkage.get("id")):
        raise SdkError("SDK.STALE_ARTIFACT", "Draft Context does not derive from the selected historical snapshot.")
    resource = next((row for row in member.resources if row.resource_id == selected.project_resource_id), None)
    if resource is None or resource.binding is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Historical snapshot resource is not bound.")
    replay = migrate_ostfp_to_native_draft(resource.binding.original.copy_bytes(), draft_limits)
    subject = verified.binding["subject"]["artifact"]
    if replay.output_identity.as_dict() != subject:
        raise SdkError("SDK.STALE_ARTIFACT", "Draft Context does not bind the replayed migration output.")
    return {
        "historical": {"packageIdentity": extraction.plan.history_identity.as_dict(), "documentIdentity": member.identity.as_dict(),
                       "documentPath": member.path, "requestId": candidate.request_id, "candidateId": candidate.candidate_id,
                       "contextRole": context_role, "contextId": selected.context_id,
                       "snapshotIdentity": selected.snapshot_identity.as_dict()},
        "fresh": {"contextId": verified.binding["id"], "contextIdentity": verified.original.identify().as_dict(),
                  "packageIdentity": subject},
    }


@dataclass(frozen=True, slots=True)
class MigratedGenerationRequest:
    lineage: dict[str, object]
    binding: dict[str, object]
    request: ByteSequence
    request_identity: ArtifactIdentity


def author_migrated_generation_request(
    source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits,
    context: bytes | bytearray, max_document_bytes: int, *,
    candidate_id: str, context_role: str, snapshot_limits: OstfpLimits,
    identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str,
) -> MigratedGenerationRequest:
    """Author a new request from the verified migrated Context and return lineage separately."""
    draft_bytes = ByteSequence.capture(draft, draft_limits.max_archive_bytes).copy_bytes()
    context_bytes = ByteSequence.capture(context, max_document_bytes).copy_bytes()
    lineage = _build_migrated_generation_lineage(source, limits, draft_bytes, draft_limits, context_bytes, max_document_bytes,
                                                  candidate_id, context_role, snapshot_limits, identifier)
    binding = author_draft_generation_request(draft_bytes, draft_limits, context_bytes, max_document_bytes, identifier=identifier,
                                              track_id=track_id, start_tick=start_tick,
                                              duration_ticks=duration_ticks, instruction=instruction)
    request = ByteSequence.capture(_encode_request(binding), max_document_bytes)
    return MigratedGenerationRequest(lineage, binding, request, request.identify())


def _plan_package_migration(source, reissue_audio_renders, allowed_render_extension=None, prepared_session_path=None,
                            archived_path=None, archived_generation_path=None, archived_supplement_path=None):
    blockers = tuple(item for item in source.blockers if item.code != "target-format-not-finalized")
    review = []
    dsp = next((profile for profile in source.profiles if profile.role == "dsp"), None)
    dsp_pinned = dsp is not None and source.inspection is not None and "productionSha256" in _record(
        parse_json(source.inspection.read_member(dsp.path).copy_bytes()))
    graph_ids = set(source.inspection.dsp_graph_ids) if source.inspection is not None else set()
    for profile in source.profiles[1:]:
        if ((profile.role == "reproducibility" and profile.path == archived_path) or
                (profile.role == "generation" and profile.path == archived_generation_path)):
            continue
        if profile.role == "supplement" and profile.path == archived_supplement_path:
            continue
        if profile.role == "distributedSession" and profile.path == prepared_session_path:
            continue
        if (source.inspection is not None and profile.role == "supplement" and profile.family == _DRAFT_AUTHORED_DSP_EXAMPLE
                and profile.version == "1.0.0" and _is_draft_authored_dsp_example(source.inspection.read_member(profile.path))):
            continue
        if profile.role in ("generation", "reproducibility"):
            review.append(MigrationBlocker("draft-evidence-reissue-required", path=profile.path))
            continue
        if profile.role not in _DRAFT_COMPANION_VERSIONS or source.inspection is None:
            review.append(MigrationBlocker("draft-companion-unsupported", path=profile.path))
        elif _companion_needs_draft_migration_review(profile.role, profile.path, source.inspection, graph_ids, dsp_pinned,
                                                     reissue_audio_renders, allowed_render_extension):
            code = "draft-production-review-required" if profile.role == "productionSession" else "draft-companion-review-required"
            review.append(MigrationBlocker(code, path=profile.path))
    blockers += tuple(review)
    return NativeOstfpMigrationPlan(source.original, source.archive_identity, not blockers, blockers, reissue_audio_renders,
                                   archived_path, archived_generation_path, archived_supplement_path)


def matches_migration_history_member(member: ByteSequence, expected: ArtifactIdentity) -> bool:
    """Compare an already bounded history member to its declared exact identity."""
    actual = member.identify()
    return actual.byte_length == expected.byte_length and actual.sha256 == expected.sha256


@dataclass(frozen=True, slots=True)
class DraftHistoryProjectInspection:
    entry: NativeHistoryEntry
    project: OstfpMigrationSource
    evidence_profiles: tuple[MigrationProfileDeclaration, ...]


def inspect_draft_history_project(
    draft: OstfpInspection, history_id: str, limits: OstfpLimits,
) -> DraftHistoryProjectInspection:
    """Explicitly open one historical baseline project under independent ZIP limits."""
    entry, member = _read_draft_history_project(draft, history_id, limits, "1.4.0")
    project = inspect_ostfp_migration_source(member.copy_bytes(), limits)
    if project.package_version != entry.format_version:
        raise SdkError("SDK.INVALID_MANIFEST", "Historical ZIP version disagrees with the history record.")
    evidence = tuple(profile for profile in project.profiles if profile.role in ("generation", "reproducibility"))
    return DraftHistoryProjectInspection(entry, project, evidence)


@dataclass(frozen=True, slots=True)
class RestoredDraftMigrationSource:
    original: ByteSequence
    history_id: str
    output: ByteSequence
    output_identity: ArtifactIdentity


def restore_draft_migration_source(source: bytes | bytearray, limits: OstfpLimits,
                                   history_limits: OstfpLimits) -> RestoredDraftMigrationSource:
    """Return the exact baseline migration source, independently bounded and re-inspected."""
    draft = inspect_native_ostfp_draft(source, limits)
    return _restore_native_migration_source(draft, history_limits)


def restore_candidate_migration_source(source: bytes | bytearray, limits: OstfpLimits,
                                       history_limits: OstfpLimits) -> RestoredDraftMigrationSource:
    """Return the exact baseline migration source from a candidate package."""
    return _restore_native_migration_source(inspect_native_ostfp_candidate(source, limits), history_limits)


def _restore_native_migration_source(draft: OstfpInspection, history_limits: OstfpLimits) -> RestoredDraftMigrationSource:
    history_id = draft.history.source_history_id if draft.history is not None else None
    if history_id is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Package has no declared migration source.")
    historical = inspect_draft_history_project(draft, history_id, history_limits)
    project = historical.project
    if project.inspection is None or project.score_version != "5.4.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an inspectable Core 5.4.0 migration source.")
    return RestoredDraftMigrationSource(draft.original, historical.entry.id, project.original, project.archive_identity)


@dataclass(frozen=True, slots=True)
class DraftHistorySnapshotInspection:
    entry: NativeHistoryEntry
    project: OstfpInspection


def inspect_draft_history_snapshot(
    draft: OstfpInspection, history_id: str, limits: OstfpLimits,
) -> DraftHistorySnapshotInspection:
    """Explicitly open one recorded pre-edit draft project under independent ZIP limits."""
    entry, member = _read_draft_history_project(draft, history_id, limits, "2.0.0-draft.1")
    return DraftHistorySnapshotInspection(entry, inspect_native_ostfp_draft(member.copy_bytes(), limits))


def restore_draft_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str,
                                   history_limits: OstfpLimits) -> RestoredDraftMigrationSource:
    """Return a selected draft project history member without replaying or applying it."""
    draft = inspect_native_ostfp_draft(source, limits)
    historical = inspect_draft_history_snapshot(draft, history_id, history_limits)
    entry = historical.entry
    return RestoredDraftMigrationSource(draft.original, entry.id, historical.project.original,
                                        ArtifactIdentity(entry.sha256, entry.byte_length))


def append_candidate_history_snapshot(
    source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str,
) -> RestoredDraftMigrationSource:
    """Append the input candidate ZIP itself as a named checkpoint."""
    project = inspect_native_ostfp_candidate(source, limits)
    manifest_bytes = project.read_member("manifest.json").copy_bytes()
    manifest = _record(parse_json(manifest_bytes))
    if any(doc["family"] == CANDIDATE_PACKAGE_EVIDENCE_FAMILY for doc in _records(manifest["documents"])):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Appending history requires embedded evidence reissue.")
    entry = {"id": history_id, "path": path, "kind": "project", "formatVersion": "2.0.0",
             **project.original.identify().as_dict()}
    updated = (_insert_validated_nested_string(manifest_bytes, None, "packageVersion", "history", [entry],
                                               limits.max_expanded_bytes) if "history" not in manifest
               else _append_validated_root_array_member(manifest_bytes, "history", entry, limits.max_expanded_bytes))
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(name, project.read_member(name)) for name in project.member_paths if name not in reserved]
    trailing.append((path, project.original))
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated,
                                 project.score.original, trailing, limits)
    checked = inspect_native_ostfp_candidate(output.copy_bytes(), limits)
    return RestoredDraftMigrationSource(project.original, history_id, checked.original, checked.original.identify())


def restore_candidate_history_snapshot(
    source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits,
) -> RestoredDraftMigrationSource:
    """Restore the exact bytes of a selected candidate project history member."""
    candidate = inspect_native_ostfp_candidate(source, limits)
    entry, member = _read_draft_history_project(candidate, history_id, history_limits, "2.0.0")
    project = inspect_native_ostfp_candidate(member.copy_bytes(), history_limits)
    return RestoredDraftMigrationSource(candidate.original, entry.id, project.original,
                                        ArtifactIdentity(entry.sha256, entry.byte_length))


def _read_draft_history_project(draft, history_id, limits, version):
    entry = next((item for item in draft.history.entries if item.id == history_id), None) if draft.history else None
    if entry is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Historical project ID was not declared.")
    if entry.kind != "project" or entry.format_version != version:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Expected a historical OSTFP {version} project.")
    member = draft.read_member(entry.path)
    if member.byte_length > limits.max_archive_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Historical ZIP exceeds its archive limit.")
    if not matches_migration_history_member(member, ArtifactIdentity(entry.sha256, entry.byte_length)):
        raise SdkError("SDK.INVALID_MANIFEST", "Historical ZIP identity mismatch.")
    return entry, member


@dataclass(frozen=True, slots=True)
class DraftAudioRenderMigrationVerification:
    render_id: str
    original_render_id: str
    source_history_id: str
    production_path: str
    history_identity: ArtifactIdentity
    output_identity: ArtifactIdentity


def _production_binding_identities(manifest, path):
    assets = {asset["id"]: asset for asset in manifest.get("assets", [])}
    result = {}
    for binding in manifest.get("bindings", []):
        if binding["documentPath"] == path and binding["resourceKind"] == "productionAsset":
            asset = assets[binding["assetId"]]
            result[binding["resourceId"]] = ArtifactIdentity(asset["sha256"], asset["sizeBytes"])
    return result


def _active_render_migration_document(draft):
    if draft.score.version != "6.0.0-draft.1":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a native draft OSTFP project.")
    manifest = _record(parse_json(draft.read_member("manifest.json").copy_bytes()))
    path = next((item["path"] for item in manifest.get("documents", []) if item["role"] == "productionSession"), None)
    if path is None:
        return None
    production = draft.read_member(path)
    document = _record(parse_json(production.copy_bytes()))
    return manifest, path, production, _record(document.get("audioModel", {}))


@dataclass(frozen=True, slots=True)
class DraftAudioRenderMigrationDiagnostic:
    code: str
    message: str
    document_path: str
    pointer: str


@dataclass(frozen=True, slots=True)
class DraftAudioRenderMigrationValidation:
    verified: tuple[DraftAudioRenderMigrationVerification, ...]
    diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]
    scope: str = "draft-audio-render-migrations"


class _AudioRenderMigrationError(SdkError):
    def __init__(self, code, message, document_path, pointer):
        super().__init__(code, message)
        self.location = (document_path, pointer)


def _has_render_reissue_link(render, namespace):
    extensions = render.get("extensions")
    return isinstance(extensions, dict) and namespace in extensions


def _read_render_migration_link(draft, path, render, index):
    pointer = f"/audioModel/renders/{index}/extensions/{_RENDER_MIGRATION_NAMESPACE}"
    extension = render["extensions"][_RENDER_MIGRATION_NAMESPACE]
    if not isinstance(extension, dict):
        raise _AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Invalid audio render migration extension.", path, pointer)
    if extension.get("version") != "1.0.0":
        raise _AudioRenderMigrationError("SDK.UNSUPPORTED_FORMAT", "Unsupported audio render migration record version.", path, pointer + "/version")
    data = extension.get("data")
    history_id = draft.history.source_history_id if draft.history else None
    if not history_id or not isinstance(data, dict) or data.get("sourceHistoryId") != history_id:
        raise _AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Audio render migration references a different source project.",
                                         path, pointer + "/data/sourceHistoryId")
    if data.get("productionPath") != path:
        raise _AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Audio render migration references a different Production member.",
                                         path, pointer + "/data/productionPath")
    return data


def _check_render_migration_documents(draft, active, link, history_limits, opened=None):
    manifest, path, production, _ = active
    history_id = link["sourceHistoryId"]
    history_index = next((i for i, entry in enumerate(draft.history.entries) if entry.id == history_id), None)
    history_pointer = "/migration/sourceHistoryId" if history_index is None else f"/history/{history_index}"
    try:
        historical = inspect_draft_history_project(draft, history_id, history_limits)
    except SdkError as error:
        raise _AudioRenderMigrationError(error.diagnostic.code, str(error), "manifest.json", history_pointer) from error
    project, entry = historical.project, historical.entry
    plan = plan_native_ostfp_migration(project, reissue_audio_renders=True)
    baseline = project.inspection
    if baseline is not None and opened is not None:
        opened(baseline)
    if (not plan.eligible or baseline is None
            or not any(profile.role == "productionSession" and profile.path == path for profile in project.profiles)):
        raise _AudioRenderMigrationError("SDK.UNSUPPORTED_FORMAT", "Historical project is outside the audio render migration contract.",
                                         "manifest.json", history_pointer)
    score_limit = max(history_limits.max_expanded_bytes, draft.score.original.byte_length)
    source_score = baseline.score.original.copy_bytes()
    try:
        validate_core_song_references(source_score, score_limit)
        validate_core_special_track_references(source_score, score_limit)
    except SdkError as error:
        raise _AudioRenderMigrationError(error.diagnostic.code, str(error), "manifest.json", history_pointer) from error
    expected_score = _replace_validated_nested_string(source_score, None, "version", plan.target_score_version, score_limit)
    score_identity = expected_score.identify()
    if draft.score_path != baseline.score_path or not matches_migration_history_member(draft.score.original, score_identity):
        raise _AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Active Score differs from the render migration result.", draft.score_path, "")
    expected = _rewrite_migration_companion(
        baseline.read_member(path).copy_bytes(), _DRAFT_COMPANION_VERSIONS["productionSession"], plan.target_score_version,
        score_identity.sha256, max(history_limits.max_expanded_bytes, production.byte_length), None, (history_id, path),
    )
    if not matches_migration_history_member(production, expected.identify()):
        raise _AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Active Production differs from the render migration result.", path, "")
    return (*_check_historical_production_bindings(baseline, manifest, path, entry), baseline)


def _check_historical_production_bindings(baseline, manifest, path, entry):
    original_manifest = _record(parse_json(baseline.read_member("manifest.json").copy_bytes()))
    active_bindings = _production_binding_identities(manifest, path)
    if active_bindings != _production_binding_identities(original_manifest, path):
        raise _AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Production asset bindings differ from the historical project.",
                                         "manifest.json", "/bindings")
    return ArtifactIdentity(entry.sha256, entry.byte_length), active_bindings


def _read_render_score_edit_link(draft, path, render, index):
    pointer = f"/audioModel/renders/{index}/extensions/{_RENDER_SCORE_EDIT_NAMESPACE}"
    extension = render["extensions"][_RENDER_SCORE_EDIT_NAMESPACE]
    if not isinstance(extension, dict):
        raise _AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Invalid render Score edit extension.", path, pointer)
    if extension.get("version") != "1.0.0":
        raise _AudioRenderMigrationError("SDK.UNSUPPORTED_FORMAT", "Unsupported render Score edit record version.", path, pointer + "/version")
    data = extension.get("data")
    if not isinstance(data, dict) or not isinstance(data.get("sourceHistoryId"), str) or not data["sourceHistoryId"]:
        raise _AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Missing pre-edit project reference.", path, pointer + "/data/sourceHistoryId")
    if data.get("productionPath") != path:
        raise _AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Render Score edit references a different Production member.",
                                         path, pointer + "/data/productionPath")
    if data.get("field") not in ("title", "subtitle"):
        raise _AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Render Score edit must name title or subtitle.", path, pointer + "/data/field")
    return data


def _check_render_score_edit_documents(draft, active, link, history_limits, opened=None):
    manifest, path, production, _ = active
    history_id = link["sourceHistoryId"]
    history_entries = draft.history.entries if draft.history else ()
    history_index = next((i for i, entry in enumerate(history_entries) if entry.id == history_id), None)
    history_pointer = "/history" if history_index is None else f"/history/{history_index}"
    try:
        snapshot = inspect_draft_history_snapshot(draft, history_id, history_limits)
    except SdkError as error:
        raise _AudioRenderMigrationError(error.diagnostic.code, str(error), "manifest.json", history_pointer) from error
    project, entry = snapshot.project, snapshot.entry
    if opened is not None:
        opened(project)
    old_manifest = _record(parse_json(project.read_member("manifest.json").copy_bytes()))
    if not any(item["role"] == "productionSession" and item["path"] == path for item in old_manifest.get("documents", [])):
        raise _AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Pre-edit project has a different Production member.", "manifest.json", history_pointer)
    active_history = {item.id: item for item in history_entries}
    active_source_id = draft.history.source_history_id if draft.history else None
    old_source_id = project.history.source_history_id if project.history else None
    if active_source_id != old_source_id or (project.history and any(active_history.get(item.id) != item for item in project.history.entries)):
        raise _AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Existing project history differs from the pre-edit snapshot.", "manifest.json", "/history")
    score = draft.score.original
    song = _record(_record(parse_json(score.copy_bytes()))["song"])
    field_name = link["field"]
    try:
        score_identity = _rewrite_draft_score_metadata(
            project.score.original.copy_bytes(), field_name, song.get(field_name), max(history_limits.max_expanded_bytes, score.byte_length),
        ).identify()
    except SdkError as error:
        code = "SDK.STALE_ARTIFACT" if error.diagnostic.code == "SDK.INVALID_ARGUMENT" else error.diagnostic.code
        raise _AudioRenderMigrationError(code, str(error), draft.score_path, f"/song/{field_name}") from error
    if draft.score_path != project.score_path or not matches_migration_history_member(score, score_identity):
        raise _AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Active Score differs from the single-field edit.", draft.score_path, "")
    try:
        expected = _rewrite_draft_score_edit_production(
            project.read_member(path).copy_bytes(), score_identity.sha256, field_name, entry.id, path, entry.sha256,
            max(history_limits.max_expanded_bytes, production.byte_length),
        )
    except SdkError as error:
        raise _AudioRenderMigrationError(error.diagnostic.code, str(error), "manifest.json", history_pointer) from error
    if not matches_migration_history_member(production, expected.identify()):
        raise _AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Active Production differs from the render Score edit result.", path, "")
    return (*_check_historical_production_bindings(project, manifest, path, entry), project)


def _render_migration_verification(path, render, link, checked, source_assets):
    history_identity, bindings, _ = checked
    return DraftAudioRenderMigrationVerification(render["id"], link["renderId"], link["sourceHistoryId"], path,
                                                history_identity, bindings[source_assets[render["output"]["sourceId"]]])


def verify_draft_audio_render_migration(
    draft: OstfpInspection, render_id: str, history_limits: OstfpLimits,
) -> DraftAudioRenderMigrationVerification:
    """Verify one reissue against the exact historical project and checked active bindings."""
    return _verify_render_reissue(draft, render_id, history_limits, _RENDER_MIGRATION_NAMESPACE,
                                  _read_render_migration_link, _check_render_migration_documents)


def verify_draft_audio_render_score_edit(
    draft: OstfpInspection, render_id: str, history_limits: OstfpLimits,
) -> DraftAudioRenderMigrationVerification:
    """Verify a Score metadata render reissue against its bounded pre-edit snapshot."""
    return _verify_render_reissue(draft, render_id, history_limits, _RENDER_SCORE_EDIT_NAMESPACE,
                                  _read_render_score_edit_link, _check_render_score_edit_documents)


def _verify_render_reissue(draft, render_id, history_limits, namespace, read_link, check_documents):
    active = _active_render_migration_document(draft)
    if active is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Active Production is missing.")
    _, path, _, audio = active
    for index, render in enumerate(audio.get("renders", [])):
        if render["id"] == render_id and _has_render_reissue_link(render, namespace):
            link = read_link(draft, path, render, index)
            checked = check_documents(draft, active, link, history_limits)
            source_assets = {source["id"]: source["assetId"] for source in audio["sources"]}
            return _render_migration_verification(path, render, link, checked, source_assets)
    raise SdkError("SDK.UNRESOLVED_RESOURCE", "Render reissue record is missing.")


def validate_draft_audio_render_migrations(
    source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits,
) -> DraftAudioRenderMigrationValidation:
    """Audit all declared render migration claims with one bounded read of source history."""
    return _validate_render_reissues(source, limits, history_limits, "draft-audio-render-migrations", _RENDER_MIGRATION_NAMESPACE,
                                     _read_render_migration_link, _check_render_migration_documents)


def validate_draft_audio_render_score_edits(
    source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits,
) -> DraftAudioRenderMigrationValidation:
    """Audit declared Score metadata render reissues with one bounded read of pre-edit history."""
    return _validate_render_reissues(source, limits, history_limits, "draft-audio-render-score-edits", _RENDER_SCORE_EDIT_NAMESPACE,
                                     _read_render_score_edit_link, _check_render_score_edit_documents)


def _validate_render_reissues(source, limits, history_limits, scope, namespace, read_link, check_documents):
    draft = inspect_native_ostfp_draft(source, limits)
    active = _active_render_migration_document(draft)
    if active is None:
        return DraftAudioRenderMigrationValidation((), (), scope)
    _, path, _, audio = active
    diagnostics, candidates, verified = [], [], []

    def record_diagnostic(error, pointer):
        document_path, pointer = error.location if isinstance(error, _AudioRenderMigrationError) else (path, pointer)
        diagnostics.append(DraftAudioRenderMigrationDiagnostic(error.diagnostic.code, str(error), document_path, pointer))

    for index, render in enumerate(audio.get("renders", [])):
        if not _has_render_reissue_link(render, namespace):
            continue
        try:
            candidates.append((render, read_link(draft, path, render, index)))
        except SdkError as error:
            record_diagnostic(error, f"/audioModel/renders/{index}")
    if candidates:
        try:
            checked = check_documents(draft, active, candidates[0][1], history_limits)
            source_assets = {source["id"]: source["assetId"] for source in audio["sources"]}
            verified.extend(_render_migration_verification(path, render, link, checked, source_assets) for render, link in candidates)
        except SdkError as error:
            record_diagnostic(error, "")
    return DraftAudioRenderMigrationValidation(tuple(verified), tuple(diagnostics), scope)


@dataclass(frozen=True, slots=True)
class DraftAudioRenderProvenanceLimits:
    history_limits: OstfpLimits
    max_hops: int
    max_total_archive_bytes: int
    max_total_expanded_bytes: int


@dataclass(frozen=True, slots=True)
class DraftAudioRenderProvenanceHop(DraftAudioRenderMigrationVerification):
    kind: str


@dataclass(frozen=True, slots=True)
class DraftAudioRenderProvenanceDiagnostic(DraftAudioRenderMigrationDiagnostic):
    hop_index: int
    render_id: str


@dataclass(frozen=True, slots=True)
class DraftAudioRenderProvenanceInspection:
    status: str
    hops: tuple[DraftAudioRenderProvenanceHop, ...]
    render_id: str
    history_archive_bytes: int
    history_expanded_bytes: int
    diagnostic: DraftAudioRenderProvenanceDiagnostic | None


def inspect_draft_audio_render_provenance(
    draft: OstfpInspection, render_id: str, limits: DraftAudioRenderProvenanceLimits,
) -> DraftAudioRenderProvenanceInspection:
    """Follow one render's declared chain under independent and cumulative history limits."""
    nested = limits.history_limits
    for bound in (limits.max_hops, limits.max_total_archive_bytes, limits.max_total_expanded_bytes,
                  nested.max_archive_bytes, nested.max_expanded_bytes, nested.max_members):
        _require_count(bound, "Render provenance limit")
    hops = []
    seen = {draft.original.identify().sha256}
    current, current_render_id = draft, render_id
    history_archive_bytes = history_expanded_bytes = 0

    def finish(status, diagnostic=None):
        return DraftAudioRenderProvenanceInspection(status, tuple(hops), current_render_id,
                                                    history_archive_bytes, history_expanded_bytes, diagnostic)

    def opened(project):
        nonlocal history_expanded_bytes
        history_expanded_bytes += sum(project.read_member(path).byte_length for path in project.member_paths)

    while True:
        document_path, pointer = "manifest.json", "/documents"
        try:
            active = _active_render_migration_document(current)
            if active is None:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "Active Production is missing.")
            _, document_path, _, audio = active
            pointer = "/audioModel/renders"
            match = next(((i, render) for i, render in enumerate(audio.get("renders", []))
                          if render["id"] == current_render_id), None)
            if match is None:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "Render provenance target is missing.")
            index, render = match
            pointer = f"/audioModel/renders/{index}"
            migration = _has_render_reissue_link(render, _RENDER_MIGRATION_NAMESPACE)
            score_edit = _has_render_reissue_link(render, _RENDER_SCORE_EDIT_NAMESPACE)
            if migration and score_edit:
                raise SdkError("SDK.INVALID_MANIFEST", "Render has conflicting provenance declarations.")
            if not migration and not score_edit:
                return finish("unlinked")
            read_link = _read_render_score_edit_link if score_edit else _read_render_migration_link
            link = read_link(current, document_path, render, index)
            entries = current.history.entries if current.history else ()
            match = next(((i, entry) for i, entry in enumerate(entries) if entry.id == link["sourceHistoryId"]), None)
            document_path, pointer = "manifest.json", "/history"
            if match is None:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "Render provenance history member is missing.")
            history_index, entry = match
            pointer = f"/history/{history_index}"
            bounds = OstfpLimits(
                max_archive_bytes=min(nested.max_archive_bytes, limits.max_total_archive_bytes - history_archive_bytes),
                max_expanded_bytes=min(nested.max_expanded_bytes, limits.max_total_expanded_bytes - history_expanded_bytes),
                max_members=nested.max_members,
            )
            if entry.sha256 in seen:
                raise SdkError("SDK.INVALID_MANIFEST", "Render provenance repeats a project identity.")
            if len(hops) >= limits.max_hops or entry.byte_length > bounds.max_archive_bytes:
                raise SdkError("SDK.RESOURCE_LIMIT", "Render provenance history budget exceeded.")
            seen.add(entry.sha256)
            history_archive_bytes += entry.byte_length
            check = _check_render_score_edit_documents if score_edit else _check_render_migration_documents
            checked = check(current, active, link, bounds, opened)
            source_assets = {source["id"]: source["assetId"] for source in audio["sources"]}
            result = _render_migration_verification(active[1], render, link, checked, source_assets)
            hops.append(DraftAudioRenderProvenanceHop(result.render_id, result.original_render_id, result.source_history_id,
                                                      result.production_path, result.history_identity, result.output_identity,
                                                      "score-edit" if score_edit else "migration"))
            current_render_id = link["renderId"]
            if migration:
                return finish("baseline")
            current = checked[2]
        except SdkError as error:
            if isinstance(error, _AudioRenderMigrationError):
                document_path, pointer = error.location
            return finish("incomplete", DraftAudioRenderProvenanceDiagnostic(error.diagnostic.code, str(error),
                                                                            document_path, pointer, len(hops), current_render_id))


@dataclass(frozen=True, slots=True)
class NativeCoreMigration:
    original: ByteSequence
    original_identity: ArtifactIdentity
    output: ByteSequence
    output_identity: ArtifactIdentity
    inspection: CoreInspection


def migrate_core_with_supplied_resources(
    source: bytes | bytearray, supplied_resources: dict[str, bytes | bytearray],
    max_score_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int,
) -> dict[str, object]:
    """Migrate a standalone 5.4 score to 6.0 with host-selected bytes for every declared resource."""
    _require_count(max_resource_bytes, "max_resource_bytes")
    _require_count(max_total_resource_bytes, "max_total_resource_bytes")
    score = ByteSequence.capture(source, max_score_bytes)
    root = parse_json(score.copy_bytes())
    _inspect_core_value(score, root)
    declarations = _core_resource_declarations(root["resources"])
    if not isinstance(supplied_resources, dict):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a resource map keyed by Core ID.")
    if any(key not in declarations for key in supplied_resources):
        raise SdkError("SDK.INVALID_ARGUMENT", "Supplied an undeclared Core resource.")
    remaining = max_total_resource_bytes
    captured = {}
    for resource_id in declarations:
        if resource_id not in supplied_resources:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Missing Core resource: {resource_id}.")
        data = ByteSequence.capture(supplied_resources[resource_id], min(remaining, max_resource_bytes))
        remaining -= data.byte_length
        captured[resource_id] = data
    by_uri = {}
    resources = []
    for resource_id, data in captured.items():
        declaration = declarations[resource_id]
        uri, pin = declaration["uri"], declaration.get("sha256")
        identity = data.identify()
        if pin is not None and identity.sha256 != pin:
            raise SdkError("SDK.STALE_ARTIFACT", f"Supplied bytes differ from the declared SHA-256 for {resource_id}.")
        if uri in by_uri and by_uri[uri] != identity.sha256:
            raise SdkError("SDK.STALE_ARTIFACT", "Different supplied bytes for the same saved Core URI.")
        by_uri[uri] = identity.sha256
        resources.append({"resourceId": resource_id, "uri": uri, "declaredSha256": pin,
                          "identity": identity.as_dict(), "bytes": data})
    # The transient draft adds this ASCII suffix to the version field.
    draft_limit = score.byte_length + len("-draft.1")
    draft = _migrate_core_to_draft(score.copy_bytes(), draft_limit, captured.__getitem__)
    edition = _migrate_draft_core_for_candidate(draft.output.copy_bytes(), draft_limit,
                                                captured.__getitem__, max_output_bytes=max_score_bytes)
    migration = NativeCoreMigration(draft.original, draft.original_identity, edition.output,
                                    edition.output_identity, edition.inspection)
    return {"migration": migration, "resources": tuple(resources)}


def migrate_core_to_native_draft(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration:
    """Migrate standalone 5.4 Core and return both exact artifacts."""
    return _migrate_core_to_draft(source, max_byte_length)


def _migrate_core_to_draft(source, max_byte_length, resolve_resource=None):
    preflight = inspect_core_migration_source(source, max_byte_length)
    if resolve_resource is not None:
        for resource in preflight.resources:
            if not resource.id:
                raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Core resource ID.")
            identity = resolve_resource(resource.id).identify()
            if resource.sha256 is not None and identity.sha256 != resource.sha256:
                raise SdkError("SDK.STALE_ARTIFACT", "Bound Core resource SHA-256 differs from the Score.")
    blockers = tuple(item for item in preflight.blockers if item.code != "target-format-not-finalized"
                     and not (resolve_resource is not None and item.code == "standalone-resource-unverified"))
    if preflight.special_track_diagnostic and all(item.code == "special-track-references-unverified" for item in blockers):
        raise SdkError(preflight.special_track_diagnostic.code, preflight.special_track_diagnostic.message)
    if blockers:
        codes = ", ".join(f"{item.code} at {item.pointer}" for item in blockers)
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Draft Core migration blocked: {codes}.")
    edited = _replace_validated_nested_string(preflight.original.copy_bytes(), None, "version", "6.0.0-draft.1",
                                               max_byte_length)
    inspection = inspect_native_core_draft(edited.copy_bytes(), max_byte_length)
    return NativeCoreMigration(preflight.original, preflight.identity, inspection.original,
                               inspection.original.identify(), inspection)


def migrate_draft_core_to_candidate(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration:
    """Convert a standalone draft Core in the verified baseline-compatible subset."""
    return _migrate_draft_core_for_candidate(source, max_byte_length)


def _migrate_draft_core_for_candidate(source, max_byte_length, resolve_resource=None, *, max_output_bytes=None) -> NativeCoreMigration:
    projection = _project_draft_core(source, max_byte_length, resolve_resource)
    output_limit = max_byte_length if max_output_bytes is None else max_output_bytes
    edited = _replace_validated_nested_string(projection.original.copy_bytes(), None, "version", "6.0.0",
                                               output_limit)
    inspection = inspect_native_core_candidate(edited.copy_bytes(), output_limit)
    return NativeCoreMigration(projection.original, projection.original_identity, inspection.original,
                               inspection.original.identify(), inspection)


@dataclass(frozen=True, slots=True)
class DraftCoreBaselineProjection:
    original: ByteSequence
    original_identity: ArtifactIdentity
    output: ByteSequence
    output_identity: ArtifactIdentity
    inspection: CoreInspection


def project_draft_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection:
    """Project standalone draft Core when baseline migration reproduces the exact input."""
    return _project_draft_core(source, max_byte_length)


def _project_draft_core(source, max_byte_length, resolve_resource=None):
    original = inspect_native_core_draft(source, max_byte_length).original
    draft_bytes = original.copy_bytes()
    candidate = _replace_validated_nested_string(draft_bytes, None, "version", "5.4.0", max_byte_length)
    replay = _migrate_core_to_draft(candidate.copy_bytes(), max_byte_length, resolve_resource)
    if replay.output.copy_bytes() != draft_bytes:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Baseline projection cannot reproduce the exact draft Score.")
    inspection = inspect_core(candidate.copy_bytes(), max_byte_length)
    return DraftCoreBaselineProjection(original, replay.output_identity, inspection.original, replay.original_identity, inspection)


def project_candidate_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection:
    """Project a candidate Core to 5.4 when version-only replay reproduces the exact candidate bytes."""
    return _project_candidate_core(source, max_byte_length)


def _project_candidate_core(source, max_byte_length, resolve_resource=None):
    original = inspect_native_core_candidate(source, max_byte_length).original
    candidate_bytes = original.copy_bytes()
    draft = _replace_validated_nested_string(candidate_bytes, None, "version", "6.0.0-draft.1", max_byte_length)
    projection = _project_draft_core(draft.copy_bytes(), max_byte_length, resolve_resource)
    replay = _replace_validated_nested_string(draft.copy_bytes(), None, "version", "6.0.0", max_byte_length)
    if replay.copy_bytes() != candidate_bytes:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Baseline projection cannot reproduce the exact candidate Score.")
    return DraftCoreBaselineProjection(original, original.identify(), projection.output, projection.output_identity,
                                       projection.inspection)


@dataclass(frozen=True, slots=True)
class NativeOstfpMigration:
    plan: NativeOstfpMigrationPlan
    output: ByteSequence
    output_identity: ArtifactIdentity
    inspection: OstfpInspection


def _rewrite_migration_companion(source, version, score_version, score_sha, limit, production_digest, history=None):
    document = _replace_validated_nested_string(source, None, "profileVersion", version, limit)
    document = _replace_validated_nested_string(document.copy_bytes(), "score", "formatVersion", score_version, limit)
    document = _replace_validated_nested_string(document.copy_bytes(), "score", "sha256", score_sha, limit)
    original = _record(parse_json(source))
    renders = _record(original.get("audioModel", {})).get("renders", []) if history else []
    if renders:
        history_id, path = history
        occupied_ids = {render["id"] for render in renders}
        next_id = 0
        updates = []
        for render in renders:
            next_id += 1
            new_id = f"migration-render-{next_id}"
            while new_id in occupied_ids:
                next_id += 1
                new_id = f"migration-render-{next_id}"
            updates.append((
                {"id": new_id, "scoreSha256": score_sha, "determinism": "stored-output-only"},
                "id",
                {"extensions": {_RENDER_MIGRATION_NAMESPACE: {"version": "1.0.0", "data": {
                    "sourceHistoryId": history_id, "productionPath": path,
                    "renderId": render["id"], "scoreSha256": render["scoreSha256"],
                }}}},
            ))
        document = _rewrite_validated_object_array(document.copy_bytes(), "audioModel", "renders", updates, limit)
    if "productionSha256" in original:
        if not production_digest:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Draft companion requires Production.")
        document = _replace_validated_nested_string(document.copy_bytes(), None, "productionSha256", production_digest, limit)
    return document


def migrate_ostfp_to_native_draft(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool = False,
                                 archive_reproducibility_path: str | None = None,
                                 archive_generation_path: str | None = None,
                                 archive_optional_supplement_path: str | None = None) -> NativeOstfpMigration:
    """Write and re-open the draft-1 migration of an eligible baseline package."""
    preflight = inspect_ostfp_migration_source(source, limits)
    plan = plan_native_ostfp_migration(preflight, reissue_audio_renders=reissue_audio_renders,
                                      archive_reproducibility_path=archive_reproducibility_path,
                                      archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)
    project = preflight.inspection
    if preflight.special_track_diagnostic and all(item.code == "special-track-references-unverified" for item in plan.blockers):
        raise SdkError(preflight.special_track_diagnostic.code, preflight.special_track_diagnostic.message)
    if not plan.eligible or project is None:
        codes = ", ".join(item.code for item in plan.blockers)
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Draft migration blocked: {codes}.")
    limit = limits.max_expanded_bytes
    original_score = project.score.original.copy_bytes()
    validate_core_song_references(original_score, limit)
    score = _replace_validated_nested_string(original_score, None, "version", plan.target_score_version, limit)
    score_sha = score.identify().sha256
    occupied = {zip_path_key(path) for path in project.member_paths}
    suffix = 0
    path = "history/source.ostfp"
    while zip_path_key(path) in occupied:
        suffix += 1
        path = f"history/source-{suffix}.ostfp"
    identifier = "source"
    history = [{"id": identifier, "path": path, "kind": "project", "formatVersion": preflight.package_version,
                **plan.history_identity.as_dict()}]
    old_manifest = project.read_member("manifest.json").copy_bytes()
    manifest = _replace_validated_nested_string(old_manifest, None, "packageVersion", plan.target_package_version, limit)
    manifest = _replace_validated_nested_string(manifest.copy_bytes(), "score", "version", plan.target_score_version, limit)
    manifest = _replace_validated_nested_string(manifest.copy_bytes(), "score", "sha256", score_sha, limit)
    manifest = _insert_validated_nested_string(manifest.copy_bytes(), None, "packageVersion", "history", history, limit)
    manifest = _insert_validated_nested_string(manifest.copy_bytes(), None, "packageVersion", "migration",
                                               {"sourceHistoryId": identifier}, limit)
    archived_paths = {path for path in (plan.archive_reproducibility_path, plan.archive_generation_path, plan.archive_optional_supplement_path) if path is not None}
    archived_only_assets = set()
    if archived_paths:
        values = parse_json(old_manifest)
        shared = {row["assetId"] for row in values["bindings"] if row["documentPath"] not in archived_paths}
        omitted_bindings = set()
        for index, row in enumerate(values["bindings"]):
            if row["documentPath"] in archived_paths:
                omitted_bindings.add(index)
                if row["assetId"] not in shared:
                    archived_only_assets.add(row["assetId"])
        omitted_assets = {index for index, asset in enumerate(values["assets"]) if asset["id"] in archived_only_assets}
        if omitted_bindings:
            manifest = _omit_validated_root_array_items(manifest.copy_bytes(), "bindings", omitted_bindings, limit)
        if omitted_assets:
            manifest = _omit_validated_root_array_items(manifest.copy_bytes(), "assets", omitted_assets, limit)
    trailing = [(asset.path, project.read_member(asset.path)) for asset in preflight.assets if asset.id not in archived_only_assets]
    companions = sorted(enumerate(preflight.profiles[1:]), key=lambda item: item[1].role != "productionSession")
    production_digest = None
    for index, profile in companions:
        if profile.path in archived_paths:
            continue
        if profile.role == "supplement":
            trailing.append((profile.path, project.read_member(profile.path)))
            continue
        version = _DRAFT_COMPANION_VERSIONS[profile.role]
        old_document = project.read_member(profile.path).copy_bytes()
        reissue = (identifier, profile.path) if profile.role == "productionSession" and plan.reissue_audio_renders else None
        document = _rewrite_migration_companion(old_document, version, plan.target_score_version, score_sha, limit,
                                                production_digest, reissue)
        digest = document.identify().sha256
        if profile.role == "productionSession":
            production_digest = digest
        manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "version",
                                                    version, limit, index=index)
        manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "sha256",
                                                    digest, limit, index=index)
        trailing.append((profile.path, document))
    if archived_paths:
        omitted = {index for index, profile in companions if profile.path in archived_paths}
        manifest = _omit_validated_root_array_items(manifest.copy_bytes(), "documents", omitted, limit)
    trailing.append((path, plan.original))
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), manifest, score, trailing, limits)
    inspection = inspect_native_ostfp_draft(output.copy_bytes(), limits)
    return NativeOstfpMigration(plan, inspection.original, inspection.original.identify(), inspection)


@dataclass(frozen=True, slots=True)
class CandidateOstfpMigration:
    original: ByteSequence
    original_identity: ArtifactIdentity
    output: ByteSequence
    output_identity: ArtifactIdentity
    inspection: OstfpInspection


def migrate_draft_ostfp_to_candidate(source: bytes | bytearray, limits: OstfpLimits, *,
                                    reissue_audio_renders: bool = False) -> CandidateOstfpMigration:
    """Convert a scoped draft OSTFP, retaining its original ZIP and unchanged member bytes."""
    project = inspect_native_ostfp_draft(source, limits)
    old_manifest = project.read_member("manifest.json").copy_bytes()
    documents = _record(parse_json(old_manifest))["documents"]
    limit = limits.max_expanded_bytes
    core = _migrate_draft_core_for_candidate(project.score.original.copy_bytes(), limit,
        lambda resource_id: project.resolve_resource(project.score_path, "coreResource", resource_id))
    score_sha = core.output_identity.sha256
    manifest = _replace_validated_nested_string(old_manifest, None, "packageVersion", "2.0.0", limit)
    manifest = _replace_validated_nested_string(manifest.copy_bytes(), "score", "version", "6.0.0", limit)
    manifest = _replace_validated_nested_string(manifest.copy_bytes(), "score", "sha256", score_sha, limit)
    updated = {}
    production_digest = None
    render_source_path = None
    for index, row in sorted(enumerate(documents), key=lambda entry: entry[1]["role"] != "productionSession"):
        role, path = row["role"], row["path"]
        if role == "distributedSession":
            snapshot = _migrate_prepared_session_snapshot(project.score.original, core.output, project.read_member(path), limit)
            updated[path] = snapshot
            for field, value in (("family", _PREPARED_SESSION_CANDIDATE_FAMILY), ("version", _PREPARED_SESSION_CANDIDATE_VERSION),
                                 ("sha256", snapshot.identify().sha256)):
                manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", field, value, limit, index=index)
            continue
        draft_version = _DRAFT_COMPANION_VERSIONS.get(role)
        if draft_version is None:
            continue
        old_document = project.read_member(path).copy_bytes()
        renders = _record(_record(parse_json(old_document)).get("audioModel", {})).get("renders")
        if renders and not reissue_audio_renders:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate migration of stored Audio Model renders requires separate review.")
        version = draft_version.removesuffix("-draft.1")
        document = _rewrite_migration_companion(old_document, version, "6.0.0", score_sha, limit, production_digest)
        if renders:
            paths = {zip_path_key(member_path) for member_path in project.member_paths}
            ids = {row.id for row in project.history.entries} if project.history else set()
            suffix = 0
            identifier = "candidate-render-source"
            while identifier in ids or zip_path_key(f"history/{identifier}.ostfp") in paths:
                suffix += 1
                identifier = f"candidate-render-source-{suffix}"
            render_source_path = f"history/{identifier}.ostfp"
            entry = {"id": identifier, "path": render_source_path, "kind": "project",
                     "formatVersion": "2.0.0-draft.1", **project.original.identify().as_dict()}
            if "history" in _record(parse_json(old_manifest)):
                manifest = _append_validated_root_array_member(manifest.copy_bytes(), "history", entry, limit)
            else:
                manifest = _insert_validated_nested_string(manifest.copy_bytes(), None, "packageVersion", "history", [entry], limit)
            occupied = {render["id"] for render in renders}
            next_id = 0
            updates = []
            for render in renders:
                if set(render.get("extensions", {})) - {_RENDER_MIGRATION_NAMESPACE, _RENDER_SCORE_EDIT_NAMESPACE}:
                    raise SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate Render migration cannot rebind unknown Render extensions.")
                next_id += 1
                while f"candidate-render-{next_id}" in occupied:
                    next_id += 1
                extensions = {"extensions": {_RENDER_CANDIDATE_MIGRATION_NAMESPACE: {"version": "1.0.0", "data": {
                    "sourceHistoryId": identifier, "productionPath": path, "renderId": render["id"],
                    "scoreSha256": render["scoreSha256"],
                }}}}
                updates.append(({"id": f"candidate-render-{next_id}", "scoreSha256": score_sha,
                                 "determinism": "stored-output-only"}, "id",
                                extensions if "extensions" not in render else {},
                                extensions if "extensions" in render else {}))
            document = _rewrite_validated_object_array(document.copy_bytes(), "audioModel", "renders", updates, limit)
        digest = document.identify().sha256
        if role == "productionSession":
            production_digest = digest
        updated[path] = document
        manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "version", version, limit, index=index)
        manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "sha256", digest, limit, index=index)
    evidence = [(index, row) for index, row in enumerate(documents) if row["role"] in ("generation", "reproducibility")]
    if evidence:
        if render_source_path is None:
            paths = {zip_path_key(member_path) for member_path in project.member_paths}
            ids = {row.id for row in project.history.entries} if project.history else set()
            suffix = 0
            identifier = "candidate-evidence-source"
            while identifier in ids or zip_path_key(f"history/{identifier}.ostfp") in paths:
                suffix += 1
                identifier = f"candidate-evidence-source-{suffix}"
            render_source_path = f"history/{identifier}.ostfp"
            entry = {"id": identifier, "path": render_source_path, "kind": "project",
                     "formatVersion": "2.0.0-draft.1", **project.original.identify().as_dict()}
            if "history" in _record(parse_json(old_manifest)):
                manifest = _append_validated_root_array_member(manifest.copy_bytes(), "history", entry, limit)
            else:
                manifest = _insert_validated_nested_string(manifest.copy_bytes(), None, "packageVersion", "history", [entry], limit)
        subject = _omit_validated_root_array_items(manifest.copy_bytes(), "documents", {index for index, _ in evidence}, limit)
        subject_bytes = subject.copy_bytes()
        active_manifest = _record(parse_json(subject_bytes, require_number_round_trip=True))
        for index, row in evidence:
            header = build_package_evidence(active_manifest, row["role"], row["id"])
            del header["subject"]
            prefix = json.dumps(header, separators=(",", ":")).encode()[:-1]
            document = ByteSequence.capture(prefix + b',"subject":' + subject_bytes + b"}", limit)
            updated[row["path"]] = document
            for field, value in (("family", CANDIDATE_PACKAGE_EVIDENCE_FAMILY), ("version", CANDIDATE_PACKAGE_EVIDENCE_VERSION),
                                 ("sha256", document.identify().sha256)):
                manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", field, value, limit, index=index)
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(path, updated[path] if path in updated else project.read_member(path))
                for path in project.member_paths if path not in reserved]
    if render_source_path is not None:
        trailing.append((render_source_path, project.original))
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), manifest, core.output, trailing, limits)
    inspection = inspect_native_ostfp_candidate(output.copy_bytes(), limits)
    return CandidateOstfpMigration(project.original, project.original.identify(), inspection.original,
                                   inspection.original.identify(), inspection)


@dataclass(frozen=True, slots=True)
class CandidateAudioRenderMigrationVerification:
    source_history_id: str
    source_identity: ArtifactIdentity
    output_identity: ArtifactIdentity


def verify_candidate_audio_render_migration(source: bytes | bytearray, limits: OstfpLimits, history_id: str,
                                            history_limits: OstfpLimits) -> CandidateAudioRenderMigrationVerification:
    """Verify exact candidate ZIP bytes by replaying a selected archived draft Render migration."""
    candidate = inspect_native_ostfp_candidate(source, limits)
    entry = next((row for row in candidate.history.entries if row.id == history_id), None) if candidate.history else None
    if entry is None or entry.kind != "project" or entry.format_version != "2.0.0-draft.1":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a draft OSTFP Render migration history entry.")
    archived = candidate.read_member(entry.path)
    archived_project = inspect_native_ostfp_draft(archived.copy_bytes(), history_limits)
    replay = migrate_draft_ostfp_to_candidate(archived.copy_bytes(), limits, reissue_audio_renders=True)
    if ((archived_project.history and any(row.id == history_id for row in archived_project.history.entries)) or
            not (replay.inspection.history and any(row.id == history_id and row.path == entry.path
                                                  for row in replay.inspection.history.entries))):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The archived draft project has no stored Render to reissue.")
    if candidate.original.identify() != replay.output_identity:
        raise SdkError("SDK.STALE_ARTIFACT", "Candidate ZIP differs from the archived Render migration replay.")
    return CandidateAudioRenderMigrationVerification(history_id, replay.original_identity, replay.output_identity)


@dataclass(frozen=True, slots=True)
class MigratedReproducibilitySubject:
    migration: NativeOstfpMigration
    evidence: ByteSequence
    evidence_identity: ArtifactIdentity
    historical_document_identity: ArtifactIdentity


def author_migrated_reproducibility_subject(
    source: bytes | bytearray, limits: OstfpLimits, *, document_path: str, claim_id: str, max_document_bytes: int,
) -> MigratedReproducibilitySubject:
    """Preserve baseline observations in history and author an unknown assertion for the migrated subject."""
    migration = migrate_ostfp_to_native_draft(source, limits, archive_reproducibility_path=document_path)
    historical = inspect_draft_history_project(migration.inspection, "source", limits)
    assert historical.project.inspection is not None
    document = historical.project.inspection.read_member(document_path)
    old = _record(parse_json(document.copy_bytes()))
    if claim_id == old.get("id") or any(row.get("id") == claim_id for row in _records(old.get("claims", []))):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a new Reproducibility claim ID.")
    binding = author_draft_evidence(migration.output.copy_bytes(), limits, kind="reproducibility-claim",
                                   identifier=claim_id, history_id="source")
    evidence = ByteSequence.capture(json.dumps(binding, ensure_ascii=False, separators=(",", ":")).encode("utf-8"),
                                   max_document_bytes)
    return MigratedReproducibilitySubject(migration, evidence, evidence.identify(), document.identify())


@dataclass(frozen=True, slots=True)
class ScoreProjection:
    original_package: ByteSequence
    output: ByteSequence
    omitted_member_paths: tuple[str, ...]
    unresolved_external_asset_ids: tuple[str, ...]
    direction: str = field(default="OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0", init=False)


def project_ostfp_to_score(package_view: OstfpInspection) -> ScoreProjection:
    """Project the existing Score and retain the original package separately."""
    if package_view.score.version != "5.4.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a Core 5.4.0 Score.")
    return ScoreProjection(
        package_view.original,
        package_view.score.original,
        tuple(path for path in package_view.member_paths if path != package_view.score_path),
        package_view.unresolved_external_asset_ids,
    )



@dataclass(frozen=True, slots=True)
class DraftOstfpBaselineProjection:
    original: ByteSequence
    original_identity: ArtifactIdentity
    output: ByteSequence
    output_identity: ArtifactIdentity
    inspection: OstfpInspection
    omitted_history_ids: tuple[str, ...]
    prepared_session: BaselinePreparedSession | None = None
    archived_evidence: tuple["DraftOstfpBlockedCompanion", ...] = ()


@dataclass(frozen=True, slots=True)
class DraftOstfpBaselineCompanionBlocker:
    code: str
    path: str
    role: str
    version: str
    document_path: str
    pointer: str


@dataclass(frozen=True, slots=True)
class DraftOstfpBaselineCompanionInspection:
    original: ByteSequence
    original_identity: ArtifactIdentity
    blockers: tuple[DraftOstfpBaselineCompanionBlocker, ...]
    scope: str = "draft-ostfp-baseline-companions"


_BASELINE_PROJECTION_VERSIONS = {"productionSession": "0.7.0", "expression": "1.0.0", "dsp": "1.0.0"}
_BASELINE_COMPANION_BLOCKERS = {
    "generation": "generation-subject-reissue-required",
    "reproducibility": "reproducibility-subject-reissue-required",
    "distributedSession": "distributed-session-state-projection-required",
}


def _baseline_projection_companion_blockers(manifest):
    return tuple(DraftOstfpBaselineCompanionBlocker(
        _BASELINE_COMPANION_BLOCKERS.get(entry["role"], "unsupported-companion"),
        entry["path"], entry["role"], entry["version"], "manifest.json", f"/documents/{index}",
    ) for index, entry in enumerate(manifest.get("documents", []))
        if entry["role"] != "supplement" and entry["role"] not in _BASELINE_PROJECTION_VERSIONS)


def _open_baseline_companion_inspection(source, limits):
    draft = inspect_native_ostfp_draft(source, limits)
    manifest = _record(parse_json(draft.read_member("manifest.json").copy_bytes()))
    inspection = DraftOstfpBaselineCompanionInspection(draft.original, draft.original.identify(),
                                                       _baseline_projection_companion_blockers(manifest))
    return draft, inspection


def inspect_draft_ostfp_baseline_companions(
    source: bytes | bytearray, limits: OstfpLimits,
) -> DraftOstfpBaselineCompanionInspection:
    """Inspect companion compatibility without constructing a baseline package."""
    return _open_baseline_companion_inspection(source, limits)[1]


_CompanionBlocker = TypeVar("_CompanionBlocker", DraftOstfpBaselineCompanionBlocker, MigrationBlocker)


@dataclass(frozen=True, slots=True)
class DraftOstfpBlockedCompanion(Generic[_CompanionBlocker]):
    blocker: _CompanionBlocker
    bytes: ByteSequence
    identity: ArtifactIdentity


@dataclass(frozen=True, slots=True)
class DraftOstfpBlockedCompanionExtraction(Generic[_CompanionBlocker]):
    original: ByteSequence
    original_identity: ArtifactIdentity
    entries: tuple[DraftOstfpBlockedCompanion[_CompanionBlocker], ...]
    extracted_bytes: int
    scope: str = "draft-ostfp-baseline-blocked-companion-extraction"


def extract_draft_ostfp_baseline_blocked_companions(
    source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int,
) -> DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]:
    """Preserve blocked companion bytes alongside their exact source ZIP identity."""
    _require_count(max_extracted_bytes, "max_extracted_bytes")
    draft, inspection = _open_baseline_companion_inspection(source, limits)
    entries, extracted = _extract_companion_members(draft, inspection.blockers, max_extracted_bytes)
    return DraftOstfpBlockedCompanionExtraction(inspection.original, inspection.original_identity, entries, extracted)


def extract_ostfp_migration_review_companions(
    source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int,
) -> DraftOstfpBlockedCompanionExtraction[MigrationBlocker]:
    """Extract exact baseline members that need review before draft rebinding."""
    _require_count(max_extracted_bytes, "max_extracted_bytes")
    preflight = inspect_ostfp_migration_source(source, limits)
    if preflight.inspection is None:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an inspectable baseline OSTFP.")
    plan = plan_native_ostfp_migration(preflight)
    blockers = tuple(blocker for blocker in plan.blockers if blocker.path is not None and
                     blocker.code in ("draft-production-review-required", "draft-companion-review-required",
                                      "draft-companion-unsupported", "required-opaque-document",
                                      "vocal-references-unverified"))
    by_path = {}
    for blocker in blockers:
        by_path.setdefault(blocker.path, blocker)
    entries, extracted = _extract_companion_members(preflight.inspection, by_path.values(), max_extracted_bytes)
    return DraftOstfpBlockedCompanionExtraction(plan.original, plan.history_identity, entries, extracted,
                                               "ostfp-migration-review-companion-extraction")


def _extract_companion_members(project, blockers, max_extracted_bytes):
    extracted = 0
    members = []
    for blocker in blockers:
        member = project.read_member(blocker.path)
        if member.byte_length > max_extracted_bytes - extracted:
            raise SdkError("SDK.RESOURCE_LIMIT", "Blocked companions exceed the extraction byte limit.")
        extracted += member.byte_length
        members.append((blocker, member))
    entries = tuple(DraftOstfpBlockedCompanion(blocker, member, member.identify()) for blocker, member in members)
    return entries, extracted


@dataclass(frozen=True, slots=True)
class BaselinePreparedSessionProjection:
    participants: Sequence[dict[str, object]]
    max_document_bytes: int


def project_draft_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *,
                                  prepared_session: BaselinePreparedSessionProjection | None = None,
                                  max_archived_evidence_bytes: int | None = None) -> DraftOstfpBaselineProjection:
    """Project active members into a newly bound 5.4 OSTFP."""
    return _project_native_ostfp_to_baseline(source, limits, prepared_session, max_archived_evidence_bytes, False)


def project_candidate_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *,
                                       prepared_session: BaselinePreparedSessionProjection | None = None,
                                       max_archived_evidence_bytes: int | None = None) -> DraftOstfpBaselineProjection:
    """Project a candidate package with supported active companions into fixed 5.4."""
    return _project_native_ostfp_to_baseline(source, limits, prepared_session, max_archived_evidence_bytes, True)


def _project_native_ostfp_to_baseline(source, limits, prepared_session, max_archived_evidence_bytes, candidate):
    inspect = inspect_native_ostfp_candidate if candidate else inspect_native_ostfp_draft
    draft = inspect(source, limits)
    original_identity = draft.original.identify()
    limit = limits.max_expanded_bytes
    original_manifest = draft.read_member("manifest.json").copy_bytes()
    declared = _record(parse_json(original_manifest))
    companion_blockers = _baseline_projection_companion_blockers(declared)
    evidence = ()
    if max_archived_evidence_bytes is not None:
        _require_count(max_archived_evidence_bytes, "max_archived_evidence_bytes")
        evidence = tuple(item for item in companion_blockers if item.role in ("generation", "reproducibility"))
    archived_paths = {item.path for item in evidence}
    blockers = tuple(item for item in companion_blockers if item.path not in archived_paths
                     and (item.role != "distributedSession" or prepared_session is None))
    if prepared_session is not None and not any(entry["role"] == "distributedSession" for entry in declared.get("documents", [])):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Draft OSTFP has no prepared session companion.")
    if blockers:
        reasons = ", ".join(f"{item.code} at {item.path}" for item in blockers)
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Baseline projection blocked: {reasons}.")
    archived_evidence, _ = _extract_companion_members(draft, evidence, max_archived_evidence_bytes or 0)
    source_documents = declared.get("documents", [])
    omitted = {index for index, entry in enumerate(source_documents) if entry["path"] in archived_paths}
    documents = sorted(enumerate(entry for entry in source_documents if entry["path"] not in archived_paths),
                       key=lambda pair: pair[1]["role"] != "productionSession")
    score = (_project_candidate_core(draft.score.original.copy_bytes(), limit,
             lambda resource_id: draft.resolve_resource(draft.score_path, "coreResource", resource_id)).output if candidate else
             _replace_validated_nested_string(draft.score.original.copy_bytes(), None, "version", "5.4.0", limit))
    validate_core_special_track_references(score.copy_bytes(), limit)
    score_sha = score.identify().sha256
    manifest = _replace_validated_nested_string(original_manifest, None, "packageVersion", "1.4.0", limit)
    manifest = _replace_validated_nested_string(manifest.copy_bytes(), "score", "version", "5.4.0", limit)
    manifest = _replace_validated_nested_string(manifest.copy_bytes(), "score", "sha256", score_sha, limit)
    for key in ("history", "migration"):
        if key in declared:
            manifest = _remove_validated_object_field(manifest.copy_bytes(), None, key, limit)
    history = declared.get("history", [])
    if omitted:
        manifest = _omit_validated_root_array_items(manifest.copy_bytes(), "documents", omitted, limit)
    excluded = {"mimetype", "manifest.json", draft.score_path, *archived_paths, *(entry["path"] for entry in history)}
    rewritten = {}
    production_digest = None
    issued_session = None
    prepared_session_path = None
    for index, entry in documents:
        path, role = entry["path"], entry["role"]
        if role == "supplement":
            continue
        if role == "distributedSession":
            issued_session = _author_bound_baseline_prepared_session(
                draft, limits, draft.read_member(path).copy_bytes(), score.copy_bytes(),
                prepared_session.participants, prepared_session.max_document_bytes,
            )
            prepared_session_path = path
            rewritten[path] = issued_session.output
            for key, value in (("family", "OSTF-Distributed-Session-0.7"), ("version", "0.7"),
                               ("sha256", issued_session.output_identity.sha256)):
                manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", key, value, limit, index=index)
            continue
        version = _BASELINE_PROJECTION_VERSIONS[role]
        source_bytes = draft.read_member(path).copy_bytes()
        document = _rewrite_migration_companion(source_bytes, version, "5.4.0", score_sha, limit, production_digest)
        parsed = _record(parse_json(source_bytes))
        if role == "productionSession" and parsed.get("hostExtensions"):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Production host extensions require separate projection review at {path}.")
        renders = _record(parsed.get("audioModel", {})).get("renders", [])
        if role == "productionSession" and renders:
            if candidate:
                history_ids = [
                    _record(_record(_record(render.get("extensions", {}))
                                    .get(_RENDER_CANDIDATE_MIGRATION_NAMESPACE, {})).get("data", {})).get("sourceHistoryId")
                    for render in renders
                ]
                history_id = history_ids[0]
                if not isinstance(history_id, str) or any(value != history_id for value in history_ids):
                    raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Candidate Render projection requires a shared reissue history at {path}.")
                verify_candidate_audio_render_migration(draft.original.copy_bytes(), limits, history_id, limits)
            document = _rewrite_validated_object_array(document.copy_bytes(), "audioModel", "renders",
                                                       _projection_render_updates(renders, path, original_identity, score_sha, candidate), limit)
        digest = document.identify().sha256
        if role == "productionSession":
            production_digest = digest
        rewritten[path] = document
        manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "version", version, limit, index=index)
        manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "sha256", digest, limit, index=index)
    trailing = [(path, rewritten[path] if path in rewritten else draft.read_member(path))
                for path in draft.member_paths if path not in excluded]
    output = _write_stored_ostfp(draft.score_path, draft.read_member("mimetype"), manifest, score, trailing, limits)
    baseline = inspect_ostfp_migration_source(output.copy_bytes(), limits)
    preflight = _plan_package_migration(baseline, True, _RENDER_PROJECTION_NAMESPACE, prepared_session_path)
    # Successful baseline inspection already rejects missing required assets.
    baseline_blockers = tuple(item for item in preflight.blockers if not candidate or item.code != "unresolved-external-asset")
    if baseline_blockers or baseline.inspection is None:
        codes = ", ".join(item.code for item in baseline_blockers)
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Baseline projection blocked: {codes}.")
    return DraftOstfpBaselineProjection(draft.original, original_identity, baseline.inspection.original,
                                       baseline.archive_identity, baseline.inspection, tuple(entry["id"] for entry in history), issued_session, archived_evidence)


def _projection_render_updates(renders, path, original, score_sha, candidate):
    occupied = {render["id"] for render in renders}
    next_id = 0
    updates = []
    for render in renders:
        supported = _RENDER_CANDIDATE_MIGRATION_NAMESPACE if candidate else _RENDER_MIGRATION_NAMESPACE
        if set(render.get("extensions", {})) - {supported, _RENDER_SCORE_EDIT_NAMESPACE}:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Baseline Render projection cannot rebind unknown Render extensions.")
        next_id += 1
        identifier = f"baseline-render-{next_id}"
        while identifier in occupied:
            next_id += 1
            identifier = f"baseline-render-{next_id}"
        extensions = {"extensions": {_RENDER_PROJECTION_NAMESPACE: {"version": "1.0.0", "data": {
            "sourceArchive": original.as_dict(), "productionPath": path,
            "renderId": render["id"], "scoreSha256": render["scoreSha256"],
        }}}}
        updates.append(({"id": identifier, "scoreSha256": score_sha, "determinism": "stored-output-only"}, "id",
                        extensions if "extensions" not in render else {}, extensions if "extensions" in render else {}))
    return updates


@dataclass(frozen=True, slots=True)
class BaselineAudioRenderProjectionVerification:
    render_id: str
    source_render_id: str
    draft_identity: ArtifactIdentity
    baseline_identity: ArtifactIdentity
    production_path: str


@dataclass(frozen=True, slots=True)
class BaselineAudioRenderProjectionValidation:
    verified: tuple[BaselineAudioRenderProjectionVerification, ...]
    diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]
    scope: str = "baseline-audio-render-projections"


def verify_baseline_audio_render_projection(
    baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, render_id: str,
    draft_source: bytes | bytearray, draft_limits: OstfpLimits, *,
    prepared_session: BaselinePreparedSessionProjection | None = None, max_archived_evidence_bytes: int | None = None,
    candidate_source: bool = False,
) -> BaselineAudioRenderProjectionVerification:
    """Verify a selected baseline Render and all members reproduced by projection."""
    verified, errors = _audit_baseline_render_projection(
        baseline_source, baseline_limits, draft_source, draft_limits, prepared_session, max_archived_evidence_bytes, candidate_source, render_id)
    if errors:
        raise errors[0]
    return verified[0]


def validate_baseline_audio_render_projections(
    baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *,
    prepared_session: BaselinePreparedSessionProjection | None = None, max_archived_evidence_bytes: int | None = None,
    candidate_source: bool = False,
) -> BaselineAudioRenderProjectionValidation:
    """Audit declared Render projections with one replay of the supplied draft."""
    verified, errors = _audit_baseline_render_projection(
        baseline_source, baseline_limits, draft_source, draft_limits, prepared_session, max_archived_evidence_bytes, candidate_source)
    diagnostics = tuple(DraftAudioRenderMigrationDiagnostic(error.diagnostic.code, str(error), *error.location)
                        for error in errors)
    return BaselineAudioRenderProjectionValidation(verified, diagnostics)


def _audit_baseline_render_projection(baseline_source, baseline_limits, draft_source, draft_limits,
                                      prepared_session, max_archived_evidence_bytes, candidate_source, render_id=None):
    baseline = inspect_ostfp(baseline_source, baseline_limits)
    manifest = _record(parse_json(baseline.read_member("manifest.json").copy_bytes()))
    path = next((entry["path"] for entry in manifest.get("documents", []) if entry["role"] == "productionSession"), None)
    renders = []
    if path is not None:
        production = _record(parse_json(baseline.read_member(path).copy_bytes()))
        renders = _record(production.get("audioModel", {})).get("renders", [])
    if (not isinstance(renders, list)
            or any(not isinstance(render, dict) or not isinstance(render.get("id"), str) for render in renders)
            or len({render["id"] for render in renders}) != len(renders)):
        raise SdkError("SDK.INVALID_MANIFEST", "Invalid baseline Render collection.")
    selected = [(index, render) for index, render in enumerate(renders)
                if (_has_render_reissue_link(render, _RENDER_PROJECTION_NAMESPACE) if render_id is None
                    else render["id"] == render_id)]
    if not selected:
        if render_id is not None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Baseline Render is missing.")
        return (), ()
    supplied = ByteSequence.capture(draft_source, draft_limits.max_archive_bytes)
    draft_identity = supplied.identify()
    errors, linked = [], []
    for index, render in selected:
        pointer = f"/audioModel/renders/{index}/extensions/{_RENDER_PROJECTION_NAMESPACE}"
        extensions = render.get("extensions")
        extension = extensions.get(_RENDER_PROJECTION_NAMESPACE) if isinstance(extensions, dict) else None
        data = extension.get("data") if isinstance(extension, dict) and extension.get("version") == "1.0.0" else None
        expected = data.get("sourceArchive") if isinstance(data, dict) else None
        if not isinstance(expected, dict) or not isinstance(data.get("renderId"), str):
            errors.append(_AudioRenderMigrationError("SDK.INVALID_MANIFEST", "Missing or invalid Render projection evidence.",
                                                     path, pointer))
        elif draft_identity.sha256 != expected.get("sha256") or draft_identity.byte_length != expected.get("byteLength"):
            errors.append(_AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Draft ZIP identity differs from projection evidence.",
                                                     path, pointer + "/data/sourceArchive"))
        else:
            linked.append((render["id"], data["renderId"]))
    if not linked:
        return (), errors
    session = next((entry for entry in manifest.get("documents", []) if entry["role"] == "distributedSession"), None)
    if session is not None and prepared_session is None:
        roster = _record(parse_json(baseline.read_member(session["path"]).copy_bytes())).get("participants")
        prepared_session = BaselinePreparedSessionProjection(roster, draft_limits.max_expanded_bytes)
    replay = _project_native_ostfp_to_baseline(supplied.copy_bytes(), draft_limits, prepared_session,
                                               max_archived_evidence_bytes, candidate_source)
    try:
        _check_baseline_projection_members(baseline, replay.inspection)
    except _AudioRenderMigrationError as error:
        errors.append(error)
        return (), errors
    baseline_identity = baseline.original.identify()
    return tuple(BaselineAudioRenderProjectionVerification(identifier, source_id, draft_identity, baseline_identity, path)
                 for identifier, source_id in linked), errors


@dataclass(frozen=True, slots=True)
class BaselinePreparedSessionProjectionVerification:
    baseline_identity: ArtifactIdentity
    draft_identity: ArtifactIdentity
    session_identity: ArtifactIdentity
    source_session_identity: ArtifactIdentity
    score_identity: ArtifactIdentity
    anchor: dict[str, object]


def verify_baseline_prepared_session_projection(
    baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits,
    prepared_session: BaselinePreparedSessionProjection, *, max_archived_evidence_bytes: int | None = None,
) -> BaselinePreparedSessionProjectionVerification:
    """Reproduce a baseline prepared session using an independently supplied participant roster."""
    baseline = inspect_ostfp(baseline_source, baseline_limits)
    replay = project_draft_ostfp_to_baseline(draft_source, draft_limits, prepared_session=prepared_session,
                                            max_archived_evidence_bytes=max_archived_evidence_bytes)
    _check_baseline_projection_members(baseline, replay.inspection)
    session = replay.prepared_session
    return BaselinePreparedSessionProjectionVerification(baseline.original.identify(), replay.original_identity,
                                                         session.output_identity, session.original_identity,
                                                         session.score_identity, session.anchor)


@dataclass(frozen=True, slots=True)
class BaselineProjectionProvenance:
    report: ByteSequence
    report_identity: ArtifactIdentity
    draft_identity: ArtifactIdentity
    baseline_identity: ArtifactIdentity
    score_identity: ArtifactIdentity


def author_baseline_projection_provenance(
    baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits,
    *, identifier: str, draft_uri: str, baseline_uri: str, max_document_bytes: int,
    prepared_session: BaselinePreparedSessionProjection | None = None, max_archived_evidence_bytes: int | None = None,
) -> BaselineProjectionProvenance:
    """Author an external 5.4 exact-byte provenance report after replaying the projection."""
    if (not isinstance(identifier, str) or re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", identifier) is None
            or not isinstance(draft_uri, str) or not draft_uri.strip()
            or not isinstance(baseline_uri, str) or not baseline_uri.strip() or draft_uri == baseline_uri):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a report ID and distinct source and result locators.")
    baseline = inspect_ostfp(baseline_source, baseline_limits)
    replay = project_draft_ostfp_to_baseline(draft_source, draft_limits, prepared_session=prepared_session,
                                            max_archived_evidence_bytes=max_archived_evidence_bytes)
    _check_baseline_projection_members(baseline, replay.inspection)
    draft_identity = replay.original_identity
    baseline_identity = baseline.original.identify()
    score_identity = baseline.score.original.identify()
    media_type = "application/vnd.ostf-project+zip"
    report_value = {
        "profile": "OSTF-Reproducibility", "profileVersion": "1.0.0", "id": identifier,
        "score": {"formatVersion": "5.4.0", "sha256": score_identity.sha256},
        "resources": [
            {"id": "draft-source", "kind": "source", "uri": draft_uri, **draft_identity.as_dict(), "mediaType": media_type},
            {"id": "baseline-output", "kind": "output", "uri": baseline_uri, **baseline_identity.as_dict(),
             "mediaType": media_type, "dependencies": ["draft-source"]},
        ],
    }
    report = ByteSequence.capture(json.dumps(report_value, separators=(",", ":")).encode("utf-8"), max_document_bytes)
    return BaselineProjectionProvenance(report, report.identify(), draft_identity, baseline_identity, score_identity)


def _check_baseline_projection_members(baseline, replay):
    expected_paths = set(replay.member_paths)
    actual_paths = set(baseline.member_paths)
    for path in baseline.member_paths:
        if path not in expected_paths:
            raise _AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Unexpected baseline member.", path, "")
    # Compare the manifest last so changed member bytes are attributed to their own path.
    ordered_paths = [path for path in replay.member_paths if path != "manifest.json"]
    ordered_paths.append("manifest.json")
    for path in ordered_paths:
        if path not in actual_paths or not matches_migration_history_member(
            baseline.read_member(path), replay.read_member(path).identify(),
        ):
            raise _AudioRenderMigrationError("SDK.STALE_ARTIFACT", "Baseline member differs from reproduced projection.", path, "")
