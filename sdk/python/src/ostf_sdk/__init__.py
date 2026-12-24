"""OSTF SDK development bindings for bounded source inspection and retention."""

from dataclasses import dataclass
from hashlib import sha256

__version__ = "1.1.27"
SDK_VERSION = "1.1.27"
MAX_SAFE_INTEGER = (1 << 53) - 1

__all__ = [
    "migrate_core_with_supplied_resources", "inspect_supplied_core_resource",
    "CoreWindowMidiEvent", "read_core_midi_event_window",
    "CoreWindowPhoneme", "read_core_phoneme_window",
    "CoreWindowAlignment", "CoreLyricWindow", "read_core_lyric_window",
    "CoreWindowNote", "read_core_note_window", "CoreVisitNote", "read_core_visit_note_window", "LiteWindowNote", "read_lite_note_window", "open_project",
    "package_score",
    "describe_capabilities",
    "select_offer",
    "inspect_implementation_profile",
    "inspect_implementation_profile_evidence",
    "inspect_packaged_observation_availability",
    "recompute_packaged_observation",
    "PcmComparisonUnavailableError",
    "verify_pcm_audit_record",
    "verify_pcm_audit_scope",
    "verify_packaged_pcm_audit_origins",
    "verify_packaged_pcm_audit",
    "validate_reproducibility_graph",
    "verify_implementation_observation_bindings",
    "recompute_implementation_observation_equality",
    "recompute_implementation_observation_pcm", "PCM_WAVE_S16LE_DECODER", "PCM_WAVE_S24LE_DECODER",
    "check_implementation_offer",
    "project_draft_session_lifecycle_to_baseline",
    "inspect_baseline_session_state_event",
    "verify_baseline_session_state_history",
    "commit_baseline_session_state_event", "initialize_baseline_session_history", "read_baseline_session_history",
    "CoreSpecialTrackReferenceInspection", "validate_core_special_track_references",
    "CoreVocalReferenceInspection", "validate_core_vocal_references",
    "DraftTimeMapEvaluation", "evaluate_draft_core_time_map", "evaluate_draft_ostfp_time_map",
    "attach_draft_package_evidence", "append_candidate_history_snapshot_and_reissue_evidence", "replace_candidate_package_title_and_reissue_evidence", "replace_draft_package_title_and_reissue_evidence", "replace_draft_score_title_and_reissue_evidence",
    "set_draft_score_subtitle_and_reissue_evidence",
    "attach_draft_session_snapshot",
    "DraftSessionSnapshotVerification", "author_draft_session_snapshot", "author_baseline_prepared_session", "BaselinePreparedSession", "verify_draft_session_snapshot", "inspect_score_performance_plan_route", "verify_draft_session_lifecycle",
    "DraftAdoptionCheckpoint", "adopt_draft_dsp_fallback_replacement", "adopt_draft_generation_candidate", "adopt_draft_render_replacement_candidate", "initialize_draft_adoption", "read_draft_adoption",
    "verify_draft_generation_note_scope", "verify_draft_generation_package_scope",
    "DraftGenerationArtifacts", "DraftGenerationOutcomeVerification", "author_draft_generation_outcome", "DraftGenerationCandidate", "author_draft_generation_candidate", "DraftCandidateReportReissueError", "DraftCandidateRenderDependencies", "CandidateRenderDependency", "inspect_draft_candidate_render_dependencies", "DraftCandidateRenderReplacementVerification", "verify_draft_candidate_render_replacement", "verify_draft_render_replacement_package_scope", "verify_draft_generation_outcome",
    "DraftGenerationRequestVerification", "author_draft_generation_request", "verify_draft_generation_request",
    "CandidateGenerationInput", "inspect_candidate_generation_input",
    "read_blob_range",
    "make_efficient_proposal",
    "FullProjectInventory", "ProjectTransferInventory", "make_full_project_inventory", "make_musical_snapshot_inventory",
    "MusicalSnapshotProjection", "project_ostfp_musical_snapshot",
    "author_draft_evidence", "verify_draft_evidence", "DraftEvidenceVerification",
    "DraftHistoryProjectInspection", "inspect_draft_history_project",
    "DraftHistorySnapshotInspection", "inspect_draft_history_snapshot",
    "DraftAudioRenderMigrationVerification", "verify_draft_audio_render_migration", "BaselineAudioRenderProjectionVerification", "BaselineAudioRenderProjectionValidation", "validate_baseline_audio_render_projections", "verify_baseline_audio_render_projection",
    "DraftAudioRenderMigrationDiagnostic", "DraftAudioRenderMigrationValidation", "validate_draft_audio_render_migrations",
    "verify_draft_audio_render_score_edit", "validate_draft_audio_render_score_edits",
    "DraftAudioRenderProvenanceLimits", "DraftAudioRenderProvenanceHop", "DraftAudioRenderProvenanceDiagnostic",
    "DraftAudioRenderProvenanceInspection", "inspect_draft_audio_render_provenance",
    "NativeCoreMigration", "migrate_core_to_native_draft", "DraftCoreBaselineProjection", "project_draft_core_to_baseline", "DraftOstfpBaselineProjection", "BaselinePreparedSessionProjection", "BaselinePreparedSessionProjectionVerification", "verify_baseline_prepared_session_projection", "BaselineProjectionProvenance", "author_baseline_projection_provenance", "DraftOstfpBaselineCompanionBlocker", "DraftOstfpBaselineCompanionInspection", "DraftOstfpBlockedCompanion", "DraftOstfpBlockedCompanionExtraction", "extract_draft_ostfp_baseline_blocked_companions", "extract_ostfp_migration_review_companions", "inspect_draft_ostfp_baseline_companions", "project_draft_ostfp_to_baseline", "inspect_native_core_draft",
    "NativeOstfpMigration", "migrate_ostfp_to_native_draft",
    "inspect_edition_ostfp", "inspect_native_ostfp_candidate", "inspect_native_ostfp_draft", "replace_candidate_score_title", "set_candidate_score_subtitle",
    "AudioModelPlaybackError", "DraftAudioModelDeferredRender", "DraftAudioModelDiagnostic", "DraftAudioModelValidation", "validate_candidate_audio_model", "validate_draft_audio_model", "validate_ostfp_audio_model",
    "NativeHistoryEntry", "NativeHistoryValidation", "validate_native_ostfp_history",
    "NativeOstfpMigrationPlan", "plan_native_ostfp_migration", "extract_ostfp_migration_evidence", "plan_ostfp_generation_reissue", "author_migrated_generation_context", "author_migrated_reproducibility_subject", "append_candidate_history_snapshot", "restore_candidate_history_snapshot", "restore_candidate_migration_source", "restore_draft_migration_source", "restore_draft_history_snapshot", "RestoredDraftMigrationSource", "MigratedReproducibilitySubject", "author_migrated_generation_request", "MigratedGenerationRequest", "inspect_migrated_generation_lineage", "MigratedGenerationContext", "OstfpGenerationReissuePlan", "HistoricalGenerationContext", "HistoricalGenerationRequest", "HistoricalGenerationCandidate", "OstfpMigrationEvidence", "OstfpMigrationEvidenceBinding", "OstfpMigrationEvidenceResource", "OstfpMigrationEvidenceExtraction", "matches_migration_history_member",
    "SDK_VERSION", "ArtifactIdentity", "ByteSequence", "Diagnostic", "SdkError",
    "identify_bytes", "EfficientInventoryRequest", "EfficientFragmentRequest", "EfficientFragmentResponse", "EfficientProposalInspection", "EfficientProposalResources", "EfficientTransactionSnapshot", "EfficientTransactionStore", "EfficientCommitHost", "SqliteEfficientCheckpointStorage", "EfficientCheckpointRecord", "EfficientCheckpointStorage", "EfficientCheckpointWrite", "save_efficient_checkpoint", "EfficientCommitRequest", "EfficientCommitResult", "inspect_efficient_commit_request", "inspect_efficient_commit_result", "make_efficient_commit_result", "EfficientCommitReceipt", "EfficientTransactionRequest", "EfficientProposalStatus", "EfficientStatusDiagnostic", "inspect_efficient_proposal_status", "advance_efficient_proposal_status", "inspect_efficient_transaction_request", "make_efficient_proposal_status", "check_efficient_proposal_resources", "inspect_efficient_proposal", "inspect_efficient_fragment_response", "verify_efficient_fragment_values", "reconstruct_efficient_blob_recipe", "FragmentSelector", "inspect_efficient_fragment_request", "resolve_efficient_fragment", "EfficientBlobRequest", "EfficientBlobChunk", "assemble_efficient_blob", "restore_efficient_blob_chunk", "make_efficient_blob_chunk", "inspect_efficient_blob_request", "inspect_efficient_blob_chunk", "BoundInventoryInspection", "InventoryMember", "InventoryMemberAvailability", "InventoryBindingEvidence", "inspect_bound_inventory", "inspect_efficient_inventory_response", "inspect_efficient_inventory_request", "expand_lite", "expand_lite_bytes", "LiteExpansion", "LiteCoreConversion", "LiteConversionLocations", "LiteOmittedSongField", "project_core_to_lite", "project_ostfp_to_lite", "convert_lite_to_core", "convert_core_to_lite", "convert_ostfp_to_lite", "collapse_to_lite", "LiteCollapseError", "LiteCollapseIssue", "LiteCollapseReason", "CoreInspection", "inspect_core", "replace_candidate_core_title", "set_candidate_core_subtitle", "replace_core_title", "replace_core_subtitle", "add_core_subtitle", "remove_core_subtitle", "CoreTitleEditPreview", "preview_core_title_edit", "CoreSubtitleEditPreview", "CoreSubtitlePresenceEditPreview", "preview_core_subtitle_addition", "preview_core_subtitle_removal", "preview_core_subtitle_edit",
    "CoreResourceStructureDiagnostic", "CoreResourceStructureInspection", "validate_core_resource_structure", "validate_core_interchange", "extract_ostfp_interchange_original", "OstfpInterchangeOriginal", "CoreInterchangeInspection", "validate_ostfp_core_resource_structure", "validate_ostfp_resource_structure", "validate_ostfp_manifest_asset_structure", "validate_ostfp_manifest_structure", "validate_ostfp", "OstfpValidationReport", "OstfpManifestStructureInspection", "OstfpManifestAssetStructureInspection", "OstfpResourceStructureInspection", "OstfpCoreResourceStructureDiagnostic", "OstfpCoreResourceStructureInspection", "CoreSongReferenceInspection", "validate_core_song_references", "CoreTakeGroupDiagnostic", "CoreTakeGroupInspection", "validate_core_take_groups", "OstfpAudioSelectionDiagnostic", "OstfpAudioTakeGroupValidation", "validate_candidate_audio_take_groups", "validate_ostfp_audio_take_groups", "preview_ostfp_score_title_edit", "preview_ostfp_score_subtitle_edit", "OstfpScoreSubtitleEditPreview", "OstfpScoreSubtitlePresenceEditPreview", "preview_ostfp_score_subtitle_addition", "preview_ostfp_score_subtitle_removal", "replace_minimal_ostfp_score_title", "replace_ostfp_score_title", "replace_ostfp_score_subtitle", "add_ostfp_score_subtitle", "remove_ostfp_score_subtitle", "OstfpScoreTitleEditPreview", "OstfpScoreTitleImpact", "ScoreProjection", "project_ostfp_to_score",
    "OstfpPrefixInspection", "inspect_ostfp_prefix", "OstfpInspection", "OstfpAutomationValue", "OstfpAudioVisitGroup", "OstfpAudioVisitSlice", "OstfpAudioVisitSegment", "OstfpNativePhase", "OstfpFrameFraction", "OstfpFitPhase", "OstfpAudioVisitInspection", "OstfpAudioCropCheck", "OstfpLiveAudioInspection", "OstfpPlaybackInspection", "OstfpPlaybackAtInspection", "OstfpVisitPlaybackInspection", "OstfpFixedVisitEvents", "OstfpMidiEntryWarning", "OstfpMidiEntryOrder", "OstfpMidiEntryState", "OstfpMidiEntryProgram", "OstfpFixedVisitGate", "OstfpFixedVisitMidiEvent", "OstfpVisitScoreTrackInspection", "OstfpPlaybackRouteAt", "OstfpPlaybackRoutingAt", "OstfpSoloInspection", "OstfpPlaybackAtRegion", "OstfpPlaybackDeviceState", "OstfpPlaybackNativeState", "OstfpPlaybackRegionInspection", "OstfpStoredRenderersInspection", "OstfpNativeStateInspection", "OstfpRenderAlternativeInspection", "OstfpPortableDeviceInspection", "OstfpProductionRoute", "OstfpProductionRoutingIssue", "OstfpProductionRoutingInspection", "OstfpPortableRoutingInspection", "OstfpSidechainInspection", "OstfpResourceUseInspection", "OstfpResourceMetadataIssue", "UnboundOstfpResource", "OstfpLimits", "inspect_ostfp",
]


