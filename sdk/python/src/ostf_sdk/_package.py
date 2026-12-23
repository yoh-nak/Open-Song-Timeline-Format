"""Bounded OSTFP 1.4.0 inventory and resource binding inspection."""

from bisect import bisect_right
from contextlib import contextmanager
from dataclasses import dataclass, field, replace
from fractions import Fraction
from itertools import groupby
from graphlib import CycleError, TopologicalSorter
import json
from math import isfinite
import re
from struct import iter_unpack
from types import MappingProxyType
from typing import Callable, Generic, Iterable, Literal, Mapping, NoReturn, Sequence, TypeVar, cast

from . import ArtifactIdentity, ByteSequence, Diagnostic, MAX_SAFE_INTEGER, SdkError
from ._core import CoreInspection, CoreSubtitleEditPreview, CoreSubtitlePresenceEditPreview, CoreTitleEditPreview, add_core_subtitle, preview_core_subtitle_addition, preview_core_subtitle_edit, preview_core_subtitle_removal, preview_core_title_edit, remove_core_subtitle, replace_core_subtitle, replace_core_title
from ._json import _append_validated_root_array_member, _insert_validated_nested_string, _omit_validated_root_array_items, _remove_validated_nested_string, _replace_validated_array_scalars, _replace_validated_nested_array_number, _replace_validated_nested_string, _rewrite_validated_object_array, parse_json
from ._json import _insert_validated_array_members, _remove_validated_array_member, _validated_decimal_array_field_ratios
from ._json import _replace_validated_nested_string_array
from ._package_evidence import (CANDIDATE_PACKAGE_EVIDENCE_FAMILY, CANDIDATE_PACKAGE_EVIDENCE_VERSION,
                                PACKAGE_EVIDENCE_FAMILY, PACKAGE_EVIDENCE_VERSION, build_package_evidence,
                                verify_package_evidence_member)
from ._core import _inspect_core_value, _require_candidate_metadata_extension_review
from ._core_references import _inspect_notation, _create_draft_entity_resolver, inspect_core_vocal_references, inspect_draft_entity_refs, inspect_interchange, inspect_interchange_targets
from ._native_history import NativeHistoryValidation, validate_native_ostfp_history
from ._validation import (
    _inspect_edition_core,
    CoreResourceStructureDiagnostic, _inspect_core_resource_structure, _inspect_manifest_asset_structure, _inspect_manifest_structure,
    _inspect_production_asset_rows, _inspect_resource_rows, _inspect_core_take_groups, _inspect_core_special_track_references,
    CoreTakeGroupDiagnostic, TakeGroupReferenceCode, TakeIntervalCode, TakeSelectionDiagnosticCode,
    _audit_clip_choice_dependencies, _audit_take_intervals, _core_take_migration_blockers, _finite_visit, _ordered_finite_visits, _saved_visit_comp_overrides, _unique_visit_record,
    _visit_source_ranges, _visit_tick_range, VisitOverrideCode,
    _index_takes, _inspect_core_take_group_identities, _inspect_saved_take_selection, _take_group_anchor_check,
)
from ._zip import OstfpLimits, _measure_stored_ostfp, _write_stored_ostfp, read_zip
from ._zip_path import zip_path_key
from ._tool_velocity import (
    DraftClipVelocityEdit, DraftVelocityChange, write_draft_core_comp_output_velocities,
    write_draft_core_note_velocities, write_draft_core_velocity_batch,
)
from ._tool_scale import write_draft_core_scale_additions
from ._tool_note_split import write_draft_core_note_splits
from ._music_generation import HarmonyCandidate, HarmonyGenerationRequest, materialize_harmony_candidate
from ._melody_generation import MelodyCandidate, MelodyGenerationRequest, materialize_melody_candidate
from ._phrase_generation import PhraseCandidate, PhraseGenerationRequest, materialize_phrase_candidate

_DRAFT_COMPANION_VERSIONS = {"productionSession": "0.8.0-draft.1", "expression": "1.1.0-draft.1", "dsp": "1.1.0-draft.1"}
_DRAFT_AUTHORED_DSP_EXAMPLE = "OSTF-Authored-DSP-Example"
_EDITION_PROFILES = {
    "distributedSession": ("OSTF-Distributed-Session-0.8", "0.8"),
    "generation": ("OSTF-Generative-Music", "1.2.0"),
    "reproducibility": ("OSTF-Reproducibility", "1.1.0"),
}

_ACTIVE = {
    "productionSession": ("OSTF-Production-Session", "0.7.0", "productionAsset"),
    "distributedSession": ("OSTF-Distributed-Session-0.7", "0.7", None),
    "generation": ("OSTF-Generative-Music", "1.1.0", "generationResource"),
    "expression": ("OSTF-Musical-Expression", "1.0.0", "expressionResource"),
    "dsp": ("OSTF-Portable-DSP", "1.0.0", "dspResource"),
    "reproducibility": ("OSTF-Reproducibility", "1.0.0", "reproducibilityResource"),
}
_SUPPLEMENTS = {
    "OSTF-Generation-Exchange": ("protocol", "protocolVersion", ("1.0.0", "1.1.0")),
    "OSTF-Efficient-Exchange": ("protocol", "protocolVersion", ("1.0.0",)),
    "OSTF-Implementation-Profile": ("profile", "profileVersion", ("1.0.0",)),
    "OSTF-Lite": ("format", "version", ("1.0.0",)),
}
_ACTIVE_FAMILIES = {family for family, _, _ in _ACTIVE.values()}
_RESERVED_SUPPLEMENT_FAMILIES = _ACTIVE_FAMILIES | {
    "OSTF", "OSTFP", _DRAFT_AUTHORED_DSP_EXAMPLE, "OSTF-Prepared-Distributed-Session",
    CANDIDATE_PACKAGE_EVIDENCE_FAMILY, "OSTF-Draft-Distributed-Session", PACKAGE_EVIDENCE_FAMILY,
}
_RESOURCE_KINDS = {
    "coreResource": {"audio", "midi", "text", "other"},
    "productionAsset": {"pluginState", "renderedAudio", "other", "audioSource"},
    "generationResource": {"snapshot-project", "engine-state", "parameters", "evidence", "other"},
    "expressionResource": {"vocabulary", "calibration", "mapping", "evidence", "other"},
    "dspResource": {"coefficients", "state", "evidence", "other"},
    "reproducibilityResource": {"source", "reference", "output", "recipe", "state", "environment", "evidence", "document", "other"},
}
_PURPOSES = {"audioSource", "pluginState", "midi", "preset", "scoreAttachment", "other"}


class _ExternalAssetError(SdkError):
    def __init__(self, code: str, message: str, asset_id: str, pointer: str) -> None:
        super().__init__(code, message, pointer=pointer)
        self.asset_id = asset_id


class _ManifestBindingError(SdkError):
    def __init__(self, resource_id: str, index: int, cause: str) -> None:
        super().__init__("SDK.INVALID_MANIFEST", cause, pointer=f"/bindings/{index}")
        self.resource_id = resource_id


class _MemberDeclarationError(SdkError):
    def __init__(self, path: str, pointer: str, target_id: str | None, *, duplicate: bool):
        cause = "is declared more than once" if duplicate else "is absent from the ZIP"
        super().__init__("SDK.INVALID_MANIFEST", f"Declared member {json.dumps(path, ensure_ascii=False)} {cause}.",
                         pointer=pointer)
        self.target_id = target_id


class _MemberIdentityError(SdkError):
    def __init__(self, cause: str, manifest_pointer: str, target_id: str | None) -> None:
        super().__init__("SDK.INVALID_MANIFEST", cause)
        self.manifest_pointer = manifest_pointer
        self.target_id = target_id


class _CompanionProfileError(SdkError):
    def __init__(self, message: str, member_path: str, pointer: str, document_id: str,
                 *, code: str = "SDK.INVALID_MANIFEST") -> None:
        super().__init__(code, message, pointer=pointer)
        self.member_path = member_path
        self.document_id = document_id


@dataclass(frozen=True, slots=True)
class UnboundOstfpResource:
    document_path: str
    resource_kind: str
    resource_id: str


_ABSENT = object()

OstfpResourceMetadataIssue = Literal["coefficient-byte-length", "sample-rate", "audio-channels", "source-frame-range", "sample-loop-range"]


@dataclass(frozen=True, slots=True)
class OstfpResourceUseInspection:
    dsp_graph_id: str | None
    metadata_issues: tuple[OstfpResourceMetadataIssue, ...]
    document_path: str
    source_pointer: str
    target_document_path: str | None
    resource_kind: str
    resource_id: str
    status: Literal["bound", "unbound", "undeclared", "wrong-kind", "missing-production", "missing-production-pin"]


_SidechainStatus = Literal[
    "unknown-port", "duplicate-target", "invalid-target", "missing-source",
    "invalid-source", "width-mismatch", "disabled", "mapped",
]


@dataclass(frozen=True, slots=True)
class OstfpSidechainInspection:
    id: str
    source_channel_id: str
    target_port_id: str
    enabled: bool
    status: _SidechainStatus


@dataclass(frozen=True, slots=True)
class OstfpPortableRoutingInspection:
    channel_id: str | None
    slot_status: Literal["missing-slot", "ambiguous-slot", "slot-width-mismatch", "mapped"]
    sidechains: tuple[OstfpSidechainInspection, ...]
    missing_required_sidechain_port_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class OstfpPortableDeviceInspection:
    routing: OstfpPortableRoutingInspection | None
    device_id: str
    enabled: bool
    bypass: bool
    graph_id: str | None
    status: Literal["disabled", "missing-graph", "role-mismatch", "missing-production-pin", "invalid-connections", "instantaneous-cycle", "mapped"]
    output_node_ids: tuple[str, ...]
    resource_uses: tuple[OstfpResourceUseInspection, ...]


@dataclass(frozen=True, slots=True)
class OstfpProductionRoute:
    kind: Literal["output", "send", "sidechain"]
    source_channel_id: str
    target_channel_id: str
    enabled: bool
    id: str | None = None


@dataclass(frozen=True, slots=True)
class OstfpProductionRoutingIssue:
    path: str
    code: str


@dataclass(frozen=True, slots=True)
class OstfpProductionRoutingInspection:
    edges: tuple[OstfpProductionRoute, ...]
    issues: tuple[OstfpProductionRoutingIssue, ...]
    cycle_status: Literal["detected", "indeterminate", "not-detected"]


_AudioRegionSelection = Literal["ordinary", "muted", "selected-comp", "inactive-comp", "candidate", "conflict"]
_AudioRegionStatus = Literal[
    "not-required", "selection-conflict", "invalid-channel", "undeclared",
    "wrong-kind", "source-frame-range", "bound", "unbound",
]


@dataclass(frozen=True, slots=True)
class OstfpPlaybackRegionInspection:
    id: str
    channel_id: str
    source_asset_id: str
    selection: _AudioRegionSelection
    status: _AudioRegionStatus


_AudioCropDiagnosticCode = Literal[
    "crop-phase-differs", "crop-gain-differs", "crop-fade-differs", "crop-fade-unrepresentable",
]


_AudioMemberCode = Literal[
    "invalid-region-fade", "region-fade-total", "invalid-region-source-asset",
    "invalid-asset-frame-count", "invalid-region-frame-window", "region-frame-window-outside-asset",
]


_AudioTransitionCode = Literal[
    "invalid-transition-window", "invalid-transition-junction", "transition-outside-candidates",
    "transition-output-mode", "overlapping-transition-windows", "undeclared-output-overlap",
    "transition-fade-mismatch", "unmatched-transition-window", "transition-output-coverage", "rendered-output-reuses-source-asset", "audio-comp-prerequisite",
]


@dataclass(frozen=True, slots=True)
class OstfpAudioSelectionDiagnostic:
    code: Literal[
        "missing-region", "conflicting-region", "invalid-take-group-channel", "missing-active-comp",
        "managed-region-automation",
        "duplicate-visit-override", "unresolved-finite-visit", "invalid-visit-source",
        "visit-override-outside-group", "unresolved-visit-comp",
    ] | TakeSelectionDiagnosticCode | TakeGroupReferenceCode | TakeIntervalCode | _AudioTransitionCode | _AudioMemberCode | _AudioCropDiagnosticCode
    document_path: str
    pointer: str
    subject_id: str
    crop_check: "OstfpAudioCropCheck | None" = None


@dataclass(frozen=True, slots=True)
class OstfpPlaybackInspection:
    regions: tuple[OstfpPlaybackRegionInspection, ...]
    selection_issues: tuple[str, ...]
    selection_diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...] = ()


_StoredAssetStatus = Literal["bound", "unbound", "undeclared", "wrong-kind"]


@dataclass(frozen=True, slots=True)
class OstfpNativeStateInspection:
    device_id: str
    asset_id: str
    required_by_saved_selection: bool
    status: _StoredAssetStatus | Literal["missing-plugin"]


@dataclass(frozen=True, slots=True)
class OstfpRenderAlternativeInspection:
    id: str
    device_id: str
    graph_id: str
    asset_id: str
    asset_status: _StoredAssetStatus
    region_ids: tuple[str, ...]
    saved_region_ids: tuple[str, ...]
    issues: tuple[str, ...]
    relationship: Literal["unassessed", "approximation"] | None = None
    basis: Literal["author-declaration", "authored-fixture"] | None = None


@dataclass(frozen=True, slots=True)
class OstfpStoredRenderersInspection:
    native_states: tuple[OstfpNativeStateInspection, ...]
    alternatives: tuple[OstfpRenderAlternativeInspection, ...]


@dataclass(frozen=True, slots=True)
class OstfpAudioVisitGroup:
    group_id: str
    comp_id: str | None
    source: Literal["saved", "visit"]


@dataclass(frozen=True, slots=True)
class OstfpAudioVisitSegment:
    source_start_tick: int
    source_end_tick: int
    visit_start_tick: int
    visit_end_tick: int
    entry: Literal["visit-entry", "continuous", "hard-cut"]


@dataclass(frozen=True, slots=True)
class OstfpFrameFraction:
    numerator: str
    denominator: str


def _parse_frame_fraction_part(value: str) -> int | None:
    if (not isinstance(value, str) or not 1 <= len(value) <= 1234 or not value.isascii()
            or not value.isdecimal() or (len(value) > 1 and value[0] == "0")):
        return None
    part = int(value)
    return part if part.bit_length() <= 4096 else None


def _parse_region_source_tick(tick: object) -> int | Fraction:
    if type(tick) is int and 0 <= tick <= MAX_SAFE_INTEGER:
        return tick
    if (isinstance(tick, (list, tuple)) and len(tick) == 2 and all(type(part) is int for part in tick)
            and 0 <= tick[0] <= MAX_SAFE_INTEGER and 1 <= tick[1] <= MAX_SAFE_INTEGER):
        return Fraction(*tick)
    if isinstance(tick, OstfpFrameFraction):
        numerator = _parse_frame_fraction_part(tick.numerator)
        denominator = _parse_frame_fraction_part(tick.denominator)
        if numerator is not None and denominator:
            return Fraction(numerator, denominator)
    raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative Source Tick, a rational pair or an exact fraction.")


@dataclass(frozen=True, slots=True)
class OstfpNativePhase:
    source_start_frame: int
    source_frame_count: int
    status: Literal["integrated", "missing-sample-rate", "invalid-tempo-map", "missing-tempo", "precision-limit"]
    start: OstfpFrameFraction | None = None
    end: OstfpFrameFraction | None = None
    exhaustion: Literal["exhausted-at-entry", "reaches-window-end", "within-window"] | None = None
    mode: Literal["native"] = field(default="native", init=False)


@dataclass(frozen=True, slots=True)
class OstfpFitPhase:
    denominator: str
    start_numerator: str
    end_numerator: str
    mode: Literal["fit"] = field(default="fit", init=False)


@dataclass(frozen=True, slots=True)
class OstfpAudioVisitSlice:
    region_id: str
    asset_id: str
    segment_index: int
    start_tick: int
    end_tick: int
    visit_start_tick: int
    visit_end_tick: int
    region_start_offset_ticks: int
    region_end_offset_ticks: int
    region_duration_ticks: int
    phase: OstfpNativePhase | OstfpFitPhase


@dataclass(frozen=True, slots=True)
class OstfpAudioCropCheck:
    group_id: str
    comp_id: str
    output_region_id: str
    candidate_region_id: str | None
    status: Literal["exact", "differs", "unresolved"]
    gain_status: Literal["exact", "differs", "unresolved"] = "unresolved"
    ideal_frame_range: tuple[OstfpFrameFraction, OstfpFrameFraction] | None = None
    fade_status: Literal["exact", "differs", "unrepresentable", "unresolved"] = "unresolved"


@dataclass(frozen=True, slots=True)
class OstfpAudioVisitInspection:
    groups: tuple[OstfpAudioVisitGroup, ...]
    segments: tuple[OstfpAudioVisitSegment, ...]
    slices: tuple[OstfpAudioVisitSlice, ...]
    crop_checks: tuple[OstfpAudioCropCheck, ...] = ()


_LiveAudioSource = Literal["saved", "manual", "cycle", "random", "weighted", "fallback"]
_LiveAudioFallback = Literal["unknown-manual-comp", "missing-launch-index", "missing-unit-draw"]


@dataclass(frozen=True, slots=True)
class OstfpLiveAudioInspection:
    group_id: str
    comp_id: str | None
    source: _LiveAudioSource
    fallback_reason: _LiveAudioFallback | None
    region_ids: tuple[str, ...]


_AutomationSource = Literal["static", "point", "linear", "held", "unresolved-baseline", "outside-region"]


@dataclass(frozen=True, slots=True)
class OstfpAutomationValue:
    lane_id: str
    target_kind: str
    target_id: str
    parameter: str
    source: _AutomationSource
    value: float | bool | None


@dataclass(frozen=True, slots=True)
class OstfpPlaybackAtRegion:
    id: str
    channel_id: str
    asset_id: str
    selection: _AudioRegionSelection
    region_muted: bool
    channel_muted: bool | None
    status: _AudioRegionStatus


@dataclass(frozen=True, slots=True)
class OstfpPlaybackDeviceState:
    device_id: str
    enabled: bool
    bypass: bool


@dataclass(frozen=True, slots=True)
class OstfpPlaybackNativeState:
    device_id: str
    asset_id: str
    status: _StoredAssetStatus | Literal["missing-plugin"]


_PlaybackRouteGate = Literal["passes", "disabled", "muted", "unresolved"]


@dataclass(frozen=True, slots=True)
class OstfpPlaybackRouteAt:
    kind: Literal["output", "send", "sidechain"]
    source_channel_id: str
    target_channel_id: str
    enabled: bool
    id: str | None
    gate: _PlaybackRouteGate
    tap_point: Literal["preFader", "postFader"] | None


@dataclass(frozen=True, slots=True)
class OstfpSoloInspection:
    active: bool
    selected_source_channel_ids: tuple[str, ...]
    source_channel_ids_with_master_path: tuple[str, ...]
    eligible_sidechain_ids: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class OstfpPlaybackRoutingAt:
    edges: tuple[OstfpPlaybackRouteAt, ...]
    master_path_channel_ids: tuple[str, ...] | None
    solo: OstfpSoloInspection | None


@dataclass(frozen=True, slots=True)
class OstfpPlaybackAtInspection:
    routing: OstfpPlaybackRoutingAt
    source_tick: int
    regions: tuple[OstfpPlaybackAtRegion, ...]
    device_states: tuple[OstfpPlaybackDeviceState, ...]
    portable_devices: tuple[OstfpPortableDeviceInspection, ...]
    native_state_requirements: tuple[OstfpPlaybackNativeState, ...]


_VisitRealization = Literal["fixed", "open", "silent", "unspecified"]
_VisitTrackStatus = Literal["track-disabled", "fixed-input", "requires-realization", "silent", "unspecified"]


@dataclass(frozen=True, slots=True)
class OstfpVisitScoreTrackInspection:
    track_id: str
    channel_id: str | None
    enabled: bool
    realization: _VisitRealization
    realization_source: Literal["part", "plan-default"]
    status: _VisitTrackStatus
    solo_selected: bool | None
    master_path: bool | None
    playing_role: str | None = None
    playing_role_source: Literal["visit-part", "direction", "track"] | None = None


@dataclass(frozen=True, slots=True)
class OstfpFixedVisitGate:
    track_id: str
    clip_id: str
    note_id: str
    source_attack_tick: int
    source_release_tick: int
    onset: bool
    cut: bool
    conditional: bool


@dataclass(frozen=True, slots=True)
class OstfpFixedVisitMidiEvent:
    track_id: str
    clip_id: str
    event_id: str
    target_note_id: str | None
    status: Literal["untargeted", "target-not-active", "conditional-target", "target-active"]


@dataclass(frozen=True, slots=True)
class OstfpMidiEntryWarning:
    track_id: str
    clip_id: str
    event_id: str
    event_type: Literal["controlChange", "programChange", "pitchBend"]
    channel: int | None
    source_event_tick: int
    source_entry_tick: int
    bus_id: str | None = None
    bus_status: Literal["resolved", "undeclared", "missing", "ambiguous"] = "undeclared"
    effective_channel: int | None = None


@dataclass(frozen=True, slots=True)
class OstfpMidiEntryOrder:
    event: OstfpMidiEntryWarning
    controller: int | None
    order: int
    order_status: Literal["unique-key", "tied-key", "unresolved-route"]
    value: int | None = None


@dataclass(frozen=True, slots=True)
class OstfpMidiEntryState:
    bus_id: str
    channel: int
    event_type: Literal["controlChange", "programChange", "pitchBend"]
    controller: int | None
    source_entry_tick: int
    value: int | None
    status: Literal["explicit", "tied-key"]


@dataclass(frozen=True, slots=True)
class OstfpMidiEntryProgram:
    program: OstfpMidiEntryOrder
    bank_msb: int | None
    bank_lsb: int | None
    status: Literal["explicit", "missing-bank", "ambiguous-order"]


@dataclass(frozen=True, slots=True)
class OstfpFixedVisitEvents:
    gates: tuple[OstfpFixedVisitGate, ...]
    midi_events: tuple[OstfpFixedVisitMidiEvent, ...]
    unsupported_track_ids: tuple[str, ...]
    midi_entry_warnings: tuple[OstfpMidiEntryWarning, ...] = ()
    midi_entry_order: tuple[OstfpMidiEntryOrder, ...] = ()
    midi_entry_state: tuple[OstfpMidiEntryState, ...] = ()
    midi_entry_programs: tuple[OstfpMidiEntryProgram, ...] = ()
    clip_choice_dependency_diagnostics: tuple[CoreTakeGroupDiagnostic, ...] = ()


@dataclass(frozen=True, slots=True)
class OstfpVisitPlaybackInspection:
    fixed_events: OstfpFixedVisitEvents
    score_tracks: tuple[OstfpVisitScoreTrackInspection, ...]
    visit_tick: int
    segment_index: int
    visit: OstfpAudioVisitInspection
    playback: OstfpPlaybackAtInspection


@dataclass(frozen=True, slots=True)
class OstfpNativeSidechainPort:
    """A sidechain input observed on one loaded device by a host adapter."""

    device_id: str
    format: Literal["clap", "vst3", "au"]
    plugin_id: str
    port_id: str
    channels: int


OstfpNativeSidechainBindingStatus = Literal["device-mismatch", "port-mismatch", "width-mismatch", "disabled", "matched"]


@dataclass(frozen=True, slots=True)
class OstfpProductionSidechain:
    """Saved connection, destination and source controls in a resolved Production routing graph."""

    id: str
    source_channel_id: str
    source_channels: int
    source_gain_db: float
    source_muted: bool
    target_channel_id: str
    target_device_id: str
    target_port_id: str
    tap_point: Literal["preFader", "postFader"]
    follow_mute: bool
    gain_db: float
    enabled: bool
    source_pan: float | None = None


@dataclass(frozen=True, slots=True)
class OstfpProductionDeviceSlot:
    device_id: str
    role: str
    enabled: bool
    bypass: bool
    on_unavailable: Literal["reportAndPreserve", "preserveAndBypass", "preserveAndSilence"] | None
    plugin: Mapping[str, object] | None
    state: OstfpNativeStateInspection | None
    state_bytes: ByteSequence | None


def _missing_ostfp_reader_operation(*_args: object) -> NoReturn:
    raise SdkError("SDK.UNSUPPORTED_FORMAT", "This inspection does not provide the requested package reader operation.")


@dataclass(frozen=True, slots=True)
class OstfpInspection:
    stored_renderers: OstfpStoredRenderersInspection | None
    playback: OstfpPlaybackInspection | None
    production_routing: OstfpProductionRoutingInspection | None
    portable_device_dependencies: tuple[OstfpPortableDeviceInspection, ...]
    original: ByteSequence
    score: CoreInspection
    score_path: str
    member_paths: tuple[str, ...]
    opaque_document_paths: tuple[str, ...]
    required_opaque_document_paths: tuple[str, ...]
    unresolved_external_asset_ids: tuple[str, ...]
    unbound_resources: tuple[UnboundOstfpResource, ...]
    resource_uses: tuple[OstfpResourceUseInspection, ...]
    dsp_graph_ids: tuple[str, ...]
    _members: Mapping[str, ByteSequence] = field(repr=False)
    _bindings: Mapping[tuple[str, str, str], ByteSequence] = field(repr=False)
    _inspect_visit: Callable[[str, str, int], OstfpAudioVisitInspection] = field(repr=False, compare=False)
    _inspect_live: Callable[[str, object, object, object], OstfpLiveAudioInspection] = field(repr=False, compare=False)
    _inspect_automation: Callable[[int], tuple[OstfpAutomationValue, ...]] = field(repr=False, compare=False)
    _inspect_playback_at: Callable[[int], OstfpPlaybackAtInspection] = field(repr=False, compare=False)
    _inspect_visit_playback: Callable[[str, str, int, int], OstfpVisitPlaybackInspection] = field(repr=False, compare=False)
    _inspect_audio_visit_overrides: Callable[[int, bool], tuple[OstfpAudioSelectionDiagnostic, ...]] = field(repr=False, compare=False)
    _validate_visit_audio_model: Callable[[str, str, int, int], tuple[int, int]] = field(repr=False, compare=False)
    _inspect_production_device_chain: Callable[[str], tuple[OstfpProductionDeviceSlot, ...]] = field(repr=False, compare=False)
    _inspect_production_sidechain: Callable[[str], OstfpProductionSidechain] = field(
        default=_missing_ostfp_reader_operation, repr=False, compare=False, kw_only=True)
    _inspect_production_sidechains: Callable[[str], tuple[OstfpProductionSidechain, ...]] = field(
        default=_missing_ostfp_reader_operation, repr=False, compare=False, kw_only=True)
    _inspect_native_sidechain_binding: Callable[[str, OstfpNativeSidechainPort], OstfpNativeSidechainBindingStatus] = field(
        default=_missing_ostfp_reader_operation, repr=False, compare=False, kw_only=True)
    _inspect_fit_audio_region_frame: Callable[[str, int, int], "OstfpFitAudioRegionFrame"] = field(
        default=_missing_ostfp_reader_operation, repr=False, compare=False, kw_only=True)
    _inspect_plan_source_ticks: Callable[[str, Sequence[int], int, int], tuple["OstfpPlanSourceTick", ...]] = field(
        default=_missing_ostfp_reader_operation, repr=False, compare=False, kw_only=True)
    _inspect_fit_audio_region_frames: Callable[[str, Sequence[int | tuple[int, int] | OstfpFrameFraction], int], tuple[OstfpFrameFraction, ...]] = field(
        default=_missing_ostfp_reader_operation, repr=False, compare=False, kw_only=True)
    _inspect_native_audio_region_frames: Callable[[str, Sequence[int | tuple[int, int] | OstfpFrameFraction], int], tuple[OstfpFrameFraction | None, ...]] = field(
        default=_missing_ostfp_reader_operation, repr=False, compare=False, kw_only=True)
    _inspect_native_audio_region_placements: Callable[[Sequence[str], int], tuple["OstfpNativeAudioRegionPlacement", ...]] = field(
        default=_missing_ostfp_reader_operation, repr=False, compare=False, kw_only=True)
    scope: str = field(default="manifest-member-bindings", init=False)
    history: NativeHistoryValidation | None = None

    _prepared_anchor: tuple[str, str, int] | None = field(default=None, repr=False)
    _resolve_external_asset: Callable[[str], ByteSequence] = field(
        default=_missing_ostfp_reader_operation, repr=False, compare=False, kw_only=True)

    def resolve_external_asset(self, asset_id: str) -> ByteSequence:
        """Return the verified host-supplied snapshot of a Manifest external asset."""
        return self._resolve_external_asset(asset_id)

    def inspect_prepared_session_route(self) -> dict[str, object] | None:
        """Return the verified snapshot anchor and finite Score route, if present."""
        if self._prepared_anchor is None:
            return None
        plan_id, visit_id, anchor_index = self._prepared_anchor
        return {"planId": plan_id, "visitId": visit_id, "anchorIndex": anchor_index,
                "route": self.inspect_performance_plan_route(plan_id)}

    def inspect_performance_plan_route(self, plan_id: str) -> dict[str, object]:
        """Inspect the finite route of the verified Score member."""
        from ._native_session import _inspect_bound_score_performance_plan_route

        return _inspect_bound_score_performance_plan_route(self.score.original, plan_id)

    def inspect_production_device_chain(self, channel_id: str) -> tuple[OstfpProductionDeviceSlot, ...]:
        """Read saved slots and opaque local state in channel order."""
        return self._inspect_production_device_chain(channel_id)

    def inspect_production_sidechain(self, connection_id: str) -> OstfpProductionSidechain:
        """Read the saved source, destination and controls for one sidechain connection."""
        return self._inspect_production_sidechain(connection_id)

    def inspect_fit_audio_region_frame(self, region_id: str, source_tick: int, max_checks: int) -> "OstfpFitAudioRegionFrame":
        """Read a bound fit Region's exact source frame at an in-range Source Tick."""
        return self._inspect_fit_audio_region_frame(region_id, source_tick, max_checks)

    def inspect_plan_source_ticks(
        self, plan_id: str, output_frames: Sequence[int], sample_rate_hz: int, max_checks: int,
    ) -> tuple["OstfpPlanSourceTick", ...]:
        """Map output frames from the start of an ordered finite Plan to exact original Source Ticks."""
        return self._inspect_plan_source_ticks(plan_id, output_frames, sample_rate_hz, max_checks)

    def inspect_fit_audio_region_frames(
        self, region_id: str, source_ticks: Sequence[int | tuple[int, int] | OstfpFrameFraction], max_checks: int,
    ) -> tuple[OstfpFrameFraction, ...]:
        """Map ordered integer or rational Source Ticks with one bound Region lookup."""
        return self._inspect_fit_audio_region_frames(region_id, source_ticks, max_checks)

    def inspect_native_audio_region_frames(
        self, region_id: str, source_ticks: Sequence[int | tuple[int, int] | OstfpFrameFraction], max_checks: int,
    ) -> tuple[OstfpFrameFraction | None, ...]:
        """Map Source Ticks to the native crop, with None for positions without a source frame."""
        return self._inspect_native_audio_region_frames(region_id, source_ticks, max_checks)

    def inspect_native_audio_region_placement(self, region_id: str, max_checks: int) -> "OstfpNativeAudioRegionPlacement":
        """Read exact Source Tick placement and the bound native audio crop."""
        return self._inspect_native_audio_region_placements((region_id,), max_checks)[0]

    def inspect_native_audio_region_placements(
        self, region_ids: Sequence[str], max_checks: int,
    ) -> tuple["OstfpNativeAudioRegionPlacement", ...]:
        """Read several saved native placements with one shared check budget."""
        return self._inspect_native_audio_region_placements(region_ids, max_checks)

    def inspect_production_sidechains(self, device_id: str) -> tuple[OstfpProductionSidechain, ...]:
        """Read saved sidechains targeting a device in Production order."""
        return self._inspect_production_sidechains(device_id)

    def inspect_native_sidechain_binding(
        self, connection_id: str, port: OstfpNativeSidechainPort,
    ) -> OstfpNativeSidechainBindingStatus:
        """Compare one saved connection with an adapter's live sidechain port observation."""
        return self._inspect_native_sidechain_binding(connection_id, port)

    def inspect_audio_visit_override_diagnostics(
        self, max_checks: int, include_saved_selection: bool = False,
    ) -> tuple[OstfpAudioSelectionDiagnostic, ...]:
        return self._inspect_audio_visit_overrides(max_checks, include_saved_selection)

    def validate_visit_audio_model(
        self, plan_id: str, visit_id: str, max_checks: int, max_intervals: int,
    ) -> tuple[int, int]:
        """Return the checked interval count and exclusive Visit end Tick."""
        return self._validate_visit_audio_model(plan_id, visit_id, max_checks, max_intervals)

    def inspect_visit_playback(
        self, plan_id: str, visit_id: str, visit_tick: int, max_checks: int,
    ) -> OstfpVisitPlaybackInspection:
        """Combine a finite Visit decision with Production state at one Visit-relative Tick."""
        return self._inspect_visit_playback(plan_id, visit_id, visit_tick, max_checks)

    def inspect_playback_at(self, source_tick: int) -> OstfpPlaybackAtInspection:
        """Report bounded playback prerequisites at one original source Tick."""
        return self._inspect_playback_at(source_tick)

    def inspect_production_automation(self, source_tick: int) -> tuple[OstfpAutomationValue, ...]:
        """Evaluate the authored automation lanes at one original source Tick."""
        return self._inspect_automation(source_tick)

    def inspect_live_audio_comp(
        self, group_id: str, *, manual_comp_id: object = _ABSENT,
        launch_index: object = _ABSENT, unit_draw: object = _ABSENT,
    ) -> OstfpLiveAudioInspection:
        """Inspect a free launch without updating transport or saved selection."""
        return self._inspect_live(group_id, manual_comp_id, launch_index, unit_draw)

    def inspect_audio_visit(self, plan_id: str, visit_id: str, max_checks: int) -> OstfpAudioVisitInspection:
        """Inspect finite-Visit source slices without mutating saved selection."""
        return self._inspect_visit(plan_id, visit_id, max_checks)

    def read_member(self, path: str) -> ByteSequence:
        try:
            return self._members[path]
        except KeyError as exc:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Member path was not supplied.") from exc

    def resolve_resource(self, document_path: str, resource_kind: str, resource_id: str) -> ByteSequence:
        try:
            return self._bindings[document_path, resource_kind, resource_id]
        except KeyError as exc:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "No explicit package binding for that resource.") from exc


def _invalid(message: str, pointer: str | None = None) -> SdkError:
    return SdkError("SDK.INVALID_MANIFEST", message, pointer=pointer)


def _record(value: object) -> dict[str, object]:
    if not isinstance(value, dict):
        raise _invalid("Expected a manifest or document object.")
    return value


def _records(value: object) -> list[dict[str, object]]:
    if not isinstance(value, list):
        raise _invalid("Expected an array of objects.")
    return [_record(item) for item in value]


def _string(value: object) -> str:
    if not isinstance(value, str) or not value:
        raise _invalid("Expected a nonempty string.")
    return value


def _identifier(value: object) -> str:
    identifier = _string(value)
    if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", identifier) is None:
        raise _invalid("Invalid manifest identifier.")
    return identifier


def _closed(value: object, context: str, required: str, optional: str = "") -> dict[str, object]:
    result = _record(value)
    keys = set(required.split())
    allowed = keys | set(optional.split())
    if keys - result.keys() or result.keys() - allowed:
        raise _invalid(context + " has missing or undeclared fields.")
    return result


def _validate_draft_companion_shape(
    role: str, document: dict[str, object], score: dict[str, object], *, draft_track_freezes: bool = False,
) -> None:
    if role == "productionSession":
        _closed(document, "Draft Production", "profile profileVersion score channels",
                "devices assets automation notes hostExtensions audioRegions sidechainConnections audioTakeGroups audioModel"
                + (" trackFreezes" if draft_track_freezes else ""))
        for extension in _records(document.get("hostExtensions", [])):
            _closed(extension, "Production host extension", "namespace data", "version")
            if re.fullmatch(r"[A-Za-z0-9]+(?:\.[A-Za-z0-9-]+)+", _string(extension["namespace"])) is None:
                raise _invalid("Invalid Production host extension namespace.")
            if "version" in extension:
                _string(extension["version"])
            _record(extension["data"])
        if not isinstance(document["channels"], list):
            raise _invalid("Expected an array of objects.", "/channels")
        channels = document["channels"]
        for index, channel in enumerate(channels):
            if not isinstance(channel, dict):
                raise _invalid("Expected a channel object.", f"/channels/{index}")
        if not channels:
            raise _invalid("Draft Production requires at least one channel.", "/channels")
        tracks: dict[str, int] = {}
        for track in _records(score["tracks"]):
            identifier = _string(track.get("id"))
            tracks[identifier] = tracks.get(identifier, 0) + 1

        def gain(value):
            return type(value) is float and -120 <= value <= 24

        def valid_id(value):
            return isinstance(value, str) and re.fullmatch(r"\S+", value) is not None

        for channel in channels:
            _closed(channel, "Draft Production channel", "id kind audioChannels gainDb pan mute solo soloSafe deviceIds",
                    "name trackId outputChannelId sends")
            devices = channel["deviceIds"]
            if (not valid_id(channel["id"]) or channel["kind"] not in ("track", "audioTrack", "bus", "master")
                    or type(channel["audioChannels"]) is not float or channel["audioChannels"] not in (1, 2)
                    or not gain(channel["gainDb"]) or type(channel["pan"]) is not float or not -1 <= channel["pan"] <= 1
                    or any(type(channel[field]) is not bool for field in ("mute", "solo", "soloSafe"))
                    or not isinstance(devices, list) or not all(valid_id(device) for device in devices)
                    or len(set(devices)) != len(devices) or ("outputChannelId" in channel and not valid_id(channel["outputChannelId"]))):
                raise _invalid("Invalid draft Production channel fields.")
            if "name" in channel:
                _string(channel["name"])
            if (channel["kind"] == "track" and tracks.get(_string(channel.get("trackId"))) != 1
                    or channel["kind"] != "track" and "trackId" in channel):
                raise _invalid("Draft Production channel has an invalid Core Track binding.")
            for send in _records(channel.get("sends", [])):
                _closed(send, "Draft Production send", "id targetChannelId gainDb preFader enabled")
                if (not valid_id(send["id"]) or not valid_id(send["targetChannelId"]) or not gain(send["gainDb"])
                        or type(send["preFader"]) is not bool or type(send["enabled"]) is not bool):
                    raise _invalid("Invalid draft Production send fields.")
    elif role == "expression":
        _closed(document, "Draft Expression", "profile profileVersion id score resources vocabularies lanes",
                "productionSha256 interpretations reports extensions")
        _string(document["id"])
        _records(document["lanes"])
    else:
        _closed(document, "Draft Portable DSP", "profile profileVersion id score resources graphs",
                "productionSha256 renderAlternatives extensions")
        _string(document["id"])
    pin = _closed(document["score"], "Draft Score pin", "formatVersion sha256", "documentId revisionId sourceUri")
    if "sourceUri" in pin:
        _string(pin["sourceUri"])


def _digest(value: object) -> str:
    digest = _string(value)
    if re.fullmatch(r"[0-9a-f]{64}", digest) is None:
        raise _invalid("Invalid Manifest SHA-256.")
    return digest


def _inspect_declared_resource_registry(
    data: ByteSequence, descriptor: dict[str, object], score: bool,
) -> tuple[str, dict[str, dict[str, object]]]:
    doc = _record(parse_json(data.copy_bytes()))
    if score:
        if (descriptor.get("format") != "OSTF" or descriptor.get("version") != "5.4.0"
                or doc.get("format") != descriptor["format"] or doc.get("version") != descriptor["version"]):
            raise _invalid("Unsupported Score resource registry.")
        return "coreResource", _index_resources("coreResource", doc.get("resources"))
    role = descriptor.get("role")
    native = _ACTIVE.get(role) if isinstance(role, str) else None
    if native is None:
        raise _invalid("Unsupported companion resource registry.")
    family, version, kind = native
    if (kind is None or descriptor.get("family") != family or descriptor.get("version") != version
            or doc.get("profile") != family or doc.get("profileVersion") != version):
        raise _invalid("Unsupported companion resource registry.")
    values = doc.get("assets", []) if kind == "productionAsset" else doc.get("resources")
    return kind, _index_resources(kind, values)


def _matches_asset_declaration(resource: dict, asset: dict, byte_length: int | float) -> bool:
    return (("sha256" not in resource or resource["sha256"] == asset.get("sha256"))
            and ("byteLength" not in resource or (type(resource["byteLength"]) is float
                                                  and resource["byteLength"] == byte_length))
            and ("mediaType" not in resource or resource["mediaType"] == asset.get("mediaType"))
            and ("purpose" not in resource or resource["purpose"] == asset.get("purpose")))


def _index_resources(kind: str, values: object, defer_reproducibility_graph: bool = False) -> dict[str, dict[str, object]]:
    index = {}
    allowed = _RESOURCE_KINDS[kind]
    for resource in _records(values):
        identifier = _string(resource.get("id"))
        purpose = resource.get("purpose" if kind == "productionAsset" else "kind")
        if identifier in index or _string(purpose) not in allowed:
            raise _invalid("Duplicate resource ID or invalid resource kind.")
        _string(resource.get("uri"))
        if kind != "coreResource" or "sha256" in resource:
            _digest(resource.get("sha256"))
        companion = kind not in ("coreResource", "productionAsset")
        if companion or "mediaType" in resource:
            _string(resource.get("mediaType"))
        length = resource.get("byteLength")
        if (companion or "byteLength" in resource) and (
            type(length) is not float or not length.is_integer() or not 0 <= length <= MAX_SAFE_INTEGER
        ):
            raise _invalid("Invalid declared resource byte length.")
        index[identifier] = resource
    if kind == "generationResource" and not index:
        raise _invalid("Generation requires a resource declaration.")
    if kind == "reproducibilityResource" and not defer_reproducibility_graph:
        _inspect_resource_dependencies(index)
    return index


def _inspect_resource_dependencies(index: dict[str, dict[str, object]], code: str = "SDK.INVALID_MANIFEST",
                                   subject: str = "resource", report_cycle: Callable[[SdkError], bool] | None = None,
                                   cycle_pointer: Callable[[str], str] | None = None) -> None:
    dependants: dict[str, list[str]] = {}
    remaining: dict[str, int] = {}
    ready: list[str] = []
    for identifier, resource in index.items():
        declarations = resource.get("dependencies", [])
        if not isinstance(declarations, list):
            raise SdkError(code, "Resource dependencies must be an array.")
        targets: set[str] = set()
        for value in declarations:
            if not isinstance(value, str) or value not in index or value in targets:
                raise SdkError(code, "Missing or duplicate Reproducibility resource dependency.")
            target = value
            targets.add(target)
            dependants.setdefault(target, []).append(identifier)
        remaining[identifier] = len(targets)
        if not targets:
            ready.append(identifier)
    resolved = 0
    while ready:
        identifier = ready.pop()
        resolved += 1
        for consumer in dependants.get(identifier, []):
            remaining[consumer] -= 1
            if remaining[consumer] == 0:
                ready.append(consumer)
    if resolved == len(index):
        return
    # Compute strongly connected components of the unresolved subgraph without recursion.
    visited = set()
    finished = []
    for root, count in remaining.items():
        if not count or root in visited:
            continue
        visited.add(root)
        stack = [(root, iter(index[root]["dependencies"]))]
        while stack:
            identifier, targets = stack[-1]
            target = next(targets, None)
            if target is None:
                finished.append(stack.pop()[0])
                continue
            if remaining[target] and target not in visited:
                visited.add(target)
                stack.append((target, iter(index[target]["dependencies"])))
    visited.clear()
    for root in reversed(finished):
        if root in visited:
            continue
        component, pending = [], [root]
        visited.add(root)
        while pending:
            identifier = pending.pop()
            component.append(identifier)
            for consumer in dependants.get(identifier, ()):
                if remaining[consumer] and consumer not in visited:
                    visited.add(consumer)
                    pending.append(consumer)
        if len(component) == 1 and root not in index[root]["dependencies"]:
            continue
        witness = ", ".join(json.dumps(key[:80], ensure_ascii=False) for key in component[:16])
        suffix = " (additional members omitted)" if len(component) > 16 else ""
        error = SdkError(code, f"Cyclic Reproducibility {subject} dependencies: {witness}{suffix}.",
                         pointer=cycle_pointer(root) if cycle_pointer is not None else None)
        if report_cycle is None:
            raise error
        if not report_cycle(error):
            return



@dataclass(frozen=True, slots=True)
class _Coefficients:
    count: object


@dataclass(frozen=True, slots=True)
class _AudioWindow:
    rate: object
    channels: object
    start: object
    count: object
    max_count: int
    loop: tuple[object, object, object] | None = None


def _resource_uses(
    role: str, doc: dict[str, object], graph_ids: dict[str, None],
) -> list[tuple[str, str, str, str, str | None, _Coefficients | _AudioWindow | None]]:
    uses = []

    def use(pointer: str, value: object, kind: str, expected: str,
            graph_id: str | None = None, metadata: _Coefficients | _AudioWindow | None = None) -> None:
        uses.append((pointer, _string(value), kind, expected, graph_id, metadata))

    if role == "expression":
        for i, vocabulary in enumerate(_records(doc.get("vocabularies"))):
            path = f"/vocabularies/{i}"
            if "resourceId" in vocabulary:
                use(path + "/resourceId", vocabulary["resourceId"], "expressionResource", "vocabulary")
            for j, dimension in enumerate(_records(vocabulary.get("dimensions"))):
                if "calibrationResourceId" in dimension:
                    use(f"{path}/dimensions/{j}/calibrationResourceId",
                        dimension["calibrationResourceId"], "expressionResource", "calibration")
        for i, report in enumerate(_records(doc.get("reports", []))):
            ids = report.get("evidenceResourceIds", [])
            if not isinstance(ids, list):
                raise _invalid("Expected an Expression report evidence ID array.")
            for j, identifier in enumerate(ids):
                use(f"/reports/{i}/evidenceResourceIds/{j}", identifier, "expressionResource", "evidence")
    else:
        for i, graph in enumerate(_records(doc.get("graphs"))):
            graph_id = _string(graph.get("id"))
            if graph_id in graph_ids:
                raise _invalid("Duplicate Portable DSP graph ID.")
            graph_ids[graph_id] = None
            for j, node in enumerate(_records(graph.get("nodes"))):
                path = f"/graphs/{i}/nodes/{j}"
                if node.get("kind") == "samplePlayer":
                    use(path + "/assetId", node.get("assetId"), "productionAsset", "audioSource", graph_id,
                        _AudioWindow(graph.get("sampleRateHz"), node.get("channels"),
                                     node.get("startFrame"), node.get("frameCount"), MAX_SAFE_INTEGER,
                                     (node.get("mode"), node.get("loopStartFrame", _ABSENT),
                                      node.get("loopEndFrame", _ABSENT))))
                if node.get("kind") == "fir":
                    kernel = _record(node.get("kernel"))
                    if kernel.get("kind") == "resource":
                        use(path + "/kernel/resourceId", kernel.get("resourceId"), "dspResource", "coefficients",
                            graph_id, _Coefficients(kernel.get("coefficientCount")))
                    if kernel.get("kind") == "audioAsset":
                        mapping = kernel.get("channelMapping")
                        channels = 1.0 if mapping == "mono-shared" else node.get("channels") if mapping == "parallel" else None
                        use(path + "/kernel/assetId", kernel.get("assetId"), "productionAsset", "audioSource", graph_id,
                            _AudioWindow(graph.get("sampleRateHz"), channels, kernel.get("startFrame"),
                                         kernel.get("frameCount"), 262144))
        for i, alternative in enumerate(_records(doc.get("renderAlternatives", []))):
            use(f"/renderAlternatives/{i}/audioAssetId", alternative.get("audioAssetId"), "productionAsset", "audioSource")
    return uses


def _integer_in(value: object, minimum: int, maximum: int) -> bool:
    return isinstance(value, float) and value.is_integer() and minimum <= value <= maximum


def _inspect_use_metadata(
    use: _Coefficients | _AudioWindow | None, target: dict[str, object],
) -> tuple[OstfpResourceMetadataIssue, ...]:
    if use is None:
        return ()
    if isinstance(use, _Coefficients):
        count = use.count
        if _integer_in(count, 1, 262144) and isinstance(count, float) and target.get("byteLength") == count * 8:
            return ()
        return ("coefficient-byte-length",)
    issues: list[OstfpResourceMetadataIssue] = []
    rate = target.get("sampleRateHz")
    if not _integer_in(use.rate, 1, 768000) or type(rate) is not float or rate != use.rate:
        issues.append("sample-rate")
    channels = target.get("audioChannels")
    if not _integer_in(use.channels, 1, 2) or type(channels) is not float or channels != use.channels:
        issues.append("audio-channels")
    frames = target.get("frameCount")
    start, count = use.start, use.count
    if (not _integer_in(start, 0, MAX_SAFE_INTEGER) or not _integer_in(count, 1, use.max_count)
            or not _integer_in(frames, 1, MAX_SAFE_INTEGER)
            or not isinstance(start, float) or not isinstance(count, float) or not isinstance(frames, float)
            or count > frames - start):
        issues.append("source-frame-range")
    if use.loop is not None:
        mode, loop_start, loop_end = use.loop
        if mode == "one-shot":
            valid = loop_start is _ABSENT and loop_end is _ABSENT
        else:
            valid = (mode == "gate-loop" and isinstance(start, float) and isinstance(count, float)
                     and isinstance(loop_start, float) and isinstance(loop_end, float)
                     and _integer_in(start, 0, MAX_SAFE_INTEGER) and _integer_in(count, 1, use.max_count)
                     and _integer_in(loop_start, 0, MAX_SAFE_INTEGER) and _integer_in(loop_end, 1, MAX_SAFE_INTEGER)
                     and start <= loop_start < loop_end and loop_end - start <= count)
        if not valid:
            issues.append("sample-loop-range")
    return tuple(issues)


@dataclass(frozen=True, slots=True)
class _DspNodePorts:
    output: int
    required: dict[str, int]
    optional: dict[str, int]
    delay: bool


_AUDIO_INPUT_NODES = {"gain", "matrix", "biquad", "delay", "compressor", "limiter", "fir", "saturator"}


def _audio_width(value: object) -> int | None:
    return int(value) if isinstance(value, float) and value in (1, 2) else None


def _dsp_node_ports(node: dict[str, object]) -> _DspNodePorts | None:
    kind = node.get("kind")
    required: dict[str, int] = {}
    optional: dict[str, int] = {}
    if kind in ("constant", "envelope", "controlMultiply", "oscillator"):
        output = 0
        if kind == "envelope":
            required["gate"] = 0
        if kind == "controlMultiply":
            required.update(a=0, b=0)
        if kind == "oscillator":
            signal = node.get("signalKind")
            if signal not in ("audio", "control"):
                return None
            output = 1 if signal == "audio" else 0
            optional["frequency"] = 0
        return _DspNodePorts(output, required, optional, False)

    width = _audio_width(node.get("channels"))
    if width is None or not isinstance(kind, str):
        return None
    if kind in _AUDIO_INPUT_NODES:
        input_width = _audio_width(node.get("inputChannels")) if kind == "matrix" else width
        if input_width is None:
            return None
        required["in"] = input_width
        if kind == "gain":
            optional["factor"] = 0
        if kind == "compressor":
            optional["detector"] = width
    elif kind == "mix":
        count = node.get("inputCount")
        if not isinstance(count, float) or not _integer_in(count, 1, 32):
            return None
        required.update((f"in{index}", width) for index in range(int(count)))
    elif kind == "multiply":
        required.update(a=width, b=width)
    elif kind == "samplePlayer":
        required["gate"] = 0
        optional["rate"] = 0
    else:
        return None
    if kind == "delay" and not _integer_in(node.get("delayFrames"), 1, 16777216):
        return None
    return _DspNodePorts(width, required, optional, kind == "delay")


_DspConnectionInspection = tuple[str, ...] | Literal["instantaneous-cycle"] | None


def _output_node_ids(graph: dict[str, object]) -> _DspConnectionInspection:
    output_width = _audio_width(graph.get("channels"))
    if output_width is None:
        return None
    inputs: dict[str, int] = {}
    singleton_bindings: set[str] = set()
    for port in _records(graph.get("inputs")):
        identifier = _string(port.get("id"))
        binding = _string(port.get("binding"))
        width = _audio_width(port.get("channels"))
        required = port.get("required")
        if identifier in inputs or width is None or type(required) is not bool:
            return None
        if binding != "sidechain":
            if binding in singleton_bindings:
                return None
            singleton_bindings.add(binding)
        if binding in ("main", "sidechain"):
            if binding == "main" and (width != output_width or (graph.get("role") == "effect" and not required)):
                return None
            inputs[identifier] = width
        else:
            if (binding not in ("noteGate", "noteFrequencyHz", "noteVelocity")
                    or graph.get("role") != "instrument" or width != 1 or not required):
                return None
            inputs[identifier] = 0
    if graph.get("role") == "effect" and "main" not in singleton_bindings:
        return None

    nodes: dict[str, _DspNodePorts] = {}
    for node in _records(graph.get("nodes")):
        identifier = _string(node.get("id"))
        ports = _dsp_node_ports(node)
        if identifier in nodes or ports is None:
            return None
        nodes[identifier] = ports
    predecessors: dict[str, list[str]] = {}
    outgoing: dict[str, list[str]] = {}
    indegrees = dict.fromkeys(nodes, 0)
    targets: dict[str, set[str]] = {}
    stack: list[str] = []
    output_count = 0

    for connection in _records(graph.get("connections")):
        source, target = _record(connection.get("from")), _record(connection.get("to"))
        source_kind = source.get("kind")
        source_id = _string(source.get("id"))
        if source_kind == "node" and source_id in nodes:
            width = nodes[source_id].output
        elif source_kind == "input" and source_id in inputs:
            width = inputs[source_id]
        else:
            return None
        if target.get("kind") == "output":
            output_count += 1
            if output_count != 1 or width != output_width:
                return None
            if source_kind == "node":
                stack.append(source_id)
            continue

        target_id = _string(target.get("id"))
        port = _string(target.get("port"))
        ports = nodes.get(target_id)
        connected = targets.setdefault(target_id, set())
        if (target.get("kind") != "node" or ports is None or port in connected
                or ports.required.get(port, ports.optional.get(port)) != width):
            return None
        connected.add(port)
        if source_kind == "node":
            predecessors.setdefault(target_id, []).append(source_id)
            if not ports.delay:
                outgoing.setdefault(source_id, []).append(target_id)
                indegrees[target_id] += 1

    if output_count != 1:
        return None
    for identifier, ports in nodes.items():
        if ports.required.keys() - targets.get(identifier, set()):
            return None

    # Only incoming edges to a valid explicit delay are cut from the instantaneous graph.
    ready = [identifier for identifier in nodes if indegrees[identifier] == 0]
    processed = 0
    while ready:
        identifier = ready.pop()
        processed += 1
        for target_id in outgoing.get(identifier, []):
            indegrees[target_id] -= 1
            if indegrees[target_id] == 0:
                ready.append(target_id)
    if processed != len(nodes):
        return "instantaneous-cycle"

    visited: set[str] = set()
    while stack:
        identifier = stack.pop()
        if identifier in visited:
            continue
        visited.add(identifier)
        stack.extend(predecessors.get(identifier, []))
    return tuple(identifier for identifier in nodes if identifier in visited)


def _inspect_device_routing(
    graph: dict[str, object], slots: list[dict[str, object]], channels: dict[str, dict[str, object]],
    connections: list[dict[str, object]],
) -> OstfpPortableRoutingInspection:
    owner = slots[0] if len(slots) == 1 else None
    owner_id = _string(owner.get("id")) if owner is not None else None
    width = _audio_width(owner.get("audioChannels")) if owner is not None else None
    slot_status: Literal["missing-slot", "ambiguous-slot", "slot-width-mismatch", "mapped"]
    if not slots:
        slot_status = "missing-slot"
    elif len(slots) > 1:
        slot_status = "ambiguous-slot"
    elif width is None or (graph.get("role") != "instrument" and width != graph.get("channels")):
        slot_status = "slot-width-mismatch"
    else:
        slot_status = "mapped"
    ports = {
        _string(port.get("id")): port for port in _records(graph.get("inputs"))
        if port.get("binding") == "sidechain"
    }
    counts: dict[str, int] = {}
    for connection in connections:
        target = _string(connection.get("targetPortId"))
        counts[target] = counts.get(target, 0) + 1
    bound: set[str] = set()
    sidechains: list[OstfpSidechainInspection] = []
    for connection in connections:
        identifier = _string(connection.get("id"))
        source_id = _string(connection.get("sourceChannelId"))
        port_id = _string(connection.get("targetPortId"))
        enabled = connection.get("enabled")
        if type(enabled) is not bool:
            raise _invalid("Invalid Production sidechain enabled flag.")
        source, port = channels.get(source_id), ports.get(port_id)
        status: _SidechainStatus
        if port is None:
            status = "unknown-port"
        elif counts[port_id] > 1:
            status = "duplicate-target"
        elif graph.get("role") != "effect" or owner_id is None:
            status = "invalid-target"
        elif source is None:
            status = "missing-source"
        elif source.get("kind") == "master" or source_id == owner_id:
            status = "invalid-source"
        elif _audio_width(source.get("audioChannels")) != _audio_width(port.get("channels")):
            status = "width-mismatch"
        else:
            status = "mapped" if enabled else "disabled"
        if status == "mapped":
            bound.add(port_id)
        sidechains.append(OstfpSidechainInspection(identifier, source_id, port_id, enabled, status))
    missing = tuple(identifier for identifier, port in ports.items() if port.get("required") is True and identifier not in bound)
    return OstfpPortableRoutingInspection(owner_id, slot_status, tuple(sidechains), missing)


@dataclass(frozen=True, slots=True)
class _ProductionRoutingIndex:
    channels: dict[str, dict[str, object]]
    devices: dict[str, dict[str, object]]
    slots: dict[str, list[dict[str, object]]]
    sidechains: dict[str, list[tuple[int, dict[str, object]]]]
    sidechains_by_id: dict[str, dict[str, object]]


def _index_production_routing(production: dict[str, object]) -> _ProductionRoutingIndex:
    channels: dict[str, dict[str, object]] = {}
    slots: dict[str, list[dict[str, object]]] = {}
    for channel in _records(production.get("channels")):
        identifier = _string(channel.get("id"))
        if identifier in channels:
            raise _invalid("Duplicate Production channel ID.")
        channels[identifier] = channel
        slot_ids = channel.get("deviceIds")
        if not isinstance(slot_ids, list):
            raise _invalid("Expected a Production channel deviceIds array.")
        for value in slot_ids:
            slots.setdefault(_string(value), []).append(channel)
    sidechains: dict[str, list[tuple[int, dict[str, object]]]] = {}
    sidechains_by_id: dict[str, dict[str, object]] = {}
    for index, connection in enumerate(_records(production.get("sidechainConnections", []))):
        identifier = _string(connection.get("id"))
        if identifier in sidechains_by_id:
            raise _invalid("Duplicate Production sidechain ID.")
        sidechains_by_id[identifier] = connection
        target = _string(connection.get("targetDeviceId"))
        sidechains.setdefault(target, []).append((index, connection))
    devices: dict[str, dict[str, object]] = {}
    for device in _records(production.get("devices", [])):
        identifier = _string(device.get("id"))
        if identifier in devices:
            raise _invalid("Duplicate Production device ID.")
        devices[identifier] = device
    return _ProductionRoutingIndex(channels, devices, slots, sidechains, sidechains_by_id)


def _inspect_production_routing(routing: _ProductionRoutingIndex) -> OstfpProductionRoutingInspection:
    channels, devices, slots, sidechains = routing.channels, routing.devices, routing.slots, routing.sidechains
    edges: list[OstfpProductionRoute] = []
    issues: list[OstfpProductionRoutingIssue] = []
    send_ids: set[str] = set()
    masters = 0

    def issue(path: str, code: str) -> None:
        issues.append(OstfpProductionRoutingIssue(path, code))

    for channel_index, (identifier, channel) in enumerate(channels.items()):
        path = f"/channels/{channel_index}"
        master = channel.get("kind") == "master"
        if master:
            masters += 1
        if "outputChannelId" not in channel:
            if not master:
                issue(path + "/outputChannelId", "missing-output")
        else:
            target_id = _string(channel["outputChannelId"])
            target = channels.get(target_id)
            if master:
                issue(path + "/outputChannelId", "master-has-output")
            if target is None:
                issue(path + "/outputChannelId", "unknown-channel")
            else:
                if target.get("kind") not in ("master", "bus"):
                    issue(path + "/outputChannelId", "invalid-output-target")
                edges.append(OstfpProductionRoute("output", identifier, target_id, True))
        for send_index, send in enumerate(_records(channel.get("sends", []))):
            where = f"{path}/sends/{send_index}"
            send_id = _string(send.get("id"))
            if send_id in send_ids:
                issue(where, "duplicate-send-id")
            send_ids.add(send_id)
            target_id = _string(send.get("targetChannelId"))
            target = channels.get(target_id)
            enabled = send.get("enabled")
            if type(enabled) is not bool:
                raise _invalid("Invalid Production send enabled flag.")
            if target is None:
                issue(where, "unknown-channel")
            else:
                if target.get("kind") != "bus":
                    issue(where, "invalid-send-target")
                edges.append(OstfpProductionRoute("send", identifier, target_id, enabled, send_id))

        slot_ids = channel["deviceIds"]
        assert isinstance(slot_ids, list)  # Checked while indexing.
        for slot_index, device_id in enumerate(slot_ids):
            if device_id not in devices:
                issue(f"{path}/deviceIds/{slot_index}", "unknown-slot-device")

    if masters != 1:
        issue("/channels", "master-count")
    for index, identifier in enumerate(devices):
        count = len(slots.get(identifier, []))
        if count != 1:
            issue(f"/devices/{index}", "missing-slot" if count == 0 else "ambiguous-slot")
    for device_id, connections in sidechains.items():
        device = devices.get(device_id)
        owners = slots.get(device_id, [])
        owner_id = _string(owners[0].get("id")) if len(owners) == 1 else None
        port_counts: dict[str, int] = {}
        for _, connection in connections:
            port = _string(connection.get("targetPortId"))
            port_counts[port] = port_counts.get(port, 0) + 1
        for index, connection in connections:
            where = f"/sidechainConnections/{index}"
            source_id = _string(connection.get("sourceChannelId"))
            source = channels.get(source_id)
            port = _string(connection.get("targetPortId"))
            enabled = connection.get("enabled")
            if type(enabled) is not bool:
                raise _invalid("Invalid Production sidechain enabled flag.")
            if source is None:
                issue(where, "unknown-channel")
            elif source.get("kind") == "master" or source_id == owner_id:
                issue(where, "invalid-sidechain-source")
            if device is None or device.get("role") != "effect" or owner_id is None:
                issue(where, "invalid-sidechain-target")
            if port_counts[port] > 1:
                issue(where, "duplicate-sidechain-port")
            if source is not None and device is not None and owner_id is not None:
                edges.append(OstfpProductionRoute(
                    "sidechain", source_id, owner_id, enabled, _string(connection.get("id")),
                ))

    indegrees = dict.fromkeys(channels, 0)
    adjacency: dict[str, list[str]] = {}
    for edge in edges:
        adjacency.setdefault(edge.source_channel_id, []).append(edge.target_channel_id)
        indegrees[edge.target_channel_id] += 1
    ready = [identifier for identifier in channels if indegrees[identifier] == 0]
    visited = 0
    while ready:
        identifier = ready.pop()
        visited += 1
        for target_id in adjacency.get(identifier, []):
            indegrees[target_id] -= 1
            if indegrees[target_id] == 0:
                ready.append(target_id)
    status: Literal["detected", "indeterminate", "not-detected"]
    if visited != len(channels):
        status = "detected"
    else:
        status = "indeterminate" if issues else "not-detected"
    return OstfpProductionRoutingInspection(tuple(edges), tuple(issues), status)


def _inspect_portable_devices(
    routing_index: _ProductionRoutingIndex | None, dsp: dict[str, object] | None, uses: list[OstfpResourceUseInspection],
    include_disabled: bool = False,
) -> tuple[OstfpPortableDeviceInspection, ...]:
    if routing_index is None:
        return ()
    channels, slots, sidechains = routing_index.channels, routing_index.slots, routing_index.sidechains
    graphs = {_string(graph.get("id")): graph for graph in _records(dsp.get("graphs") if dsp is not None else [])}
    uses_by_graph: dict[str, list[OstfpResourceUseInspection]] = {}
    for use in uses:
        if use.dsp_graph_id is not None:
            uses_by_graph.setdefault(use.dsp_graph_id, []).append(use)
    outputs: dict[str, _DspConnectionInspection] = {}
    result: list[OstfpPortableDeviceInspection] = []
    for device_id, device in routing_index.devices.items():
        if device.get("rendererSelection") != "portable":
            continue
        enabled = device.get("enabled")
        bypass = device.get("bypass")
        if type(enabled) is not bool or type(bypass) is not bool:
            raise _invalid("Invalid portable device flags.")
        graph_id = _string(device["portableDspGraphId"]) if "portableDspGraphId" in device else None
        graph = graphs.get(graph_id) if graph_id is not None else None
        nodes: tuple[str, ...] = ()
        resources: tuple[OstfpResourceUseInspection, ...] = ()
        status: Literal["disabled", "missing-graph", "role-mismatch", "missing-production-pin", "invalid-connections", "instantaneous-cycle", "mapped"]
        if not enabled and not include_disabled:
            status = "disabled"
        elif graph_id is None or graph is None:
            status = "missing-graph"
        elif graph.get("role") != _string(device.get("role")):
            status = "role-mismatch"
        elif dsp is None or "productionSha256" not in dsp:
            status = "missing-production-pin"
        else:
            if graph_id not in outputs:
                outputs[graph_id] = _output_node_ids(graph)
            output = outputs[graph_id]
            status = ("invalid-connections" if output is None else
                      "instantaneous-cycle" if output == "instantaneous-cycle" else "mapped")
            nodes = output if isinstance(output, tuple) else ()
            # 5.4 evaluates every selected node, including nodes outside the output slice.
            resources = tuple(uses_by_graph.get(graph_id, []))
        routing = None
        if status == "mapped" and graph is not None:
            routing = _inspect_device_routing(graph, slots.get(device_id, []), channels, [connection for _, connection in sidechains.get(device_id, [])])
        result.append(OstfpPortableDeviceInspection(routing, device_id, enabled, bypass, graph_id, status, nodes, resources))
    return tuple(result)


def _inspect_playback(
    production: dict[str, object], channels: dict[str, dict[str, object]],
    assets: dict[str, dict[str, object]], is_bound: Callable[[str], bool], document_path: str,
) -> OstfpPlaybackInspection:
    regions = {}
    region_indices = {}
    for index, region in enumerate(_records(production.get("audioRegions", []))):
        identifier = _string(region.get("id"))
        if identifier in regions:
            raise _invalid("Duplicate Production Audio Region ID.")
        if type(region.get("mute")) is not bool:
            raise _CompanionProfileError("Saved audio Region requires a boolean mute flag.",
                                         document_path, f"/audioRegions/{index}/mute", identifier)
        regions[identifier] = region
        region_indices[identifier] = index

    memberships: dict[str, _AudioRegionSelection] = {}
    issues: list[str] = []
    diagnostics: list[OstfpAudioSelectionDiagnostic] = []
    group_ids: set[str] = set()

    def issue(code: Literal["missing-region", "conflicting-region", "invalid-take-group-channel", "missing-active-comp"],
              subject_id: str, pointer: str) -> None:
        issues.append(f"{code}:{subject_id}")
        diagnostics.append(OstfpAudioSelectionDiagnostic(code, document_path, pointer, subject_id))

    def mark(values: object, channel: str, selection: _AudioRegionSelection, pointer: str) -> None:
        if not isinstance(values, list):
            raise _invalid("Expected Audio Region IDs.")
        for i, value in enumerate(values):
            identifier = _string(value)
            region = regions.get(identifier)
            if region is None:
                issue("missing-region", identifier, f"{pointer}/{i}")
            elif region.get("channelId") != channel or identifier in memberships:
                memberships[identifier] = "conflict"
                issue("conflicting-region", identifier, f"{pointer}/{i}")
            elif region.get("mute") != (selection != "selected-comp"):
                memberships[identifier] = "conflict"
                issue("conflicting-region", identifier, f"/audioRegions/{region_indices[identifier]}/mute")
            else:
                memberships[identifier] = selection

    for i, group in enumerate(_records(production.get("audioTakeGroups", []))):
        pointer = f"/audioTakeGroups/{i}"
        identifier = _string(group.get("id"))
        if identifier in group_ids:
            raise _invalid("Duplicate audio Take Group ID.")
        group_ids.add(identifier)
        channel = _string(group.get("channelId"))
        owner = channels.get(channel)
        if owner is None or owner.get("kind") not in ("track", "audioTrack"):
            issue("invalid-take-group-channel", identifier, pointer + "/channelId")
        active = None if "activeCompId" in group and group["activeCompId"] is None else _string(group.get("activeCompId"))
        for j, take in enumerate(_records(group.get("takes"))):
            mark(take.get("audioRegionIds"), channel, "candidate", f"{pointer}/takes/{j}/audioRegionIds")
        comp_ids: set[str] = set()
        for j, comp in enumerate(_records(group.get("comps"))):
            comp_id = _string(comp.get("id"))
            if comp_id in comp_ids:
                raise _invalid("Duplicate Comp ID within audio Take Group.")
            comp_ids.add(comp_id)
            mark(comp.get("outputAudioRegionIds"), channel, "selected-comp" if comp_id == active else "inactive-comp",
                 f"{pointer}/comps/{j}/outputAudioRegionIds")
        if active is not None and active not in comp_ids:
            issue("missing-active-comp", identifier, pointer + "/activeCompId")

    if memberships:
        for index, lane in enumerate(_records(production.get("automation", []))):
            target = _record(lane.get("target"))
            region_id = target.get("audioRegionId")
            if target.get("kind") == "audioRegion" and isinstance(region_id, str) and region_id in memberships:
                diagnostics.append(OstfpAudioSelectionDiagnostic(
                    "managed-region-automation", document_path, f"/automation/{index}/target/audioRegionId", region_id))

    result: list[OstfpPlaybackRegionInspection] = []
    for identifier, region in regions.items():
        channel_id = _string(region.get("channelId"))
        asset_id = _string(region.get("sourceAssetId"))
        selection = memberships.get(identifier, "muted" if region.get("mute") else "ordinary")
        status: _AudioRegionStatus = "not-required"
        if selection == "conflict":
            status = "selection-conflict"
        elif selection in ("ordinary", "selected-comp"):
            status = _audio_region_source_status(region, channels.get(channel_id), assets.get(asset_id), is_bound(asset_id))
        result.append(OstfpPlaybackRegionInspection(identifier, channel_id, asset_id, selection, status))
    return OstfpPlaybackInspection(tuple(result), tuple(issues), tuple(diagnostics))


def _stored_asset_status(asset: dict[str, object] | None, purpose: str, bound: bool) -> _StoredAssetStatus:
    if asset is None:
        return "undeclared"
    if asset.get("purpose") != purpose:
        return "wrong-kind"
    return "bound" if bound else "unbound"


def _inspect_stored_renderers(
    routing: _ProductionRoutingIndex, dsp: dict[str, object] | None, playback: OstfpPlaybackInspection,
    assets: dict[str, dict[str, object]], is_bound: Callable[[str], bool], dsp_path: str,
) -> OstfpStoredRenderersInspection:
    native_states: list[OstfpNativeStateInspection] = []
    for device_id, device in routing.devices.items():
        if "stateAssetId" not in device:
            continue
        asset_id = _string(device["stateAssetId"])
        selected = (device.get("rendererSelection") == "native"
                    or ("rendererSelection" not in device and "portableDspGraphId" not in device))
        has_plugin = isinstance(device.get("plugin"), dict)
        enabled = device.get("enabled")
        if type(enabled) is not bool:
            raise _invalid("Invalid Production device enabled flag.")
        native_states.append(OstfpNativeStateInspection(
            device_id, asset_id, selected and has_plugin and enabled,
            _stored_asset_status(assets.get(asset_id), "pluginState", is_bound(asset_id))
            if has_plugin else "missing-plugin",
        ))

    alternatives: list[OstfpRenderAlternativeInspection] = []
    ids: set[str] = set()
    graphs = {_string(graph.get("id")) for graph in _records(dsp.get("graphs") if dsp is not None else [])}
    regions = {region.id: region for region in playback.regions}
    for index, alternative in enumerate(_records(dsp.get("renderAlternatives", []) if dsp is not None else [])):
        identifier = _string(alternative.get("id"))
        relationship, basis = alternative.get("relationship"), alternative.get("basis")
        if relationship not in ("unassessed", "approximation") or basis not in ("author-declaration", "authored-fixture"):
            raise _invalid("Unknown DSP render alternative relationship or basis.")
        if identifier in ids:
            raise _invalid("Duplicate Portable DSP render alternative ID.")
        ids.add(identifier)
        device_id = _string(alternative.get("deviceId"))
        graph_id = _string(alternative.get("graphId"))
        asset_id = _string(alternative.get("audioAssetId"))
        coverage = alternative.get("coverage")
        if not isinstance(coverage, dict):
            raise _CompanionProfileError("Expected a retained render coverage object.", dsp_path,
                                         f"/renderAlternatives/{index}/coverage", identifier)
        issues: list[str] = []
        if dsp is not None and "productionSha256" not in dsp:
            issues.append("missing-production-pin")
        if device_id not in routing.devices:
            issues.append("unknown-device")
        if graph_id not in graphs:
            issues.append("unknown-graph")
        if _string(coverage.get("sourceChannelId")) not in routing.channels:
            issues.append("unknown-source-channel")
        start, duration = coverage.get("startTick"), coverage.get("durationTicks")
        if (not isinstance(start, float) or not isinstance(duration, float)
                or not _integer_in(start, 0, MAX_SAFE_INTEGER) or not _integer_in(duration, 1, MAX_SAFE_INTEGER)
                or duration > MAX_SAFE_INTEGER - start):
            issues.append("invalid-coverage-range")
        declarations = alternative.get("regionIds")
        if not isinstance(declarations, list):
            raise _invalid("Expected retained-render Region IDs.")
        region_ids: dict[str, None] = {}
        saved_region_ids: list[str] = []
        for value in declarations:
            region_id = _string(value)
            if region_id in region_ids:
                issues.append("duplicate-region:" + region_id)
                continue
            region_ids[region_id] = None
            region = regions.get(region_id)
            if region is None:
                issues.append("missing-region:" + region_id)
            elif region.source_asset_id != asset_id:
                issues.append("region-asset-mismatch:" + region_id)
            elif region.selection in ("ordinary", "selected-comp"):
                saved_region_ids.append(region_id)
        alternatives.append(OstfpRenderAlternativeInspection(
            identifier, device_id, graph_id, asset_id,
            _stored_asset_status(assets.get(asset_id), "audioSource", is_bound(asset_id)),
            tuple(region_ids), tuple(saved_region_ids), tuple(issues), relationship, basis,
        ))
    return OstfpStoredRenderersInspection(tuple(native_states), tuple(alternatives))


def _source_tempos(
    score: dict[str, object], spend: Callable[[], None] | None = None, *, source: ByteSequence | None = None,
) -> list[tuple[int, Fraction]] | None:
    points: list[tuple[int, Fraction]] = []
    previous = -1
    ratios = (_validated_decimal_array_field_ratios(source.copy_bytes(), "timeline", "tempoChanges", "bpm")
              if source is not None else None)
    for tempo in _records(_record(score.get("timeline")).get("tempoChanges")):
        if spend is not None:
            spend()
        at, bpm = tempo.get("at"), tempo.get("bpm")
        if (not isinstance(at, float) or not _integer_in(at, 0, MAX_SAFE_INTEGER) or at <= previous
                or not isinstance(bpm, float) or not 0 < bpm <= 1000):
            return None
        previous = int(at)
        points.append((previous, Fraction(*next(ratios)) if ratios is not None else Fraction(bpm)))
    return points


def _integrate_sample_frames(
    points: Sequence[tuple[int, Fraction]], ppq: int, rate: int, index: int, tick: int, source_frame: int,
    spend: Callable[[], None],
) -> Callable[[int], Fraction | None]:
    position = Fraction(source_frame)
    factor = 60 * rate

    def integrate(target: int) -> Fraction | None:
        nonlocal index, tick, position
        while tick < target:
            spend()
            next_change = points[index + 1][0] if index + 1 < len(points) else None
            next_tick = min(target, next_change) if next_change is not None else target
            position += Fraction(factor * (next_tick - tick), ppq) / points[index][1]
            if position.numerator.bit_length() > 4096 or position.denominator.bit_length() > 4096:
                return None
            tick = next_tick
            if tick == next_change:
                index += 1
        return position

    return integrate


@dataclass(frozen=True, slots=True)
class CoreSourceFramePosition:
    """One Source Tick, reduced exact frame fraction and nearest-even index."""

    source_tick: int
    numerator: str
    denominator: str
    sample_frame: int


@dataclass(frozen=True, slots=True)
class OstfpPlanSourceTick:
    """Original Source Tick of an output frame in an ordered finite Plan."""

    output_frame: int
    visit_id: str
    segment_index: int
    source_tick: OstfpFrameFraction


@dataclass(frozen=True, slots=True)
class OstfpFitAudioRegionFrame:
    """Exact source frame of a bound fit Audio Region at an authored Source Tick."""

    region_id: str
    channel_id: str
    document_path: str
    source_asset_id: str
    source_tick: int
    source_frame: OstfpFrameFraction
    pitch_policy: Literal["followRate", "preserve"]


@dataclass(frozen=True, slots=True)
class OstfpNativeAudioRegionPlacement:
    """Exact positions of a saved native Audio Region and its bound source crop."""

    region_id: str
    channel_id: str
    document_path: str
    source_asset_id: str
    sample_rate_hz: int
    source_start_frame: int
    source_frame_count: int
    start: CoreSourceFramePosition
    end: CoreSourceFramePosition


def read_core_source_frame_positions(
    source: bytes | bytearray, source_ticks: Sequence[int], sample_rate_hz: int, max_input_bytes: int, max_checks: int,
) -> tuple[CoreSourceFramePosition, ...]:
    """Map ordered Source Ticks to exact frames and nearest-even sample indices."""
    if (not isinstance(source_ticks, Sequence) or isinstance(source_ticks, (str, bytes, bytearray))
            or type(sample_rate_hz) is not int or not 1 <= sample_rate_hz <= 768000
            or type(max_checks) is not int or not 0 <= max_checks <= MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected Source Ticks, a supported sample rate and a check limit.")
    checks = 0

    def spend() -> None:
        nonlocal checks
        if checks >= max_checks:
            raise SdkError("SDK.RESOURCE_LIMIT", "Core source frame check limit exceeded.")
        checks += 1

    original = ByteSequence.capture(source, max_input_bytes)
    inspection = _inspect_edition_core(original)
    score = _record(parse_json(original.copy_bytes()))
    return _source_frame_positions(source_ticks, sample_rate_hz, inspection.ppq,
                                   _placement_tempos(score, original, spend), spend)


def _placement_tempos(score, original, spend=None):
    tempos = _source_tempos(score, spend, source=original)
    if not tempos or tempos[0][0] != 0:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a valid tempo map starting at Source Tick zero.")
    return tempos


@dataclass(frozen=True, slots=True)
class CoreSourceTickPosition:
    """Audio frame offset and its reduced exact Source Tick fraction."""

    audio_frame: int
    numerator: str
    denominator: str


def read_core_source_tick_positions(
    source: bytes | bytearray, audio_frames: Sequence[int], sample_rate_hz: int, origin_source_tick: int,
    max_input_bytes: int, max_checks: int,
) -> tuple[CoreSourceTickPosition, ...]:
    """Map nondecreasing audio frame offsets from an explicit Source Tick through the written tempo map."""
    if (not isinstance(audio_frames, Sequence) or isinstance(audio_frames, (str, bytes, bytearray))
            or type(sample_rate_hz) is not int or not 1 <= sample_rate_hz <= 768000
            or type(origin_source_tick) is not int or not 0 <= origin_source_tick <= MAX_SAFE_INTEGER
            or type(max_checks) is not int or not 0 <= max_checks <= MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected audio frames, a sample rate, a Source Tick and a check limit.")

    def spend() -> None:
        nonlocal max_checks
        if max_checks <= 0:
            raise SdkError("SDK.RESOURCE_LIMIT", "Core source Tick check limit exceeded.")
        max_checks -= 1

    original = ByteSequence.capture(source, max_input_bytes)
    inspection = _inspect_edition_core(original)
    score = _record(parse_json(original.copy_bytes()))
    tempos = _placement_tempos(score, original, spend)
    index = bisect_right(tempos, origin_source_tick, key=lambda point: point[0]) - 1
    tick = origin_source_tick
    integrate = _integrate_sample_frames(tempos, inspection.ppq, sample_rate_hz, index, tick, 0, spend)
    factor = Fraction(60 * sample_rate_hz, inspection.ppq)
    elapsed = Fraction(0)
    boundary = None
    positions = []
    previous = 0
    for frame in audio_frames:
        spend()
        if type(frame) is not int or not previous <= frame <= MAX_SAFE_INTEGER:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected nondecreasing safe audio frames.")
        previous = frame
        while index + 1 < len(tempos):
            next_tick = tempos[index + 1][0]
            if boundary is None:
                boundary = integrate(next_tick)
                if boundary is None:
                    raise SdkError("SDK.RESOURCE_LIMIT", "Core source Tick precision limit exceeded.")
            if frame < boundary:
                break
            index, tick, elapsed = index + 1, next_tick, boundary
            boundary = None
        position = tick + (frame - elapsed) * tempos[index][1] / factor
        if (position > MAX_SAFE_INTEGER or position.numerator.bit_length() > 4096
                or position.denominator.bit_length() > 4096):
            raise SdkError("SDK.RESOURCE_LIMIT", "Core source Tick precision or range limit exceeded.")
        positions.append(CoreSourceTickPosition(frame, str(position.numerator), str(position.denominator)))
    return tuple(positions)


def _source_frame_positions(source_ticks, sample_rate_hz, ppq, tempos, spend):
    integrate = _integrate_sample_frames(tempos, ppq, sample_rate_hz, 0, 0, 0, spend)
    previous = 0
    positions = []
    for tick in source_ticks:
        spend()
        if type(tick) is not int or not previous <= tick <= MAX_SAFE_INTEGER:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected nondecreasing safe Source Ticks.")
        previous = tick
        position = integrate(tick)
        if position is None:
            raise SdkError("SDK.RESOURCE_LIMIT", "Core source frame precision limit exceeded.")
        frame = round(position)
        if frame > MAX_SAFE_INTEGER:
            raise SdkError("SDK.RESOURCE_LIMIT", "Rounded source frame exceeds the supported integer range.")
        positions.append(CoreSourceFramePosition(tick, str(position.numerator), str(position.denominator), frame))
    return tuple(positions)


def _map_plan_source_ticks(
    score: dict[str, object], score_bytes: ByteSequence, ppq: int, plan_id: str,
    output_frames: Sequence[int], sample_rate_hz: int, max_checks: int,
) -> tuple[OstfpPlanSourceTick, ...]:
    if (not isinstance(plan_id, str) or not plan_id or not isinstance(output_frames, Sequence)
            or isinstance(output_frames, (str, bytes, bytearray))
            or type(sample_rate_hz) is not int or not 1 <= sample_rate_hz <= 768000
            or type(max_checks) is not int or not 0 <= max_checks <= MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a Plan ID, output frames, sample rate and check limit.")
    count = len(output_frames)
    if count == 0:
        return ()

    def spend():
        nonlocal max_checks
        if max_checks <= 0:
            raise SdkError("SDK.RESOURCE_LIMIT", "Plan source Tick check limit exceeded.")
        max_checks -= 1

    if count > max_checks:
        raise SdkError("SDK.RESOURCE_LIMIT", "Plan source Tick check limit exceeded.")
    frames = []
    for index in range(count):
        spend()
        frame = output_frames[index]
        if type(frame) is not int or not 0 <= frame <= MAX_SAFE_INTEGER:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe output frame index.")
        frames.append((frame, index))
    frames.sort()
    plan = _unique_visit_record(score.get("performancePlans", []), plan_id, spend)
    if plan.get("mode") != "orderedFinite":
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected an ordered finite Performance Plan.")
    visit_ids = set()
    visits = []
    for visit in _ordered_finite_visits(plan, spend):
        visit_id = _string(visit.get("id"))
        if visit_id in visit_ids:
            raise SdkError("SDK.INVALID_STRUCTURE", "Duplicate Visit ID in the ordered Performance Plan.")
        visit_ids.add(visit_id)
        visits.append((visit_id, _visit_source_ranges(score, visit, spend)))
    tempos = _placement_tempos(score, score_bytes, spend)
    factor = Fraction(60 * sample_rate_hz, ppq)

    def check_precision(position: Fraction):
        if position.numerator.bit_length() > 4096 or position.denominator.bit_length() > 4096:
            raise SdkError("SDK.RESOURCE_LIMIT", "Plan source Tick precision limit exceeded.")

    mapped = {}
    next_frame = 0
    elapsed = Fraction(0)
    for visit_id, ranges in visits:
        for segment_index, (start, end) in enumerate(ranges):
            low, high = 0, len(tempos)
            while low + 1 < high:
                spend()
                middle = (low + high) // 2
                if tempos[middle][0] <= start:
                    low = middle
                else:
                    high = middle
            tick = start
            index = low
            while tick < end:
                spend()
                next_tick = min(end, tempos[index + 1][0]) if index + 1 < len(tempos) else end
                frames_per_tick = factor / tempos[index][1]
                boundary = elapsed + (next_tick - tick) * frames_per_tick
                check_precision(boundary)
                while next_frame < count:
                    frame, result_index = frames[next_frame]
                    if frame >= boundary:
                        break
                    source = tick + (frame - elapsed) / frames_per_tick
                    check_precision(source)
                    mapped[result_index] = OstfpPlanSourceTick(frame, visit_id, segment_index, _crop_frame_fraction(source))
                    next_frame += 1
                if next_frame == count:
                    return tuple(mapped[i] for i in range(count))
                elapsed = boundary
                tick = next_tick
                index += 1
    raise SdkError("SDK.INVALID_ARGUMENT", "Output frame is outside the ordered Performance Plan.")


def _native_phase(
    frame: int, count: int, asset: dict[str, object] | None, ppq: int,
    tempos: list[tuple[int, Fraction]] | None, origin: int, start: int, end: int, spend: Callable[[], None],
) -> OstfpNativePhase:
    rate = None if asset is None else asset.get("sampleRateHz")
    if asset is None or asset.get("purpose") != "audioSource" or not isinstance(rate, float) or not _integer_in(rate, 1, 768000):
        return OstfpNativePhase(frame, count, "missing-sample-rate")
    if tempos is None:
        return OstfpNativePhase(frame, count, "invalid-tempo-map")
    index = bisect_right(tempos, origin, key=lambda point: point[0]) - 1
    if index < 0:
        return OstfpNativePhase(frame, count, "missing-tempo")
    integrate = _integrate_sample_frames(tempos, ppq, int(rate), index, origin, frame, spend)
    entry = integrate(start)
    exit_position = integrate(end) if entry is not None else None
    if entry is None or exit_position is None:
        return OstfpNativePhase(frame, count, "precision-limit")
    limit = frame + count
    exhaustion: Literal["exhausted-at-entry", "reaches-window-end", "within-window"]
    if entry >= limit:
        exhaustion = "exhausted-at-entry"
    else:
        exhaustion = "reaches-window-end" if exit_position >= limit else "within-window"
    return OstfpNativePhase(
        frame, count, "integrated",
        OstfpFrameFraction(str(entry.numerator), str(entry.denominator)),
        OstfpFrameFraction(str(exit_position.numerator), str(exit_position.denominator)), exhaustion,
    )


def _visit_point_at(segments: tuple[OstfpAudioVisitSegment, ...], tick: int) -> tuple[int, int]:
    if type(tick) is not int or not 0 <= tick <= MAX_SAFE_INTEGER:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe Visit-relative Tick.")
    for index, segment in enumerate(segments):
        if segment.visit_start_tick <= tick < segment.visit_end_tick:
            return index, segment.source_start_tick + (tick - segment.visit_start_tick)
    raise SdkError("SDK.INVALID_ARGUMENT", "Tick is outside the Visit.")


def _inspect_visit_score_tracks(
    score: dict[str, object], plan: dict[str, object], visit: dict[str, object],
    routing: _ProductionRoutingIndex, playback: OstfpPlaybackAtInspection,
    segments: tuple[OstfpAudioVisitSegment, ...], max_checks: int,
) -> tuple[OstfpVisitScoreTrackInspection, ...]:
    from ._native_session import _inspect_plan_parts, _inspect_timed_playing_roles

    tracks: dict[str, dict[str, object]] = {}
    for track in _records(score.get("tracks")):
        identifier = _string(track.get("id"))
        if identifier in tracks:
            raise _invalid("Duplicate Core Track ID.")
        tracks[identifier] = track
    checks = 0

    def spend():
        nonlocal checks
        checks += 1
        if checks > max_checks:
            raise SdkError("SDK.RESOURCE_LIMIT", "Visit role check limit exceeded.")

    source_segments = [{"sourceStartTick": segment.source_start_tick,
                        "durationTicks": segment.source_end_tick - segment.source_start_tick} for segment in segments]
    parts = {part["trackId"]: part for part in _inspect_plan_parts({"parts": visit.get("parts", [])}, source_segments, tracks, spend)}
    fallback = plan.get("defaultRealization")
    if fallback not in ("fixed", "silent", "unspecified"):
        raise _invalid("Invalid Plan default realization.")
    channel_by_track: dict[str, str] = {}
    for channel_id, channel in routing.channels.items():
        if channel.get("kind") != "track":
            if "trackId" in channel:
                raise _invalid("Non-track Production channel has a Core Track reference.")
            continue
        track_id = _string(channel.get("trackId"))
        if track_id not in tracks or track_id in channel_by_track:
            raise _invalid("Missing or ambiguous Production Track binding.")
        channel_by_track[track_id] = channel_id

    solo = playback.routing.solo
    selected = set(solo.selected_source_channel_ids) if solo is not None else None
    master_ids = playback.routing.master_path_channel_ids
    master_paths = set(master_ids) if master_ids is not None else None
    result: list[OstfpVisitScoreTrackInspection] = []
    for track_id, track in tracks.items():
        enabled = track.get("enabled", True)
        if type(enabled) is not bool:
            raise _invalid("Invalid Core Track enabled flag.")
        part = parts.get(track_id, {})
        realization = cast(_VisitRealization, part.get("realization", fallback))
        track_role = track.get("role")
        if "role" in track and not isinstance(track_role, str):
            raise _invalid("Invalid Core Track role.")
        if "role" in part:
            playing_role, playing_role_source = part["role"], "visit-part"
        else:
            timed = next((role for start, end, _, role in _inspect_timed_playing_roles(track, spend)
                          if start <= playback.source_tick < end), None)
            if timed is not None:
                playing_role, playing_role_source = timed, "direction"
            elif "role" in track:
                playing_role, playing_role_source = track_role, "track"
            else:
                playing_role, playing_role_source = None, None
        channel_id = channel_by_track.get(track_id)
        status: _VisitTrackStatus
        if not enabled:
            status = "track-disabled"
        elif realization == "fixed":
            status = "fixed-input"
        elif realization == "open":
            status = "requires-realization"
        else:
            status = realization
        result.append(OstfpVisitScoreTrackInspection(
            track_id, channel_id, enabled, realization, "part" if track_id in parts else "plan-default", status,
            channel_id in selected if channel_id is not None and selected is not None else None,
            channel_id in master_paths if channel_id is not None and master_paths is not None else None,
            playing_role, playing_role_source,
        ))
    return tuple(result)


def _inspect_fixed_visit_events(
    score: dict[str, object], tracks: tuple[OstfpVisitScoreTrackInspection, ...],
    segments: tuple[OstfpAudioVisitSegment, ...], segment_index: int, tick: int, max_checks: int,
    plan_id: str, visit_id: str,
) -> OstfpFixedVisitEvents:
    managed: set[str] = set()
    fixed = [row.track_id for row in tracks if row.status == "fixed-input"]
    first = last = segment_index
    while first > 0 and segments[first].entry == "continuous":
        first -= 1
    while last + 1 < len(segments) and segments[last + 1].entry == "continuous":
        last += 1
    start, end = segments[first].source_start_tick, segments[last].source_end_tick
    checks = 0

    def spend() -> None:
        nonlocal checks
        if checks >= max_checks:
            raise SdkError("SDK.RESOURCE_LIMIT", "Fixed Visit score inspection limit exceeded.")
        checks += 1

    def source_position(clip_start: int, local: object) -> int:
        if not isinstance(local, float) or not _integer_in(local, -clip_start, MAX_SAFE_INTEGER - clip_start):
            raise _invalid("Invalid clip-local source Tick.")
        return clip_start + int(local)

    def enabled(value: object) -> bool:
        if type(value) is not bool:
            raise _invalid("Invalid Clip or Note enabled flag.")
        return value

    clip_choice_dependency_diagnostics: list[CoreTakeGroupDiagnostic] = []
    choice_conflicts: set[str] = set()
    choice_eligibility: dict[str, bool] = {}
    if "clipChoices" in score:
        choices = _record(score["clipChoices"])
        _audit_clip_choice_dependencies(score, choices, spend, clip_choice_dependency_diagnostics.append)
        group_ids: set[str] = set()
        for group in _records(choices.get("groups")):
            spend()
            group_id = _string(group.get("id"))
            if group_id in group_ids:
                raise _invalid("Duplicate Clip Choice group ID.")
            group_ids.add(group_id)
            selected = (None if "selectedCandidateId" in group and group["selectedCandidateId"] is None
                        else _string(group.get("selectedCandidateId")))
            candidates: set[str] = set()
            membership: dict[str, bool] = {}
            for candidate in _records(group.get("candidates")):
                spend()
                candidate_id = _string(candidate.get("id"))
                if candidate_id in candidates:
                    raise _invalid("Duplicate Clip Choice candidate ID.")
                candidates.add(candidate_id)
                values = candidate.get("clipIds")
                if not isinstance(values, list):
                    raise _invalid("Expected Clip Choice candidate Clip IDs.")
                member_ids: set[str] = set()
                for value in values:
                    spend()
                    identifier = _string(value)
                    if identifier in member_ids:
                        raise _invalid("Duplicate Clip ID in Clip Choice candidate.")
                    member_ids.add(identifier)
                    membership[identifier] = membership.get(identifier, False) or candidate_id == selected
            if not candidates or (choices.get("status") == "current" and selected is not None and selected not in candidates):
                raise _invalid("Missing Clip Choice candidates or unresolved current selection.")
            for identifier, eligible in membership.items():
                if identifier in choice_eligibility:
                    choice_conflicts.add(identifier)
                choice_eligibility[identifier] = eligible
        resolved: set[str] = set()
        for track in _records(score.get("tracks")):
            track_id = _string(track.get("id"))
            for clip in _records(track.get("clips")):
                spend()
                identifier = _string(clip.get("id"))
                if identifier not in choice_eligibility:
                    continue
                if identifier in resolved:
                    raise _invalid("Ambiguous Clip Choice Clip ID.")
                resolved.add(identifier)
                if choices.get("status") != "current" or clip_choice_dependency_diagnostics or identifier in choice_conflicts:
                    managed.add(track_id)
        if choices.get("status") == "current" and len(resolved) != len(choice_eligibility):
            raise _invalid("Unresolved Clip Choice Clip ID.")
    current_visit_key = (plan_id, visit_id)
    override_ranges = {current_visit_key: [(segment.source_start_tick, segment.source_end_tick) for segment in segments]}
    check_anchor = _take_group_anchor_check(score, spend)
    comp_eligibility: dict[tuple[str, str], bool] = {}
    groups_by_track: dict[str, list[tuple[dict[str, object], dict[str, dict[str, object]], str | None]]] = {}
    fixed_set = set(fixed)
    track_ids = {track.track_id for track in tracks}
    def reject_take_group_identity(issue: CoreTakeGroupDiagnostic) -> None:
        raise _invalid(f"Core Take Group {issue.code} at {issue.pointer}.")

    for group, track_id, comps, saved in _inspect_core_take_group_identities(
        score, track_ids, reject_take_group_identity, spend,
    ):
        if track_id in fixed_set:
            groups_by_track.setdefault(track_id, []).append((group, comps, saved))
    for track in _records(score.get("tracks")):
        track_id = _string(track.get("id"))
        groups = groups_by_track.get(track_id)
        if groups is None:
            continue
        clips: dict[str, dict[str, object]] = {}
        for clip in _records(track.get("clips")):
            spend()
            identifier = _string(clip.get("id"))
            if identifier in clips:
                raise _invalid("Duplicate Clip ID on Core Take Group Track.")
            clips[identifier] = clip
        group_intervals: list[tuple[int, int]] = []
        for group, comps, saved in groups:
            group_start, duration = group.get("startTick"), group.get("durationTicks")
            if (not isinstance(group_start, float) or not _integer_in(group_start, 0, MAX_SAFE_INTEGER)
                    or not isinstance(duration, float) or not _integer_in(duration, 1, MAX_SAFE_INTEGER - int(group_start))):
                raise _invalid("Invalid Core Take Group range.")
            group_end = int(group_start) + int(duration)
            group_intervals.append((int(group_start), group_end))
            check_anchor(group, (int(group_start), group_end), None)
            overrides = _saved_visit_comp_overrides(score, group, (int(group_start), group_end), override_ranges, spend)
            selected = overrides.get(current_visit_key, saved)

            def register(ids: object, stored: bool, eligible: bool) -> dict[str, tuple[int, int]]:
                if not isinstance(ids, list):
                    raise _invalid("Expected Core Take or Comp Clip IDs.")
                intervals: dict[str, tuple[int, int]] = {}
                for value in ids:
                    identifier = _string(value)
                    spend()
                    clip = clips.get(identifier)
                    key = (track_id, identifier)
                    if (clip is None or key in comp_eligibility or identifier in choice_eligibility
                            or clip.get("enabled") is not stored):
                        raise _invalid("Invalid Core Take or Comp Clip membership, interval, or saved flag.")
                    clip_start, clip_duration = clip.get("start"), clip.get("duration")
                    if (not isinstance(clip_start, float) or not _integer_in(clip_start, int(group_start), group_end - 1)
                            or not isinstance(clip_duration, float) or not _integer_in(clip_duration, 1, group_end - int(clip_start))):
                        raise _invalid("Invalid Core Take or Comp Clip membership, interval, or saved flag.")
                    comp_eligibility[key] = eligible
                    intervals[identifier] = (int(clip_start), int(clip_start) + int(clip_duration))
                previous_end = int(group_start)
                for clip_start, clip_end in sorted(intervals.values()):
                    spend()
                    if clip_start < previous_end:
                        raise _invalid("Overlapping Clips in one Core Take or Comp.")
                    previous_end = clip_end
                return intervals

            takes: dict[str, dict[str, tuple[int, int]]] = {}
            for take_id, take in _index_takes(group, spend).items():
                takes[take_id] = register(take.get("clipIds"), False, False)
            source_notes: set[str] = set()
            for take in takes.values():
                for clip_id in take:
                    for note in _records(clips[clip_id].get("notes")):
                        spend()
                        source_notes.add(_string(note.get("id")))
            region_ids: set[str] = set()
            for identifier, comp in comps.items():
                cursor = int(group_start)
                has_source = False
                silence: list[tuple[int, int]] = []
                for region in _records(comp.get("compRegions")):
                    spend()
                    region_id = _string(region.get("id"))
                    if region_id in region_ids:
                        raise _invalid("Duplicate Core Comp Region ID.")
                    region_ids.add(region_id)
                    region_start = region.get("startTick")
                    region_duration = region.get("durationTicks")
                    if (not isinstance(region_start, float) or region_start != cursor or not isinstance(region_duration, float)
                            or not _integer_in(region_duration, 1, group_end - cursor)):
                        raise _invalid("Core Comp map must partition its Take Group in order.")
                    region_end = cursor + int(region_duration)
                    kind = region.get("kind")
                    if kind == "source":
                        take_id = _string(region.get("takeId"))
                        clip_id = _string(region.get("clipId"))
                        take_clips = takes.get(take_id)
                        interval = take_clips.get(clip_id) if take_clips is not None else None
                        if interval is None or cursor < interval[0] or region_end > interval[1]:
                            raise _invalid("Core Comp source must lie within a Clip of its named Take.")
                        has_source = True
                    elif kind != "silence" or "takeId" in region or "clipId" in region:
                        raise _invalid("Invalid Core Comp silence Region.")
                    else:
                        silence.append((cursor, region_end))
                    cursor = region_end
                if cursor != group_end:
                    raise _invalid("Core Comp map must cover its Take Group.")
                outputs = comp.get("outputClipIds")
                if not isinstance(outputs, list) or bool(outputs) != has_source:
                    raise _invalid("Core Comp materialized output does not match source presence.")
                output_notes: set[str] = set()
                for clip_id, (clip_start, _) in register(outputs, identifier == saved, identifier == selected).items():
                    for note in _records(clips[clip_id].get("notes")):
                        spend()
                        note_id = _string(note.get("id"))
                        if note_id in source_notes or note_id in output_notes:
                            raise _invalid("Core Comp output Note IDs must be independent.")
                        output_notes.add(note_id)
                        probability = note.get("probability")
                        if (not silence or not enabled(note.get("enabled", True))
                                or (isinstance(probability, float) and probability == 0)):
                            continue
                        attack = source_position(clip_start, note.get("start"))
                        duration = note.get("duration")
                        if not isinstance(duration, float) or not _integer_in(duration, 1, MAX_SAFE_INTEGER - attack):
                            raise _invalid("Invalid Note duration.")
                        release = attack + int(duration)
                        for silence_start, silence_end in silence:
                            spend()
                            if attack < silence_end and silence_start < release:
                                raise _invalid("Core Comp output Note overlaps explicit silence.")
                            if release <= silence_start:
                                break
                links: set[tuple[str, str]] = set()
                for link in _records(comp.get("noteLinks", [])):
                    spend()
                    source_id = _string(link.get("sourceNoteId"))
                    output_id = _string(link.get("outputNoteId"))
                    key = (source_id, output_id)
                    if source_id not in source_notes or output_id not in output_notes or key in links:
                        raise _invalid("Invalid or duplicate Core Comp Note link.")
                    links.add(key)
            if any(value is not None and value not in comps for value in overrides.values()):
                raise _invalid("Unresolved Core Comp ID.")
            _inspect_saved_take_selection(group, comps.__contains__, spend)
        group_intervals.sort()
        previous_group_end = 0
        for group_start, group_end in group_intervals:
            spend()
            if group_start < previous_group_end:
                raise _invalid("Overlapping Core Take Groups on one Track.")
            previous_group_end = group_end
        ordinary: list[tuple[int, int]] = []
        for identifier, clip in clips.items():
            spend()
            if (track_id, identifier) in comp_eligibility:
                continue
            clip_start, clip_duration = clip.get("start"), clip.get("duration")
            if (not isinstance(clip_start, float) or not _integer_in(clip_start, 0, MAX_SAFE_INTEGER)
                    or not isinstance(clip_duration, float) or not _integer_in(clip_duration, 1, MAX_SAFE_INTEGER - int(clip_start))):
                raise _invalid("Invalid Clip interval.")
            ordinary.append((int(clip_start), int(clip_start) + int(clip_duration)))
        ordinary.sort()
        group_index = 0
        for clip_start, clip_end in ordinary:
            spend()
            while group_index < len(group_intervals) and group_intervals[group_index][1] <= clip_start:
                spend()
                group_index += 1
            if group_index < len(group_intervals) and clip_end > group_intervals[group_index][0]:
                raise _invalid("Unmanaged Clip overlaps a Core Take Group.")
    unsupported = tuple(identifier for identifier in fixed if identifier in managed)
    eligible = set(fixed) - set(unsupported)

    bus_counts: dict[str, int] | None = None

    def midi_bus_status(bus_id: str | None) -> Literal["resolved", "undeclared", "missing", "ambiguous"]:
        nonlocal bus_counts
        if bus_id is None:
            return "undeclared"
        if bus_counts is None:
            bus_counts = {}
            if "midi" in score:
                for bus in _records(_record(score["midi"]).get("buses")):
                    spend()
                    identifier = _string(bus.get("id"))
                    bus_counts[identifier] = bus_counts.get(identifier, 0) + 1
        count = bus_counts.get(bus_id)
        return "missing" if count is None else "resolved" if count == 1 else "ambiguous"

    gates: list[OstfpFixedVisitGate] = []
    active: dict[tuple[str, str], bool] = {}
    declared: set[tuple[str, str]] = set()
    pending: list[tuple[str, str, str, str | None]] = []
    midi_entry_warnings: list[OstfpMidiEntryWarning] = []
    entry_events: list[tuple[OstfpMidiEntryWarning, int | None, int, int]] = []
    order_counts: dict[tuple[str, int, int], int] = {}

    def entry_order_key(event: OstfpMidiEntryWarning, order: int) -> tuple[str, int, int] | None:
        if event.bus_status == "resolved" and event.bus_id is not None and event.effective_channel is not None:
            return event.bus_id, event.effective_channel, order
        return None
    for track in _records(score.get("tracks")):
        track_id = _string(track.get("id"))
        if track_id not in eligible:
            continue
        for clip in _records(track.get("clips")):
            spend()
            clip_id = _string(clip.get("id"))
            if choice_eligibility.get(clip_id) is False:
                continue
            clip_enabled = comp_eligibility.get((track_id, clip_id))
            if clip_enabled is None:
                clip_enabled = enabled(clip.get("enabled", True))
            if not clip_enabled:
                continue
            clip_start = clip.get("start")
            if not isinstance(clip_start, float) or not _integer_in(clip_start, 0, MAX_SAFE_INTEGER):
                raise _invalid("Invalid Clip start Tick.")
            for note in _records(clip.get("notes")):
                spend()
                if not enabled(note.get("enabled", True)):
                    continue
                note_id = _string(note.get("id"))
                key = (track_id, note_id)
                if key in declared:
                    raise _invalid("Ambiguous Note ID in fixed Visit.")
                declared.add(key)
                attack = source_position(int(clip_start), note.get("start"))
                duration = note.get("duration")
                if not isinstance(duration, float) or not _integer_in(duration, 1, MAX_SAFE_INTEGER - attack):
                    raise _invalid("Invalid Note duration.")
                probability = note.get("probability", 1.0)
                if not isinstance(probability, float) or not 0 <= probability <= 1:
                    raise _invalid("Invalid Note probability.")
                note_end = attack + int(duration)
                release = min(note_end, end)
                if probability == 0 or not start <= attack <= tick < release:
                    continue
                conditional = probability < 1
                active[key] = conditional
                gates.append(OstfpFixedVisitGate(track_id, clip_id, note_id, attack, release,
                                                attack == tick, release < note_end, conditional))
            for event in _records(clip.get("midiEvents", [])):
                spend()
                source_event_tick = source_position(int(clip_start), event.get("start"))
                event_type = event.get("type")
                if (source_event_tick <= start and "targetNoteId" not in event
                        and (event_type == "controlChange" or event_type == "programChange" or event_type == "pitchBend")):
                    channel = None
                    if "channel" in event:
                        declared_channel = event["channel"]
                        if not isinstance(declared_channel, float) or not _integer_in(declared_channel, 1, 16):
                            raise _invalid("Invalid MIDI channel.")
                        channel = int(declared_channel)
                    midi = _record(track["midi"]) if "midi" in track else {}
                    bus_id = _string(midi["busId"]) if "busId" in midi else None
                    effective_channel = channel
                    if midi.get("mode") == "singleChannel":
                        track_channel = midi.get("channel")
                        if not isinstance(track_channel, float) or not _integer_in(track_channel, 1, 16):
                            raise _invalid("Invalid single-channel Track MIDI channel.")
                        effective_channel = int(track_channel) if channel is None or channel == track_channel else None
                    routed = OstfpMidiEntryWarning(
                        track_id, clip_id, _string(event.get("id")), event_type, channel, source_event_tick, start,
                        bus_id, midi_bus_status(bus_id), effective_channel)
                    if source_event_tick < start:
                        midi_entry_warnings.append(routed)
                    else:
                        order = event.get("order", 1.0)
                        if not isinstance(order, float) or not _integer_in(order, -MAX_SAFE_INTEGER, MAX_SAFE_INTEGER):
                            raise _invalid("Invalid MIDI order key.")
                        controller = None
                        if event_type == "controlChange":
                            value = event.get("controller")
                            if not isinstance(value, float) or not _integer_in(value, 0, 119):
                                raise _invalid("Invalid MIDI controller.")
                            controller = int(value)
                        value_field = {"controlChange": "value", "programChange": "program", "pitchBend": "value14"}[event_type]
                        entry_value = event.get(value_field)
                        maximum = 16383 if event_type == "pitchBend" else 127
                        if not isinstance(entry_value, float) or not _integer_in(entry_value, 0, maximum):
                            raise _invalid("Invalid MIDI entry value.")
                        entry_events.append((routed, controller, int(order), int(entry_value)))
                        key = entry_order_key(routed, int(order))
                        if key is not None:
                            order_counts[key] = order_counts.get(key, 0) + 1
                if source_event_tick != tick:
                    continue
                note_id = _string(event["targetNoteId"]) if "targetNoteId" in event else None
                pending.append((track_id, clip_id, _string(event.get("id")), note_id))
    events: list[OstfpFixedVisitMidiEvent] = []
    for track_id, clip_id, event_id, note_id in pending:
        status: Literal["untargeted", "target-not-active", "conditional-target", "target-active"]
        if note_id is None:
            status = "untargeted"
        else:
            target = active.get((track_id, note_id))
            status = "target-not-active" if target is None else "conditional-target" if target else "target-active"
        events.append(OstfpFixedVisitMidiEvent(track_id, clip_id, event_id, note_id, status))
    midi_entry_order: list[OstfpMidiEntryOrder] = []
    entry_state: dict[tuple[str, int, str, int | None], tuple[int, OstfpMidiEntryState]] = {}
    for event, controller, order, value in entry_events:
        key = entry_order_key(event, order)
        order_status: Literal["unique-key", "tied-key", "unresolved-route"]
        order_status = "unresolved-route" if key is None else "unique-key" if order_counts[key] == 1 else "tied-key"
        midi_entry_order.append(OstfpMidiEntryOrder(event, controller, order, order_status, value))
        if event.bus_status != "resolved" or event.bus_id is None or event.effective_channel is None:
            continue
        state_key = (event.bus_id, event.effective_channel, event.event_type, controller)
        previous = entry_state.get(state_key)
        if previous is not None and previous[0] > order:
            continue
        tied = previous is not None and previous[0] == order
        state = OstfpMidiEntryState(
            event.bus_id, event.effective_channel, event.event_type, controller, event.source_entry_tick,
            None if tied else value, "tied-key" if tied else "explicit")
        entry_state[state_key] = (order, state)
    bank_routes: dict[tuple[str, int], list[OstfpMidiEntryOrder]] = {}
    for entry in midi_entry_order:
        event = entry.event
        if (event.bus_status != "resolved" or event.bus_id is None or event.effective_channel is None
                or (event.event_type != "programChange" and entry.controller not in (0, 32))):
            continue
        bank_routes.setdefault((event.bus_id, event.effective_channel), []).append(entry)

    entry_programs: list[OstfpMidiEntryProgram] = []
    for route in bank_routes.values():
        bank: dict[int, int | None] = {}
        route.sort(key=lambda entry: entry.order)
        for _, group in groupby(route, key=lambda entry: entry.order):
            pending_bank: dict[int, int | None] = {}
            programs: list[OstfpMidiEntryOrder] = []
            for entry in group:
                controller = entry.controller
                if controller is None:
                    programs.append(entry)
                else:
                    pending_bank[controller] = None if controller in pending_bank else entry.value
            ambiguous = len(programs) > 1 or bool(pending_bank) or any(value is None for value in bank.values())
            status: Literal["explicit", "missing-bank", "ambiguous-order"]
            status = "ambiguous-order" if ambiguous else "explicit" if len(bank) == 2 else "missing-bank"
            for program in programs:
                entry_programs.append(OstfpMidiEntryProgram(
                    program, None if 0 in pending_bank else bank.get(0),
                    None if 32 in pending_bank else bank.get(32), status))
            bank.update(pending_bank)

    return OstfpFixedVisitEvents(
        tuple(gates), tuple(events), unsupported, tuple(midi_entry_warnings), tuple(midi_entry_order),
        tuple(state for _, state in entry_state.values()), tuple(entry_programs), tuple(clip_choice_dependency_diagnostics))


class _AudioMemberMetadataError(SdkError):
    def __init__(self, code: _AudioMemberCode, field: str) -> None:
        super().__init__("SDK.INVALID_STRUCTURE", f"Audio Comp member {code} at {field}.")


def _audio_member_issue(
    region: dict[str, object], assets: dict[str, dict[str, object]], duration: int,
) -> tuple[_AudioMemberCode, str, str | None] | None:
    fade_in, fade_out = region.get("fadeInTicks", 0.0), region.get("fadeOutTicks", 0.0)
    if not isinstance(fade_in, float) or not _integer_in(fade_in, 0, duration):
        return "invalid-region-fade", "fadeInTicks", None
    if not isinstance(fade_out, float) or not _integer_in(fade_out, 0, duration):
        return "invalid-region-fade", "fadeOutTicks", None
    if fade_out > duration - fade_in:
        return "region-fade-total", "fadeOutTicks", None
    asset_id = region.get("sourceAssetId")
    asset = assets.get(asset_id) if isinstance(asset_id, str) else None
    if asset is None or asset.get("purpose") != "audioSource":
        return "invalid-region-source-asset", "sourceAssetId", None
    frame_count = asset.get("frameCount")
    if not isinstance(frame_count, float) or not _integer_in(frame_count, 1, MAX_SAFE_INTEGER):
        return "invalid-asset-frame-count", "frameCount", _string(asset_id)
    start_frame, count = region.get("sourceStartFrame"), region.get("sourceFrameCount")
    if not isinstance(start_frame, float) or not _integer_in(start_frame, 0, MAX_SAFE_INTEGER):
        return "invalid-region-frame-window", "sourceStartFrame", None
    if not isinstance(count, float) or not _integer_in(count, 1, MAX_SAFE_INTEGER):
        return "invalid-region-frame-window", "sourceFrameCount", None
    if not _fits_audio_source_frames(region, asset):
        return "region-frame-window-outside-asset", "sourceFrameCount", None
    return None


def _validate_comp_audio_region(
    identifier: str, regions: dict[str, dict[str, object]], assets: dict[str, dict[str, object]],
    bounds: tuple[int, int],
) -> tuple[int, int, dict[str, object]]:
    region = regions.get(identifier)
    if region is None:
        raise _invalid("Unresolved Audio Comp member Region.")
    start, end = _visit_tick_range(region.get("startTick"), region.get("durationTicks"))
    if start < bounds[0] or end > bounds[1]:
        raise _invalid("Audio Comp member Region is outside its Take Group.")
    issue = _audio_member_issue(region, assets, end - start)
    if issue is not None:
        raise _AudioMemberMetadataError(issue[0], issue[1])
    return start, end, region


def _fit_region_phase(region: dict[str, object], offset: int | Fraction) -> Fraction:
    return int(cast(float, region["sourceStartFrame"])) + (
        Fraction(int(cast(float, region["sourceFrameCount"])), int(cast(float, region["durationTicks"]))) * offset)


def _crop_frame_fraction(value: Fraction) -> OstfpFrameFraction:
    return OstfpFrameFraction(str(value.numerator), str(value.denominator))


class _AudioTransitionError(SdkError):
    def __init__(self, code: _AudioTransitionCode, pointer: str) -> None:
        super().__init__("SDK.INVALID_STRUCTURE", f"Audio Comp {code} at {pointer}.")
        self.code = code
        self.pointer = pointer


def _validate_audio_comp_maps(
    group: dict[str, object], bounds: tuple[int, int], takes: dict[str, dict[str, object]],
    regions: dict[str, dict[str, object]], assets: dict[str, dict[str, object]], spend: Callable[[], None],
    score: dict[str, object], crop_checks: list[OstfpAudioCropCheck], score_bytes: ByteSequence,
) -> None:
    tempos: list[tuple[int, Fraction]] | None = None
    tempo_indexed = False
    candidates: dict[str, str] = {}
    for take_id, take in takes.items():
        values = take.get("audioRegionIds")
        if not isinstance(values, list):
            raise _invalid("Expected candidate Audio Region IDs.")
        intervals: list[tuple[int, int]] = []
        for value in values:
            spend()
            identifier = _string(value)
            start, end, _ = _validate_comp_audio_region(identifier, regions, assets, bounds)
            intervals.append((start, end))
            candidates[identifier] = take_id
        previous_end = bounds[0]
        for start, end in sorted(intervals):
            spend()
            if start < previous_end:
                raise _invalid("Overlapping candidate Regions in one Audio Take.")
            previous_end = end

    region_ids: set[str] = set()
    for comp in _records(group.get("comps")):
        spend()
        cursor = bounds[0]
        has_source = False
        selections: list[tuple[int, int, str | None, int, int]] = []
        for region in _records(comp.get("compRegions")):
            spend()
            identifier = _string(region.get("id"))
            if identifier in region_ids:
                raise _invalid("Duplicate Audio Comp Region ID.")
            region_ids.add(identifier)
            start, end = _visit_tick_range(region.get("startTick"), region.get("durationTicks"))
            if start != cursor or end > bounds[1]:
                raise _invalid("Audio Comp map must partition its Take Group in order.")
            kind = region.get("kind")
            candidate_id: str | None = None
            candidate_start, candidate_end = start, end
            if kind == "source":
                take_id = _string(region.get("takeId"))
                candidate_id = _string(region.get("audioRegionId"))
                candidate = regions.get(candidate_id)
                if candidate is None or candidates.get(candidate_id) != take_id:
                    raise _invalid("Audio Comp source must reference an Audio Region of its named Take.")
                candidate_start, candidate_end = _visit_tick_range(candidate.get("startTick"), candidate.get("durationTicks"))
                if start < candidate_start or end > candidate_end:
                    raise _invalid("Audio Comp source exceeds its candidate interval.")
                has_source = True
            elif kind != "silence" or "takeId" in region or "audioRegionId" in region:
                raise _invalid("Invalid Audio Comp silence Region.")
            if selections and selections[-1][2] == candidate_id:
                previous_start, _, _, candidate_start, candidate_end = selections.pop()
                selections.append((previous_start, end, candidate_id, candidate_start, candidate_end))
            else:
                selections.append((start, end, candidate_id, candidate_start, candidate_end))
            cursor = end
        if cursor != bounds[1]:
            raise _invalid("Audio Comp map must cover its Take Group.")
        outputs = comp.get("outputAudioRegionIds")
        transitions = _records(comp.get("transitions", []))
        if not isinstance(outputs, list) or bool(outputs) != has_source or (not has_source and transitions):
            raise _invalid("Audio Comp output or transitions do not match source presence.")
        mode = comp.get("outputMode")
        if mode not in ("regions", "rendered"):
            raise _AudioTransitionError("transition-output-mode", "/outputMode")
        junctions: dict[int, int] = {}
        if transitions:
            for index in range(1, len(selections)):
                spend()
                junctions[selections[index][0]] = index
        windows: list[tuple[int, int, str, int]] = []
        expanded = [[start, end] for start, end, *_ in selections]
        for i, transition in enumerate(transitions):
            spend()
            pointer = f"/transitions/{i}"
            try:
                start, end = _visit_tick_range(transition.get("startTick"), transition.get("durationTicks"))
            except SdkError as error:
                if error.diagnostic.code != "SDK.INVALID_STRUCTURE":
                    raise
                raise _AudioTransitionError("invalid-transition-window", pointer) from error
            at = transition.get("atTick")
            index = junctions.get(int(at)) if isinstance(at, float) and _integer_in(at, start + 1, end - 1) else None
            if index is None:
                raise _AudioTransitionError("invalid-transition-junction", pointer + "/atTick")
            left_start, _, left_id, left_from, left_to = selections[index - 1]
            _, right_end, right_id, right_from, right_to = selections[index]
            if (left_id is None or right_id is None or start < max(left_start, left_from, right_from)
                    or end > min(right_end, left_to, right_to)):
                raise _AudioTransitionError("transition-outside-candidates", pointer)
            curve = transition.get("curve")
            if curve != "linear" and (mode != "rendered" or curve not in ("equalPower", "customRendered")):
                raise _AudioTransitionError("transition-output-mode", pointer + "/curve")
            windows.append((start, end, pointer, index))
            expanded[index - 1][1] = end
            expanded[index][0] = start
        previous_end = bounds[0]
        windows.sort(key=lambda window: window[0])
        for start, end, pointer, _ in windows:
            spend()
            if start < previous_end:
                raise _AudioTransitionError("overlapping-transition-windows", pointer)
            previous_end = end
        output: list[tuple[int, int, dict[str, object], int]] = []
        for i, value in enumerate(outputs):
            spend()
            output.append((*_validate_comp_audio_region(_string(value), regions, assets, bounds), i))
        if mode == "rendered":
            candidate_assets = set()
            for identifier in candidates:
                spend()
                candidate_assets.add(_string(regions[identifier].get("sourceAssetId")))
            for _, _, region, index in output:
                spend()
                if _string(region.get("sourceAssetId")) in candidate_assets:
                    raise _AudioTransitionError("rendered-output-reuses-source-asset", f"/outputAudioRegionIds/{index}")
            continue
        declared = {start: (end, pointer, junction) for start, end, pointer, junction in windows}
        output.sort(key=lambda item: (item[0], item[1]))
        assignments: dict[int, tuple[int, dict[str, int]] | None] = {}

        def assign(index: int, selection: int, fade: str, duration: int) -> None:
            if index not in assignments:
                assignments[index] = (selection, {fade: duration})
                return
            current = assignments[index]
            if current is None or current[0] != selection:
                assignments[index] = None
            else:
                current[1][fade] = duration

        for index in range(1, len(output)):
            spend()
            left_start, left_end, left, left_index = output[index - 1]
            right_start, right_end, right, right_index = output[index]
            if right_start >= left_end:
                continue
            duration = left_end - right_start
            left_out, right_in = left.get("fadeOutTicks"), right.get("fadeInTicks")
            right_out, left_in = right.get("fadeOutTicks"), left.get("fadeInTicks")
            forward = isinstance(left_out, float) and isinstance(right_in, float) and left_out == right_in == duration
            reverse = (left_start == right_start and left_end == right_end
                       and isinstance(right_out, float) and isinstance(left_in, float) and right_out == left_in == duration)
            window = declared.get(right_start)
            if left_end > right_end or window is None or window[0] != left_end:
                raise _AudioTransitionError("undeclared-output-overlap", f"/outputAudioRegionIds/{right_index}")
            if not (forward or reverse):
                raise _AudioTransitionError("transition-fade-mismatch", window[1])
            if forward and reverse:
                assignments[left_index] = assignments[right_index] = None
            else:
                assign(left_index if forward else right_index, window[2] - 1, "inferredOut", duration)
                assign(right_index if forward else left_index, window[2], "inferredIn", duration)
            del declared[right_start]
        for _, pointer, _ in declared.values():
            raise _AudioTransitionError("unmatched-transition-window", pointer)
        if transitions:
            ranges = []
            for start, end, candidate, _, _ in selections:
                spend()
                if candidate is None:
                    continue
                if ranges and ranges[-1][1] == start:
                    ranges[-1] = (ranges[-1][0], end)
                else:
                    ranges.append((start, end))
            next_output = 0
            for start, end in ranges:
                cursor = start
                while next_output < len(output) and output[next_output][0] <= cursor:
                    spend()
                    out_start, out_end, _, index = output[next_output]
                    next_output += 1
                    if out_start < start or out_end > end:
                        raise _AudioTransitionError("transition-output-coverage", f"/outputAudioRegionIds/{index}")
                    cursor = max(cursor, out_end)
                if cursor != end:
                    raise _AudioTransitionError("transition-output-coverage", "/outputAudioRegionIds")
            if next_output != len(output):
                raise _AudioTransitionError("transition-output-coverage", "/outputAudioRegionIds")
        selection_index = 0
        window_index = 0
        for start, end, region, index in output:
            spend()
            while selection_index < len(selections) and selections[selection_index][1] <= start:
                spend()
                selection_index += 1
            candidate_id = None
            while window_index < len(windows) and windows[window_index][1] <= start:
                spend()
                window_index += 1
            outside_window = window_index == len(windows) or end <= windows[window_index][0]
            assignment = assignments.get(index)
            transition_fades = {}
            if assignment is not None:
                source_index, transition_fades = assignment
                if expanded[source_index][0] <= start and end <= expanded[source_index][1]:
                    candidate_id = selections[source_index][2]
            elif index not in assignments and outside_window and selection_index < len(selections):
                _, selection_end, identifier, _, _ = selections[selection_index]
                if end <= selection_end:
                    candidate_id = identifier
            status: Literal["exact", "differs", "unresolved"] = "unresolved"
            gain_status: Literal["exact", "differs", "unresolved"] = "unresolved"
            fade_status: Literal["exact", "differs", "unrepresentable", "unresolved"] = "unresolved"
            ideal_frame_range: tuple[OstfpFrameFraction, OstfpFrameFraction] | None = None
            if candidate_id is not None:
                candidate = regions[candidate_id]
                candidate_start, candidate_end = _visit_tick_range(candidate.get("startTick"), candidate.get("durationTicks"))
                fade_in = int(cast(float, candidate.get("fadeInTicks", 0.0)))
                fade_out = int(cast(float, candidate.get("fadeOutTicks", 0.0)))
                fade_in_end, fade_out_start = candidate_start + fade_in, candidate_end - fade_out
                uses_fade_in, uses_fade_out = start < fade_in_end, end > fade_out_start
                if ((uses_fade_in and ("inferredIn" in transition_fades or start != candidate_start or end < fade_in_end))
                        or (uses_fade_out and ("inferredOut" in transition_fades or end != candidate_end or start > fade_out_start))):
                    fade_status = "unrepresentable"
                else:
                    same_fades = (region.get("fadeInTicks", 0.0) == transition_fades.get("inferredIn", fade_in if uses_fade_in else 0)
                                  and region.get("fadeOutTicks", 0.0) == transition_fades.get("inferredOut", fade_out if uses_fade_out else 0))
                    fade_status = "exact" if same_fades else "differs"
                original_gain, output_gain = candidate.get("gainDb"), region.get("gainDb")
                if isinstance(original_gain, float) and isinstance(output_gain, float):
                    gain_status = "exact" if original_gain == output_gain else "differs"
                if any(region.get(field) != candidate.get(field) for field in ("sourceAssetId", "playbackMode", "pitchPolicy")):
                    status = "differs"
                elif candidate.get("playbackMode") == "fit":
                    duration = int(cast(float, candidate["durationTicks"]))
                    count = int(cast(float, candidate["sourceFrameCount"]))
                    frame = int(cast(float, candidate["sourceStartFrame"]))
                    offset = start - int(cast(float, candidate["startTick"]))
                    ideal_start = _fit_region_phase(candidate, offset)
                    ideal_end = _fit_region_phase(candidate, offset + end - start)
                    ideal_frame_range = (_crop_frame_fraction(ideal_start), _crop_frame_fraction(ideal_end))
                    same_start = (int(cast(float, region["sourceStartFrame"])) - frame) * duration == count * offset
                    same_rate = int(cast(float, region["sourceFrameCount"])) * duration == count * (end - start)
                    status = "exact" if same_start and same_rate else "differs"
                elif candidate.get("playbackMode") == "native":
                    if not tempo_indexed:
                        tempos = _source_tempos(score, spend, source=score_bytes)
                        tempo_indexed = True
                    ppq = score.get("ppq")
                    if not isinstance(ppq, float) or not _integer_in(ppq, 1, 960000):
                        raise _invalid("Invalid Score PPQ.")
                    asset = assets.get(_string(candidate.get("sourceAssetId")))
                    source, result = (
                        _native_phase(int(cast(float, item["sourceStartFrame"])), int(cast(float, item["sourceFrameCount"])),
                                      asset, int(ppq), tempos, int(cast(float, item["startTick"])), start, end, spend)
                        for item in (candidate, region)
                    )
                    if (source.status == result.status == "integrated" and source.exhaustion != "exhausted-at-entry"
                            and source.start is not None and source.end is not None and result.end is not None):
                        source_limit = source.source_start_frame + source.source_frame_count
                        result_limit = result.source_start_frame + result.source_frame_count
                        source_end = min(Fraction(int(source.end.numerator), int(source.end.denominator)), source_limit)
                        result_end = min(Fraction(int(result.end.numerator), int(result.end.denominator)), result_limit)
                        ideal_frame_range = (source.start, _crop_frame_fraction(source_end))
                        status = "exact" if source.start == result.start and source_end == result_end else "differs"
            crop_checks.append(OstfpAudioCropCheck(
                _string(group.get("id")), _string(comp.get("id")), _string(region.get("id")), candidate_id,
                status, gain_status, ideal_frame_range, fade_status))


def _inspect_audio_visit(
    score: dict[str, object], production: dict[str, object], playback: OstfpPlaybackInspection,
    plan: dict[str, object], visit: dict[str, object], max_checks: int, assets: dict[str, dict[str, object]],
    score_bytes: ByteSequence, visit_tick: int | None = None,
) -> OstfpAudioVisitInspection:
    if type(max_checks) is not int or not 0 <= max_checks <= MAX_SAFE_INTEGER:
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid Visit intersection limit.")
    if playback.selection_issues:
        raise _invalid("Resolve saved Audio Region selection conflicts before inspecting a Visit.")

    plan_id, visit_id = _string(plan.get("id")), _string(visit.get("id"))
    segments = _visit_source_ranges(score, visit)

    visit_length = 0
    previous_end = None
    segment_reports: list[OstfpAudioVisitSegment] = []
    for start, end in segments:
        duration = end - start
        if duration > MAX_SAFE_INTEGER - visit_length:
            raise _invalid("Visit Tick span exceeds the safe integer range.")
        entry: Literal["visit-entry", "continuous", "hard-cut"]
        if previous_end is None:
            entry = "visit-entry"
        else:
            entry = "continuous" if previous_end == start else "hard-cut"
        segment_reports.append(OstfpAudioVisitSegment(start, end, visit_length, visit_length + duration, entry))
        visit_length += duration
        previous_end = end

    point = _visit_point_at(tuple(segment_reports), visit_tick) if visit_tick is not None else None
    checks = 0

    def spend() -> None:
        nonlocal checks
        if checks >= max_checks:
            raise SdkError("SDK.RESOURCE_LIMIT", "Visit work limit exceeded.")
        checks += 1

    def intersect(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int] | None:
        spend()
        start, end = max(a[0], b[0]), min(a[1], b[1])
        return (start, end) if start < end else None

    current_visit_key = (plan_id, visit_id)
    override_ranges = {current_visit_key: segments}
    check_anchor = _take_group_anchor_check(score, spend)
    groups: list[OstfpAudioVisitGroup] = []
    active: dict[str, tuple[int, int] | None] = {
        region.id: None for region in playback.regions
        if region.selection == "ordinary" or (point is not None and region.selection == "muted")
    }
    crop_checks: list[OstfpAudioCropCheck] = []
    audio_groups = _records(production.get("audioTakeGroups", []))
    audio_regions = _records(production.get("audioRegions", []))
    region_index: dict[str, dict[str, object]] = {}
    if audio_groups:
        for region in audio_regions:
            spend()
            region_index[_string(region.get("id"))] = region
    group_ranges_by_channel: dict[str, list[tuple[int, int]]] = {}
    for group in audio_groups:
        spend()
        identifier = _string(group.get("id"))
        bounds = _visit_tick_range(group.get("startTick"), group.get("durationTicks"))
        channel_id = _string(group.get("channelId"))
        group_ranges_by_channel.setdefault(channel_id, []).append(bounds)
        check_anchor(group, bounds, None)
        _validate_audio_comp_maps(
            group, bounds, _index_takes(group, spend), region_index, assets, spend, score, crop_checks, score_bytes,
        )
        overlaps = any(intersect(bounds, segment) is not None for segment in segments)
        overrides = _saved_visit_comp_overrides(score, group, bounds, override_ranges, spend)
        comp_ids: set[str] = set()
        for comp in _records(group.get("comps")):
            spend()
            comp_id = _string(comp.get("id"))
            if comp_id in comp_ids:
                raise _invalid("Duplicate Audio Comp ID.")
            comp_ids.add(comp_id)
        if any(value is not None and value not in comp_ids for value in overrides.values()):
            raise _invalid("Unresolved Audio Comp ID.")
        _inspect_saved_take_selection(group, comp_ids.__contains__, spend)
        if not overlaps:
            continue
        selected = overrides.get(current_visit_key, group.get("activeCompId", _ABSENT))
        comp_id = _string(selected) if selected is not None else None
        if comp_id is not None:
            comp = _unique_visit_record(group.get("comps"), comp_id)
            outputs = comp.get("outputAudioRegionIds")
            if not isinstance(outputs, list):
                raise _invalid("Expected materialized Audio Region IDs.")
            for value in outputs:
                active[_string(value)] = bounds
        groups.append(OstfpAudioVisitGroup(identifier, comp_id, "visit" if current_visit_key in overrides else "saved"))

    tempos: list[tuple[int, Fraction]] | None = None
    tempo_indexed = False
    for ranges in group_ranges_by_channel.values():
        ranges.sort()
        previous_end = 0
        for start, end in ranges:
            spend()
            if start < previous_end:
                raise _invalid("Overlapping Audio Take Groups on one Channel.")
            previous_end = end
    if group_ranges_by_channel:
        for row in playback.regions:
            spend()
            if row.selection not in ("ordinary", "muted"):
                continue
            ranges = group_ranges_by_channel.get(row.channel_id)
            if ranges is None:
                continue
            region = region_index[row.id]
            start, end = _visit_tick_range(region.get("startTick"), region.get("durationTicks"))
            low, high = 0, len(ranges)
            while low < high:
                spend()
                mid = (low + high) // 2
                if ranges[mid][1] <= start:
                    low = mid + 1
                else:
                    high = mid
            if low < len(ranges) and ranges[low][0] < end:
                raise _invalid("Unmanaged Audio Region overlaps an Audio Take Group.")
    slices: list[OstfpAudioVisitSlice] = []
    for region in audio_regions:
        identifier = _string(region.get("id"))
        if identifier not in active:
            continue
        bounds = _visit_tick_range(region.get("startTick"), region.get("durationTicks"))
        group_bounds = active[identifier]
        if group_bounds is not None and (bounds[0] < group_bounds[0] or bounds[1] > group_bounds[1]):
            raise _invalid("Materialized Audio Region is outside its Take Group range.")
        asset_id = _string(region.get("sourceAssetId"))
        for index, segment in enumerate(segments):
            if point is not None:
                if index != point[0]:
                    continue
                segment = (point[1], point[1] + 1)
            clipped = intersect(bounds, segment)
            if clipped is None:
                continue
            start, end = clipped
            report = segment_reports[index]
            start_offset, end_offset = start - bounds[0], end - bounds[0]
            region_duration = bounds[1] - bounds[0]
            frame, count = region.get("sourceStartFrame"), region.get("sourceFrameCount")
            if (not isinstance(frame, float) or not isinstance(count, float)
                    or not _integer_in(frame, 0, MAX_SAFE_INTEGER) or not _integer_in(count, 1, MAX_SAFE_INTEGER)
                    or count > MAX_SAFE_INTEGER - frame):
                raise _invalid("Invalid Audio Region source frame window.")
            first_frame, frame_count = int(frame), int(count)
            phase: OstfpNativePhase | OstfpFitPhase
            if region.get("playbackMode") == "fit":
                base = first_frame * region_duration
                phase = OstfpFitPhase(str(region_duration), str(base + frame_count * start_offset),
                                     str(base + frame_count * end_offset))
            elif region.get("playbackMode") == "native":
                if not tempo_indexed:
                    tempos = _source_tempos(score, source=score_bytes)
                    tempo_indexed = True
                ppq = score.get("ppq")
                if not isinstance(ppq, float) or not _integer_in(ppq, 1, 960000):
                    raise _invalid("Invalid Score PPQ.")
                phase = _native_phase(first_frame, frame_count, assets.get(asset_id), int(ppq), tempos,
                                      bounds[0], start, end, spend)
            else:
                raise _invalid("Invalid Audio Region playback mode.")
            slices.append(OstfpAudioVisitSlice(
                identifier, asset_id, index, start, end,
                report.visit_start_tick + (start - report.source_start_tick),
                report.visit_start_tick + (end - report.source_start_tick),
                start_offset, end_offset, region_duration, phase,
            ))
    return OstfpAudioVisitInspection(tuple(groups), tuple(segment_reports), tuple(slices), tuple(crop_checks))


def _resolve_live_audio_comp(
    production: dict[str, object], playback: OstfpPlaybackInspection, group_id: str,
    manual_comp_id: object, launch_index: object, unit_draw: object,
) -> OstfpLiveAudioInspection:
    if playback.selection_issues:
        raise _invalid("Resolve saved Audio Region selection conflicts before inspecting a launch.")
    matches = [group for group in _records(production.get("audioTakeGroups", [])) if group.get("id") == group_id]
    if len(matches) != 1:
        raise _invalid("Missing or ambiguous audio Take Group.")
    group = matches[0]
    comps = {_string(comp.get("id")): comp for comp in _records(group.get("comps"))}
    saved_value = group["activeCompId"]
    saved = None if saved_value is None else _string(saved_value)
    mode, candidates = _inspect_saved_take_selection(group, comps.__contains__)

    def outcome(
        comp_id: str | None, source: _LiveAudioSource, reason: _LiveAudioFallback | None = None,
    ) -> OstfpLiveAudioInspection:
        values: object = []
        if comp_id is not None:
            comp = comps.get(comp_id)
            if comp is None:
                raise _invalid("Selected audio Comp does not exist.")
            values = comp.get("outputAudioRegionIds")
        if not isinstance(values, list):
            raise _invalid("Expected materialized Audio Region IDs.")
        return OstfpLiveAudioInspection(group_id, comp_id, source, reason, tuple(_string(value) for value in values))

    if mode in ("fixed", "manual"):
        if mode == "fixed" or manual_comp_id is _ABSENT:
            return outcome(saved, "saved")
        if manual_comp_id is not None:
            if not isinstance(manual_comp_id, str) or not manual_comp_id:
                raise SdkError("SDK.INVALID_ARGUMENT", "Invalid manual Comp ID.")
            if manual_comp_id not in comps:
                return outcome(saved, "fallback", "unknown-manual-comp")
        return outcome(manual_comp_id, "manual")
    ids = tuple(candidates)
    if mode == "cycle":
        if launch_index is _ABSENT:
            return outcome(saved, "fallback", "missing-launch-index")
        if type(launch_index) is not int or not 0 <= launch_index <= MAX_SAFE_INTEGER:
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid launch index.")
        return outcome(ids[launch_index % len(ids)], "cycle")

    positive = [(identifier, weight) for identifier, weight in candidates.items() if weight > 0]
    if not positive:
        raise _invalid("Weighted launches require positive total weight.")
    if unit_draw is _ABSENT:
        return outcome(saved, "fallback", "missing-unit-draw")
    if type(unit_draw) not in (int, float) or not 0 <= unit_draw < 1:
        raise SdkError("SDK.INVALID_ARGUMENT", "Unit draw must be in [0, 1).")
    if mode == "random":
        return outcome(ids[min(len(ids) - 1, int(unit_draw * len(ids)))], "random")
    total = 0.0
    for _, weight in positive:
        total += weight
    scale = 1.0 if isfinite(total) else max(weight for _, weight in positive)
    threshold = unit_draw * (total if scale == 1.0 else sum(weight / scale for _, weight in positive))
    cumulative = 0.0
    for identifier, weight in positive:
        cumulative += weight / scale
        if threshold < cumulative:
            return outcome(identifier, "weighted")
    return outcome(positive[-1][0], "weighted")


_AUTOMATION_TARGETS = {
    "channel": ("channelId", ("gainDb", "pan", "mute")),
    "send": ("sendId", ("gainDb", "enabled")),
    "audioRegion": ("audioRegionId", ("gainDb", "mute")),
    "deviceControl": ("deviceId", ("enabled", "bypass")),
    "device": ("deviceId", ()),
}


def _automation_value(value: object, domain: tuple[int, int] | None) -> float | bool:
    if domain is None and type(value) is bool:
        return value
    if domain is not None and isinstance(value, float) and domain[0] <= value <= domain[1]:
        return value
    raise _invalid("Invalid Production automation value.")


def _evaluate_production_automation(
    production: dict[str, object], routing: _ProductionRoutingIndex, playback: OstfpPlaybackInspection,
    source_tick: int,
) -> tuple[OstfpAutomationValue, ...]:
    if type(source_tick) is not int or not 0 <= source_tick <= MAX_SAFE_INTEGER:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe source Tick.")
    lanes = _records(production.get("automation", []))
    if not lanes:
        return ()
    sends: dict[str, dict[str, object] | None] = {}
    for channel in routing.channels.values():
        for send in _records(channel.get("sends", [])):
            identifier = _string(send.get("id"))
            sends[identifier] = None if identifier in sends else send
    regions = {_string(region.get("id")): region for region in _records(production.get("audioRegions", []))}
    managed = {region.id for region in playback.regions if region.selection not in ("ordinary", "muted")}
    owners: dict[str, Mapping[str, dict[str, object] | None]] = {
        "channel": routing.channels, "send": sends, "audioRegion": regions,
        "device": routing.devices, "deviceControl": routing.devices,
    }
    lane_ids: set[str] = set()
    used_targets: set[tuple[str, str, str]] = set()
    results: list[OstfpAutomationValue] = []
    for lane in lanes:
        lane_id = _string(lane.get("id"))
        target = _record(lane.get("target"))
        kind = _string(target.get("kind"))
        rule = _AUTOMATION_TARGETS.get(kind)
        if rule is None:
            raise _invalid("Unknown Production automation target kind.")
        key_name, parameters = rule
        target_id = _string(target.get(key_name))
        parameter = _string(target.get("parameterId" if kind == "device" else "parameter"))
        if kind != "device" and parameter not in parameters:
            raise _invalid("Unknown Production automation parameter.")
        key = (kind, target_id, parameter)
        if lane_id in lane_ids or key in used_targets:
            raise _invalid("Duplicate Production automation lane or target.")
        lane_ids.add(lane_id)
        used_targets.add(key)
        owner = owners[kind].get(target_id)
        if owner is None:
            raise _invalid("Missing or ambiguous Production automation owner.")
        if kind == "audioRegion" and target_id in managed:
            raise _invalid("Managed Audio Region cannot have Region automation.")

        domain = (0, 1) if kind == "device" else {"pan": (-1, 1), "gainDb": (-120, 24)}.get(parameter)
        interpolation = lane.get("interpolation")
        linear = interpolation == "linear"
        if (lane.get("valueType") != ("boolean" if domain is None else "number")
                or (interpolation != "step" and (not linear or domain is None))):
            raise _invalid("Invalid automation value type or interpolation.")
        points = _records(lane.get("points"))
        if not points:
            raise _invalid("Automation lane is empty.")
        last = -1
        left: tuple[int, float | bool] | None = None
        right: tuple[int, float | bool] | None = None
        for point in points:
            tick = point.get("atTick")
            if not isinstance(tick, float) or not _integer_in(tick, 0, MAX_SAFE_INTEGER) or tick <= last:
                raise _invalid("Invalid or unordered Production automation point.")
            last = int(tick)
            point_value = _automation_value(point.get("value"), domain)
            if last <= source_tick:
                left = last, point_value
            elif right is None:
                right = last, point_value

        value: float | bool | None = None
        source: _AutomationSource = "unresolved-baseline"
        outside = False
        if kind == "audioRegion":
            start, duration = owner.get("startTick"), owner.get("durationTicks")
            if (not isinstance(start, float) or not isinstance(duration, float)
                    or not _integer_in(start, 0, MAX_SAFE_INTEGER) or not _integer_in(duration, 1, MAX_SAFE_INTEGER)
                    or duration > MAX_SAFE_INTEGER - start):
                raise _invalid("Invalid automation Region lifetime.")
            outside = source_tick < start or source_tick - start >= duration
        if outside:
            source = "outside-region"
        elif left is None:
            if kind != "device" and parameter in owner:
                value = _automation_value(owner[parameter], domain)
                source = "static"
        elif left[0] == source_tick:
            value = left[1]
            source = "point"
        elif linear and right is not None and isinstance(left[1], float) and isinstance(right[1], float):
            value = left[1] + (right[1] - left[1]) * ((source_tick - left[0]) / (right[0] - left[0]))
            source = "linear"
        else:
            value = left[1]
            source = "held"
        results.append(OstfpAutomationValue(lane_id, kind, target_id, parameter, source, value))
    return tuple(results)


def _fits_audio_source_frames(region: dict[str, object], asset: dict[str, object]) -> bool:
    start, count, frames = region.get("sourceStartFrame"), region.get("sourceFrameCount"), asset.get("frameCount")
    return (isinstance(start, float) and isinstance(count, float) and isinstance(frames, float)
            and _integer_in(start, 0, MAX_SAFE_INTEGER) and _integer_in(count, 1, MAX_SAFE_INTEGER)
            and _integer_in(frames, 1, MAX_SAFE_INTEGER) and count <= frames - start)


def _audio_region_source_status(
    region: dict[str, object], channel: dict[str, object] | None,
    asset: dict[str, object] | None, bound: bool,
) -> _AudioRegionStatus:
    if channel is None or channel.get("kind") not in ("track", "audioTrack"):
        return "invalid-channel"
    if asset is None:
        return "undeclared"
    if asset.get("purpose") != "audioSource":
        return "wrong-kind"
    if not _fits_audio_source_frames(region, asset):
        return "source-frame-range"
    return "bound" if bound else "unbound"


def _playback_routing_at(
    index: _ProductionRoutingIndex, declared: OstfpProductionRoutingInspection,
    devices: dict[str, dict[str, object]], portable: tuple[OstfpPortableDeviceInspection, ...],
    flag: Callable[[str, str, str, dict[str, object]], bool],
) -> OstfpPlaybackRoutingAt:
    links = {
        _string(connection.get("id")): (device_id, index_number, connection)
        for device_id, entries in index.sidechains.items() for index_number, connection in entries
    }
    portable_by_id = {device.device_id: device for device in portable}
    portable_ports = {
        link.id: link for device in portable if device.routing is not None for link in device.routing.sidechains
    }
    issues = {issue.path for issue in declared.issues}
    send_taps = {
        (channel_id, send["id"]): send.get("preFader")
        for channel_id, channel in index.channels.items()
        for send in _records(channel.get("sends", []))
    }
    edges: list[OstfpPlaybackRouteAt] = []
    incoming: dict[str, list[str]] = {}
    for edge in declared.edges:
        muted = flag("channel", edge.source_channel_id, "mute", index.channels[edge.source_channel_id])
        gate: _PlaybackRouteGate
        tap_point: Literal["preFader", "postFader"] | None = None
        if edge.kind == "sidechain":
            assert edge.id is not None
            device_id, index_number, connection = links[edge.id]
            device = devices[device_id]
            tap, follows = connection.get("tapPoint"), connection.get("followMute")
            if tap not in ("preFader", "postFader") or type(follows) is not bool:
                raise _invalid("Invalid sidechain tap or mute flag.")
            tap_point = "preFader" if tap == "preFader" else "postFader"
            if f"/sidechainConnections/{index_number}" in issues:
                gate = "unresolved"
            elif not edge.enabled or device.get("enabled") is not True:
                gate = "disabled"
            elif muted and follows:
                gate = "muted"
            elif device.get("rendererSelection") == "portable":
                inspected, port = portable_by_id.get(device_id), portable_ports.get(edge.id)
                gate = "passes" if (inspected is not None and inspected.status == "mapped"
                                    and inspected.routing is not None and inspected.routing.slot_status == "mapped"
                                    and port is not None and port.status == "mapped") else "unresolved"
            else:
                gate = "unresolved"
        else:
            if edge.kind == "send":
                assert edge.id is not None
                enabled = flag("send", edge.id, "enabled", {"enabled": edge.enabled})
                pre_fader = send_taps.get((edge.source_channel_id, edge.id))
                if type(pre_fader) is bool:
                    tap_point = "preFader" if pre_fader else "postFader"
            else:
                enabled = True
            gate = "disabled" if not enabled else "muted" if muted else "passes"
            if gate == "passes":
                incoming.setdefault(edge.target_channel_id, []).append(edge.source_channel_id)
        edges.append(OstfpPlaybackRouteAt(edge.kind, edge.source_channel_id, edge.target_channel_id,
                                        edge.enabled, edge.id, gate, tap_point))
    master_paths = None
    if declared.cycle_status == "not-detected":
        masters = (identifier for identifier, channel in index.channels.items()
                   if channel.get("kind") == "master" and not flag("channel", identifier, "mute", channel))
        reachable = _reachable_channels(masters, incoming)
        master_paths = tuple(identifier for identifier in index.channels if identifier in reachable)
    solo = None
    if master_paths is not None:
        sources: list[str] = []
        solo_buses: list[str] = []
        soloed: set[str] = set()
        safe: set[str] = set()
        for identifier, channel in index.channels.items():
            kind = channel.get("kind")
            if kind == "master":
                continue
            if flag("channel", identifier, "solo", channel):
                soloed.add(identifier)
                if kind == "bus":
                    solo_buses.append(identifier)
            if kind in ("track", "audioTrack"):
                sources.append(identifier)
                if flag("channel", identifier, "soloSafe", channel):
                    safe.add(identifier)
        audible_incoming: dict[str, list[str]] = {}
        passing_outgoing: dict[str, list[str]] = {}
        for edge in edges:
            if edge.kind == "sidechain" or edge.gate == "disabled":
                continue
            audible_incoming.setdefault(edge.target_channel_id, []).append(edge.source_channel_id)
            if edge.gate == "passes":
                passing_outgoing.setdefault(edge.source_channel_id, []).append(edge.target_channel_id)
        reaches_solo_bus = _reachable_channels(solo_buses, audible_incoming)
        selected = tuple(identifier for identifier in sources
                         if not soloed or identifier in soloed or identifier in safe or identifier in reaches_solo_bus)
        master_set = set(master_paths)
        signal_candidates = _reachable_channels(selected, passing_outgoing)
        solo = OstfpSoloInspection(
            bool(soloed), selected, tuple(identifier for identifier in selected if identifier in master_set),
            tuple(edge.id for edge in edges if edge.kind == "sidechain" and edge.gate == "passes"
                  and edge.id is not None and edge.source_channel_id in signal_candidates),
        )
    return OstfpPlaybackRoutingAt(tuple(edges), master_paths, solo)


def _reachable_channels(seeds: Iterable[str], adjacency: Mapping[str, list[str]]) -> set[str]:
    seen: set[str] = set()
    queue = list(seeds)
    while queue:
        identifier = queue.pop()
        if identifier in seen:
            continue
        seen.add(identifier)
        queue.extend(adjacency.get(identifier, []))
    return seen


def _resolve_playback_at(
    source_tick: int, production: dict[str, object], routing: _ProductionRoutingIndex,
    declared: OstfpProductionRoutingInspection,
    saved: OstfpPlaybackInspection, stored: OstfpStoredRenderersInspection, dsp: dict[str, object] | None,
    uses: list[OstfpResourceUseInspection], assets: dict[str, dict[str, object]], is_bound: Callable[[str], bool],
    visit_regions: set[str] | None = None,
) -> OstfpPlaybackAtInspection:
    if saved.selection_issues:
        raise _invalid("Resolve saved Audio Region selection conflicts before inspecting playback.")
    automation = _evaluate_production_automation(production, routing, saved, source_tick)
    overrides = {
        (row.target_kind, row.target_id, row.parameter): row.value
        for row in automation if type(row.value) is bool
    }

    def flag(kind: str, identifier: str, parameter: str, owner: dict[str, object]) -> bool:
        value = overrides.get((kind, identifier, parameter), owner.get(parameter))
        if type(value) is not bool:
            raise _invalid("Invalid authored playback flag.")
        return value

    devices: dict[str, dict[str, object]] = {}
    device_states: list[OstfpPlaybackDeviceState] = []
    for identifier, device in routing.devices.items():
        enabled = flag("deviceControl", identifier, "enabled", device)
        bypass = flag("deviceControl", identifier, "bypass", device)
        devices[identifier] = {**device, "enabled": enabled, "bypass": bypass}
        device_states.append(OstfpPlaybackDeviceState(identifier, enabled, bypass))

    selections = {region.id: region.selection for region in saved.regions}
    regions: list[OstfpPlaybackAtRegion] = []
    for region in _records(production.get("audioRegions", [])):
        identifier = _string(region.get("id"))
        start, duration = region.get("startTick"), region.get("durationTicks")
        if (not isinstance(start, float) or not isinstance(duration, float)
                or not _integer_in(start, 0, MAX_SAFE_INTEGER) or not _integer_in(duration, 1, MAX_SAFE_INTEGER)
                or duration > MAX_SAFE_INTEGER - start):
            raise _invalid("Invalid Audio Region lifetime.")
        if source_tick < start or source_tick - start >= duration:
            continue
        selection = selections[identifier]
        channel_id = _string(region.get("channelId"))
        asset_id = _string(region.get("sourceAssetId"))
        channel = routing.channels.get(channel_id)
        channel_muted = flag("channel", channel_id, "mute", channel) if channel is not None else None
        managed_output = selection in ("selected-comp", "inactive-comp")
        region_muted = (identifier not in visit_regions if visit_regions is not None and managed_output
                        else flag("audioRegion", identifier, "mute", region))
        eligible = (selection in ("ordinary", "muted") or
                    (identifier in visit_regions if visit_regions is not None else selection == "selected-comp"))
        status: _AudioRegionStatus = "not-required"
        if eligible and not region_muted:
            status = _audio_region_source_status(region, channel, assets.get(asset_id), is_bound(asset_id))
        regions.append(OstfpPlaybackAtRegion(identifier, channel_id, asset_id, selection,
                                             region_muted, channel_muted, status))
    native_states = []
    for state in stored.native_states:
        device = devices[state.device_id]
        selected = (device.get("rendererSelection") == "native"
                    or ("rendererSelection" not in device and "portableDspGraphId" not in device))
        if device["enabled"] is True and selected:
            native_states.append(OstfpPlaybackNativeState(state.device_id, state.asset_id, state.status))
    resolved_routing = replace(routing, devices=devices)
    portable = _inspect_portable_devices(resolved_routing, dsp, uses)
    return OstfpPlaybackAtInspection(_playback_routing_at(routing, declared, devices, portable, flag),
                                    source_tick, tuple(regions), tuple(device_states), portable, tuple(native_states))


def inspect_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection:
    """Inspect a bounded Manifest 1.4.0 / Score 5.4.0 package without filesystem access."""
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    members = read_zip(original, limits)
    return _inspect_ostfp_members(original, members)


def package_score(source: bytes | bytearray, limits: OstfpLimits, project_id: str, title: str) -> OstfpInspection:
    """Create and reopen a score-only OSTFP without reserializing its Score."""
    _identifier(project_id)
    _string(title)
    if len(title) > limits.max_expanded_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Manifest exceeds expanded byte limit.")
    score = _inspect_edition_core(ByteSequence.capture(source, limits.max_expanded_bytes))
    package_version = "2.0.0" if score.version == "6.0.0" else "1.4.0"
    manifest = {
        "packageFormat": "OSTFP", "packageVersion": package_version, "projectId": project_id, "title": title,
        "score": {"path": "score.ostf", "format": score.format, "version": score.version,
                  "sha256": score.original.identify().sha256},
        "documents": [], "assets": [], "bindings": [],
    }
    try:
        encoded = json.dumps(manifest, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    except UnicodeEncodeError as error:
        raise _invalid("Invalid Unicode in the Manifest title.") from error
    mime = ByteSequence.capture(b"application/vnd.ostf-project+zip", limits.max_expanded_bytes)
    descriptor = ByteSequence.capture(encoded, limits.max_expanded_bytes)
    output = _write_stored_ostfp("score.ostf", mime, descriptor, score.original, [], limits)
    return _inspect_ostfp_members(output, read_zip(output, limits), score.version)


def open_project(source: bytes | bytearray, limits: OstfpLimits) -> CoreInspection | OstfpInspection:
    """Open a standalone Score or an OSTFP by its bytes and declared edition."""
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    if not original.copy_bytes().startswith(b"PK"):
        return _inspect_edition_core(original)
    return _inspect_ostfp_members(original, read_zip(original, limits), None, general_edition_reader=True)


def _is_fixed_transfer_history(document: dict) -> bool:
    return (document.get("role") in ("generation", "reproducibility") or
            document.get("family") in ("OSTF-Generation-Exchange", "OSTF-Efficient-Exchange"))


def _closed_musical_snapshot_documents(project: OstfpInspection) -> list:
    manifest = parse_json(project.read_member("manifest.json").copy_bytes())
    documents = manifest["documents"]
    if any(doc["role"] not in ("productionSession", "expression", "dsp") for doc in documents):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected only supported musical owners in the snapshot.")
    bound_assets = {binding["assetId"] for binding in manifest["bindings"]}
    if (project.unresolved_external_asset_ids or project.unbound_resources or
            any(use.status != "bound" for use in project.resource_uses) or
            any(asset["id"] not in bound_assets for asset in manifest["assets"])):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Snapshot contains unresolved resources or unowned assets.")
    return documents


@dataclass(frozen=True, slots=True)
class OstfpInterchangeOriginal:
    source_id: str
    resource_id: str
    media_type: str
    output: ByteSequence
    identity: ArtifactIdentity


def extract_ostfp_interchange_original(
    source: bytes | bytearray, limits: OstfpLimits, source_id: str,
) -> OstfpInterchangeOriginal:
    """Extract one explicitly retained Interchange original without transforming its bytes."""
    project = inspect_ostfp(source, limits)
    score = _record(parse_json(project.score.original.copy_bytes()))
    inspect_interchange(score)
    interchange = _record(score["interchange"]) if "interchange" in score else None
    entry = None if interchange is None else next(
        (row for row in _records(interchange["sources"]) if row["id"] == source_id), None)
    if entry is None or entry.get("originalPreserved") is not True:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Selected Interchange source has no retained original.")
    resource_id = _string(entry["resourceId"])
    output = project.resolve_resource(project.score_path, "coreResource", resource_id)
    identity = output.identify()
    if identity.sha256 != entry["sha256"]:
        raise SdkError("SDK.STALE_ARTIFACT", "Retained Interchange original disagrees with the declared hash.")
    return OstfpInterchangeOriginal(source_id, resource_id, _string(entry.get("mediaType")), output, identity)


@dataclass(frozen=True, slots=True)
class OstfpCoreResourceStructureDiagnostic(CoreResourceStructureDiagnostic):
    member_path: str


@dataclass(frozen=True, slots=True)
class OstfpManifestAssetStructureInspection:
    original: ByteSequence
    manifest: ByteSequence
    diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]
    scope: str = field(default="ostfp-manifest-asset-structure", init=False)


def validate_ostfp_manifest_asset_structure(
    source: bytes | bytearray, limits: OstfpLimits,
) -> OstfpManifestAssetStructureInspection:
    """Report Manifest asset and binding structure without resolving the declarations."""
    original, manifest_bytes, manifest = _read_baseline_manifest(source, limits)
    diagnostics = tuple(OstfpCoreResourceStructureDiagnostic(item.pointer, item.keyword, "manifest.json")
                        for item in _inspect_manifest_asset_structure(manifest))
    return OstfpManifestAssetStructureInspection(original, manifest_bytes, diagnostics)


@dataclass(frozen=True, slots=True)
class OstfpManifestStructureInspection:
    original: ByteSequence
    manifest: ByteSequence
    diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]
    scope: str = field(default="ostfp-manifest-structure", init=False)


def validate_ostfp_manifest_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestStructureInspection:
    """Report bounded Manifest 1.4.0 structure before member or resource resolution."""
    original, manifest_bytes, manifest = _read_baseline_manifest(source, limits)
    diagnostics = tuple(OstfpCoreResourceStructureDiagnostic(item.pointer, item.keyword, "manifest.json")
                        for item in _inspect_manifest_structure(manifest))
    return OstfpManifestStructureInspection(original, manifest_bytes, diagnostics)


def _read_baseline_manifest(source: bytes | bytearray, limits: OstfpLimits) -> tuple[ByteSequence, ByteSequence, dict]:
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    manifest_bytes, manifest = _baseline_manifest_member(read_zip(original, limits))
    return original, manifest_bytes, manifest


def _baseline_manifest_member(members: Mapping[str, ByteSequence]) -> tuple[ByteSequence, dict]:
    manifest_bytes = members.get("manifest.json")
    if manifest_bytes is None:
        raise _invalid("Missing manifest.json.")
    manifest = _record(parse_json(manifest_bytes.copy_bytes()))
    if manifest.get("packageFormat") != "OSTFP" or manifest.get("packageVersion") != "1.4.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTFP Manifest 1.4.0.")
    return manifest_bytes, manifest


@dataclass(frozen=True, slots=True)
class OstfpCoreResourceStructureInspection:
    project: OstfpInspection
    diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]
    scope: str = field(default="ostfp-core-resource-structure", init=False)


def validate_ostfp_core_resource_structure(
    source: bytes | bytearray, limits: OstfpLimits,
) -> OstfpCoreResourceStructureInspection:
    """Report resource structure findings at the actual Manifest Score member path."""
    project = inspect_ostfp(source, limits)
    result = _inspect_core_resource_structure(project.score)
    diagnostics = tuple(OstfpCoreResourceStructureDiagnostic(item.pointer, item.keyword, project.score_path)
                        for item in result.diagnostics)
    return OstfpCoreResourceStructureInspection(project, diagnostics)


@dataclass(frozen=True, slots=True)
class OstfpResourceStructureInspection:
    project: OstfpInspection
    diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]
    scope: str = field(default="ostfp-resource-structure", init=False)


def validate_ostfp_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpResourceStructureInspection:
    """Report baseline Score and supported companion resource structure findings."""
    project = inspect_ostfp(source, limits)
    manifest = _record(parse_json(project.read_member("manifest.json").copy_bytes()))
    return OstfpResourceStructureInspection(project, _inspect_ostfp_resource_structure(project, manifest))


def _inspect_ostfp_resource_structure(project: OstfpInspection, manifest: dict) -> tuple[OstfpCoreResourceStructureDiagnostic, ...]:
    diagnostics = [OstfpCoreResourceStructureDiagnostic(item.pointer, item.keyword, project.score_path)
                   for item in _inspect_core_resource_structure(project.score).diagnostics]
    for descriptor in _records(manifest["documents"]):
        role = descriptor["role"]
        if role not in ("dsp", "expression", "reproducibility", "generation", "productionSession"):
            continue
        path = _string(descriptor["path"])
        document = _record(parse_json(project.read_member(path).copy_bytes()))
        findings = (_inspect_production_asset_rows(_records(document.get("assets", []))) if role == "productionSession"
                    else _inspect_resource_rows(_records(document["resources"]), role))
        diagnostics.extend(OstfpCoreResourceStructureDiagnostic(item.pointer, item.keyword, path) for item in findings)
    return tuple(diagnostics)


@dataclass(frozen=True, slots=True)
class OstfpValidationReport:
    stage: Literal["zip", "manifest", "members", "resources", "reproducibility-graph", "take-groups", "special-tracks", "core-vocal-references", "interchange", "generation-context"]
    original: ByteSequence
    manifest: ByteSequence | None = None
    project: OstfpInspection | None = None
    diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...] = ()
    error: Diagnostic | None = None
    unbound_evidence: tuple[UnboundOstfpResource, ...] = ()
    unbound_evidence_truncated: bool = False


def validate_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpValidationReport:
    """Run bounded baseline package checks, retaining captured bytes when a stage fails."""
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    stage: Literal["zip", "manifest", "members", "resources", "reproducibility-graph", "take-groups", "special-tracks", "core-vocal-references", "interchange", "generation-context"] = "zip"
    manifest = project = None
    try:
        members = read_zip(original, limits)
        stage = "manifest"
        manifest = members.get("manifest.json")
        _, value = _baseline_manifest_member(members)
        diagnostics = tuple(OstfpCoreResourceStructureDiagnostic(item.pointer, item.keyword, "manifest.json")
                            for item in _inspect_manifest_structure(value))
        if diagnostics:
            return OstfpValidationReport(stage, original, manifest, diagnostics=diagnostics)
        stage = "members"
        project = _inspect_ostfp_members(original, members, defer_reproducibility_graph=True)
        stage = "resources"
        resources = _inspect_ostfp_resource_structure(project, value)
        if resources:
            return OstfpValidationReport(stage, original, manifest, project, resources)
        for descriptor in _records(value["documents"]):
            if descriptor["role"] != "reproducibility":
                continue
            from ._implementation_profile import validate_reproducibility_graph

            stage = "reproducibility-graph"
            member_path = _string(descriptor["path"])
            try:
                graph = validate_reproducibility_graph(project.read_member(member_path).copy_bytes(),
                                                       limits.max_expanded_bytes, 32)
                if graph["findings"]:
                    diagnostics = tuple(OstfpCoreResourceStructureDiagnostic(item["pointer"], item["code"], member_path)
                                        for item in graph["findings"])
                    if graph["truncated"]:
                        diagnostics += (OstfpCoreResourceStructureDiagnostic("", "SDK.RESOURCE_LIMIT", member_path),)
                    first = graph["findings"][0]
                    return OstfpValidationReport(stage, original, manifest, project, diagnostics,
                                                 Diagnostic(first["code"], first["message"]))
            except SdkError as error:
                if error.diagnostic.code == "SDK.INVALID_ARGUMENT":
                    raise
                diagnostics = (OstfpCoreResourceStructureDiagnostic(error.pointer or "", error.diagnostic.code, member_path),)
                return OstfpValidationReport(stage, original, manifest, project, diagnostics, error.diagnostic)
        stage = "take-groups"
        diagnostics = tuple(OstfpCoreResourceStructureDiagnostic(item.pointer, item.code, project.score_path)
                            for item in _inspect_core_take_groups(project.score, 100000).diagnostics)
        if diagnostics:
            return OstfpValidationReport(stage, original, manifest, project, diagnostics)
        score = _record(parse_json(project.score.original.copy_bytes()))
        stage = "special-tracks"
        _inspect_core_special_track_references(score)
        if "specialTracks" not in score:
            stage = "core-vocal-references"
            inspect_core_vocal_references(score)
        stage = "interchange"
        def length_of_resource(identifier: str) -> int | None:
            try:
                return project.resolve_resource(project.score_path, "coreResource", identifier).byte_length
            except SdkError as error:
                if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
                    raise
                return None

        for identifier in sorted(inspect_interchange(score, length_of_resource)):
            try:
                project.resolve_resource(project.score_path, "coreResource", identifier)
            except SdkError as error:
                if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
                    raise
                raise SdkError("SDK.UNRESOLVED_RESOURCE",
                               f"Missing Interchange coreResource binding for {identifier} in {project.score_path}.") from error
        if "interchange" in score:
            descriptor = next((row for row in _records(value["documents"]) if row["role"] == "productionSession"), None)
            production = None if descriptor is None else _record(
                parse_json(project.read_member(_string(descriptor["path"])).copy_bytes()))
            inspect_interchange_targets(score, production, packaged=True)
        if any(row["role"] == "generation" for row in _records(value["documents"])):
            stage = "generation-context"
            from ._generation_exchange import _inspect_baseline_active_generation_context

            context = _inspect_baseline_active_generation_context(project, limits)
            if context.status == "invalid":
                diagnostics = tuple(OstfpCoreResourceStructureDiagnostic(item.pointer, item.code, item.document_path)
                                    for item in context.diagnostics)
                return OstfpValidationReport(stage, original, manifest, project, diagnostics)
        unbound_evidence = tuple(row for row in project.unbound_resources if row.resource_kind == "reproducibilityResource")
        return OstfpValidationReport(stage, original, manifest, project, unbound_evidence=unbound_evidence[:32],
                                     unbound_evidence_truncated=len(unbound_evidence) > 32)
    except SdkError as error:
        if error.diagnostic.code == "SDK.INVALID_ARGUMENT":
            raise
        return OstfpValidationReport(stage, original, manifest, project, error=error.diagnostic)


def inspect_native_ostfp_draft(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection:
    """Open a draft-1 package and retain exact outer and history member bytes."""
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    return _inspect_ostfp_members(original, read_zip(original, limits), "6.0.0-draft.1")


@dataclass(frozen=True, slots=True)
class DraftAudioModelDiagnostic:
    code: str
    message: str
    document_path: str
    pointer: str


@dataclass(frozen=True, slots=True)
class DraftAudioModelDeferredRender:
    render_id: str
    document_path: str
    pointer: str
    blocked_by: DraftAudioModelDiagnostic


@dataclass(frozen=True, slots=True)
class DraftAudioModelValidation:
    diagnostics: tuple[DraftAudioModelDiagnostic, ...]
    deferred_renders: tuple[DraftAudioModelDeferredRender, ...] = ()
    scope: str = "draft-audio-model"


class _DraftAudioModelError(SdkError):
    def __init__(self, code, message, document_path, pointer):
        super().__init__(code, message)
        self.location = (document_path, pointer)


class _BlockedAudioModelDependency(Exception):
    def __init__(self, failure):
        super().__init__(str(failure))
        self.failure = failure


def validate_draft_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation:
    """Report Audio Model findings from the native package reader."""
    return _validate_package_audio_model(source, limits, "6.0.0-draft.1", "draft-audio-model")


def validate_candidate_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation:
    """Report Audio Model findings in a candidate OSTFP package."""
    return _validate_package_audio_model(source, limits, "6.0.0", "candidate-audio-model")


def validate_ostfp_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation:
    """Report supported Audio Model findings for OSTFP 5.4."""
    return _validate_package_audio_model(source, limits, "5.4.0", "ostfp-5.4-audio-model")


def _validate_package_audio_model(source, limits, version, scope):
    diagnostics, deferred_renders = [], []

    def diagnostic(error):
        return DraftAudioModelDiagnostic(error.diagnostic.code, str(error), *error.location)

    def report(error):
        diagnostics.append(diagnostic(error))

    def report_deferred(render_id, document_path, pointer, failure):
        deferred_renders.append(DraftAudioModelDeferredRender(render_id, document_path, pointer, diagnostic(failure)))

    original = ByteSequence.capture(source, limits.max_archive_bytes)
    try:
        _inspect_ostfp_members(original, read_zip(original, limits), version, report_audio_diagnostic=report,
                               report_audio_deferred=report_deferred)
    except _DraftAudioModelError as error:
        report(error)
    return DraftAudioModelValidation(tuple(diagnostics), tuple(deferred_renders), scope)


def attach_draft_package_evidence(
    source: bytes | bytearray, limits: OstfpLimits, role: Literal["generation", "reproducibility"],
    identifier: str, path: str, max_document_bytes: int,
) -> ByteSequence:
    """Append one active evidence document bound to the projected Manifest."""
    if not isinstance(path, str) or not path:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected package evidence path.")
    project = inspect_native_ostfp_draft(source, limits)
    if any(zip_path_key(member) == zip_path_key(path) for member in project.member_paths):
        raise _invalid("Evidence path collides with an existing member.")
    manifest_bytes = project.read_member("manifest.json").copy_bytes()
    manifest = _record(parse_json(manifest_bytes, require_number_round_trip=True))
    if any(doc["id"] == identifier or doc["role"] == role for doc in _records(manifest["documents"])):
        raise _invalid("Package already declares the evidence ID or role.")
    binding = build_package_evidence(manifest, role, identifier)
    document = ByteSequence.capture(json.dumps(binding, separators=(",", ":")).encode(), max_document_bytes)
    descriptor = {"id": identifier, "path": path, "role": role, "family": PACKAGE_EVIDENCE_FAMILY,
                  "version": PACKAGE_EVIDENCE_VERSION, "required": False, "sha256": document.identify().sha256}
    updated = _append_validated_root_array_member(manifest_bytes, "documents", descriptor, limits.max_expanded_bytes)
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, project.read_member(member)) for member in project.member_paths if member not in reserved]
    trailing.append((path, document))
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated, project.score.original, trailing, limits)
    return inspect_native_ostfp_draft(output.copy_bytes(), limits).original


def replace_draft_package_title_and_reissue_evidence(
    source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int,
) -> dict[str, object]:
    """Edit the Manifest title and explicitly reissue every embedded evidence binding."""
    return _edit_draft_metadata_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes, target="manifest-title")


def append_candidate_history_snapshot_and_reissue_evidence(
    source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str,
    new_ids: Mapping[str, str], max_document_bytes: int,
):
    """Append a candidate checkpoint and explicitly reissue the affected evidence."""
    result = _edit_draft_metadata_and_reissue_evidence(
        source, limits, history_id, new_ids, max_document_bytes,
        target="checkpoint", candidate=True, checkpoint_path=path,
    )
    return {**result, "historyId": history_id}


def replace_candidate_package_title_and_reissue_evidence(
    source: bytes | bytearray, limits: OstfpLimits, title: str,
    new_ids: Mapping[str, str], max_document_bytes: int,
):
    """Edit the candidate Manifest title and explicitly reissue embedded evidence."""
    return _edit_draft_metadata_and_reissue_evidence(
        source, limits, title, new_ids, max_document_bytes, target="manifest-title", candidate=True,
    )


def replace_draft_score_title_and_reissue_evidence(
    source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int,
    *, reissue_audio_renders: bool = False,
) -> dict[str, object]:
    """Edit the Score title, rebind allowed companions and reissue evidence."""
    return _edit_draft_metadata_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes, target="score-title",
                                                    reissue_audio_renders=reissue_audio_renders)


def set_draft_score_subtitle_and_reissue_evidence(
    source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None, new_ids: Mapping[str, str], max_document_bytes: int,
    *, reissue_audio_renders: bool = False,
) -> dict[str, object]:
    """Set a draft Score subtitle, or remove it by supplying None."""
    return _edit_draft_metadata_and_reissue_evidence(source, limits, subtitle, new_ids, max_document_bytes, target="score-subtitle",
                                                    reissue_audio_renders=reissue_audio_renders)


def _rewrite_draft_score_metadata(source, field, value, limit):
    song = _record(_record(parse_json(source))["song"])
    if song.get(field) == value:
        raise SdkError("SDK.INVALID_ARGUMENT", "Draft metadata must change to reissue evidence.")
    if value is None:
        return _remove_validated_nested_string(source, "song", "subtitle", limit)
    if field == "subtitle" and "subtitle" not in song:
        return _insert_validated_nested_string(source, "song", "title", "subtitle", value, limit)
    return _replace_validated_nested_string(source, "song", field, value, limit)


_RENDER_SCORE_EDIT_NAMESPACE = "org.ostf.render-score-edit"


def _rewrite_draft_score_edit_production(source, score_sha, field, history_id, path, history_sha, limit):
    production = _record(parse_json(source))
    model = _record(production.get("audioModel"))
    renders = _records(model.get("renders"))
    ready_plans = {item["id"] for item in _records(model.get("editPlans", [])) if item.get("state") == "ready"}
    provenance_namespaces = {"org.ostf.render-migration", _RENDER_SCORE_EDIT_NAMESPACE}
    if (not renders or "productionSha256" in production or _companion_needs_score_review("productionSession", production, allow_audio_model=True)
            or any(render.get("editPlanId") not in ready_plans
                   or _record(render.get("extensions", {})).keys() - provenance_namespaces for render in renders)):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Draft Score edit requires separate review of stored Audio Model renders in {path}.")
    pinned = _replace_validated_nested_string(source, "score", "sha256", score_sha, limit)
    occupied = {render["id"] for render in renders}
    sequence = 0
    updates = []
    for render in renders:
        sequence += 1
        new_id = f"score-edit-render-{history_sha}-{sequence}"
        while new_id in occupied:
            sequence += 1
            new_id = f"score-edit-render-{history_sha}-{sequence}"
        extensions = {"extensions": {_RENDER_SCORE_EDIT_NAMESPACE: {"version": "1.0.0", "data": {
            "sourceHistoryId": history_id, "productionPath": path, "renderId": render["id"],
            "scoreSha256": render["scoreSha256"], "field": field,
        }}}}
        updates.append(({"id": new_id, "scoreSha256": score_sha, "determinism": "stored-output-only"}, "id",
                        extensions if "extensions" not in render else {}, extensions if "extensions" in render else {}))
    return _rewrite_validated_object_array(pinned.copy_bytes(), "audioModel", "renders", updates, limit)


def replace_candidate_score_title(source: bytes | bytearray, limits: OstfpLimits, title: str):
    """Edit the Score title in a candidate OSTFP within the scoped metadata rewrite contract."""
    return _edit_draft_metadata_and_reissue_evidence(source, limits, title, {}, limits.max_expanded_bytes,
                                                     target="score-title", candidate=True)


def set_candidate_score_subtitle(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None):
    """Set a candidate Score subtitle, or remove it by supplying None."""
    return _edit_draft_metadata_and_reissue_evidence(source, limits, subtitle, {}, limits.max_expanded_bytes,
                                                     target="score-subtitle", candidate=True)


def _edit_draft_metadata_and_reissue_evidence(source, limits, value, new_ids, max_document_bytes, *, target,
                                             reissue_audio_renders=False, candidate=False, checkpoint_path=None):
    if target == "score-subtitle":
        if value is not None and not isinstance(value, str):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a subtitle string or null.")
    else:
        _string(value)
    if value is not None and re.search(r"[\ud800-\udfff]", value):
        raise SdkError("SDK.INVALID_ARGUMENT", "Draft metadata must use Unicode scalar values.")
    ids = dict(new_ids)
    inspect = inspect_native_ostfp_candidate if candidate else inspect_native_ostfp_draft
    project = inspect(source, limits)
    old_manifest = project.read_member("manifest.json").copy_bytes()
    # Scoped edits preserve untouched tokens. The package reader has already
    # checked round-trip precision when an embedded evidence subject needs it.
    manifest = _record(parse_json(old_manifest))
    score_edit = target in ("score-title", "score-subtitle")
    score_bytes = project.score.original.copy_bytes() if score_edit else None
    previous_subtitle = _record(_record(parse_json(score_bytes))["song"]).get("subtitle") if target == "score-subtitle" else None
    previous = {"manifest-title": manifest["title"], "score-title": project.score.title, "score-subtitle": previous_subtitle}.get(target)
    if target != "checkpoint" and previous == value:
        if not candidate or target == "manifest-title":
            raise SdkError("SDK.INVALID_ARGUMENT", "Draft metadata must change to reissue evidence.")
        if value is None:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Core subtitle edit requires an existing subtitle.")
        return {"original": project.original, "output": project.original, "reissued": (), "rebound": (),
                "renderHistoryId": None}
    documents = _records(manifest["documents"])
    if candidate and score_edit and any(doc["family"] == CANDIDATE_PACKAGE_EVIDENCE_FAMILY or doc["role"] == "distributedSession"
                         for doc in documents):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate Score metadata edit requires separate review of embedded evidence or prepared sessions.")
    evidence_family = CANDIDATE_PACKAGE_EVIDENCE_FAMILY if candidate else PACKAGE_EVIDENCE_FAMILY
    evidence = [doc for doc in documents if doc["family"] == evidence_family]
    if ids.keys() != {doc["role"] for doc in evidence}:
        raise SdkError("SDK.INVALID_ARGUMENT", "Supply a new ID for each embedded evidence role.")
    occupied = {doc["id"] for doc in documents}
    for identifier in ids.values():
        if not isinstance(identifier, str) or not identifier or identifier in occupied:
            raise SdkError("SDK.INVALID_ARGUMENT", "Evidence IDs must be new and unique.")
        occupied.add(identifier)
    limit = limits.max_expanded_bytes
    score = project.score.original
    updated = project.read_member("manifest.json")
    replacements = {}
    rebound = []
    render_history_id = render_history_path = None
    if target == "checkpoint":
        entry = {"id": value, "path": checkpoint_path, "kind": "project", "formatVersion": "2.0.0",
                 **project.original.identify().as_dict()}
        updated = (_insert_validated_nested_string(old_manifest, None, "packageVersion", "history", [entry], limit)
                   if "history" not in manifest else _append_validated_root_array_member(old_manifest, "history", entry, limit))
        manifest["history"] = [*_records(manifest.get("history", [])), entry]
    elif score_edit:
        field_name = "title" if target == "score-title" else "subtitle"
        if candidate:
            _require_candidate_metadata_extension_review(score_bytes)
        score = _rewrite_draft_score_metadata(score_bytes, field_name, value, limit)
        sha256 = score.identify().sha256
        updated = _replace_validated_nested_string(old_manifest, "score", "sha256", sha256, limit)
        _record(manifest["score"])["sha256"] = sha256
        companions = [(index, doc) for index, doc in enumerate(documents)
                      if doc["family"] != PACKAGE_EVIDENCE_FAMILY and doc["role"] != "supplement"]
        companions.sort(key=lambda entry: entry[1]["role"] != "productionSession")
        production_digest = None
        for index, doc in companions:
            role, path = doc["role"], doc["path"]
            before = project.read_member(path).copy_bytes()
            document = _record(parse_json(before))
            model = _record(document["audioModel"]) if role == "productionSession" and "audioModel" in document else {}
            if _companion_needs_score_review(role, document, allow_audio_model=True):
                raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Draft Score edit requires separate review for {path}.")
            renders = _records(model.get("renders", []))
            if renders:
                if reissue_audio_renders is not True:
                    raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Draft Score edit requires separate review of stored Audio Model renders in {path}.")
                entries = _records(manifest.get("history", []))
                history_ids = {entry["id"] for entry in entries}
                member_keys = {zip_path_key(member) for member in project.member_paths}
                suffix = 0
                render_history_id, render_history_path = "score-edit", "history/score-edit.ostfp"
                while render_history_id in history_ids or zip_path_key(render_history_path) in member_keys:
                    suffix += 1
                    render_history_id = f"score-edit-{suffix}"
                    render_history_path = f"history/{render_history_id}.ostfp"
                original_identity = project.original.identify()
                after = _rewrite_draft_score_edit_production(before, sha256, field_name, render_history_id, path,
                                                             original_identity.sha256, limit)
                entry = {"id": render_history_id, "path": render_history_path, "kind": "project",
                         "formatVersion": "2.0.0-draft.1", **original_identity.as_dict()}
                if "history" in manifest:
                    updated = _append_validated_root_array_member(updated.copy_bytes(), "history", entry, limit)
                else:
                    updated = _insert_validated_nested_string(updated.copy_bytes(), None, "packageVersion", "history", [entry], limit)
                manifest["history"] = [*entries, entry]
            else:
                after = _replace_validated_nested_string(before, "score", "sha256", sha256, limit)
            if "productionSha256" in document:
                if production_digest is None:
                    raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing updated Production binding.")
                after = _replace_validated_nested_string(after.copy_bytes(), None, "productionSha256", production_digest, limit)
            digest = after.identify().sha256
            if role == "productionSession":
                production_digest = digest
            doc["sha256"] = digest
            updated = _replace_validated_nested_string(updated.copy_bytes(), "documents", "sha256", digest, limit, index=index)
            replacements[path] = after
            rebound.append(path)
    else:
        manifest["title"] = value
        updated = _replace_validated_nested_string(old_manifest, None, "title", value, limit)
    reissued = []
    for index, doc in enumerate(documents):
        if doc["family"] != evidence_family:
            continue
        role, path = doc["role"], doc["path"]
        identifier = ids[role]
        content = build_package_evidence(manifest, role, identifier)
        member = ByteSequence.capture(json.dumps(content, separators=(",", ":")).encode(), max_document_bytes)
        identity = member.identify()
        updated = _replace_validated_nested_string(updated.copy_bytes(), "documents", "id", identifier, limit, index=index)
        updated = _replace_validated_nested_string(updated.copy_bytes(), "documents", "sha256", identity.sha256, limit, index=index)
        replacements[path] = member
        reissued.append({"role": role, "path": path, "oldId": doc["id"], "id": identifier,
                         "identity": identity.as_dict(), "original": project.read_member(path)})
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(path, replacements[path] if path in replacements else project.read_member(path))
                for path in project.member_paths if path not in reserved]
    if render_history_path is not None:
        trailing.append((render_history_path, project.original))
    if target == "checkpoint":
        trailing.append((checkpoint_path, project.original))
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated, score, trailing, limits)
    inspection = inspect(output.copy_bytes(), limits)
    return {"original": project.original, "output": inspection.original, "reissued": tuple(reissued), "rebound": tuple(rebound),
            "renderHistoryId": render_history_id}


def inspect_native_ostfp_candidate(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection:
    """Open the M5 candidate package within the scoped companion contract."""
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    return _inspect_ostfp_members(original, read_zip(original, limits), "6.0.0")


def inspect_edition_ostfp(
    source: bytes | bytearray, limits: OstfpLimits, *,
    external_assets: Mapping[str, bytes | bytearray] | None = None,
) -> OstfpInspection:
    """Inspect OSTFP 2.0.0 with optional host-authorized, digest-pinned external bytes."""
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    return _inspect_edition_ostfp_for_validation(original, limits, external_assets=external_assets)


def _inspect_edition_ostfp_for_validation(original: ByteSequence, limits: OstfpLimits,
                                         report_member: Callable[[str | None, ByteSequence | None], None] | None = None,
                                         external_assets: Mapping[str, bytes | bytearray] | None = None, *,
                                         external_findings: list[_ExternalAssetError] | None = None,
                                         report_versions: Callable[[str, str], None] | None = None,
                                         report_score: Callable[[str, CoreInspection, str], None] | None = None) -> OstfpInspection:
    supplied = _capture_external_ostfp_assets(external_assets, limits)
    return _inspect_ostfp_members(original, read_zip(original, limits), "6.0.0",
                                  general_edition_reader=True, report_member=report_member, supplied_external=supplied,
                                  external_findings=external_findings, report_versions=report_versions,
                                  report_score=report_score)


def _capture_external_ostfp_assets(external_assets: Mapping[str, bytes | bytearray] | None,
                                   limits: OstfpLimits) -> dict[str, ByteSequence]:
    supplied: dict[str, ByteSequence] = {}
    remaining = limits.max_expanded_bytes
    for identifier, data in (external_assets or {}).items():
        if len(supplied) >= limits.max_members or len(data) > remaining:
            raise _ExternalAssetError("SDK.RESOURCE_LIMIT", "Supplied external assets exceed caller limits.",
                                      identifier, "/externalAssets")
        supplied[identifier] = ByteSequence.capture(data, remaining)
        remaining -= supplied[identifier].byte_length
    return supplied


def _open_draft_track_freeze_archive(source: bytes, limits: OstfpLimits,
                                     supplied_external: Mapping[str, ByteSequence] | None = None) -> OstfpInspection:
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    return _inspect_ostfp_members(original, read_zip(original, limits), "6.0.0", draft_track_freezes=True,
                                  supplied_external=supplied_external)


def _check_edition_companion(role: str, doc: dict, score_sha: str) -> None:
    if role == "distributedSession":
        common = "profile recordType sessionId documentId revisionId performancePlanId scoreSha256"
        _string(doc.get("sessionId"))
        if doc.get("recordType") == "snapshot":
            _closed(doc, role, common + " sessionStatus stateRevision authorityParticipantId participants",
                    "position committedPhrases commitmentWindow")
            participants = [_string(row.get("participantId")) for row in _records(doc["participants"])]
            if len(set(participants)) != len(participants) or _string(doc["authorityParticipantId"]) not in participants:
                raise _invalid("Session authority must identify one participant.")
        else:
            _closed(doc, role, common + " eventId baseStateRevision issuerParticipantId kind effectivePerformanceTick payload",
                    "resultStateRevision")
            _string(doc["eventId"])
            _string(doc["issuerParticipantId"])
            _record(doc["payload"])
        return
    common = "profile profileVersion id score resources"
    _identifier(doc.get("id"))
    if role == "reproducibility":
        _closed(doc, role, common, "productionSha256 environments processes claims observations extensions")
        return
    _closed(doc, role, common + " activeContextId contexts", "productionSha256 engines requests candidates adoptions extensions")
    active_id = _identifier(doc["activeContextId"])
    contexts = _records(doc["contexts"])
    ids = [_identifier(row.get("id")) for row in contexts]
    pin_error = "Invalid active Generation context or pin."
    if len(set(ids)) != len(ids):
        raise _invalid(pin_error, "/contexts")
    if active_id not in ids:
        raise _invalid(pin_error, "/activeContextId")
    index = ids.index(active_id)
    context = contexts[index]
    pointer = f"/contexts/{index}"
    if context.get("scoreSha256") != score_sha:
        raise _invalid(pin_error, f"{pointer}/scoreSha256")
    if "productionSha256" in doc and context.get("productionSha256") != doc["productionSha256"]:
        raise _invalid(pin_error, f"{pointer}/productionSha256")
    resource_id = _identifier(context.get("projectResourceId"))
    resource = next((row for row in _records(doc["resources"]) if row.get("id") == resource_id), None)
    if resource is None or resource.get("kind") != "snapshot-project" or resource.get("mediaType") != "application/vnd.ostf-project+zip":
        raise _invalid("Active Generation context requires a snapshot project resource.", f"{pointer}/projectResourceId")


def _inspect_ostfp_members(
    original: ByteSequence, members: dict[str, ByteSequence], score_version: str | None = "5.4.0",
    *, report_audio_diagnostic: Callable[[_DraftAudioModelError], None] | None = None,
    report_audio_deferred: Callable[[str, str, str, _DraftAudioModelError], None] | None = None,
    defer_reproducibility_graph: bool = False, general_edition_reader: bool = False, draft_track_freezes: bool = False,
    report_member: Callable[[str | None, ByteSequence | None], None] | None = None,
    supplied_external: Mapping[str, ByteSequence] | None = None,
    external_findings: list[_ExternalAssetError] | None = None,
    report_versions: Callable[[str, str], None] | None = None,
    report_score: Callable[[str, CoreInspection, str], None] | None = None,
) -> OstfpInspection:
    if report_member is not None:
        report_member("manifest.json", None)
    manifest_bytes = members["manifest.json"].copy_bytes()
    manifest = _record(parse_json(manifest_bytes))
    if report_versions is not None and manifest.get("packageFormat") == "OSTFP":
        descriptor = manifest.get("score")
        package = manifest.get("packageVersion")
        if isinstance(descriptor, dict) and descriptor.get("format") == "OSTF":
            score = descriptor.get("version")
            if isinstance(package, str) and package and isinstance(score, str) and score:
                report_versions(package, score)
    if score_version is None:
        if manifest.get("packageVersion") == "1.4.0":
            score_version = "5.4.0"
        elif manifest.get("packageVersion") == "2.0.0":
            score_version = "6.0.0"
        else:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTFP Manifest 1.4.0 or 2.0.0.", pointer="/packageVersion")
    candidate = score_version == "6.0.0"
    native = score_version != "5.4.0"
    package_version = "2.0.0" if candidate else "2.0.0-draft.1" if native else "1.4.0"
    if manifest.get("packageFormat") != "OSTFP" or manifest.get("packageVersion") != package_version:
        pointer = "/packageFormat" if manifest.get("packageFormat") != "OSTFP" else "/packageVersion"
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Expected OSTFP Manifest {package_version}.", pointer=pointer)
    _closed(manifest, "Manifest", "packageFormat packageVersion projectId title score documents assets bindings",
            "externalAssets metadata extensions history migration" if native else "externalAssets metadata extensions")
    for field_name in ("metadata", "extensions"):
        if field_name in manifest:
            _record(manifest[field_name])
    _identifier(manifest.get("projectId"))
    _string(manifest.get("title"))
    score_descriptor = _closed(manifest.get("score"), "Score descriptor", "path format version sha256")
    if score_descriptor.get("format") != "OSTF" or score_descriptor.get("version") != score_version:
        pointer = "/score/format" if score_descriptor.get("format") != "OSTF" else "/score/version"
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Expected a Core {score_version} Score.", pointer=pointer)

    declared = {"mimetype", "manifest.json"}

    def add_member(descriptor: dict[str, object], pointer: str,
                   target_id: str | None = None, *, check_size: bool = False) -> tuple[str, ByteSequence, str]:
        path = _string(descriptor.get("path"))
        sha256 = _digest(descriptor.get("sha256"))
        data = members.get(path)
        if data is None or path in declared:
            raise _MemberDeclarationError(path, pointer + "/path", target_id, duplicate=path in declared)
        declared.add(path)
        size = descriptor.get("sizeBytes")
        if (check_size and type(size) is float and 0 <= size <= MAX_SAFE_INTEGER
                and size.is_integer() and size != data.byte_length):
            if report_member is not None:
                report_member(path, None)
            raise _MemberIdentityError("Member byte length mismatch.", pointer + "/sizeBytes", target_id)
        if data.identify().sha256 != sha256:
            if report_member is not None:
                report_member(path, None)
            raise _MemberIdentityError("Member SHA-256 mismatch.", pointer + "/sha256", target_id)
        return path, data, sha256

    score_path, score_data, score_sha = add_member(score_descriptor, "/score")
    if report_member is not None:
        report_member(score_path, None)
    score_root = _record(parse_json(score_data.copy_bytes()))
    score = _inspect_core_value(score_data, score_root, score_version)
    if candidate:
        if "specialTracks" in score_root:
            _inspect_core_special_track_references(score_root)
        else:
            inspect_core_vocal_references(score_root)
        if "notation" in score_root:
            _inspect_notation(score_root)
    score_document = _record(score_root.get("document", {}))
    registries = {score_path: ("coreResource", _index_resources("coreResource", score_root.get("resources")))}
    if report_score is not None:
        report_score(score_path, score, score_sha)
    if report_member is not None:
        report_member(None, None)
    opaque = []
    required_opaque = []
    seen_roles: dict[str, str] = {}
    prepared_anchor: tuple[str, str, int] | None = None
    dependency_documents: list[tuple[str, str, dict[str, object]]] = []
    production_path = None
    production_document = None
    dsp_document = None
    dsp_location = None
    document_ids: set[str] = set()
    production_pins = []

    documents = _records(manifest.get("documents"))
    if native:
        active_roles = {*_DRAFT_COMPANION_VERSIONS, "distributedSession", "generation", "reproducibility"}
        declared_roles = set()
        for descriptor in documents:
            role = descriptor.get("role")
            if not isinstance(role, str) or role not in active_roles:
                continue
            if role in declared_roles:
                raise _invalid(f"Duplicate draft companion role: {role}.")
            declared_roles.add(role)
    for index, descriptor in enumerate(documents):
        _closed(descriptor, "Document descriptor", "id role path family version sha256", "required")
        identifier = _identifier(descriptor.get("id"))
        role = _string(descriptor.get("role"))
        family = _string(descriptor.get("family"))
        version = _string(descriptor.get("version"))
        required = descriptor.get("required", False)
        if identifier in document_ids or type(required) is not bool:
            raise _invalid("Duplicate document ID or invalid required flag.")
        document_ids.add(identifier)
        descriptor_pointer = f"/documents/{index}"
        path, data, sha256 = add_member(descriptor, descriptor_pointer, identifier)
        full = candidate and _EDITION_PROFILES.get(role) == (family, version)
        if full and not general_edition_reader:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "This operation does not support the declared companion profile.")
        if native and not full and role in ("generation", "reproducibility"):
            expected_family = CANDIDATE_PACKAGE_EVIDENCE_FAMILY if candidate else PACKAGE_EVIDENCE_FAMILY
            expected_version = CANDIDATE_PACKAGE_EVIDENCE_VERSION if candidate else PACKAGE_EVIDENCE_VERSION
            if role in seen_roles:
                raise _invalid("Invalid package evidence descriptor.")
            if family != expected_family or version != expected_version:
                field = "family" if family != expected_family else "version"
                raise _CompanionProfileError("Invalid package evidence descriptor.", "manifest.json",
                                             f"{descriptor_pointer}/{field}", identifier)
            verify_package_evidence_member(_record(parse_json(manifest_bytes, require_number_round_trip=True)), role, identifier, data)
            seen_roles[role] = sha256
            continue
        if native and not full and role == "distributedSession":
            from ._native_session import (_PREPARED_SESSION_CANDIDATE_FAMILY, _PREPARED_SESSION_CANDIDATE_VERSION,
                                          _inspect_bound_candidate_session_snapshot, _inspect_bound_draft_session_snapshot)

            expected_family = _PREPARED_SESSION_CANDIDATE_FAMILY if candidate else "OSTF-Draft-Distributed-Session"
            expected_version = _PREPARED_SESSION_CANDIDATE_VERSION if candidate else "0.1.0-draft.1"
            if role in seen_roles:
                raise _invalid("Invalid prepared Distributed Session descriptor.")
            if family != expected_family or version != expected_version:
                field = "family" if family != expected_family else "version"
                raise _CompanionProfileError("Invalid prepared Distributed Session descriptor.", "manifest.json",
                                             f"{descriptor_pointer}/{field}", identifier)
            inspect_snapshot = _inspect_bound_candidate_session_snapshot if candidate else _inspect_bound_draft_session_snapshot
            snapshot = inspect_snapshot(score_data, data)
            plan_id = snapshot.binding["performancePlanId"]
            visit_id = snapshot.binding["visitId"]
            anchor_index = next(index for index, visit in enumerate(snapshot.visits) if visit["visitId"] == visit_id)
            prepared_anchor = (plan_id, visit_id, anchor_index)
            seen_roles[role] = sha256
            continue
        draft_version = _DRAFT_COMPANION_VERSIONS.get(role)
        may_preserve = (candidate and general_edition_reader and role in ("supplement", "metadata")
                        and family not in _RESERVED_SUPPLEMENT_FAMILIES
                        and not family.startswith("OSTF-Distributed-Session-"))
        if native and draft_version is None and not full and not may_preserve and not (
            role == "supplement" and family == _DRAFT_AUTHORED_DSP_EXAMPLE and version == "1.0.0"
            and not required and _is_draft_authored_dsp_example(data)
        ):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported draft-1 companion role.")
        profile = _ACTIVE.get(role)
        if profile is None:
            if (role not in ("supplement", "metadata") or family in _ACTIVE_FAMILIES
                    or re.fullmatch(r"OSTF-Distributed-Session-0\.[2-7]", family)):
                raise _invalid("Invalid companion role.")
            supplement = _SUPPLEMENTS.get(family)
            if supplement is not None:
                family_key, version_key, versions = supplement
                if role != "supplement" or version not in versions:
                    field = "role" if role != "supplement" else "version"
                    raise _CompanionProfileError("Invalid recognized supplement role or version.", "manifest.json",
                                                 f"{descriptor_pointer}/{field}", identifier)
                doc = _record(parse_json(data.copy_bytes()))
                if doc.get(family_key) != family or doc.get(version_key) != version:
                    field = family_key if doc.get(family_key) != family else version_key
                    raise _CompanionProfileError("Recognized supplement discriminator disagrees with Manifest.",
                                                 path, f"/{field}", identifier)
            opaque.append(path)
            if required:
                required_opaque.append(path)
            continue

        expected_family, baseline_version, resource_kind = profile
        expected_version = draft_version if native else baseline_version
        if candidate and draft_version is not None:
            expected_version = draft_version.removesuffix("-draft.1")
        if role in seen_roles:
            raise _invalid("Invalid companion family, version or role.")
        if not full and (family != expected_family or version != expected_version):
            field = "family" if family != expected_family else "version"
            raise _CompanionProfileError("Invalid companion family, version or role.", "manifest.json",
                                         f"{descriptor_pointer}/{field}", identifier)
        seen_roles[role] = sha256
        doc = _record(parse_json(data.copy_bytes()))
        if doc.get("profile") != family:
            raise _CompanionProfileError("Companion profile disagrees with Manifest.", path, "/profile", identifier)
        if role != "distributedSession" and doc.get("profileVersion") != version:
            raise _CompanionProfileError("Companion version disagrees with Manifest.", path, "/profileVersion", identifier)
        if native and role == "dsp":
            alternatives = doc.get("renderAlternatives", [])
            if not isinstance(alternatives, list):
                raise _CompanionProfileError("Expected a retained render alternatives array.", path,
                                             "/renderAlternatives", identifier)
            for index, alternative in enumerate(alternatives):
                if not isinstance(alternative, dict):
                    raise _CompanionProfileError("Expected a retained render alternative object.", path,
                                                 f"/renderAlternatives/{index}", identifier)
        if full:
            try:
                _check_edition_companion(role, doc, score_sha)
            except SdkError:
                if report_member is not None:
                    report_member(path, None)
                raise
        if native and not full:
            try:
                _validate_draft_companion_shape(role, doc, score_root, draft_track_freezes=candidate and draft_track_freezes)
            except SdkError:
                if report_member is not None:
                    report_member(path, None)
                raise
            if _companion_needs_score_review(role, doc, draft_migration=True, allow_audio_model=True,
                                             allow_opaque_host_extensions=candidate):
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Draft-1 companion requires separate review.")
        if role == "distributedSession":
            plan_id = _string(doc.get("performancePlanId"))
            if (doc.get("scoreSha256") != score_sha or doc.get("recordType") not in ("snapshot", "event")
                    or _string(doc.get("documentId")) != score_document.get("id")
                    or _string(doc.get("revisionId")) != score_document.get("revisionId")
                    or sum(plan.get("id") == plan_id
                           for plan in _records(score_root.get("performancePlans"))) != 1):
                raise _invalid("Distributed companion Score pin or record type is invalid.")
        else:
            pin = _record(doc.get("score"))
            if pin.get("formatVersion") != score.version:
                raise _CompanionProfileError("Companion Score pin version disagrees with actual Score.",
                                             path, "/score/formatVersion", identifier)
            if pin.get("sha256") != score_sha:
                raise _CompanionProfileError("Companion version or Score pin disagrees with actual Score.",
                                             path, "/score/sha256", identifier)
            for field, target in (("documentId", "id"), ("revisionId", "revisionId")):
                if field not in pin:
                    continue
                value = pin[field]
                if not isinstance(value, str) or not value:
                    raise _CompanionProfileError("Expected a nonempty string.", path, f"/score/{field}", identifier)
                if value != score_document.get(target):
                    raise _CompanionProfileError("Companion Score identity disagrees with actual Score.",
                                                 path, f"/score/{field}", identifier)
            if "productionSha256" in doc:
                production_pins.append((path, identifier, doc["productionSha256"]))
        if role == "productionSession":
            production_path = path
            production_document = doc
        if role == "dsp":
            dsp_document = doc
            dsp_location = path, identifier
        if role in ("expression", "dsp"):
            dependency_documents.append((path, role, doc))
        if resource_kind is not None:
            values = doc.get("assets", []) if role == "productionSession" else doc.get("resources")
            try:
                registries[path] = (resource_kind, _index_resources(resource_kind, values, defer_reproducibility_graph))
            except SdkError:
                if full and resource_kind == "reproducibilityResource" and report_member is not None:
                    report_member(path, data)
                raise
    for path, identifier, pin in production_pins:
        if not isinstance(pin, str) or pin != seen_roles.get("productionSession"):
            raise _CompanionProfileError("Companion Production pin disagrees with actual Production bytes.",
                                         path, "/productionSha256", identifier)

    assets: dict[str, tuple[ByteSequence, dict[str, object]]] = {}
    for index, descriptor in enumerate(_records(manifest.get("assets"))):
        _closed(descriptor, "Asset descriptor", "id path purpose sha256 mediaType sizeBytes", "license copyright")
        if any(field in descriptor and not isinstance(descriptor[field], str) for field in ("license", "copyright")):
            raise _invalid("Asset rights notices must be strings.")
        identifier = _identifier(descriptor.get("id"))
        _, data, _ = add_member(descriptor, f"/assets/{index}", identifier, check_size=True)
        size = descriptor.get("sizeBytes")
        if (identifier in assets or type(size) is not float or size != data.byte_length
                or _string(descriptor.get("purpose")) not in _PURPOSES
                or len(_string(descriptor.get("mediaType"))) < 3):
            raise _invalid("Invalid asset ID, size, purpose or media type.")
        assets[identifier] = data, descriptor
    history = validate_native_ostfp_history(manifest, members, tuple(declared)) if native else None
    if len(declared) + (len(history.entries) if history is not None else 0) != len(members):
        raise _invalid("Undeclared ZIP member.")
    if history is not None:
        possible_self = [entry for entry in history.entries if entry.byte_length == original.byte_length]
        if possible_self:
            outer = original.identify()
            if any(entry.sha256 == outer.sha256 for entry in possible_self):
                raise _invalid("History contains the outer ZIP identity.")

    external_ids: set[str] = set()
    unresolved_external: list[str] = []
    supplied_external = supplied_external or {}
    verified_external: dict[str, ByteSequence] = {}
    external_locations: dict[str, str] = {}

    def reject_external(code: str, cause: str, asset_id: str, pointer: str) -> None:
        error = _ExternalAssetError(code, cause, asset_id, pointer)
        if external_findings is None:
            raise error
        external_findings.append(error)

    for index, descriptor in enumerate(_records(manifest.get("externalAssets", []))):
        if external_findings is None:
            _closed(descriptor, "External asset descriptor", "id uri purpose onMissing authorizationRequired", "sha256")
        else:
            _closed(descriptor, "External asset descriptor", "id uri purpose onMissing", "sha256 authorizationRequired")
        invalid_digest = False
        if "sha256" in descriptor:
            try:
                _digest(descriptor["sha256"])
            except SdkError:
                if external_findings is None:
                    raise
                invalid_digest = True
        identifier = _identifier(descriptor.get("id"))
        on_missing = descriptor.get("onMissing")
        authorized_declaration = descriptor.get("authorizationRequired") is True
        embedded_collision = identifier in assets
        duplicate = identifier in external_ids
        if ((external_findings is None and (embedded_collision or duplicate or not authorized_declaration))
                or not _string(descriptor.get("uri")).startswith("https://") or on_missing not in ("warn", "fail")):
            raise _invalid("Invalid external asset descriptor.")
        _string(descriptor.get("purpose"))
        external_ids.add(identifier)
        pointer = f"/externalAssets/{index}"
        external_locations[identifier] = pointer
        if embedded_collision or duplicate:
            cause = ("External asset ID conflicts with an embedded asset ID." if embedded_collision
                     else "External asset ID is declared more than once.")
            reject_external("SDK.INVALID_MANIFEST", cause, identifier, f"{pointer}/id")
            continue
        if not authorized_declaration:
            reject_external("SDK.INVALID_MANIFEST", "External asset must require explicit host authorization.",
                            identifier, f"{pointer}/authorizationRequired")
            continue
        if invalid_digest:
            reject_external("SDK.INVALID_MANIFEST", "External asset SHA-256 must be 64 lowercase hexadecimal characters.",
                            identifier, f"{pointer}/sha256")
            continue
        if identifier in supplied_external:
            declared = descriptor.get("sha256")
            if declared is None:
                reject_external("SDK.UNRESOLVED_RESOURCE", "External asset lacks a declared SHA-256.",
                                identifier, f"{pointer}/sha256")
            elif supplied_external[identifier].identify().sha256 != declared:
                reject_external("SDK.STALE_ARTIFACT", "Supplied external asset does not match its declared SHA-256.",
                                identifier, f"{pointer}/sha256")
            else:
                verified_external[identifier] = supplied_external[identifier]
        elif on_missing == "fail":
            reject_external("SDK.UNRESOLVED_RESOURCE", "Required external asset was not supplied.", identifier, pointer)
        else:
            unresolved_external.append(identifier)
    for identifier in supplied_external:
        if identifier not in external_ids:
            reject_external("SDK.UNRESOLVED_RESOURCE", "Expected a declared external asset ID.", identifier, "/externalAssets")
    if external_findings:
        raise external_findings[0]

    def resolve_external_asset(asset_id: str) -> ByteSequence:
        if not isinstance(asset_id, str) or not asset_id:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a Manifest external asset ID.", pointer="/externalAssets")
        if asset_id not in verified_external:
            raise _ExternalAssetError("SDK.UNRESOLVED_RESOURCE", "No verified snapshot for this external asset.",
                                      asset_id, external_locations.get(asset_id, "/externalAssets"))
        return verified_external[asset_id]

    bindings: dict[tuple[str, str, str], ByteSequence] = {}
    for index, binding in enumerate(_records(manifest.get("bindings"))):
        _closed(binding, "Binding", "documentPath resourceId assetId resourceKind")
        document_path = _string(binding.get("documentPath"))
        resource_kind = _string(binding.get("resourceKind"))
        resource_id = _identifier(binding.get("resourceId"))
        asset = assets.get(_identifier(binding.get("assetId")))
        registry = registries.get(document_path)
        key = (document_path, resource_kind, resource_id)
        if asset is None:
            raise _ManifestBindingError(resource_id, index, "Binding asset ID is not declared.")
        if registry is None:
            raise _ManifestBindingError(resource_id, index, "Binding document has no declared resource registry.")
        if key in bindings:
            raise _ManifestBindingError(resource_id, index, "Binding resource is declared more than once for this document and kind.")
        if registry[0] != resource_kind:
            raise _ManifestBindingError(resource_id, index, "Binding resource kind disagrees with the document registry.")
        resource = registry[1].get(resource_id)
        data, descriptor = asset
        if resource is None or not _matches_asset_declaration(resource, descriptor, data.byte_length):
            raise _ManifestBindingError(resource_id, index, "Binding resource disagrees with the packaged asset.")
        bindings[key] = data
    if native:
        for identifier in inspect_interchange(score_root):
            if (score_path, "coreResource", identifier) not in bindings:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Preserved Interchange resource is not packaged: {identifier}.")
    if (native or report_audio_diagnostic is not None) and production_document is not None and "audioModel" in production_document and production_path is not None:
        try:
            _inspect_draft_audio_model(production_document, registries[production_path][1],
                                       lambda key: bindings.get((production_path, "productionAsset", key)), score_root, score_sha,
                                       production_path, report_audio_diagnostic, report_audio_deferred, baseline=not native)
        except _DraftAudioModelError:
            raise
        except SdkError as error:
            raise _DraftAudioModelError(error.diagnostic.code, str(error), production_path, "/audioModel") from error

    dsp_graph_ids: dict[str, None] = {}
    resource_use_inspections = []
    for path, role, document in dependency_documents:
        for pointer, identifier, kind, expected, graph_id, metadata in _resource_uses(role, document, dsp_graph_ids):
            production = kind == "productionAsset"
            target = production_path if production else path
            descriptor = registries[target][1].get(identifier) if target is not None else None
            status: Literal["bound", "unbound", "undeclared", "wrong-kind", "missing-production", "missing-production-pin"]
            if target is None:
                status = "missing-production"
            elif descriptor is None:
                status = "undeclared"
            elif descriptor.get("purpose" if production else "kind") != expected:
                status = "wrong-kind"
            elif production and "productionSha256" not in document:
                status = "missing-production-pin"
            else:
                status = "bound" if (target, kind, identifier) in bindings else "unbound"
            issues = ()
            if descriptor is not None and descriptor.get("purpose" if production else "kind") == expected:
                issues = _inspect_use_metadata(metadata, descriptor)
            resource_use_inspections.append(
                OstfpResourceUseInspection(graph_id, issues, path, pointer, target, kind, identifier, status)
            )

    unbound_resources = tuple(
        UnboundOstfpResource(document_path, kind, resource_id)
        for document_path, (kind, resources) in registries.items()
        for resource_id in resources
        if (document_path, kind, resource_id) not in bindings
    )
    if native and production_document is not None and _has_unbound_draft_graphs(
        production_document, set(dsp_graph_ids), dsp_document is not None and "productionSha256" in dsp_document,
    ):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Draft Production device requires a bound Portable DSP graph.")
    if native:
        inspect_draft_entity_refs(score_root, production_document, packaged=True)
    routing_index = _index_production_routing(production_document) if production_document is not None else None
    production_routing = _inspect_production_routing(routing_index) if routing_index is not None else None
    playback = None
    stored_renderers = None
    if production_document is not None and routing_index is not None and production_path is not None:
        path = production_path
        resources = registries[path][1]

        def is_bound(asset_id: str) -> bool:
            return (path, "productionAsset", asset_id) in bindings

        playback = _inspect_playback(production_document, routing_index.channels, resources, is_bound, path)
        stored_renderers = _inspect_stored_renderers(routing_index, dsp_document, playback, resources, is_bound,
                                                    dsp_location[0] if dsp_location is not None else "")
    if native and dsp_document is not None and dsp_location is not None and not _has_supported_draft_renders(
        dsp_document, stored_renderers,
    ):
        _reject_draft_render_association(dsp_document, stored_renderers, *dsp_location)
    def inspect_visit(plan_id: str, visit_id: str, max_checks: int) -> OstfpAudioVisitInspection:
        if production_document is None or playback is None or production_path is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Audio Visit inspection requires Production.")
        plan, visit = _finite_visit(score_root, plan_id, visit_id)
        return _inspect_audio_visit(
            score_root, production_document, playback, plan, visit, max_checks, registries[production_path][1], score_data,
        )

    def inspect_live(group_id: str, manual: object, index: object, draw: object) -> OstfpLiveAudioInspection:
        if production_document is None or playback is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Live Audio Comp inspection requires Production.")
        return _resolve_live_audio_comp(production_document, playback, group_id, manual, index, draw)

    def inspect_automation(source_tick: int) -> tuple[OstfpAutomationValue, ...]:
        if production_document is None or routing_index is None or playback is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Automation inspection requires Production.")
        return _evaluate_production_automation(production_document, routing_index, playback, source_tick)

    def inspect_playback_at(source_tick: int) -> OstfpPlaybackAtInspection:
        if (production_document is None or playback is None or stored_renderers is None
                or routing_index is None or production_routing is None or production_path is None):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Playback inspection requires Production.")
        at = _resolve_playback_at(source_tick, production_document, routing_index, production_routing, playback, stored_renderers,
                                  dsp_document, resource_use_inspections, registries[production_path][1],
                                  lambda asset_id: (production_path, "productionAsset", asset_id) in bindings)
        if native:
            _validate_audio_model_playback_point(production_document, at)
        return at

    def inspect_visit_playback(plan_id: str, visit_id: str, visit_tick: int, max_checks: int) -> OstfpVisitPlaybackInspection:
        if (production_document is None or playback is None or stored_renderers is None
                or routing_index is None or production_routing is None or production_path is None):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Visit playback inspection requires Production.")
        if type(visit_tick) is not int:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe Visit-relative Tick.")
        assets = registries[production_path][1]
        plan, visit_record = _finite_visit(score_root, plan_id, visit_id)
        visit = _inspect_audio_visit(score_root, production_document, playback, plan, visit_record,
                                    max_checks, assets, score_data, visit_tick)
        segment_index, source_tick = _visit_point_at(visit.segments, visit_tick)
        at = _resolve_playback_at(source_tick, production_document, routing_index, production_routing,
                                  playback, stored_renderers, dsp_document, resource_use_inspections, assets,
                                  lambda asset_id: (production_path, "productionAsset", asset_id) in bindings,
                                  {slice_.region_id for slice_ in visit.slices})
        if native:
            _validate_audio_model_playback_point(production_document, at)
        score_tracks = _inspect_visit_score_tracks(score_root, plan, visit_record, routing_index, at, visit.segments, max_checks)
        fixed_events = _inspect_fixed_visit_events(score_root, score_tracks, visit.segments, segment_index, source_tick, max_checks, plan_id, visit_id)
        return OstfpVisitPlaybackInspection(fixed_events, score_tracks, visit_tick, segment_index, visit, at)

    def validate_visit_audio_model(plan_id, visit_id, max_checks, max_intervals):
        if type(max_intervals) is not int or not 1 <= max_intervals <= MAX_SAFE_INTEGER:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a positive Visit interval limit.")
        if not native or production_document is None or "audioModel" not in production_document:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Audio Model validation requires draft Production.")
        visit = inspect_visit(plan_id, visit_id, max_checks)
        model = _record(production_document.get("audioModel"))
        participants = {key for render in _records(model.get("renders", []))
                        for field in ("coveredAudioRegionIds", "outputAudioRegionIds")
                        for key in render[field]}
        mute_points = {_record(lane["target"])["audioRegionId"]: _records(lane["points"])
                       for lane in _audio_region_mute_lanes(production_document)}
        boundaries = set()
        boundary_checks = 0

        def add_boundary(tick):
            boundaries.add(tick)
            if len(boundaries) > max_intervals:
                raise SdkError("SDK.RESOURCE_LIMIT", "Visit interval limit exceeded.")

        for segment in visit.segments:
            add_boundary(segment.visit_start_tick)
        for region in _records(production_document.get("audioRegions", [])):
            if region["id"] not in participants:
                continue
            start, end = _visit_tick_range(region["startTick"], region["durationTicks"])
            for segment in visit.segments:
                boundary_checks += 1
                if boundary_checks > max_checks:
                    raise SdkError("SDK.RESOURCE_LIMIT", "Visit boundary work limit exceeded.")
                for tick in (start, end):
                    if segment.source_start_tick < tick < segment.source_end_tick:
                        add_boundary(segment.visit_start_tick + tick - segment.source_start_tick)
                for point in mute_points.get(region["id"], []):
                    boundary_checks += 1
                    if boundary_checks > max_checks:
                        raise SdkError("SDK.RESOURCE_LIMIT", "Visit boundary work limit exceeded.")
                    tick = point.get("atTick")
                    if not _integer_in(tick, 0, MAX_SAFE_INTEGER):
                        raise _invalid("Invalid Region mute automation Tick.")
                    if start < tick < end and segment.source_start_tick < tick < segment.source_end_tick:
                        add_boundary(segment.visit_start_tick + int(tick) - segment.source_start_tick)
        visit_end_tick = visit.segments[-1].visit_end_tick
        ticks = sorted(boundaries)
        for start_tick, end_tick in zip(ticks, [*ticks[1:], visit_end_tick]):
            try:
                inspect_visit_playback(plan_id, visit_id, start_tick, max_checks)
            except AudioModelPlaybackError as error:
                raise AudioModelPlaybackError(error.reason, error.render_id, error.edit_plan_id, error.source_tick,
                                              (plan_id, visit_id, start_tick, end_tick)) from error
        return len(boundaries), visit_end_tick

    def inspect_audio_visit_overrides(max_checks: int, include_saved_selection: bool) -> tuple[OstfpAudioSelectionDiagnostic, ...]:
        if type(max_checks) is not int or not 0 <= max_checks <= MAX_SAFE_INTEGER:
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid Audio Visit override check limit.")
        if production_document is None or production_path is None:
            return ()
        document_path = production_path
        diagnostics: list[OstfpAudioSelectionDiagnostic] = []
        ranges: dict[tuple[str, str], list[tuple[int, int]]] = {}
        checks = 0

        def spend() -> None:
            nonlocal checks
            if checks >= max_checks:
                raise SdkError("SDK.RESOURCE_LIMIT", "Audio Visit override validation limit exceeded.")
            checks += 1

        check_anchor = _take_group_anchor_check(score_root, spend)
        for i, group in enumerate(_records(production_document.get("audioTakeGroups", []))):
            spend()
            entries = _records(group.get("visitSelections", []))
            if not entries and not include_saved_selection:
                continue
            comp_ids = set()
            for comp in _records(group.get("comps")):
                spend()
                comp_ids.add(_string(comp.get("id")))
            if include_saved_selection:
                def selection_audit(code: TakeSelectionDiagnosticCode | TakeGroupReferenceCode, pointer: str) -> None:
                    diagnostics.append(OstfpAudioSelectionDiagnostic(
                        code, document_path, f"/audioTakeGroups/{i}{pointer}", _string(group.get("id"))))

                check_anchor(group, None, selection_audit)
                _index_takes(group, spend, selection_audit)
                _inspect_saved_take_selection(group, comp_ids.__contains__, spend, selection_audit)
            if not entries:
                continue
            bounds = _visit_tick_range(group.get("startTick"), group.get("durationTicks"))

            def audit(code: VisitOverrideCode, index: int, field: str, subject_id: str) -> None:
                diagnostics.append(OstfpAudioSelectionDiagnostic(
                    code, document_path, f"/audioTakeGroups/{i}/visitSelections/{index}{field}", subject_id))

            _saved_visit_comp_overrides(score_root, group, bounds, ranges, spend, audit, comp_ids)
        if include_saved_selection:
            groups = _records(production_document.get("audioTakeGroups", []))
            regions = _records(production_document.get("audioRegions", []))

            def interval_audit(code: TakeIntervalCode, pointer: str) -> None:
                _, key, index, *_ = pointer.split("/")
                subject = (regions if key == "audioRegions" else groups)[int(index)]
                diagnostics.append(OstfpAudioSelectionDiagnostic(code, document_path, pointer, _string(subject.get("id"))))

            _audit_take_intervals(production_document, True, spend, interval_audit)
            region_index: dict[str, dict[str, object]] = {}
            region_positions: dict[str, int] = {}
            for i, region in enumerate(regions):
                spend()
                identifier = _string(region.get("id"))
                region_index[identifier] = region
                region_positions[identifier] = i
            assets = registries[document_path][1]
            managed: set[str] = set()
            if playback is not None:
                for row in playback.regions:
                    spend()
                    if row.selection not in ("ordinary", "muted"):
                        managed.add(row.id)
            asset_indices: dict[str, int] = {}
            for i, asset in enumerate(_records(production_document.get("assets", []))):
                spend()
                asset_indices[_string(asset.get("id"))] = i
            seen_pointers: set[str] = set()
            for i, region in enumerate(regions):
                spend()
                identifier = _string(region.get("id"))
                duration = region.get("durationTicks")
                if identifier not in managed or not isinstance(duration, float) or not _integer_in(duration, 1, MAX_SAFE_INTEGER):
                    continue
                issue = _audio_member_issue(region, assets, int(duration))
                if issue is None:
                    continue
                code, field, asset_id = issue
                asset_index = asset_indices.get(asset_id) if asset_id is not None else None
                pointer = f"/audioRegions/{i}/{field}" if asset_index is None else f"/assets/{asset_index}/frameCount"
                if pointer in seen_pointers:
                    continue
                seen_pointers.add(pointer)
                diagnostics.append(OstfpAudioSelectionDiagnostic(code, document_path, pointer, asset_id or identifier))
            for i, group in enumerate(groups):
                spend()
                takes = _index_takes(group, spend, lambda code, pointer: None)
                for j, comp in enumerate(_records(group.get("comps"))):
                    try:
                        spend()
                        bounds = _visit_tick_range(group.get("startTick"), group.get("durationTicks"))
                        crop_checks: list[OstfpAudioCropCheck] = []
                        _validate_audio_comp_maps(
                            {**group, "comps": [comp]}, bounds, takes, region_index, assets, spend, score_root, crop_checks, score_data)
                        for crop_check in crop_checks:
                            subject_id = crop_check.output_region_id
                            pointer = f"/audioRegions/{region_positions[subject_id]}"

                            def report(code: _AudioCropDiagnosticCode, field: str = "") -> None:
                                diagnostics.append(OstfpAudioSelectionDiagnostic(
                                    code, document_path, pointer + field, subject_id, crop_check))

                            if crop_check.status == "differs":
                                report("crop-phase-differs")
                            if crop_check.gain_status == "differs":
                                report("crop-gain-differs", "/gainDb")
                            if crop_check.fade_status == "differs":
                                report("crop-fade-differs")
                            if crop_check.fade_status == "unrepresentable":
                                report("crop-fade-unrepresentable")
                    except _AudioMemberMetadataError:
                        continue
                    except _AudioTransitionError as error:
                        diagnostics.append(OstfpAudioSelectionDiagnostic(
                            error.code, document_path, f"/audioTakeGroups/{i}/comps/{j}{error.pointer}",
                            _string(comp.get("id"))))
                    except SdkError as error:
                        if error.diagnostic.code != "SDK.INVALID_STRUCTURE":
                            raise
                        diagnostics.append(OstfpAudioSelectionDiagnostic(
                            "audio-comp-prerequisite", document_path, f"/audioTakeGroups/{i}/comps/{j}",
                            _string(comp.get("id"))))
        return tuple(diagnostics)

    states_by_device = None

    def inspect_production_device_chain(channel_id: str) -> tuple[OstfpProductionDeviceSlot, ...]:
        nonlocal states_by_device
        channel = routing_index.channels.get(channel_id) if routing_index is not None else None
        if channel is None or routing_index is None or production_path is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Production channel was not supplied.")
        if states_by_device is None:
            states_by_device = {state.device_id: state for state in stored_renderers.native_states} if stored_renderers else {}
        result = []
        for device_id in channel["deviceIds"]:
            device = routing_index.devices.get(device_id)
            if device is None or len(routing_index.slots.get(device_id, ())) != 1:
                raise _invalid("Unresolved or ambiguous Production device slot.")
            if not isinstance(device.get("enabled"), bool) or not isinstance(device.get("bypass"), bool):
                raise _invalid("Invalid Production device flags.")
            state = states_by_device.get(device_id)
            state_bytes = (bindings.get((production_path, "productionAsset", state.asset_id))
                           if state is not None and state.status == "bound" else None)
            plugin = MappingProxyType(dict(_record(device["plugin"]))) if "plugin" in device else None
            policy = device.get("onUnavailable")
            if "onUnavailable" in device and policy not in ("reportAndPreserve", "preserveAndBypass", "preserveAndSilence"):
                raise _invalid("Invalid Production device unavailability policy.")
            result.append(OstfpProductionDeviceSlot(device_id, _string(device.get("role")), device["enabled"],
                                                    device["bypass"], policy, plugin, state, state_bytes))
        return tuple(result)

    def inspect_production_sidechain(connection_id: str) -> OstfpProductionSidechain:
        if not isinstance(connection_id, str) or not connection_id:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a saved sidechain connection ID.")
        connection = routing_index.sidechains_by_id.get(connection_id) if routing_index is not None else None
        if connection is None or routing_index is None or production_routing is None or production_routing.cycle_status != "not-detected":
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The saved sidechain connection or its routing could not be resolved.")
        source_id = _string(connection["sourceChannelId"])
        target_id = _string(connection["targetDeviceId"])
        target, = routing_index.slots[target_id]
        source = routing_index.channels[source_id]
        source_channels = _audio_width(source.get("audioChannels"))
        source_gain, source_mute = source.get("gainDb"), source.get("mute")
        source_pan = source.get("pan")
        tap, gain = connection.get("tapPoint"), connection.get("gainDb")
        follow_mute, enabled = connection.get("followMute"), connection.get("enabled")
        if (source_channels is None or type(source_gain) not in (int, float) or not -120 <= source_gain <= 24
                or ("pan" in source and (type(source_pan) not in (int, float) or not -1 <= source_pan <= 1))
                or type(source_mute) is not bool or type(gain) not in (int, float) or not -120 <= gain <= 24
                or tap not in ("preFader", "postFader") or type(follow_mute) is not bool or type(enabled) is not bool):
            raise SdkError("SDK.INVALID_STRUCTURE", "The saved sidechain connection or its source controls are invalid.")
        return OstfpProductionSidechain(connection_id, source_id, source_channels, source_gain, source_mute,
                                      _string(target["id"]), target_id, _string(connection["targetPortId"]),
                                      tap, follow_mute, gain, enabled, source_pan=source_pan)

    def inspect_production_sidechains(device_id: str) -> tuple[OstfpProductionSidechain, ...]:
        if not isinstance(device_id, str) or not device_id:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a saved Production device ID.")
        if (routing_index is None or device_id not in routing_index.devices
                or production_routing is None or production_routing.cycle_status != "not-detected"):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Production device or its routing could not be resolved.")
        routes = routing_index.sidechains.get(device_id, ())
        return tuple(inspect_production_sidechain(_string(connection["id"])) for _, connection in routes)

    def inspect_native_sidechain_binding(connection_id, port):
        if (not isinstance(port, OstfpNativeSidechainPort)
                or not all(isinstance(value, str) and value for value in (connection_id, port.device_id, port.plugin_id, port.port_id))
                or port.format not in ("clap", "vst3", "au") or type(port.channels) is not int
                or not 1 <= port.channels <= 9007199254740991):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected a connection ID and a live native sidechain port observation.")
        if routing_index is None or production_routing is None or production_routing.cycle_status != "not-detected":
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The saved sidechain connection or its routing could not be resolved.")
        connection = routing_index.sidechains_by_id.get(connection_id)
        if connection is None or connection["targetDeviceId"] != port.device_id:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The saved sidechain connection or its routing could not be resolved.")
        device = routing_index.devices[port.device_id]
        plugin = _record(device["plugin"]) if "plugin" in device else {}
        if ((device.get("rendererSelection") != "native" and ("rendererSelection" in device or "portableDspGraphId" in device))
                or plugin.get("format") != port.format or plugin.get("pluginId") != port.plugin_id):
            return "device-mismatch"
        if connection["targetPortId"] != port.port_id:
            return "port-mismatch"
        source = routing_index.channels[_string(connection["sourceChannelId"])]
        if _audio_width(source.get("audioChannels")) != port.channels:
            return "width-mismatch"
        return "matched" if connection["enabled"] else "disabled"

    def fit_region_mapping(region_id: str, max_checks: int):
        if production_document is None or routing_index is None or production_path is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Fit Audio Region inspection requires Production.")
        for region in _records(production_document.get("audioRegions", [])):
            if max_checks <= 0:
                raise SdkError("SDK.RESOURCE_LIMIT", "Fit Audio Region check limit exceeded.")
            max_checks -= 1
            if region.get("id") != region_id:
                continue
            if region.get("playbackMode") != "fit":
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Fit Audio Region inspection requires fit playback.")
            start_tick, duration, pitch_policy = region.get("startTick"), region.get("durationTicks"), region.get("pitchPolicy")
            if (not _integer_in(start_tick, 0, MAX_SAFE_INTEGER)
                    or not _integer_in(duration, 1, MAX_SAFE_INTEGER - start_tick)
                    or pitch_policy not in ("followRate", "preserve")):
                raise _invalid("Invalid fit Audio Region timing or pitch policy.")
            channel_id, asset_id = _string(region.get("channelId")), _string(region.get("sourceAssetId"))
            asset = registries[production_path][1].get(asset_id)
            status = _audio_region_source_status(region, routing_index.channels.get(channel_id), asset,
                                                 (production_path, "productionAsset", asset_id) in bindings)
            if status == "source-frame-range":
                raise _invalid("The saved Audio Region crop exceeds its source.")
            if status != "bound":
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region requires an owning channel and a bound audio source.")
            start = int(start_tick)
            span = int(duration)

            def source_frame(tick: int | Fraction) -> OstfpFrameFraction:
                offset = tick - start
                if not 0 <= offset < span:
                    raise SdkError("SDK.INVALID_ARGUMENT", "Source Tick is outside the fit Audio Region.")
                phase = _fit_region_phase(region, offset)
                if phase.numerator.bit_length() > 4096 or phase.denominator.bit_length() > 4096:
                    raise SdkError("SDK.RESOURCE_LIMIT", "Fit Audio Region frame exceeds exact fraction precision.")
                return _crop_frame_fraction(phase)

            return channel_id, production_path, asset_id, pitch_policy, source_frame
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region could not be resolved.")

    def inspect_fit_audio_region_frame(region_id: str, source_tick: int, max_checks: int) -> OstfpFitAudioRegionFrame:
        if (not isinstance(region_id, str) or not region_id or type(source_tick) is not int
                or not 0 <= source_tick <= MAX_SAFE_INTEGER
                or type(max_checks) is not int or not 0 <= max_checks <= MAX_SAFE_INTEGER):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an Audio Region ID, a nonnegative Source Tick and a check limit.")
        channel_id, path, asset_id, pitch_policy, source_frame = fit_region_mapping(region_id, max_checks)
        return OstfpFitAudioRegionFrame(region_id, channel_id, path, asset_id, source_tick, source_frame(source_tick), pitch_policy)

    def inspect_fit_audio_region_frames(
        region_id: str, source_ticks: Sequence[int | tuple[int, int] | OstfpFrameFraction], max_checks: int,
    ) -> tuple[OstfpFrameFraction, ...]:
        if (not isinstance(region_id, str) or not region_id
                or not isinstance(source_ticks, Sequence) or isinstance(source_ticks, (str, bytes, bytearray))
                or type(max_checks) is not int or not 0 <= max_checks <= MAX_SAFE_INTEGER):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an Audio Region ID, Source Ticks and a check limit.")
        count = len(source_ticks)
        if count == 0:
            return ()
        if count > max_checks:
            raise SdkError("SDK.RESOURCE_LIMIT", "Fit Audio Region check limit exceeded.")
        ticks = [_parse_region_source_tick(source_ticks[index]) for index in range(count)]
        _, _, _, _, source_frame = fit_region_mapping(region_id, max_checks - count)
        return tuple(source_frame(tick) for tick in ticks)

    def native_region_crop(region):
        assert production_path is not None and routing_index is not None
        if region.get("playbackMode") != "native":
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Audio Region placement requires native playback.")
        channel_id, asset_id = _string(region.get("channelId")), _string(region.get("sourceAssetId"))
        asset = registries[production_path][1].get(asset_id)
        status = _audio_region_source_status(region, routing_index.channels.get(channel_id), asset,
                                            (production_path, "productionAsset", asset_id) in bindings)
        if status == "source-frame-range":
            raise _invalid("The saved Audio Region crop exceeds its source.")
        if status != "bound":
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region requires an owning channel and a bound audio source.")
        assert asset is not None
        rate, start_tick, duration = asset.get("sampleRateHz"), region.get("startTick"), region.get("durationTicks")
        if (not _integer_in(rate, 1, 768000) or not _integer_in(start_tick, 0, MAX_SAFE_INTEGER)
                or not _integer_in(duration, 1, MAX_SAFE_INTEGER - start_tick) or "pitchPolicy" in region):
            raise _invalid("Invalid native Audio Region timing or sample rate.")
        sample_rate = int(rate)
        start_tick = int(start_tick)
        end_tick = start_tick + int(duration)
        return (channel_id, asset_id, sample_rate, start_tick, end_tick,
                int(region["sourceStartFrame"]), int(region["sourceFrameCount"]))

    def inspect_native_audio_region_frames(
        region_id: str, source_ticks: Sequence[int | tuple[int, int] | OstfpFrameFraction], max_checks: int,
    ) -> tuple[OstfpFrameFraction | None, ...]:
        if (not isinstance(region_id, str) or not region_id
                or not isinstance(source_ticks, Sequence) or isinstance(source_ticks, (str, bytes, bytearray))
                or type(max_checks) is not int or not 0 <= max_checks <= MAX_SAFE_INTEGER):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an Audio Region ID, Source Ticks and a check limit.")
        count = len(source_ticks)
        if not count:
            return ()
        max_checks -= count
        if max_checks < 0:
            raise SdkError("SDK.RESOURCE_LIMIT", "Native Audio Region frame check limit exceeded.")
        ticks = [_parse_region_source_tick(source_ticks[index]) for index in range(count)]
        if production_document is None or routing_index is None or production_path is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Audio Region frame lookup requires Production.")

        def spend():
            nonlocal max_checks
            if max_checks <= 0:
                raise SdkError("SDK.RESOURCE_LIMIT", "Native Audio Region frame check limit exceeded.")
            max_checks -= 1

        for region in _records(production_document.get("audioRegions", [])):
            spend()
            if region.get("id") == region_id:
                break
        else:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region could not be resolved.")
        _, _, rate, start_tick, end_tick, source_start, source_count = native_region_crop(region)
        tempos = _placement_tempos(score_root, score.original, spend)
        tempo_at = lambda point: point[0]
        start_tempo = bisect_right(tempos, start_tick, key=tempo_at) - 1
        integrate = _integrate_sample_frames(tempos, score.ppq, rate, start_tempo, start_tick, source_start, spend)
        result: list[OstfpFrameFraction | None] = [None] * count
        ordered = sorted((int(tick), index) for index, tick in enumerate(ticks) if start_tick <= tick < end_tick)
        limit = source_start + source_count
        frames_per_tick = Fraction(60 * rate, score.ppq)
        for whole, index in ordered:
            base = integrate(whole)
            if base is None:
                raise SdkError("SDK.RESOURCE_LIMIT", "Native Audio Region frame exceeds exact fraction precision.")
            if base >= limit:
                break
            _, bpm = tempos[bisect_right(tempos, whole, key=tempo_at) - 1]
            phase = base + (ticks[index] - whole) * frames_per_tick / bpm
            if phase < limit:
                if phase.numerator.bit_length() > 4096 or phase.denominator.bit_length() > 4096:
                    raise SdkError("SDK.RESOURCE_LIMIT", "Native Audio Region frame exceeds exact fraction precision.")
                result[index] = _crop_frame_fraction(phase)
        return tuple(result)

    def inspect_native_audio_region_placements(
        region_ids: Sequence[str], max_checks: int,
    ) -> tuple[OstfpNativeAudioRegionPlacement, ...]:
        if (not isinstance(region_ids, Sequence) or isinstance(region_ids, (str, bytes, bytearray))
                or type(max_checks) is not int or not 0 <= max_checks <= MAX_SAFE_INTEGER):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected Audio Region IDs and a check limit.")
        ids = tuple(region_ids)
        if not all(isinstance(identifier, str) and identifier for identifier in ids):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonempty Audio Region IDs.")
        if not ids:
            return ()
        if production_document is None or routing_index is None or production_path is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Audio Region placement requires Production.")

        def spend():
            nonlocal max_checks
            if max_checks <= 0:
                raise SdkError("SDK.RESOURCE_LIMIT", "Audio Region placement check limit exceeded.")
            max_checks -= 1

        if len(ids) > max_checks:
            raise SdkError("SDK.RESOURCE_LIMIT", "Audio Region placement check limit exceeded.")
        missing = set(ids)
        requested = {}
        for row in _records(production_document.get("audioRegions", [])):
            spend()
            identifier = _string(row.get("id"))
            if identifier not in missing:
                continue
            requested[identifier] = row
            missing.remove(identifier)
            if not missing:
                break
        if missing:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region could not be resolved.")

        ticks_by_rate: dict[int, set[int]] = {}
        placements = {}
        for region_id in dict.fromkeys(ids):
            region = requested[region_id]
            crop = native_region_crop(region)
            _, _, sample_rate, start_tick, end_tick, _, _ = crop
            ticks_by_rate.setdefault(sample_rate, set()).update((start_tick, end_tick))
            placements[region_id] = crop
        tempos = _placement_tempos(score_root, score.original, spend)
        positions_by_rate = {
            rate: {position.source_tick: position for position in
                   _source_frame_positions(sorted(ticks), rate, score.ppq, tempos, spend)}
            for rate, ticks in ticks_by_rate.items()
        }
        resolved = {
            region_id: OstfpNativeAudioRegionPlacement(
                region_id, channel_id, production_path, asset_id, rate, source_start, source_count,
                positions_by_rate[rate][start_tick], positions_by_rate[rate][end_tick],
            )
            for region_id, (channel_id, asset_id, rate, start_tick, end_tick, source_start, source_count) in placements.items()
        }
        return tuple(resolved[region_id] for region_id in ids)

    def inspect_plan_source_ticks(plan_id, output_frames, sample_rate_hz, max_checks):
        return _map_plan_source_ticks(score_root, score.original, score.ppq, plan_id, output_frames, sample_rate_hz, max_checks)

    return OstfpInspection(
        stored_renderers,
        playback,
        production_routing,
        _inspect_portable_devices(routing_index, dsp_document, resource_use_inspections, draft_track_freezes),
        original, score, score_path, tuple(members), tuple(opaque), tuple(required_opaque),
        tuple(unresolved_external), unbound_resources, tuple(resource_use_inspections), tuple(dsp_graph_ids), MappingProxyType(members), MappingProxyType(bindings), inspect_visit, inspect_live, inspect_automation, inspect_playback_at, inspect_visit_playback,
        inspect_audio_visit_overrides, validate_visit_audio_model, inspect_production_device_chain,
        history=history,
        _prepared_anchor=prepared_anchor,
        _resolve_external_asset=resolve_external_asset,
        _inspect_production_sidechain=inspect_production_sidechain,
        _inspect_production_sidechains=inspect_production_sidechains,
        _inspect_native_sidechain_binding=inspect_native_sidechain_binding,
        _inspect_fit_audio_region_frame=inspect_fit_audio_region_frame,
        _inspect_plan_source_ticks=inspect_plan_source_ticks,
        _inspect_fit_audio_region_frames=inspect_fit_audio_region_frames,
        _inspect_native_audio_region_frames=inspect_native_audio_region_frames,
        _inspect_native_audio_region_placements=inspect_native_audio_region_placements,
    )



@dataclass(frozen=True, slots=True)
class OstfpAudioTakeGroupValidation:
    production_present: bool
    diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]
    scope: Literal["ostfp-audio-take-group-selection"] = field(default="ostfp-audio-take-group-selection", init=False)


@dataclass(frozen=True, slots=True)
class MigrationProfileDeclaration:
    role: str
    path: str
    family: str
    version: str
    sha256: str


@dataclass(frozen=True, slots=True)
class MigrationAssetDeclaration:
    id: str
    path: str
    sha256: str


@dataclass(frozen=True, slots=True)
class MigrationBlocker:
    code: str
    path: str | None = None
    id: str | None = None
    pointer: str | None = None
    diagnostic: Diagnostic | None = None


@dataclass(frozen=True, slots=True)
class OstfpMigrationSource:
    original: ByteSequence
    archive_identity: ArtifactIdentity
    package_version: str
    score_version: str
    member_paths: tuple[str, ...]
    profiles: tuple[MigrationProfileDeclaration, ...]
    assets: tuple[MigrationAssetDeclaration, ...]
    inventory_status: str
    package_diagnostic: Diagnostic | None
    inspection: OstfpInspection | None
    blockers: tuple[MigrationBlocker, ...]
    special_track_diagnostic: Diagnostic | None = None


def _declared_package_contents(manifest):
    score = _record(manifest.get("score"))
    package_version, score_version = _string(manifest.get("packageVersion")), _string(score.get("version"))
    if manifest.get("packageFormat") != "OSTFP" or score.get("format") != "OSTF":
        raise SdkError("SDK.INVALID_MANIFEST", "Expected an OSTFP manifest and OSTF Score declaration.")
    profiles = [MigrationProfileDeclaration("score", _string(score.get("path")), "OSTF", score_version, _digest(score.get("sha256")))]
    profiles.extend(MigrationProfileDeclaration(
        _string(entry.get("role")), _string(entry.get("path")), _string(entry.get("family")),
        _string(entry.get("version")), _digest(entry.get("sha256")),
    ) for entry in _records(manifest.get("documents")))
    assets = tuple(MigrationAssetDeclaration(
        _identifier(entry.get("id")), _string(entry.get("path")), _digest(entry.get("sha256")),
    ) for entry in _records(manifest.get("assets")))
    return package_version, score_version, profiles, assets


@dataclass(frozen=True, slots=True)
class OstfpDocumentBytes:
    original: ByteSequence
    package_version: str
    score_version: str
    declaration: MigrationProfileDeclaration
    member: ByteSequence
    scope: str = "declared-document-bytes"


def read_ostfp_document_bytes(source: bytes | bytearray, limits: OstfpLimits, path: str) -> OstfpDocumentBytes:
    """Read one uniquely declared Score or companion by its exact stored path and digest."""
    if not isinstance(path, str) or not path:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a document member path.")
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    members = read_zip(original, limits)
    manifest = _record(parse_json(members["manifest.json"].copy_bytes()))
    package_version, score_version, profiles, assets = _declared_package_contents(manifest)
    if (package_version, score_version) not in (
        ("1.4.0", "5.4.0"), ("2.0.0", "6.0.0"), ("2.0.0-draft.1", "6.0.0-draft.1"),
    ):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported OSTFP Manifest and Score version pair.")
    declaration = next((row for row in profiles if row.path == path), None)
    if declaration is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "No document declared at the requested path.")
    owners = ["mimetype", "manifest.json", *(row.path for row in profiles), *(row.path for row in assets),
              *(_string(row.get("path")) for row in _records(manifest.get("history", [])))]
    key = zip_path_key(path)
    if sum(zip_path_key(name) == key for name in owners) != 1:
        raise _invalid("Ambiguous document member declaration.")
    member = members.get(path)
    if member is None or member.identify().sha256 != declaration.sha256:
        raise _invalid("Missing document or SHA-256 mismatch.")
    return OstfpDocumentBytes(original, package_version, score_version, declaration, member)


def inspect_ostfp_migration_source(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationSource:
    """Inspect migration input without changing any original package bytes or version."""
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    members = read_zip(original, limits)
    manifest = _record(parse_json(members["manifest.json"].copy_bytes()))
    package_version, score_version, profiles, assets = _declared_package_contents(manifest)
    inspection = None
    diagnostic = None
    if (package_version, score_version) == ("1.4.0", "5.4.0"):
        try:
            inspection = _inspect_ostfp_members(original, members)
        except SdkError as error:
            if error.diagnostic.code not in ("SDK.UNRESOLVED_RESOURCE", "SDK.UNSUPPORTED_FORMAT"):
                raise
            diagnostic = error.diagnostic
    else:
        diagnostic = Diagnostic("SDK.UNSUPPORTED_FORMAT", "Only the Manifest 1.4.0 and Score 5.4.0 combination is verified.")
    blockers = [MigrationBlocker("package-inspection-incomplete")] if diagnostic is not None else []
    special_track_diagnostic = None
    if inspection is not None:
        score = _record(parse_json(inspection.score.original.copy_bytes()))
        blockers.extend(MigrationBlocker(row.code, path=inspection.score_path, pointer=row.pointer)
                        for row in _core_take_migration_blockers(score))
        try:
            if "specialTracks" in score:
                _inspect_core_special_track_references(score)
            else:
                inspect_core_vocal_references(score)
        except SdkError as error:
            if "specialTracks" in score:
                special_track_diagnostic = error.diagnostic
                blockers.append(MigrationBlocker("special-track-references-unverified", path=inspection.score_path,
                                                 pointer="/specialTracks", diagnostic=special_track_diagnostic))
            else:
                blockers.append(MigrationBlocker("vocal-references-unverified", path=inspection.score_path,
                                                 pointer=error.pointer, diagnostic=error.diagnostic))
        blockers.extend(MigrationBlocker("required-opaque-document", path=path) for path in inspection.required_opaque_document_paths)
        blockers.extend(MigrationBlocker("unresolved-external-asset", id=key) for key in inspection.unresolved_external_asset_ids)
        blockers.extend(MigrationBlocker("unresolved-resource-use", use.document_path, use.resource_id, use.source_pointer)
                        for use in inspection.resource_uses if use.status != "bound")
    blockers.append(MigrationBlocker("target-format-not-finalized"))
    return OstfpMigrationSource(
        original, original.identify(), package_version, score_version, tuple(members), tuple(profiles), assets,
        "declared-only" if inspection is None else "manifest-member-bindings", diagnostic, inspection, tuple(blockers),
        special_track_diagnostic,
    )


def validate_ostfp_audio_take_groups(
    source: bytes | bytearray, limits: OstfpLimits, max_checks: int = 100000,
) -> OstfpAudioTakeGroupValidation:
    """Report saved Production Audio Take Group selection diagnostics for an OSTFP package."""
    return _audio_take_group_diagnostics(inspect_ostfp(source, limits), max_checks)


def validate_candidate_audio_take_groups(
    source: bytes | bytearray, limits: OstfpLimits, max_checks: int = 100000,
) -> OstfpAudioTakeGroupValidation:
    """Report saved Production Audio Take Group selection diagnostics for a candidate OSTFP package."""
    return _audio_take_group_diagnostics(inspect_native_ostfp_candidate(source, limits), max_checks)


def _audio_take_group_diagnostics(inspection, max_checks):
    playback = inspection.playback
    saved = () if playback is None else playback.selection_diagnostics
    return OstfpAudioTakeGroupValidation(
        playback is not None, saved + inspection.inspect_audio_visit_override_diagnostics(max_checks, include_saved_selection=True))


@dataclass(frozen=True, slots=True)
class OstfpScoreTitleImpact:
    document_path: str
    pointer: str
    target_path: str
    kind: Literal["score-digest", "companion-digest", "production-digest"]
    current_sha256: str
    resulting_sha256: str | None = None


_ScoreEdit = TypeVar("_ScoreEdit", CoreTitleEditPreview, CoreSubtitleEditPreview, CoreSubtitlePresenceEditPreview)


@dataclass(frozen=True, slots=True)
class _OstfpScoreEditPreview(Generic[_ScoreEdit]):
    package_identity: ArtifactIdentity
    score_path: str
    score_edit: _ScoreEdit
    affected_bindings: tuple[OstfpScoreTitleImpact, ...]
    review_paths: tuple[str, ...]
    stored_zip32_byte_length: int | None = None
    stored_zip32_exceeds_limits: bool | None = None


@dataclass(frozen=True, slots=True)
class OstfpScoreTitleEditPreview(_OstfpScoreEditPreview[CoreTitleEditPreview]):
    """Preview for a Score title replacement."""


@dataclass(frozen=True, slots=True)
class OstfpScoreSubtitleEditPreview(_OstfpScoreEditPreview[CoreSubtitleEditPreview]):
    """Preview for a Score subtitle replacement."""


@dataclass(frozen=True, slots=True)
class OstfpScoreSubtitlePresenceEditPreview(_OstfpScoreEditPreview[CoreSubtitlePresenceEditPreview]):
    """Preview for adding or removing the Score subtitle."""


def _is_draft_authored_dsp_example(data: ByteSequence) -> bool:
    try:
        document = _record(parse_json(data.copy_bytes()))
    except SdkError:
        return False
    return (document.get("format") == _DRAFT_AUTHORED_DSP_EXAMPLE and document.get("version") == "1.0.0"
            and document.get("authorship") == "authored-fixture" and document.get("executed") is False
            and document.get("verificationPerformed") is False)


def _companion_needs_draft_migration_review(
    role: str, path: str, project: OstfpInspection, graph_ids: set[str], dsp_pinned: bool, reissue_audio_renders: bool = False,
    allowed_render_extension: str | None = None,
) -> bool:
    document = _record(parse_json(project.read_member(path).copy_bytes()))
    if _companion_needs_score_review(role, document, draft_migration=True, allow_audio_model=True):
        return True
    if role == "productionSession" and "audioModel" in document:
        def bound_bytes(identifier):
            try:
                return project.resolve_resource(path, "productionAsset", identifier)
            except SdkError as error:
                if error.diagnostic.code == "SDK.UNRESOLVED_RESOURCE":
                    return None
                raise

        try:
            audio = _record(document["audioModel"])
            renders = _records(audio.get("renders", []))
            if renders:
                if not reissue_audio_renders:
                    return True
                ready = {_identifier(plan.get("id")) for plan in _records(audio.get("editPlans", [])) if plan.get("state") == "ready"}
                if any(_identifier(render.get("editPlanId")) not in ready or
                       ("extensions" in render and (allowed_render_extension is None or
                        any(key != allowed_render_extension for key in _record(render["extensions"])))) for render in renders):
                    return True
            assets = {_identifier(asset.get("id")): asset for asset in _records(document.get("assets", []))}
            _inspect_draft_audio_model(document, assets, bound_bytes, _record(parse_json(project.score.original.copy_bytes())),
                                       _digest(_record(document.get("score")).get("sha256")), path)
        except SdkError:
            return True
    return ((role == "productionSession" and _has_unbound_draft_graphs(document, graph_ids, dsp_pinned))
            or (role == "dsp" and not _has_supported_draft_renders(document, project.stored_renderers)))


def _has_supported_draft_renders(document: dict[str, object], stored: OstfpStoredRenderersInspection | None) -> bool:
    renders = _records(document.get("renderAlternatives", []))
    return not renders or (stored is not None and len(stored.alternatives) == len(renders)
                           and all(item.get("relationship") == "unassessed" and item.get("basis") == "authored-fixture"
                                   for item in renders)
                           and all(item.asset_status == "bound" and not item.issues for item in stored.alternatives))


def _reject_draft_render_association(document: dict[str, object], stored: OstfpStoredRenderersInspection | None,
                                     path: str, document_id: str) -> NoReturn:
    code = "SDK.UNRESOLVED_RESOURCE"
    renders = _records(document.get("renderAlternatives", []))
    if "productionSha256" not in document and renders:
        raise _CompanionProfileError("Draft retained-render association requires separate review.",
                                     path, "/productionSha256", document_id, code=code)
    if stored is not None:
        for index, (render, alternative) in enumerate(zip(renders, stored.alternatives)):
            seen_regions: set[str] = set()
            for region_index, value in enumerate(render["regionIds"]):
                region = _string(value)
                pointer = f"/renderAlternatives/{index}/regionIds/{region_index}"
                if region in seen_regions:
                    raise _CompanionProfileError("Retained render lists the same Production audio Region more than once.",
                                                 path, pointer, alternative.id, code=code)
                seen_regions.add(region)
                if f"missing-region:{region}" in alternative.issues:
                    raise _CompanionProfileError("Retained render references a missing Production audio Region.",
                                                 path, pointer, alternative.id, code=code)
                if f"region-asset-mismatch:{region}" in alternative.issues:
                    raise _CompanionProfileError("Retained render Region refers to a different audio asset.",
                                                 path, pointer, alternative.id, code=code)
        reference_issues = (
            ("unknown-device", "/deviceId", "Retained render references a missing Production device."),
            ("unknown-graph", "/graphId", "Retained render references a missing Portable DSP graph."),
            ("unknown-source-channel", "/coverage/sourceChannelId",
             "Retained render references a missing Production source channel."),
            ("invalid-coverage-range", "/coverage", "Retained render coverage exceeds the supported Tick range."),
        )
        asset_causes = {
            "undeclared": "Retained render audio asset is not declared in Production.",
            "wrong-kind": "Retained render asset is not declared as an audio source.",
            "unbound": "Retained render audio asset has no Manifest binding.",
        }
        for index, alternative in enumerate(stored.alternatives):
            for issue, suffix, cause in reference_issues:
                if issue in alternative.issues:
                    raise _CompanionProfileError(cause, path, f"/renderAlternatives/{index}{suffix}",
                                                 alternative.id, code=code)
            cause = asset_causes.get(alternative.asset_status)
            if cause is not None:
                raise _CompanionProfileError(cause, path, f"/renderAlternatives/{index}/audioAssetId",
                                             alternative.id, code=code)
        for index, alternative in enumerate(stored.alternatives):
            pointer = f"/renderAlternatives/{index}"
            if alternative.relationship == "approximation":
                raise _CompanionProfileError("Retained render approximation requires separate review.",
                                             path, pointer + "/relationship", alternative.id, code=code)
            if alternative.basis == "author-declaration":
                raise _CompanionProfileError("Retained render author declaration requires separate review.",
                                             path, pointer + "/basis", alternative.id, code=code)
    raise SdkError(code, "Draft retained-render association requires separate review.")


def _has_unbound_draft_graphs(document: dict[str, object], graph_ids: set[str], dsp_pinned: bool) -> bool:
    return any("portableDspGraphId" in device and (not dsp_pinned or _string(device["portableDspGraphId"]) not in graph_ids)
               for device in _records(document.get("devices", [])))


def _companion_needs_score_review(role: str, document: dict[str, object], *, draft_migration: bool = False,
                                  allow_audio_model: bool = False, allow_opaque_host_extensions: bool = False) -> bool:
    if role == "productionSession":
        return ((not allow_audio_model and "audioModel" in document)
                or (not allow_opaque_host_extensions and bool(_records(document.get("hostExtensions", [])))))
    def needs_extension_review(value):
        return "extensions" in value and (not draft_migration or bool(_record(value["extensions"])))

    if role == "expression":
        if needs_extension_review(document):
            return True
        reports = _records(document.get("reports", []))
        return bool(reports) and (not draft_migration or not _supports_authored_expression_reports(document, reports))
    if role == "dsp":
        return (needs_extension_review(document) or (not draft_migration and bool(_records(document.get("renderAlternatives", []))))
                or any(needs_extension_review(graph) for graph in _records(document.get("graphs"))))
    return True


def _inspect_draft_audio_model(production, assets, bound_bytes, score, score_sha, production_path, report=None, report_deferred=None, *, baseline=False):
    def fail(pointer, message, code="SDK.INVALID_MANIFEST"):
        raise _DraftAudioModelError(code, message, production_path, pointer)

    def subset(pointer, message):
        fail(pointer, message, "SDK.UNSUPPORTED_FORMAT" if baseline else "SDK.INVALID_MANIFEST")

    @contextmanager
    def audit(pointer, invalidate=None):
        try:
            yield
        except _BlockedAudioModelDependency as error:
            if invalidate is not None:
                invalidate(error.failure, True)
        except SdkError as error:
            located = error if isinstance(error, _DraftAudioModelError) else _DraftAudioModelError(
                error.diagnostic.code, str(error), production_path, pointer)
            if report is None:
                if located is error:
                    raise
                raise located from error
            if invalidate is not None:
                invalidate(located, False)
            report(located)

    def require_dependency(invalid, identifier):
        if isinstance(identifier, str) and identifier in invalid:
            raise _BlockedAudioModelDependency(invalid[identifier])

    def remember(invalid, identifier):
        def invalidate(failure, blocked):
            invalid.setdefault(identifier, failure)
        return invalidate

    def check_lineage(lineage, failures, pointer, message, render_only_failures=None):
        children = {}
        for identifier, parents in lineage.items():
            for parent in parents:
                children.setdefault(parent, []).append(identifier)
        def propagate(rejected):
            unavailable = list(rejected)
            for identifier in unavailable:
                for child in children.get(identifier, []):
                    if child not in rejected:
                        rejected[child] = rejected[identifier]
                        unavailable.append(child)

        propagate(failures)
        if render_only_failures is not None:
            propagate(render_only_failures)
        pending = {identifier: parents for identifier, parents in lineage.items() if identifier not in failures}
        sorter = TopologicalSorter(pending)
        try:
            sorter.prepare()
        except CycleError as error:
            failure = _DraftAudioModelError("SDK.INVALID_MANIFEST", message, production_path, pointer)
            if report is None:
                raise failure from error
            report(failure)
            unresolved = set(pending)
            while sorter.is_active():
                ready = sorter.get_ready()
                sorter.done(*ready)
                unresolved.difference_update(ready)
            for identifier in unresolved:
                failures[identifier] = failure

    def predecessor_ids(value, entries, pointer, minimum):
        if (not isinstance(value, list) or len(value) < minimum
                or any(not isinstance(item, str) for item in value) or len(set(value)) != len(value)):
            fail(pointer, "Invalid Audio Model supersession list.")
        result = []
        for i, item in enumerate(value):
            identifier = _identifier(item)
            if identifier not in entries:
                fail(f"{pointer}/{i}", "Missing Audio Model supersession predecessor.", "SDK.UNRESOLVED_RESOURCE")
            result.append(identifier)
        return result

    def is_bound(identifier):
        return bound_bytes(identifier) is not None

    model = _closed(production["audioModel"], "Draft Audio Model", "id profileVersion sources",
                    "analyses hypotheses objects representations decompositions editPlans renders processors requirements extensions")
    _identifier(model.get("id"))
    if model["profileVersion"] != "1.0.0":
        fail("/audioModel/profileVersion", "Unsupported Audio Model profile.", "SDK.UNSUPPORTED_FORMAT")
    sources = {}
    invalid_sources = {}
    source_positions = {}
    lineage = {}
    source_rows = _records(model["sources"])
    if not source_rows:
        raise _invalid("Draft Audio Model requires a source.")
    for source_index, source in enumerate(source_rows):
        pointer = f"/audioModel/sources/{source_index}"
        identifier = _identifier(source.get("id"))
        if identifier in source_positions:
            fail(pointer + "/id", "Duplicate Audio Model source ID.")
        source_positions[identifier] = source_index
        with audit(pointer, remember(invalid_sources, identifier)):
            _closed(source, "Audio Model source", "id assetId assetSha256 role decoding", "decoder originalAssetId channelLabels derivedFromSourceIds extensions")
            asset_id = _identifier(source["assetId"])
            asset = assets.get(asset_id)
            if asset is None or asset.get("purpose") != "audioSource" or not is_bound(asset_id):
                fail(pointer + "/assetId", f"Unbound Audio Model source: {identifier}.", "SDK.UNRESOLVED_RESOURCE")
            if _digest(source["assetSha256"]) != asset.get("sha256"):
                fail(pointer + "/assetSha256", f"Audio Model source digest mismatch: {identifier}.", "SDK.STALE_ARTIFACT")
            if (not _integer_in(asset.get("frameCount"), 1, MAX_SAFE_INTEGER)
                    or not _integer_in(asset.get("audioChannels"), 1, 2) or not _integer_in(asset.get("sampleRateHz"), 1, 768000)
                    or source["role"] not in ("original", "analysis-proxy", "separated", "residual", "rendered", "generated")
                    or source["decoding"] not in ("pcm-container", "specified-decoder")):
                raise _invalid("Invalid Audio Model source.")
            if source["decoding"] == "specified-decoder":
                decoder = _record(source.get("decoder"))
                if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:/-]+", _string(decoder.get("id"))) is None:
                    raise _invalid("Invalid Audio Model decoder identity.")
                _string(decoder.get("version"))
            if "originalAssetId" in source and not is_bound(_identifier(source["originalAssetId"])):
                fail(pointer + "/originalAssetId", "Unbound Audio Model original asset.", "SDK.UNRESOLVED_RESOURCE")
            if "channelLabels" in source:
                labels = source["channelLabels"]
                if not isinstance(labels, list) or len(labels) != asset["audioChannels"] or any(not isinstance(label, str) or not label for label in labels):
                    raise _invalid("Audio Model channel labels disagree with source channels.")
            parents = source.get("derivedFromSourceIds", [])
            if not isinstance(parents, list) or ("derivedFromSourceIds" in source and not parents):
                raise _invalid("Invalid Audio Model source lineage.")
            parent_ids = tuple(_identifier(parent) for parent in parents)
            if len(set(parent_ids)) != len(parent_ids):
                raise _invalid("Invalid Audio Model source lineage.")
            lineage[identifier] = parent_ids
            sources[identifier] = (int(asset["frameCount"]), int(asset["audioChannels"]))
    for identifier, parents in lineage.items():
        for parent_index, parent in enumerate(parents):
            if parent not in source_positions and identifier not in invalid_sources:
                pointer = f"/audioModel/sources/{source_positions[identifier]}/derivedFromSourceIds/{parent_index}"
                with audit(pointer, remember(invalid_sources, identifier)):
                    fail(pointer, "Missing Audio Model source parent.")
    check_lineage(lineage, invalid_sources, "/audioModel/sources", "Cyclic Audio Model source lineage.")
    for identifier in invalid_sources:
        sources.pop(identifier, None)

    def inspect_range(value, pointer="/audioModel"):
        row = _closed(value, "Audio Model range", "sourceId startFrame frameCount", "channels extensions")
        require_dependency(invalid_sources, row["sourceId"])
        source = sources.get(_identifier(row["sourceId"]))
        if source is None:
            fail(pointer + "/sourceId", "Missing Audio Model range source.", "SDK.UNRESOLVED_RESOURCE")
        frames, channels = source
        if not _integer_in(row["startFrame"], 0, frames - 1):
            fail(pointer + "/startFrame", "Audio Model range exceeds its source.")
        if not _integer_in(row["frameCount"], 1, frames - int(row["startFrame"])):
            fail(pointer + "/frameCount", "Audio Model range exceeds its source.")
        if "channels" in row:
            selected = row["channels"]
            if (not isinstance(selected, list) or not selected or any(not _integer_in(channel, 0, channels - 1) for channel in selected)
                    or len(set(selected)) != len(selected)):
                fail(pointer + "/channels", "Audio Model range exceeds its source.")
        return row

    def index(value, name):
        result = {}
        for row in _records(value):
            identifier = _identifier(row.get("id"))
            if identifier in result:
                raise _invalid(f"Duplicate Audio Model {name} ID.")
            result[identifier] = row
        return result

    def references(value, entries, name, minimum=0):
        if not isinstance(value, list) or len(value) < minimum:
            raise _invalid(f"Invalid Audio Model {name} list.")
        identifiers = tuple(_identifier(item) for item in value)
        if len(set(identifiers)) != len(identifiers):
            raise _invalid(f"Invalid Audio Model {name} list.")
        for identifier in identifiers:
            if identifier not in entries:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", f"Missing Audio Model {name}: {identifier}.")
        return identifiers

    analyses = index(model.get("analyses", []), "analysis")
    hypotheses = index(model.get("hypotheses", []), "hypothesis")
    def check_engine(value):
        engine = _closed(value, "Audio Model engine", "id version",
                         "modelId modelVersion modelSha256 configurationSha256 configurationAssetId seed extensions")
        if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:/-]+", _string(engine["id"])) is None:
            raise _invalid("Invalid Audio Model engine ID.")
        _string(engine["version"])
        for key in ("modelId", "modelVersion"):
            if key in engine:
                _string(engine[key])
        if "modelSha256" in engine:
            _digest(engine["modelSha256"])
        if "seed" in engine and not _integer_in(engine["seed"], 0, MAX_SAFE_INTEGER):
            raise _invalid("Invalid Audio Model engine seed.")
        configuration_sha = _digest(engine["configurationSha256"]) if "configurationSha256" in engine else None
        if "configurationAssetId" not in engine:
            return None
        identifier = _identifier(engine["configurationAssetId"])
        if not is_bound(identifier):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Unbound Audio Model engine configuration.")
        if configuration_sha is not None and configuration_sha != assets[identifier].get("sha256"):
            raise SdkError("SDK.STALE_ARTIFACT", "Audio Model engine configuration digest mismatch.")
        return identifier

    def check_feature(value):
        feature = _string(value)
        if not any(separator in feature for separator in ".:/"):
            raise _invalid("Audio Model feature requires a namespace.")
        return feature

    actions = ("read", "preserve", "edit", "render", "export")
    domains = ("monophonic", "single-instrument-polyphonic", "multi-instrument-mixture", "unpitched")
    readable = {"audio.sources", "audio.analysis", "audio.objects", "audio.curves", "audio.stftMask", "audio.decomposition",
                "audio.pitch", "audio.gain", "audio.formant", "audio.warp", "audio.replace", "audio.reverse"}

    def enum_list(value, allowed):
        if (not isinstance(value, list) or not value or any(item not in allowed for item in value)
                or len(set(value)) != len(value)):
            raise _invalid("Invalid Audio Model capability enumeration.")
        return value

    def inspect_requirements(value):
        for requirement in _records(value):
            _closed(requirement, "Audio Model capability requirement", "feature version actions onUnsupported")
            feature, version = check_feature(requirement["feature"]), _string(requirement["version"])
            required_actions = enum_list(requirement["actions"], actions)
            policy = requirement["onUnsupported"]
            if policy not in ("reject", "preserve", "renderedFallback"):
                raise _invalid("Invalid Audio Model capability policy.")
            if "read" in required_actions and (version != "1.0.0" or feature not in readable) and policy != "preserve":
                raise SdkError("SDK.UNSUPPORTED_FORMAT", f"Unsupported Audio Model read capability: {feature} @ {version}.")

    inspect_requirements(model.get("requirements", []))
    for processor in _records(model.get("processors", [])):
        _closed(processor, "Audio Model processor", "engine features", "extensions")
        check_engine(processor["engine"])
        features = _records(processor["features"])
        if not features:
            raise _invalid("Audio Model processor has no features.")
        for feature in features:
            _closed(feature, "Audio Model processor feature", "feature version actions materialDomains", "extensions")
            check_feature(feature["feature"])
            _string(feature["version"])
            enum_list(feature["actions"], actions)
            enum_list(feature["materialDomains"], domains)

    def proxy_rational(value, minimum, pointer):
        row = _closed(value, "Audio Model proxy rational", "numerator denominator", "")
        numerator, denominator = row["numerator"], row["denominator"]
        if not _integer_in(numerator, minimum, MAX_SAFE_INTEGER) or not _integer_in(denominator, 1, MAX_SAFE_INTEGER):
            fail(pointer, "Invalid Audio Model proxy rational.")
        reduced = Fraction(int(numerator), int(denominator))
        if reduced.denominator != denominator:
            fail(pointer, "Unreduced Audio Model proxy rational.")
        return reduced

    source_rows_by_id = index(model["sources"], "source")

    def sample_rate(source_id):
        return assets[source_rows_by_id[source_id]["assetId"]]["sampleRateHz"]

    analysis_configurations = {}
    analysis_sources = {}
    invalid_analyses, invalid_analysis_proxies = {}, {}
    analysis_lineage = {}
    for analysis_index, analysis in enumerate(analyses.values()):
        analysis_key = _identifier(analysis["id"])
        with audit(f"/audioModel/analyses/{analysis_index}", remember(invalid_analyses, analysis_key)):
            analysis_lineage[analysis_key] = predecessor_ids(
                analysis.get("supersedesAnalysisIds", []), analyses, f"/audioModel/analyses/{analysis_index}/supersedesAnalysisIds", 0)
            inputs = _records(analysis.get("inputs"))
            configuration = check_engine(analysis.get("engine"))
            if configuration is not None:
                analysis_configurations[analysis["id"]] = configuration
            tasks = analysis.get("tasks")
            if (not inputs or not isinstance(tasks, list) or not tasks or any(not isinstance(task, str) for task in tasks)
                    or len(set(tasks)) != len(tasks) or analysis.get("status") not in ("complete", "partial", "failed")):
                raise _invalid("Invalid Audio Model analysis.")
            dependencies = {inspect_range(item, f"/audioModel/analyses/{analysis_index}/inputs/{i}")["sourceId"]
                            for i, item in enumerate(inputs)}
            for proxy_index, value in enumerate(_records(analysis.get("proxyMaps", []))):
                pointer = f"/audioModel/analyses/{analysis_index}/proxyMaps/{proxy_index}"
                with audit(pointer, remember(invalid_analysis_proxies, analysis_key)):
                    row = _closed(value, "Audio Model proxy map",
                                  "proxySourceId originalSourceId originalOffsetFrames originalFramesPerProxyFrame channelMatrix", "extensions")
                    proxy_id, original_id = _identifier(row["proxySourceId"]), _identifier(row["originalSourceId"])
                    require_dependency(invalid_sources, proxy_id)
                    require_dependency(invalid_sources, original_id)
                    if proxy_id not in sources or original_id not in sources:
                        fail(pointer + ("/proxySourceId" if proxy_id not in sources else "/originalSourceId"),
                             "Missing Audio Model proxy source.", "SDK.UNRESOLVED_RESOURCE")
                    if source_rows_by_id[proxy_id]["role"] != "analysis-proxy":
                        fail(pointer + "/proxySourceId", "Incoherent Audio Model proxy lineage.")
                    if original_id not in lineage[proxy_id]:
                        subset(pointer + "/originalSourceId", "Audio Model proxy needs a direct original-source parent for this check.")
                    proxy_frames, proxy_channels = sources[proxy_id]
                    original_frames, original_channels = sources[original_id]
                    offset = proxy_rational(row["originalOffsetFrames"], 0, pointer + "/originalOffsetFrames")
                    slope = proxy_rational(row["originalFramesPerProxyFrame"], 1, pointer + "/originalFramesPerProxyFrame")
                    if offset + (proxy_frames - 1) * slope >= original_frames:
                        subset(pointer, "Audio Model proxy map exceeds original source.")
                    matrix = row["channelMatrix"]
                    if (not isinstance(matrix, list) or len(matrix) != proxy_channels
                            or any(not isinstance(channel, list) or len(channel) != original_channels
                                   or any(type(coefficient) not in (int, float) or not isfinite(coefficient) for coefficient in channel)
                                   for channel in matrix)):
                        fail(pointer + "/channelMatrix", "Invalid Audio Model proxy channel matrix.")
                    dependencies.update((proxy_id, original_id))
            analysis_sources[analysis["id"]] = dependencies
    check_lineage(analysis_lineage, invalid_analyses, "/audioModel/analyses", "Cyclic Audio Model analysis supersession.",
                  invalid_analysis_proxies)
    selected = set()
    for hypothesis in hypotheses.values():
        analysis_id = _identifier(hypothesis.get("analysisId"))
        if analysis_id not in analyses:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model hypothesis analysis.")
        key = (analysis_id, _identifier(hypothesis.get("groupId")))
        if (type(hypothesis.get("selected")) is not bool or hypothesis.get("selectionAuthority") not in ("engine", "user")
                or (hypothesis["selected"] and key in selected)):
            raise _invalid("Invalid Audio Model hypothesis selection.")
        if hypothesis["selected"]:
            selected.add(key)

    musical_model = _record(score.get("musicalModel", {"objects": []}))
    musical_objects = {_identifier(row.get("id")) for row in _records(musical_model.get("objects"))}
    objects = {}
    invalid_objects = {}
    declared_objects = index(model.get("objects", []), "object")
    object_lineage = {}
    resolve_related_entity = None
    for object_index, (identifier, entry) in enumerate(declared_objects.items()):
        pointer = f"/audioModel/objects/{object_index}"
        with audit(pointer, remember(invalid_objects, identifier)):
            _closed(entry, "Draft Audio object", "id kind sourceRange provenance isolation",
                    "analysisId hypothesisId musicalObjectId relatedEntities pitch instrument confidence parentObjectIds supersedesObjectIds label extensions")
            if (entry["kind"] not in ("mixture", "stem", "note", "percussion", "transient", "noise", "reverberation", "unknown")
                    or entry["provenance"] not in ("observed", "estimated", "authored", "generated")
                    or entry["isolation"] not in ("not-separated", "estimated", "recorded-isolated", "generated")):
                raise _invalid("Invalid Audio Model object declaration.")
            if entry["provenance"] == "estimated" or entry.keys() & {"analysisId", "hypothesisId"}:
                analysis_id = _identifier(entry.get("analysisId"))
                require_dependency(invalid_analyses, analysis_id)
                hypothesis = hypotheses.get(_identifier(entry.get("hypothesisId")))
                if analysis_id not in analyses or hypothesis is None or hypothesis["analysisId"] != analysis_id:
                    raise _invalid("Audio Model object analysis and hypothesis disagree.")
            if "musicalObjectId" in entry and _identifier(entry["musicalObjectId"]) not in musical_objects:
                raise _invalid("Missing Musical Model object.")
            inspect_range(entry.get("sourceRange"), f"/audioModel/objects/{object_index}/sourceRange")
            for i, related in enumerate(_records(entry.get("relatedEntities", []))):
                item_path = f"{pointer}/relatedEntities/{i}"
                try:
                    if resolve_related_entity is None:
                        resolve_related_entity = _create_draft_entity_resolver(score, production, packaged=True)
                    resolve_related_entity(related, item_path)
                except SdkError as error:
                    raise _DraftAudioModelError(error.diagnostic.code, str(error), production_path, item_path) from error
            parents = {}
            for field in ("parentObjectIds", "supersedesObjectIds"):
                if field not in entry:
                    continue
                values = entry[field]
                if not isinstance(values, list) or not values or any(not isinstance(value, str) for value in values) or len(set(values)) != len(values):
                    fail(f"{pointer}/{field}", "Invalid Audio Model object lineage list.")
                for i, value in enumerate(values):
                    target = _identifier(value)
                    if target not in declared_objects:
                        fail(f"{pointer}/{field}/{i}", "Missing Audio Model object predecessor.", "SDK.UNRESOLVED_RESOURCE")
                    parents[target] = None
            object_lineage[identifier] = tuple(parents)
            objects[identifier] = entry
    check_lineage(object_lineage, invalid_objects, "/audioModel/objects", "Cyclic Audio Model object lineage.")
    for identifier in invalid_objects:
        objects.pop(identifier, None)
    representations = {}
    invalid_representations = {}
    representation_fields = {"waveform": "waveform", "curve": "curve", "stft-mask": "assetId stft",
                             "opaque": "assetId mediaType formatId formatVersion"}
    inspected_payloads = set()

    def inspect_payload(reference, byte_count, width, mask, pointer):
        try:
            asset_id = _identifier(reference)
        except SdkError as error:
            fail(pointer, str(error), error.diagnostic.code)
        payload = bound_bytes(asset_id)
        if payload is None:
            fail(pointer, "Missing Audio Model STFT payload.", "SDK.UNRESOLVED_RESOURCE")
        if payload.byte_length != byte_count:
            fail(pointer, "Audio Model STFT payload byte length mismatch.")
        key = (asset_id, width, mask)
        if key in inspected_payloads:
            return
        for (value,) in iter_unpack("<f" if width == 4 else "<d", payload.copy_bytes()):
            if not isfinite(value) or (mask and not 0 <= value <= 1):
                fail(pointer, "Invalid Audio Model STFT coefficient.")
        inspected_payloads.add(key)

    for representation_index, (identifier, entry) in enumerate(index(model.get("representations", []), "representation").items()):
        pointer = f"/audioModel/representations/{representation_index}"
        with audit(pointer, remember(invalid_representations, identifier)):
            require_dependency(invalid_objects, entry.get("objectId"))
            kind = _string(entry.get("kind"))
            if kind not in representation_fields:
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported draft Audio representation.")
            _closed(entry, "Draft Audio representation", f"id objectId kind {representation_fields[kind]}", "engine requirements extensions")
            inspect_requirements(entry.get("requirements", []))
            if "engine" in entry:
                check_engine(entry["engine"])
            if _identifier(entry["objectId"]) not in objects:
                raise _invalid("Invalid Audio Model representation object or ID.")
            if kind == "waveform":
                inspect_range(entry["waveform"], pointer + "/waveform")
            if kind == "opaque":
                asset_id, media_type = _identifier(entry["assetId"]), _string(entry["mediaType"])
                _string(entry["formatId"])
                _string(entry["formatVersion"])
                if not is_bound(asset_id):
                    fail(pointer + "/assetId", "Missing opaque Audio Model payload.", "SDK.UNRESOLVED_RESOURCE")
                if "mediaType" in assets[asset_id] and assets[asset_id]["mediaType"] != media_type:
                    raise _invalid("Opaque Audio Model payload media type mismatch.")
            if kind == "curve":
                curve = _closed(entry["curve"], "Audio Model curve", "sourceId unit interpolation outside points", "extensions")
                require_dependency(invalid_sources, curve["sourceId"])
                source = sources.get(_identifier(curve["sourceId"]))
                if source is None:
                    raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model curve source.")
                unit, points = curve["unit"], _records(curve["points"])
                if (unit not in ("hertz", "cents-offset", "decibels", "linear-gain", "ratio") or not points
                        or curve["interpolation"] not in ("step", "linear") or curve["outside"] not in ("undefined", "hold")):
                    raise _invalid("Invalid Audio Model curve declaration.")
                previous = -1
                for point in points:
                    _closed(point, "Audio Model curve point", "frame value", "extensions")
                    value = point["value"]
                    if (not _integer_in(point["frame"], previous + 1, source[0])
                            or (value is not None and (type(value) not in (int, float) or not isfinite(value)
                                or (unit == "hertz" and value <= 0) or (unit in ("linear-gain", "ratio") and value < 0)))):
                        raise _invalid("Invalid Audio Model curve point.")
                    previous = int(point["frame"])
            if kind == "stft-mask":
                stft = _closed(entry["stft"], "Audio Model STFT",
                               "sourceId startFrame frameCount fftSize hopFrames window windowPeriodic normalization centering padding sidedness dtype axisOrder dimensions",
                               "windowAssetId extensions")
                span = inspect_range({key: stft[key] for key in ("sourceId", "startFrame", "frameCount")}, pointer + "/stft")
                if (not _integer_in(stft["fftSize"], 2, 16777216) or not _integer_in(stft["hopFrames"], 1, 16777216)
                        or type(stft["windowPeriodic"]) is not bool or stft["window"] not in ("hann", "hamming", "rectangular", "asset")
                        or stft["normalization"] not in ("unitary", "forward", "inverse") or stft["centering"] not in ("left", "center")
                        or stft["padding"] not in ("zero", "reflect", "none") or stft["sidedness"] not in ("one-sided", "two-sided")
                        or stft["dtype"] not in ("float32le", "float64le") or stft["axisOrder"] != ["channel", "time", "frequency"]):
                    raise _invalid("Invalid Audio Model STFT declaration.")
                fft, hop, length = int(stft["fftSize"]), int(stft["hopFrames"]), int(span["frameCount"])
                left = fft // 2 if stft["centering"] == "center" else 0
                first = (left + hop - 1) // hop if stft["padding"] == "none" else 0
                last_origin = length + left - fft if stft["padding"] == "none" else length - 1
                frames = last_origin // hop - first + 1
                bins = fft // 2 + 1 if stft["sidedness"] == "one-sided" else fft
                channels = sources[span["sourceId"]][1]
                dims = stft["dimensions"]
                if (frames < 1 or not isinstance(dims, list) or len(dims) != 3
                        or any(not _integer_in(value, expected, expected) for value, expected in zip(dims, (channels, frames, bins)))):
                    raise _invalid("Audio Model STFT dimensions disagree with transform.")
                width = 4 if stft["dtype"] == "float32le" else 8
                invalidate = remember(invalid_representations, identifier)
                mask_pointer = pointer + "/assetId"
                with audit(mask_pointer, invalidate):
                    inspect_payload(entry["assetId"], channels * frames * bins * width, width, True, mask_pointer)
                window_pointer = pointer + "/stft/windowAssetId"
                with audit(window_pointer, invalidate):
                    if stft["window"] == "asset":
                        if "windowAssetId" not in stft:
                            fail(window_pointer, "Audio Model STFT asset window requires a windowAssetId.")
                        inspect_payload(stft["windowAssetId"], fft * 8, 8, False, window_pointer)
                    elif "windowAssetId" in stft:
                        fail(window_pointer, "Audio Model STFT window asset has no role.")
            if identifier not in invalid_representations:
                representations[identifier] = entry
    def channel_count(span):
        return len(span["channels"]) if "channels" in span else sources[span["sourceId"]][1]

    for decomposition_index, decomposition in enumerate(index(model.get("decompositions", []), "decomposition").values()):
        pointer = f"/audioModel/decompositions/{decomposition_index}"
        with audit(pointer):
            _closed(decomposition, "Audio Model decomposition", "id analysisId hypothesisId input components mixing reconstruction",
                    "processAssetId evidence extensions")
            analysis_id = _identifier(decomposition["analysisId"])
            require_dependency(invalid_analyses, analysis_id)
            hypothesis = hypotheses.get(_identifier(decomposition["hypothesisId"]))
            if analysis_id not in analyses or hypothesis is None:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model decomposition interpretation.")
            if hypothesis["analysisId"] != analysis_id:
                raise _invalid("Audio Model decomposition hypothesis belongs to another analysis.")
            input_range = inspect_range(decomposition["input"], pointer + "/input")
            components = _records(decomposition["components"])
            mixture_channels = channel_count(input_range)
            mixing, reconstruction = decomposition["mixing"], decomposition["reconstruction"]
            if (mixing not in ("linear-sum", "nonlinear-process", "unknown")
                    or reconstruction not in ("unknown", "approximate", "sample-consistent") or not components):
                raise _invalid("Invalid Audio Model decomposition declaration.")
            if mixing == "nonlinear-process" or "processAssetId" in decomposition:
                if not is_bound(_identifier(decomposition.get("processAssetId"))):
                    raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model decomposition process asset.")
            if reconstruction == "sample-consistent" and (mixing != "linear-sum" or "evidence" not in decomposition):
                fail(pointer + ("/mixing" if mixing != "linear-sum" else "/evidence"),
                     "Audio Model sample-consistent reconstruction requires linear summation and evidence.")
            if "evidence" in decomposition:
                evidence = _closed(decomposition["evidence"], "Audio Model reconstruction evidence",
                                   "domain maxAbsoluteError comparedFrames method", "extensions")
                _string(evidence["method"])
                error = evidence["maxAbsoluteError"]
                if (evidence["domain"] != "normalized-decoded-pcm" or type(error) not in (int, float)
                        or not isfinite(error) or error < 0):
                    fail(pointer + "/evidence", "Invalid Audio Model reconstruction evidence.")
                if (not _integer_in(evidence["comparedFrames"], 1, MAX_SAFE_INTEGER)
                        or (reconstruction == "sample-consistent" and evidence["comparedFrames"] != input_range["frameCount"])):
                    fail(pointer + "/evidence/comparedFrames", "Invalid Audio Model reconstruction evidence.")
            has_residual = False
            for component_index, component in enumerate(components):
                component_pointer = f"{pointer}/components/{component_index}"
                _closed(component, "Audio Model decomposition component", "objectId representationId role gainLinear delayFrames",
                        "channelMatrix extensions")
                object_id = _identifier(component["objectId"])
                require_dependency(invalid_objects, object_id)
                require_dependency(invalid_representations, component["representationId"])
                representation = representations.get(_identifier(component["representationId"]))
                if object_id not in objects or representation is None:
                    raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model decomposition component reference.")
                gain = component["gainLinear"]
                if (representation["kind"] != "waveform" or representation["objectId"] != object_id
                        or component["role"] not in ("signal", "residual") or type(gain) not in (int, float)
                        or not isfinite(gain) or not _integer_in(component["delayFrames"], -MAX_SAFE_INTEGER, MAX_SAFE_INTEGER)):
                    raise _invalid("Invalid Audio Model decomposition component.")
                if component["role"] == "residual":
                    if has_residual:
                        fail(component_pointer + "/role", "Audio Model decomposition has multiple residuals.")
                    has_residual = True
                waveform = inspect_range(representation["waveform"])
                if sample_rate(waveform["sourceId"]) != sample_rate(input_range["sourceId"]):
                    raise _invalid("Audio Model decomposition sample rate mismatch.")
                component_channels = channel_count(waveform)
                if "channelMatrix" not in component:
                    if mixture_channels != component_channels:
                        fail(component_pointer + "/channelMatrix", "Invalid Audio Model decomposition channel matrix.")
                else:
                    matrix = component["channelMatrix"]
                    if (not isinstance(matrix, list) or len(matrix) != mixture_channels
                            or any(not isinstance(row, list) or len(row) != component_channels
                                   or any(type(value) not in (int, float) or not isfinite(value) for value in row) for row in matrix)):
                        fail(component_pointer + "/channelMatrix", "Invalid Audio Model decomposition channel matrix.")

    plans, renders = index(model.get("editPlans", []), "edit plan"), index(model.get("renders", []), "render")
    dependencies = {}
    plan_configurations = {}
    unresolved_plans = set()
    invalid_plans = {}
    plan_lineage = {}
    operation_parameters = {"gain": "gainDb", "pitch-shift": "cents", "formant-shift": "cents", "reverse": "",
                            "time-warp": "anchors pitchPolicy", "replace": "replacementRepresentationId",
                            "pitch-curve": "curveRepresentationId", "gain-curve": "curveRepresentationId",
                            "spectral-mask": "maskRepresentationId", "engine-operation": "feature parametersAssetId engine"}
    for plan_index, (identifier, plan) in enumerate(plans.items()):
        plan_pointer = f"/audioModel/editPlans/{plan_index}"
        with audit(plan_pointer, remember(invalid_plans, identifier)):
            unresolved = set()
            if plan.get("state") == "unresolved":
                unresolved_ids = plan.get("unresolvedObjectIds")
                if not isinstance(unresolved_ids, list) or not unresolved_ids:
                    raise _invalid("Missing unresolved Audio Model object IDs.")
                unresolved = {_identifier(item) for item in unresolved_ids}
                if len(unresolved) != len(unresolved_ids):
                    raise _invalid("Duplicate unresolved Audio Model object ID.")
                unresolved_plans.add(identifier)
            elif plan.get("state") != "ready" or "unresolvedObjectIds" in plan:
                raise _invalid("Invalid Audio Model plan state.")
            inspect_requirements(plan.get("requirements", []))
            plan_lineage[identifier] = predecessor_ids(
                plan["supersedesPlanIds"], plans, f"{plan_pointer}/supersedesPlanIds", 1) if "supersedesPlanIds" in plan else []
            requested_sources = plan.get("inputSourceIds")
            if isinstance(requested_sources, list):
                for source_id in requested_sources:
                    require_dependency(invalid_sources, source_id)
            source_ids = set(references(requested_sources, sources, "plan source", 1))
            analysis_ids = set(references(plan.get("analysisIds"), analyses, "plan analysis"))
            for analysis_id in analysis_ids:
                require_dependency(invalid_analyses, analysis_id)
                if analysis_id in invalid_analysis_proxies:
                    invalid_plans.setdefault(identifier, invalid_analysis_proxies[analysis_id])
                source_ids.update(analysis_sources[analysis_id])
            hypothesis_ids = set(references(plan.get("hypothesisIds"), hypotheses, "plan hypothesis"))
            for hypothesis_id in hypothesis_ids:
                if hypotheses[hypothesis_id]["analysisId"] not in analysis_ids:
                    raise _invalid("Audio edit plan does not pin the hypothesis analysis.")
            def object_range(object_id):
                require_dependency(invalid_objects, object_id)
                target = objects.get(object_id)
                if target is None:
                    raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model operation object.")
                if "hypothesisId" in target and target["hypothesisId"] not in hypothesis_ids:
                    raise _invalid("Audio edit plan does not pin the operation object hypothesis.")
                operand = inspect_range(target["sourceRange"])
                source_ids.add(operand["sourceId"])
                return operand

            operation_ids, time_targets = set(), set()
            for operation_index, operation in enumerate(_records(plan.get("operations"))):
                pointer = f"/audioModel/editPlans/{plan_index}/operations/{operation_index}"
                with audit(pointer, remember(invalid_plans, identifier)):
                    kind = _string(operation.get("kind"))
                    if kind not in operation_parameters:
                        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported draft Audio Model edit operation.")
                    parameter = operation_parameters[kind]
                    required = f"id kind targetObjectId coordinateSpace {parameter}".rstrip()
                    _closed(operation, "Audio Model operation", required, "extensions pitchIntent" if kind == "pitch-curve" else "extensions")
                    operation_id = _identifier(operation["id"])
                    target_id = _identifier(operation["targetObjectId"])
                    require_dependency(invalid_objects, target_id)
                    if operation_id in operation_ids or operation["coordinateSpace"] != "original-source-frames":
                        raise _invalid("Invalid Audio Model operation identity or coordinates.")
                    operation_ids.add(operation_id)
                    if target_id not in unresolved and target_id not in objects:
                        fail(pointer + "/targetObjectId", "Missing Audio Model operation object.", "SDK.UNRESOLVED_RESOURCE")
                    target = object_range(target_id) if target_id in objects else None
                    if kind == "engine-operation":
                        check_feature(operation["feature"])
                        parameter_asset = _identifier(operation["parametersAssetId"])
                        if not is_bound(parameter_asset):
                            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Unbound Audio Model operation parameters.")
                        data_assets = plan_configurations.setdefault(identifier, set())
                        data_assets.add(parameter_asset)
                        configuration = check_engine(operation["engine"])
                        if configuration is not None:
                            data_assets.add(configuration)
                    if kind in ("pitch-curve", "gain-curve", "spectral-mask"):
                        require_dependency(invalid_representations, operation[parameter])
                        operand = representations.get(_identifier(operation[parameter]))
                        if operand is None:
                            fail(pointer + "/" + parameter, "Missing Audio Model operation representation.", "SDK.UNRESOLVED_RESOURCE")
                        object_range(_identifier(operand["objectId"]))
                        if "engine" in operand:
                            configuration = check_engine(operand["engine"])
                            if configuration is not None:
                                plan_configurations.setdefault(identifier, set()).add(configuration)
                        if kind == "spectral-mask":
                            if operand["kind"] != "stft-mask":
                                raise _invalid("Audio Model spectral-mask needs an STFT mask.")
                            stft = operand["stft"]
                            if target is not None and any(stft[key] != target[key] for key in ("sourceId", "startFrame", "frameCount")):
                                fail(pointer + "/" + parameter, "Audio Model STFT mask does not match target range.")
                            plan_configurations.setdefault(identifier, set()).add(operand["assetId"])
                            if "windowAssetId" in stft:
                                plan_configurations[identifier].add(stft["windowAssetId"])
                        else:
                            if operand["kind"] != "curve":
                                raise _invalid("Audio Model curve operation needs a curve.")
                            curve = operand["curve"]
                            units = ("decibels",) if kind == "gain-curve" else ("hertz", "cents-offset")
                            if (target is not None and curve["sourceId"] != target["sourceId"]) or curve["unit"] not in units:
                                fail(pointer + "/" + parameter, "Audio Model operation curve has incompatible source or unit.")
                            if "pitchIntent" in operation and operation["pitchIntent"] not in ("correction", "drift", "vibrato", "transition", "other"):
                                raise _invalid("Invalid Audio Model curve pitch intent.")
                    if kind in ("gain", "pitch-shift", "formant-shift"):
                        value = operation[parameter]
                        if type(value) not in (int, float) or not isfinite(value):
                            fail(pointer + "/" + parameter, "Invalid Audio Model scalar operation.")
                    if kind in ("reverse", "time-warp"):
                        if target_id in time_targets:
                            raise _invalid("Repeated Audio Model time operation for one object.")
                        time_targets.add(target_id)
                    if kind == "time-warp":
                        anchors = _records(operation["anchors"])
                        if (len(anchors) < 2 or operation["pitchPolicy"] not in ("preserve", "follow-rate")
                                or anchors[0].get("outputOffsetFrame") != 0 or (target is not None
                                and (anchors[0].get("sourceFrame") != target["startFrame"]
                                     or anchors[-1].get("sourceFrame") != target["startFrame"] + target["frameCount"]))):
                            raise _invalid("Invalid Audio Model warp endpoints.")
                        source_frame = output_frame = -1
                        for anchor_index, anchor in enumerate(anchors):
                            _closed(anchor, "Audio Model warp anchor", "sourceFrame outputOffsetFrame", "extensions")
                            anchor_pointer = f"{pointer}/anchors/{anchor_index}"
                            if not _integer_in(anchor["sourceFrame"], source_frame + 1, MAX_SAFE_INTEGER):
                                fail(anchor_pointer + "/sourceFrame", "Non-increasing Audio Model warp anchors.")
                            if not _integer_in(anchor["outputOffsetFrame"], output_frame + 1, MAX_SAFE_INTEGER):
                                fail(anchor_pointer + "/outputOffsetFrame", "Non-increasing Audio Model warp anchors.")
                            source_frame, output_frame = int(anchor["sourceFrame"]), int(anchor["outputOffsetFrame"])
                    if kind == "replace":
                        require_dependency(invalid_representations, operation["replacementRepresentationId"])
                        replacement = representations.get(_identifier(operation["replacementRepresentationId"]))
                        if replacement is None:
                            fail(pointer + "/" + parameter, "Missing Audio Model replacement waveform.", "SDK.UNRESOLVED_RESOURCE")
                        if replacement["kind"] != "waveform":
                            raise _invalid("Audio Model replacement needs a waveform.")
                        object_range(_identifier(replacement["objectId"]))
                        waveform = inspect_range(replacement["waveform"])
                        if target is not None and sample_rate(target["sourceId"]) != sample_rate(waveform["sourceId"]):
                            raise _invalid("Audio Model replacement sample rate mismatch.")
                        source_ids.add(waveform["sourceId"])
                        if "engine" in replacement:
                            configuration = check_engine(replacement["engine"])
                            if configuration is not None:
                                plan_configurations.setdefault(identifier, set()).add(configuration)
            dependencies[identifier] = source_ids
            plan_configurations.setdefault(identifier, set()).update(analysis_configurations[key] for key in analysis_ids
                                                                     if key in analysis_configurations)
    check_lineage(plan_lineage, invalid_plans, "/audioModel/editPlans", "Cyclic Audio Model edit-plan supersession.")
    regions = index(production.get("audioRegions", []), "Production region")
    playback = {}
    region_mute_automation = set()
    region_gain_automation = set()
    if renders:
        channels = index(production.get("channels", []), "Production channel")
        saved = _inspect_playback(production, channels, assets, is_bound, production_path)
        playback = {region.id: region for region in saved.regions}
        for lane in _records(production.get("automation", [])):
            target = _record(lane.get("target"))
            if target.get("kind") == "audioRegion" and target.get("parameter") == "mute":
                region_mute_automation.add(_identifier(target.get("audioRegionId")))
            if target.get("kind") == "audioRegion" and target.get("parameter") == "gainDb":
                region_gain_automation.add(_identifier(target.get("audioRegionId")))

    def active(region_id):
        return playback[region_id].selection in ("ordinary", "selected-comp")

    def delta_placement(region):
        start, duration = region.get("startTick"), region.get("durationTicks")
        if (not _integer_in(start, 0, MAX_SAFE_INTEGER) or not _integer_in(duration, 1, MAX_SAFE_INTEGER - int(start))
                or region.get("playbackMode") != "native"):
            raise _invalid("Invalid Audio Model delta timeline or native playback mode.")
        return _identifier(region.get("channelId")), start, duration

    for render_index, render in enumerate(renders.values()):
        pointer = f"/audioModel/renders/{render_index}"

        def defer(failure, blocked):
            if blocked and report_deferred is not None:
                report_deferred(_identifier(render["id"]), production_path, pointer, failure)

        with audit(pointer, defer):
            require_dependency(invalid_plans, render.get("editPlanId"))
            output = render.get("output")
            if isinstance(output, dict):
                require_dependency(invalid_sources, output.get("sourceId"))
            render_inputs = render.get("inputs")
            if isinstance(render_inputs, list):
                for pin in render_inputs:
                    if isinstance(pin, dict):
                        require_dependency(invalid_sources, pin.get("sourceId"))
            configuration = check_engine(render.get("engine"))
            if render.get("determinism") not in ("unspecified", "same-engine-asserted", "stored-output-only"):
                raise _invalid("Invalid Audio Model render determinism declaration.")
            plan_id = _identifier(render.get("editPlanId"))
            expected = dependencies.get(plan_id)
            unresolved = plan_id in unresolved_plans
            if expected is None:
                fail(pointer + "/editPlanId", "Missing Audio Model render plan.", "SDK.UNRESOLVED_RESOURCE")
            if _digest(render.get("scoreSha256")) != score_sha:
                fail(pointer + "/scoreSha256", "Audio Model render Score digest mismatch.", "SDK.STALE_ARTIFACT")
            mode = render.get("mode")
            if render.get("stage") != "pre-channel-processing" or mode not in ("delta", "replacement"):
                raise _invalid("Invalid Audio Model render stage or mode.")
            delta = mode == "delta"
            inputs = set()
            for input_index, pin in enumerate(_records(render.get("inputs"))):
                identifier = _identifier(pin.get("sourceId"))
                source_pin = source_rows_by_id.get(identifier)
                if identifier in inputs or (not baseline and not unresolved and identifier not in expected) or source_pin is None:
                    fail(f"{pointer}/inputs/{input_index}/sourceId", "Invalid Audio Model render input pin.")
                if _digest(pin.get("assetSha256")) != source_pin["assetSha256"]:
                    fail(f"{pointer}/inputs/{input_index}/assetSha256", "Invalid Audio Model render input pin.",
                         "SDK.STALE_ARTIFACT" if baseline else "SDK.INVALID_MANIFEST")
                inputs.add(identifier)
            if not inputs or not expected.issubset(inputs):
                fail(pointer + "/inputs", "Incomplete Audio Model render source closure.")
            output = inspect_range(render.get("output"), pointer + "/output")
            source = source_rows_by_id[output["sourceId"]]
            input_assets = {source_rows_by_id[identifier]["assetId"] for identifier in inputs}
            if source["assetId"] in input_assets:
                raise _invalid("Audio Model render output must be distinct.")
            if source["role"] not in ("rendered", "generated"):
                if baseline and lineage.get(output["sourceId"]):
                    subset(pointer + "/output/sourceId", "Derived output role is outside this Audio Model check.")
                raise _invalid("Audio Model render output must be distinct.")
            covered = set(references(render.get("coveredAudioRegionIds"), regions, "covered region", 1))
            if any(regions[identifier].get("sourceAssetId") not in input_assets for identifier in covered):
                raise _invalid("Invalid Audio Model covered region source.")
            end = int(output["startFrame"] + output["frameCount"])
            outputs = references(render.get("outputAudioRegionIds"), regions, "output region", 1)
            for identifier in outputs:
                region = regions[identifier]
                start = region.get("sourceStartFrame")
                if (identifier in covered or region.get("sourceAssetId") != source["assetId"]
                        or not _integer_in(start, int(output["startFrame"]), end - 1)
                        or not _integer_in(region.get("sourceFrameCount"), 1, end - int(start))):
                    raise _invalid("Invalid Audio Model render output region.")
            if delta:
                output_channels = sources[output["sourceId"]][1]
                if "channels" in output and output["channels"] != list(range(output_channels)):
                    subset(pointer + "/output/channels", "Audio Model delta requires the full ordered output channel grid.")
                originals = {}
                for key in covered:
                    original = regions[key]
                    placement = delta_placement(original)
                    if placement in originals:
                        subset(pointer + "/coveredAudioRegionIds", "Ambiguous Audio Model delta original pairing.")
                    originals[placement] = original
                for key in outputs:
                    region = regions[key]
                    original = originals.pop(delta_placement(region), None)
                    asset = assets.get(_identifier(original.get("sourceAssetId"))) if original is not None else None
                    if (type(region.get("gainDb")) not in (int, float) or region.get("gainDb") != 0
                            or region.get("fadeInTicks", 0) != 0 or region.get("fadeOutTicks", 0) != 0 or key in region_gain_automation):
                        raise _invalid("Invalid Audio Model delta sample grid or output gain.")
                    if (original is None or asset is None or not _fits_audio_source_frames(original, asset)
                            or original.get("sourceFrameCount") != region.get("sourceFrameCount")
                            or asset.get("sampleRateHz") != sample_rate(output["sourceId"])
                            or asset.get("audioChannels") != output_channels):
                        subset(pointer + "/outputAudioRegionIds", "Invalid Audio Model delta sample grid or output gain.")
                if originals:
                    subset(pointer + "/coveredAudioRegionIds", "Incomplete Audio Model delta region pairing.")
            participants = covered.union(outputs)
            if any(playback[key].selection == "conflict" for key in participants):
                raise _invalid("Conflicting Audio Model render region selection.")
            if unresolved and any(playback[key].selection not in ("muted", "inactive-comp") or key in region_mute_automation for key in outputs):
                if any(active(key) for key in outputs):
                    fail(pointer + "/outputAudioRegionIds", "Unresolved Audio Model render must remain inactive.")
                subset(pointer + "/outputAudioRegionIds", "Unresolved Audio Model render must remain inactive.")
            if (any(active(key) for key in outputs)
                    and (any(not active(key) or playback[key].status != "bound" for key in outputs)
                         or any((not active(key) or playback[key].status != "bound") if delta else active(key) for key in covered)
                         or bool(participants & region_mute_automation))):
                fail(pointer + "/outputAudioRegionIds", f"Invalid Audio Model {mode} playback selection.")
            data_assets = set()
            for data_index, pin in enumerate(_records(render.get("dataInputs", []))):
                identifier = _identifier(pin.get("assetId"))
                if identifier in data_assets or not is_bound(identifier):
                    fail(f"{pointer}/dataInputs/{data_index}/assetId", "Invalid Audio Model render data pin.")
                if _digest(pin.get("assetSha256")) != assets[identifier].get("sha256"):
                    fail(f"{pointer}/dataInputs/{data_index}/assetSha256", "Invalid Audio Model render data pin.",
                         "SDK.STALE_ARTIFACT" if baseline else "SDK.INVALID_MANIFEST")
                data_assets.add(identifier)
            if ((configuration is not None and configuration not in data_assets)
                    or not plan_configurations[plan_id].issubset(data_assets)):
                fail(pointer + "/dataInputs", "Incomplete Audio Model render configuration closure or representation data.")


class AudioModelPlaybackError(SdkError):
    def __init__(self, reason: Literal["selection-conflict", "unresolved-plan", "participant-mute-automation"], render_id: str,
                 edit_plan_id: str, source_tick: int, interval: tuple[str, str, int, int] | None = None):
        message = ("Unresolved Audio Model render selected at playback point." if reason == "unresolved-plan"
                   else "Active Audio Model render has participant mute automation." if reason == "participant-mute-automation"
                   else "Invalid Audio Model render selection at playback point.")
        super().__init__("SDK.INVALID_STRUCTURE", message)
        self.reason = reason
        self.render_id = render_id
        self.edit_plan_id = edit_plan_id
        self.source_tick = source_tick
        self.interval = interval


def _audio_region_mute_lanes(production):
    for lane in _records(production.get("automation", [])):
        target = _record(lane["target"])
        if target.get("kind") == "audioRegion" and target.get("parameter") == "mute":
            yield lane


def _validate_audio_model_playback_point(production, at):
    if "audioModel" not in production:
        return
    model = _record(production["audioModel"])
    renders = _records(model.get("renders", []))
    if not renders:
        return
    unresolved = {plan["id"] for plan in _records(model.get("editPlans", [])) if plan["state"] == "unresolved"}
    automated = {_record(lane["target"])["audioRegionId"] for lane in _audio_region_mute_lanes(production)}
    regions = {region.id: region for region in at.regions}

    def active(region):
        return not region.region_muted and region.status != "not-required"

    for render in renders:
        outputs = [regions[key] for key in render["outputAudioRegionIds"] if key in regions]
        if not any(active(region) for region in outputs):
            continue
        render_id, edit_plan_id = _identifier(render["id"]), _identifier(render["editPlanId"])
        if edit_plan_id in unresolved:
            raise AudioModelPlaybackError("unresolved-plan", render_id, edit_plan_id, at.source_tick)
        if automated.intersection(render["coveredAudioRegionIds"]) or automated.intersection(render["outputAudioRegionIds"]):
            raise AudioModelPlaybackError("participant-mute-automation", render_id, edit_plan_id, at.source_tick)
        covered = [regions[key] for key in render["coveredAudioRegionIds"] if key in regions]
        invalid_originals = (len(covered) != len(outputs) or any(not active(region) or region.status != "bound" for region in covered)
                             if render["mode"] == "delta" else any(active(region) for region in covered))
        if invalid_originals or any(not active(region) or region.status != "bound" for region in outputs):
            raise AudioModelPlaybackError("selection-conflict", render_id, edit_plan_id, at.source_tick)


def _supports_authored_expression_reports(document: dict[str, object], reports: list[dict[str, object]]) -> bool:
    lanes = _records(document.get("lanes"))
    lane_ids = {_string(lane.get("id")) for lane in lanes}
    definitions = _records(document.get("interpretations", []))
    interpretations = {_string(item.get("id")): item for item in definitions}
    if len(lane_ids) != len(lanes) or len(interpretations) != len(definitions):
        return False
    report_ids: set[str] = set()
    for report in reports:
        identifier = _string(report.get("id"))
        interpretation = interpretations.get(_string(report.get("interpretationId")))
        if (identifier in report_ids or interpretation is None or report.get("basis") != "authored-fixture"
                or report.get("evidenceResourceIds", []) != []):
            return False
        report_ids.add(identifier)
        sources = interpretation.get("sourceLaneIds")
        if (not isinstance(sources, list) or not sources
                or any(not isinstance(source, str) or source not in lane_ids for source in sources)
                or len(set(sources)) != len(sources)):
            return False
        mappings = _records(interpretation.get("mappings"))
        remaining = {_string(mapping.get("id")) for mapping in mappings}
        evaluations = _records(report.get("evaluations"))
        if not remaining or len(remaining) != len(mappings) or len(remaining) != len(evaluations):
            return False
        for evaluation in evaluations:
            mapping_id = _string(evaluation.get("mappingId"))
            contributors = evaluation.get("contributingLaneIds")
            if (mapping_id not in remaining or not isinstance(contributors, list)
                    or any(lane not in sources for lane in contributors) or len(set(contributors)) != len(contributors)):
                return False
            remaining.remove(mapping_id)
    return True


def preview_ostfp_score_title_edit(
    source: bytes | bytearray, title: str, limits: OstfpLimits,
) -> OstfpScoreTitleEditPreview:
    """Inventory the verified native digest bindings affected by a Score title edit."""
    inspection = inspect_ostfp(source, limits)
    score_edit = preview_core_title_edit(
        inspection.score.original.copy_bytes(), title, limits.max_expanded_bytes)
    return _preview_ostfp_score_edit(
        inspection, score_edit, title, limits, replace_core_title, OstfpScoreTitleEditPreview)


def preview_ostfp_score_subtitle_edit(
    source: bytes | bytearray, subtitle: str, limits: OstfpLimits,
) -> OstfpScoreSubtitleEditPreview:
    """Inventory digest bindings affected by replacement of an existing Score subtitle."""
    inspection = inspect_ostfp(source, limits)
    score_edit = preview_core_subtitle_edit(
        inspection.score.original.copy_bytes(), subtitle, limits.max_expanded_bytes)
    return _preview_ostfp_score_edit(
        inspection, score_edit, subtitle, limits, replace_core_subtitle, OstfpScoreSubtitleEditPreview)


def preview_ostfp_score_subtitle_addition(
    source: bytes | bytearray, subtitle: str, limits: OstfpLimits,
) -> OstfpScoreSubtitlePresenceEditPreview:
    """Preview the package impact of inserting a missing Score subtitle."""
    inspection = inspect_ostfp(source, limits)
    score_edit = preview_core_subtitle_addition(
        inspection.score.original.copy_bytes(), subtitle, limits.max_expanded_bytes)
    return _preview_ostfp_score_edit(
        inspection, score_edit, subtitle, limits, add_core_subtitle, OstfpScoreSubtitlePresenceEditPreview)


def preview_ostfp_score_subtitle_removal(
    source: bytes | bytearray, limits: OstfpLimits,
) -> OstfpScoreSubtitlePresenceEditPreview:
    """Preview the package impact of deleting an existing Score subtitle."""
    inspection = inspect_ostfp(source, limits)
    score_edit = preview_core_subtitle_removal(inspection.score.original.copy_bytes(), limits.max_expanded_bytes)
    return _preview_ostfp_score_edit(
        inspection, score_edit, "", limits, _remove_score_subtitle, OstfpScoreSubtitlePresenceEditPreview)


_PackageEdit = TypeVar(
    "_PackageEdit", OstfpScoreTitleEditPreview, OstfpScoreSubtitleEditPreview, OstfpScoreSubtitlePresenceEditPreview)


def _preview_ostfp_score_edit(
    inspection: OstfpInspection,
    score_edit: CoreTitleEditPreview | CoreSubtitleEditPreview | CoreSubtitlePresenceEditPreview,
    value: str, limits: OstfpLimits, replace_score: Callable[[bytes, ArtifactIdentity, str, int], ByteSequence],
    make_preview: Callable[..., _PackageEdit],
) -> _PackageEdit:
    package_identity = inspection.original.identify()
    affected: list[OstfpScoreTitleImpact] = []
    review_paths: dict[str, None] = {}
    if score_edit.changed_pointers:
        manifest = _record(parse_json(inspection.read_member("manifest.json").copy_bytes()))
        descriptors = _records(manifest.get("documents"))
        production = next((item for item in descriptors if item.get("role") == "productionSession"), None)
        production_path = _string(production.get("path")) if production is not None else None
        affected.append(OstfpScoreTitleImpact(
            "manifest.json", "/score/sha256", inspection.score_path, "score-digest", score_edit.original_identity.sha256))
        if _manifest_needs_score_review(manifest):
            review_paths["manifest.json"] = None
        for i, descriptor in enumerate(descriptors):
            role, path = _string(descriptor.get("role")), _string(descriptor.get("path"))
            if role not in _ACTIVE:
                review_paths[path] = None
                continue
            document = _record(parse_json(inspection.read_member(path).copy_bytes()))
            affected.append(OstfpScoreTitleImpact(
                path, "/scoreSha256" if role == "distributedSession" else "/score/sha256",
                inspection.score_path, "score-digest", score_edit.original_identity.sha256))
            affected.append(OstfpScoreTitleImpact(
                "manifest.json", f"/documents/{i}/sha256", path, "companion-digest", _digest(descriptor.get("sha256"))))
            if production_path is not None and "productionSha256" in document:
                affected.append(OstfpScoreTitleImpact(
                    path, "/productionSha256", production_path, "production-digest", _digest(document["productionSha256"])))
            if _companion_needs_score_review(role, document):
                review_paths[path] = None
    size = None
    exceeds_limits = None
    if affected and not review_paths:
        edited_score = replace_score(inspection.score.original.copy_bytes(), score_edit.original_identity,
                                     value, limits.max_expanded_bytes)
        updated_manifest, score, trailing_members, digests = _prepare_ostfp_score_members(inspection, edited_score, limits)
        _, size, _, _, exceeds_limits = _measure_stored_ostfp(
            inspection.score_path, inspection.read_member("mimetype"), updated_manifest, score, trailing_members, limits)
        affected = [replace(binding, resulting_sha256=digests.get(binding.target_path)) for binding in affected]
    return make_preview(
        package_identity, inspection.score_path, score_edit, tuple(affected), tuple(review_paths), size, exceeds_limits)


def replace_minimal_ostfp_score_title(
    source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits,
) -> ByteSequence:
    """Produce a new minimal OSTFP with a changed Score title and matching Manifest digest."""
    return _replace_ostfp_score_string(source, expected, title, limits, allow_assets=False)


def replace_ostfp_score_title(
    source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits,
) -> ByteSequence:
    """Replace a Score title in OSTFP while retaining all declared local assets and bindings."""
    return _replace_ostfp_score_string(source, expected, title, limits, allow_assets=True)


def replace_ostfp_score_subtitle(
    source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits,
) -> ByteSequence:
    """Replace an existing Score subtitle and rebind supported OSTFP companions."""
    return _replace_ostfp_score_string(
        source, expected, subtitle, limits, allow_assets=True, replace_score=replace_core_subtitle)


def add_ostfp_score_subtitle(
    source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits,
) -> ByteSequence:
    """Add a missing Score subtitle and rebind supported OSTFP companions."""
    return _replace_ostfp_score_string(
        source, expected, subtitle, limits, allow_assets=True, replace_score=add_core_subtitle)


def remove_ostfp_score_subtitle(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
) -> ByteSequence:
    """Remove an existing Score subtitle and rebind supported OSTFP companions."""
    return _replace_ostfp_score_string(
        source, expected, "", limits, allow_assets=True,
        replace_score=_remove_score_subtitle)


def _remove_score_subtitle(score: bytes, identity: ArtifactIdentity, _value: str, max_bytes: int) -> ByteSequence:
    return remove_core_subtitle(score, identity, max_bytes)


def write_ostfp_note_velocities(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, *,
    track_id: str, clip_id: str, selected_note_ids: list[str], changes: list[DraftVelocityChange], candidate: bool = False,
    external_assets: Mapping[str, bytes | bytearray] | None = None, reviewed_score: ArtifactIdentity | None = None,
) -> ByteSequence:
    """Write direct Score Note velocity changes with optional routing-only Production."""
    supplied = None
    if external_assets is not None or reviewed_score is not None:
        if not candidate or external_assets is None or not isinstance(reviewed_score, ArtifactIdentity):
            raise SdkError("SDK.INVALID_ARGUMENT",
                           "Recovered velocity edits require an edition package, supplied assets and a reviewed Score identity.")
        supplied = {identifier: asset.copy_bytes() for identifier, asset
                    in _capture_external_ostfp_assets(external_assets, limits).items()}

    def replace_score(score, _identity, _value, max_bytes):
        return write_draft_core_note_velocities(score, max_bytes, track_id=track_id, clip_id=clip_id,
                                               selected_note_ids=selected_note_ids, changes=changes).output

    output = _replace_ostfp_score_string(source, expected, "", limits, allow_assets=True,
                                         replace_score=replace_score, edit_kind="velocity", candidate=candidate,
                                         external_assets=supplied, reviewed_score=reviewed_score)
    if supplied is not None:
        inspect_edition_ostfp(output.copy_bytes(), limits, external_assets=supplied)
    else:
        inspect = inspect_native_ostfp_candidate if candidate else inspect_ostfp
        inspect(output.copy_bytes(), limits)
    return output


def write_ostfp_velocity_batch(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, edits: Sequence[DraftClipVelocityEdit],
    *, candidate: bool = False,
) -> ByteSequence:
    """Prepare one baseline or candidate OSTFP output for multiple direct Clip edits."""
    def replace_score(score, identity, _value, max_bytes):
        return write_draft_core_velocity_batch(score, identity, max_bytes, edits).output

    output = _replace_ostfp_score_string(source, expected, "", limits, allow_assets=True,
                                         replace_score=replace_score, edit_kind="velocity", candidate=candidate)
    inspect = inspect_native_ostfp_candidate if candidate else inspect_ostfp
    inspect(output.copy_bytes(), limits)
    return output


def write_ostfp_comp_output_velocities(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, max_checks: int,
    group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange],
    *, candidate: bool = False,
) -> ByteSequence:
    """Prepare an OSTFP velocity edit restricted to the named Comp's output Notes."""
    def replace_score(score, identity, _value, max_bytes):
        return write_draft_core_comp_output_velocities(
            score, identity, max_bytes, max_checks, group_id, comp_id, selected_note_ids, changes,
        ).output

    output = _replace_ostfp_score_string(source, expected, "", limits, allow_assets=True,
                                         replace_score=replace_score, edit_kind="velocity", candidate=candidate)
    inspect = inspect_native_ostfp_candidate if candidate else inspect_ostfp
    inspect(output.copy_bytes(), limits)
    return output


def write_ostfp_scale_additions(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    start_tick: int, end_tick: int, proposal: bytes, *, candidate: bool = False,
) -> ByteSequence:
    """Add Scales to an OSTFP 1.4 Score with optional routing-only Production."""
    def replace_score(score, identity, _value, max_bytes):
        return write_draft_core_scale_additions(score, identity, max_bytes, start_tick, end_tick, proposal).output

    output = _replace_ostfp_score_string(source, expected, "", limits, allow_assets=True,
                                         replace_score=replace_score, edit_kind="scale", candidate=candidate)
    inspect = inspect_native_ostfp_candidate if candidate else inspect_ostfp
    inspect(output.copy_bytes(), limits)
    return output


def write_ostfp_note_splits(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, track_id: str, clip_id: str,
    selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str], *, candidate: bool = False,
) -> ByteSequence:
    """Prepare a Note split in an OSTFP 1.4 package with optional routing-only Production."""
    def replace_score(score, identity, _value, max_bytes):
        return write_draft_core_note_splits(score, identity, max_bytes, track_id, clip_id,
                                            selected_ids, proposal, new_note_ids).output

    output = _replace_ostfp_score_string(source, expected, "", limits, allow_assets=True,
                                         replace_score=replace_score, edit_kind="split", candidate=candidate)
    inspect = inspect_native_ostfp_candidate if candidate else inspect_ostfp
    inspect(output.copy_bytes(), limits)
    return output


def materialize_ostfp_harmony_candidate(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    request: HarmonyGenerationRequest, candidate: HarmonyCandidate,
) -> ByteSequence:
    """Return a new OSTFP 2.0 after checking the Harmony candidate and archive identity."""
    def replace_score(score, _identity, _value, max_bytes):
        return materialize_harmony_candidate(score, request, candidate, max_bytes).output

    output = _replace_ostfp_score_string(source, expected, "", limits, allow_assets=True,
                                         replace_score=replace_score, edit_kind="harmony", candidate=True)
    inspect_native_ostfp_candidate(output.copy_bytes(), limits)
    return output


def materialize_ostfp_melody_candidate(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    request: MelodyGenerationRequest, candidate: MelodyCandidate,
) -> ByteSequence:
    """Return a new OSTFP 2.0 with Melody notes in one Clip and rebind routing-only Production."""
    def replace_score(score, _identity, _value, max_bytes):
        return materialize_melody_candidate(score, request, candidate, max_bytes).output

    output = _replace_ostfp_score_string(source, expected, "", limits, allow_assets=True,
                                         replace_score=replace_score, edit_kind="add-notes", candidate=True)
    inspect_native_ostfp_candidate(output.copy_bytes(), limits)
    return output


def materialize_ostfp_phrase_candidate(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    request: PhraseGenerationRequest, candidate: PhraseCandidate,
) -> ByteSequence:
    """Return one OSTFP 2.0 with three verified Phrase parts and rebind routing-only Production."""
    def replace_score(score, _identity, _value, max_bytes):
        return materialize_phrase_candidate(score, request, candidate, max_bytes).output

    output = _replace_ostfp_score_string(source, expected, "", limits, allow_assets=True,
                                         replace_score=replace_score, edit_kind="add-notes", candidate=True)
    inspect_native_ostfp_candidate(output.copy_bytes(), limits)
    return output


def _replace_ostfp_score_string(
    source: bytes | bytearray, expected: ArtifactIdentity, value: str, limits: OstfpLimits, *, allow_assets: bool,
    replace_score: Callable[[bytes, ArtifactIdentity, str, int], ByteSequence] = replace_core_title,
    edit_kind: str | None = None, candidate: bool = False,
    external_assets: Mapping[str, bytes] | None = None, reviewed_score: ArtifactIdentity | None = None,
) -> ByteSequence:
    if (not isinstance(expected, ArtifactIdentity) or not isinstance(expected.sha256, str)
            or re.fullmatch(r"[0-9a-f]{64}", expected.sha256) is None
            or type(expected.byte_length) is not int or not 0 <= expected.byte_length <= MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a SHA-256 and byte length for the original OSTFP.")
    inspect = inspect_native_ostfp_candidate if candidate else inspect_ostfp
    inspection = (inspect_edition_ostfp(source, limits, external_assets=external_assets)
                  if external_assets is not None else inspect(source, limits))
    if inspection.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the Score edit.")
    manifest = _record(parse_json(inspection.read_member("manifest.json").copy_bytes()))
    documents = _records(manifest.get("documents"))
    if external_assets is not None:
        declared = _records(manifest.get("externalAssets", []))
        if not declared or len(external_assets) != len(declared):
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected verified bytes for every external asset.", pointer="/externalAssets")
        for field in ("metadata", "extensions", "history"):
            if field in manifest:
                raise SdkError("SDK.UNSUPPORTED_FORMAT",
                               "Recovered Score edits require separate review of opaque package fields.", pointer=f"/{field}")
    if edit_kind is not None:
        reviews = _collect_musical_score_edit_reviews(
            inspection, documents, routing_only=edit_kind == "add-notes" or external_assets is not None)
        if reviews:
            if edit_kind == "velocity":
                raise OstfpVelocityEditReviewError(reviews)
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "OSTFP Score edit requires separate companion review.")
    assets = _records(manifest.get("assets"))
    outside_minimal = not allow_assets and (
        len(inspection.member_paths) != 3 or bool(assets) or bool(_records(manifest.get("bindings"))))
    old_score = inspection.score.original
    descriptor = _record(manifest.get("score"))
    expected_score = ArtifactIdentity(sha256=_digest(descriptor.get("sha256")), byte_length=old_score.byte_length)
    edited_score = replace_score(old_score.copy_bytes(), expected_score, value, limits.max_expanded_bytes)
    edited_identity = edited_score.identify()
    if reviewed_score is not None and edited_identity != reviewed_score:
        raise SdkError("SDK.STALE_ARTIFACT", "Edited Score does not match the reviewed Score.", pointer="/score")
    if edited_identity == expected_score:
        return inspection.original
    if (external_assets is None and _manifest_needs_score_review(manifest)) or outside_minimal:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "OSTFP members or metadata are outside the supported Score edit scope.")
    updated_manifest, score, trailing_members, _ = _prepare_ostfp_score_members(inspection, edited_score, limits)
    if candidate:
        handled = {"mimetype", "manifest.json", inspection.score_path, *(path for path, _ in trailing_members)}
        trailing_members.extend((path, inspection.read_member(path)) for path in inspection.member_paths if path not in handled)
    return _write_stored_ostfp(
        inspection.score_path, inspection.read_member("mimetype"), updated_manifest, score, trailing_members, limits)


def _manifest_needs_score_review(manifest: dict[str, object]) -> bool:
    return bool(_records(manifest.get("externalAssets", []))) or "metadata" in manifest or "extensions" in manifest


@dataclass(frozen=True, slots=True)
class OstfpVelocityEditReview:
    document_path: str
    role: str
    reasons: tuple[str, ...]


class OstfpVelocityEditReviewError(SdkError):
    def __init__(self, reviews: tuple[OstfpVelocityEditReview, ...]):
        super().__init__("SDK.UNSUPPORTED_FORMAT", "OSTFP velocity edit requires separate companion review.")
        self.reviews = reviews


@dataclass(frozen=True, slots=True)
class OstfpVelocityEditScope:
    archive_identity: ArtifactIdentity
    package_review_required: bool
    reviews: tuple[OstfpVelocityEditReview, ...]


def inspect_ostfp_tools_edit_scope(
    source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool = False,
    external_assets: Mapping[str, bytes | bytearray] | None = None,
) -> OstfpVelocityEditScope:
    """Inspect edit dependencies, optionally using authorized external bytes in an edition package."""
    if external_assets is not None:
        if not candidate:
            raise SdkError("SDK.INVALID_ARGUMENT", "Host-authorized external assets require edition package edit scope.")
        inspection = inspect_edition_ostfp(source, limits, external_assets=external_assets)
    else:
        inspect = inspect_native_ostfp_candidate if candidate else inspect_ostfp
        inspection = inspect(source, limits)
    manifest = _record(parse_json(inspection.read_member("manifest.json").copy_bytes()))
    return OstfpVelocityEditScope(
        inspection.original.identify(), _manifest_needs_score_review(manifest),
        _collect_musical_score_edit_reviews(inspection, _records(manifest.get("documents"))),
    )


def inspect_ostfp_velocity_edit_scope(
    source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool = False,
    external_assets: Mapping[str, bytes | bytearray] | None = None,
) -> OstfpVelocityEditScope:
    """Inspect package and companion review requirements before proposing a velocity edit."""
    return inspect_ostfp_tools_edit_scope(source, limits, candidate=candidate, external_assets=external_assets)


@dataclass(frozen=True, slots=True)
class OstfpProductionHostExtension:
    document_path: str
    production: ByteSequence
    original: ByteSequence
    data: object
    inspection_scope: str = "package"


def inspect_ostfp_production_host_extension(
    source: bytes | bytearray, limits: OstfpLimits, namespace: str, version: str, *, candidate: bool = False,
) -> OstfpProductionHostExtension | None:
    """Read one opaque Production host extension and retain the source bytes."""
    if not namespace or not version:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a host namespace and version.")
    original = ByteSequence.capture(source, limits.max_archive_bytes)
    members = read_zip(original, limits)
    manifest = _record(parse_json(members["manifest.json"].copy_bytes()))
    score = _record(manifest.get("score"))
    legacy = (not candidate and manifest.get("packageFormat") == "OSTFP" and manifest.get("packageVersion") == "1.1.0"
              and score.get("format") == "OSTF" and score.get("version") == "5.1.0")
    if not legacy:
        _inspect_ostfp_members(original, members, "6.0.0" if candidate else "5.4.0")
    descriptors = [document for document in _records(manifest.get("documents")) if document.get("role") == "productionSession"]
    if len(descriptors) > 1:
        raise _invalid("Ambiguous Production document.")
    if not descriptors:
        return None
    descriptor = descriptors[0]
    path = _string(descriptor.get("path"))
    production = members.get(path)
    if production is None:
        raise _invalid("Missing Production document.")
    value = _record(parse_json(production.copy_bytes()))
    if legacy:
        if (descriptor.get("family") != "OSTF-Production-Session" or descriptor.get("version") != "0.4.0"
                or value.get("profile") != descriptor["family"] or value.get("profileVersion") != descriptor["version"]):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected legacy Production 0.4.0.")
        score_bytes = members.get(_string(score.get("path")))
        if (score_bytes is None or score_bytes.identify().sha256 != _digest(score.get("sha256"))
                or production.identify().sha256 != _digest(descriptor.get("sha256"))):
            raise _invalid("Legacy Production or Score identity does not match.")
        score_document = _record(parse_json(score_bytes.copy_bytes()))
        pin = _record(value.get("score"))
        if (score_document.get("format") != score["format"] or score_document.get("version") != score["version"]
                or pin.get("formatVersion") != score["version"] or pin.get("sha256") != score["sha256"]):
            raise _invalid("Legacy Production Score binding does not match.")
    matches = [row for row in _records(value.get("hostExtensions", []))
               if row.get("namespace") == namespace and row.get("version") == version]
    if len(matches) > 1:
        raise SdkError("SDK.INVALID_STRUCTURE", "Ambiguous Production host extension.")
    return OstfpProductionHostExtension(path, production, original, matches[0].get("data"),
                                        "legacy-production" if legacy else "package") if matches else None


def write_candidate_audio_comp_selection(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    group_id: str, comp_id: str | None, *, retire_render_ids: tuple[str, ...] = (), retirement_history_id: str | None = None,
) -> ByteSequence:
    """Change the saved selection among existing Audio Comps in a candidate OSTFP."""
    return _write_audio_comp_selection(source, expected, limits, group_id, comp_id, True,
                                       retire_render_ids, retirement_history_id)


def write_ostfp_audio_comp_selection(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None,
) -> ByteSequence:
    """Change the saved selection while retaining OSTFP 1.4.0 and Core 5.4.0."""
    return _write_audio_comp_selection(source, expected, limits, group_id, comp_id, False)


def _write_audio_comp_selection(
    source, expected, limits, group_id, comp_id, candidate, retire_render_ids=(), retirement_history_id=None,
) -> ByteSequence:
    inspect = inspect_native_ostfp_candidate if candidate else inspect_ostfp
    project = inspect(source, limits)
    if project.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the Audio Comp selection.")
    review, manifest, production, index, group_index, mute_changes, audit_baseline_model = _prepare_candidate_audio_comp_selection(
        project, expected, group_id, comp_id, None if candidate else limits)
    retire = retirement_history_id is not None or bool(retire_render_ids)
    if review.existing_comp_id == comp_id and not retire:
        return project.original
    if review.requires_review:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Production dependents require separate Audio Comp selection review.")
    if review.render_references and not retire:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Audio Comp selection changes a saved Audio Model render participant.",
                       pointer=review.render_references[0].pointer)
    path = review.document_path
    limit = limits.max_expanded_bytes
    updated = _replace_validated_array_scalars(production.copy_bytes(), "audioTakeGroups", "activeCompId",
                                               {group_index: comp_id}, limit)
    if mute_changes:
        updated = _replace_validated_array_scalars(updated.copy_bytes(), "audioRegions", "mute", mute_changes, limit)
    if retire:
        ids = set(retire_render_ids)
        if not ids or len(ids) != len(retire_render_ids) or ids != {ref.render_id for ref in review.render_references}:
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected exactly the affected Render IDs.")
        value = _record(parse_json(production.copy_bytes()))
        muted = {region["id"] for i, region in enumerate(_records(value.get("audioRegions", [])))
                 if mute_changes.get(i, region["mute"])}
        selectable = set()
        groups = _records(value.get("audioTakeGroups", []))
        for i, group in enumerate(groups):
            active = comp_id if i == group_index else group["activeCompId"]
            visits = {visit["compId"] for visit in _records(group.get("visitSelections", []))}
            for comp in _records(group["comps"]):
                if comp["id"] == active or comp["id"] in visits or "liveSelection" in group:
                    selectable.update(comp["outputAudioRegionIds"])
        automated = {lane["target"]["audioRegionId"] for lane in _audio_region_mute_lanes(value)}
        omitted = set()
        retired_outputs = set()
        for render_index, render in enumerate(_records(value["audioModel"]["renders"])):
            if render["id"] not in ids:
                continue
            if any(region_id not in muted or region_id in selectable or region_id in automated
                   for region_id in render["outputAudioRegionIds"]):
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Retirement requires muted Render outputs outside saved, Visit, live and automated selection.")
            retired_outputs.update(render["outputAudioRegionIds"])
            omitted.add(render_index)
        updated = _omit_validated_root_array_items(updated.copy_bytes(), "renders", omitted, limit, owner_key="audioModel")
        removed_regions = set()
        for i, group in enumerate(groups):
            removed_comps = set()
            for comp_index, comp in enumerate(_records(group["comps"])):
                outputs = set(comp["outputAudioRegionIds"])
                if outputs.isdisjoint(retired_outputs):
                    continue
                if not outputs <= retired_outputs:
                    raise SdkError("SDK.UNSUPPORTED_FORMAT", "Retirement requires every output of an affected Comp.")
                removed_comps.add(comp_index)
                removed_regions.update(outputs)
            if removed_comps:
                updated = _omit_validated_root_array_items(updated.copy_bytes(), "comps", removed_comps, limit,
                                                           owner_key="audioTakeGroups", owner_index=i)
        if removed_regions:
            if any(target.get("kind") == "audioRegion" and target.get("audioRegionId") in removed_regions
                   for target in (_record(lane["target"]) for lane in _records(value.get("automation", [])))):
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Retirement would remove an automated Comp output.")
            removed_indices = {i for i, region in enumerate(_records(value["audioRegions"])) if region["id"] in removed_regions}
            updated = _omit_validated_root_array_items(updated.copy_bytes(), "audioRegions", removed_indices, limit)
    updated_manifest = _replace_validated_nested_string(
        manifest.copy_bytes(), "documents", "sha256", updated.identify().sha256, limit, index=index)
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, updated if member == path else project.read_member(member))
                for member in project.member_paths if member not in reserved]
    if retire:
        if retirement_history_id is None or re.fullmatch(r"[A-Za-z0-9_-]+", retirement_history_id) is None:
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid retirement history ID.")
        history_path = f"history/{retirement_history_id}.ostfp"
        entries = _record(parse_json(manifest.copy_bytes())).get("history")
        if (any(entry["id"] == retirement_history_id for entry in _records(entries or []))
                or any(zip_path_key(member) == zip_path_key(history_path) for member in project.member_paths)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Retirement history ID or path already exists.")
        entry = {"id": retirement_history_id, "path": history_path, "kind": "project", "formatVersion": "2.0.0",
                 **expected.as_dict()}
        if entries is None:
            updated_manifest = _insert_validated_nested_string(updated_manifest.copy_bytes(), None, "packageVersion", "history", [entry], limit)
        else:
            updated_manifest = _append_validated_root_array_member(updated_manifest.copy_bytes(), "history", entry, limit)
        trailing.append((history_path, project.original))
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated_manifest,
                                project.score.original, trailing, limits)
    verified = inspect(output.copy_bytes(), limits)
    if audit_baseline_model:
        _require_valid_baseline_comp_audio_model(verified.original, limits)
    if _audio_take_group_diagnostics(verified, 100000).diagnostics:
        raise SdkError("SDK.INVALID_STRUCTURE", "Updated Audio Take Group selection has diagnostics.")
    return verified.original


@dataclass(frozen=True, slots=True)
class CandidateAudioCompRenderReference:
    render_id: str
    region_id: str
    pointer: str


@dataclass(frozen=True, slots=True)
class CandidateAudioCompSelectionInspection:
    archive_identity: ArtifactIdentity
    document_path: str
    existing_comp_id: str | None
    requires_review: bool
    render_references: tuple[CandidateAudioCompRenderReference, ...]


def inspect_candidate_audio_comp_selection(
    source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None,
) -> CandidateAudioCompSelectionInspection:
    """Inspect saved Render references before changing the default Audio Comp selection."""
    project = inspect_native_ostfp_candidate(source, limits)
    review, *_ = _prepare_candidate_audio_comp_selection(project, project.original.identify(), group_id, comp_id)
    return review


def inspect_ostfp_audio_comp_selection(
    source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None,
) -> CandidateAudioCompSelectionInspection:
    """Inspect a fixed OSTFP 1.4.0 Audio Comp selection before saving it."""
    project = inspect_ostfp(source, limits)
    review, *_ = _prepare_candidate_audio_comp_selection(project, project.original.identify(), group_id, comp_id, limits)
    return review


def _require_valid_baseline_comp_audio_model(source: ByteSequence, limits: OstfpLimits) -> None:
    report = validate_ostfp_audio_model(source.copy_bytes(), limits)
    if report.diagnostics or report.deferred_renders:
        finding = report.diagnostics[0] if report.diagnostics else report.deferred_renders[0].blocked_by
        raise SdkError(finding.code, finding.message, pointer=finding.pointer)


def _prepare_candidate_audio_comp_selection(
    project, identity: ArtifactIdentity, group_id: str, comp_id: str | None, baseline_limits: OstfpLimits | None = None,
):
    manifest = project.read_member("manifest.json")
    manifest_value = _record(parse_json(manifest.copy_bytes()))
    documents = _records(manifest_value["documents"])
    index = next((i for i, doc in enumerate(documents) if doc.get("role") == "productionSession"), None)
    if index is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Production document.")
    path = _string(documents[index]["path"])
    production = project.read_member(path)
    value = _record(parse_json(production.copy_bytes()))
    groups = _records(value.get("audioTakeGroups", []))
    group_index = next((i for i, row in enumerate(groups) if row.get("id") == group_id), None)
    if group_index is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Take Group.")
    group = groups[group_index]
    comps = _records(group["comps"])
    if comp_id is not None and not any(comp["id"] == comp_id for comp in comps):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Comp within the selected group.")
    diagnostics = _audio_take_group_diagnostics(project, 100000).diagnostics
    if diagnostics:
        raise SdkError("SDK.INVALID_STRUCTURE", "Original Audio Take Group selection has diagnostics.", pointer=diagnostics[0].pointer)
    existing_comp_id = group["activeCompId"]
    audit_baseline_model = baseline_limits is not None and "audioModel" in value and existing_comp_id != comp_id
    if baseline_limits is not None and audit_baseline_model:
        _require_valid_baseline_comp_audio_model(project.original, baseline_limits)
    if existing_comp_id == comp_id:
        review = CandidateAudioCompSelectionInspection(identity, path, existing_comp_id, False, ())
        return review, manifest, production, index, group_index, {}, audit_baseline_model
    audio_model = _record(value.get("audioModel", {}))
    requires_review = existing_comp_id != comp_id and (
        _manifest_needs_score_review(manifest_value) or "extensions" in audio_model or bool(value.get("hostExtensions"))
        or any(doc.get("role") != "productionSession" for doc in documents))
    mutes = {region_id: comp["id"] != comp_id for comp in comps for region_id in comp["outputAudioRegionIds"]}
    regions = _records(value.get("audioRegions", []))
    mute_changes = {i: mutes[region["id"]] for i, region in enumerate(regions)
                    if region["id"] in mutes and region["mute"] != mutes[region["id"]]}
    changed_region_ids = {regions[i]["id"] for i in mute_changes}
    references = tuple(
        CandidateAudioCompRenderReference(render["id"], region_id, f"/audioModel/renders/{render_index}/{field}/{ref_index}")
        for render_index, render in enumerate(_records(audio_model.get("renders", [])))
        for field in ("coveredAudioRegionIds", "outputAudioRegionIds")
        for ref_index, region_id in enumerate(render[field])
        if region_id in changed_region_ids
    )
    review = CandidateAudioCompSelectionInspection(identity, path, existing_comp_id, requires_review, references)
    return review, manifest, production, index, group_index, mute_changes, audit_baseline_model



def replace_candidate_production_host_extension(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    namespace: str, version: str, payload: bytes,
) -> ByteSequence:
    """Replace one existing opaque payload in candidate OSTFP without rebinding Score."""
    return _edit_candidate_production_host_extension(source, expected, limits, namespace, version, "replace", payload)


def add_candidate_production_host_extension(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    namespace: str, version: str, payload: bytes,
) -> ByteSequence:
    """Append a new host extension to an existing candidate Production member."""
    return _edit_candidate_production_host_extension(source, expected, limits, namespace, version, "add", payload)


def transfer_reviewed_production_host_extension(
    source: bytes | bytearray, expected_source: ArtifactIdentity, target: bytes | bytearray,
    expected_target: ArtifactIdentity, limits: OstfpLimits,
    namespace: str, version: str, reviewed_payload: bytes,
) -> ByteSequence:
    """Apply a host-reviewed payload from a fixed OSTFP 1.4 source to a candidate."""
    source_bytes = ByteSequence.capture(source, limits.max_archive_bytes)
    target_bytes = ByteSequence.capture(target, limits.max_archive_bytes)
    payload = ByteSequence.capture(reviewed_payload, limits.max_expanded_bytes)
    if source_bytes.identify() != expected_source:
        raise SdkError("SDK.STALE_ARTIFACT", "Original source OSTFP identity does not match the migration review.")
    extension = inspect_ostfp_production_host_extension(source_bytes.copy_bytes(), limits, namespace, version)
    if extension is None or extension.inspection_scope != "package":
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "No matching host extension in reviewed OSTFP 1.4 source.")
    return add_candidate_production_host_extension(target_bytes.copy_bytes(), expected_target, limits,
                                                   namespace, version, payload.copy_bytes())


def remove_candidate_production_host_extension(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str,
) -> ByteSequence:
    """Remove a uniquely identified host extension from candidate Production."""
    return _edit_candidate_production_host_extension(source, expected, limits, namespace, version, "remove")


def replace_ostfp_plugin_state(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    channel_id: str, device_id: str, plugin_format: Literal["vst3", "clap", "au"], plugin_id: str,
    state: bytes | bytearray,
) -> ByteSequence:
    """Stage replacement of one exclusively bound native plug-in state in OSTFP 2.0."""
    replacement = ByteSequence.capture(state, limits.max_expanded_bytes)
    if not replacement.byte_length or not channel_id or not device_id or not plugin_id or plugin_format not in ("vst3", "clap", "au"):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a channel, native device identity and nonempty plug-in state.")
    project = inspect_edition_ostfp(source, limits)
    if project.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the plug-in state edit.")
    manifest = project.read_member("manifest.json")
    value = _record(parse_json(manifest.copy_bytes()))
    documents = _records(value["documents"])
    if (len(documents) != 1 or documents[0]["role"] != "productionSession"
            or _manifest_needs_score_review(value) or "history" in value):
        raise SdkError("SDK.UNSUPPORTED_FORMAT",
                       "Plug-in state edits require an OSTFP with only a Production companion and no opaque dependencies.")
    slot = next((item for item in project.inspect_production_device_chain(channel_id)
                 if item.device_id == device_id), None)
    if slot is None or slot.state_bytes is None or slot.state is None or slot.state.status != "bound":
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing bound state for the selected Production device.")
    if slot.plugin is None or slot.plugin.get("format") != plugin_format or slot.plugin.get("pluginId") != plugin_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Plug-in identity differs from the saved device.")
    path = _string(documents[0]["path"])
    production = project.read_member(path)
    production_value = _record(parse_json(production.copy_bytes()))
    resource_id = slot.state.asset_id
    bindings = _records(value["bindings"])
    binding = next((row for row in bindings if row["documentPath"] == path
                    and row["resourceKind"] == "productionAsset" and row["resourceId"] == resource_id), None)
    resource_match = next(((index, row) for index, row in enumerate(_records(production_value["assets"]))
                           if row["id"] == resource_id), None)
    asset_match = next(((index, row) for index, row in enumerate(_records(value["assets"]))
                        if binding is not None and row["id"] == binding["assetId"]), None)
    if ("audioModel" in production_value or _records(production_value.get("hostExtensions", []))
            or resource_match is None or asset_match is None):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Plug-in state lacks a supported exclusive binding.")
    resource_index, resource = resource_match
    asset_index, asset = asset_match
    if (resource["purpose"] != "pluginState" or not isinstance(resource.get("sha256"), str)
            or type(resource.get("byteLength")) is not float or asset["purpose"] != "pluginState"
            or sum(row.get("stateAssetId") == resource_id for row in _records(production_value["devices"])) != 1
            or sum(row["assetId"] == asset["id"] for row in bindings) != 1):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Plug-in state must be exclusively bound without opaque Production dependencies.")
    next_id = replacement.identify()
    if next_id == slot.state_bytes.identify():
        return project.original

    limit = limits.max_expanded_bytes
    updated = _replace_validated_array_scalars(production.copy_bytes(), "assets", "sha256",
                                              {resource_index: next_id.sha256}, limit)
    updated = _replace_validated_array_scalars(updated.copy_bytes(), "assets", "byteLength",
                                              {resource_index: next_id.byte_length}, limit)
    updated_manifest = _replace_validated_array_scalars(manifest.copy_bytes(), "assets", "sha256",
                                                       {asset_index: next_id.sha256}, limit)
    updated_manifest = _replace_validated_array_scalars(updated_manifest.copy_bytes(), "assets", "sizeBytes",
                                                       {asset_index: next_id.byte_length}, limit)
    updated_manifest = _replace_validated_nested_string(updated_manifest.copy_bytes(), "documents", "sha256",
                                                       updated.identify().sha256, limit, index=0)
    member_path = _string(asset["path"])
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, replacement if member == member_path else updated if member == path else project.read_member(member))
                for member in project.member_paths if member not in reserved]
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated_manifest,
                               project.score.original, trailing, limits)
    return inspect_edition_ostfp(output.copy_bytes(), limits).original


def _stage_ostfp_effect_chain_reorder(source, expected, limits, channel_id, before, after):
    """Stage a permutation of all effect devices in one saved Production channel."""
    if (not isinstance(channel_id, str) or not channel_id
            or not isinstance(before, (tuple, list)) or not isinstance(after, (tuple, list))
            or len(before) > 256 or len(after) != len(before)
            or not all(isinstance(key, str) and key for order in (before, after) for key in order)
            or len(set(before)) != len(before) or set(before) != set(after)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a channel and two orders of the same distinct effect IDs.")
    project, manifest, path, production, index, slots = _load_effect_edit(source, expected, limits, channel_id, before)
    if tuple(before) == tuple(after):
        return project.original
    replacements = iter(after)
    order = [next(replacements) if slot.role == "effect" else slot.device_id for slot in slots]
    updated = _replace_validated_nested_string_array(production, "channels", index, "deviceIds", order, limits.max_expanded_bytes)
    return _write_effect_edit(project, manifest, path, updated, limits)


def _load_effect_edit(source, expected, limits, channel_id, before):
    project = inspect_edition_ostfp(source, limits)
    if project.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the effect edit.")
    manifest = project.read_member("manifest.json")
    value = _record(parse_json(manifest.copy_bytes()))
    documents = _records(value["documents"])
    if (len(documents) != 1 or documents[0]["role"] != "productionSession"
            or _manifest_needs_score_review(value) or "history" in value):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Effect editing requires only a Production companion without opaque dependencies.")
    path = _string(documents[0]["path"])
    production = project.read_member(path).copy_bytes()
    data = _record(parse_json(production))
    if "audioModel" in data or _records(data.get("hostExtensions", [])):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Effect editing cannot verify Audio Model or host extension dependencies.")
    routing = project.production_routing
    if routing is None or routing.issues or routing.cycle_status != "not-detected":
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Effect editing requires resolved acyclic Production routing.")
    slots = project.inspect_production_device_chain(channel_id)
    if tuple(slot.device_id for slot in slots if slot.role == "effect") != tuple(before):
        raise SdkError("SDK.STALE_ARTIFACT", "Saved effect IDs or their order differ from the proposed before order.")
    index = next(i for i, channel in enumerate(_records(data["channels"])) if channel["id"] == channel_id)
    return project, manifest, path, production, index, slots


def _inspect_ostfp_effect_removal(source, expected, limits, channel_id, before, device_id):
    """Report standard Production dependencies that must survive device removal."""
    _, _, _, production, _, slots = _load_effect_edit(source, expected, limits, channel_id, before)
    _, _, blockers = _effect_removal_target(production, slots, device_id)
    return blockers


def _effect_removal_target(production, slots, device_id):
    match = next(((i, slot) for i, slot in enumerate(slots)
                  if slot.device_id == device_id and slot.role == "effect"), None)
    if match is None:
        raise SdkError("SDK.INVALID_ARGUMENT", "Select an effect in the expected saved chain.")
    slot_index, slot = match
    data = _record(parse_json(production))
    device_index, device = next((i, row) for i, row in enumerate(_records(data["devices"])) if row["id"] == device_id)
    if (slot.plugin is None or slot.plugin.get("format") not in ("vst3", "clap", "au")
            or "portableDspGraphId" in device):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Removal preview requires a native effect.")
    blockers = []
    if any(_record(lane["target"]).get("deviceId") == device_id for lane in _records(data.get("automation", []))):
        blockers.append("automation")
    if any(route["targetDeviceId"] == device_id for route in _records(data.get("sidechainConnections", []))):
        blockers.append("sidechain")
    return slot_index, device_index, blockers


def _stage_ostfp_native_effect_remove(source, expected, limits, channel_id, before, device_id):
    """Remove one native Production device while retaining all archived state assets."""
    project, manifest, path, production, channel_index, slots = _load_effect_edit(
        source, expected, limits, channel_id, before,
    )
    slot_index, device_index, blockers = _effect_removal_target(production, slots, device_id)
    if blockers:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Effect removal would leave a Production dependency unresolved.")
    limit = limits.max_expanded_bytes
    updated = _omit_validated_root_array_items(production, "deviceIds", {slot_index}, limit,
                                               owner_key="channels", owner_index=channel_index)
    updated = _omit_validated_root_array_items(updated.copy_bytes(), "devices", {device_index}, limit)
    return _write_effect_edit(project, manifest, path, updated, limits)


def _write_effect_edit(project, manifest, path, updated, limits, added_members=()):
    updated_manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "sha256",
                                                       updated.identify().sha256, limits.max_expanded_bytes, index=0)
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, updated if member == path else project.read_member(member))
                for member in project.member_paths if member not in reserved]
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated_manifest,
                               project.score.original, [*trailing, *added_members], limits)
    return inspect_edition_ostfp(output.copy_bytes(), limits).original


def _stage_ostfp_native_effect_insert(source, expected, limits, channel_id, before, at, device_id, plugin, state):
    """Stage a single bound native effect and its opaque state in an OSTFP."""
    limit = limits.max_expanded_bytes
    if (type(at) is not int or len(before) >= 256 or not 0 <= at <= len(before)
            or not re.fullmatch(r"effect\.[a-f0-9]{32}", device_id)
            or plugin["format"] not in ("vst3", "clap", "au")
            or not isinstance(state, bytes) or not 0 < len(state) <= limit):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a new reference effect instance and bounded native state.")
    project, manifest, path, production, index, slots = _load_effect_edit(source, expected, limits, channel_id, before)
    resource_id = device_id + "-state"
    asset_id = "package-" + resource_id
    member = "assets/" + resource_id + ".bin"
    data = _record(parse_json(production))
    inventory = _record(parse_json(manifest.copy_bytes()))
    if (member in project.member_paths or any(row["id"] == device_id for row in _records(data["devices"]))
            or any(row["id"] == resource_id for row in _records(data["assets"]))
            or any(row["id"] == asset_id for row in _records(inventory["assets"]))):
        raise SdkError("SDK.STALE_ARTIFACT", "The new effect or native state identity already exists.")
    positions = [i for i, slot in enumerate(slots) if slot.role == "effect"]
    position = positions[at] if at < len(positions) else positions[-1] + 1 if positions else len(slots)
    order = [slot.device_id for slot in slots]
    order.insert(position, device_id)
    state_bytes = ByteSequence.capture(state, limit)
    digest = state_bytes.identify().sha256
    media = {"purpose": "pluginState", "mediaType": "application/octet-stream", "sha256": digest}
    device = {"id": device_id, "role": "effect", "enabled": True, "bypass": False, "plugin": plugin,
              "stateAssetId": resource_id, "onUnavailable": "preserveAndBypass"}
    updated = _replace_validated_nested_string_array(production, "channels", index, "deviceIds", order, limit)
    updated = _append_validated_root_array_member(updated.copy_bytes(), "devices", device, limit)
    updated = _append_validated_root_array_member(updated.copy_bytes(), "assets",
                                                  {"id": resource_id, "uri": member, "byteLength": len(state), **media}, limit)
    manifest = _append_validated_root_array_member(manifest.copy_bytes(), "assets",
                                                   {"id": asset_id, "path": member, "sizeBytes": len(state), **media}, limit)
    manifest = _append_validated_root_array_member(manifest.copy_bytes(), "bindings",
                                                   {"documentPath": path, "resourceKind": "productionAsset",
                                                    "resourceId": resource_id, "assetId": asset_id}, limit)
    return _write_effect_edit(project, manifest, path, updated, limits, [(member, state_bytes)])


def replace_ostfp_sidechain_gain(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    connection_id: str, target_device_id: str, gain_db: float,
) -> ByteSequence:
    """Stage a static gain change on one saved Production sidechain connection."""
    if (not isinstance(connection_id, str) or not connection_id or not isinstance(target_device_id, str)
            or not target_device_id or type(gain_db) not in (int, float) or not -120 <= gain_db <= 24):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a connection ID, target device ID and gain between -120 and 24 dB.")
    project = inspect_edition_ostfp(source, limits)
    if project.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the sidechain gain edit.")
    manifest = project.read_member("manifest.json")
    value = _record(parse_json(manifest.copy_bytes()))
    documents = _records(value["documents"])
    if (len(documents) != 1 or documents[0]["role"] != "productionSession"
            or _manifest_needs_score_review(value) or "history" in value):
        raise SdkError("SDK.UNSUPPORTED_FORMAT",
                       "Sidechain gain edits require only a Production companion and no opaque dependencies.")
    path = _string(documents[0]["path"])
    before = project.read_member(path).copy_bytes()
    data = _record(parse_json(before))
    if "audioModel" in data or _records(data.get("hostExtensions", [])):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Sidechain gain edits cannot verify Audio Model or host extension dependencies.")
    routing = project.production_routing
    matches = [(index, route) for index, route in enumerate(_records(data.get("sidechainConnections", [])))
               if route["id"] == connection_id]
    if len(matches) != 1 or routing is None or routing.issues or routing.cycle_status != "not-detected":
        raise SdkError("SDK.UNRESOLVED_RESOURCE",
                       "Expected a unique sidechain connection in a resolved acyclic Production routing graph.")
    index, route = matches[0]
    if route["targetDeviceId"] != target_device_id:
        raise SdkError("SDK.INVALID_ARGUMENT", "Sidechain connection addresses a different saved device.")
    saved_gain = route.get("gainDb")
    if type(saved_gain) not in (float, int) or not -120 <= saved_gain <= 24:
        raise SdkError("SDK.INVALID_STRUCTURE", "Selected sidechain connection has an invalid saved gain.")
    if saved_gain == gain_db:
        return project.original

    limit = limits.max_expanded_bytes
    updated = _replace_validated_array_scalars(before, "sidechainConnections", "gainDb", {index: gain_db}, limit)
    updated_manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "sha256",
                                                       updated.identify().sha256, limit, index=0)
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, updated if member == path else project.read_member(member))
                for member in project.member_paths if member not in reserved]
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated_manifest,
                               project.score.original, trailing, limits)
    return inspect_edition_ostfp(output.copy_bytes(), limits).original


def replace_ostfp_device_automation_point(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    lane_id: str, at_tick: int, value: float,
) -> ByteSequence:
    """Stage a normalized value change at an existing Source Tick in one saved device step lane."""
    return _edit_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, "replace", value)


def insert_ostfp_device_automation_point(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits,
    lane_id: str, at_tick: int, value: float,
) -> ByteSequence:
    """Stage one new normalized point at an unoccupied Source Tick in a saved device step lane."""
    return _edit_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, "insert", value)


def remove_ostfp_device_automation_point(
    source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, lane_id: str, at_tick: int,
) -> ByteSequence:
    """Stage removal of one point from a saved device step lane with at least two points."""
    return _edit_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, "remove")


def _edit_ostfp_device_automation_point(source, expected, limits, lane_id, at_tick, action, value=None):
    if (not isinstance(lane_id, str) or not lane_id or type(at_tick) is not int or not 0 <= at_tick <= MAX_SAFE_INTEGER
            or (action != "remove" and (type(value) not in (int, float) or not 0 <= value <= 1))):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a lane ID and Source Tick." if action == "remove"
                       else "Expected a lane ID, Source Tick and normalized value in [0, 1].")
    project = inspect_edition_ostfp(source, limits)
    if project.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the automation edit.")
    manifest = project.read_member("manifest.json")
    root = _record(parse_json(manifest.copy_bytes()))
    documents = _records(root["documents"])
    if (len(documents) != 1 or documents[0]["role"] != "productionSession"
            or _manifest_needs_score_review(root) or "history" in root):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The automation edit requires one Production companion without opaque dependencies.")
    path = _string(documents[0]["path"])
    production = project.read_member(path)
    production_root = _record(parse_json(production.copy_bytes()))
    if "audioModel" in production_root or _records(production_root.get("hostExtensions", [])):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The automation edit cannot reconcile Production dependencies.")
    lanes = _records(production_root.get("automation", []))
    selected = next(((index, lane) for index, lane in enumerate(lanes) if lane.get("id") == lane_id), None)
    if selected is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Saved automation lane is missing.")
    index, lane = selected
    if (_record(lane["target"]).get("kind") != "device" or lane.get("valueType") != "number"
            or lane.get("interpolation") != "step"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a numeric device step lane.")
    old = next((row for row in project.inspect_production_automation(at_tick) if row.lane_id == lane_id), None)
    points = _records(lane["points"])
    limit = limits.max_expanded_bytes
    if action == "insert":
        if old is not None and old.source == "point":
            raise SdkError("SDK.INVALID_ARGUMENT", "The requested Source Tick already has a saved point.")
        following = next((i for i, point in enumerate(points) if point["atTick"] > at_tick), None)
        new_point = {"atTick": at_tick, "value": int(value) if value in (0, 1) else value}
        updated = _insert_validated_array_members(
            production.copy_bytes(), ("automation", index, "points"), (new_point,), limit, following,
        )
    else:
        point_index = next((i for i, point in enumerate(points) if point["atTick"] == at_tick), None)
        if point_index is None or old is None or old.source != "point":
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "The lane has no point at the requested Source Tick.")
        if action == "remove":
            if len(points) == 1:
                raise SdkError("SDK.INVALID_ARGUMENT", "A saved automation lane must retain at least one point.")
            updated = _remove_validated_array_member(
                production.copy_bytes(), ("automation", index, "points"), point_index, limit,
            )
        else:
            if old.value == value:
                return project.original
            updated = _replace_validated_nested_array_number(production.copy_bytes(), "automation", index, "points",
                                                             point_index, "value", value, limit)
    updated_manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "sha256",
                                                       updated.identify().sha256, limit, index=0)
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, updated if member == path else project.read_member(member))
                for member in project.member_paths if member not in reserved]
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated_manifest,
                               project.score.original, trailing, limits)
    reopened = inspect_edition_ostfp(output.copy_bytes(), limits)
    edited = next((row for row in reopened.inspect_production_automation(at_tick) if row.lane_id == lane_id), None)
    if action == "remove":
        if edited is None or edited.source not in ("held", "unresolved-baseline"):
            raise _invalid("Removed automation point did not reopen as an empty tick.")
    elif edited is None or edited.source != "point" or edited.value != value:
        raise _invalid("Staged automation value did not reopen.")
    return reopened.original


def _edit_candidate_production_host_extension(source, expected, limits, namespace, version, action, payload=None):
    if re.fullmatch(r"[A-Za-z0-9]+(?:\.[A-Za-z0-9-]+)+", namespace) is None or not version:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a host namespace and version.")
    project = inspect_native_ostfp_candidate(source, limits)
    if project.original.identify() != expected:
        raise SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the host extension edit.")
    manifest = project.read_member("manifest.json")
    documents = _records(_record(parse_json(manifest.copy_bytes())).get("documents"))
    index = next((i for i, doc in enumerate(documents) if doc.get("role") == "productionSession"), None)
    if index is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Production document.")
    path = _string(documents[index].get("path"))
    production = project.read_member(path)
    value = _record(parse_json(production.copy_bytes()))
    extensions = _records(value.get("hostExtensions", []))
    matches = [item for item in extensions if item.get("namespace") == namespace and item.get("version") == version]
    if len(matches) > 1:
        raise SdkError("SDK.INVALID_STRUCTURE", "Ambiguous Production host extension.")
    if action == "add" and matches:
        raise SdkError("SDK.INVALID_ARGUMENT", "Production host extension already exists.")
    if action != "add" and not matches:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Production host extension.")
    renders = _records(_record(value.get("audioModel", {})).get("renders", []))
    if renders or any(doc.get("family") == CANDIDATE_PACKAGE_EVIDENCE_FAMILY
                      or (doc.get("role") in ("expression", "dsp")
                          and "productionSha256" in _record(parse_json(project.read_member(doc["path"]).copy_bytes())))
                      for doc in documents):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Production dependencies require separate host extension edit review.")
    limit = limits.max_expanded_bytes
    source_bytes = production.copy_bytes()
    if action == "remove":
        position = next(i for i, item in enumerate(extensions) if item is matches[0])
        updated = _omit_validated_root_array_items(source_bytes, "hostExtensions", {position}, limit)
    else:
        data = _record(parse_json(ByteSequence.capture(payload, limit).copy_bytes(), require_number_round_trip=True))
        if action == "add":
            extension = {"namespace": namespace, "version": version, "data": data}
            if "hostExtensions" in value:
                updated = _append_validated_root_array_member(source_bytes, "hostExtensions", extension, limit)
            else:
                updated = _insert_validated_nested_string(source_bytes, None, "profileVersion", "hostExtensions", [extension], limit)
        else:
            updated = _rewrite_validated_object_array(source_bytes, None, "hostExtensions",
                [({}, "namespace", {}, {"data": data} if item is matches[0] else {}) for item in extensions], limit)
    digest = updated.identify().sha256
    if digest == production.identify().sha256:
        return project.original
    updated_manifest = _replace_validated_nested_string(manifest.copy_bytes(), "documents", "sha256", digest, limit, index=index)
    reserved = {"mimetype", "manifest.json", project.score_path}
    trailing = [(member, updated if member == path else project.read_member(member))
                for member in project.member_paths if member not in reserved]
    output = _write_stored_ostfp(project.score_path, project.read_member("mimetype"), updated_manifest,
                               project.score.original, trailing, limits)
    return inspect_native_ostfp_candidate(output.copy_bytes(), limits).original


def _collect_musical_score_edit_reviews(inspection, documents, *, routing_only=False) -> tuple[OstfpVelocityEditReview, ...]:
    reviews = []
    for descriptor in documents:
        path, role = descriptor["path"], descriptor["role"]
        reasons = []
        if role == "productionSession":
            production = _record(parse_json(inspection.read_member(path).copy_bytes()))
            if routing_only and (any(_records(production.get(key, [])) for key in ("devices", "audioRegions", "audioTakeGroups"))
                                 or any(asset.get("purpose") != "other" for asset in _records(production.get("assets", [])))):
                reviews.append(OstfpVelocityEditReview(path, role, ("production-routing-only-required",)))
                continue
            channels = _records(production.get("channels"))
            devices = production.get("devices", [])
            native_vst3_devices = isinstance(devices, list) and all(
                isinstance(device, dict) and device.keys() <= {"id", "role", "plugin", "enabled", "bypass", "stateAssetId", "onUnavailable"}
                and device.get("role") in ("utility", "instrument") and isinstance(device.get("enabled"), bool)
                and isinstance(device.get("bypass"), bool)
                and ("onUnavailable" not in device or device["onUnavailable"] in
                     ("reportAndPreserve", "preserveAndBypass", "preserveAndSilence"))
                and isinstance(plugin := device.get("plugin"), dict)
                and plugin.get("format") == "vst3" and {"pluginId", "name"} <= plugin.keys()
                and plugin.keys() <= {"format", "pluginId", "name", "vendor", "version", "namespace"}
                and all(isinstance(item, str) and item for item in plugin.values()) for device in devices
            )
            if (production.keys() <= {"profile", "profileVersion", "score", "channels", "automation", "notes", "devices", "assets", "audioRegions", "audioTakeGroups"}
                    and ("notes" not in production or isinstance(production["notes"], str))
                    and native_vst3_devices and inspection.production_routing is not None
                    and (not devices or not inspection.production_routing.issues) and all(
                    channel.get("kind") in ("track", "audioTrack", "bus", "master") and isinstance(channel.get("deviceIds"), list) and
                    (not channel["deviceIds"] or bool(devices)) and
                    channel.keys() <= {"id", "kind", "trackId", "name", "audioChannels", "gainDb", "pan",
                                       "mute", "solo", "soloSafe", "deviceIds", "outputChannelId", "sends"}
                    for channel in channels)):
                score = _record(parse_json(inspection.score.original.copy_bytes()))
                _validate_draft_companion_shape(role, production, score)
                assets = _records(production.get("assets", []))
                states = inspection.stored_renderers.native_states if inspection.stored_renderers is not None else ()
                state_ids = {state.asset_id for state in states}
                if any(state.status != "bound" for state in states):
                    reasons.append("production-plugin-state-unresolved")
                if any(asset.get("purpose") not in ("other", "audioSource")
                       and (asset.get("purpose") != "pluginState" or asset.get("id") not in state_ids) for asset in assets):
                    reasons.append("production-asset-purpose")
                else:
                    for asset in assets:
                        if asset.get("purpose") == "audioSource":
                            _closed(asset, "Production audio source",
                                    "id purpose uri sha256 mediaType sampleRateHz frameCount audioChannels", "byteLength")
                            if (not _integer_in(asset.get("sampleRateHz"), 1, 768000)
                                    or not _integer_in(asset.get("frameCount"), 1, MAX_SAFE_INTEGER)
                                    or not _integer_in(asset.get("audioChannels"), 1, 2)):
                                raise _invalid("Invalid Production audio source sampling metadata.")
                        else:
                            _closed(asset, "Production attachment", "id purpose uri sha256", "mediaType byteLength")
                        try:
                            inspection.resolve_resource(path, "productionAsset", _string(asset["id"]))
                        except SdkError as error:
                            if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
                                raise
                            reasons.append("production-asset-unbound")
                            break
                if inspection.production_routing is None or inspection.production_routing.cycle_status != "not-detected":
                    reasons.append("production-routing-invalid")
                elif not reasons:
                    groups = _records(production.get("audioTakeGroups", []))
                    if any(any(comp.get("outputMode") not in ("regions", "rendered") for comp in _records(group.get("comps")))
                           for group in groups):
                        reasons.append("production-audio-state")
                    if not reasons and ("audioRegions" in production or groups):
                        assets_by_id = {asset["id"]: asset for asset in assets}
                        channels_by_id = {channel["id"]: channel for channel in channels}
                        regions = _records(production.get("audioRegions", []))
                        for region in regions:
                            _closed(region, "Production audio region",
                                    "id channelId sourceAssetId startTick durationTicks sourceStartFrame sourceFrameCount playbackMode gainDb mute",
                                    "pitchPolicy fadeInTicks fadeOutTicks")
                            start, duration = region["startTick"], region["durationTicks"]
                            mode, pitch, gain = region["playbackMode"], region.get("pitchPolicy"), region["gainDb"]
                            valid_mode = (pitch in ("preserve", "followRate") if mode == "fit"
                                          else mode == "native" and "pitchPolicy" not in region)
                            if (not _integer_in(start, 0, MAX_SAFE_INTEGER)
                                    or not _integer_in(duration, 1, MAX_SAFE_INTEGER - start)
                                    or not valid_mode or type(gain) not in (int, float) or not -120 <= gain <= 24):
                                raise _invalid("Invalid Production audio region timing or playback fields.")
                            owner = channels_by_id.get(_string(region["channelId"]))
                            if (owner is None or owner.get("kind") not in ("track", "audioTrack")
                                    or _audio_member_issue(region, assets_by_id, int(duration)) is not None):
                                raise _invalid("Invalid Production audio region channel, source frames or fades.")
                        if groups:
                            if inspection.playback is None or inspection.playback.selection_issues:
                                raise _invalid("Invalid Production audio Take membership.")
                            regions_by_id = {region["id"]: region for region in regions}
                            check_anchor = _take_group_anchor_check(score, lambda: None)
                            for group in groups:
                                _closed(group, "Production audio Take Group",
                                        "id channelId startTick durationTicks takes comps activeCompId", "name sectionId visitSelections liveSelection takeSelectionHistory")
                                if "sectionId" in group:
                                    _identifier(group["sectionId"])
                                check_anchor(group, None, None)
                                for entry in _records(group.get("visitSelections", [])):
                                    _closed(entry, "Production saved Visit selection", "performancePlanId visitId compId")
                                    _identifier(entry["performancePlanId"])
                                    _identifier(entry["visitId"])
                                    if entry["compId"] is not None:
                                        _identifier(entry["compId"])
                                _identifier(group["id"])
                                _identifier(group["channelId"])
                                start, duration = group["startTick"], group["durationTicks"]
                                if (not _integer_in(start, 0, MAX_SAFE_INTEGER)
                                        or not _integer_in(duration, 1, MAX_SAFE_INTEGER - start)
                                        or ("name" in group and not isinstance(group["name"], str))):
                                    raise _invalid("Invalid Production audio Take Group.")
                                if "liveSelection" in group:
                                    policy = _closed(group["liveSelection"], "Production live selection", "mode", "candidates")
                                    for candidate in _records(policy.get("candidates", [])):
                                        _closed(candidate, "Production live selection candidate", "compId", "weight")
                                        _identifier(candidate["compId"])
                                for entry in _records(group.get("takeSelectionHistory", [])):
                                    _closed(entry, "Production selection history entry", "sequence compId", "actorId recordedAt reason")
                                    if entry["compId"] is not None:
                                        _identifier(entry["compId"])
                                    if "actorId" in entry:
                                        _identifier(entry["actorId"])
                                    if any(key in entry and not isinstance(entry[key], str) for key in ("recordedAt", "reason")):
                                        raise _invalid("Invalid Production selection history metadata.")
                                comp_ids = {_string(comp.get("id")) for comp in _records(group["comps"])}
                                _inspect_saved_take_selection(group, comp_ids.__contains__)
                                takes = _index_takes(group, lambda: None)
                                if not takes:
                                    raise _invalid("Production audio Take Group requires a candidate.")
                                for take in takes.values():
                                    _closed(take, "Production audio Take candidate", "id kind audioRegionIds", "name laneOrder parentTakeId origin ratings")
                                    if "parentTakeId" in take:
                                        _identifier(take["parentTakeId"])
                                    if "origin" in take:
                                        origin = _closed(take["origin"], "Production Take origin", "kind",
                                                         "actorId participantId sessionId proposalId commitEventId prompt createdAt model sourceUri")
                                        if origin["kind"] not in ("human", "ai", "import", "derived", "unknown"):
                                            raise _invalid("Invalid Production Take origin kind.")
                                        for key in ("actorId", "participantId", "sessionId", "proposalId", "commitEventId"):
                                            if key in origin:
                                                _identifier(origin[key])
                                        if any(key in origin and not isinstance(origin[key], str)
                                               for key in ("prompt", "createdAt", "model", "sourceUri")):
                                            raise _invalid("Invalid Production Take origin text.")
                                    for rating in _records(take.get("ratings", [])):
                                        _closed(rating, "Production Take rating", "evaluatorId score", "comment")
                                        _identifier(rating["evaluatorId"])
                                        score_value = rating["score"]
                                        if (type(score_value) not in (int, float) or not 0 <= score_value <= 1
                                                or ("comment" in rating and not isinstance(rating["comment"], str))):
                                            raise _invalid("Invalid Production Take rating.")
                                    _identifier(take["id"])
                                    refs = take["audioRegionIds"]
                                    if (take["kind"] not in ("take", "variation", "alternative")
                                            or ("name" in take and not isinstance(take["name"], str))
                                            or ("laneOrder" in take and not _integer_in(take["laneOrder"], 0, MAX_SAFE_INTEGER))
                                            or not isinstance(refs, list) or not refs):
                                        raise _invalid("Invalid Production audio Take candidate.")
                                    for ref in refs:
                                        _identifier(ref)
                                comps = _records(group["comps"])
                                for comp in comps:
                                    _closed(comp, "Production audio Comp", "id compRegions outputAudioRegionIds outputMode", "name transitions")
                                    _identifier(comp["id"])
                                    if "name" in comp and not isinstance(comp["name"], str):
                                        raise _invalid("Invalid Production Comp name.")
                                    source_ranges = []
                                    for segment in _records(comp["compRegions"]):
                                        _closed(segment, "Production Comp map", "id kind startTick durationTicks",
                                                "takeId audioRegionId" if segment.get("kind") == "source" else "")
                                        _identifier(segment["id"])
                                        begin, end = _visit_tick_range(segment["startTick"], segment["durationTicks"])
                                        if segment["kind"] != "source":
                                            continue
                                        if source_ranges and source_ranges[-1][1] == begin:
                                            source_ranges[-1] = (source_ranges[-1][0], end)
                                        else:
                                            source_ranges.append((begin, end))
                                    outputs = comp["outputAudioRegionIds"]
                                    if not isinstance(outputs, list):
                                        raise _invalid("Expected Production Comp output IDs.")
                                    transitions = _records(comp.get("transitions", []))
                                    for transition in transitions:
                                        _closed(transition, "Production Comp transition", "atTick startTick durationTicks curve")
                                    if comp["outputMode"] == "rendered" or transitions:
                                        continue
                                    output_ranges = []
                                    for ref in outputs:
                                        output = regions_by_id.get(_identifier(ref))
                                        if output is None:
                                            raise _invalid("Missing Production Comp output.")
                                        output_ranges.append(_visit_tick_range(output["startTick"], output["durationTicks"]))
                                    output_ranges.sort()
                                    next_output = 0
                                    for begin, end in source_ranges:
                                        cursor = begin
                                        while cursor < end and next_output < len(output_ranges) and output_ranges[next_output][0] == cursor:
                                            cursor = output_ranges[next_output][1]
                                            next_output += 1
                                        if cursor != end:
                                            raise _invalid("Production Comp outputs must exactly cover its source intervals.")
                                    if next_output != len(output_ranges):
                                        raise _invalid("Production Comp outputs must exactly cover its source intervals.")
                                if comps:
                                    crop_checks = []
                                    _validate_audio_comp_maps(group, (int(start), int(start + duration)), takes,
                                                              regions_by_id, assets_by_id, lambda: None, score, crop_checks,
                                                              inspection.score.original)
                                    if any(check.status != "exact" or check.gain_status != "exact" or check.fade_status != "exact"
                                           for check in crop_checks):
                                        raise _invalid("Production Comp output must match its source frames, gain and fades.")
                            def reject_interval(code, pointer):
                                raise SdkError("SDK.INVALID_STRUCTURE", f"Production audio Take interval: {code}.", pointer=pointer)
                            visit_issues = (inspection.inspect_audio_visit_override_diagnostics(100000)
                                            if any(group.get("visitSelections") for group in groups) else ())
                            if visit_issues:
                                issue = visit_issues[0]
                                raise SdkError("SDK.INVALID_STRUCTURE", f"Production audio Visit selection: {issue.code}.",
                                               pointer=issue.pointer)
                            _audit_take_intervals(production, True, lambda: None, reject_interval)
                    if reasons:
                        reviews.append(OstfpVelocityEditReview(path, role, tuple(reasons)))
                        continue
                    lanes = _records(production.get("automation", []))
                    if any(_record(lane.get("target")).get("kind") not in ("channel", "send") for lane in lanes):
                        reasons.append("production-automation-target")
                    else:
                        for lane in lanes:
                            _closed(lane, "Production mixer automation lane", "id target valueType interpolation points")
                            target = _record(lane["target"])
                            _closed(target, "Production mixer automation target",
                                    "kind channelId parameter" if target["kind"] == "channel" else "kind sendId parameter")
                            for point in _records(lane["points"]):
                                _closed(point, "Production mixer automation point", "atTick value")
                        if lanes:
                            inspection.inspect_production_automation(0)
                        continue
            if production.get("devices", []) != [] or any(
                    isinstance(channel.get("deviceIds"), list) and channel["deviceIds"] for channel in channels):
                reasons.append("production-device-routing")
            if production.keys() & {"audioModel", "audioRegions", "audioTakeGroups"}:
                reasons.append("production-audio-state")
            if not reasons:
                reasons.append("production-configuration")
        elif role == "expression":
            reasons.append("expression-state")
        elif role == "dsp":
            dsp = _record(parse_json(inspection.read_member(path).copy_bytes()))
            reasons.append("dsp-graph")
            if _records(dsp.get("renderAlternatives", [])):
                reasons.append("dsp-retained-render")
        else:
            reasons.append("companion-role")
        reviews.append(OstfpVelocityEditReview(path, role, tuple(reasons)))
    return tuple(reviews)


def _prepare_ostfp_score_members(
    inspection: OstfpInspection, score: ByteSequence, limits: OstfpLimits,
) -> tuple[ByteSequence, ByteSequence, list[tuple[str, ByteSequence]], dict[str, str]]:
    manifest_bytes = inspection.read_member("manifest.json").copy_bytes()
    manifest = _record(parse_json(manifest_bytes))
    documents = _records(manifest.get("documents"))
    identity = score.identify()
    updated_manifest = _replace_validated_nested_string(
        manifest_bytes, "score", "sha256", identity.sha256, limits.max_expanded_bytes)
    trailing_members: list[tuple[str, ByteSequence]] = []
    digests = {inspection.score_path: identity.sha256}
    companions: list[tuple[str, dict[str, object], ByteSequence]] = []
    production_identity = None
    for descriptor in documents:
        path, role = _string(descriptor.get("path")), _string(descriptor.get("role"))
        data = inspection.read_member(path).copy_bytes()
        document = _record(parse_json(data))
        if _companion_needs_score_review(role, document):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "OSTFP companion requires separate Score edit review.")
        updated = _replace_validated_nested_string(data, "score", "sha256", identity.sha256, limits.max_expanded_bytes)
        if role == "productionSession":
            production_identity = updated.identify()
        companions.append((path, document, updated))
    for i, (path, document, updated) in enumerate(companions):
        if "productionSha256" in document and production_identity is not None:
            updated = _replace_validated_nested_string(
                updated.copy_bytes(), None, "productionSha256", production_identity.sha256, limits.max_expanded_bytes)
        sha256 = updated.identify().sha256
        updated_manifest = _replace_validated_nested_string(
            updated_manifest.copy_bytes(), "documents", "sha256", sha256, limits.max_expanded_bytes, index=i)
        digests[path] = sha256
        trailing_members.append((path, updated))
    for asset in _records(manifest.get("assets")):
        path = _string(asset.get("path"))
        trailing_members.append((path, inspection.read_member(path)))
    return updated_manifest, score, trailing_members, digests