@dataclass(frozen=True, slots=True)
class Diagnostic:
    """Local SDK code and bounded explanation, not a wire-protocol diagnostic."""

    code: str
    message: str


class SdkError(ValueError):
    def __init__(self, code: str, message: str, *, pointer: str | None = None) -> None:
        super().__init__(message)
        self.diagnostic = Diagnostic(code=code, message=message)
        self.pointer = pointer


@dataclass(frozen=True, slots=True)
class ArtifactIdentity:
    """Identity of complete original bytes. This is not authority to obtain them."""

    sha256: str
    byte_length: int

    def as_dict(self) -> dict[str, str | int]:
        """Return a new portable value with the shared byteLength spelling."""
        return {"sha256": self.sha256, "byteLength": self.byte_length}


def _require_count(value: int, label: str) -> None:
    # bool is an int subclass; portable counts must not silently accept it.
    if type(value) is not int or not 0 <= value <= MAX_SAFE_INTEGER:
        raise SdkError(
            "SDK.INVALID_ARGUMENT", f"{label} must be a non-negative safe integer."
        )


@dataclass(frozen=True, slots=True, init=False)
class ByteSequence:
    """Owned immutable bytes with explicit capture and copy limits.

    This bounded scaffold accepts bytes and bytearray only. A caller must not
    mutate bytearray storage concurrently during capture. Shared memory,
    arbitrary memoryview exporters, I/O and streaming are outside this API.
    """

    _raw: bytes

    def __init__(self, source: bytes | bytearray, max_byte_length: int) -> None:
        _require_count(max_byte_length, "max_byte_length")
        if type(source) not in (bytes, bytearray):
            raise SdkError("SDK.INVALID_ARGUMENT", "source must be bytes or bytearray.")
        if len(source) > max_byte_length:
            raise SdkError("SDK.RESOURCE_LIMIT", "source exceeds max_byte_length.")
        # bytes is immutable; bytearray is copied. No mutable backing is retained.
        object.__setattr__(self, "_raw", bytes(source))

    @classmethod
    def capture(cls, source: bytes | bytearray, max_byte_length: int) -> "ByteSequence":
        return cls(source, max_byte_length)

    @property
    def byte_length(self) -> int:
        return len(self._raw)

    def copy_bytes(self) -> bytes:
        """Return immutable bytes. Identity may be reused because bytes cannot mutate."""
        return self._raw

    def copy_range(self, offset: int, length: int, max_result_bytes: int) -> bytes:
        """Return [offset, offset + length), rejecting bounds rather than clamping."""
        _require_count(offset, "offset")
        _require_count(length, "length")
        _require_count(max_result_bytes, "max_result_bytes")
        if length > max_result_bytes:
            raise SdkError("SDK.RESOURCE_LIMIT", "range exceeds max_result_bytes.")
        if offset > self.byte_length or length > self.byte_length - offset:
            raise SdkError("SDK.OUT_OF_BOUNDS", "range is outside the complete snapshot.")
        return self._raw[offset : offset + length]

    def identify(self) -> ArtifactIdentity:
        try:
            digest = sha256(self._raw).hexdigest()
        except ValueError as exc:
            raise SdkError(
                "SDK.CRYPTO_UNAVAILABLE", "SHA-256 is unavailable in this environment."
            ) from exc
        return ArtifactIdentity(sha256=digest, byte_length=self.byte_length)


def identify_bytes(source: bytes | bytearray, max_byte_length: int) -> ArtifactIdentity:
    """Hash complete bytes without decoding, JSON parsing or normalization."""
    return ByteSequence.capture(source, max_byte_length).identify()


from ._core import CoreInspection, CoreSubtitleEditPreview, CoreSubtitlePresenceEditPreview, CoreTitleEditPreview, add_core_subtitle, inspect_core, preview_core_subtitle_addition, preview_core_subtitle_edit, preview_core_subtitle_removal, preview_core_title_edit, remove_core_subtitle, replace_candidate_core_title, set_candidate_core_subtitle, replace_core_subtitle, replace_core_title
from ._ostfp import OstfpPrefixInspection, inspect_ostfp_prefix
from ._package import OstfpInspection, OstfpAutomationValue, OstfpAudioVisitGroup, OstfpAudioVisitSlice, OstfpAudioVisitSegment, OstfpNativePhase, OstfpFrameFraction, OstfpFitPhase, OstfpAudioVisitInspection, OstfpAudioCropCheck, OstfpLiveAudioInspection, OstfpPlaybackInspection, OstfpPlaybackAtInspection, OstfpVisitPlaybackInspection, OstfpFixedVisitEvents, OstfpMidiEntryWarning, OstfpMidiEntryOrder, OstfpMidiEntryState, OstfpMidiEntryProgram, OstfpFixedVisitGate, OstfpFixedVisitMidiEvent, OstfpVisitScoreTrackInspection, OstfpPlaybackRouteAt, OstfpPlaybackRoutingAt, OstfpSoloInspection, OstfpPlaybackAtRegion, OstfpPlaybackDeviceState, OstfpPlaybackNativeState, OstfpPlaybackRegionInspection, OstfpStoredRenderersInspection, OstfpNativeStateInspection, OstfpRenderAlternativeInspection, OstfpPortableDeviceInspection, OstfpProductionRoute, OstfpProductionRoutingIssue, OstfpProductionRoutingInspection, OstfpPortableRoutingInspection, OstfpSidechainInspection, OstfpResourceMetadataIssue, OstfpResourceUseInspection, UnboundOstfpResource, inspect_ostfp
from ._package import (
    OstfpAudioSelectionDiagnostic, OstfpAudioTakeGroupValidation, OstfpScoreTitleEditPreview,
    OstfpScoreTitleImpact, OstfpScoreSubtitleEditPreview, OstfpScoreSubtitlePresenceEditPreview, add_ostfp_score_subtitle, preview_ostfp_score_subtitle_addition, preview_ostfp_score_subtitle_edit, preview_ostfp_score_subtitle_removal, preview_ostfp_score_title_edit, remove_ostfp_score_subtitle, replace_minimal_ostfp_score_title, replace_ostfp_score_subtitle, replace_ostfp_score_title, validate_candidate_audio_take_groups, validate_ostfp_audio_take_groups,
)
from ._zip import OstfpLimits
from ._package import open_project, package_score
from ._package import materialize_ostfp_harmony_candidate, materialize_ostfp_melody_candidate, materialize_ostfp_phrase_candidate
__all__.extend(("materialize_ostfp_harmony_candidate", "materialize_ostfp_melody_candidate", "materialize_ostfp_phrase_candidate"))
from ._conversion import (
    DraftHistoryProjectInspection, inspect_draft_history_project,
    DraftHistorySnapshotInspection, inspect_draft_history_snapshot,
    DraftAudioRenderMigrationVerification, verify_draft_audio_render_migration,
    BaselineAudioRenderProjectionVerification, BaselineAudioRenderProjectionValidation,
    validate_baseline_audio_render_projections, verify_baseline_audio_render_projection,
    DraftAudioRenderMigrationDiagnostic, DraftAudioRenderMigrationValidation, validate_draft_audio_render_migrations,
    verify_draft_audio_render_score_edit, validate_draft_audio_render_score_edits,
    DraftAudioRenderProvenanceLimits, DraftAudioRenderProvenanceHop, DraftAudioRenderProvenanceDiagnostic,
    DraftAudioRenderProvenanceInspection, inspect_draft_audio_render_provenance,
    NativeCoreMigration, NativeOstfpMigration, NativeOstfpMigrationPlan, ScoreProjection, matches_migration_history_member,
    DraftOstfpBlockedCompanion, DraftOstfpBlockedCompanionExtraction, extract_draft_ostfp_baseline_blocked_companions, extract_ostfp_migration_review_companions,
    DraftOstfpBaselineCompanionBlocker, DraftOstfpBaselineCompanionInspection, inspect_draft_ostfp_baseline_companions,
    BaselinePreparedSessionProjectionVerification, verify_baseline_prepared_session_projection,
    BaselineProjectionProvenance, author_baseline_projection_provenance,
    BaselinePreparedSessionProjection, migrate_core_to_native_draft, DraftCoreBaselineProjection, project_draft_core_to_baseline, DraftOstfpBaselineProjection, project_draft_ostfp_to_baseline,
    migrate_ostfp_to_native_draft,
    plan_native_ostfp_migration, project_ostfp_to_score,
)
from ._validation import inspect_native_core_candidate, inspect_native_core_draft, validate_candidate_core_take_groups
from ._conversion import (CandidateAudioRenderMigrationVerification, CandidateOstfpMigration, migrate_draft_core_to_candidate,
                          migrate_draft_ostfp_to_candidate, project_candidate_core_to_baseline, project_candidate_ostfp_to_baseline,
                          verify_candidate_audio_render_migration)

__all__ += ("inspect_native_core_candidate", "validate_candidate_core_take_groups", "migrate_draft_core_to_candidate", "CandidateOstfpMigration", "migrate_draft_ostfp_to_candidate")
__all__ += ("CandidateAudioRenderMigrationVerification", "verify_candidate_audio_render_migration")
__all__ += ("project_candidate_core_to_baseline", "project_candidate_ostfp_to_baseline")
from ._native_history import NativeHistoryEntry, NativeHistoryValidation, validate_native_ostfp_history
from ._native_evidence import DraftEvidenceVerification, author_draft_evidence, verify_draft_evidence
from ._native_adoption import (
    DraftAdoptionCheckpoint, adopt_draft_dsp_fallback_replacement, adopt_draft_generation_candidate, adopt_draft_render_replacement_candidate,
    initialize_draft_adoption, read_draft_adoption,
)
from ._native_session import BaselinePreparedSession, author_baseline_prepared_session, DraftSessionSnapshotVerification, attach_draft_session_snapshot, author_draft_session_snapshot, inspect_score_performance_plan_route, verify_draft_session_lifecycle, verify_draft_session_snapshot
from ._native_session import inspect_baseline_session_state_event, project_draft_session_lifecycle_to_baseline, verify_baseline_session_state_history
from ._baseline_session_storage import commit_baseline_session_state_event, initialize_baseline_session_history, read_baseline_session_history
from ._implementation_profile import check_implementation_offer, describe_capabilities, inspect_implementation_profile, inspect_implementation_profile_evidence, recompute_implementation_observation_equality, select_offer, verify_implementation_observation_bindings
from ._implementation_profile import PCM_WAVE_S16LE_DECODER, PCM_WAVE_S24LE_DECODER, PcmComparisonUnavailableError, recompute_implementation_observation_pcm, verify_packaged_pcm_audit, verify_packaged_pcm_audit_origins, verify_pcm_audit_record, verify_pcm_audit_scope
from ._implementation_profile import inspect_packaged_observation_availability, recompute_packaged_observation, validate_reproducibility_graph
from ._native_time_map import DraftTimeMapEvaluation, evaluate_draft_core_time_map, evaluate_draft_ostfp_time_map
from ._native_generation import DraftGenerationRequestVerification, author_draft_generation_request, verify_draft_generation_request
from ._native_generation import CandidateGenerationInput, inspect_candidate_generation_input
from ._native_generation import (
    DraftGenerationArtifacts, DraftGenerationOutcomeVerification, author_draft_generation_outcome,
    DraftGenerationCandidate, author_draft_generation_candidate,
    DraftCandidateRenderDependencies, CandidateRenderDependency, inspect_draft_candidate_render_dependencies,
    DraftCandidateRenderReplacementVerification, verify_draft_candidate_render_replacement, verify_draft_render_replacement_package_scope,
    verify_draft_generation_outcome,
    verify_draft_generation_note_scope,
    verify_draft_generation_package_scope,
)
from ._package import (
    attach_draft_package_evidence, inspect_edition_ostfp, inspect_native_ostfp_candidate, inspect_native_ostfp_draft, replace_candidate_score_title, set_candidate_score_subtitle,
    append_candidate_history_snapshot_and_reissue_evidence,
    replace_candidate_package_title_and_reissue_evidence,
    replace_draft_package_title_and_reissue_evidence,
    AudioModelPlaybackError, DraftAudioModelDeferredRender, DraftAudioModelDiagnostic, DraftAudioModelValidation, validate_candidate_audio_model, validate_draft_audio_model, validate_ostfp_audio_model,
    replace_draft_score_title_and_reissue_evidence, set_draft_score_subtitle_and_reissue_evidence,
)
from ._validation import CoreResourceStructureDiagnostic, CoreResourceStructureInspection, validate_core_resource_structure, CoreSongReferenceInspection, CoreTakeGroupDiagnostic, CoreTakeGroupInspection, validate_core_song_references, validate_core_take_groups
from ._validation import (CoreSpecialTrackReferenceInspection, CoreVocalReferenceInspection,
                          validate_core_special_track_references, validate_core_vocal_references)

from ._lite import LiteCollapseError, LiteCollapseIssue, LiteCollapseReason, LiteConversionLocations, LiteCoreConversion, LiteExpansion, LiteOmittedSongField, collapse_to_lite, convert_core_to_lite, convert_lite_to_core, convert_ostfp_to_lite, expand_lite, expand_lite_bytes, project_core_to_lite, project_ostfp_to_lite
from ._musical_snapshot import MusicalSnapshotProjection, project_ostfp_musical_snapshot
from ._efficient_exchange import (
    make_efficient_proposal, read_blob_range,
    FullProjectInventory, ProjectTransferInventory, make_full_project_inventory, make_musical_snapshot_inventory,
    BoundInventoryInspection, EfficientCommitRequest, EfficientCommitResult, EfficientFragmentRequest, EfficientFragmentResponse, EfficientProposalInspection, EfficientProposalResources, EfficientProposalStatus, EfficientStatusDiagnostic, EfficientTransactionRequest, FragmentSelector, EfficientBlobChunk, EfficientBlobRequest, EfficientInventoryRequest, InventoryBindingEvidence, InventoryMember, InventoryMemberAvailability,
    advance_efficient_proposal_status, assemble_efficient_blob, restore_efficient_blob_chunk, check_efficient_proposal_resources, inspect_bound_inventory, inspect_efficient_fragment_request, inspect_efficient_fragment_response, inspect_efficient_blob_chunk, inspect_efficient_blob_request, inspect_efficient_inventory_request, inspect_efficient_inventory_response, inspect_efficient_proposal, inspect_efficient_proposal_status, inspect_efficient_transaction_request, inspect_efficient_commit_request, inspect_efficient_commit_result, make_efficient_commit_result, make_efficient_blob_chunk, reconstruct_efficient_blob_recipe, resolve_efficient_fragment, verify_efficient_fragment_values,
)
from ._efficient_transactions import EfficientTransactionSnapshot, EfficientTransactionStore, make_efficient_proposal_status
from ._efficient_commit import EfficientCommitHost, EfficientCommitReceipt
from ._efficient_checkpoint_storage import EfficientCheckpointRecord, EfficientCheckpointStorage, EfficientCheckpointWrite, save_efficient_checkpoint
from ._efficient_checkpoint_sqlite import SqliteEfficientCheckpointStorage

from ._generation_exchange import (
    BaselineGenerationContext, author_baseline_generation_context,
    BaselineActiveGenerationContextDiagnostic, BaselineActiveGenerationContextValidation, validate_baseline_active_generation_context, inspect_edition_generation_context,
    BaselineGenerationContextAttachment, attach_baseline_generation_context,
    GenerationProjectArtifactInspection, inspect_generation_project_artifact, verify_generation_request_member,
    GenerationSubmitBinding, inspect_generation_submit_binding,
    GenerationCandidateBinding, inspect_generation_candidate_binding,
    GenerationCandidateDiagnostic, validate_generation_candidate,
    GenerationJobSnapshot, GenerationJobUpdate, GenerationSubmission, inspect_generation_job_state, inspect_generation_submission,
    GenerationCandidateCorrelation, correlate_generation_candidate,
    GenerationJobProgress, GenerationStatusReply, inspect_generation_status_reply,
    GenerationCancellationReply, inspect_generation_cancellation_reply,
    GenerationJobHistory, inspect_generation_job_history,
    GenerationCapabilities, GenerationOfferCorrelation, inspect_generation_capabilities, correlate_generation_offer,
    compare_candidate_frame_duration_limit, compare_candidate_source_duration_limit, compare_draft_visit_duration_limit,
    GenerationClientJob, GenerationDiagnosticNotice, inspect_generation_client_job, inspect_generation_diagnostic,
    GenerationSubmissionDecision, GenerationSubmissionLedger,
    GenerationProviderCheckpoint, GenerationProviderJob, restore_generation_provider_checkpoint, save_generation_provider_checkpoint,
    GenerationProviderSubmitResult, commit_generation_provider_submit,
    GenerationProviderCandidateResult, commit_generation_provider_candidate,
    respond_generation_provider_job,
    GenerationProviderJobStateResult, commit_generation_provider_job_state,
)

from ._package import OstfpDocumentBytes, OstfpMigrationSource, inspect_ostfp_migration_source, read_ostfp_document_bytes
from ._validation import CoreMigrationSource, inspect_core_migration_source

__all__ += [
    "OstfpDocumentBytes", "OstfpMigrationSource", "inspect_ostfp_migration_source", "read_ostfp_document_bytes",
    "CoreMigrationSource", "inspect_core_migration_source",
    "GenerationProjectArtifactInspection", "inspect_generation_project_artifact", "BaselineGenerationContext", "author_baseline_generation_context", "BaselineActiveGenerationContextDiagnostic", "BaselineActiveGenerationContextValidation", "validate_baseline_active_generation_context", "inspect_edition_generation_context", "BaselineGenerationContextAttachment", "attach_baseline_generation_context", "verify_generation_request_member",
    "GenerationSubmitBinding", "inspect_generation_submit_binding",
    "GenerationCandidateBinding", "inspect_generation_candidate_binding",
    "GenerationCandidateDiagnostic", "validate_generation_candidate",
    "GenerationJobSnapshot", "GenerationJobUpdate", "GenerationSubmission", "inspect_generation_job_state", "inspect_generation_submission",
    "GenerationCandidateCorrelation", "correlate_generation_candidate",
    "GenerationJobProgress", "GenerationStatusReply", "inspect_generation_status_reply",
    "GenerationCancellationReply", "inspect_generation_cancellation_reply",
    "GenerationJobHistory", "inspect_generation_job_history",
    "GenerationCapabilities", "GenerationOfferCorrelation", "inspect_generation_capabilities", "correlate_generation_offer",
    "compare_candidate_frame_duration_limit", "compare_candidate_source_duration_limit", "compare_draft_visit_duration_limit",
    "GenerationClientJob", "GenerationDiagnosticNotice", "inspect_generation_client_job", "inspect_generation_diagnostic",
    "GenerationSubmissionDecision", "GenerationSubmissionLedger",
    "GenerationProviderCheckpoint", "GenerationProviderJob", "restore_generation_provider_checkpoint", "save_generation_provider_checkpoint",
    "GenerationProviderSubmitResult", "commit_generation_provider_submit",
    "GenerationProviderCandidateResult", "commit_generation_provider_candidate",
    "respond_generation_provider_job",
    "GenerationProviderJobStateResult", "commit_generation_provider_job_state",
]

from ._package import (OstfpCoreResourceStructureDiagnostic, OstfpCoreResourceStructureInspection,
                       OstfpResourceStructureInspection, validate_ostfp_core_resource_structure,
                       validate_ostfp_resource_structure)

from ._package import OstfpManifestAssetStructureInspection, validate_ostfp_manifest_asset_structure

from ._package import OstfpManifestStructureInspection, validate_ostfp_manifest_structure

from ._package import OstfpValidationReport, validate_ostfp
from ._package import (
    insert_ostfp_device_automation_point, remove_ostfp_device_automation_point,
    replace_ostfp_device_automation_point, replace_ostfp_plugin_state, replace_ostfp_sidechain_gain,
)
from ._production_audio import (ProductionWaveEvidenceReview, bind_ostfp_production_wave, stage_ostfp_native_audio_region_crop,
                                stage_ostfp_native_audio_region_move, stage_ostfp_audio_visit_comp_selection,
                                clear_ostfp_audio_visit_comp_selection)
__all__ += ["ProductionWaveEvidenceReview", "bind_ostfp_production_wave", "stage_ostfp_native_audio_region_crop",
            "stage_ostfp_native_audio_region_move", "stage_ostfp_audio_visit_comp_selection", "clear_ostfp_audio_visit_comp_selection"]
__all__ += [
    "insert_ostfp_device_automation_point", "remove_ostfp_device_automation_point",
    "replace_ostfp_device_automation_point", "replace_ostfp_plugin_state", "replace_ostfp_sidechain_gain",
]

from ._validation import CoreInterchangeInspection, validate_core_interchange

from ._package import OstfpInterchangeOriginal, extract_ostfp_interchange_original

from ._conversion import (OstfpMigrationEvidence, OstfpMigrationEvidenceBinding, OstfpMigrationEvidenceExtraction,
                          OstfpMigrationEvidenceResource, extract_ostfp_migration_evidence)

from ._conversion import (HistoricalGenerationCandidate, HistoricalGenerationContext, HistoricalGenerationRequest,
                          OstfpGenerationReissuePlan, plan_ostfp_generation_reissue)

from ._conversion import (MigratedGenerationContext, MigratedGenerationRequest, author_migrated_generation_context,
                          author_migrated_generation_request, inspect_migrated_generation_lineage)

from ._native_generation import DraftCandidateReportReissueError

from ._conversion import MigratedReproducibilitySubject, author_migrated_reproducibility_subject

from ._conversion import RestoredDraftMigrationSource, append_candidate_history_snapshot, restore_candidate_history_snapshot, restore_candidate_migration_source, restore_draft_history_snapshot, restore_draft_migration_source

from ._tool_negotiation import (DRAFT_VST3_TOOL_DISCOVERY_ID, ToolAgreement, ToolCapabilities, ToolOperation,
                                ToolProposalRequest, encode_draft_tool_proposal_request, negotiate_draft_tool,
                                parse_draft_tool_description, parse_draft_tool_proposal_request)

__all__ += [
    "DRAFT_VST3_TOOL_DISCOVERY_ID", "ToolAgreement", "ToolCapabilities", "ToolOperation", "ToolProposalRequest",
    "encode_draft_tool_proposal_request", "negotiate_draft_tool", "parse_draft_tool_description", "parse_draft_tool_proposal_request",
]
from ._tool_parameter_catalog import DraftToolParameter, DraftToolParameterCatalog, parse_draft_tool_parameter_catalog
__all__ += ["DraftToolParameter", "DraftToolParameterCatalog", "parse_draft_tool_parameter_catalog"]
from ._tool_parameter_proposal import (
    DraftToolParameterBlock, DraftToolParameterDecision, check_draft_tool_parameter_proposal,
)
__all__ += ["DraftToolParameterBlock", "DraftToolParameterDecision", "check_draft_tool_parameter_proposal"]

from ._tool_velocity import DraftCoreVelocityOutput, DraftVelocityChange, parse_draft_velocity_changes, resolve_draft_velocity_scope, write_draft_core_note_velocities
from ._tool_velocity import DraftClipVelocityEdit, inspect_draft_core_comp_note_links, plan_draft_velocity_clip_edits, resolve_draft_core_comp_output_notes, resolve_draft_core_velocity_comp_spans, resolve_draft_velocity_comp_spans, resolve_draft_velocity_owner_notes, resolve_draft_velocity_owner_spans, resolve_draft_velocity_target_range, write_draft_core_velocity_batch
from ._tool_velocity import write_draft_core_comp_output_velocities
__all__ += ["write_draft_core_comp_output_velocities"]
__all__ += ["DraftClipVelocityEdit", "inspect_draft_core_comp_note_links", "plan_draft_velocity_clip_edits", "resolve_draft_core_comp_output_notes", "resolve_draft_core_velocity_comp_spans", "resolve_draft_velocity_comp_spans", "resolve_draft_velocity_owner_notes", "resolve_draft_velocity_owner_spans", "resolve_draft_velocity_target_range", "write_draft_core_velocity_batch"]
from ._tool_scale import parse_draft_scale_additions, stage_draft_scale_additions, write_draft_core_scale_additions
from ._tool_scale import DraftScaleContext, encode_draft_scale_context, read_draft_scale_context
from ._package import OstfpNativeSidechainBindingStatus, OstfpNativeSidechainPort, OstfpProductionDeviceSlot, OstfpProductionSidechain
from ._tool_note_split import DraftCoreNoteSplitOutput, parse_draft_note_splits, stage_draft_note_splits, write_draft_core_note_splits
__all__ += ["DraftCoreNoteSplitOutput", "parse_draft_note_splits", "stage_draft_note_splits", "write_draft_core_note_splits"]
__all__ += ["parse_draft_scale_additions", "stage_draft_scale_additions", "write_draft_core_scale_additions"]
__all__ += ["DraftScaleContext", "encode_draft_scale_context", "read_draft_scale_context", "OstfpProductionDeviceSlot",
            "OstfpNativeSidechainBindingStatus", "OstfpNativeSidechainPort", "OstfpProductionSidechain"]
from ._tool_scale_host import DraftOstfpScaleHost, DraftOstfpScaleSelection, DraftOstfpScaleSnapshot
__all__ += ["DraftOstfpScaleHost", "DraftOstfpScaleSelection", "DraftOstfpScaleSnapshot"]
from ._dsp_fallback_replacement import DraftDspFallbackReplacement, verify_draft_dsp_fallback_replacement
__all__ += ["DraftDspFallbackReplacement", "verify_draft_dsp_fallback_replacement"]
from ._ostfp_native_restore import assess_ostfp_native_restore
from ._ostfp_host_inventory import inspect_ostfp_host_inventory, inspect_supplied_ostfp_external_asset
from ._expression import interpret_expression_velocity, sample_expression_source_lane
from ._implementation_profile import record_packaged_equality_observation
from ._dsp_render import preflight_portable_dsp_serial, render_portable_dsp_serial
__all__.extend(["preflight_portable_dsp_serial", "render_portable_dsp_serial"])
from ._music_generation import (
    HarmonyCandidate, HarmonyCoreOutput, HarmonyGeneratedChord, HarmonyGenerationContext,
    HarmonyGenerationRequest, HarmonyProvider, HarmonyProviderResult, generate_harmony, materialize_harmony_candidate,
)
__all__.extend((
    "HarmonyCandidate", "HarmonyCoreOutput", "HarmonyGeneratedChord", "HarmonyGenerationContext",
    "HarmonyGenerationRequest", "HarmonyProvider", "HarmonyProviderResult", "generate_harmony", "materialize_harmony_candidate",
))
from ._melody_generation import (
    MelodyCandidate, MelodyCoreOutput, MelodyGeneratedNote, MelodyGenerationContext, MelodyGenerationRequest,
    MelodyProvider, MelodyProviderResult, generate_melody, materialize_melody_candidate,
)
__all__.extend((
    "MelodyCandidate", "MelodyCoreOutput", "MelodyGeneratedNote", "MelodyGenerationContext", "MelodyGenerationRequest",
    "MelodyProvider", "MelodyProviderResult", "generate_melody", "materialize_melody_candidate",
))
from ._bass_generation import (
    BassCandidate, BassCoreOutput, BassGeneratedNote, BassGenerationContext, BassGenerationRequest,
    BassProvider, BassProviderResult, generate_bass, materialize_bass_candidate,
)
__all__.extend((
    "BassCandidate", "BassCoreOutput", "BassGeneratedNote", "BassGenerationContext", "BassGenerationRequest",
    "BassProvider", "BassProviderResult", "generate_bass", "materialize_bass_candidate",
))
from ._rhythm_generation import (
    RhythmCandidate, RhythmCoreOutput, RhythmGeneratedNote, RhythmGenerationContext, RhythmGenerationRequest,
    RhythmHit, RhythmProvider, RhythmProviderResult, generate_rhythm, materialize_rhythm_candidate,
)
__all__.extend((
    "RhythmCandidate", "RhythmCoreOutput", "RhythmGeneratedNote", "RhythmGenerationContext", "RhythmGenerationRequest",
    "RhythmHit", "RhythmProvider", "RhythmProviderResult", "generate_rhythm", "materialize_rhythm_candidate",
))
from ._phrase_generation import (
    PhraseCandidate, PhraseCoreOutput, PhraseGenerationRequest, PhraseProviders, generate_phrase, materialize_phrase_candidate,
)
__all__.extend(("PhraseCandidate", "PhraseCoreOutput", "PhraseGenerationRequest", "PhraseProviders", "generate_phrase",
                "materialize_phrase_candidate"))
__all__.append("record_packaged_equality_observation")
__all__.extend(("interpret_expression_velocity", "sample_expression_source_lane"))
__all__ += ["assess_ostfp_native_restore", "inspect_ostfp_host_inventory", "inspect_supplied_ostfp_external_asset"]
from ._package import (OstfpProductionHostExtension, add_candidate_production_host_extension, remove_candidate_production_host_extension,
                       CandidateAudioCompRenderReference, CandidateAudioCompSelectionInspection, inspect_candidate_audio_comp_selection, inspect_ostfp_audio_comp_selection, write_candidate_audio_comp_selection, write_ostfp_audio_comp_selection, inspect_ostfp_production_host_extension, replace_candidate_production_host_extension, transfer_reviewed_production_host_extension,
                       OstfpVelocityEditReview, OstfpVelocityEditReviewError, OstfpVelocityEditScope,
                       inspect_ostfp_tools_edit_scope, inspect_ostfp_velocity_edit_scope, write_ostfp_comp_output_velocities, write_ostfp_note_splits, write_ostfp_note_velocities,
                       write_ostfp_scale_additions, write_ostfp_velocity_batch)

__all__ += ["DraftCoreVelocityOutput", "DraftVelocityChange", "parse_draft_velocity_changes", "resolve_draft_velocity_scope", "write_draft_core_note_velocities", "write_ostfp_note_velocities",
            "OstfpVelocityEditReview", "OstfpVelocityEditReviewError", "OstfpVelocityEditScope", "inspect_ostfp_tools_edit_scope", "inspect_ostfp_velocity_edit_scope",
            "write_ostfp_scale_additions", "write_ostfp_velocity_batch", "OstfpProductionHostExtension",
            "inspect_ostfp_production_host_extension", "add_candidate_production_host_extension",
            "CandidateAudioCompRenderReference", "CandidateAudioCompSelectionInspection", "inspect_candidate_audio_comp_selection", "inspect_ostfp_audio_comp_selection", "write_candidate_audio_comp_selection", "write_ostfp_audio_comp_selection", "remove_candidate_production_host_extension", "replace_candidate_production_host_extension", "transfer_reviewed_production_host_extension", "write_ostfp_comp_output_velocities", "write_ostfp_note_splits"]

from ._lite_note_window import LiteWindowNote, read_lite_note_window
from ._validation import CoreWindowNote, read_core_note_window, CoreVisitNote, read_core_visit_note_window
from ._package import CoreSourceTickPosition, read_core_source_tick_positions, CoreSourceFramePosition, OstfpFitAudioRegionFrame, OstfpNativeAudioRegionPlacement, OstfpPlanSourceTick, read_core_source_frame_positions
__all__ += ["CoreSourceTickPosition", "read_core_source_tick_positions", "CoreSourceFramePosition", "OstfpFitAudioRegionFrame", "OstfpNativeAudioRegionPlacement", "OstfpPlanSourceTick", "read_core_source_frame_positions"]
from ._validation import CoreLyricWindow, CoreWindowAlignment, read_core_lyric_window
from ._conversion import migrate_core_with_supplied_resources
from ._validation import inspect_supplied_core_resource, CoreWindowMidiEvent, read_core_midi_event_window, CoreWindowPhoneme, read_core_phoneme_window

from ._tool_project_sync import ProjectSyncClient, ProjectSyncHost, ProjectSyncSnapshot

__all__ += ["ProjectSyncClient", "ProjectSyncHost", "ProjectSyncSnapshot"]

from ._external_session import ExternalOstfSession

__all__ += ["ExternalOstfSession"]

from ._ai_connection import AiConnectionManager

__all__ += ["AiConnectionManager"]

from ._generation_ai_adapter import create_generation_exchange_ai_adapter
from ._generation_exchange import read_generation_provider_submission

__all__ += ["create_generation_exchange_ai_adapter", "read_generation_provider_submission"]

from ._track_freeze import DraftTrackFreezeInspection, DraftTrackFreezeRecordInspection, inspect_draft_track_freezes

__all__ += ["DraftTrackFreezeInspection", "DraftTrackFreezeRecordInspection", "inspect_draft_track_freezes"]

from ._track_freeze import DraftBoundTrackFreeze, DraftOstfpTrackFreezeInspection, inspect_draft_ostfp_track_freezes

__all__ += ["DraftBoundTrackFreeze", "DraftOstfpTrackFreezeInspection", "inspect_draft_ostfp_track_freezes"]

from ._track_freeze import DraftTrackFreezeStaging, stage_draft_track_freeze, stage_draft_track_rerender

__all__ += ["DraftTrackFreezeStaging", "stage_draft_track_freeze", "stage_draft_track_rerender"]

from ._track_freeze import (DraftTrackUnfreezeAllStaging, DraftTrackUnfreezeStaging, stage_draft_track_unfreeze,
                           stage_draft_track_unfreeze_all)

__all__ += ["DraftTrackUnfreezeStaging", "stage_draft_track_unfreeze",
            "DraftTrackUnfreezeAllStaging", "stage_draft_track_unfreeze_all"]

from ._tool_global_inventory import DraftGlobalMixInventory, parse_draft_global_mix_inventory

__all__ += ["DraftGlobalMixInventory", "parse_draft_global_mix_inventory"]
from ._tool_global_inventory import (
    DraftGlobalMixParameterQuery, DraftGlobalMixParameterSelection, select_draft_global_mix_parameters,
)

__all__ += ["DraftGlobalMixParameterQuery", "DraftGlobalMixParameterSelection", "select_draft_global_mix_parameters"]

from ._tool_global_batch import DraftGlobalMixBatchPreview, preview_draft_global_mix_batch

__all__ += ["DraftGlobalMixBatchPreview", "preview_draft_global_mix_batch"]

from ._lite import ConversionResult, convert_core_to_lite_result, convert_ostfp_to_lite_result

__all__ += ["ConversionResult", "convert_core_to_lite_result", "convert_ostfp_to_lite_result"]

from ._musicxml import MusicXmlTempoError
from ._musicxml_tempo import MusicXmlInitialTempoPreview, preview_musicxml_initial_tempo, stage_musicxml_initial_tempo
from ._musicxml_repeat import MusicXmlRepeatPreview, preview_musicxml_repeat, stage_musicxml_repeat
from ._musicxml_repeat_package import MusicXmlOstfpRepeatPreview, preview_musicxml_ostfp_repeat, stage_musicxml_ostfp_repeat

__all__ += ["MusicXmlTempoError", "MusicXmlInitialTempoPreview", "preview_musicxml_initial_tempo", "stage_musicxml_initial_tempo"]
__all__ += ["MusicXmlRepeatPreview", "preview_musicxml_repeat", "stage_musicxml_repeat"]
__all__ += ["MusicXmlOstfpRepeatPreview", "preview_musicxml_ostfp_repeat", "stage_musicxml_ostfp_repeat"]

from ._edition_ostfp_validation import EditionOstfpValidationReport, preflight_edition_ostfp, validate_edition_ostfp

__all__ += ["EditionOstfpValidationReport", "preflight_edition_ostfp", "validate_edition_ostfp"]

from ._note_staging import CoreNotePlacement, stage_core_note_placements
__all__ += ["CoreNotePlacement", "stage_core_note_placements"]

from ._core_midi_edit import stage_core_midi_event_values
__all__ += ["stage_core_midi_event_values"]

from ._core_note_edit import stage_core_note_edits
__all__ += ["stage_core_note_edits"]

from ._core_transport import TransportBlock, plan_transport_block
__all__ += ["TransportBlock", "plan_transport_block"]

from ._core_time_map import CoreMeterPoint, CoreTempoMeterMap, CoreTempoPoint, read_core_tempo_meter_map
__all__ += ["CoreMeterPoint", "CoreTempoMeterMap", "CoreTempoPoint", "read_core_tempo_meter_map"]

from ._notation_melody import stage_notation_melody, stage_piano_score, stage_notation_spelling, stage_notation_beams, stage_notation_ending, stage_notation_repeats, stage_notation_jump, stage_notation_marks, stage_notation_phrasing, stage_notation_grace_notes, stage_notation_courtesy_accidentals, stage_notation_splits, stage_notation_rests, export_notation_multi_measure_rests, stage_notation_multi_measure_rests, read_notation_multi_measure_rests, stage_notation_transposition
__all__ += ["stage_notation_melody", "stage_piano_score", "stage_notation_spelling", "stage_notation_beams", "stage_notation_ending", "stage_notation_repeats", "stage_notation_jump", "stage_notation_marks", "stage_notation_phrasing", "stage_notation_grace_notes", "stage_notation_courtesy_accidentals", "stage_notation_splits", "stage_notation_rests", "export_notation_multi_measure_rests", "stage_notation_multi_measure_rests", "read_notation_multi_measure_rests", "stage_notation_transposition"]
