import { ByteSequence } from "./index.js";
import { SdkError } from "./errors.js";
import type { Diagnostic, DiagnosticCode } from "./errors.js";
import { addCoreSubtitle, inspectCoreVersion, previewCoreSubtitleAddition, previewCoreSubtitleEdit, previewCoreSubtitleRemoval, previewCoreTitleEdit, removeCoreSubtitle, replaceCoreSubtitle, replaceCoreTitle } from "./core.js";
import type { CoreInspection, CoreReadVersion, CoreSubtitleEditPreview, CoreSubtitlePresenceEditPreview, CoreTitleEditPreview } from "./core.js";
import { requireCandidateMetadataExtensionReview } from "./core.js";
import { validateNativeOstfpHistory } from "./native-history.js";
import { inspectBoundCandidateSessionSnapshot, inspectBoundDraftSessionSnapshot, inspectBoundScorePerformancePlanRoute, inspectPlanParts, inspectTimedPlayingRoles, preparedSessionCandidateFamily, preparedSessionCandidateVersion } from "./native-session.js";
import { buildPackageEvidence, candidatePackageEvidenceFamily, candidatePackageEvidenceVersion, packageEvidenceFamily, packageEvidenceVersion, verifyPackageEvidenceMember, type PackageEvidenceRole } from "./package-evidence.js";
import { appendValidatedRootArrayMember, insertValidatedArrayMembers, removeValidatedArrayMember, validatedDecimalArrayFieldRatios } from "./json.js";

import type { ArtifactIdentity } from "./index.js";
import { insertValidatedNestedString, omitValidatedRootArrayItems, parseJson, removeValidatedNestedString, replaceValidatedArrayScalars, replaceValidatedNestedArrayNumber, replaceValidatedNestedString, rewriteValidatedObjectArray } from "./json.js";
import { finiteVisit, inspectEditionCore, orderedFiniteVisits, savedVisitCompOverrides, uniqueVisitRecord, visitSourceRanges, visitTickRange } from "./validation.js";
import { inspectCoreResourceStructure, inspectCoreSpecialTrackReferences, inspectCoreTakeGroups, inspectManifestAssetStructure, inspectManifestStructure, inspectProductionAssetRows, inspectResourceRows } from "./validation.js";
import { auditClipChoiceDependencies, auditTakeIntervals, coreTakeMigrationBlockers, indexTakes, inspectCoreTakeGroupIdentities, inspectSavedTakeSelection, takeGroupAnchorCheck } from "./validation.js";
import type { CoreTakeGroupDiagnostic, TakeGroupReferenceCode, TakeIntervalCode, TakeSelectionDiagnosticCode } from "./validation.js";
import { measureStoredOstfp, readZip, writeStoredOstfp } from "./zip.js";
import type { OstfpLimits } from "./zip.js";
import { copyDraftClipVelocityEdits, copyDraftVelocityChanges, writeDraftCoreCompOutputVelocities, writeDraftCoreNoteVelocities, writeDraftCoreVelocityBatch,
  type DraftClipVelocityEdit, type DraftToolTake, type DraftVelocityChange } from "./tool-velocity-host.js";
import { writeDraftCoreScaleAdditions } from "./tool-scale.js";
import { writeDraftCoreNoteSplits } from "./tool-note-split.js";
import { copyDraftToolProposal } from "./tool-negotiation.js";
import { materializeHarmonyCandidate, type HarmonyCandidate, type HarmonyGenerationRequest } from "./music-generation.js";
import { materializeMelodyCandidate, type MelodyCandidate, type MelodyGenerationRequest } from "./melody-generation.js";
import { materializePhraseCandidate, type PhraseCandidate, type PhraseGenerationRequest } from "./phrase-generation.js";
import { zipPathKey } from "./zip-path.js";
import { inspectNotation, inspectCoreVocalReferences, createDraftEntityResolver, inspectDraftEntityRefs, inspectInterchange, inspectInterchangeTargets } from "./core-references.js";

type RecordValue = Record<string, unknown>;
export const draftCompanionVersions: ReadonlyMap<string, string> = new Map([
  ["productionSession", "0.8.0-draft.1"], ["expression", "1.1.0-draft.1"], ["dsp", "1.1.0-draft.1"],
]);
export const draftAuthoredDspExample = "OSTF-Authored-DSP-Example";

export function isDraftAuthoredDspExample(bytes: ByteSequence): boolean {
  let document: RecordValue;
  try {
    document = record(parseJson(bytes.copyBytes()));
  } catch (error) {
    if (error instanceof SdkError) return false;
    throw error;
  }
  return document.format === draftAuthoredDspExample && document.version === "1.0.0" &&
    document.authorship === "authored-fixture" && document.executed === false && document.verificationPerformed === false;
}
const active = new Map([
  ["productionSession", ["OSTF-Production-Session", "0.7.0", "productionAsset"]],
  ["distributedSession", ["OSTF-Distributed-Session-0.7", "0.7"]],
  ["generation", ["OSTF-Generative-Music", "1.1.0", "generationResource"]],
  ["expression", ["OSTF-Musical-Expression", "1.0.0", "expressionResource"]],
  ["dsp", ["OSTF-Portable-DSP", "1.0.0", "dspResource"]],
  ["reproducibility", ["OSTF-Reproducibility", "1.0.0", "reproducibilityResource"]],
]);

const supplements = new Map([
  ["OSTF-Generation-Exchange", { familyKey: "protocol", versionKey: "protocolVersion", versions: ["1.0.0", "1.1.0"] }],
  ["OSTF-Efficient-Exchange", { familyKey: "protocol", versionKey: "protocolVersion", versions: ["1.0.0"] }],
  ["OSTF-Implementation-Profile", { familyKey: "profile", versionKey: "profileVersion", versions: ["1.0.0"] }],
  ["OSTF-Lite", { familyKey: "format", versionKey: "version", versions: ["1.0.0"] }],
]);

const editionProfiles = new Map<string, readonly [string, string]>([
  ["distributedSession", ["OSTF-Distributed-Session-0.8", "0.8"]],
  ["generation", ["OSTF-Generative-Music", "1.2.0"]],
  ["reproducibility", ["OSTF-Reproducibility", "1.1.0"]],
]);

const reservedSupplementFamilies = new Set([
  "OSTF", "OSTFP", draftAuthoredDspExample, preparedSessionCandidateFamily, candidatePackageEvidenceFamily,
  "OSTF-Draft-Distributed-Session", packageEvidenceFamily, ...[...active.values()].map(([family]) => family),
]);

const resourceKinds = new Map<string, readonly string[]>([
  ["coreResource", ["audio", "midi", "text", "other"]],
  ["productionAsset", ["pluginState", "renderedAudio", "other", "audioSource"]],
  ["generationResource", ["snapshot-project", "engine-state", "parameters", "evidence", "other"]],
  ["expressionResource", ["vocabulary", "calibration", "mapping", "evidence", "other"]],
  ["dspResource", ["coefficients", "state", "evidence", "other"]],
  ["reproducibilityResource", ["source", "reference", "output", "recipe", "state", "environment", "evidence", "document", "other"]],
]);

export interface UnboundOstfpResource {
  readonly documentPath: string;
  readonly resourceKind: string;
  readonly resourceId: string;
}

export type OstfpResourceMetadataIssue =
  | "coefficient-byte-length"
  | "sample-rate"
  | "audio-channels"
  | "source-frame-range"
  | "sample-loop-range";

export interface OstfpResourceUseInspection {
  readonly dspGraphId: string | null;
  readonly metadataIssues: readonly OstfpResourceMetadataIssue[];
  readonly documentPath: string;
  readonly sourcePointer: string;
  readonly targetDocumentPath: string | null;
  readonly resourceKind: string;
  readonly resourceId: string;
  readonly status: "bound" | "unbound" | "undeclared" | "wrong-kind" | "missing-production" | "missing-production-pin";
}

export interface OstfpSidechainInspection {
  readonly id: string;
  readonly sourceChannelId: string;
  readonly targetPortId: string;
  readonly enabled: boolean;
  readonly status: "unknown-port" | "duplicate-target" | "invalid-target" | "missing-source" | "invalid-source" | "width-mismatch" | "disabled" | "mapped";
}

export interface OstfpPortableRoutingInspection {
  readonly channelId: string | null;
  readonly slotStatus: "missing-slot" | "ambiguous-slot" | "slot-width-mismatch" | "mapped";
  readonly sidechains: readonly OstfpSidechainInspection[];
  readonly missingRequiredSidechainPortIds: readonly string[];
}

export interface OstfpPortableDeviceInspection {
  readonly routing: OstfpPortableRoutingInspection | null;
  readonly deviceId: string;
  readonly enabled: boolean;
  readonly bypass: boolean;
  readonly graphId: string | null;
  readonly status: "disabled" | "missing-graph" | "role-mismatch" | "missing-production-pin" | "invalid-connections" | "instantaneous-cycle" | "mapped";
  readonly outputNodeIds: readonly string[];
  readonly resourceUses: readonly OstfpResourceUseInspection[];
}

export interface OstfpProductionRoute {
  readonly kind: "output" | "send" | "sidechain";
  readonly sourceChannelId: string;
  readonly targetChannelId: string;
  readonly enabled: boolean;
  readonly id?: string;
}

export interface OstfpProductionRoutingInspection {
  readonly edges: readonly OstfpProductionRoute[];
  readonly issues: readonly { readonly path: string; readonly code: string }[];
  readonly cycleStatus: "detected" | "indeterminate" | "not-detected";
}

type AudioRegionSelection = "ordinary" | "muted" | "selected-comp" | "inactive-comp" | "candidate" | "conflict";

export interface OstfpPlaybackRegionInspection {
  readonly id: string;
  readonly channelId: string;
  readonly sourceAssetId: string;
  readonly selection: AudioRegionSelection;
  readonly status: "not-required" | "selection-conflict" | "invalid-channel" | "undeclared" | "wrong-kind" | "source-frame-range" | "bound" | "unbound";
}

export interface OstfpAudioSelectionDiagnostic {
  readonly code: "missing-region" | "conflicting-region" | "invalid-take-group-channel" | "missing-active-comp" |
    "managed-region-automation" |
    "duplicate-visit-override" | "unresolved-finite-visit" | "invalid-visit-source" |
    "visit-override-outside-group" | "unresolved-visit-comp" | AudioTransitionCode | AudioMemberCode | AudioCropDiagnosticCode | TakeSelectionDiagnosticCode | TakeGroupReferenceCode | TakeIntervalCode;
  readonly documentPath: string;
  readonly pointer: string;
  readonly subjectId: string;
  readonly cropCheck?: OstfpAudioCropCheck;
}

type AudioCropDiagnosticCode =
  "crop-phase-differs" | "crop-gain-differs" | "crop-fade-differs" | "crop-fade-unrepresentable";

export interface OstfpPlaybackInspection {
  readonly selectionDiagnostics: readonly OstfpAudioSelectionDiagnostic[];
  readonly regions: readonly OstfpPlaybackRegionInspection[];
  readonly selectionIssues: readonly string[];
}

type OstfpStoredAssetStatus = "bound" | "unbound" | "undeclared" | "wrong-kind";

export interface OstfpNativeStateInspection {
  readonly deviceId: string;
  readonly assetId: string;
  readonly requiredBySavedSelection: boolean;
  readonly status: OstfpStoredAssetStatus | "missing-plugin";
}

export interface OstfpRenderAlternativeInspection {
  readonly id: string;
  readonly relationship?: "unassessed" | "approximation";
  readonly basis?: "author-declaration" | "authored-fixture";
  readonly deviceId: string;
  readonly graphId: string;
  readonly assetId: string;
  readonly assetStatus: OstfpStoredAssetStatus;
  readonly regionIds: readonly string[];
  readonly savedRegionIds: readonly string[];
  readonly issues: readonly string[];
}

export interface OstfpStoredRenderersInspection {
  readonly nativeStates: readonly OstfpNativeStateInspection[];
  readonly alternatives: readonly OstfpRenderAlternativeInspection[];
}

export interface OstfpAudioVisitSegment {
  readonly sourceStartTick: number;
  readonly sourceEndTick: number;
  readonly visitStartTick: number;
  readonly visitEndTick: number;
  readonly entry: "visit-entry" | "continuous" | "hard-cut";
}

export type OstfpNativePhase = Readonly<{
  mode: "native"; sourceStartFrame: number; sourceFrameCount: number;
} & (
  { status: "missing-sample-rate" | "invalid-tempo-map" | "missing-tempo" | "precision-limit" } |
  { status: "integrated"; start: { readonly numerator: string; readonly denominator: string };
    end: { readonly numerator: string; readonly denominator: string };
    exhaustion: "exhausted-at-entry" | "reaches-window-end" | "within-window" }
)>;

export interface OstfpAudioVisitSlice {
  readonly regionId: string;
  readonly assetId: string;
  readonly segmentIndex: number;
  readonly startTick: number;
  readonly endTick: number;
  readonly visitStartTick: number;
  readonly visitEndTick: number;
  readonly regionStartOffsetTicks: number;
  readonly regionEndOffsetTicks: number;
  readonly regionDurationTicks: number;
  readonly phase: Readonly<
    OstfpNativePhase |
    { mode: "fit"; denominator: string; startNumerator: string; endNumerator: string }
  >;
}

export interface OstfpAudioCropCheck {
  readonly groupId: string;
  readonly compId: string;
  readonly outputRegionId: string;
  readonly candidateRegionId: string | null;
  readonly status: "exact" | "differs" | "unresolved";
  readonly gainStatus: "exact" | "differs" | "unresolved";
  readonly fadeStatus: "exact" | "differs" | "unrepresentable" | "unresolved";
  readonly idealFrameRange: Readonly<{
    start: Readonly<{ numerator: string; denominator: string }>;
    end: Readonly<{ numerator: string; denominator: string }>;
  }> | null;
}

export interface OstfpAudioVisitInspection {
  readonly cropChecks: readonly OstfpAudioCropCheck[];
  readonly groups: readonly { readonly groupId: string; readonly compId: string | null; readonly source: "saved" | "visit" }[];
  readonly segments: readonly OstfpAudioVisitSegment[];
  readonly slices: readonly OstfpAudioVisitSlice[];
}

export interface OstfpLiveAudioOptions {
  readonly manualCompId?: string | null;
  readonly launchIndex?: number;
  readonly unitDraw?: number;
}

export interface OstfpLiveAudioInspection {
  readonly groupId: string;
  readonly compId: string | null;
  readonly source: "saved" | "manual" | "cycle" | "random" | "weighted" | "fallback";
  readonly fallbackReason: "unknown-manual-comp" | "missing-launch-index" | "missing-unit-draw" | null;
  readonly regionIds: readonly string[];
}

export interface OstfpAutomationValue {
  readonly laneId: string;
  readonly targetKind: string;
  readonly targetId: string;
  readonly parameter: string;
  readonly source: "static" | "point" | "linear" | "held" | "unresolved-baseline" | "outside-region";
  readonly value: number | boolean | null;
}

export interface OstfpPlaybackAtRegion {
  readonly id: string;
  readonly channelId: string;
  readonly assetId: string;
  readonly selection: AudioRegionSelection;
  readonly regionMuted: boolean;
  readonly channelMuted: boolean | null;
  readonly status: OstfpPlaybackRegionInspection["status"];
}

export interface OstfpPlaybackRouteAt extends OstfpProductionRoute {
  readonly gate: "passes" | "disabled" | "muted" | "unresolved";
  readonly tapPoint: "preFader" | "postFader" | null;
}

export interface OstfpSoloInspection {
  readonly active: boolean;
  readonly selectedSourceChannelIds: readonly string[];
  readonly sourceChannelIdsWithMasterPath: readonly string[];
  readonly eligibleSidechainIds: readonly string[];
}

export interface OstfpPlaybackRoutingAt {
  readonly solo: OstfpSoloInspection | null;
  readonly edges: readonly OstfpPlaybackRouteAt[];
  readonly masterPathChannelIds: readonly string[] | null;
}

export interface OstfpPlaybackAtInspection {
  readonly routing: OstfpPlaybackRoutingAt;
  readonly sourceTick: number;
  readonly regions: readonly OstfpPlaybackAtRegion[];
  readonly deviceStates: readonly { readonly deviceId: string; readonly enabled: boolean; readonly bypass: boolean }[];
  readonly portableDevices: readonly OstfpPortableDeviceInspection[];
  readonly nativeStateRequirements: readonly Pick<OstfpNativeStateInspection, "deviceId" | "assetId" | "status">[];
}

export interface OstfpVisitScoreTrackInspection {
  readonly trackId: string;
  readonly channelId: string | null;
  readonly enabled: boolean;
  readonly realization: "fixed" | "open" | "silent" | "unspecified";
  readonly realizationSource: "part" | "plan-default";
  readonly playingRole: string | null;
  readonly playingRoleSource: "visit-part" | "direction" | "track" | null;
  readonly status: "track-disabled" | "fixed-input" | "requires-realization" | "silent" | "unspecified";
  readonly soloSelected: boolean | null;
  readonly masterPath: boolean | null;
}

export interface OstfpMidiEntryWarning {
  readonly trackId: string;
  readonly clipId: string;
  readonly eventId: string;
  readonly eventType: "controlChange" | "programChange" | "pitchBend";
  readonly channel: number | null;
  readonly sourceEventTick: number;
  readonly sourceEntryTick: number;
  readonly busId: string | null;
  readonly busStatus: "resolved" | "undeclared" | "missing" | "ambiguous";
  readonly effectiveChannel: number | null;
}

export interface OstfpMidiEntryOrder {
  readonly event: OstfpMidiEntryWarning;
  readonly controller: number | null;
  readonly order: number;
  readonly value: number;
  readonly orderStatus: "unique-key" | "tied-key" | "unresolved-route";
}

export interface OstfpMidiEntryState {
  readonly busId: string;
  readonly channel: number;
  readonly eventType: OstfpMidiEntryWarning["eventType"];
  readonly controller: number | null;
  readonly sourceEntryTick: number;
  readonly value: number | null;
  readonly status: "explicit" | "tied-key";
}

export interface OstfpMidiEntryProgram {
  readonly program: OstfpMidiEntryOrder;
  readonly bankMsb: number | null;
  readonly bankLsb: number | null;
  readonly status: "explicit" | "missing-bank" | "ambiguous-order";
}

export interface OstfpFixedVisitEvents {
  readonly midiEntryPrograms: readonly OstfpMidiEntryProgram[];
  readonly midiEntryState: readonly OstfpMidiEntryState[];
  readonly midiEntryOrder: readonly OstfpMidiEntryOrder[];
  readonly midiEntryWarnings: readonly OstfpMidiEntryWarning[];
  readonly gates: readonly { readonly trackId: string; readonly clipId: string; readonly noteId: string;
    readonly sourceAttackTick: number; readonly sourceReleaseTick: number; readonly onset: boolean;
    readonly cut: boolean; readonly conditional: boolean }[];
  readonly midiEvents: readonly { readonly trackId: string; readonly clipId: string; readonly eventId: string;
    readonly targetNoteId: string | null; readonly status: "untargeted" | "target-not-active" | "conditional-target" | "target-active" }[];
  readonly unsupportedTrackIds: readonly string[];
  readonly clipChoiceDependencyDiagnostics: readonly CoreTakeGroupDiagnostic[];
}

export interface OstfpVisitPlaybackInspection {
  readonly fixedEvents: OstfpFixedVisitEvents;
  readonly scoreTracks: readonly OstfpVisitScoreTrackInspection[];
  readonly visitTick: number;
  readonly segmentIndex: number;
  readonly visit: OstfpAudioVisitInspection;
  readonly playback: OstfpPlaybackAtInspection;
}

export interface OstfpInspection<Version extends CoreReadVersion = "5.4.0"> {
  inspectPreparedSessionRoute(): Readonly<{ planId: string; visitId: string; anchorIndex: number;
    route: ReturnType<typeof inspectBoundScorePerformancePlanRoute> }> | null;
  inspectPerformancePlanRoute(planId: string): ReturnType<typeof inspectBoundScorePerformancePlanRoute>;
  inspectProductionDeviceChain(channelId: string): readonly OstfpProductionDeviceSlot[];
  inspectAudioVisitOverrideDiagnostics(maxChecks: number, includeSavedSelection?: boolean): readonly OstfpAudioSelectionDiagnostic[];
  inspectVisitPlayback(planId: string, visitId: string, visitTick: number, maxChecks: number): OstfpVisitPlaybackInspection;
  inspectPlaybackAt(sourceTick: number): OstfpPlaybackAtInspection;
  inspectProductionAutomation(sourceTick: number): readonly OstfpAutomationValue[];
  inspectLiveAudioComp(groupId: string, options?: OstfpLiveAudioOptions): OstfpLiveAudioInspection;
  validateVisitAudioModel(planId: string, visitId: string, maxChecks: number, maxIntervals: number): { readonly checkedIntervals: number; readonly visitEndTick: number };
  inspectAudioVisit(planId: string, visitId: string, maxChecks: number): OstfpAudioVisitInspection;
  readonly storedRenderers: OstfpStoredRenderersInspection | null;
  readonly playback: OstfpPlaybackInspection | null;
  readonly productionRouting: OstfpProductionRoutingInspection | null;
  readonly portableDeviceDependencies: readonly OstfpPortableDeviceInspection[];
  readonly scope: "manifest-member-bindings";
  readonly original: ByteSequence;
  readonly score: CoreInspection<Version>;
  readonly history?: Awaited<ReturnType<typeof validateNativeOstfpHistory>>;
  readonly scorePath: string;
  readonly memberPaths: readonly string[];
  readonly opaqueDocumentPaths: readonly string[];
  readonly requiredOpaqueDocumentPaths: readonly string[];
  readonly dspGraphIds: readonly string[];
  readonly resourceUses: readonly OstfpResourceUseInspection[];
  readonly unboundResources: readonly UnboundOstfpResource[];
  readonly unresolvedExternalAssetIds: readonly string[];
  /** Return the verified host-supplied snapshot of a Manifest external asset. */
  resolveExternalAsset?(assetId: string): ByteSequence;
  readMember(path: string): ByteSequence;
  resolveResource(documentPath: string, resourceKind: string, resourceId: string): ByteSequence;
}

/** Package reader result with source-frame calculations and detector-route inspection. */
export interface OpenedOstfp<Version extends CoreReadVersion = "5.4.0"> extends OstfpInspection<Version> {
  /** Read a bound fit Region's exact source frame at an in-range Source Tick. */
  inspectFitAudioRegionFrame(regionId: string, sourceTick: number, maxChecks: number): OstfpFitAudioRegionFrame;
  /** Map output frames from the start of an ordered finite Plan to exact original Source Ticks. */
  inspectPlanSourceTicks(planId: string, outputFrames: readonly number[], sampleRateHz: number, maxChecks: number):
    readonly OstfpPlanSourceTick[];
  /** Map ordered integer or rational Source Ticks with one bound Region lookup. */
  inspectFitAudioRegionFrames(regionId: string,
    sourceTicks: readonly (number | readonly [number, number] | OstfpPlanSourceTick["sourceTick"])[],
    maxChecks: number): readonly OstfpFitAudioRegionFrame["sourceFrame"][];
  /** Map Source Ticks to the native crop, with null for positions without a source frame. */
  inspectNativeAudioRegionFrames(regionId: string,
    sourceTicks: readonly (number | readonly [number, number] | OstfpPlanSourceTick["sourceTick"])[],
    maxChecks: number): readonly (OstfpPlanSourceTick["sourceTick"] | null)[];
  inspectNativeAudioRegionPlacement(regionId: string, maxChecks: number): OstfpNativeAudioRegionPlacement;
  inspectNativeAudioRegionPlacements(regionIds: readonly string[], maxChecks: number): readonly OstfpNativeAudioRegionPlacement[];
  inspectProductionSidechain(connectionId: string): OstfpProductionSidechain;
  inspectProductionSidechains(deviceId: string): readonly OstfpProductionSidechain[];
  inspectNativeSidechainBinding(connectionId: string, port: OstfpNativeSidechainPort): OstfpNativeSidechainBindingStatus;
}

/** A sidechain input observed on one loaded device by a host adapter. */
export interface OstfpNativeSidechainPort {
  readonly deviceId: string;
  readonly format: "clap" | "vst3" | "au";
  readonly pluginId: string;
  readonly portId: string;
  readonly channels: number;
}

export type OstfpNativeSidechainBindingStatus = "device-mismatch" | "port-mismatch" | "width-mismatch" | "disabled" | "matched";

/** Saved connection, destination and source controls in a resolved Production routing graph. */
export interface OstfpProductionSidechain {
  readonly id: string;
  readonly sourceChannelId: string;
  readonly sourceChannels: 1 | 2;
  readonly sourceGainDb: number;
  /** The saved source pan, when present in the Production channel. */
  readonly sourcePan?: number;
  readonly sourceMuted: boolean;
  readonly targetChannelId: string;
  readonly targetDeviceId: string;
  readonly targetPortId: string;
  readonly tapPoint: "preFader" | "postFader";
  readonly followMute: boolean;
  readonly gainDb: number;
  readonly enabled: boolean;
}

export interface OstfpProductionDeviceSlot {
  readonly deviceId: string;
  readonly role: string;
  readonly enabled: boolean;
  readonly bypass: boolean;
  readonly onUnavailable: "reportAndPreserve" | "preserveAndBypass" | "preserveAndSilence" | null;
  readonly plugin: Readonly<RecordValue> | null;
  readonly state: OstfpNativeStateInspection | null;
  readonly stateBytes: ByteSequence | null;
}

/** Internal error used to preserve the location and ID of an external manifest asset. */
export class ExternalAssetError extends SdkError {
  constructor(code: DiagnosticCode, message: string, readonly assetId: string, pointer: string) {
    super(code, message, pointer);
  }
}

export class ManifestBindingError extends SdkError {
  constructor(readonly resourceId: string, index: number, cause: string) {
    super("SDK.INVALID_MANIFEST", cause, "/bindings/" + index);
  }
}

export class MemberDeclarationError extends SdkError {
  constructor(path: string, pointer: string, readonly targetId: string | undefined, duplicate: boolean) {
    const cause = duplicate ? "is declared more than once" : "is absent from the ZIP";
    super("SDK.INVALID_MANIFEST", `Declared member ${JSON.stringify(path)} ${cause}.`, pointer);
  }
}

export class MemberIdentityError extends SdkError {
  constructor(cause: string, readonly manifestPointer: string, readonly targetId: string | undefined) {
    super("SDK.INVALID_MANIFEST", cause);
  }
}

export class CompanionProfileError extends SdkError {
  constructor(message: string, readonly memberPath: string, pointer: string, readonly documentId: string,
              code: DiagnosticCode = "SDK.INVALID_MANIFEST") {
    super(code, message, pointer);
  }
}

function invalid(message: string, pointer?: string): never {
  throw new SdkError("SDK.INVALID_MANIFEST", message, pointer);
}

function record(value: unknown): RecordValue {
  if (value === null || typeof value !== "object" || Array.isArray(value)) invalid("Expected a manifest or document object.");
  return value as RecordValue;
}

function records(value: unknown): RecordValue[] {
  if (!Array.isArray(value)) invalid("Expected an array of objects.");
  return value.map(record);
}

function requiredString(value: unknown): string {
  if (typeof value !== "string" || value.length === 0) invalid("Expected a nonempty string.");
  return value;
}

function identifier(value: unknown): string {
  const id = requiredString(value);
  if (!/^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}(?![\s\S])/.test(id)) invalid("Invalid manifest identifier.");
  return id;
}

function closed(value: unknown, context: string, required: string, optional = ""): RecordValue {
  const result = record(value);
  const keys = required.split(" ");
  const allowed = new Set([...keys, ...optional.split(" ").filter(Boolean)]);
  if (keys.some((key) => !Object.hasOwn(result, key)) ||
      Object.keys(result).some((key) => !allowed.has(key))) {
    invalid(context + " has missing or undeclared fields.");
  }
  return result;
}

function validateDraftCompanionShape(role: string, document: RecordValue, score: RecordValue, draftTrackFreezes = false): void {
  if (role === "productionSession") {
    closed(document, "Draft Production", "profile profileVersion score channels",
      "devices assets automation notes hostExtensions audioRegions sidechainConnections audioTakeGroups audioModel" +
        (draftTrackFreezes ? " trackFreezes" : ""));
    if (document.hostExtensions !== undefined) {
      for (const extension of records(document.hostExtensions)) {
        closed(extension, "Production host extension", "namespace data", "version");
        if (!/^[A-Za-z0-9]+(?:\.[A-Za-z0-9-]+)+$/u.test(requiredString(extension.namespace))) {
          invalid("Invalid Production host extension namespace.");
        }
        if (extension.version !== undefined) requiredString(extension.version);
        record(extension.data);
      }
    }
    if (!Array.isArray(document.channels)) invalid("Expected an array of objects.", "/channels");
    const channels = document.channels.map((channel, index) => {
      if (!channel || typeof channel !== "object" || Array.isArray(channel)) {
        invalid("Expected a channel object.", `/channels/${index}`);
      }
      return record(channel);
    });
    if (!channels.length) invalid("Draft Production requires at least one channel.", "/channels");
    const tracks = new Map<string, number>();
    for (const track of records(score.tracks)) {
      const id = requiredString(track.id);
      tracks.set(id, (tracks.get(id) ?? 0) + 1);
    }
    const gain = (value: unknown) => typeof value === "number" && value >= -120 && value <= 24;
    const id = (value: unknown) => typeof value === "string" && value.length > 0 && !/\s/u.test(value);
    for (const channel of channels) {
      closed(channel, "Draft Production channel", "id kind audioChannels gainDb pan mute solo soloSafe deviceIds", "name trackId outputChannelId sends");
      const devices = channel.deviceIds;
      if (!id(channel.id) || !["track", "audioTrack", "bus", "master"].includes(channel.kind as string) ||
          (channel.audioChannels !== 1 && channel.audioChannels !== 2) || !gain(channel.gainDb) ||
          typeof channel.pan !== "number" || !(channel.pan >= -1 && channel.pan <= 1) ||
          [channel.mute, channel.solo, channel.soloSafe].some(value => typeof value !== "boolean") ||
          !Array.isArray(devices) || !devices.every(id) || new Set(devices).size !== devices.length ||
          (channel.outputChannelId !== undefined && !id(channel.outputChannelId))) invalid("Invalid draft Production channel fields.");
      if (channel.name !== undefined) requiredString(channel.name);
      if (channel.kind === "track" ? tracks.get(requiredString(channel.trackId)) !== 1 : channel.trackId !== undefined) {
        invalid("Draft Production channel has an invalid Core Track binding.");
      }
      for (const send of records(channel.sends === undefined ? [] : channel.sends)) {
        closed(send, "Draft Production send", "id targetChannelId gainDb preFader enabled");
        if (!id(send.id) || !id(send.targetChannelId) || !gain(send.gainDb) ||
            typeof send.preFader !== "boolean" || typeof send.enabled !== "boolean") invalid("Invalid draft Production send fields.");
      }
    }
  } else if (role === "expression") {
    closed(document, "Draft Expression", "profile profileVersion id score resources vocabularies lanes",
      "productionSha256 interpretations reports extensions");
    requiredString(document.id);
    records(document.lanes);
  } else {
    closed(document, "Draft Portable DSP", "profile profileVersion id score resources graphs",
      "productionSha256 renderAlternatives extensions");
    requiredString(document.id);
  }
  const pin = closed(document.score, "Draft Score pin", "formatVersion sha256", "documentId revisionId sourceUri");
  if (pin.sourceUri !== undefined) requiredString(pin.sourceUri);
}

function digest(value: unknown): string {
  const hash = requiredString(value);
  if (hash.length !== 64 || /[^0-9a-f]/.test(hash)) invalid("Invalid Manifest SHA-256.");
  return hash;
}

function bindingKey(documentPath: string, resourceKind: string, resourceId: string): string {
  return JSON.stringify([documentPath, resourceKind, resourceId]);
}

/** Inspect only the resource registry declared by a pinned document descriptor. */
export function inspectDeclaredResourceRegistry(bytes: ByteSequence, descriptor: RecordValue, score: boolean) {
  const doc = record(parseJson(bytes.copyBytes()));
  if (score) {
    if (descriptor.format !== "OSTF" || descriptor.version !== "5.4.0" ||
        doc.format !== descriptor.format || doc.version !== descriptor.version) invalid("Unsupported Score resource registry.");
    return { kind: "coreResource", resources: indexResources("coreResource", doc.resources) };
  }
  const native = typeof descriptor.role === "string" ? active.get(descriptor.role) : undefined;
  const [family, version, kind] = native ?? [];
  if (kind === undefined || descriptor.family !== family || descriptor.version !== version ||
      doc.profile !== family || doc.profileVersion !== version) invalid("Unsupported companion resource registry.");
  const values = kind === "productionAsset" && doc.assets === undefined ? [] : kind === "productionAsset" ? doc.assets : doc.resources;
  return { kind, resources: indexResources(kind, values) };
}

export function matchesAssetDeclaration(resource: RecordValue, asset: RecordValue, byteLength: number): boolean {
  return (resource.sha256 === undefined || resource.sha256 === asset.sha256) &&
    (resource.byteLength === undefined || resource.byteLength === byteLength) &&
    (resource.mediaType === undefined || resource.mediaType === asset.mediaType) &&
    (resource.purpose === undefined || resource.purpose === asset.purpose);
}

function indexResources(kind: string, values: unknown, deferReproducibilityGraph = false): Map<string, RecordValue> {
  const index = new Map<string, RecordValue>();
  const allowed = resourceKinds.get(kind)!;
  for (const resource of records(values)) {
    const id = requiredString(resource.id);
    const purpose = kind === "productionAsset" ? resource.purpose : resource.kind;
    if (index.has(id) || !allowed.includes(requiredString(purpose))) {
      invalid("Duplicate resource ID or invalid resource kind.");
    }
    requiredString(resource.uri);
    if (kind !== "coreResource" || resource.sha256 !== undefined) digest(resource.sha256);
    const companion = kind !== "coreResource" && kind !== "productionAsset";
    if (companion || resource.mediaType !== undefined) requiredString(resource.mediaType);
    if ((companion || resource.byteLength !== undefined) &&
        (typeof resource.byteLength !== "number" || !Number.isSafeInteger(resource.byteLength) || resource.byteLength < 0)) {
      invalid("Invalid declared resource byte length.");
    }
    index.set(id, resource);
  }
  if (kind === "generationResource" && index.size === 0) invalid("Generation requires a resource declaration.");
  if (kind === "reproducibilityResource" && !deferReproducibilityGraph) inspectResourceDependencies(index);
  return index;
}

export function inspectResourceDependencies(index: Map<string, RecordValue>,
  code: "SDK.INVALID_MANIFEST" | "SDK.INVALID_STRUCTURE" = "SDK.INVALID_MANIFEST", subject = "resource",
  reportCycle: (error: SdkError) => boolean = error => { throw error; },
  cyclePointer?: (id: string) => string): void {
  const dependants = new Map<string, string[]>();
  const remaining = new Map<string, number>();
  const ready: string[] = [];
  for (const [id, resource] of index) {
    const declarations = resource.dependencies === undefined ? [] : resource.dependencies;
    if (!Array.isArray(declarations)) throw new SdkError(code, "Resource dependencies must be an array.");
    const targets = new Set<string>();
    for (const value of declarations) {
      if (typeof value !== "string" || !index.has(value) || targets.has(value)) {
        throw new SdkError(code, "Missing or duplicate Reproducibility resource dependency.");
      }
      const target = value;
      targets.add(target);
      const consumers = dependants.get(target) ?? [];
      consumers.push(id);
      dependants.set(target, consumers);
    }
    remaining.set(id, targets.size);
    if (targets.size === 0) ready.push(id);
  }
  let resolved = 0;
  while (ready.length) {
    const id = ready.pop()!;
    resolved++;
    for (const consumer of dependants.get(id) ?? []) {
      const count = remaining.get(consumer)! - 1;
      remaining.set(consumer, count);
      if (count === 0) ready.push(consumer);
    }
  }
  if (resolved === index.size) return;
  // Compute strongly connected components of the unresolved subgraph without recursion.
  const visited = new Set<string>();
  const finished: string[] = [];
  for (const [root, count] of remaining) {
    if (!count || visited.has(root)) continue;
    visited.add(root);
    const stack = [{ id: root, next: 0 }];
    while (stack.length) {
      const frame = stack[stack.length - 1]!;
      const dependencies = index.get(frame.id)!.dependencies as string[];
      if (frame.next === dependencies.length) {
        finished.push(stack.pop()!.id);
        continue;
      }
      const target = dependencies[frame.next++]!;
      if (!remaining.get(target) || visited.has(target)) continue;
      visited.add(target);
      stack.push({ id: target, next: 0 });
    }
  }
  visited.clear();
  for (const root of finished.reverse()) {
    if (visited.has(root)) continue;
    const component: string[] = [];
    const stack = [root];
    visited.add(root);
    while (stack.length) {
      const id = stack.pop()!;
      component.push(id);
      for (const consumer of dependants.get(id) ?? []) {
        if (!remaining.get(consumer) || visited.has(consumer)) continue;
        visited.add(consumer);
        stack.push(consumer);
      }
    }
    if (component.length === 1 && !(index.get(root)!.dependencies as string[]).includes(root)) continue;
    const witness = component.slice(0, 16).map(id => JSON.stringify(id.slice(0, 80))).join(", ");
    const suffix = component.length > 16 ? " (additional members omitted)" : "";
    if (!reportCycle(new SdkError(code, `Cyclic Reproducibility ${subject} dependencies: ${witness}${suffix}.`,
      cyclePointer?.(root)))) return;
  }
}


type ResourceMetadata =
  | { type: "coefficients"; count: unknown }
  | { type: "audio-window"; rate: unknown; channels: unknown; start: unknown; count: unknown; maxCount: number;
      loop?: { mode: unknown; start: unknown; end: unknown } };

interface ResourceUse {
  graphId: string | null;
  metadata?: ResourceMetadata;
  pointer: string;
  id: string;
  kind: string;
  expected: string;
}

function resourceUses(role: string, doc: RecordValue, graphIds: Set<string>): ResourceUse[] {
  const uses: ResourceUse[] = [];
  function use(pointer: string, value: unknown, kind: string, expected: string,
    graphId: string | null = null, metadata?: ResourceMetadata): void {
    const entry = { pointer, id: requiredString(value), kind, expected, graphId };
    uses.push(metadata === undefined ? entry : { ...entry, metadata });
  }
  if (role === "expression") {
    records(doc.vocabularies).forEach((vocabulary, i) => {
      const path = "/vocabularies/" + i;
      if (vocabulary.resourceId !== undefined) use(path + "/resourceId", vocabulary.resourceId, "expressionResource", "vocabulary");
      records(vocabulary.dimensions).forEach((dimension, j) => {
        if (dimension.calibrationResourceId !== undefined) {
          use(path + "/dimensions/" + j + "/calibrationResourceId", dimension.calibrationResourceId, "expressionResource", "calibration");
        }
      });
    });
    records(doc.reports === undefined ? [] : doc.reports).forEach((report, i) => {
      const ids = report.evidenceResourceIds === undefined ? [] : report.evidenceResourceIds;
      if (!Array.isArray(ids)) invalid("Expected an Expression report evidence ID array.");
      ids.forEach((id, j) => use("/reports/" + i + "/evidenceResourceIds/" + j, id, "expressionResource", "evidence"));
    });
  } else {
    records(doc.graphs).forEach((graph, i) => {
      const graphId = requiredString(graph.id);
      if (graphIds.has(graphId)) invalid("Duplicate Portable DSP graph ID.");
      graphIds.add(graphId);
      records(graph.nodes).forEach((node, j) => {
        const path = "/graphs/" + i + "/nodes/" + j;
        if (node.kind === "samplePlayer") {
          use(path + "/assetId", node.assetId, "productionAsset", "audioSource", graphId, {
            type: "audio-window", rate: graph.sampleRateHz, channels: node.channels,
            start: node.startFrame, count: node.frameCount, maxCount: Number.MAX_SAFE_INTEGER,
            loop: { mode: node.mode, start: node.loopStartFrame, end: node.loopEndFrame },
          });
        }
        if (node.kind === "fir") {
          const kernel = record(node.kernel);
          if (kernel.kind === "resource") {
            use(path + "/kernel/resourceId", kernel.resourceId, "dspResource", "coefficients", graphId,
              { type: "coefficients", count: kernel.coefficientCount });
          }
          if (kernel.kind === "audioAsset") {
            const channels = kernel.channelMapping === "mono-shared" ? 1
              : kernel.channelMapping === "parallel" ? node.channels : undefined;
            use(path + "/kernel/assetId", kernel.assetId, "productionAsset", "audioSource", graphId, {
              type: "audio-window", rate: graph.sampleRateHz, channels,
              start: kernel.startFrame, count: kernel.frameCount, maxCount: 262144,
            });
          }
        }
      });
    });
    records(doc.renderAlternatives === undefined ? [] : doc.renderAlternatives).forEach((alternative, i) => {
      use("/renderAlternatives/" + i + "/audioAssetId", alternative.audioAssetId, "productionAsset", "audioSource");
    });
  }
  return uses;
}

function integerIn(value: unknown, min: number, max: number): value is number {
  return typeof value === "number" && Number.isSafeInteger(value) && value >= min && value <= max;
}

function inspectUseMetadata(use: ResourceMetadata | undefined, target: RecordValue): OstfpResourceMetadataIssue[] {
  if (use === undefined) return [];
  if (use.type === "coefficients") {
    return integerIn(use.count, 1, 262144) && target.byteLength === use.count * 8
      ? [] : ["coefficient-byte-length"];
  }
  const issues: OstfpResourceMetadataIssue[] = [];
  if (!integerIn(use.rate, 1, 768000) || target.sampleRateHz !== use.rate) issues.push("sample-rate");
  if ((use.channels !== 1 && use.channels !== 2) || target.audioChannels !== use.channels) issues.push("audio-channels");
  if (!integerIn(use.start, 0, Number.MAX_SAFE_INTEGER) || !integerIn(use.count, 1, use.maxCount) ||
      !integerIn(target.frameCount, 1, Number.MAX_SAFE_INTEGER) || use.count > target.frameCount - use.start) {
    issues.push("source-frame-range");
  }
  const loop = use.loop;
  if (loop !== undefined) {
    const valid = loop.mode === "one-shot"
      ? loop.start === undefined && loop.end === undefined
      : loop.mode === "gate-loop" && integerIn(use.start, 0, Number.MAX_SAFE_INTEGER) &&
        integerIn(use.count, 1, use.maxCount) && integerIn(loop.start, use.start, Number.MAX_SAFE_INTEGER) &&
        integerIn(loop.end, 1, Number.MAX_SAFE_INTEGER) && loop.end > loop.start &&
        loop.end - use.start <= use.count;
    if (!valid) issues.push("sample-loop-range");
  }
  return issues;
}

type SignalWidth = 0 | 1 | 2;

interface DspNodePorts {
  readonly output: SignalWidth;
  readonly required: ReadonlyMap<string, SignalWidth>;
  readonly optional: ReadonlyMap<string, SignalWidth>;
  readonly delay: boolean;
}

const audioInputNodes = new Set(["gain", "matrix", "biquad", "delay", "compressor", "limiter", "fir", "saturator"]);

function audioWidth(value: unknown): 1 | 2 | undefined {
  return value === 1 || value === 2 ? value : undefined;
}

function dspNodePorts(node: RecordValue): DspNodePorts | null {
  const kind = node.kind;
  const required = new Map<string, SignalWidth>();
  const optional = new Map<string, SignalWidth>();
  if (kind === "constant" || kind === "envelope" || kind === "controlMultiply" || kind === "oscillator") {
    if (kind === "envelope") required.set("gate", 0);
    if (kind === "controlMultiply") { required.set("a", 0); required.set("b", 0); }
    if (kind === "oscillator") {
      if (node.signalKind !== "audio" && node.signalKind !== "control") return null;
      optional.set("frequency", 0);
    }
    return { output: kind === "oscillator" && node.signalKind === "audio" ? 1 : 0, required, optional, delay: false };
  }

  const width = audioWidth(node.channels);
  if (width === undefined || typeof kind !== "string") return null;
  if (audioInputNodes.has(kind)) {
    const inputWidth = kind === "matrix" ? audioWidth(node.inputChannels) : width;
    if (inputWidth === undefined) return null;
    required.set("in", inputWidth);
    if (kind === "gain") optional.set("factor", 0);
    if (kind === "compressor") optional.set("detector", width);
  } else if (kind === "mix") {
    if (!integerIn(node.inputCount, 1, 32)) return null;
    for (let i = 0; i < node.inputCount; i++) required.set("in" + i, width);
  } else if (kind === "multiply") {
    required.set("a", width);
    required.set("b", width);
  } else if (kind === "samplePlayer") {
    required.set("gate", 0);
    optional.set("rate", 0);
  } else return null;
  if (kind === "delay" && !integerIn(node.delayFrames, 1, 16777216)) return null;
  return { output: width, required, optional, delay: kind === "delay" };
}

type DspConnectionInspection = string[] | "instantaneous-cycle" | null;

function outputNodeIds(graph: RecordValue): DspConnectionInspection {
  const outputWidth = audioWidth(graph.channels);
  if (outputWidth === undefined) return null;
  const inputs = new Map<string, SignalWidth>();
  const singletonBindings = new Set<string>();
  for (const input of records(graph.inputs)) {
    const id = requiredString(input.id);
    const binding = requiredString(input.binding);
    const width = audioWidth(input.channels);
    if (inputs.has(id) || width === undefined || typeof input.required !== "boolean") return null;
    if (binding !== "sidechain") {
      if (singletonBindings.has(binding)) return null;
      singletonBindings.add(binding);
    }
    if (binding === "main" || binding === "sidechain") {
      if (binding === "main" && (width !== outputWidth || (graph.role === "effect" && !input.required))) return null;
      inputs.set(id, width);
    } else {
      if (!["noteGate", "noteFrequencyHz", "noteVelocity"].includes(binding) ||
          graph.role !== "instrument" || width !== 1 || !input.required) return null;
      inputs.set(id, 0);
    }
  }
  if (graph.role === "effect" && !singletonBindings.has("main")) return null;

  const nodes = new Map<string, DspNodePorts>();
  for (const node of records(graph.nodes)) {
    const id = requiredString(node.id);
    const ports = dspNodePorts(node);
    if (nodes.has(id) || ports === null) return null;
    nodes.set(id, ports);
  }
  const predecessors = new Map<string, string[]>();
  const outgoing = new Map<string, string[]>();
  const indegrees = new Map<string, number>([...nodes.keys()].map((id) => [id, 0] as const));
  const targets = new Map<string, Set<string>>();
  const stack: string[] = [];
  let outputCount = 0;

  for (const connection of records(graph.connections)) {
    const source = record(connection.from);
    const target = record(connection.to);
    const from = requiredString(source.id);
    const width = source.kind === "node" ? nodes.get(from)?.output : source.kind === "input" ? inputs.get(from) : undefined;
    if (width === undefined) return null;
    if (target.kind === "output") {
      if (++outputCount !== 1 || width !== outputWidth) return null;
      if (source.kind === "node") stack.push(from);
      continue;
    }

    const to = requiredString(target.id);
    const port = requiredString(target.port);
    const ports = nodes.get(to);
    const connected = targets.get(to) ?? new Set<string>();
    if (target.kind !== "node" || ports === undefined || connected.has(port) ||
        (ports.required.get(port) ?? ports.optional.get(port)) !== width) return null;
    connected.add(port);
    targets.set(to, connected);
    if (source.kind === "node") {
      const previous = predecessors.get(to) ?? [];
      previous.push(from);
      predecessors.set(to, previous);
      if (!ports.delay) {
        const next = outgoing.get(from) ?? [];
        next.push(to);
        outgoing.set(from, next);
        indegrees.set(to, indegrees.get(to)! + 1);
      }
    }
  }
  if (outputCount !== 1) return null;
  for (const [id, ports] of nodes) {
    if ([...ports.required.keys()].some((port) => !targets.get(id)?.has(port))) return null;
  }

  // Only incoming edges to a valid explicit delay are cut from the instantaneous graph.
  const ready = [...nodes.keys()].filter((id) => indegrees.get(id) === 0);
  let processed = 0;
  while (ready.length > 0) {
    const id = ready.pop()!;
    processed++;
    for (const next of outgoing.get(id) ?? []) {
      const count = indegrees.get(next)! - 1;
      indegrees.set(next, count);
      if (count === 0) ready.push(next);
    }
  }
  if (processed !== nodes.size) return "instantaneous-cycle";

  const visited = new Set<string>();
  while (stack.length > 0) {
    const node = stack.pop()!;
    if (visited.has(node)) continue;
    visited.add(node);
    for (const previous of predecessors.get(node) ?? []) stack.push(previous);
  }
  return [...nodes.keys()].filter((id) => visited.has(id));
}


function inspectDeviceRouting(
  graph: RecordValue, slots: readonly RecordValue[], channels: ReadonlyMap<string, RecordValue>,
  connections: readonly RecordValue[],
): OstfpPortableRoutingInspection {
  const owner = slots.length === 1 ? slots[0] : undefined;
  const ownerId = owner === undefined ? null : requiredString(owner.id);
  const width = audioWidth(owner?.audioChannels);
  const slotStatus = slots.length === 0 ? "missing-slot" : slots.length > 1 ? "ambiguous-slot"
    : width === undefined || (graph.role !== "instrument" && width !== graph.channels) ? "slot-width-mismatch" : "mapped";
  const ports = new Map(records(graph.inputs).filter((port) => port.binding === "sidechain")
    .map((port) => [requiredString(port.id), port] as const));
  const targetCounts = new Map<string, number>();
  for (const connection of connections) {
    const target = requiredString(connection.targetPortId);
    targetCounts.set(target, (targetCounts.get(target) ?? 0) + 1);
  }

  const bound = new Set<string>();
  const sidechains: OstfpSidechainInspection[] = [];
  for (const connection of connections) {
    const id = requiredString(connection.id);
    const sourceChannelId = requiredString(connection.sourceChannelId);
    const targetPortId = requiredString(connection.targetPortId);
    const enabled = connection.enabled;
    if (typeof enabled !== "boolean") invalid("Invalid Production sidechain enabled flag.");
    const source = channels.get(sourceChannelId);
    const port = ports.get(targetPortId);
    let status: OstfpSidechainInspection["status"];
    if (port === undefined) status = "unknown-port";
    else if (targetCounts.get(targetPortId)! > 1) status = "duplicate-target";
    else if (graph.role !== "effect" || ownerId === null) status = "invalid-target";
    else if (source === undefined) status = "missing-source";
    else if (source.kind === "master" || sourceChannelId === ownerId) status = "invalid-source";
    else if (audioWidth(source.audioChannels) !== audioWidth(port.channels)) status = "width-mismatch";
    else status = enabled ? "mapped" : "disabled";
    if (status === "mapped") bound.add(targetPortId);
    sidechains.push(Object.freeze({ id, sourceChannelId, targetPortId, enabled, status }));
  }
  const missing = [...ports].filter(([id, port]) => port.required === true && !bound.has(id)).map(([id]) => id);
  return Object.freeze({
    channelId: ownerId, slotStatus, sidechains: Object.freeze(sidechains),
    missingRequiredSidechainPortIds: Object.freeze(missing),
  });
}


function indexProductionRouting(production: RecordValue) {
  const channels = new Map<string, RecordValue>();
  const slots = new Map<string, RecordValue[]>();
  for (const channel of records(production.channels)) {
    const id = requiredString(channel.id);
    if (channels.has(id)) invalid("Duplicate Production channel ID.");
    channels.set(id, channel);
    if (!Array.isArray(channel.deviceIds)) invalid("Expected a Production channel deviceIds array.");
    for (const value of channel.deviceIds) {
      const deviceId = requiredString(value);
      const list = slots.get(deviceId) ?? [];
      list.push(channel);
      slots.set(deviceId, list);
    }
  }
  const sidechains = new Map<string, { connection: RecordValue; index: number }[]>();
  const sidechainsById = new Map<string, RecordValue>();
  let index = 0;
  for (const connection of records(production.sidechainConnections === undefined ? [] : production.sidechainConnections)) {
    const id = requiredString(connection.id);
    if (sidechainsById.has(id)) invalid("Duplicate Production sidechain ID.");
    sidechainsById.set(id, connection);
    const target = requiredString(connection.targetDeviceId);
    const list = sidechains.get(target) ?? [];
    list.push({ connection, index: index++ });
    sidechains.set(target, list);
  }
  const devices = new Map<string, RecordValue>();
  for (const device of records(production.devices === undefined ? [] : production.devices)) {
    const id = requiredString(device.id);
    if (devices.has(id)) invalid("Duplicate Production device ID.");
    devices.set(id, device);
  }
  return { channels, slots, sidechains, sidechainsById, devices };
}

type ProductionRoutingIndex = ReturnType<typeof indexProductionRouting>;

function inspectProductionRouting(index: ProductionRoutingIndex): OstfpProductionRoutingInspection {
  const { channels, devices, slots, sidechains } = index;
  const edges: OstfpProductionRoute[] = [];
  const issues: OstfpProductionRoutingInspection["issues"][number][] = [];
  const sendIds = new Set<string>();
  let masters = 0;
  let channelIndex = 0;
  function issue(path: string, code: string): void { issues.push(Object.freeze({ path, code })); }
  for (const [id, channel] of channels) {
    const path = "/channels/" + channelIndex++;
    const master = channel.kind === "master";
    if (master) masters++;
    if (channel.outputChannelId === undefined) {
      if (!master) issue(path + "/outputChannelId", "missing-output");
    } else {
      const to = requiredString(channel.outputChannelId);
      const target = channels.get(to);
      if (master) issue(path + "/outputChannelId", "master-has-output");
      if (target === undefined) issue(path + "/outputChannelId", "unknown-channel");
      else {
        if (target.kind !== "master" && target.kind !== "bus") issue(path + "/outputChannelId", "invalid-output-target");
        edges.push(Object.freeze({ kind: "output", sourceChannelId: id, targetChannelId: to, enabled: true }));
      }
    }
    records(channel.sends === undefined ? [] : channel.sends).forEach((send, i) => {
      const where = path + "/sends/" + i;
      const sendId = requiredString(send.id);
      if (sendIds.has(sendId)) issue(where, "duplicate-send-id");
      sendIds.add(sendId);
      const to = requiredString(send.targetChannelId);
      const target = channels.get(to);
      if (typeof send.enabled !== "boolean") invalid("Invalid Production send enabled flag.");
      if (target === undefined) issue(where, "unknown-channel");
      else {
        if (target.kind !== "bus") issue(where, "invalid-send-target");
        edges.push(Object.freeze({ kind: "send", sourceChannelId: id, targetChannelId: to, enabled: send.enabled, id: sendId }));
      }
    });
    const deviceIds = channel.deviceIds as string[]; // Checked while indexing.
    deviceIds.forEach((deviceId, i) => {
      if (!devices.has(deviceId)) issue(path + "/deviceIds/" + i, "unknown-slot-device");
    });
  }
  if (masters !== 1) issue("/channels", "master-count");
  [...devices.keys()].forEach((id, i) => {
    const count = slots.get(id)?.length ?? 0;
    if (count !== 1) issue("/devices/" + i, count === 0 ? "missing-slot" : "ambiguous-slot");
  });
  for (const [deviceId, connections] of sidechains) {
    const device = devices.get(deviceId);
    const owners = slots.get(deviceId) ?? [];
    const owner = owners.length === 1 ? owners[0] : undefined;
    const to = owner === undefined ? null : requiredString(owner.id);
    const targetPorts = new Map<string, number>();
    for (const { connection } of connections) {
      const port = requiredString(connection.targetPortId);
      targetPorts.set(port, (targetPorts.get(port) ?? 0) + 1);
    }
    for (const { connection, index } of connections) {
      const where = "/sidechainConnections/" + index;
      const from = requiredString(connection.sourceChannelId);
      const source = channels.get(from);
      const port = requiredString(connection.targetPortId);
      if (typeof connection.enabled !== "boolean") invalid("Invalid Production sidechain enabled flag.");
      if (source === undefined) issue(where, "unknown-channel");
      else if (source.kind === "master" || from === to) issue(where, "invalid-sidechain-source");
      if (device?.role !== "effect" || to === null) issue(where, "invalid-sidechain-target");
      if (targetPorts.get(port)! > 1) issue(where, "duplicate-sidechain-port");
      if (source !== undefined && device !== undefined && to !== null) {
        edges.push(Object.freeze({ kind: "sidechain", sourceChannelId: from, targetChannelId: to,
          enabled: connection.enabled, id: requiredString(connection.id) }));
      }
    }
  }

  const indegrees = new Map<string, number>([...channels.keys()].map((id) => [id, 0] as const));
  const adjacency = new Map<string, string[]>();
  for (const edge of edges) {
    const next = adjacency.get(edge.sourceChannelId) ?? [];
    next.push(edge.targetChannelId);
    adjacency.set(edge.sourceChannelId, next);
    indegrees.set(edge.targetChannelId, indegrees.get(edge.targetChannelId)! + 1);
  }
  const ready = [...channels.keys()].filter((id) => indegrees.get(id) === 0);
  let visited = 0;
  while (ready.length) {
    const id = ready.pop()!;
    visited++;
    for (const to of adjacency.get(id) ?? []) {
      const remaining = indegrees.get(to)! - 1;
      indegrees.set(to, remaining);
      if (remaining === 0) ready.push(to);
    }
  }
  return Object.freeze({
    edges: Object.freeze(edges), issues: Object.freeze(issues),
    cycleStatus: visited !== channels.size ? "detected" : issues.length ? "indeterminate" : "not-detected",
  });
}


function inspectPortableDevices(
  routingIndex: ProductionRoutingIndex | null, dsp: RecordValue | undefined, uses: readonly OstfpResourceUseInspection[],
  includeDisabled = false,
): OstfpPortableDeviceInspection[] {
  if (routingIndex === null) return [];
  const { channels, slots, sidechains, devices } = routingIndex;
  const graphs = new Map(records(dsp?.graphs ?? []).map((graph) => [requiredString(graph.id), graph] as const));
  const usesByGraph = new Map<string, OstfpResourceUseInspection[]>();
  for (const use of uses) {
    if (use.dspGraphId === null) continue;
    const list = usesByGraph.get(use.dspGraphId) ?? [];
    list.push(use);
    usesByGraph.set(use.dspGraphId, list);
  }
  const outputs = new Map<string, readonly string[] | "instantaneous-cycle" | null>();

  const result: OstfpPortableDeviceInspection[] = [];
  for (const [deviceId, device] of devices) {
    if (device.rendererSelection !== "portable") continue;
    if (typeof device.enabled !== "boolean" || typeof device.bypass !== "boolean") invalid("Invalid portable device flags.");
    const graphId = device.portableDspGraphId === undefined ? null : requiredString(device.portableDspGraphId);
    const graph = graphId === null ? undefined : graphs.get(graphId);
    let status: OstfpPortableDeviceInspection["status"];
    let nodes: readonly string[] = [];
    let resources: readonly OstfpResourceUseInspection[] = [];
    if (!device.enabled && !includeDisabled) status = "disabled";
    else if (graphId === null || graph === undefined) status = "missing-graph";
    else if (graph.role !== requiredString(device.role)) status = "role-mismatch";
    else if (dsp?.productionSha256 === undefined) status = "missing-production-pin";
    else {
      let output = outputs.get(graphId);
      if (output === undefined) {
        const traced = outputNodeIds(graph);
        output = Array.isArray(traced) ? Object.freeze(traced) : traced;
        outputs.set(graphId, output);
      }
      status = output === null ? "invalid-connections" : output === "instantaneous-cycle" ? output : "mapped";
      nodes = output === null || output === "instantaneous-cycle" ? [] : output;
      // 5.4 evaluates every selected node, including nodes outside the output slice.
      resources = usesByGraph.get(graphId) ?? [];
    }
    result.push(Object.freeze({
      deviceId, enabled: device.enabled, bypass: device.bypass, graphId, status,
      routing: status === "mapped" && graph !== undefined
        ? inspectDeviceRouting(graph, slots.get(deviceId) ?? [], channels, (sidechains.get(deviceId) ?? []).map(({ connection }) => connection)) : null,
      outputNodeIds: Object.freeze(nodes), resourceUses: Object.freeze(resources),
    }));
  }
  return result;
}

function inspectPlayback(
  production: RecordValue, channelIds: ReadonlyMap<string, RecordValue>,
  assets: ReadonlyMap<string, RecordValue>, isBound: (id: string) => boolean, documentPath: string,
): OstfpPlaybackInspection {
  const regions = new Map<string, RecordValue>();
  const regionIndices = new Map<string, number>();
  for (const [index, region] of records(production.audioRegions === undefined ? [] : production.audioRegions).entries()) {
    const id = requiredString(region.id);
    if (regions.has(id)) invalid("Duplicate Production Audio Region ID.");
    if (typeof region.mute !== "boolean") {
      throw new CompanionProfileError("Saved audio Region requires a boolean mute flag.",
        documentPath, "/audioRegions/" + index + "/mute", id);
    }
    regions.set(id, region);
    regionIndices.set(id, index);
  }
  const memberships = new Map<string, AudioRegionSelection>();
  const issues: string[] = [];
  const diagnostics: OstfpAudioSelectionDiagnostic[] = [];
  function issue(code: OstfpAudioSelectionDiagnostic["code"], subjectId: string, pointer: string): void {
    issues.push(code + ":" + subjectId);
    diagnostics.push(Object.freeze({ code, documentPath, pointer, subjectId }));
  }
  const groupIds = new Set<string>();
  function mark(value: unknown, channel: string, selection: AudioRegionSelection, pointer: string): void {
    if (!Array.isArray(value)) invalid("Expected Audio Region IDs.");
    for (const [i, rawId] of value.entries()) {
      const id = requiredString(rawId);
      const region = regions.get(id);
      if (region === undefined) issue("missing-region", id, pointer + "/" + i);
      else if (region.channelId !== channel || memberships.has(id)) {
        memberships.set(id, "conflict");
        issue("conflicting-region", id, pointer + "/" + i);
      } else if (region.mute !== (selection !== "selected-comp")) {
        memberships.set(id, "conflict");
        issue("conflicting-region", id, `/audioRegions/${regionIndices.get(id)}/mute`);
      } else memberships.set(id, selection);
    }
  }
  for (const [i, group] of records(production.audioTakeGroups === undefined ? [] : production.audioTakeGroups).entries()) {
    const pointer = "/audioTakeGroups/" + i;
    const id = requiredString(group.id);
    if (groupIds.has(id)) invalid("Duplicate audio Take Group ID.");
    groupIds.add(id);
    const channel = requiredString(group.channelId);
    const owner = channelIds.get(channel);
    if (owner?.kind !== "track" && owner?.kind !== "audioTrack") issue("invalid-take-group-channel", id, pointer + "/channelId");
    const active = group.activeCompId === null ? null : requiredString(group.activeCompId);
    for (const [j, take] of records(group.takes).entries()) {
      mark(take.audioRegionIds, channel, "candidate", pointer + "/takes/" + j + "/audioRegionIds");
    }
    const compIds = new Set<string>();
    for (const [j, comp] of records(group.comps).entries()) {
      const compId = requiredString(comp.id);
      if (compIds.has(compId)) invalid("Duplicate Comp ID within audio Take Group.");
      compIds.add(compId);
      mark(comp.outputAudioRegionIds, channel, compId === active ? "selected-comp" : "inactive-comp",
        pointer + "/comps/" + j + "/outputAudioRegionIds");
    }
    if (active !== null && !compIds.has(active)) issue("missing-active-comp", id, pointer + "/activeCompId");
  }
  if (memberships.size) {
    for (const [index, lane] of records(production.automation ?? []).entries()) {
      const target = record(lane.target);
      if (target.kind === "audioRegion" && typeof target.audioRegionId === "string" && memberships.has(target.audioRegionId)) {
        diagnostics.push(Object.freeze({ code: "managed-region-automation", documentPath, subjectId: target.audioRegionId,
          pointer: `/automation/${index}/target/audioRegionId` }));
      }
    }
  }
  const result: OstfpPlaybackRegionInspection[] = [];
  for (const [id, region] of regions) {
    const channelId = requiredString(region.channelId);
    const sourceAssetId = requiredString(region.sourceAssetId);
    const selection = memberships.get(id) ?? (region.mute ? "muted" : "ordinary");
    const active = selection === "ordinary" || selection === "selected-comp";
    let status: OstfpPlaybackRegionInspection["status"] = "not-required";
    if (selection === "conflict") status = "selection-conflict";
    else if (active) status = audioRegionSourceStatus(region, channelIds.get(channelId), assets.get(sourceAssetId), isBound(sourceAssetId));
    result.push(Object.freeze({ id, channelId, sourceAssetId, selection, status }));
  }
  return Object.freeze({ regions: Object.freeze(result), selectionIssues: Object.freeze(issues),
    selectionDiagnostics: Object.freeze(diagnostics) });
}


function inspectStoredRenderers(
  index: ProductionRoutingIndex, dsp: RecordValue | undefined, playback: OstfpPlaybackInspection,
  assets: ReadonlyMap<string, RecordValue>, isBound: (id: string) => boolean, dspPath: string,
): OstfpStoredRenderersInspection {
  const nativeStates: OstfpNativeStateInspection[] = [];
  for (const [deviceId, device] of index.devices) {
    if (device.stateAssetId === undefined) continue;
    const assetId = requiredString(device.stateAssetId);
    const selected = device.rendererSelection === "native" ||
      (device.rendererSelection === undefined && device.portableDspGraphId === undefined);
    const plugin = device.plugin;
    const hasPlugin = plugin !== null && typeof plugin === "object" && !Array.isArray(plugin);
    if (typeof device.enabled !== "boolean") invalid("Invalid Production device enabled flag.");
    nativeStates.push(Object.freeze({
      deviceId, assetId, requiredBySavedSelection: selected && hasPlugin && device.enabled,
      status: hasPlugin ? storedAssetStatus(assets.get(assetId), "pluginState", isBound(assetId)) : "missing-plugin",
    }));
  }

  const alternatives: OstfpRenderAlternativeInspection[] = [];
  const ids = new Set<string>();
  const graphs = new Set(records(dsp?.graphs ?? []).map((graph) => requiredString(graph.id)));
  const regions = new Map(playback.regions.map((region) => [region.id, region] as const));
  for (const [alternativeIndex, alternative] of records(dsp === undefined || dsp.renderAlternatives === undefined
    ? [] : dsp.renderAlternatives).entries()) {
    const id = requiredString(alternative.id);
    const { relationship, basis } = alternative;
    if (relationship !== "unassessed" && relationship !== "approximation" ||
        basis !== "author-declaration" && basis !== "authored-fixture") invalid("Unknown DSP render alternative relationship or basis.");
    if (ids.has(id)) invalid("Duplicate Portable DSP render alternative ID.");
    ids.add(id);
    const deviceId = requiredString(alternative.deviceId);
    const graphId = requiredString(alternative.graphId);
    const assetId = requiredString(alternative.audioAssetId);
    const coverageValue = alternative.coverage;
    if (coverageValue === null || typeof coverageValue !== "object" || Array.isArray(coverageValue)) {
      throw new CompanionProfileError("Expected a retained render coverage object.", dspPath,
        `/renderAlternatives/${alternativeIndex}/coverage`, id);
    }
    const coverage = coverageValue as RecordValue;
    const issues: string[] = [];
    if (dsp?.productionSha256 === undefined) issues.push("missing-production-pin");
    if (!index.devices.has(deviceId)) issues.push("unknown-device");
    if (!graphs.has(graphId)) issues.push("unknown-graph");
    if (!index.channels.has(requiredString(coverage.sourceChannelId))) issues.push("unknown-source-channel");
    if (!integerIn(coverage.startTick, 0, Number.MAX_SAFE_INTEGER) ||
        !integerIn(coverage.durationTicks, 1, Number.MAX_SAFE_INTEGER) ||
        coverage.durationTicks > Number.MAX_SAFE_INTEGER - coverage.startTick) issues.push("invalid-coverage-range");
    if (!Array.isArray(alternative.regionIds)) invalid("Expected retained-render Region IDs.");
    const seen = new Set<string>();
    const regionIds: string[] = [];
    const savedRegionIds: string[] = [];
    for (const value of alternative.regionIds) {
      const regionId = requiredString(value);
      if (seen.has(regionId)) {
        issues.push("duplicate-region:" + regionId);
        continue;
      }
      seen.add(regionId);
      regionIds.push(regionId);
      const region = regions.get(regionId);
      if (region === undefined) issues.push("missing-region:" + regionId);
      else if (region.sourceAssetId !== assetId) issues.push("region-asset-mismatch:" + regionId);
      else if (region.selection === "ordinary" || region.selection === "selected-comp") savedRegionIds.push(regionId);
    }
    alternatives.push(Object.freeze({
      id, relationship, basis, deviceId, graphId, assetId,
      assetStatus: storedAssetStatus(assets.get(assetId), "audioSource", isBound(assetId)),
      regionIds: Object.freeze(regionIds), savedRegionIds: Object.freeze(savedRegionIds), issues: Object.freeze(issues),
    }));
  }
  return Object.freeze({ nativeStates: Object.freeze(nativeStates), alternatives: Object.freeze(alternatives) });
}

function storedAssetStatus(asset: RecordValue | undefined, purpose: string, bound: boolean): OstfpStoredAssetStatus {
  if (asset === undefined) return "undeclared";
  if (asset.purpose !== purpose) return "wrong-kind";
  return bound ? "bound" : "unbound";
}


type FrameFraction = readonly [bigint, bigint];
type NativePhase = Extract<OstfpAudioVisitSlice["phase"], { mode: "native" }>;
type TempoPoint = { at: number; bpm: FrameFraction };
const fractionLimit = 1n << 4096n;

function parseFrameFractionPart(value: unknown): bigint | undefined {
  if (typeof value !== "string" || value.length === 0 || value.length > 1234 ||
      /[^0-9]/.test(value) || (value.length > 1 && value[0] === "0")) return undefined;
  const part = BigInt(value);
  return part < fractionLimit ? part : undefined;
}

function parseRegionSourceTick(tick: unknown): FrameFraction {
  if (integerIn(tick, 0, Number.MAX_SAFE_INTEGER)) return [BigInt(tick), 1n];
  if (Array.isArray(tick) && tick.length === 2 &&
      integerIn(tick[0], 0, Number.MAX_SAFE_INTEGER) && integerIn(tick[1], 1, Number.MAX_SAFE_INTEGER)) {
    return [BigInt(tick[0]), BigInt(tick[1])];
  }
  if (typeof tick === "object" && tick !== null && "numerator" in tick && "denominator" in tick) {
    const numerator = parseFrameFractionPart(tick.numerator);
    const denominator = parseFrameFractionPart(tick.denominator);
    if (numerator !== undefined && denominator !== undefined && denominator > 0n) return [numerator, denominator];
  }
  throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative Source Tick, a rational pair or an exact fraction.");
}

function sourceTempoIndex(tempos: readonly TempoPoint[], tick: number): number {
  let low = 0;
  let high = tempos.length;
  while (low < high) {
    const mid = low + Math.floor((high - low) / 2);
    if (tempos[mid]!.at <= tick) low = mid + 1;
    else high = mid;
  }
  return low - 1;
}

export function frameFraction(n: bigint, d: bigint): FrameFraction | null {
  let a = n;
  let b = d;
  while (b !== 0n) [a, b] = [b, a % b];
  const numerator = n / a;
  const denominator = d / a;
  return numerator < fractionLimit && denominator < fractionLimit ? [numerator, denominator] : null;
}

function fitRegionPhase(region: RecordValue, offset: number | FrameFraction): FrameFraction {
  const [offsetNumerator, offsetDenominator] = typeof offset === "number" ? [BigInt(offset), 1n] : offset;
  const duration = BigInt(region.durationTicks as number) * offsetDenominator;
  const numerator = BigInt(region.sourceStartFrame as number) * duration +
    BigInt(region.sourceFrameCount as number) * offsetNumerator;
  const phase = frameFraction(numerator, duration);
  if (!phase) throw new SdkError("SDK.RESOURCE_LIMIT", "Fit Audio Region frame exceeds exact fraction precision.");
  return phase;
}

export function bpmFraction(bpm: number): FrameFraction {
  const bits = new DataView(new ArrayBuffer(8));
  bits.setFloat64(0, bpm);
  const value = bits.getBigUint64(0);
  const exponent = Number((value >> 52n) & 2047n);
  const significand = (value & ((1n << 52n) - 1n)) + (exponent === 0 ? 0n : 1n << 52n);
  const shift = exponent === 0 ? -1074 : exponent - 1075;
  return shift >= 0 ? [significand << BigInt(shift), 1n] : [significand, 1n << BigInt(-shift)];
}

export function sourceTempos(score: RecordValue, spend?: () => void, source?: ByteSequence): TempoPoint[] | null {
  const points: TempoPoint[] = [];
  let previous = -1;
  const ratios = source === undefined ? undefined
    : validatedDecimalArrayFieldRatios(source.copyBytes(), "timeline", "tempoChanges", "bpm");
  for (const tempo of records(record(score.timeline).tempoChanges)) {
    spend?.();
    if (!integerIn(tempo.at, 0, Number.MAX_SAFE_INTEGER) || tempo.at <= previous ||
        typeof tempo.bpm !== "number" || !Number.isFinite(tempo.bpm) || tempo.bpm <= 0 || tempo.bpm > 1000) return null;
    const ratio = ratios?.next();
    if (ratio?.done) invalid("Expected an original BPM token.");
    points.push({ at: tempo.at, bpm: ratio === undefined ? bpmFraction(tempo.bpm) : ratio.value });
    previous = tempo.at;
  }
  return points;
}

function integrateSampleFrames(
  tempos: readonly TempoPoint[], ppq: number, rate: number, index: number, tick: number, sourceFrame: number,
  spend: () => void,
) {
  let position: FrameFraction = [BigInt(sourceFrame), 1n];
  const factor = 60n * BigInt(rate);
  const pulses = BigInt(ppq);
  return (target: number): FrameFraction | null => {
    while (tick < target) {
      spend();
      const boundary = tempos[index + 1]?.at;
      const next = Math.min(target, boundary ?? target);
      const [n, d] = tempos[index]!.bpm;
      const termN = factor * BigInt(next - tick) * d;
      const termD = pulses * n;
      const result = frameFraction(position[0] * termD + termN * position[1], position[1] * termD);
      if (result === null) return null;
      position = result;
      tick = next;
      if (tick === boundary) index++;
    }
    return position;
  };
}

export interface CoreSourceFramePosition {
  readonly sourceTick: number;
  /** Reduced exact frame numerator and denominator, written as decimal strings. */
  readonly numerator: string;
  readonly denominator: string;
  /** Nearest sample index, rounded to the even index at exact half frames. */
  readonly sampleFrame: number;
}

/** Original Source Tick of an output frame in an ordered finite Plan. */
export interface OstfpPlanSourceTick {
  readonly outputFrame: number;
  readonly visitId: string;
  readonly segmentIndex: number;
  readonly sourceTick: Readonly<{ numerator: string; denominator: string }>;
}

/** Exact source frame of a bound fit Audio Region at an authored Source Tick. */
export interface OstfpFitAudioRegionFrame {
  readonly regionId: string;
  readonly channelId: string;
  readonly documentPath: string;
  readonly sourceAssetId: string;
  readonly sourceTick: number;
  readonly sourceFrame: Readonly<{ numerator: string; denominator: string }>;
  readonly pitchPolicy: "followRate" | "preserve";
}

/** Exact positions of a saved native Audio Region and its bound source crop. */
export interface OstfpNativeAudioRegionPlacement {
  readonly regionId: string;
  readonly channelId: string;
  readonly documentPath: string;
  readonly sourceAssetId: string;
  readonly sampleRateHz: number;
  readonly sourceStartFrame: number;
  readonly sourceFrameCount: number;
  readonly start: CoreSourceFramePosition;
  readonly end: CoreSourceFramePosition;
}

/** Map ordered Source Ticks to exact frames and nearest-even sample indices at a chosen sample rate. */
export function readCoreSourceFramePositions(source: Uint8Array, sourceTicks: readonly number[], sampleRateHz: number,
  maxInputBytes: number, maxChecks: number): readonly CoreSourceFramePosition[] {
  if (!Array.isArray(sourceTicks) || !integerIn(sampleRateHz, 1, 768000) ||
      !integerIn(maxChecks, 0, Number.MAX_SAFE_INTEGER)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected Source Ticks, a supported sample rate and a check limit.");
  }
  let checks = 0;
  const spend = () => {
    if (checks >= maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Core source frame check limit exceeded.");
    checks++;
  };
  const original = ByteSequence.capture(source, maxInputBytes);
  const {ppq} = inspectEditionCore(original);
  const score = record(parseJson(original.copyBytes()));
  return sourceFramePositions(sourceTicks, sampleRateHz, ppq, placementTempos(score, original, spend), spend);
}

function placementTempos(score: RecordValue, original: ByteSequence, spend: () => void): TempoPoint[] {
  const tempos = sourceTempos(score, spend, original);
  if (tempos === null || tempos[0]?.at !== 0) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a valid tempo map starting at Source Tick zero.");
  }
  return tempos;
}

/** Audio frame offset and its reduced exact Source Tick fraction. */
export interface CoreSourceTickPosition {
  readonly audioFrame: number;
  readonly numerator: string;
  readonly denominator: string;
}

/** Map nondecreasing audio frame offsets from an explicit Source Tick through the written tempo map. */
export function readCoreSourceTickPositions(source: Uint8Array, audioFrames: readonly number[], sampleRateHz: number,
  originSourceTick: number, maxInputBytes: number, maxChecks: number): readonly CoreSourceTickPosition[] {
  const max = Number.MAX_SAFE_INTEGER;
  if (!Array.isArray(audioFrames) || !integerIn(sampleRateHz, 1, 768000) ||
      !integerIn(originSourceTick, 0, max) || !integerIn(maxChecks, 0, max)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected audio frames, a sample rate, a Source Tick and a check limit.");
  }
  function spend() {
    if (maxChecks-- <= 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Core source Tick check limit exceeded.");
  }
  const original = ByteSequence.capture(source, maxInputBytes);
  const {ppq} = inspectEditionCore(original);
  const tempos = placementTempos(record(parseJson(original.copyBytes())), original, spend);
  let index = sourceTempoIndex(tempos, originSourceTick);
  let tick = originSourceTick;
  const integrate = integrateSampleFrames(tempos, ppq, sampleRateHz, index, tick, 0, spend);
  const factor = 60n * BigInt(sampleRateHz);
  const pulses = BigInt(ppq);
  let elapsed: FrameFraction = [0n, 1n];
  let boundary: FrameFraction | null = null;
  let previous = 0;
  const result: CoreSourceTickPosition[] = [];
  for (const audioFrame of audioFrames) {
    spend();
    if (!integerIn(audioFrame, previous, max)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nondecreasing safe audio frames.");
    }
    previous = audioFrame;
    const frame = BigInt(audioFrame);
    while (index + 1 < tempos.length) {
      const next = tempos[index + 1]!.at;
      boundary ??= integrate(next);
      if (!boundary) throw new SdkError("SDK.RESOURCE_LIMIT", "Core source Tick precision limit exceeded.");
      if (frame * boundary[1] < boundary[0]) break;
      elapsed = boundary;
      index++;
      tick = next;
      boundary = null;
    }
    const [n, d] = tempos[index]!.bpm;
    const denominator = elapsed[1] * factor * d;
    const position = frameFraction(BigInt(tick) * denominator + (frame * elapsed[1] - elapsed[0]) * pulses * n,
      denominator);
    if (!position || position[0] > BigInt(max) * position[1]) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "Core source Tick precision or range limit exceeded.");
    }
    result.push(Object.freeze({audioFrame, numerator: position[0].toString(), denominator: position[1].toString()}));
  }
  return Object.freeze(result);
}

function sourceFramePositions(sourceTicks: readonly number[], sampleRateHz: number, ppq: number,
  tempos: TempoPoint[], spend: () => void): readonly CoreSourceFramePosition[] {
  const integrate = integrateSampleFrames(tempos, ppq, sampleRateHz, 0, 0, 0, spend);
  let previous = 0;
  const positions: CoreSourceFramePosition[] = [];
  for (const sourceTick of sourceTicks) {
    spend();
    if (!integerIn(sourceTick, previous, Number.MAX_SAFE_INTEGER)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nondecreasing safe Source Ticks.");
    }
    previous = sourceTick;
    const position = integrate(sourceTick);
    if (position === null) throw new SdkError("SDK.RESOURCE_LIMIT", "Core source frame precision limit exceeded.");
    const [numerator, denominator] = position;
    const whole = numerator / denominator;
    const remainder = (numerator % denominator) * 2n;
    const roundUp = remainder > denominator || (remainder === denominator && whole % 2n !== 0n);
    const sampleFrame = Number(whole + (roundUp ? 1n : 0n));
    if (!Number.isSafeInteger(sampleFrame)) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "Rounded source frame exceeds the supported integer range.");
    }
    positions.push(Object.freeze({sourceTick, numerator: numerator.toString(), denominator: denominator.toString(),
      sampleFrame}));
  }
  return Object.freeze(positions);
}

function mapPlanSourceTicks(score: RecordValue, scoreBytes: ByteSequence, ppq: number, planId: string,
  outputFrames: readonly number[], sampleRateHz: number, maxChecks: number): readonly OstfpPlanSourceTick[] {
  if (typeof planId !== "string" || !planId || !Array.isArray(outputFrames) ||
      !integerIn(sampleRateHz, 1, 768000) || !integerIn(maxChecks, 0, Number.MAX_SAFE_INTEGER)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a Plan ID, output frames, sample rate and check limit.");
  }
  if (outputFrames.length === 0) return Object.freeze([]);
  function spend() {
    if (maxChecks-- <= 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Plan source Tick check limit exceeded.");
  }
  if (outputFrames.length > maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Plan source Tick check limit exceeded.");
  const frames = Array.from(outputFrames, (frame, index) => {
    spend();
    if (!integerIn(frame, 0, Number.MAX_SAFE_INTEGER)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe output frame index.");
    }
    return { frame, index };
  }).sort((a, b) => a.frame - b.frame);
  const plan = uniqueVisitRecord(score.performancePlans ?? [], planId, spend);
  if (plan.mode !== "orderedFinite") throw new SdkError("SDK.INVALID_STRUCTURE", "Expected an ordered finite Performance Plan.");
  const visitIds = new Set<string>();
  const visits = orderedFiniteVisits(plan, spend).map(visit => {
    const id = requiredString(visit.id);
    if (visitIds.has(id)) throw new SdkError("SDK.INVALID_STRUCTURE", "Duplicate Visit ID in the ordered Performance Plan.");
    visitIds.add(id);
    return { id, ranges: visitSourceRanges(score, visit, spend) };
  });
  const tempos = placementTempos(score, scoreBytes, spend);
  const factor = 60n * BigInt(sampleRateHz);
  const pulses = BigInt(ppq);
  const mapped: OstfpPlanSourceTick[] = [];
  let nextFrame = 0;
  let elapsed: FrameFraction = [0n, 1n];
  for (const {id: visitId, ranges} of visits) {
    for (const [segmentIndex, [start, end]] of ranges.entries()) {
      let low = 0, high = tempos.length;
      while (low + 1 < high) {
        spend();
        const middle = Math.floor((low + high) / 2);
        if (tempos[middle]!.at <= start) low = middle;
        else high = middle;
      }
      let tick = start;
      for (let index = low; tick < end; index++) {
        spend();
        const next = Math.min(end, tempos[index + 1]?.at ?? end);
        const [bpmNumerator, bpmDenominator] = tempos[index]!.bpm;
        const framesNumerator = factor * bpmDenominator;
        const framesDenominator = pulses * bpmNumerator;
        const [elapsedNumerator, elapsedDenominator] = elapsed;
        const boundary = frameFraction(elapsedNumerator * framesDenominator +
          BigInt(next - tick) * framesNumerator * elapsedDenominator, elapsedDenominator * framesDenominator);
        if (boundary === null) throw new SdkError("SDK.RESOURCE_LIMIT", "Plan source Tick precision limit exceeded.");
        while (nextFrame < frames.length) {
          const { frame, index: resultIndex } = frames[nextFrame]!;
          if (BigInt(frame) * boundary[1] >= boundary[0]) break;
          const denominator = elapsedDenominator * framesNumerator;
          const source = frameFraction(BigInt(tick) * denominator +
            (BigInt(frame) * elapsedDenominator - elapsedNumerator) * framesDenominator, denominator);
          if (source === null) throw new SdkError("SDK.RESOURCE_LIMIT", "Plan source Tick precision limit exceeded.");
          mapped[resultIndex] = Object.freeze({ outputFrame: frame, visitId, segmentIndex,
            sourceTick: Object.freeze({ numerator: source[0].toString(), denominator: source[1].toString() }) });
          nextFrame++;
        }
        if (nextFrame === frames.length) return Object.freeze(mapped);
        elapsed = boundary;
        tick = next;
      }
    }
  }
  throw new SdkError("SDK.INVALID_ARGUMENT", "Output frame is outside the ordered Performance Plan.");
}

function nativePhase(
  frame: number, count: number, asset: RecordValue | undefined, ppq: number, tempos: TempoPoint[] | null,
  origin: number, start: number, end: number, spend: () => void,
): NativePhase {
  const base = { mode: "native" as const, sourceStartFrame: frame, sourceFrameCount: count };
  const rate = asset?.sampleRateHz;
  if (asset?.purpose !== "audioSource" || !integerIn(rate, 1, 768000)) {
    return Object.freeze({ ...base, status: "missing-sample-rate" });
  }
  if (tempos === null) return Object.freeze({ ...base, status: "invalid-tempo-map" });
  const index = sourceTempoIndex(tempos, origin);
  if (index < 0) return Object.freeze({ ...base, status: "missing-tempo" });
  const integrate = integrateSampleFrames(tempos, ppq, rate, index, origin, frame, spend);
  const entry = integrate(start);
  const exit = entry === null ? null : integrate(end);
  if (entry === null || exit === null) return Object.freeze({ ...base, status: "precision-limit" });
  const limit = BigInt(frame + count);
  const exhaustion = entry[0] >= limit * entry[1] ? "exhausted-at-entry"
    : exit[0] >= limit * exit[1] ? "reaches-window-end" : "within-window";
  const serialize = ([n, d]: FrameFraction) => Object.freeze({ numerator: n.toString(), denominator: d.toString() });
  return Object.freeze({ ...base, status: "integrated", start: serialize(entry), end: serialize(exit), exhaustion });
}


function visitPointAt(segments: readonly OstfpAudioVisitSegment[], tick: number) {
  if (!integerIn(tick, 0, Number.MAX_SAFE_INTEGER)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe Visit-relative Tick.");
  }
  const index = segments.findIndex((segment) => tick >= segment.visitStartTick && tick < segment.visitEndTick);
  if (index < 0) throw new SdkError("SDK.INVALID_ARGUMENT", "Tick is outside the Visit.");
  const segment = segments[index]!;
  return { index, sourceTick: segment.sourceStartTick + (tick - segment.visitStartTick) };
}

function inspectVisitScoreTracks(
  score: RecordValue, plan: RecordValue, visit: RecordValue,
  index: ProductionRoutingIndex, playback: OstfpPlaybackAtInspection, segments: readonly OstfpAudioVisitSegment[], maxChecks: number,
): readonly OstfpVisitScoreTrackInspection[] {
  const tracks = new Map<string, RecordValue>();
  for (const track of records(score.tracks)) {
    const id = requiredString(track.id);
    if (tracks.has(id)) invalid("Duplicate Core Track ID.");
    tracks.set(id, track);
  }
  let checks = 0;
  const spend = () => { if (++checks > maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Visit role check limit exceeded."); };
  const parts = new Map(inspectPlanParts({ ...visit, parts: visit.parts === undefined ? [] : visit.parts },
    segments.map(segment => ({ sourceStartTick: segment.sourceStartTick,
      durationTicks: segment.sourceEndTick - segment.sourceStartTick })), tracks, spend).map(part => [part.trackId, part]));
  const fallback = plan.defaultRealization;
  if (fallback !== "fixed" && fallback !== "silent" && fallback !== "unspecified") invalid("Invalid Plan default realization.");
  const channelByTrack = new Map<string, string>();
  for (const [channelId, channel] of index.channels) {
    if (channel.kind !== "track") {
      if (channel.trackId !== undefined) invalid("Non-track Production channel has a Core Track reference.");
      continue;
    }
    const trackId = requiredString(channel.trackId);
    if (!tracks.has(trackId) || channelByTrack.has(trackId)) invalid("Missing or ambiguous Production Track binding.");
    channelByTrack.set(trackId, channelId);
  }
  const solo = playback.routing.solo;
  const selected = new Set(solo?.selectedSourceChannelIds ?? []);
  const masterPaths = new Set(playback.routing.masterPathChannelIds ?? []);
  const result: OstfpVisitScoreTrackInspection[] = [];
  for (const [trackId, track] of tracks) {
    const enabled = track.enabled === undefined ? true : track.enabled;
    if (typeof enabled !== "boolean") invalid("Invalid Core Track enabled flag.");
    const part = parts.get(trackId);
    const realization = part?.realization ?? fallback;
    const direction = part?.role === undefined ? inspectTimedPlayingRoles(track, spend)
      .find(({ start, end }) => start <= playback.sourceTick && playback.sourceTick < end) : undefined;
    const trackRole = track.role;
    if (trackRole !== undefined && typeof trackRole !== "string") invalid("Invalid Core Track role.");
    const playingRole = part?.role ?? direction?.role ?? trackRole ?? null;
    const playingRoleSource = part?.role !== undefined ? "visit-part" : direction ? "direction" : playingRole === null ? null : "track";
    const channelId = channelByTrack.get(trackId) ?? null;
    const status = !enabled ? "track-disabled"
      : realization === "fixed" ? "fixed-input"
        : realization === "open" ? "requires-realization" : realization;
    result.push(Object.freeze({
      trackId, channelId, enabled, realization, realizationSource: parts.has(trackId) ? "part" : "plan-default", status,
      playingRole, playingRoleSource,
      soloSelected: channelId === null || solo === null ? null : selected.has(channelId),
      masterPath: channelId === null || playback.routing.masterPathChannelIds === null ? null : masterPaths.has(channelId),
    }));
  }
  return Object.freeze(result);
}


function inspectFixedVisitEvents(
  score: RecordValue, tracks: readonly OstfpVisitScoreTrackInspection[], segments: readonly OstfpAudioVisitSegment[],
  segmentIndex: number, tick: number, maxChecks: number, planId: string, visitId: string,
): OstfpFixedVisitEvents {
  const managed = new Set<string>();
  const byTrack = new Set(tracks.filter((track) => track.status === "fixed-input").map((track) => track.trackId));

  const gates: OstfpFixedVisitEvents["gates"][number][] = [];
  const events: OstfpFixedVisitEvents["midiEvents"][number][] = [];
  const midiEntryWarnings: OstfpMidiEntryWarning[] = [];
  const entryEvents: Omit<OstfpMidiEntryOrder, "orderStatus">[] = [];
  const orderCounts = new Map<string, number>();
  let first = segmentIndex;
  let last = segmentIndex;
  while (first > 0 && segments[first]!.entry === "continuous") first--;
  while (last + 1 < segments.length && segments[last + 1]!.entry === "continuous") last++;
  const start = segments[first]!.sourceStartTick;
  const end = segments[last]!.sourceEndTick;
  let checks = 0;
  function spend(): void {
    if (checks >= maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Fixed Visit score inspection limit exceeded.");
    checks++;
  }
  const clipChoiceDependencyDiagnostics: CoreTakeGroupDiagnostic[] = [];
  const choiceConflicts = new Set<string>();
  const choiceEligibility = new Map<string, boolean>();
  if (score.clipChoices !== undefined) {
    const choices = record(score.clipChoices);
    auditClipChoiceDependencies(score, choices, spend, (item) => clipChoiceDependencyDiagnostics.push(Object.freeze(item)));
    const groupIds = new Set<string>();
    for (const group of records(choices.groups)) {
      spend();
      const groupId = requiredString(group.id);
      if (groupIds.has(groupId)) invalid("Duplicate Clip Choice group ID.");
      groupIds.add(groupId);
      const selected = group.selectedCandidateId === null ? null : requiredString(group.selectedCandidateId);
      const candidates = new Set<string>();
      const membership = new Map<string, boolean>();
      for (const candidate of records(group.candidates)) {
        spend();
        const candidateId = requiredString(candidate.id);
        if (candidates.has(candidateId)) invalid("Duplicate Clip Choice candidate ID.");
        candidates.add(candidateId);
        if (!Array.isArray(candidate.clipIds)) invalid("Expected Clip Choice candidate Clip IDs.");
        const memberIds = new Set<string>();
        for (const value of candidate.clipIds) {
          spend();
          const id = requiredString(value);
          if (memberIds.has(id)) invalid("Duplicate Clip ID in Clip Choice candidate.");
          memberIds.add(id);
          membership.set(id, membership.get(id) === true || candidateId === selected);
        }
      }
      if (candidates.size === 0 || (choices.status === "current" && selected !== null && !candidates.has(selected))) {
        invalid("Missing Clip Choice candidates or unresolved current selection.");
      }
      for (const [id, eligible] of membership) {
        if (choiceEligibility.has(id)) choiceConflicts.add(id);
        choiceEligibility.set(id, eligible);
      }
    }
    const resolved = new Set<string>();
    for (const track of records(score.tracks)) {
      const trackId = requiredString(track.id);
      for (const clip of records(track.clips)) {
        spend();
        const id = requiredString(clip.id);
        if (!choiceEligibility.has(id)) continue;
        if (resolved.has(id)) invalid("Ambiguous Clip Choice Clip ID.");
        resolved.add(id);
        if (choices.status !== "current" || clipChoiceDependencyDiagnostics.length > 0 || choiceConflicts.has(id)) {
          managed.add(trackId);
        }
      }
    }
    if (choices.status === "current" && resolved.size !== choiceEligibility.size) invalid("Unresolved Clip Choice Clip ID.");
  }
  const currentVisitKey = JSON.stringify([planId, visitId]);
  const overrideRanges = new Map<string, readonly (readonly [number, number])[]>([
    [currentVisitKey, segments.map((segment) => [segment.sourceStartTick, segment.sourceEndTick] as const)],
  ]);
  const checkAnchor = takeGroupAnchorCheck(score, spend);
  const compEligibilityByTrack = new Map<string, Map<string, boolean>>();
  const groupsByTrack = new Map<string, { group: RecordValue; comps: Map<string, RecordValue>; saved: string | null }[]>();
  const trackIds = new Set(tracks.map((track) => track.trackId));
  const identities = inspectCoreTakeGroupIdentities(score, trackIds, (issue) => {
    invalid(`Core Take Group ${issue.code} at ${issue.pointer}.`);
  }, spend);
  for (const { group, trackId, comps, saved } of identities) {
    if (!byTrack.has(trackId)) continue;
    const groups = groupsByTrack.get(trackId) ?? [];
    groups.push({ group, comps, saved });
    groupsByTrack.set(trackId, groups);
  }
  for (const track of records(score.tracks)) {
    const trackId = requiredString(track.id);
    const groups = groupsByTrack.get(trackId);
    if (groups === undefined) continue;
    const compEligibility = new Map<string, boolean>();
    compEligibilityByTrack.set(trackId, compEligibility);
    const clips = new Map<string, RecordValue>();
    for (const clip of records(track.clips)) {
      spend();
      const id = requiredString(clip.id);
      if (clips.has(id)) invalid("Duplicate Clip ID on Core Take Group Track.");
      clips.set(id, clip);
    }
    const groupIntervals: [number, number][] = [];
    for (const { group, comps, saved } of groups) {
      const start = group.startTick;
      const duration = group.durationTicks;
      if (!integerIn(start, 0, Number.MAX_SAFE_INTEGER) ||
          !integerIn(duration, 1, Number.MAX_SAFE_INTEGER - start)) invalid("Invalid Core Take Group range.");
      const end = start + duration;
      groupIntervals.push([start, end]);
      checkAnchor(group, [start, end]);
      const overrides = savedVisitCompOverrides(score, group, [start, end], overrideRanges, spend);
      const selected = overrides.get(currentVisitKey);
      const effective = selected === undefined ? saved : selected;
      const groupStart = start;
      function register(ids: unknown, stored: boolean, eligible: boolean): Map<string, readonly [number, number]> {
        if (!Array.isArray(ids)) invalid("Expected Core Take or Comp Clip IDs.");
        const intervals = new Map<string, readonly [number, number]>();
        for (const value of ids) {
          spend();
          const id = requiredString(value);
          const clip = clips.get(id);
          if (clip === undefined || compEligibility.has(id) || choiceEligibility.has(id) || clip.enabled !== stored ||
              !integerIn(clip.start, groupStart, end - 1) || !integerIn(clip.duration, 1, end - clip.start)) {
            invalid("Invalid Core Take or Comp Clip membership, interval, or saved flag.");
          }
          compEligibility.set(id, eligible);
          intervals.set(id, [clip.start, clip.start + clip.duration]);
        }
        let previousEnd = groupStart;
        for (const [clipStart, clipEnd] of [...intervals.values()].sort((a, b) => a[0] - b[0])) {
          spend();
          if (clipStart < previousEnd) invalid("Overlapping Clips in one Core Take or Comp.");
          previousEnd = clipEnd;
        }
        return intervals;
      }
      const takes = new Map<string, Map<string, readonly [number, number]>>();
      for (const [takeId, take] of indexTakes(group, spend)) {
        takes.set(takeId, register(take.clipIds, false, false));
      }
      const sourceNotes = new Set<string>();
      for (const take of takes.values()) {
        for (const clipId of take.keys()) {
          for (const note of records(clips.get(clipId)!.notes)) {
            spend();
            sourceNotes.add(requiredString(note.id));
          }
        }
      }
      const regionIds = new Set<string>();
      for (const [id, comp] of comps) {
        let cursor = start;
        let hasSource = false;
        const silence: [number, number][] = [];
        for (const region of records(comp.compRegions)) {
          spend();
          const regionId = requiredString(region.id);
          if (regionIds.has(regionId)) invalid("Duplicate Core Comp Region ID.");
          regionIds.add(regionId);
          const duration = region.durationTicks;
          if (region.startTick !== cursor || !integerIn(duration, 1, end - cursor)) {
            invalid("Core Comp map must partition its Take Group in order.");
          }
          const regionEnd = cursor + duration;
          if (region.kind === "source") {
            const interval = takes.get(requiredString(region.takeId))?.get(requiredString(region.clipId));
            if (interval === undefined || cursor < interval[0] || regionEnd > interval[1]) {
              invalid("Core Comp source must lie within a Clip of its named Take.");
            }
            hasSource = true;
          } else if (region.kind !== "silence" || "takeId" in region || "clipId" in region) {
            invalid("Invalid Core Comp silence Region.");
          } else {
            silence.push([cursor, regionEnd]);
          }
          cursor = regionEnd;
        }
        if (cursor !== end) invalid("Core Comp map must cover its Take Group.");
        if (!Array.isArray(comp.outputClipIds) || (comp.outputClipIds.length > 0) !== hasSource) {
          invalid("Core Comp materialized output does not match source presence.");
        }
        const outputNotes = new Set<string>();
        for (const [clipId, [clipStart]] of register(comp.outputClipIds, id === saved, id === effective)) {
          for (const note of records(clips.get(clipId)!.notes)) {
            spend();
            const noteId = requiredString(note.id);
            if (sourceNotes.has(noteId) || outputNotes.has(noteId)) invalid("Core Comp output Note IDs must be independent.");
            outputNotes.add(noteId);
            if (silence.length === 0 || !enabled(note.enabled) || note.probability === 0) continue;
            const attack = sourcePosition(clipStart, note.start);
            const duration = note.duration;
            if (!integerIn(duration, 1, Number.MAX_SAFE_INTEGER - attack)) invalid("Invalid Note duration.");
            for (const [from, to] of silence) {
              spend();
              if (attack < to && from < attack + duration) invalid("Core Comp output Note overlaps explicit silence.");
              if (attack + duration <= from) break;
            }
          }
        }
        const links = new Set<string>();
        for (const link of records(comp.noteLinks === undefined ? [] : comp.noteLinks)) {
          spend();
          const sourceId = requiredString(link.sourceNoteId);
          const outputId = requiredString(link.outputNoteId);
          const key = JSON.stringify([sourceId, outputId]);
          if (!sourceNotes.has(sourceId) || !outputNotes.has(outputId) || links.has(key)) {
            invalid("Invalid or duplicate Core Comp Note link.");
          }
          links.add(key);
        }
      }
      if ([...overrides.values()].some((id) => id !== null && !comps.has(id))) {
        invalid("Unresolved Core Comp ID.");
      }
      inspectSavedTakeSelection(group, (id) => comps.has(id), spend);
    }
    groupIntervals.sort((a, b) => a[0] - b[0]);
    let previousGroupEnd = 0;
    for (const [groupStart, groupEnd] of groupIntervals) {
      spend();
      if (groupStart < previousGroupEnd) invalid("Overlapping Core Take Groups on one Track.");
      previousGroupEnd = groupEnd;
    }
    const ordinary: [number, number][] = [];
    for (const [id, clip] of clips) {
      spend();
      if (compEligibility.has(id)) continue;
      if (!integerIn(clip.start, 0, Number.MAX_SAFE_INTEGER) ||
          !integerIn(clip.duration, 1, Number.MAX_SAFE_INTEGER - clip.start)) invalid("Invalid Clip interval.");
      ordinary.push([clip.start, clip.start + clip.duration]);
    }
    ordinary.sort((a, b) => a[0] - b[0]);
    let groupIndex = 0;
    for (const [clipStart, clipEnd] of ordinary) {
      spend();
      while (groupIndex < groupIntervals.length && groupIntervals[groupIndex]![1] <= clipStart) {
        spend();
        groupIndex++;
      }
      const group = groupIntervals[groupIndex];
      if (group !== undefined && clipEnd > group[0]) invalid("Unmanaged Clip overlaps a Core Take Group.");
    }
  }
  const unsupported = [...byTrack].filter((id) => managed.has(id));
  for (const id of unsupported) byTrack.delete(id);
  function sourcePosition(clipStart: number, local: unknown): number {
    if (!integerIn(local, -Number.MAX_SAFE_INTEGER, Number.MAX_SAFE_INTEGER) ||
        local < -clipStart || local > Number.MAX_SAFE_INTEGER - clipStart) invalid("Invalid clip-local source Tick.");
    return clipStart + local;
  }
  function enabled(value: unknown): boolean {
    if (value === undefined) return true;
    if (typeof value !== "boolean") invalid("Invalid Clip or Note enabled flag.");
    return value;
  }
  let midiBusCounts: Map<string, number> | undefined;
  function midiBusStatus(busId: string | null): OstfpMidiEntryWarning["busStatus"] {
    if (busId === null) return "undeclared";
    if (midiBusCounts === undefined) {
      midiBusCounts = new Map();
      if (score.midi !== undefined) {
        for (const bus of records(record(score.midi).buses)) {
          spend();
          const id = requiredString(bus.id);
          midiBusCounts.set(id, (midiBusCounts.get(id) ?? 0) + 1);
        }
      }
    }
    const count = midiBusCounts.get(busId);
    return count === undefined ? "missing" : count === 1 ? "resolved" : "ambiguous";
  }
  const active = new Map<string, boolean>();
  const declared = new Set<string>();
  const pending: { trackId: string; clipId: string; eventId: string; targetNoteId: string | null }[] = [];
  for (const track of records(score.tracks)) {
    const trackId = requiredString(track.id);
    if (!byTrack.has(trackId)) continue;
    for (const clip of records(track.clips)) {
      spend();
      const clipId = requiredString(clip.id);
      if (choiceEligibility.get(clipId) === false ||
          !(compEligibilityByTrack.get(trackId)?.get(clipId) ?? enabled(clip.enabled))) continue;
      const clipStart = clip.start;
      if (!integerIn(clipStart, 0, Number.MAX_SAFE_INTEGER)) invalid("Invalid Clip start Tick.");
      for (const note of records(clip.notes)) {
        spend();
        if (!enabled(note.enabled)) continue;
        const noteId = requiredString(note.id);
        const key = JSON.stringify([trackId, noteId]);
        if (declared.has(key)) invalid("Ambiguous Note ID in fixed Visit.");
        declared.add(key);
        const attack = sourcePosition(clipStart, note.start);
        const duration = note.duration;
        if (!integerIn(duration, 1, Number.MAX_SAFE_INTEGER - attack)) invalid("Invalid Note duration.");
        const probability = note.probability === undefined ? 1 : note.probability;
        if (typeof probability !== "number" || !Number.isFinite(probability) || probability < 0 || probability > 1) invalid("Invalid Note probability.");
        const release = Math.min(attack + duration, end);
        if (probability === 0 || attack < start || attack > tick || release <= tick) continue;
        const conditional = probability < 1;
        active.set(key, conditional);
        gates.push(Object.freeze({ trackId, clipId, noteId, sourceAttackTick: attack, sourceReleaseTick: release,
          onset: attack === tick, cut: release < attack + duration, conditional }));
      }
      for (const event of records(clip.midiEvents === undefined ? [] : clip.midiEvents)) {
        spend();
        const sourceEventTick = sourcePosition(clipStart, event.start);
        const eventType = event.type;
        if (sourceEventTick <= start && event.targetNoteId === undefined &&
            (eventType === "controlChange" || eventType === "programChange" || eventType === "pitchBend")) {
          const declaredChannel = event.channel;
          let channel: number | null = null;
          if (declaredChannel !== undefined) {
            if (!integerIn(declaredChannel, 1, 16)) invalid("Invalid MIDI channel.");
            channel = declaredChannel;
          }
          const midi = track.midi === undefined ? undefined : record(track.midi);
          const busId = midi?.busId === undefined ? null : requiredString(midi.busId);
          let effectiveChannel = channel;
          if (midi?.mode === "singleChannel") {
            const trackChannel = midi.channel;
            if (!integerIn(trackChannel, 1, 16)) invalid("Invalid single-channel Track MIDI channel.");
            effectiveChannel = channel === null || channel === trackChannel ? trackChannel : null;
          }
          const route = { trackId, clipId, eventId: requiredString(event.id),
            eventType, channel, sourceEventTick, sourceEntryTick: start,
            busId, busStatus: midiBusStatus(busId), effectiveChannel } as const;
          if (sourceEventTick < start) {
            midiEntryWarnings.push(Object.freeze(route));
          } else {
            const order = event.order === undefined ? 1 : event.order;
            if (!integerIn(order, -Number.MAX_SAFE_INTEGER, Number.MAX_SAFE_INTEGER)) invalid("Invalid MIDI order key.");
            const controller = eventType === "controlChange" ? event.controller : null;
            if (eventType === "controlChange" && !integerIn(controller, 0, 119)) invalid("Invalid MIDI controller.");
            const value = eventType === "controlChange" ? event.value
              : eventType === "programChange" ? event.program : event.value14;
            if (!integerIn(value, 0, eventType === "pitchBend" ? 16383 : 127)) invalid("Invalid MIDI entry value.");
            const entry = { event: Object.freeze(route), order, value, controller: typeof controller === "number" ? controller : null };
            entryEvents.push(entry);
            const key = entryOrderKey(entry);
            if (key !== null) orderCounts.set(key, (orderCounts.get(key) ?? 0) + 1);
          }
        }
        if (sourceEventTick !== tick) continue;
        pending.push({ trackId, clipId, eventId: requiredString(event.id),
          targetNoteId: event.targetNoteId === undefined ? null : requiredString(event.targetNoteId) });
      }
    }
  }
  function entryOrderKey(entry: Omit<OstfpMidiEntryOrder, "orderStatus">): string | null {
    const { busStatus, effectiveChannel, busId } = entry.event;
    return busStatus === "resolved" && effectiveChannel !== null
      ? JSON.stringify([busId, effectiveChannel, entry.order]) : null;
  }
  const midiEntryOrder = entryEvents.map((entry): OstfpMidiEntryOrder => {
    const key = entryOrderKey(entry);
    const orderStatus = key === null ? "unresolved-route" : orderCounts.get(key) === 1 ? "unique-key" : "tied-key";
    return Object.freeze({ ...entry, orderStatus });
  });
  const entryPrograms: OstfpMidiEntryProgram[] = [];
  const bankRoutes = new Map<string, OstfpMidiEntryOrder[]>();
  for (const entry of midiEntryOrder) {
    const { busId, busStatus, effectiveChannel, eventType } = entry.event;
    if (busStatus !== "resolved" || effectiveChannel === null ||
        (eventType !== "programChange" && entry.controller !== 0 && entry.controller !== 32)) continue;
    const key = JSON.stringify([busId, effectiveChannel]);
    const route = bankRoutes.get(key);
    if (route === undefined) bankRoutes.set(key, [entry]);
    else route.push(entry);
  }
  for (const route of bankRoutes.values()) {
    route.sort((a, b) => a.order - b.order);
    let msb: number | null | undefined;
    let lsb: number | null | undefined;
    for (let i = 0; i < route.length;) {
      const order = route[i]!.order;
      let nextMsb: number | null | undefined;
      let nextLsb: number | null | undefined;
      const programs: OstfpMidiEntryOrder[] = [];
      while (i < route.length && route[i]!.order === order) {
        const entry = route[i++]!;
        if (entry.controller === 0) nextMsb = nextMsb === undefined ? entry.value : null;
        else if (entry.controller === 32) nextLsb = nextLsb === undefined ? entry.value : null;
        else programs.push(entry);
      }
      const bankMsb = nextMsb === undefined ? msb : null;
      const bankLsb = nextLsb === undefined ? lsb : null;
      const status = programs.length > 1 || bankMsb === null || bankLsb === null ? "ambiguous-order"
        : bankMsb === undefined || bankLsb === undefined ? "missing-bank" : "explicit";
      for (const program of programs) {
        entryPrograms.push(Object.freeze({ program, bankMsb: bankMsb ?? null, bankLsb: bankLsb ?? null, status }));
      }
      if (nextMsb !== undefined) msb = nextMsb;
      if (nextLsb !== undefined) lsb = nextLsb;
    }
  }
  const entryState = new Map<string, { order: number; state: OstfpMidiEntryState }>();
  for (const entry of midiEntryOrder) {
    const { busId, busStatus, effectiveChannel, eventType, sourceEntryTick } = entry.event;
    if (busStatus !== "resolved" || busId === null || effectiveChannel === null) continue;
    const key = JSON.stringify([busId, effectiveChannel, eventType, entry.controller]);
    const previous = entryState.get(key);
    if (previous !== undefined && previous.order > entry.order) continue;
    const tied = previous?.order === entry.order;
    const state: OstfpMidiEntryState = Object.freeze({
      busId, channel: effectiveChannel, eventType, controller: entry.controller, sourceEntryTick,
      value: tied ? null : entry.value, status: tied ? "tied-key" : "explicit",
    });
    entryState.set(key, { order: entry.order, state });
  }
  for (const event of pending) {
    const target = event.targetNoteId === null ? undefined : active.get(JSON.stringify([event.trackId, event.targetNoteId]));
    const status = event.targetNoteId === null ? "untargeted"
      : target === undefined ? "target-not-active" : target ? "conditional-target" : "target-active";
    events.push(Object.freeze({ ...event, status }));
  }
  return Object.freeze({ gates: Object.freeze(gates), midiEvents: Object.freeze(events),
    midiEntryWarnings: Object.freeze(midiEntryWarnings), midiEntryOrder: Object.freeze(midiEntryOrder),
    midiEntryPrograms: Object.freeze(entryPrograms),
    midiEntryState: Object.freeze([...entryState.values()].map(({ state }) => state)),
    unsupportedTrackIds: Object.freeze(unsupported),
    clipChoiceDependencyDiagnostics: Object.freeze(clipChoiceDependencyDiagnostics) });
}


type AudioMemberCode = "invalid-region-fade" | "region-fade-total" | "invalid-region-source-asset" |
  "invalid-asset-frame-count" | "invalid-region-frame-window" | "region-frame-window-outside-asset";

export function audioMemberIssue(region: RecordValue, assets: ReadonlyMap<string, RecordValue>, duration: number):
  { code: AudioMemberCode; field: string; assetId?: string } | null {
  const fadeIn = region.fadeInTicks === undefined ? 0 : region.fadeInTicks;
  const fadeOut = region.fadeOutTicks === undefined ? 0 : region.fadeOutTicks;
  if (!integerIn(fadeIn, 0, duration)) return { code: "invalid-region-fade", field: "fadeInTicks" };
  if (!integerIn(fadeOut, 0, duration)) return { code: "invalid-region-fade", field: "fadeOutTicks" };
  if (fadeOut > duration - fadeIn) return { code: "region-fade-total", field: "fadeOutTicks" };
  const assetId = region.sourceAssetId;
  if (typeof assetId !== "string") return { code: "invalid-region-source-asset", field: "sourceAssetId" };
  const asset = assets.get(assetId);
  if (asset?.purpose !== "audioSource") return { code: "invalid-region-source-asset", field: "sourceAssetId" };
  if (!integerIn(asset.frameCount, 1, Number.MAX_SAFE_INTEGER)) {
    return { code: "invalid-asset-frame-count", field: "frameCount", assetId };
  }
  if (!integerIn(region.sourceStartFrame, 0, Number.MAX_SAFE_INTEGER)) {
    return { code: "invalid-region-frame-window", field: "sourceStartFrame" };
  }
  if (!integerIn(region.sourceFrameCount, 1, Number.MAX_SAFE_INTEGER)) {
    return { code: "invalid-region-frame-window", field: "sourceFrameCount" };
  }
  if (!fitsAudioSourceFrames(region, asset)) return { code: "region-frame-window-outside-asset", field: "sourceFrameCount" };
  return null;
}

class AudioMemberMetadataError extends SdkError {
  constructor(code: AudioMemberCode, field: string) {
    super("SDK.INVALID_STRUCTURE", `Audio Comp member ${code} at ${field}.`);
  }
}

function validateCompAudioRegion(
  id: string, regions: ReadonlyMap<string, RecordValue>, assets: ReadonlyMap<string, RecordValue>,
  bounds: readonly [number, number],
) {
  const region = regions.get(id);
  if (region === undefined) invalid("Unresolved Audio Comp member Region.");
  const [start, end] = visitTickRange(region.startTick, region.durationTicks);
  if (start < bounds[0] || end > bounds[1]) invalid("Audio Comp member Region is outside its Take Group.");
  const issue = audioMemberIssue(region, assets, end - start);
  if (issue !== null) throw new AudioMemberMetadataError(issue.code, issue.field);
  return { start, end, region };
}

type AudioTransitionCode =
  "invalid-transition-window" | "invalid-transition-junction" | "transition-outside-candidates" |
  "transition-output-mode" | "overlapping-transition-windows" | "undeclared-output-overlap" |
  "transition-fade-mismatch" | "unmatched-transition-window" | "transition-output-coverage" | "rendered-output-reuses-source-asset" | "audio-comp-prerequisite";

class AudioTransitionError extends SdkError {
  constructor(readonly code: AudioTransitionCode, readonly pointer: string) {
    super("SDK.INVALID_STRUCTURE", `Audio Comp ${code} at ${pointer}.`);
  }
}

function validateAudioCompMaps(
  group: RecordValue, bounds: readonly [number, number], takes: ReadonlyMap<string, RecordValue>,
  regions: ReadonlyMap<string, RecordValue>, assets: ReadonlyMap<string, RecordValue>, spend: () => void,
  score: RecordValue, cropChecks: OstfpAudioCropCheck[], scoreBytes: ByteSequence,
): void {
  let tempos: TempoPoint[] | null | undefined;
  const candidates = new Map<string, string>();
  for (const [takeId, take] of takes) {
    if (!Array.isArray(take.audioRegionIds)) invalid("Expected candidate Audio Region IDs.");
    const intervals: [number, number][] = [];
    for (const value of take.audioRegionIds) {
      spend();
      const id = requiredString(value);
      const { start, end } = validateCompAudioRegion(id, regions, assets, bounds);
      intervals.push([start, end]);
      candidates.set(id, takeId);
    }
    let previousEnd = bounds[0];
    for (const [start, end] of intervals.sort((a, b) => a[0] - b[0])) {
      spend();
      if (start < previousEnd) invalid("Overlapping candidate Regions in one Audio Take.");
      previousEnd = end;
    }
  }
  const regionIds = new Set<string>();
  for (const comp of records(group.comps)) {
    spend();
    let cursor = bounds[0];
    let hasSource = false;
    const selections: { start: number; end: number; candidateId: string | null;
      candidateStart: number; candidateEnd: number }[] = [];
    for (const region of records(comp.compRegions)) {
      spend();
      const id = requiredString(region.id);
      if (regionIds.has(id)) invalid("Duplicate Audio Comp Region ID.");
      regionIds.add(id);
      const [start, end] = visitTickRange(region.startTick, region.durationTicks);
      if (start !== cursor || end > bounds[1]) invalid("Audio Comp map must partition its Take Group in order.");
      let selection = { start, end, candidateId: null as string | null, candidateStart: start, candidateEnd: end };
      if (region.kind === "source") {
        const takeId = requiredString(region.takeId);
        const candidateId = requiredString(region.audioRegionId);
        const candidate = regions.get(candidateId);
        if (candidate === undefined || candidates.get(candidateId) !== takeId) {
          invalid("Audio Comp source must reference an Audio Region of its named Take.");
        }
        const [candidateStart, candidateEnd] = visitTickRange(candidate.startTick, candidate.durationTicks);
        if (start < candidateStart || end > candidateEnd) invalid("Audio Comp source exceeds its candidate interval.");
        selection = { start, end, candidateId, candidateStart, candidateEnd };
        hasSource = true;
      } else if (region.kind !== "silence" || "takeId" in region || "audioRegionId" in region) {
        invalid("Invalid Audio Comp silence Region.");
      }
      const previous = selections[selections.length - 1];
      if (previous !== undefined && previous.candidateId === selection.candidateId) previous.end = end;
      else selections.push(selection);
      cursor = end;
    }
    if (cursor !== bounds[1]) invalid("Audio Comp map must cover its Take Group.");
    const transitions = records(comp.transitions === undefined ? [] : comp.transitions);
    if (!Array.isArray(comp.outputAudioRegionIds) || (comp.outputAudioRegionIds.length > 0) !== hasSource ||
        (!hasSource && transitions.length > 0)) {
      invalid("Audio Comp output or transitions do not match source presence.");
    }
    const mode = comp.outputMode;
    if (mode !== "regions" && mode !== "rendered") throw new AudioTransitionError("transition-output-mode", "/outputMode");
    const junctions = new Map<number, number>();
    for (let i = 1; transitions.length > 0 && i < selections.length; i++) {
      spend();
      junctions.set(selections[i]!.start, i);
    }
    const windows: { start: number; end: number; pointer: string; junction: number }[] = [];
    const expanded = selections.map(({ start, end }) => ({ start, end }));
    for (const [i, transition] of transitions.entries()) {
      spend();
      const pointer = `/transitions/${i}`;
      let window: readonly [number, number];
      try {
        window = visitTickRange(transition.startTick, transition.durationTicks);
      } catch (error) {
        if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.INVALID_STRUCTURE") throw error;
        throw new AudioTransitionError("invalid-transition-window", pointer);
      }
      const [start, end] = window;
      const at = transition.atTick;
      const index = integerIn(at, 0, Number.MAX_SAFE_INTEGER) ? junctions.get(at) : undefined;
      if (index === undefined || !integerIn(at, start + 1, end - 1)) {
        throw new AudioTransitionError("invalid-transition-junction", pointer + "/atTick");
      }
      const left = selections[index - 1]!;
      const right = selections[index]!;
      if (left.candidateId === null || right.candidateId === null ||
          start < Math.max(left.start, left.candidateStart, right.candidateStart) ||
          end > Math.min(right.end, left.candidateEnd, right.candidateEnd)) {
        throw new AudioTransitionError("transition-outside-candidates", pointer);
      }
      const curve = transition.curve;
      if (curve !== "linear" && (mode !== "rendered" || (curve !== "equalPower" && curve !== "customRendered"))) {
        throw new AudioTransitionError("transition-output-mode", pointer + "/curve");
      }
      windows.push({ start, end, pointer, junction: index });
      expanded[index - 1]!.end = end;
      expanded[index]!.start = start;
    }
    let previousEnd = bounds[0];
    for (const { start, end, pointer } of windows.sort((a, b) => a.start - b.start)) {
      spend();
      if (start < previousEnd) throw new AudioTransitionError("overlapping-transition-windows", pointer);
      previousEnd = end;
    }
    const output = comp.outputAudioRegionIds.map((value, index) => {
      spend();
      return { ...validateCompAudioRegion(requiredString(value), regions, assets, bounds), index };
    });
    if (mode === "rendered") {
      const candidateAssets = new Set<string>();
      for (const id of candidates.keys()) {
        spend();
        candidateAssets.add(requiredString(regions.get(id)?.sourceAssetId));
      }
      for (const item of output) {
        spend();
        if (candidateAssets.has(requiredString(item.region.sourceAssetId))) {
          throw new AudioTransitionError("rendered-output-reuses-source-asset", `/outputAudioRegionIds/${item.index}`);
        }
      }
      continue;
    }
    const declared = new Map(windows.map((window) => [window.start, window] as const));
    output.sort((a, b) => a.start - b.start || a.end - b.end);
    const assignments = new Map<number, { selection: number; fadeIn?: number; fadeOut?: number } | null>();
    function assign(index: number, selection: number, fade: "fadeIn" | "fadeOut", duration: number) {
      const current = assignments.get(index);
      assignments.set(index, current === null || (current !== undefined && current.selection !== selection)
        ? null : { ...current, selection, [fade]: duration });
    }
    for (let i = 1; i < output.length; i++) {
      spend();
      const left = output[i - 1]!;
      const right = output[i]!;
      if (right.start >= left.end) continue;
      const duration = left.end - right.start;
      const forward = left.region.fadeOutTicks === duration && right.region.fadeInTicks === duration;
      const reverse = left.start === right.start && left.end === right.end &&
        right.region.fadeOutTicks === duration && left.region.fadeInTicks === duration;
      const window = declared.get(right.start);
      if (left.end > right.end || window?.end !== left.end) {
        throw new AudioTransitionError("undeclared-output-overlap", `/outputAudioRegionIds/${right.index}`);
      }
      if (!forward && !reverse) throw new AudioTransitionError("transition-fade-mismatch", window.pointer);
      if (forward && reverse) {
        assignments.set(left.index, null);
        assignments.set(right.index, null);
      } else {
        assign((forward ? left : right).index, window.junction - 1, "fadeOut", duration);
        assign((forward ? right : left).index, window.junction, "fadeIn", duration);
      }
      declared.delete(right.start);
    }
    for (const window of declared.values()) throw new AudioTransitionError("unmatched-transition-window", window.pointer);
    if (transitions.length) {
      const ranges: [number, number][] = [];
      for (const selection of selections) {
        spend();
        if (selection.candidateId === null) continue;
        const last = ranges.at(-1);
        if (last?.[1] === selection.start) last[1] = selection.end;
        else ranges.push([selection.start, selection.end]);
      }
      let next = 0;
      for (const [start, end] of ranges) {
        let cursor = start;
        while (next < output.length && output[next]!.start <= cursor) {
          spend();
          const item = output[next++]!;
          if (item.start < start || item.end > end) {
            throw new AudioTransitionError("transition-output-coverage", `/outputAudioRegionIds/${item.index}`);
          }
          cursor = Math.max(cursor, item.end);
        }
        if (cursor !== end) throw new AudioTransitionError("transition-output-coverage", "/outputAudioRegionIds");
      }
      if (next !== output.length) throw new AudioTransitionError("transition-output-coverage", "/outputAudioRegionIds");
    }
    let selectionIndex = 0;
    let windowIndex = 0;
    for (const { start, end, region, index } of output) {
      spend();
      while (selectionIndex < selections.length && selections[selectionIndex]!.end <= start) {
        spend();
        selectionIndex++;
      }
      const selection = selections[selectionIndex];
      while (windowIndex < windows.length && windows[windowIndex]!.end <= start) {
        spend();
        windowIndex++;
      }
      const window = windows[windowIndex];
      const assignment = assignments.get(index);
      const limits = assignment && expanded[assignment.selection]!;
      const candidateId = assignment === undefined
        ? ((window === undefined || end <= window.start) && selection !== undefined && end <= selection.end ? selection.candidateId : null)
        : (assignment !== null && limits && start >= limits.start && end <= limits.end ? selections[assignment.selection]!.candidateId : null);
      const candidate = candidateId === null ? undefined : regions.get(candidateId);
      let status: OstfpAudioCropCheck["status"] = "unresolved";
      let gainStatus: OstfpAudioCropCheck["gainStatus"] = "unresolved";
      let fadeStatus: OstfpAudioCropCheck["fadeStatus"] = "unresolved";
      let idealFrameRange: OstfpAudioCropCheck["idealFrameRange"] = null;
      if (candidate !== undefined) {
        const [candidateStart, candidateEnd] = visitTickRange(candidate.startTick, candidate.durationTicks);
        const fadeIn = (candidate.fadeInTicks ?? 0) as number;
        const fadeOut = (candidate.fadeOutTicks ?? 0) as number;
        const fadeInEnd = candidateStart + fadeIn;
        const fadeOutStart = candidateEnd - fadeOut;
        const usesFadeIn = start < fadeInEnd;
        const usesFadeOut = end > fadeOutStart;
        if ((usesFadeIn && (assignment?.fadeIn !== undefined || start !== candidateStart || end < fadeInEnd)) ||
            (usesFadeOut && (assignment?.fadeOut !== undefined || end !== candidateEnd || start > fadeOutStart))) {
          fadeStatus = "unrepresentable";
        } else {
          fadeStatus = (region.fadeInTicks ?? 0) === (assignment?.fadeIn ?? (usesFadeIn ? fadeIn : 0)) &&
            (region.fadeOutTicks ?? 0) === (assignment?.fadeOut ?? (usesFadeOut ? fadeOut : 0)) ? "exact" : "differs";
        }
        const originalGain = candidate.gainDb;
        const outputGain = region.gainDb;
        if (typeof originalGain === "number" && Number.isFinite(originalGain) &&
            typeof outputGain === "number" && Number.isFinite(outputGain)) {
          gainStatus = originalGain === outputGain ? "exact" : "differs";
        }
        if (region.sourceAssetId !== candidate.sourceAssetId || region.playbackMode !== candidate.playbackMode ||
            region.pitchPolicy !== candidate.pitchPolicy) {
          status = "differs";
        } else if (candidate.playbackMode === "fit") {
          const duration = BigInt(candidate.durationTicks as number);
          const count = BigInt(candidate.sourceFrameCount as number);
          const frame = BigInt(candidate.sourceStartFrame as number);
          const offset = BigInt(start - (candidate.startTick as number));
          const candidateStart = candidate.startTick as number;
          const serialize = ([n, d]: FrameFraction) => Object.freeze({ numerator: n.toString(), denominator: d.toString() });
          idealFrameRange = Object.freeze({ start: serialize(fitRegionPhase(candidate, start - candidateStart)),
            end: serialize(fitRegionPhase(candidate, end - candidateStart)) });
          status = (BigInt(region.sourceStartFrame as number) - frame) * duration === count * offset &&
            BigInt(region.sourceFrameCount as number) * duration === count * BigInt(end - start) ? "exact" : "differs";
        } else if (candidate.playbackMode === "native") {
          if (tempos === undefined) tempos = sourceTempos(score, spend, scoreBytes);
          const ppq = score.ppq;
          if (!integerIn(ppq, 1, 960000)) invalid("Invalid Score PPQ.");
          const asset = assets.get(requiredString(candidate.sourceAssetId));
          const phases = [candidate, region].map((item) => nativePhase(
            item.sourceStartFrame as number, item.sourceFrameCount as number, asset, ppq, tempos ?? null,
            item.startTick as number, start, end, spend,
          ));
          const [source, result] = phases;
          if (source?.status === "integrated" && result?.status === "integrated" &&
              source.exhaustion !== "exhausted-at-entry") {
            const audibleEnd = (phase: Extract<NativePhase, { status: "integrated" }>) => {
              const limit = BigInt(phase.sourceStartFrame + phase.sourceFrameCount);
              return phase.exhaustion === "reaches-window-end"
                ? Object.freeze({ numerator: limit.toString(), denominator: "1" }) : phase.end;
            };
            const sourceEnd = audibleEnd(source);
            const resultEnd = audibleEnd(result);
            idealFrameRange = Object.freeze({ start: source.start, end: sourceEnd });
            status = source.start.numerator === result.start.numerator &&
              source.start.denominator === result.start.denominator && sourceEnd.numerator === resultEnd.numerator &&
              sourceEnd.denominator === resultEnd.denominator
              ? "exact" : "differs";
          }
        }
      }
      cropChecks.push(Object.freeze({ groupId: requiredString(group.id), compId: requiredString(comp.id),
        outputRegionId: requiredString(region.id), candidateRegionId: candidateId, status, gainStatus, fadeStatus, idealFrameRange }));
    }
  }
}

function resolveAudioVisit(
  score: RecordValue, production: RecordValue, playback: OstfpPlaybackInspection,
  plan: RecordValue, visit: RecordValue, maxChecks: number, assets: ReadonlyMap<string, RecordValue>,
  scoreBytes: ByteSequence, visitTick?: number,
): OstfpAudioVisitInspection {
  if (!integerIn(maxChecks, 0, Number.MAX_SAFE_INTEGER)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid Visit intersection limit.");
  }
  if (playback.selectionIssues.length !== 0) invalid("Resolve saved Audio Region selection conflicts before inspecting a Visit.");
  const planId = requiredString(plan.id);
  const visitId = requiredString(visit.id);
  const segments = visitSourceRanges(score, visit);

  let visitLength = 0;
  let previousEnd: number | undefined;
  const segmentReports = segments.map(([start, end]): OstfpAudioVisitSegment => {
    const duration = end - start;
    if (duration > Number.MAX_SAFE_INTEGER - visitLength) invalid("Visit Tick span exceeds the safe integer range.");
    const entry = previousEnd === undefined ? "visit-entry" : previousEnd === start ? "continuous" : "hard-cut";
    const report = Object.freeze({
      sourceStartTick: start, sourceEndTick: end, visitStartTick: visitLength, visitEndTick: visitLength + duration, entry,
    });
    visitLength += duration;
    previousEnd = end;
    return report;
  });

  const point = visitTick === undefined ? null : visitPointAt(segmentReports, visitTick);
  let checks = 0;
  function spend(): void {
    if (checks >= maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Visit work limit exceeded.");
    checks++;
  }
  function intersect(a: readonly [number, number], b: readonly [number, number]) {
    spend();
    const start = Math.max(a[0], b[0]);
    const end = Math.min(a[1], b[1]);
    return start < end ? { startTick: start, endTick: end } : null;
  }
  const currentVisitKey = JSON.stringify([planId, visitId]);
  const overrideRanges = new Map<string, readonly (readonly [number, number])[]>([[currentVisitKey, segments]]);
  const checkAnchor = takeGroupAnchorCheck(score, spend);
  const groups: OstfpAudioVisitInspection["groups"][number][] = [];
  const active = new Map<string, readonly [number, number] | null>();
  for (const region of playback.regions) {
    if (region.selection === "ordinary" || (point !== null && region.selection === "muted")) active.set(region.id, null);
  }
  const cropChecks: OstfpAudioCropCheck[] = [];
  const audioGroups = records(production.audioTakeGroups === undefined ? [] : production.audioTakeGroups);
  const audioRegions = records(production.audioRegions === undefined ? [] : production.audioRegions);
  const regionIndex = new Map<string, RecordValue>();
  if (audioGroups.length > 0) {
    for (const region of audioRegions) {
      spend();
      regionIndex.set(requiredString(region.id), region);
    }
  }
  const groupRangesByChannel = new Map<string, (readonly [number, number])[]>();
  for (const group of audioGroups) {
    spend();
    const groupId = requiredString(group.id);
    const bounds = visitTickRange(group.startTick, group.durationTicks);
    const channelId = requiredString(group.channelId);
    const ranges = groupRangesByChannel.get(channelId) ?? [];
    ranges.push(bounds);
    groupRangesByChannel.set(channelId, ranges);
    checkAnchor(group, bounds);
    validateAudioCompMaps(group, bounds, indexTakes(group, spend), regionIndex, assets, spend, score, cropChecks, scoreBytes);
    const overlaps = segments.some((segment) => intersect(bounds, segment) !== null);
    const overrides = savedVisitCompOverrides(score, group, bounds, overrideRanges, spend);
    const compIds = new Set<string>();
    for (const comp of records(group.comps)) {
      spend();
      const id = requiredString(comp.id);
      if (compIds.has(id)) invalid("Duplicate Audio Comp ID.");
      compIds.add(id);
    }
    for (const id of overrides.values()) {
      if (id !== null && !compIds.has(id)) invalid("Unresolved Audio Comp ID.");
    }
    inspectSavedTakeSelection(group, (id) => compIds.has(id), spend);
    if (!overlaps) continue;
    const override = overrides.get(currentVisitKey);
    const selected = override === undefined ? group.activeCompId : override;
    const compId = selected === null ? null : requiredString(selected);
    if (compId !== null) {
      const comp = uniqueVisitRecord(group.comps, compId);
      if (!Array.isArray(comp.outputAudioRegionIds)) invalid("Expected materialized Audio Region IDs.");
      for (const value of comp.outputAudioRegionIds) active.set(requiredString(value), bounds);
    }
    groups.push(Object.freeze({ groupId, compId, source: override === undefined ? "saved" : "visit" }));
  }
  for (const ranges of groupRangesByChannel.values()) {
    ranges.sort((a, b) => a[0] - b[0]);
    let previousEnd = 0;
    for (const [start, end] of ranges) {
      spend();
      if (start < previousEnd) invalid("Overlapping Audio Take Groups on one Channel.");
      previousEnd = end;
    }
  }
  if (groupRangesByChannel.size !== 0) {
    for (const row of playback.regions) {
      spend();
      if (row.selection !== "ordinary" && row.selection !== "muted") continue;
      const ranges = groupRangesByChannel.get(row.channelId);
      if (ranges === undefined) continue;
      const region = regionIndex.get(row.id)!;
      const [start, end] = visitTickRange(region.startTick, region.durationTicks);
      let low = 0;
      let high = ranges.length;
      while (low < high) {
        spend();
        const mid = low + Math.floor((high - low) / 2);
        if (ranges[mid]![1] <= start) low = mid + 1;
        else high = mid;
      }
      const next = ranges[low];
      if (next !== undefined && next[0] < end) invalid("Unmanaged Audio Region overlaps an Audio Take Group.");
    }
  }
  let tempos: TempoPoint[] | null | undefined;
  const slices: OstfpAudioVisitInspection["slices"][number][] = [];
  for (const region of audioRegions) {
    const regionId = requiredString(region.id);
    if (!active.has(regionId)) continue;
    const bounds = visitTickRange(region.startTick, region.durationTicks);
    const groupBounds = active.get(regionId);
    if (groupBounds !== undefined && groupBounds !== null &&
        (bounds[0] < groupBounds[0] || bounds[1] > groupBounds[1])) {
      invalid("Materialized Audio Region is outside its Take Group range.");
    }
    const assetId = requiredString(region.sourceAssetId);
    segments.forEach((segment, segmentIndex) => {
      if (point !== null && point.index !== segmentIndex) return;
      const slice = intersect(bounds, point === null ? segment : [point.sourceTick, point.sourceTick + 1]);
      if (slice === null) return;
      const report = segmentReports[segmentIndex]!;
      const regionStartOffsetTicks = slice.startTick - bounds[0];
      const regionEndOffsetTicks = slice.endTick - bounds[0];
      const regionDurationTicks = bounds[1] - bounds[0];
      const frame = region.sourceStartFrame;
      const count = region.sourceFrameCount;
      if (!integerIn(frame, 0, Number.MAX_SAFE_INTEGER) || !integerIn(count, 1, Number.MAX_SAFE_INTEGER) ||
          count > Number.MAX_SAFE_INTEGER - frame) invalid("Invalid Audio Region source frame window.");
      let phase: OstfpAudioVisitSlice["phase"];
      if (region.playbackMode === "fit") {
        const duration = BigInt(regionDurationTicks);
        const base = BigInt(frame) * duration;
        const width = BigInt(count);
        phase = Object.freeze({
          mode: "fit", denominator: duration.toString(),
          startNumerator: (base + width * BigInt(regionStartOffsetTicks)).toString(),
          endNumerator: (base + width * BigInt(regionEndOffsetTicks)).toString(),
        });
      } else if (region.playbackMode === "native") {
        if (tempos === undefined) tempos = sourceTempos(score, undefined, scoreBytes);
        const ppq = score.ppq;
        if (!integerIn(ppq, 1, 960000)) invalid("Invalid Score PPQ.");
        phase = nativePhase(frame, count, assets.get(assetId), ppq, tempos, bounds[0], slice.startTick, slice.endTick, spend);
      } else invalid("Invalid Audio Region playback mode.");
      slices.push(Object.freeze({
        regionId, assetId, segmentIndex, ...slice,
        visitStartTick: report.visitStartTick + (slice.startTick - report.sourceStartTick),
        visitEndTick: report.visitStartTick + (slice.endTick - report.sourceStartTick),
        regionStartOffsetTicks, regionEndOffsetTicks, regionDurationTicks, phase,
      }));
    });
  }
  return Object.freeze({ groups: Object.freeze(groups), segments: Object.freeze(segmentReports),
    slices: Object.freeze(slices), cropChecks: Object.freeze(cropChecks) });
}


function resolveLiveAudioComp(
  production: RecordValue, playback: OstfpPlaybackInspection, groupId: string, options: OstfpLiveAudioOptions,
): OstfpLiveAudioInspection {
  if (playback.selectionIssues.length !== 0) invalid("Resolve saved Audio Region selection conflicts before inspecting a launch.");
  const matches = records(production.audioTakeGroups === undefined ? [] : production.audioTakeGroups)
    .filter((group) => group.id === groupId);
  if (matches.length !== 1) invalid("Missing or ambiguous audio Take Group.");
  const group = matches[0]!;
  const comps = new Map(records(group.comps).map((comp) => [requiredString(comp.id), comp] as const));
  const saved = group.activeCompId === null ? null : requiredString(group.activeCompId);
  const { mode, candidates } = inspectSavedTakeSelection(group, (id) => comps.has(id));
  function outcome(compId: string | null, source: OstfpLiveAudioInspection["source"],
    fallbackReason: OstfpLiveAudioInspection["fallbackReason"] = null): OstfpLiveAudioInspection {
    const comp = compId === null ? null : comps.get(compId);
    if (comp === undefined) invalid("Selected audio Comp does not exist.");
    const values = comp === null ? [] : comp.outputAudioRegionIds;
    if (!Array.isArray(values)) invalid("Expected materialized Audio Region IDs.");
    return Object.freeze({ groupId, compId, source, fallbackReason, regionIds: Object.freeze(values.map(requiredString)) });
  }

  if (mode === "fixed" || mode === "manual") {
    const choice = options.manualCompId;
    if (mode === "fixed" || choice === undefined) return outcome(saved, "saved");
    if (choice !== null && (typeof choice !== "string" || choice.length === 0)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid manual Comp ID.");
    }
    if (choice !== null && !comps.has(choice)) return outcome(saved, "fallback", "unknown-manual-comp");
    return outcome(choice, "manual");
  }
  if (mode === "cycle") {
    const index = options.launchIndex;
    if (index === undefined) return outcome(saved, "fallback", "missing-launch-index");
    if (!integerIn(index, 0, Number.MAX_SAFE_INTEGER)) throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid launch index.");
    return outcome(candidates[index % candidates.length]!.id, "cycle");
  }

  const positive = candidates.filter(({ weight }) => weight > 0);
  if (positive.length === 0) invalid("Weighted launches require positive total weight.");
  const draw = options.unitDraw;
  if (draw === undefined) return outcome(saved, "fallback", "missing-unit-draw");
  if (typeof draw !== "number" || !Number.isFinite(draw) || draw < 0 || draw >= 1) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Unit draw must be in [0, 1).");
  }
  if (mode === "random") return outcome(candidates[Math.min(candidates.length - 1, Math.floor(draw * candidates.length))]!.id, "random");
  const total = positive.reduce((sum, entry) => sum + entry.weight, 0);
  const scale = Number.isFinite(total) ? 1 : positive.reduce((max, entry) => Math.max(max, entry.weight), 0);
  const threshold = draw * (scale === 1 ? total : positive.reduce((sum, entry) => sum + entry.weight / scale, 0));
  let cumulative = 0;
  for (const entry of positive) {
    cumulative += entry.weight / scale;
    if (threshold < cumulative) return outcome(entry.id, "weighted");
  }
  return outcome(positive[positive.length - 1]!.id, "weighted");
}


const automationTargets = new Map([
  ["channel", { idKey: "channelId", parameters: ["gainDb", "pan", "mute"] }],
  ["send", { idKey: "sendId", parameters: ["gainDb", "enabled"] }],
  ["audioRegion", { idKey: "audioRegionId", parameters: ["gainDb", "mute"] }],
  ["deviceControl", { idKey: "deviceId", parameters: ["enabled", "bypass"] }],
  ["device", { idKey: "deviceId", parameters: [] }],
]);

function automationValue(value: unknown, domain: readonly [number, number] | null): value is number | boolean {
  return domain === null ? typeof value === "boolean"
    : typeof value === "number" && Number.isFinite(value) && value >= domain[0] && value <= domain[1];
}

function evaluateProductionAutomation(
  production: RecordValue, routing: ProductionRoutingIndex, playback: OstfpPlaybackInspection, sourceTick: number,
): readonly OstfpAutomationValue[] {
  if (!integerIn(sourceTick, 0, Number.MAX_SAFE_INTEGER)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe source Tick.");
  }
  const lanes = records(production.automation === undefined ? [] : production.automation);
  if (lanes.length === 0) return Object.freeze([]);

  const sends = new Map<string, RecordValue | null>();
  for (const channel of routing.channels.values()) {
    for (const send of records(channel.sends === undefined ? [] : channel.sends)) {
      const id = requiredString(send.id);
      sends.set(id, sends.has(id) ? null : send);
    }
  }
  const regions = new Map(records(production.audioRegions === undefined ? [] : production.audioRegions)
    .map((region) => [requiredString(region.id), region] as const));
  const managedRegions = new Set(playback.regions
    .filter(({ selection }) => selection !== "ordinary" && selection !== "muted").map(({ id }) => id));
  const owners = new Map<string, ReadonlyMap<string, RecordValue | null>>([
    ["channel", routing.channels], ["send", sends], ["audioRegion", regions],
    ["device", routing.devices], ["deviceControl", routing.devices],
  ]);
  const laneIds = new Set<string>();
  const usedTargets = new Set<string>();
  const results: OstfpAutomationValue[] = [];

  for (const lane of lanes) {
    const laneId = requiredString(lane.id);
    const target = record(lane.target);
    const kind = requiredString(target.kind);
    const rule = automationTargets.get(kind);
    if (rule === undefined) invalid("Unknown Production automation target kind.");
    const targetId = requiredString(target[rule.idKey]);
    const parameter = requiredString(kind === "device" ? target.parameterId : target.parameter);
    if (kind !== "device" && !rule.parameters.includes(parameter)) invalid("Unknown Production automation parameter.");
    const key = JSON.stringify([kind, targetId, parameter]);
    if (laneIds.has(laneId) || usedTargets.has(key)) invalid("Duplicate Production automation lane or target.");
    laneIds.add(laneId);
    usedTargets.add(key);
    const owner = owners.get(kind)?.get(targetId);
    if (owner == null) invalid("Missing or ambiguous Production automation owner.");
    if (kind === "audioRegion" && managedRegions.has(targetId)) invalid("Managed Audio Region cannot have Region automation.");

    const domain: readonly [number, number] | null = kind === "device" ? [0, 1] : parameter === "pan" ? [-1, 1]
      : parameter === "gainDb" ? [-120, 24] : null;
    const linear = lane.interpolation === "linear";
    if (lane.valueType !== (domain === null ? "boolean" : "number") ||
        (lane.interpolation !== "step" && (!linear || domain === null))) invalid("Invalid automation value type or interpolation.");
    const points = records(lane.points);
    if (points.length === 0) invalid("Automation lane is empty.");
    let last = -1;
    let left: { tick: number; value: number | boolean } | undefined;
    let right: { tick: number; value: number | boolean } | undefined;
    for (const point of points) {
      if (!integerIn(point.atTick, 0, Number.MAX_SAFE_INTEGER) || point.atTick <= last ||
          !automationValue(point.value, domain)) invalid("Invalid or unordered Production automation point.");
      last = point.atTick;
      if (point.atTick <= sourceTick) left = { tick: point.atTick, value: point.value };
      else if (right === undefined) right = { tick: point.atTick, value: point.value };
    }
    let value: number | boolean | null = null;
    let source: OstfpAutomationValue["source"] = "unresolved-baseline";
    const start = owner.startTick;
    const duration = owner.durationTicks;
    if (kind === "audioRegion" &&
        (!integerIn(start, 0, Number.MAX_SAFE_INTEGER) || !integerIn(duration, 1, Number.MAX_SAFE_INTEGER) ||
        duration > Number.MAX_SAFE_INTEGER - start)) invalid("Invalid automation Region lifetime.");
    if (kind === "audioRegion" && typeof start === "number" && typeof duration === "number" &&
        (sourceTick < start || sourceTick - start >= duration)) source = "outside-region";
    else if (left === undefined) {
      const initial = kind === "device" ? undefined : owner[parameter];
      if (initial !== undefined) {
        if (!automationValue(initial, domain)) invalid("Invalid static automation baseline.");
        value = initial;
        source = "static";
      }
    } else if (left.tick === sourceTick) {
      value = left.value;
      source = "point";
    } else if (linear && right !== undefined && typeof left.value === "number" && typeof right.value === "number") {
      value = left.value + (right.value - left.value) * ((sourceTick - left.tick) / (right.tick - left.tick));
      source = "linear";
    } else {
      value = left.value;
      source = "held";
    }
    results.push(Object.freeze({ laneId, targetKind: kind, targetId, parameter, source, value }));
  }
  return Object.freeze(results);
}


function playbackRoutingAt(
  index: ProductionRoutingIndex, declared: OstfpProductionRoutingInspection,
  devices: ReadonlyMap<string, RecordValue>, portable: readonly OstfpPortableDeviceInspection[],
  flag: (kind: string, id: string, field: string, owner: RecordValue) => boolean,
): OstfpPlaybackRoutingAt {
  const links = new Map<string, { deviceId: string; connection: RecordValue; index: number }>();
  for (const [deviceId, entries] of index.sidechains) {
    for (const entry of entries) links.set(requiredString(entry.connection.id), { deviceId, ...entry });
  }
  const portableById = new Map(portable.map((device) => [device.deviceId, device] as const));
  const portablePorts = new Map<string, OstfpSidechainInspection>();
  for (const device of portable) {
    for (const link of device.routing?.sidechains ?? []) portablePorts.set(link.id, link);
  }
  const issues = new Set(declared.issues.map((issue) => issue.path));
  const sendTaps = new Map([...index.channels].map(([id, channel]) => [
    id, new Map(records(channel.sends === undefined ? [] : channel.sends).map((send) => [send.id, send.preFader])),
  ]));
  const edges: OstfpPlaybackRouteAt[] = [];
  const incoming = new Map<string, string[]>();
  for (const edge of declared.edges) {
    const source = index.channels.get(edge.sourceChannelId)!;
    const muted = flag("channel", edge.sourceChannelId, "mute", source);
    let gate: OstfpPlaybackRouteAt["gate"];
    let tapPoint: "preFader" | "postFader" | null = null;
    if (edge.kind === "sidechain") {
      const link = links.get(edge.id!)!;
      const device = devices.get(link.deviceId)!;
      const tap = link.connection.tapPoint;
      const follows = link.connection.followMute;
      if ((tap !== "preFader" && tap !== "postFader") || typeof follows !== "boolean") invalid("Invalid sidechain tap or mute flag.");
      tapPoint = tap;
      if (issues.has("/sidechainConnections/" + link.index)) gate = "unresolved";
      else if (!edge.enabled || device.enabled !== true) gate = "disabled";
      else if (muted && follows) gate = "muted";
      else if (device.rendererSelection === "portable") {
        const inspected = portableById.get(link.deviceId);
        gate = inspected?.status === "mapped" && inspected.routing?.slotStatus === "mapped" &&
          portablePorts.get(edge.id!)?.status === "mapped"
          ? "passes" : "unresolved";
      } else gate = "unresolved";
    } else {
      const override = edge.kind === "send" ? flag("send", edge.id!, "enabled", { enabled: edge.enabled }) : true;
      if (edge.kind === "send") {
        const preFader = sendTaps.get(edge.sourceChannelId)?.get(edge.id);
        if (typeof preFader === "boolean") tapPoint = preFader ? "preFader" : "postFader";
      }
      gate = !override ? "disabled" : muted ? "muted" : "passes";
      if (gate === "passes") {
        const from = incoming.get(edge.targetChannelId) ?? [];
        from.push(edge.sourceChannelId);
        incoming.set(edge.targetChannelId, from);
      }
    }
    edges.push(Object.freeze({ ...edge, gate, tapPoint }));
  }
  let masterPathChannelIds: readonly string[] | null = null;
  if (declared.cycleStatus === "not-detected") {
    const masters: string[] = [];
    for (const [id, channel] of index.channels) {
      if (channel.kind === "master" && !flag("channel", id, "mute", channel)) masters.push(id);
    }
    const reachable = reachableChannels(masters, incoming);
    masterPathChannelIds = Object.freeze([...index.channels.keys()].filter((id) => reachable.has(id)));
  }
  let solo: OstfpSoloInspection | null = null;
  if (masterPathChannelIds !== null) {
    const sources: string[] = [];
    const soloBuses: string[] = [];
    let active = false;
    const soloed = new Set<string>();
    const safe = new Set<string>();
    for (const [id, channel] of index.channels) {
      if (channel.kind === "master") continue;
      if (flag("channel", id, "solo", channel)) {
        active = true;
        soloed.add(id);
        if (channel.kind === "bus") soloBuses.push(id);
      }
      if (channel.kind === "track" || channel.kind === "audioTrack") {
        sources.push(id);
        if (flag("channel", id, "soloSafe", channel)) safe.add(id);
      }
    }
    const audibleIncoming = new Map<string, string[]>();
    const passingOutgoing = new Map<string, string[]>();
    for (const edge of edges) {
      if (edge.kind === "sidechain" || edge.gate === "disabled") continue;
      const upstream = audibleIncoming.get(edge.targetChannelId) ?? [];
      upstream.push(edge.sourceChannelId);
      audibleIncoming.set(edge.targetChannelId, upstream);
      if (edge.gate === "passes") {
        const downstream = passingOutgoing.get(edge.sourceChannelId) ?? [];
        downstream.push(edge.targetChannelId);
        passingOutgoing.set(edge.sourceChannelId, downstream);
      }
    }
    const reachesSoloBus = reachableChannels(soloBuses, audibleIncoming);
    const selected = sources.filter((id) => !active || soloed.has(id) || safe.has(id) || reachesSoloBus.has(id));
    const masterPaths = new Set(masterPathChannelIds);
    const signalCandidates = reachableChannels(selected, passingOutgoing);
    solo = Object.freeze({
      active, selectedSourceChannelIds: Object.freeze(selected),
      sourceChannelIdsWithMasterPath: Object.freeze(selected.filter((id) => masterPaths.has(id))),
      eligibleSidechainIds: Object.freeze(edges.filter((edge) => edge.kind === "sidechain" &&
        edge.gate === "passes" && signalCandidates.has(edge.sourceChannelId)).map((edge) => edge.id!)),
    });
  }
  return Object.freeze({ edges: Object.freeze(edges), masterPathChannelIds, solo });
}

function reachableChannels(seeds: readonly string[], adjacency: ReadonlyMap<string, readonly string[]>): Set<string> {
  const seen = new Set<string>();
  const queue = [...seeds];
  while (queue.length) {
    const id = queue.pop()!;
    if (seen.has(id)) continue;
    seen.add(id);
    for (const next of adjacency.get(id) ?? []) queue.push(next);
  }
  return seen;
}


function resolvePlaybackAt(
  sourceTick: number, production: RecordValue, index: ProductionRoutingIndex, declared: OstfpProductionRoutingInspection, saved: OstfpPlaybackInspection,
  stored: OstfpStoredRenderersInspection, dsp: RecordValue | undefined, uses: readonly OstfpResourceUseInspection[],
  assets: ReadonlyMap<string, RecordValue>, isBound: (id: string) => boolean,
  visitRegions?: ReadonlySet<string>,
): OstfpPlaybackAtInspection {
  if (saved.selectionIssues.length) invalid("Resolve saved Audio Region selection conflicts before inspecting playback.");
  const automation = evaluateProductionAutomation(production, index, saved, sourceTick);
  const overrides = new Map<string, boolean>();
  for (const row of automation) {
    if (typeof row.value === "boolean") overrides.set(bindingKey(row.targetKind, row.targetId, row.parameter), row.value);
  }
  function flag(kind: string, id: string, field: string, owner: RecordValue): boolean {
    const value = overrides.get(bindingKey(kind, id, field)) ?? owner[field];
    if (typeof value !== "boolean") invalid("Invalid authored playback flag.");
    return value;
  }
  const devices = new Map<string, RecordValue>();
  const deviceStates: OstfpPlaybackAtInspection["deviceStates"][number][] = [];
  for (const [id, device] of index.devices) {
    const enabled = flag("deviceControl", id, "enabled", device);
    const bypass = flag("deviceControl", id, "bypass", device);
    devices.set(id, { ...device, enabled, bypass });
    deviceStates.push(Object.freeze({ deviceId: id, enabled, bypass }));
  }
  const selections = new Map(saved.regions.map((region) => [region.id, region.selection] as const));
  const regions: OstfpPlaybackAtRegion[] = [];
  for (const region of records(production.audioRegions === undefined ? [] : production.audioRegions)) {
    const id = requiredString(region.id);
    const start = region.startTick;
    const duration = region.durationTicks;
    if (!integerIn(start, 0, Number.MAX_SAFE_INTEGER) || !integerIn(duration, 1, Number.MAX_SAFE_INTEGER) ||
        duration > Number.MAX_SAFE_INTEGER - start) invalid("Invalid Audio Region lifetime.");
    if (sourceTick < start || sourceTick - start >= duration) continue;
    const selection = selections.get(id)!;
    const channelId = requiredString(region.channelId);
    const assetId = requiredString(region.sourceAssetId);
    const channel = index.channels.get(channelId);
    const channelMuted = channel === undefined ? null : flag("channel", channelId, "mute", channel);
    const managedOutput = selection === "selected-comp" || selection === "inactive-comp";
    const regionMuted = visitRegions !== undefined && managedOutput ? !visitRegions.has(id) : flag("audioRegion", id, "mute", region);
    const eligible = selection === "ordinary" || selection === "muted" ||
      (visitRegions === undefined ? selection === "selected-comp" : visitRegions.has(id));
    const status = eligible && !regionMuted ? audioRegionSourceStatus(region, channel, assets.get(assetId), isBound(assetId)) : "not-required";
    regions.push(Object.freeze({ id, channelId, assetId, selection, regionMuted, channelMuted, status }));
  }
  const nativeStateRequirements = stored.nativeStates.filter((state) => {
    const device = devices.get(state.deviceId)!;
    return device.enabled === true && (device.rendererSelection === "native" ||
      (device.rendererSelection === undefined && device.portableDspGraphId === undefined));
  }).map(({ deviceId, assetId, status }) => Object.freeze({ deviceId, assetId, status }));
  const portableDevices = Object.freeze(inspectPortableDevices({ ...index, devices }, dsp, uses));
  return Object.freeze({
    sourceTick, regions: Object.freeze(regions), deviceStates: Object.freeze(deviceStates), portableDevices,
    routing: playbackRoutingAt(index, declared, devices, portableDevices, flag),
    nativeStateRequirements: Object.freeze(nativeStateRequirements),
  });
}

function fitsAudioSourceFrames(region: RecordValue, asset: RecordValue): boolean {
  const start = region.sourceStartFrame;
  const count = region.sourceFrameCount;
  return integerIn(start, 0, Number.MAX_SAFE_INTEGER) && integerIn(count, 1, Number.MAX_SAFE_INTEGER) &&
    integerIn(asset.frameCount, 1, Number.MAX_SAFE_INTEGER) && count <= asset.frameCount - start;
}

function audioRegionSourceStatus(
  region: RecordValue, channel: RecordValue | undefined, asset: RecordValue | undefined, bound: boolean,
): OstfpPlaybackRegionInspection["status"] {
  if (channel?.kind !== "track" && channel?.kind !== "audioTrack") return "invalid-channel";
  if (asset === undefined) return "undeclared";
  if (asset.purpose !== "audioSource") return "wrong-kind";
  if (!fitsAudioSourceFrames(region, asset)) return "source-frame-range";
  return bound ? "bound" : "unbound";
}


/** Inspect a bounded Manifest 1.4.0 / Score 5.4.0 package without writing to disk. */
export async function inspectOstfp(source: Uint8Array, limits: OstfpLimits): Promise<OpenedOstfp> {
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  const members = await readZip(original, limits);
  return inspectOstfpMembers(original, members, "5.4.0");
}

/** Create a three-member OSTFP from a standalone Score, preserving its original bytes. */
export async function packageScore(source: Uint8Array, limits: OstfpLimits, projectId: string, title: string) {
  identifier(projectId);
  requiredString(title);
  if (/[\uD800-\uDFFF]/u.test(title)) invalid("Invalid Unicode in the Manifest title.");
  const bounds = { ...limits };
  if (title.length > bounds.maxExpandedBytes) throw new SdkError("SDK.RESOURCE_LIMIT", "Manifest exceeds expanded byte limit.");
  const score = inspectEditionCore(ByteSequence.capture(source, bounds.maxExpandedBytes));
  const encoder = new TextEncoder();
  const packageVersion = score.version === "6.0.0" ? "2.0.0" : "1.4.0";
  const manifest = {
    packageFormat: "OSTFP", packageVersion, projectId, title,
    score: { path: "score.ostf", format: score.format, version: score.version, sha256: (await score.original.identify()).sha256 },
    documents: [], assets: [], bindings: [],
  };
  const mime = ByteSequence.capture(encoder.encode("application/vnd.ostf-project+zip"), bounds.maxExpandedBytes);
  const descriptor = ByteSequence.capture(encoder.encode(JSON.stringify(manifest)), bounds.maxExpandedBytes);
  const output = writeStoredOstfp(manifest.score.path, mime, descriptor, score.original, [], bounds);
  return inspectOstfpMembers(output, await readZip(output, bounds), score.version);
}

/** Open a standalone Score or an OSTFP by its bytes and declared edition. */
export async function openProject(source: Uint8Array, limits: OstfpLimits) {
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  const prefix = original.copyRange(0, Math.min(2, original.byteLength), 2);
  if (prefix[0] !== 0x50 || prefix[1] !== 0x4b) return inspectEditionCore(original);
  return inspectOstfpMembers(original, await readZip(original, limits), manifest => {
    if (manifest.packageVersion === "1.4.0") return "5.4.0";
    if (manifest.packageVersion === "2.0.0") return "6.0.0";
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTFP Manifest 1.4.0 or 2.0.0.", "/packageVersion");
  }, { generalEditionReader: true });
}

/** Identify native generation, reproducibility and exchange history excluded from a fixed musical snapshot. */
export function isFixedTransferHistory(document: { role?: unknown; family?: unknown }) {
  return document.role === "generation" || document.role === "reproducibility" ||
    document.family === "OSTF-Generation-Exchange" || document.family === "OSTF-Efficient-Exchange";
}

/** Check the supported musical owners and their complete local resource closure. */
export function closedMusicalSnapshotDocuments(project: OstfpInspection) {
  const manifest = record(parseJson(project.readMember("manifest.json").copyBytes()));
  const documents = records(manifest.documents);
  if (documents.some(doc => !["productionSession", "expression", "dsp"].includes(doc.role as string))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected only supported musical owners in the snapshot.");
  }
  const boundAssets = new Set(records(manifest.bindings).map(binding => binding.assetId));
  if (project.unresolvedExternalAssetIds.length || project.unboundResources.length ||
      project.resourceUses.some(use => use.status !== "bound") ||
      records(manifest.assets).some(asset => !boundAssets.has(asset.id))) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Snapshot contains unresolved resources or unowned assets.");
  }
  return documents;
}

/** Extract one explicitly retained Interchange original without transforming its bytes. */
export async function extractOstfpInterchangeOriginal(source: Uint8Array, limits: OstfpLimits, sourceId: string) {
  const project = await inspectOstfp(source, limits);
  const score = record(parseJson(project.score.original.copyBytes()));
  inspectInterchange(score);
  const interchange = score.interchange === undefined ? undefined : record(score.interchange);
  const entry = interchange === undefined ? undefined : records(interchange.sources).find(row => row.id === sourceId);
  if (entry === undefined || entry.originalPreserved !== true) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Selected Interchange source has no retained original.");
  }
  const resourceId = requiredString(entry.resourceId);
  const output = project.resolveResource(project.scorePath, "coreResource", resourceId);
  const identity = await output.identify();
  if (identity.sha256 !== entry.sha256) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Retained Interchange original disagrees with the declared hash.");
  }
  return Object.freeze({ sourceId, resourceId, mediaType: requiredString(entry.mediaType), output, identity });
}

/** Report Manifest asset and binding structure without resolving the declarations. */
export async function validateOstfpManifestAssetStructure(source: Uint8Array, limits: OstfpLimits) {
  const { original, manifest, value } = await readBaselineManifest(source, limits);
  return Object.freeze({ scope: "ostfp-manifest-asset-structure" as const, original, manifest,
    diagnostics: inspectManifestAssetStructure(value) });
}

/** Report bounded Manifest 1.4.0 structure before member or resource resolution. */
export async function validateOstfpManifestStructure(source: Uint8Array, limits: OstfpLimits) {
  const { original, manifest, value } = await readBaselineManifest(source, limits);
  return Object.freeze({ scope: "ostfp-manifest-structure" as const, original, manifest,
    diagnostics: inspectManifestStructure(value) });
}

async function readBaselineManifest(source: Uint8Array, limits: OstfpLimits) {
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  const members = await readZip(original, limits);
  return { original, ...baselineManifestMember(members) };
}

function baselineManifestMember(members: ReadonlyMap<string, ByteSequence>) {
  const manifestBytes = members.get("manifest.json");
  if (manifestBytes === undefined) invalid("Missing manifest.json.");
  const manifest = record(parseJson(manifestBytes.copyBytes()));
  if (manifest.packageFormat !== "OSTFP" || manifest.packageVersion !== "1.4.0") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTFP Manifest 1.4.0.");
  }
  return { manifest: manifestBytes, value: manifest };
}

/** Report resource structure findings at the actual Manifest Score member path. */
export async function validateOstfpCoreResourceStructure(source: Uint8Array, limits: OstfpLimits) {
  const project = await inspectOstfp(source, limits);
  const { diagnostics } = inspectCoreResourceStructure(project.score);
  return Object.freeze({ scope: "ostfp-core-resource-structure" as const, project,
    diagnostics: Object.freeze(diagnostics.map(diagnostic => Object.freeze({ ...diagnostic, memberPath: project.scorePath }))) });
}

/** Report baseline Score and supported companion resource structure findings. */
export async function validateOstfpResourceStructure(source: Uint8Array, limits: OstfpLimits) {
  const project = await inspectOstfp(source, limits);
  const manifest = record(parseJson(project.readMember("manifest.json").copyBytes()));
  return Object.freeze({ scope: "ostfp-resource-structure" as const, project,
    diagnostics: inspectOstfpResourceStructure(project, manifest) });
}

function inspectOstfpResourceStructure(project: OstfpInspection, manifest: RecordValue) {
  const diagnostics = inspectCoreResourceStructure(project.score).diagnostics
    .map(diagnostic => Object.freeze({ ...diagnostic, memberPath: project.scorePath }));
  for (const descriptor of records(manifest.documents)) {
    const { role } = descriptor;
    if (role !== "dsp" && role !== "expression" && role !== "reproducibility" && role !== "generation" &&
        role !== "productionSession") continue;
    const memberPath = requiredString(descriptor.path);
    const document = record(parseJson(project.readMember(memberPath).copyBytes()));
    const findings = role === "productionSession"
      ? inspectProductionAssetRows(records(document.assets ?? []))
      : inspectResourceRows(records(document.resources), role);
    for (const diagnostic of findings) {
      diagnostics.push(Object.freeze({ ...diagnostic, memberPath }));
    }
  }
  return Object.freeze(diagnostics);
}

/** Run bounded baseline package checks, retaining captured bytes when a stage fails. */
export async function validateOstfp(source: Uint8Array, limits: OstfpLimits) {
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  let stage: "zip" | "manifest" | "members" | "resources" | "reproducibility-graph" | "take-groups" | "special-tracks" | "core-vocal-references" | "interchange" | "generation-context" = "zip";
  let manifest: ByteSequence | null = null;
  let project: OstfpInspection | null = null;
  try {
    const members = await readZip(original, limits);
    stage = "manifest";
    manifest = members.get("manifest.json") ?? null;
    const { value } = baselineManifestMember(members);
    const diagnostics = inspectManifestStructure(value);
    if (diagnostics.length) {
      return Object.freeze({ stage, original, manifest, project, diagnostics, error: null });
    }
    stage = "members";
    project = await inspectOstfpMembers(original, members, "5.4.0", { deferReproducibilityGraph: true });
    stage = "resources";
    const resources = inspectOstfpResourceStructure(project, value);
    if (resources.length) {
      return Object.freeze({ stage, original, manifest, project, diagnostics: resources, error: null });
    }
    for (const descriptor of records(value.documents)) {
      if (descriptor.role !== "reproducibility") continue;
      stage = "reproducibility-graph";
      const memberPath = requiredString(descriptor.path);
      const { validateReproducibilityGraph } = await import("./implementation-profile.js");
      try {
        const graph = validateReproducibilityGraph(project.readMember(memberPath).copyBytes(), limits.maxExpandedBytes, 32);
        if (graph.findings.length) {
          const diagnostics = graph.findings.map(({ pointer, code }) => Object.freeze({ memberPath, pointer, keyword: code }));
          if (graph.truncated) diagnostics.push(Object.freeze({ memberPath, pointer: "", keyword: "SDK.RESOURCE_LIMIT" }));
          const { code, message } = graph.findings[0]!;
          return Object.freeze({ stage, original, manifest, project, diagnostics: Object.freeze(diagnostics),
            error: Object.freeze({ code, message }) });
        }
      } catch (error) {
        if (!(error instanceof SdkError) || error.diagnostic.code === "SDK.INVALID_ARGUMENT") throw error;
        const diagnostics = Object.freeze([Object.freeze({ memberPath, pointer: error.pointer ?? "", keyword: error.diagnostic.code })]);
        return Object.freeze({ stage, original, manifest, project, diagnostics, error: error.diagnostic });
      }
    }
    stage = "take-groups";
    const memberPath = project.scorePath;
    const groups = inspectCoreTakeGroups(project.score, 100000).diagnostics
      .map(({ pointer, code }) => Object.freeze({ pointer, keyword: code, memberPath }));
    if (groups.length) {
      return Object.freeze({ stage, original, manifest, project, diagnostics: Object.freeze(groups), error: null });
    }
    const score = record(parseJson(project.score.original.copyBytes()));
    stage = "special-tracks";
    inspectCoreSpecialTrackReferences(score);
    if (score.specialTracks === undefined) {
      stage = "core-vocal-references";
      inspectCoreVocalReferences(score);
    }
    stage = "interchange";
    const lengthOfResource = (id: string) => {
      try {
        return project?.resolveResource(memberPath, "coreResource", id).byteLength;
      } catch (error) {
        if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.UNRESOLVED_RESOURCE") throw error;
        return undefined;
      }
    };
    for (const id of [...inspectInterchange(score, lengthOfResource)].sort()) {
      try {
        project.resolveResource(memberPath, "coreResource", id);
      } catch (error) {
        if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.UNRESOLVED_RESOURCE") throw error;
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Missing Interchange coreResource binding for ${id} in ${memberPath}.`);
      }
    }
    if (score.interchange !== undefined) {
      const descriptor = records(value.documents).find(row => row.role === "productionSession");
      const production = descriptor === undefined ? undefined
        : record(parseJson(project.readMember(requiredString(descriptor.path)).copyBytes()));
      inspectInterchangeTargets(score, production, true);
    }
    if (records(value.documents).some(row => row.role === "generation")) {
      stage = "generation-context";
      const { inspectBaselineActiveGenerationContext } = await import("./generation_exchange.js");
      const context = await inspectBaselineActiveGenerationContext(project, limits);
      if (context.status === "invalid") {
        const diagnostics = context.diagnostics.map(({ documentPath, pointer, code }) =>
          Object.freeze({ memberPath: documentPath, pointer, keyword: code }));
        return Object.freeze({ stage, original, manifest, project, diagnostics: Object.freeze(diagnostics), error: null });
      }
    }
    const unboundEvidence = project.unboundResources.filter(row => row.resourceKind === "reproducibilityResource");
    return Object.freeze({ stage, original, manifest, project, diagnostics: Object.freeze([]), error: null,
      evidenceAvailability: Object.freeze({
        unbound: Object.freeze(unboundEvidence.slice(0, 32)), truncated: unboundEvidence.length > 32,
      }) });
  } catch (error) {
    if (!(error instanceof SdkError) || error.diagnostic.code === "SDK.INVALID_ARGUMENT") throw error;
    return Object.freeze({ stage, original, manifest, project, diagnostics: Object.freeze([]), error: error.diagnostic });
  }
}

/** Open a draft-1 package and retain the exact outer and history member bytes. */
export async function inspectNativeOstfpDraft(source: Uint8Array, limits: OstfpLimits) {
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  return inspectOstfpMembers(original, await readZip(original, limits), "6.0.0-draft.1");
}

/** Open the M5 candidate package within the scoped companion contract. */
export async function inspectNativeOstfpCandidate(source: Uint8Array, limits: OstfpLimits) {
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  return inspectOstfpMembers(original, await readZip(original, limits), "6.0.0");
}

/** Open an edition package for read-only inspection, including all supported companion forms. */
export async function inspectEditionOstfp(
  source: Uint8Array, limits: OstfpLimits, externalAssets?: ReadonlyMap<string, Uint8Array>,
) {
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  return inspectEditionOstfpForValidation(original, limits, undefined, externalAssets);
}

/** Internal reader that supplies Score and companion locations to the bounded validator. */
export async function inspectEditionOstfpForValidation(
  original: ByteSequence, limits: OstfpLimits,
  reportMember?: (path: string | null, reproducibility?: ByteSequence) => void,
  externalAssets?: ReadonlyMap<string, Uint8Array>,
  externalFindings?: ExternalAssetError[],
  reportVersions?: (packageVersion: string, scoreVersion: string) => void,
  reportScore?: (path: string, score: CoreInspection<"6.0.0">, sha256: string) => void,
) {
  const suppliedExternal = captureExternalOstfpAssets(externalAssets, limits);
  return inspectOstfpMembers(original, await readZip(original, limits), "6.0.0",
    { generalEditionReader: true, ...(reportMember === undefined ? {} : { reportMember }), suppliedExternal,
      ...(externalFindings === undefined ? {} : { externalFindings }),
      ...(reportVersions === undefined ? {} : { reportVersions }), ...(reportScore === undefined ? {} : { reportScore }) });
}

export function captureExternalOstfpAssets(externalAssets: ReadonlyMap<string, Uint8Array> | undefined,
                                          limits: OstfpLimits): Map<string, ByteSequence> {
  const suppliedExternal = new Map<string, ByteSequence>();
  let remaining = limits.maxExpandedBytes;
  for (const [id, data] of externalAssets ?? []) {
    if (suppliedExternal.size >= limits.maxMembers || data.byteLength > remaining) {
      throw new ExternalAssetError("SDK.RESOURCE_LIMIT", "Supplied external assets exceed caller limits.", id, "/externalAssets");
    }
    const captured = ByteSequence.capture(data, remaining);
    remaining -= captured.byteLength;
    suppliedExternal.set(id, captured);
  }
  return suppliedExternal;
}

/** Internal opt-in reader for the freeze draft. Other readers keep their published shape checks. */
export async function openDraftTrackFreezeArchive(
  source: Uint8Array, limits: OstfpLimits, suppliedExternal?: ReadonlyMap<string, ByteSequence>,
) {
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  return inspectOstfpMembers(original, await readZip(original, limits), "6.0.0", {
    draftTrackFreezes: true, ...(suppliedExternal === undefined ? {} : { suppliedExternal }),
  });
}

export interface DraftAudioModelDiagnostic extends Diagnostic {
  readonly documentPath: string;
  readonly pointer: string;
}

export interface DraftAudioModelDeferredRender {
  readonly renderId: string;
  readonly documentPath: string;
  readonly pointer: string;
  readonly blockedBy: DraftAudioModelDiagnostic;
}

class DraftAudioModelError extends SdkError {
  constructor(code: DiagnosticCode, message: string, readonly documentPath: string, readonly pointer: string) {
    super(code, message);
  }
}
class BlockedAudioModelDependency extends Error {
  constructor(readonly failure: DraftAudioModelError) {
    super(failure.message);
  }
}

interface DraftAudioModelAudit {
  diagnostic(error: DraftAudioModelError): void;
  defer(renderId: string, documentPath: string, pointer: string, failure: DraftAudioModelError): void;
}

function audioModelDiagnostic(error: DraftAudioModelError): DraftAudioModelDiagnostic {
  return Object.freeze({ ...error.diagnostic, documentPath: error.documentPath, pointer: error.pointer });
}

/** Report Audio Model findings from the native package reader. */
export function validateDraftAudioModel(source: Uint8Array, limits: OstfpLimits) {
  return validateAudioModel(source, limits, "6.0.0-draft.1", "draft-audio-model");
}

/** Report Audio Model findings in a candidate OSTFP package. */
export function validateCandidateAudioModel(source: Uint8Array, limits: OstfpLimits) {
  return validateAudioModel(source, limits, "6.0.0", "candidate-audio-model");
}

/** Inspect the supported Audio Model semantics of a baseline OSTFP project. */
export function validateOstfpAudioModel(source: Uint8Array, limits: OstfpLimits) {
  return validateAudioModel(source, limits, "5.4.0", "ostfp-5.4-audio-model");
}

async function validateAudioModel<Scope extends string>(source: Uint8Array, limits: OstfpLimits, version: CoreReadVersion, scope: Scope) {
  const diagnostics: DraftAudioModelDiagnostic[] = [];
  const deferredRenders: DraftAudioModelDeferredRender[] = [];
  const report: DraftAudioModelAudit = {
    diagnostic: error => diagnostics.push(audioModelDiagnostic(error)),
    defer: (renderId, documentPath, pointer, failure) => deferredRenders.push(Object.freeze({
      renderId, documentPath, pointer, blockedBy: audioModelDiagnostic(failure),
    })),
  };
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  try {
    await inspectOstfpMembers(original, await readZip(original, limits), version, { reportAudioAudit: report });
  } catch (error) {
    if (!(error instanceof DraftAudioModelError)) throw error;
    report.diagnostic(error);
  }
  return Object.freeze({ scope, diagnostics: Object.freeze(diagnostics), deferredRenders: Object.freeze(deferredRenders) });
}

/** Author and attach an active draft evidence document without binding its own ZIP identity. */
export async function attachDraftPackageEvidence(source: Uint8Array, limits: OstfpLimits, role: PackageEvidenceRole,
  id: string, path: string, maxDocumentBytes: number) {
  if (typeof path !== "string" || !path) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected package evidence path.");
  const project = await inspectNativeOstfpDraft(source, limits);
  if (project.memberPaths.some(member => zipPathKey(member) === zipPathKey(path))) invalid("Evidence path collides with an existing member.");
  const manifestBytes = project.readMember("manifest.json").copyBytes();
  const manifest = record(parseJson(manifestBytes, "round-trip"));
  if (records(manifest.documents).some(document => document.id === id || document.role === role)) invalid("Package already declares the evidence ID or role.");
  const document = ByteSequence.capture(new TextEncoder().encode(JSON.stringify(buildPackageEvidence(manifest, role, id))), maxDocumentBytes);
  const descriptor = { id, path, role, family: packageEvidenceFamily, version: packageEvidenceVersion,
    required: false, sha256: (await document.identify()).sha256 };
  const updatedManifest = appendValidatedRootArrayMember(manifestBytes, "documents", descriptor, limits.maxExpandedBytes);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing: [string, ByteSequence][] = project.memberPaths.filter(member => !reserved.has(member)).map(member => [member, project.readMember(member)]);
  trailing.push([path, document]);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), updatedManifest, project.score.original, trailing, limits);
  return (await inspectNativeOstfpDraft(output.copyBytes(), limits)).original;
}

/** Edit the Manifest title and explicitly reissue every embedded evidence binding. */
export async function replaceDraftPackageTitleAndReissueEvidence(
  source: Uint8Array, limits: OstfpLimits, title: string,
  newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number,
) {
  return editDraftMetadataAndReissueEvidence(source, limits, { target: "manifest-title", value: title }, newIds, maxDocumentBytes);
}

export async function replaceDraftScoreTitleAndReissueEvidence(
  source: Uint8Array, limits: OstfpLimits, title: string,
  newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number,
  options: DraftScoreMetadataEditOptions = {},
) {
  return editDraftMetadataAndReissueEvidence(source, limits, { target: "score-title", value: title }, newIds, maxDocumentBytes, options);
}

/** Edit the candidate Manifest title and explicitly reissue its embedded evidence. */
export async function replaceCandidatePackageTitleAndReissueEvidence(
  source: Uint8Array, limits: OstfpLimits, title: string,
  newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number,
) {
  return editDraftMetadataAndReissueEvidence(source, limits, { target: "manifest-title", value: title },
    newIds, maxDocumentBytes, {}, true);
}

/** Append a candidate checkpoint and explicitly reissue the affected evidence. */
export async function appendCandidateHistorySnapshotAndReissueEvidence(
  source: Uint8Array, limits: OstfpLimits, historyId: string, path: string,
  newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number,
) {
  const result = await editDraftMetadataAndReissueEvidence(source, limits,
    { target: "checkpoint", value: historyId, path }, newIds, maxDocumentBytes, {}, true);
  return Object.freeze({ ...result, historyId });
}

/** Edit the Score title in a candidate OSTFP within the scoped metadata rewrite contract. */
export async function replaceCandidateScoreTitle(source: Uint8Array, limits: OstfpLimits, title: string) {
  return editDraftMetadataAndReissueEvidence(source, limits, { target: "score-title", value: title }, {},
    limits.maxExpandedBytes, {}, true);
}

/** Set a candidate Score subtitle, or remove it by supplying null. */
export async function setCandidateScoreSubtitle(source: Uint8Array, limits: OstfpLimits, subtitle: string | null) {
  return editDraftMetadataAndReissueEvidence(source, limits, { target: "score-subtitle", value: subtitle }, {},
    limits.maxExpandedBytes, {}, true);
}

/** Set a draft Score subtitle, or remove it by supplying null. */
export async function setDraftScoreSubtitleAndReissueEvidence(
  source: Uint8Array, limits: OstfpLimits, subtitle: string | null,
  newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number,
  options: DraftScoreMetadataEditOptions = {},
) {
  return editDraftMetadataAndReissueEvidence(source, limits, { target: "score-subtitle", value: subtitle }, newIds, maxDocumentBytes, options);
}

export interface DraftScoreMetadataEditOptions {
  readonly reissueAudioRenders?: boolean;
}

type DraftMetadataEdit = { target: "manifest-title" | "score-title"; value: string } |
  { target: "score-subtitle"; value: string | null } | { target: "checkpoint"; value: string; path: string };

export function rewriteDraftScoreMetadata(bytes: Uint8Array, field: "title" | "subtitle", value: string | null, limit: number): ByteSequence {
  const song = record(record(parseJson(bytes)).song);
  if ((song[field] ?? null) === value) throw new SdkError("SDK.INVALID_ARGUMENT", "Draft metadata must change to reissue evidence.");
  if (value === null) return removeValidatedNestedString(bytes, "song", "subtitle", limit);
  if (field === "subtitle" && song.subtitle === undefined) {
    return insertValidatedNestedString(bytes, "song", "title", "subtitle", value, limit);
  }
  return replaceValidatedNestedString(bytes, "song", field, value, limit);
}

export const renderScoreEditNamespace = "org.ostf.render-score-edit";

export function rewriteDraftScoreEditProduction(source: Uint8Array, scoreSha: string, field: "title" | "subtitle",
  history: { id: string; path: string; sha256: string }, limit: number): ByteSequence {
  const production = record(parseJson(source));
  const model = record(production.audioModel);
  const renders = records(model.renders);
  const readyPlans = new Set(records(model.editPlans ?? []).filter(plan => plan.state === "ready").map(plan => plan.id));
  if (!renders.length || production.productionSha256 !== undefined || companionNeedsScoreReview("productionSession", production, false, true) ||
      renders.some(render => !readyPlans.has(render.editPlanId) || (render.extensions !== undefined &&
        Object.keys(record(render.extensions)).some(key => key !== "org.ostf.render-migration" && key !== renderScoreEditNamespace)))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Draft Score edit requires separate review of stored Audio Model renders in ${history.path}.`);
  }
  const pinned = replaceValidatedNestedString(source, "score", "sha256", scoreSha, limit);
  const occupied = new Set(renders.map(render => render.id));
  let next = 0;
  return rewriteValidatedObjectArray(pinned.copyBytes(), "audioModel", "renders", renders.map(render => {
    let newId: string;
    do newId = `score-edit-render-${history.sha256}-${++next}`; while (occupied.has(newId));
    const extensions = { [renderScoreEditNamespace]: { version: "1.0.0", data: {
      sourceHistoryId: history.id, productionPath: history.path, renderId: render.id, scoreSha256: render.scoreSha256, field,
    } } };
    return { strings: { id: newId, scoreSha256: scoreSha, determinism: "stored-output-only" }, appendAfter: "id",
      added: render.extensions === undefined ? { extensions } : {},
      objects: render.extensions === undefined ? {} : { extensions } };
  }), limit);
}

async function editDraftMetadataAndReissueEvidence(
  source: Uint8Array, limits: OstfpLimits, edit: DraftMetadataEdit,
  newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {},
  candidate = false,
) {
  if (edit.target === "score-subtitle") {
    if (edit.value !== null && typeof edit.value !== "string") throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a subtitle string or null.");
  } else requiredString(edit.value);
  if (edit.value !== null && /[\uD800-\uDFFF]/u.test(edit.value)) throw new SdkError("SDK.INVALID_ARGUMENT", "Draft metadata must use Unicode scalar values.");
  const ids = new Map(Object.entries(newIds));
  const inspect = candidate ? inspectNativeOstfpCandidate : inspectNativeOstfpDraft;
  const project = await inspect(source, limits);
  const originalManifest = project.readMember("manifest.json");
  // Scoped edits preserve untouched tokens. The package reader has already
  // checked round-trip precision when an embedded evidence subject needs it.
  const manifest = record(parseJson(originalManifest.copyBytes()));
  const scoreEdit = edit.target === "score-title" || edit.target === "score-subtitle";
  const scoreBytes = scoreEdit ? project.score.original.copyBytes() : undefined;
  const previousSubtitle = edit.target === "score-subtitle" ? record(record(parseJson(scoreBytes!)).song).subtitle ?? null : null;
  const previous = edit.target === "manifest-title" ? manifest.title : edit.target === "score-title" ? project.score.title : previousSubtitle;
  if (edit.target !== "checkpoint" && previous === edit.value) {
    if (!candidate || edit.target === "manifest-title") {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Draft metadata must change to reissue evidence.");
    }
    if (edit.value === null) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Core subtitle edit requires an existing subtitle.");
    const unchanged: readonly never[] = Object.freeze([]);
    return Object.freeze({ original: project.original, output: project.original,
      reissued: unchanged, rebound: unchanged, renderHistoryId: null });
  }
  const documents = records(manifest.documents);
  if (candidate && scoreEdit && documents.some(doc => doc.family === candidatePackageEvidenceFamily || doc.role === "distributedSession")) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Candidate Score metadata edit requires separate review of embedded evidence or prepared sessions.");
  }
  const evidenceFamily = candidate ? candidatePackageEvidenceFamily : packageEvidenceFamily;
  const evidence = documents.filter(doc => doc.family === evidenceFamily);
  if (ids.size !== evidence.length || evidence.some(doc => !ids.has(requiredString(doc.role)))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Supply a new ID for each embedded evidence role.");
  }
  const occupied = new Set(documents.map(doc => requiredString(doc.id)));
  for (const id of ids.values()) {
    if (typeof id !== "string" || !id || occupied.has(id)) throw new SdkError("SDK.INVALID_ARGUMENT", "Evidence IDs must be new and unique.");
    occupied.add(id);
  }
  const limit = limits.maxExpandedBytes;
  let score = project.score.original;
  let updated = originalManifest;
  const replacements = new Map<string, ByteSequence>();
  const rebound = [];
  let renderHistory: { id: string; path: string } | undefined;
  if (edit.target === "checkpoint") {
    const entry = { id: edit.value, path: edit.path, kind: "project", formatVersion: "2.0.0", ...await project.original.identify() };
    updated = manifest.history === undefined
      ? insertValidatedNestedString(updated.copyBytes(), null, "packageVersion", "history", [entry], limit)
      : appendValidatedRootArrayMember(updated.copyBytes(), "history", entry, limit);
    manifest.history = [...records(manifest.history ?? []), entry];
  } else if (edit.target !== "manifest-title") {
    const field = edit.target === "score-title" ? "title" : "subtitle";
    if (candidate) requireCandidateMetadataExtensionReview(scoreBytes!);
    score = rewriteDraftScoreMetadata(scoreBytes!, field, edit.value, limit);
    const { sha256 } = await score.identify();
    updated = replaceValidatedNestedString(updated.copyBytes(), "score", "sha256", sha256, limit);
    record(manifest.score).sha256 = sha256;
    const companions = documents.map((doc, index) => ({ doc, index })).filter(({ doc }) =>
      doc.family !== packageEvidenceFamily && doc.role !== "supplement");
    companions.sort((a, b) => Number(b.doc.role === "productionSession") - Number(a.doc.role === "productionSession"));
    let productionDigest: string | undefined;
    for (const { doc, index } of companions) {
      const role = requiredString(doc.role), path = requiredString(doc.path);
      const before = project.readMember(path);
      const value = record(parseJson(before.copyBytes()));
      const model = role === "productionSession" && value.audioModel !== undefined ? record(value.audioModel) : undefined;
      if (companionNeedsScoreReview(role, value, false, true)) throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Draft Score edit requires separate review for ${path}.`);
      const renders = records(model?.renders ?? []);
      let after: ByteSequence;
      if (renders.length) {
        if (options.reissueAudioRenders !== true) {
          throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Draft Score edit requires separate review of stored Audio Model renders in ${path}.`);
        }
        const entries = records(manifest.history ?? []);
        const historyIds = new Set(entries.map(entry => entry.id));
        const memberKeys = new Set(project.memberPaths.map(zipPathKey));
        let suffix = 0;
        let id = "score-edit", historyPath = "history/score-edit.ostfp";
        while (historyIds.has(id) || memberKeys.has(zipPathKey(historyPath))) {
          id = `score-edit-${++suffix}`;
          historyPath = `history/${id}.ostfp`;
        }
        const originalIdentity = await project.original.identify();
        after = rewriteDraftScoreEditProduction(before.copyBytes(), sha256, field, { id, path, sha256: originalIdentity.sha256 }, limit);
        renderHistory = { id, path: historyPath };
        const entry = { id, path: historyPath, kind: "project", formatVersion: "2.0.0-draft.1", ...originalIdentity };
        updated = manifest.history === undefined
          ? insertValidatedNestedString(updated.copyBytes(), null, "packageVersion", "history", [entry], limit)
          : appendValidatedRootArrayMember(updated.copyBytes(), "history", entry, limit);
        manifest.history = [...entries, entry];
      } else after = replaceValidatedNestedString(before.copyBytes(), "score", "sha256", sha256, limit);
      if (value.productionSha256 !== undefined) {
        if (!productionDigest) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing updated Production binding.");
        after = replaceValidatedNestedString(after.copyBytes(), null, "productionSha256", productionDigest, limit);
      }
      const identity = await after.identify();
      if (role === "productionSession") productionDigest = identity.sha256;
      doc.sha256 = identity.sha256;
      updated = replaceValidatedNestedString(updated.copyBytes(), "documents", "sha256", identity.sha256, limit, index);
      replacements.set(path, after);
      rebound.push(path);
    }
  } else {
    manifest.title = edit.value;
    updated = replaceValidatedNestedString(updated.copyBytes(), null, "title", edit.value, limit);
  }
  const reissued = [];
  for (const [index, doc] of documents.entries()) {
    if (doc.family !== evidenceFamily) continue;
    const role = doc.role as PackageEvidenceRole;
    const id = ids.get(role)!;
    const path = requiredString(doc.path);
    const content = buildPackageEvidence(manifest, role, id);
    const member = ByteSequence.capture(new TextEncoder().encode(JSON.stringify(content)), maxDocumentBytes);
    const identity = await member.identify();
    updated = replaceValidatedNestedString(updated.copyBytes(), "documents", "id", id, limit, index);
    updated = replaceValidatedNestedString(updated.copyBytes(), "documents", "sha256", identity.sha256, limit, index);
    replacements.set(path, member);
    reissued.push(Object.freeze({ role, path, oldId: requiredString(doc.id), id, identity, original: project.readMember(path) }));
  }
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(path => !reserved.has(path)).map(path =>
    [path, replacements.get(path) ?? project.readMember(path)] as const);
  if (renderHistory) trailing.push([renderHistory.path, project.original]);
  if (edit.target === "checkpoint") trailing.push([edit.path, project.original]);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), updated, score, trailing, limits);
  const inspection = await inspect(output.copyBytes(), limits);
  return Object.freeze({ original: project.original, output: inspection.original, reissued: Object.freeze(reissued),
    rebound: Object.freeze(rebound), renderHistoryId: renderHistory?.id ?? null });
}

function checkEditionCompanion(role: string, doc: RecordValue, scoreHash: string): void {
  if (role === "distributedSession") {
    const common = "profile recordType sessionId documentId revisionId performancePlanId scoreSha256";
    requiredString(doc.sessionId);
    if (doc.recordType === "snapshot") {
      closed(doc, role, common + " sessionStatus stateRevision authorityParticipantId participants", "position committedPhrases commitmentWindow");
      const participants = records(doc.participants).map(row => requiredString(row.participantId));
      if (new Set(participants).size !== participants.length || !participants.includes(requiredString(doc.authorityParticipantId))) {
        invalid("Session authority must identify one participant.");
      }
    } else {
      closed(doc, role, common + " eventId baseStateRevision issuerParticipantId kind effectivePerformanceTick payload", "resultStateRevision");
      requiredString(doc.eventId);
      requiredString(doc.issuerParticipantId);
      record(doc.payload);
    }
    return;
  }
  const common = "profile profileVersion id score resources";
  identifier(doc.id);
  if (role === "reproducibility") {
    closed(doc, role, common, "productionSha256 environments processes claims observations extensions");
    return;
  }
  closed(doc, role, common + " activeContextId contexts", "productionSha256 engines requests candidates adoptions extensions");
  const activeId = identifier(doc.activeContextId);
  const contexts = records(doc.contexts);
  const ids = contexts.map(row => identifier(row.id));
  const index = ids.indexOf(activeId);
  const pinError = "Invalid active Generation context or pin.";
  if (new Set(ids).size !== ids.length) invalid(pinError, "/contexts");
  if (index < 0) invalid(pinError, "/activeContextId");
  const context = contexts[index]!;
  const pointer = `/contexts/${index}`;
  if (context.scoreSha256 !== scoreHash) invalid(pinError, `${pointer}/scoreSha256`);
  if (doc.productionSha256 !== undefined && context.productionSha256 !== doc.productionSha256) {
    invalid(pinError, `${pointer}/productionSha256`);
  }
  const resourceId = identifier(context.projectResourceId);
  const resource = records(doc.resources).find(row => row.id === resourceId);
  if (resource?.kind !== "snapshot-project" || resource.mediaType !== "application/vnd.ostf-project+zip") {
    invalid("Active Generation context requires a snapshot project resource.", `${pointer}/projectResourceId`);
  }
}

type OstfpWithExternalAssets<Version extends CoreReadVersion> =
  OpenedOstfp<Version> & Required<Pick<OstfpInspection<Version>, "resolveExternalAsset">>;

async function inspectOstfpMembers<Version extends CoreReadVersion>(
  original: ByteSequence, members: Map<string, ByteSequence>, expectedVersion: Version | ((manifest: RecordValue) => Version),
  { reportAudioAudit, deferReproducibilityGraph = false, generalEditionReader = false, draftTrackFreezes = false,
    reportMember, suppliedExternal, externalFindings, reportVersions, reportScore }:
    { reportAudioAudit?: DraftAudioModelAudit; deferReproducibilityGraph?: boolean; generalEditionReader?: boolean;
      draftTrackFreezes?: boolean; reportMember?: (path: string | null, reproducibility?: ByteSequence) => void;
      suppliedExternal?: ReadonlyMap<string, ByteSequence>; externalFindings?: ExternalAssetError[];
      reportVersions?: (packageVersion: string, scoreVersion: string) => void;
      reportScore?: (path: string, score: CoreInspection<Version>, sha256: string) => void } = {},
): Promise<OstfpWithExternalAssets<Version>> {
  reportMember?.("manifest.json");
  const manifestBytes = members.get("manifest.json")!.copyBytes();
  const manifest = record(parseJson(manifestBytes));
  if (reportVersions !== undefined && manifest.packageFormat === "OSTFP") {
    const descriptor = manifest.score;
    const packageVersion = manifest.packageVersion;
    if (descriptor && typeof descriptor === "object" && !Array.isArray(descriptor) &&
        "format" in descriptor && descriptor.format === "OSTF" &&
        "version" in descriptor && typeof descriptor.version === "string" && descriptor.version &&
        typeof packageVersion === "string" && packageVersion) {
      reportVersions(packageVersion, descriptor.version);
    }
  }
  const scoreVersion = typeof expectedVersion === "function" ? expectedVersion(manifest) : expectedVersion;
  const candidate = scoreVersion === "6.0.0";
  const native = scoreVersion !== "5.4.0";
  const packageVersion = candidate ? "2.0.0" : native ? "2.0.0-draft.1" : "1.4.0";
  if (manifest.packageFormat !== "OSTFP" || manifest.packageVersion !== packageVersion) {
    const pointer = manifest.packageFormat !== "OSTFP" ? "/packageFormat" : "/packageVersion";
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Expected OSTFP Manifest ${packageVersion}.`, pointer);
  }
  closed(manifest, "Manifest", "packageFormat packageVersion projectId title score documents assets bindings",
    native ? "externalAssets metadata extensions history migration" : "externalAssets metadata extensions");
  if (manifest.metadata !== undefined) record(manifest.metadata);
  if (manifest.extensions !== undefined) record(manifest.extensions);
  identifier(manifest.projectId);
  requiredString(manifest.title);
  const scoreDescriptor = closed(manifest.score, "Score descriptor", "path format version sha256");
  if (scoreDescriptor.format !== "OSTF" || scoreDescriptor.version !== scoreVersion) {
    const pointer = scoreDescriptor.format !== "OSTF" ? "/score/format" : "/score/version";
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Expected a Core ${scoreVersion} Score.`, pointer);
  }
  const declared = new Set(["mimetype", "manifest.json"]);

  async function addMember(descriptor: RecordValue, pointer: string, targetId?: string, checkSize = false) {
    const path = requiredString(descriptor.path);
    const sha256 = digest(descriptor.sha256);
    const data = members.get(path);
    if (data === undefined || declared.has(path)) {
      throw new MemberDeclarationError(path, pointer + "/path", targetId, declared.has(path));
    }
    declared.add(path);
    const size = descriptor.sizeBytes;
    if (checkSize && typeof size === "number" && Number.isSafeInteger(size) && size >= 0 && size !== data.byteLength) {
      reportMember?.(path);
      throw new MemberIdentityError("Member byte length mismatch.", pointer + "/sizeBytes", targetId);
    }
    if ((await data.identify()).sha256 !== sha256) {
      reportMember?.(path);
      throw new MemberIdentityError("Member SHA-256 mismatch.", pointer + "/sha256", targetId);
    }
    return { path, data, sha256 };
  }

  const scoreMember = await addMember(scoreDescriptor, "/score");
  reportMember?.(scoreMember.path);
  const scoreRoot = record(parseJson(scoreMember.data.copyBytes()));
  const score = inspectCoreVersion(scoreMember.data, scoreRoot, scoreVersion);
  if (candidate) {
    if (scoreRoot.specialTracks === undefined) inspectCoreVocalReferences(scoreRoot);
    else inspectCoreSpecialTrackReferences(scoreRoot);
    if (scoreRoot.notation !== undefined) inspectNotation(scoreRoot);
  }
  const scoreDocument = scoreRoot.document === undefined ? {} : record(scoreRoot.document);
  const registries = new Map<string, { kind: string; resources: Map<string, RecordValue> }>([
    [scoreMember.path, { kind: "coreResource", resources: indexResources("coreResource", scoreRoot.resources) }],
  ]);
  reportScore?.(scoreMember.path, score, scoreMember.sha256);
  reportMember?.(null);
  const assets = new Map<string, { data: ByteSequence; descriptor: RecordValue }>();
  const opaque: string[] = [];
  const requiredOpaque: string[] = [];
  const seenRoles = new Map<string, string>();
  let preparedAnchor: { planId: string; visitId: string; anchorIndex: number } | undefined;
  const dependencyDocuments: { path: string; role: string; document: RecordValue }[] = [];
  let productionPath: string | null = null;
  let productionDocument: RecordValue | undefined;
  let dspDocument: RecordValue | undefined;
  let dspLocation: { path: string; id: string } | undefined;
  const documentIds = new Set<string>();
  const productionPins: { path: string; id: string; pin: unknown }[] = [];

  const documents = records(manifest.documents);
  if (native) {
    const activeRoles = new Set([...draftCompanionVersions.keys(), "distributedSession", "generation", "reproducibility"]);
    const declaredRoles = new Set<string>();
    for (const { role } of documents) {
      if (typeof role !== "string" || !activeRoles.has(role)) continue;
      if (declaredRoles.has(role)) invalid(`Duplicate draft companion role: ${role}.`);
      declaredRoles.add(role);
    }
  }
  for (const [index, descriptor] of documents.entries()) {
    closed(descriptor, "Document descriptor", "id role path family version sha256", "required");
    const id = identifier(descriptor.id);
    const role = requiredString(descriptor.role);
    const family = requiredString(descriptor.family);
    const version = requiredString(descriptor.version);
    if (documentIds.has(id) || (descriptor.required !== undefined && typeof descriptor.required !== "boolean")) {
      invalid("Duplicate document ID or invalid required flag.");
    }
    documentIds.add(id);
    const descriptorPointer = `/documents/${index}`;
    const { path, data, sha256 } = await addMember(descriptor, descriptorPointer, id);
    const editionProfile = editionProfiles.get(role);
    const full = candidate && editionProfile?.[0] === family && editionProfile[1] === version;
    if (full && !generalEditionReader) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "This operation does not support the declared companion profile.");
    if (native && !full && (role === "generation" || role === "reproducibility")) {
      if (seenRoles.has(role)) invalid("Invalid package evidence descriptor.");
      const expectedFamily = candidate ? candidatePackageEvidenceFamily : packageEvidenceFamily;
      const expectedVersion = candidate ? candidatePackageEvidenceVersion : packageEvidenceVersion;
      if (family !== expectedFamily || version !== expectedVersion) {
        const field = family !== expectedFamily ? "family" : "version";
        throw new CompanionProfileError("Invalid package evidence descriptor.", "manifest.json", `${descriptorPointer}/${field}`, id);
      }
      verifyPackageEvidenceMember(record(parseJson(manifestBytes, "round-trip")), role, id, data);
      seenRoles.set(role, sha256);
      continue;
    }
    if (native && !full && role === "distributedSession") {
      if (seenRoles.has(role)) invalid("Invalid prepared Distributed Session descriptor.");
      const expectedFamily = candidate ? preparedSessionCandidateFamily : "OSTF-Draft-Distributed-Session";
      const expectedVersion = candidate ? preparedSessionCandidateVersion : "0.1.0-draft.1";
      if (family !== expectedFamily || version !== expectedVersion) {
        const field = family !== expectedFamily ? "family" : "version";
        throw new CompanionProfileError("Invalid prepared Distributed Session descriptor.", "manifest.json",
          `${descriptorPointer}/${field}`, id);
      }
      const inspectSnapshot = candidate ? inspectBoundCandidateSessionSnapshot : inspectBoundDraftSessionSnapshot;
      const snapshot = await inspectSnapshot(scoreMember.data, data);
      const { performancePlanId: planId, visitId } = snapshot.binding;
      preparedAnchor = { planId, visitId, anchorIndex: snapshot.visits.findIndex(visit => visit.visitId === visitId) };
      seenRoles.set(role, sha256);
      continue;
    }
    const draftVersion = draftCompanionVersions.get(role);
    const mayPreserve = candidate && generalEditionReader && (role === "supplement" || role === "metadata") &&
      !reservedSupplementFamilies.has(family) && !family.startsWith("OSTF-Distributed-Session-");
    if (native && draftVersion === undefined && !full && !mayPreserve && !(role === "supplement" && family === draftAuthoredDspExample &&
        version === "1.0.0" && descriptor.required !== true && isDraftAuthoredDspExample(data))) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported draft-1 companion role.");
    }
    const profile = active.get(role);
    if (profile === undefined) {
      if ((role !== "supplement" && role !== "metadata") || [...active.values()].some(([name]) => name === family) ||
          /^OSTF-Distributed-Session-0\.[2-7](?![\s\S])/.test(family)) {
        invalid("Invalid companion role.");
      }
      const supplement = supplements.get(family);
      if (supplement !== undefined) {
        if (role !== "supplement" || !supplement.versions.includes(version)) {
          const field = role !== "supplement" ? "role" : "version";
          throw new CompanionProfileError("Invalid recognized supplement role or version.", "manifest.json",
            `${descriptorPointer}/${field}`, id);
        }
        const doc = record(parseJson(data.copyBytes()));
        if (doc[supplement.familyKey] !== family || doc[supplement.versionKey] !== version) {
          const field = doc[supplement.familyKey] !== family ? supplement.familyKey : supplement.versionKey;
          throw new CompanionProfileError("Recognized supplement discriminator disagrees with Manifest.", path, `/${field}`, id);
        }
      }
      opaque.push(path);
      if (descriptor.required === true) requiredOpaque.push(path);
      continue;
    }
    const [expectedFamily, baselineVersion, resourceKind] = profile;
    const expectedVersion = candidate ? draftVersion?.replace(/-draft\.1$/u, "") : native ? draftVersion : baselineVersion;
    if (seenRoles.has(role)) invalid("Invalid companion family, version or role.");
    if (!full && (family !== expectedFamily || version !== expectedVersion)) {
      const field = family !== expectedFamily ? "family" : "version";
      throw new CompanionProfileError("Invalid companion family, version or role.", "manifest.json", `${descriptorPointer}/${field}`, id);
    }
    seenRoles.set(role, sha256);
    const doc = record(parseJson(data.copyBytes()));
    if (doc.profile !== family) {
      throw new CompanionProfileError("Companion profile disagrees with Manifest.", path, "/profile", id);
    }
    if (role !== "distributedSession" && doc.profileVersion !== version) {
      throw new CompanionProfileError("Companion version disagrees with Manifest.", path, "/profileVersion", id);
    }
    if (native && role === "dsp" && doc.renderAlternatives !== undefined) {
      const alternatives = doc.renderAlternatives;
      if (!Array.isArray(alternatives)) {
        throw new CompanionProfileError("Expected a retained render alternatives array.", path, "/renderAlternatives", id);
      }
      for (const [index, alternative] of alternatives.entries()) {
        if (typeof alternative !== "object" || alternative === null || Array.isArray(alternative)) {
          throw new CompanionProfileError("Expected a retained render alternative object.", path,
            `/renderAlternatives/${index}`, id);
        }
      }
    }
    if (full) {
      try {
        checkEditionCompanion(role, doc, scoreMember.sha256);
      } catch (error) {
        if (error instanceof SdkError) reportMember?.(path);
        throw error;
      }
    }
    if (native && !full) {
      try {
        validateDraftCompanionShape(role, doc, scoreRoot, candidate && draftTrackFreezes);
      } catch (error) {
        if (error instanceof SdkError) reportMember?.(path);
        throw error;
      }
      if (companionNeedsScoreReview(role, doc, true, true, candidate)) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Draft-1 companion requires separate review.");
    }
    if (role === "distributedSession") {
      const planId = requiredString(doc.performancePlanId);
      if (doc.scoreSha256 !== scoreMember.sha256 || (doc.recordType !== "snapshot" && doc.recordType !== "event") ||
          requiredString(doc.documentId) !== scoreDocument.id ||
          requiredString(doc.revisionId) !== scoreDocument.revisionId ||
          records(scoreRoot.performancePlans).filter((plan) => plan.id === planId).length !== 1) {
        invalid("Distributed companion Score pin or record type is invalid.");
      }
    } else {
      const pin = record(doc.score);
      if (pin.formatVersion !== score.version) {
        throw new CompanionProfileError("Companion Score pin version disagrees with actual Score.", path, "/score/formatVersion", id);
      }
      if (pin.sha256 !== scoreMember.sha256) {
        throw new CompanionProfileError("Companion version or Score pin disagrees with actual Score.", path, "/score/sha256", id);
      }
      for (const [field, target] of [["documentId", "id"], ["revisionId", "revisionId"]] as const) {
        if (pin[field] === undefined) continue;
        const value = pin[field];
        if (typeof value !== "string" || value.length === 0) {
          throw new CompanionProfileError("Expected a nonempty string.", path, `/score/${field}`, id);
        }
        if (value !== scoreDocument[target]) {
          throw new CompanionProfileError("Companion Score identity disagrees with actual Score.", path, `/score/${field}`, id);
        }
      }
      if (doc.productionSha256 !== undefined) productionPins.push({ path, id, pin: doc.productionSha256 });
    }
    if (role === "productionSession") {
      productionPath = path;
      productionDocument = doc;
    }
    if (role === "dsp") {
      dspDocument = doc;
      dspLocation = { path, id };
    }
    if (role === "expression" || role === "dsp") dependencyDocuments.push({ path, role, document: doc });
    if (resourceKind !== undefined) {
      const values = role === "productionSession"
        ? (doc.assets === undefined ? [] : doc.assets)
        : doc.resources;
      try {
        registries.set(path, { kind: resourceKind, resources: indexResources(resourceKind, values, deferReproducibilityGraph) });
      } catch (error) {
        if (full && resourceKind === "reproducibilityResource" && error instanceof SdkError) {
          reportMember?.(path, data);
        }
        throw error;
      }
    }
  }
  for (const { path, id, pin } of productionPins) {
    if (typeof pin !== "string" || pin !== seenRoles.get("productionSession")) {
      throw new CompanionProfileError("Companion Production pin disagrees with actual Production bytes.", path, "/productionSha256", id);
    }
  }

  const purposes = new Set(["audioSource", "pluginState", "midi", "preset", "scoreAttachment", "other"]);
  for (const [index, descriptor] of records(manifest.assets).entries()) {
    closed(descriptor, "Asset descriptor", "id path purpose sha256 mediaType sizeBytes", "license copyright");
    if ((descriptor.license !== undefined && typeof descriptor.license !== "string") ||
        (descriptor.copyright !== undefined && typeof descriptor.copyright !== "string")) {
      invalid("Asset rights notices must be strings.");
    }
    const id = identifier(descriptor.id);
    const { data } = await addMember(descriptor, `/assets/${index}`, id, true);
    if (assets.has(id) || descriptor.sizeBytes !== data.byteLength ||
        !purposes.has(requiredString(descriptor.purpose)) || [...requiredString(descriptor.mediaType)].length < 3) {
      invalid("Invalid asset ID, size, purpose or media type.");
    }
    assets.set(id, { data, descriptor });
  }
  const history = native ? await validateNativeOstfpHistory(manifest, members, [...declared]) : undefined;
  if (declared.size + (history?.entries.length ?? 0) !== members.size) invalid("Undeclared ZIP member.");
  const outerLengthMatches = history?.entries.filter(entry => entry.byteLength === original.byteLength) ?? [];
  if (outerLengthMatches.length) {
    const outer = await original.identify();
    if (outerLengthMatches.some(entry => entry.sha256 === outer.sha256)) invalid("History contains the outer ZIP identity.");
  }

  const externalIds = new Set<string>();
  const unresolvedExternal: string[] = [];
  const verifiedExternal = new Map<string, ByteSequence>();
  const externalLocations = new Map<string, string>();
  function rejectExternal(code: DiagnosticCode, cause: string, id: string, pointer: string): void {
    const error = new ExternalAssetError(code, cause, id, pointer);
    if (externalFindings === undefined) throw error;
    externalFindings.push(error);
  }
  if (manifest.externalAssets !== undefined) {
    for (const [index, descriptor] of records(manifest.externalAssets).entries()) {
      if (externalFindings === undefined) {
        closed(descriptor, "External asset descriptor", "id uri purpose onMissing authorizationRequired", "sha256");
      } else {
        closed(descriptor, "External asset descriptor", "id uri purpose onMissing", "sha256 authorizationRequired");
      }
      let invalidDigest = false;
      if (descriptor.sha256 !== undefined) {
        try {
          digest(descriptor.sha256);
        } catch (error) {
          if (externalFindings === undefined || !(error instanceof SdkError)) throw error;
          invalidDigest = true;
        }
      }
      const id = identifier(descriptor.id);
      const authorizedDeclaration = descriptor.authorizationRequired === true;
      const embeddedCollision = assets.has(id);
      const duplicate = externalIds.has(id);
      if ((externalFindings === undefined && (embeddedCollision || duplicate || !authorizedDeclaration)) ||
          !requiredString(descriptor.uri).startsWith("https://") ||
          (descriptor.onMissing !== "warn" && descriptor.onMissing !== "fail")) invalid("Invalid external asset descriptor.");
      requiredString(descriptor.purpose);
      externalIds.add(id);
      const pointer = `/externalAssets/${index}`;
      externalLocations.set(id, pointer);
      if (embeddedCollision || duplicate) {
        const cause = embeddedCollision ? "External asset ID conflicts with an embedded asset ID."
          : "External asset ID is declared more than once.";
        rejectExternal("SDK.INVALID_MANIFEST", cause, id, `${pointer}/id`);
        continue;
      }
      if (!authorizedDeclaration) {
        rejectExternal("SDK.INVALID_MANIFEST", "External asset must require explicit host authorization.",
          id, `${pointer}/authorizationRequired`);
        continue;
      }
      if (invalidDigest) {
        rejectExternal("SDK.INVALID_MANIFEST", "External asset SHA-256 must be 64 lowercase hexadecimal characters.",
          id, `${pointer}/sha256`);
        continue;
      }
      const supplied = suppliedExternal?.get(id);
      if (supplied !== undefined) {
        if (descriptor.sha256 === undefined) {
          rejectExternal("SDK.UNRESOLVED_RESOURCE", "External asset lacks a declared SHA-256.", id, `${pointer}/sha256`);
        } else if ((await supplied.identify()).sha256 !== descriptor.sha256) {
          rejectExternal("SDK.STALE_ARTIFACT", "Supplied external asset does not match its declared SHA-256.",
            id, `${pointer}/sha256`);
        } else {
          verifiedExternal.set(id, supplied);
        }
      } else if (descriptor.onMissing === "fail") {
        rejectExternal("SDK.UNRESOLVED_RESOURCE", "Required external asset was not supplied.", id, pointer);
      } else {
        unresolvedExternal.push(id);
      }
    }
  }
  for (const id of suppliedExternal?.keys() ?? []) {
    if (!externalIds.has(id)) {
      rejectExternal("SDK.UNRESOLVED_RESOURCE", "Expected a declared external asset ID.", id, "/externalAssets");
    }
  }
  const firstExternalFinding = externalFindings?.[0];
  if (firstExternalFinding !== undefined) throw firstExternalFinding;

  const bindings = new Map<string, ByteSequence>();
  for (const [index, binding] of records(manifest.bindings).entries()) {
    closed(binding, "Binding", "documentPath resourceId assetId resourceKind");
    const documentPath = requiredString(binding.documentPath);
    const resourceKind = requiredString(binding.resourceKind);
    const resourceId = identifier(binding.resourceId);
    const asset = assets.get(identifier(binding.assetId));
    const registry = registries.get(documentPath);
    const key = bindingKey(documentPath, resourceKind, resourceId);
    if (asset === undefined) throw new ManifestBindingError(resourceId, index, "Binding asset ID is not declared.");
    if (registry === undefined) throw new ManifestBindingError(resourceId, index, "Binding document has no declared resource registry.");
    if (bindings.has(key)) throw new ManifestBindingError(resourceId, index, "Binding resource is declared more than once for this document and kind.");
    if (registry.kind !== resourceKind) throw new ManifestBindingError(resourceId, index, "Binding resource kind disagrees with the document registry.");
    const resource = registry.resources.get(resourceId);
    if (resource === undefined || !matchesAssetDeclaration(resource, asset.descriptor, asset.data.byteLength)) {
      throw new ManifestBindingError(resourceId, index, "Binding resource disagrees with the packaged asset.");
    }
    bindings.set(key, asset.data);
  }
  if (native) for (const id of inspectInterchange(scoreRoot)) {
    if (!bindings.has(bindingKey(scoreMember.path, "coreResource", id))) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Preserved Interchange resource is not packaged: ${id}.`);
    }
  }
  if ((native || reportAudioAudit) && productionDocument?.audioModel !== undefined && productionPath !== null) {
    const path = productionPath;
    try {
      inspectDraftAudioModel(productionDocument, registries.get(path)!.resources,
        id => bindings.get(bindingKey(path, "productionAsset", id)), scoreRoot, scoreMember.sha256, path, reportAudioAudit, !native);
    } catch (error) {
      if (!(error instanceof SdkError) || error instanceof DraftAudioModelError) throw error;
      throw new DraftAudioModelError(error.diagnostic.code, error.message, path, "/audioModel");
    }
  }

  const dspGraphIds = new Set<string>();
  const resourceUseInspections: OstfpResourceUseInspection[] = [];
  for (const { path, role, document } of dependencyDocuments) {
    for (const use of resourceUses(role, document, dspGraphIds)) {
      const production = use.kind === "productionAsset";
      const target = production ? productionPath : path;
      const descriptor = target === null ? undefined : registries.get(target)?.resources.get(use.id);
      let status: OstfpResourceUseInspection["status"];
      if (target === null) status = "missing-production";
      else if (descriptor === undefined) status = "undeclared";
      else if ((production ? descriptor.purpose : descriptor.kind) !== use.expected) status = "wrong-kind";
      else if (production && document.productionSha256 === undefined) status = "missing-production-pin";
      else status = bindings.has(bindingKey(target, use.kind, use.id)) ? "bound" : "unbound";
      const metadataIssues = descriptor !== undefined &&
        (production ? descriptor.purpose : descriptor.kind) === use.expected
        ? inspectUseMetadata(use.metadata, descriptor) : [];
      resourceUseInspections.push(Object.freeze({
        dspGraphId: use.graphId, metadataIssues: Object.freeze(metadataIssues),
        documentPath: path, sourcePointer: use.pointer, targetDocumentPath: target,
        resourceKind: use.kind, resourceId: use.id, status,
      }));
    }
  }
  const unboundResources: UnboundOstfpResource[] = [];
  for (const [documentPath, { kind: resourceKind, resources }] of registries) {
    for (const resourceId of resources.keys()) {
      if (!bindings.has(bindingKey(documentPath, resourceKind, resourceId))) {
        unboundResources.push(Object.freeze({ documentPath, resourceKind, resourceId }));
      }
    }
  }

  if (native) inspectDraftEntityRefs(scoreRoot, productionDocument, true);
  const routingIndex = productionDocument === undefined ? null : indexProductionRouting(productionDocument);
  if (native && productionDocument && hasUnboundDraftGraphs(productionDocument, dspGraphIds, dspDocument?.productionSha256 !== undefined)) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Draft Production device requires a bound Portable DSP graph.");
  }
  const productionRouting = routingIndex === null ? null : inspectProductionRouting(routingIndex);
  let playback: OstfpPlaybackInspection | null = null;
  let storedRenderers: OstfpStoredRenderersInspection | null = null;
  const path = productionPath;
  if (productionDocument !== undefined && routingIndex !== null && path !== null) {
    const resources = registries.get(path)!.resources;
    const isBound = (id: string) => bindings.has(bindingKey(path, "productionAsset", id));
    playback = inspectPlayback(productionDocument, routingIndex.channels, resources, isBound, path);
    storedRenderers = inspectStoredRenderers(routingIndex, dspDocument, playback, resources, isBound, dspLocation?.path ?? "");
  }
  if (native && dspDocument && dspLocation && !hasSupportedDraftRenders(dspDocument, storedRenderers)) {
    rejectDraftRenderAssociation(dspDocument, storedRenderers, dspLocation.path, dspLocation.id);
  }
  function inspectProductionSidechain(connectionId: string): OstfpProductionSidechain {
    if (typeof connectionId !== "string" || !connectionId) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a saved sidechain connection ID.");
    }
    const connection = routingIndex?.sidechainsById.get(connectionId);
    if (!routingIndex || !connection || productionRouting?.cycleStatus !== "not-detected") {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The saved sidechain connection or its routing could not be resolved.");
    }
    const sourceChannelId = requiredString(connection.sourceChannelId);
    const targetDeviceId = requiredString(connection.targetDeviceId);
    const target = routingIndex.slots.get(targetDeviceId)![0]!;
    const source = routingIndex.channels.get(sourceChannelId)!;
    const sourceChannels = audioWidth(source.audioChannels);
    const sourcePan = source.pan;
    const { gainDb, tapPoint, followMute, enabled } = connection;
    if (sourceChannels === undefined || typeof source.gainDb !== "number" || !(source.gainDb >= -120 && source.gainDb <= 24) ||
        (sourcePan !== undefined && (typeof sourcePan !== "number" || !(sourcePan >= -1 && sourcePan <= 1))) ||
        typeof source.mute !== "boolean" || typeof gainDb !== "number" || !(gainDb >= -120 && gainDb <= 24) ||
        (tapPoint !== "preFader" && tapPoint !== "postFader") || typeof followMute !== "boolean" || typeof enabled !== "boolean") {
      throw new SdkError("SDK.INVALID_STRUCTURE", "The saved sidechain connection or its source controls are invalid.");
    }
    return Object.freeze({ id: connectionId, sourceChannelId, sourceChannels, sourceGainDb: source.gainDb,
      ...(sourcePan === undefined ? {} : {sourcePan}),
      sourceMuted: source.mute, targetChannelId: requiredString(target.id), targetDeviceId,
      targetPortId: requiredString(connection.targetPortId), gainDb, tapPoint, followMute, enabled });
  }

  function fitRegionMapping(regionId: string, maxChecks: number) {
    if (!productionDocument || !routingIndex || path === null) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Fit Audio Region inspection requires Production.");
    }
    for (const region of records(productionDocument.audioRegions ?? [])) {
      if (maxChecks-- <= 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Fit Audio Region check limit exceeded.");
      if (region.id !== regionId) continue;
      if (region.playbackMode !== "fit") {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Fit Audio Region inspection requires fit playback.");
      }
      const { startTick, durationTicks, pitchPolicy } = region;
      if (!integerIn(startTick, 0, Number.MAX_SAFE_INTEGER) ||
          !integerIn(durationTicks, 1, Number.MAX_SAFE_INTEGER - startTick) ||
          (pitchPolicy !== "followRate" && pitchPolicy !== "preserve")) {
        invalid("Invalid fit Audio Region timing or pitch policy.");
      }
      const channelId = requiredString(region.channelId);
      const sourceAssetId = requiredString(region.sourceAssetId);
      const asset = registries.get(path)!.resources.get(sourceAssetId);
      const status = audioRegionSourceStatus(region, routingIndex.channels.get(channelId), asset,
        bindings.has(bindingKey(path, "productionAsset", sourceAssetId)));
      if (status === "source-frame-range") invalid("The saved Audio Region crop exceeds its source.");
      if (status !== "bound") {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region requires an owning channel and a bound audio source.");
      }
      function sourceFrame([tick, scale]: FrameFraction): OstfpFitAudioRegionFrame["sourceFrame"] {
        const offset = tick - BigInt(startTick as number) * scale;
        if (offset < 0n || offset >= BigInt(durationTicks as number) * scale) {
          throw new SdkError("SDK.INVALID_ARGUMENT", "Source Tick is outside the fit Audio Region.");
        }
        const [numerator, denominator] = fitRegionPhase(region, [offset, scale]);
        return Object.freeze({ numerator: numerator.toString(), denominator: denominator.toString() });
      }
      return { channelId, documentPath: path, sourceAssetId, pitchPolicy, sourceFrame } as const;
    }
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region could not be resolved.");
  }

  function inspectFitAudioRegionFrame(regionId: string, sourceTick: number, maxChecks: number): OstfpFitAudioRegionFrame {
    if (typeof regionId !== "string" || !regionId ||
        !integerIn(sourceTick, 0, Number.MAX_SAFE_INTEGER) || !integerIn(maxChecks, 0, Number.MAX_SAFE_INTEGER)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an Audio Region ID, a nonnegative Source Tick and a check limit.");
    }
    const { sourceFrame, ...identity } = fitRegionMapping(regionId, maxChecks);
    return Object.freeze({ regionId, ...identity, sourceTick, sourceFrame: sourceFrame([BigInt(sourceTick), 1n]) });
  }

  function inspectFitAudioRegionFrames(regionId: string,
    sourceTicks: readonly (number | readonly [number, number] | OstfpPlanSourceTick["sourceTick"])[],
    maxChecks: number): readonly OstfpFitAudioRegionFrame["sourceFrame"][] {
    if (typeof regionId !== "string" || !regionId || !Array.isArray(sourceTicks) ||
        !integerIn(maxChecks, 0, Number.MAX_SAFE_INTEGER)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an Audio Region ID, Source Ticks and a check limit.");
    }
    if (sourceTicks.length === 0) return Object.freeze([]);
    if (sourceTicks.length > maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Fit Audio Region check limit exceeded.");
    const ticks = Array.from(sourceTicks, parseRegionSourceTick);
    const { sourceFrame } = fitRegionMapping(regionId, maxChecks - ticks.length);
    return Object.freeze(ticks.map(sourceFrame));
  }

  function nativeRegionCrop(region: RecordValue, path: string, routes: NonNullable<typeof routingIndex>) {
    if (region.playbackMode !== "native") {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Audio Region placement requires native playback.");
    }
    const channelId = requiredString(region.channelId);
    const sourceAssetId = requiredString(region.sourceAssetId);
    const asset = registries.get(path)!.resources.get(sourceAssetId);
    const status = audioRegionSourceStatus(region, routes.channels.get(channelId), asset,
      bindings.has(bindingKey(path, "productionAsset", sourceAssetId)));
    if (status === "source-frame-range") invalid("The saved Audio Region crop exceeds its source.");
    if (status !== "bound") {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region requires an owning channel and a bound audio source.");
    }
    const rate = asset?.sampleRateHz;
    const { startTick, durationTicks } = region;
    if (!integerIn(rate, 1, 768000) || !integerIn(startTick, 0, Number.MAX_SAFE_INTEGER) ||
        !integerIn(durationTicks, 1, Number.MAX_SAFE_INTEGER - startTick) || Object.hasOwn(region, "pitchPolicy")) {
      invalid("Invalid native Audio Region timing or sample rate.");
    }
    const endTick = startTick + durationTicks;
    return { startTick, endTick, channelId, documentPath: path, sourceAssetId, sampleRateHz: rate,
      sourceStartFrame: region.sourceStartFrame as number, sourceFrameCount: region.sourceFrameCount as number };
  }

  function inspectNativeAudioRegionPlacements(regionIds: readonly string[], maxChecks: number): readonly OstfpNativeAudioRegionPlacement[] {
    if (!Array.isArray(regionIds) || !integerIn(maxChecks, 0, Number.MAX_SAFE_INTEGER)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected Audio Region IDs and a check limit.");
    }
    for (const id of regionIds) {
      if (typeof id !== "string" || !id) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected nonempty Audio Region IDs.");
    }
    if (!regionIds.length) return Object.freeze([]);
    if (!productionDocument || !routingIndex || path === null) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Audio Region placement requires Production.");
    }
    function spend() {
      if (maxChecks <= 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Audio Region placement check limit exceeded.");
      maxChecks--;
    }
    if (regionIds.length > maxChecks) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "Audio Region placement check limit exceeded.");
    }
    const missing = new Set(regionIds);
    const requested = new Map<string, RecordValue>();
    for (const row of records(productionDocument.audioRegions ?? [])) {
      spend();
      const id = requiredString(row.id);
      if (!missing.delete(id)) continue;
      requested.set(id, row);
      if (!missing.size) break;
    }
    if (missing.size) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region could not be resolved.");

    const ticksByRate = new Map<number, Set<number>>();
    const placements = new Map([...new Set(regionIds)].map(regionId => {
      const region = requested.get(regionId)!;
      const { startTick, endTick, ...crop } = nativeRegionCrop(region, path, routingIndex);
      const rate = crop.sampleRateHz;
      const ticks = ticksByRate.get(rate) ?? new Set<number>();
      ticks.add(startTick);
      ticks.add(endTick);
      ticksByRate.set(rate, ticks);
      return [regionId, { startTick, endTick, regionId, ...crop }] as const;
    }));
    const tempos = placementTempos(scoreRoot, score.original, spend);
    const positionsByRate = new Map<number, ReadonlyMap<number, CoreSourceFramePosition>>();
    for (const [rate, ticks] of ticksByRate) {
      const positions = sourceFramePositions([...ticks].sort((left, right) => left - right), rate, score.ppq, tempos, spend);
      positionsByRate.set(rate, new Map(positions.map(position => [position.sourceTick, position])));
    }
    const resolved = new Map([...placements].map(([regionId, { startTick, endTick, ...placement }]) => {
      const positions = positionsByRate.get(placement.sampleRateHz)!;
      return [regionId, Object.freeze({ ...placement, start: positions.get(startTick)!, end: positions.get(endTick)! })] as const;
    }));
    return Object.freeze(regionIds.map(regionId => resolved.get(regionId)!));
  }

  function inspectNativeAudioRegionFrames(regionId: string,
    sourceTicks: readonly (number | readonly [number, number] | OstfpPlanSourceTick["sourceTick"])[],
    maxChecks: number): readonly (OstfpPlanSourceTick["sourceTick"] | null)[] {
    if (typeof regionId !== "string" || !regionId || !Array.isArray(sourceTicks) ||
        !integerIn(maxChecks, 0, Number.MAX_SAFE_INTEGER)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an Audio Region ID, Source Ticks and a check limit.");
    }
    if (!sourceTicks.length) return Object.freeze([]);
    maxChecks -= sourceTicks.length;
    if (maxChecks < 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Native Audio Region frame check limit exceeded.");
    const ticks = Array.from(sourceTicks, parseRegionSourceTick);
    const spend = () => {
      if (maxChecks-- <= 0) throw new SdkError("SDK.RESOURCE_LIMIT", "Native Audio Region frame check limit exceeded.");
    };
    if (!productionDocument || !routingIndex || path === null) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Audio Region frame lookup requires Production.");
    }
    const region = records(productionDocument.audioRegions ?? []).find(row => {
      spend();
      return row.id === regionId;
    });
    if (!region) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Audio Region could not be resolved.");
    const { startTick, endTick, sampleRateHz, sourceStartFrame, sourceFrameCount } =
      nativeRegionCrop(region, path, routingIndex);
    const tempos = placementTempos(scoreRoot, score.original, spend);
    const startTempo = sourceTempoIndex(tempos, startTick);
    const integrate = integrateSampleFrames(tempos, score.ppq, sampleRateHz, startTempo, startTick, sourceStartFrame, spend);
    const result: (OstfpPlanSourceTick["sourceTick"] | null)[] = ticks.map(() => null);
    const ordered = ticks.map(([n, d], index) => ({ whole: n / d, fraction: n % d, d, index }))
      .filter(({ whole }) => whole >= BigInt(startTick) && whole < BigInt(endTick))
      .sort((a, b) => a.whole < b.whole ? -1 : a.whole > b.whole ? 1 : 0);
    const limit = BigInt(sourceStartFrame) + BigInt(sourceFrameCount);
    for (const { whole, fraction, d, index } of ordered) {
      const tick = Number(whole);
      const base = integrate(tick);
      if (!base) throw new SdkError("SDK.RESOURCE_LIMIT", "Native Audio Region frame exceeds exact fraction precision.");
      if (base[0] >= limit * base[1]) break;
      const [bpmN, bpmD] = tempos[sourceTempoIndex(tempos, tick)]!.bpm;
      const termN = 60n * BigInt(sampleRateHz) * bpmD * fraction;
      const termD = BigInt(score.ppq) * bpmN * d;
      if (base[0] * termD + termN * base[1] >= limit * base[1] * termD) continue;
      const position = frameFraction(base[0] * termD + termN * base[1], base[1] * termD);
      if (!position) throw new SdkError("SDK.RESOURCE_LIMIT", "Native Audio Region frame exceeds exact fraction precision.");
      result[index] = Object.freeze({ numerator: position[0].toString(), denominator: position[1].toString() });
    }
    return Object.freeze(result);
  }

  let statesByDevice: Map<string, OstfpNativeStateInspection> | undefined;
  return Object.freeze({
    scope: "manifest-member-bindings",
    original, score, scorePath: scoreMember.path,
    ...(history === undefined ? {} : { history }),
    memberPaths: Object.freeze([...members.keys()]),
    opaqueDocumentPaths: Object.freeze(opaque),
    requiredOpaqueDocumentPaths: Object.freeze(requiredOpaque),
    unresolvedExternalAssetIds: Object.freeze(unresolvedExternal),
    resolveExternalAsset(assetId: string) {
      if (typeof assetId !== "string" || !assetId.length) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a Manifest external asset ID.", "/externalAssets");
      }
      const snapshot = verifiedExternal.get(assetId);
      if (snapshot === undefined) {
        throw new ExternalAssetError("SDK.UNRESOLVED_RESOURCE", "No verified snapshot for this external asset.",
          assetId, externalLocations.get(assetId) ?? "/externalAssets");
      }
      return snapshot;
    },
    playback, storedRenderers,
    inspectFitAudioRegionFrame,
    inspectFitAudioRegionFrames,
    inspectPlanSourceTicks(planId: string, outputFrames: readonly number[], sampleRateHz: number, maxChecks: number) {
      return mapPlanSourceTicks(scoreRoot, score.original, score.ppq, planId, outputFrames, sampleRateHz, maxChecks);
    },
    inspectNativeAudioRegionPlacement(regionId: string, maxChecks: number): OstfpNativeAudioRegionPlacement {
      return inspectNativeAudioRegionPlacements([regionId], maxChecks)[0]!;
    },
    inspectNativeAudioRegionPlacements,
    inspectNativeAudioRegionFrames,
    inspectAudioVisitOverrideDiagnostics(maxChecks: number, includeSavedSelection = false) {
      if (!integerIn(maxChecks, 0, Number.MAX_SAFE_INTEGER)) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid Audio Visit override check limit.");
      }
      if (productionDocument === undefined || path === null) return Object.freeze([]);
      const diagnostics: OstfpAudioSelectionDiagnostic[] = [];
      const ranges = new Map<string, readonly (readonly [number, number])[]>();
      let checks = 0;
      function spend(): void {
        if (checks >= maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Audio Visit override validation limit exceeded.");
        checks++;
      }
      const checkAnchor = takeGroupAnchorCheck(scoreRoot, spend);
      for (const [i, group] of records(productionDocument.audioTakeGroups === undefined ? [] : productionDocument.audioTakeGroups).entries()) {
        spend();
        const entries = records(group.visitSelections === undefined ? [] : group.visitSelections);
        if (entries.length === 0 && !includeSavedSelection) continue;
        const compIds = new Set<string>();
        for (const comp of records(group.comps)) {
          spend();
          compIds.add(requiredString(comp.id));
        }
        if (includeSavedSelection) {
          const report = (code: TakeSelectionDiagnosticCode | TakeGroupReferenceCode, pointer: string) => {
            diagnostics.push(Object.freeze({ code, documentPath: path, subjectId: requiredString(group.id),
              pointer: `/audioTakeGroups/${i}${pointer}` }));
          };
          checkAnchor(group, undefined, report);
          indexTakes(group, spend, report);
          inspectSavedTakeSelection(group, (id) => compIds.has(id), spend, report);
        }
        if (entries.length === 0) continue;
        const bounds = visitTickRange(group.startTick, group.durationTicks);
        savedVisitCompOverrides(scoreRoot, group, bounds, ranges, spend, {
          compIds,
          code(code, index, field, subjectId) {
            diagnostics.push(Object.freeze({ code, documentPath: path, subjectId,
              pointer: `/audioTakeGroups/${i}/visitSelections/${index}${field}` }));
          },
        });
      }
      if (includeSavedSelection) {
        const groups = records(productionDocument.audioTakeGroups === undefined ? [] : productionDocument.audioTakeGroups);
        const regions = records(productionDocument.audioRegions === undefined ? [] : productionDocument.audioRegions);
        auditTakeIntervals(productionDocument, true, spend, (code, pointer) => {
          const [, key, index] = pointer.split("/");
          const subject = (key === "audioRegions" ? regions : groups)[Number(index)]!;
          diagnostics.push(Object.freeze({ code, documentPath: path, pointer, subjectId: requiredString(subject.id) }));
        });
        const regionIndex = new Map<string, RecordValue>();
        const regionPositions = new Map<string, number>();
        for (const [i, region] of regions.entries()) {
          spend();
          const id = requiredString(region.id);
          regionIndex.set(id, region);
          regionPositions.set(id, i);
        }
        const assets = registries.get(path)!.resources;
        const managed = new Set<string>();
        for (const row of playback?.regions ?? []) {
          spend();
          if (row.selection !== "ordinary" && row.selection !== "muted") managed.add(row.id);
        }
        const assetIndices = new Map<string, number>();
        for (const [i, asset] of records(productionDocument.assets === undefined ? [] : productionDocument.assets).entries()) {
          spend();
          assetIndices.set(requiredString(asset.id), i);
        }
        const seenPointers = new Set<string>();
        for (const [i, region] of regions.entries()) {
          spend();
          const id = requiredString(region.id);
          if (!managed.has(id) || !integerIn(region.durationTicks, 1, Number.MAX_SAFE_INTEGER)) continue;
          const issue = audioMemberIssue(region, assets, region.durationTicks);
          if (issue === null) continue;
          const assetIndex = issue.assetId === undefined ? undefined : assetIndices.get(issue.assetId);
          const pointer = assetIndex === undefined ? `/audioRegions/${i}/${issue.field}` : `/assets/${assetIndex}/frameCount`;
          if (seenPointers.has(pointer)) continue;
          seenPointers.add(pointer);
          diagnostics.push(Object.freeze({ code: issue.code, documentPath: path, pointer, subjectId: issue.assetId ?? id }));
        }
        for (const [i, group] of groups.entries()) {
          spend();
          const takes = indexTakes(group, spend, () => {});
          for (const [j, comp] of records(group.comps).entries()) {
            try {
              spend();
              const bounds = visitTickRange(group.startTick, group.durationTicks);
              const cropChecks: OstfpAudioCropCheck[] = [];
              validateAudioCompMaps({ ...group, comps: [comp] }, bounds, takes, regionIndex, assets, spend, scoreRoot, cropChecks,
                scoreMember.data);
              for (const cropCheck of cropChecks) {
                const subjectId = cropCheck.outputRegionId;
                const pointer = `/audioRegions/${regionPositions.get(subjectId)!}`;
                const report = (code: AudioCropDiagnosticCode, field = "") => {
                  diagnostics.push(Object.freeze({ code, documentPath: path, subjectId, pointer: pointer + field, cropCheck }));
                };
                if (cropCheck.status === "differs") report("crop-phase-differs");
                if (cropCheck.gainStatus === "differs") report("crop-gain-differs", "/gainDb");
                if (cropCheck.fadeStatus === "differs") report("crop-fade-differs");
                if (cropCheck.fadeStatus === "unrepresentable") report("crop-fade-unrepresentable");
              }
            } catch (error) {
              if (error instanceof AudioMemberMetadataError) continue;
              if (error instanceof AudioTransitionError) {
                diagnostics.push(Object.freeze({ code: error.code, documentPath: path, subjectId: requiredString(comp.id),
                  pointer: `/audioTakeGroups/${i}/comps/${j}${error.pointer}` }));
              } else if (error instanceof SdkError && error.diagnostic.code === "SDK.INVALID_STRUCTURE") {
                diagnostics.push(Object.freeze({ code: "audio-comp-prerequisite", documentPath: path,
                  subjectId: requiredString(comp.id), pointer: `/audioTakeGroups/${i}/comps/${j}` }));
              } else throw error;
            }
          }
        }
      }
      return Object.freeze(diagnostics);
    },
    inspectPreparedSessionRoute() {
      if (!preparedAnchor) return null;
      return Object.freeze({ ...preparedAnchor, route: inspectBoundScorePerformancePlanRoute(score.original, preparedAnchor.planId) });
    },
    inspectPerformancePlanRoute(planId: string) {
      return inspectBoundScorePerformancePlanRoute(score.original, planId);
    },
    inspectVisitPlayback(planId: string, visitId: string, visitTick: number, maxChecks: number) {
      if (!integerIn(visitTick, 0, Number.MAX_SAFE_INTEGER)) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonnegative safe Visit-relative Tick.");
      }
      if (productionDocument === undefined || playback === null || storedRenderers === null ||
          routingIndex === null || productionRouting === null || path === null) {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Visit playback inspection requires Production.");
      }
      const assets = registries.get(path)!.resources;
      const finite = finiteVisit(scoreRoot, planId, visitId);
      const visit = resolveAudioVisit(scoreRoot, productionDocument, playback, finite.plan, finite.visit, maxChecks, assets,
        scoreMember.data, visitTick);
      const point = visitPointAt(visit.segments, visitTick);
      const at = resolvePlaybackAt(point.sourceTick, productionDocument, routingIndex, productionRouting,
        playback, storedRenderers, dspDocument, resourceUseInspections, assets,
        (id) => bindings.has(bindingKey(path, "productionAsset", id)), new Set(visit.slices.map((slice) => slice.regionId)));
      if (native) validateAudioModelPlaybackPoint(productionDocument, at);
      const scoreTracks = inspectVisitScoreTracks(scoreRoot, finite.plan, finite.visit, routingIndex, at, visit.segments, maxChecks);
      const fixedEvents = inspectFixedVisitEvents(scoreRoot, scoreTracks, visit.segments, point.index, point.sourceTick, maxChecks, planId, visitId);
      return Object.freeze({ visitTick, segmentIndex: point.index, visit, playback: at, scoreTracks, fixedEvents });
    },
    inspectPlaybackAt(sourceTick: number) {
      if (productionDocument === undefined || playback === null || storedRenderers === null || routingIndex === null || productionRouting === null || path === null) {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Playback inspection requires Production.");
      }
      const at = resolvePlaybackAt(sourceTick, productionDocument, routingIndex, productionRouting, playback, storedRenderers,
        dspDocument, resourceUseInspections, registries.get(path)!.resources,
        (id) => bindings.has(bindingKey(path, "productionAsset", id)));
      if (native) validateAudioModelPlaybackPoint(productionDocument, at);
      return at;
    },
    inspectProductionAutomation(sourceTick: number) {
      if (productionDocument === undefined || playback === null || routingIndex === null) {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Automation inspection requires Production.");
      }
      return evaluateProductionAutomation(productionDocument, routingIndex, playback, sourceTick);
    },
    inspectLiveAudioComp(groupId: string, options: OstfpLiveAudioOptions = {}) {
      if (productionDocument === undefined || playback === null) {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Live Audio Comp inspection requires Production.");
      }
      return resolveLiveAudioComp(productionDocument, playback, groupId, options);
    },
    validateVisitAudioModel(planId: string, visitId: string, maxChecks: number, maxIntervals: number) {
      if (!integerIn(maxIntervals, 1, Number.MAX_SAFE_INTEGER)) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a positive Visit interval limit.");
      }
      if (!native || productionDocument?.audioModel === undefined) {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Visit Audio Model validation requires draft Production.");
      }
      const visit = this.inspectAudioVisit(planId, visitId, maxChecks);
      const model = record(productionDocument.audioModel);
      const renders = records(model.renders ?? []);
      const participants = new Set(renders.flatMap(render => [
        ...render.coveredAudioRegionIds as string[], ...render.outputAudioRegionIds as string[],
      ]));
      const mutePoints = new Map(audioRegionMuteLanes(productionDocument).map(lane => [record(lane.target).audioRegionId, records(lane.points)]));
      const boundaries = new Set<number>();
      const visitEndTick = visit.segments.at(-1)!.visitEndTick;
      let boundaryChecks = 0;
      const addBoundary = (tick: number) => {
        boundaries.add(tick);
        if (boundaries.size > maxIntervals) throw new SdkError("SDK.RESOURCE_LIMIT", "Visit interval limit exceeded.");
      };
      for (const segment of visit.segments) addBoundary(segment.visitStartTick);
      for (const region of records(productionDocument.audioRegions ?? [])) {
        if (typeof region.id !== "string" || !participants.has(region.id)) continue;
        const [start, end] = visitTickRange(region.startTick, region.durationTicks);
        for (const segment of visit.segments) {
          if (boundaryChecks++ >= maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Visit boundary work limit exceeded.");
          for (const tick of [start, end]) {
            if (tick > segment.sourceStartTick && tick < segment.sourceEndTick) {
              addBoundary(segment.visitStartTick + (tick - segment.sourceStartTick));
            }
          }
          for (const point of mutePoints.get(region.id) ?? []) {
            if (boundaryChecks++ >= maxChecks) throw new SdkError("SDK.RESOURCE_LIMIT", "Visit boundary work limit exceeded.");
            const tick = point.atTick;
            if (!integerIn(tick, 0, Number.MAX_SAFE_INTEGER)) invalid("Invalid Region mute automation Tick.");
            if (tick > start && tick < end && tick > segment.sourceStartTick && tick < segment.sourceEndTick) {
              addBoundary(segment.visitStartTick + (tick - segment.sourceStartTick));
            }
          }
        }
      }
      const ticks = [...boundaries].sort((a, b) => a - b);
      for (const [index, startTick] of ticks.entries()) {
        try {
          this.inspectVisitPlayback(planId, visitId, startTick, maxChecks);
        } catch (error) {
          if (!(error instanceof AudioModelPlaybackError)) throw error;
          throw new AudioModelPlaybackError(error.reason, error.renderId, error.editPlanId, error.sourceTick,
            Object.freeze({ planId, visitId, startTick, endTick: ticks[index + 1] ?? visitEndTick }));
        }
      }
      return Object.freeze({ checkedIntervals: boundaries.size, visitEndTick });
    },
    inspectAudioVisit(planId: string, visitId: string, maxChecks: number) {
      if (productionDocument === undefined || playback === null || path === null) {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Audio Visit inspection requires Production.");
      }
      const finite = finiteVisit(scoreRoot, planId, visitId);
      return resolveAudioVisit(scoreRoot, productionDocument, playback, finite.plan, finite.visit, maxChecks,
        registries.get(path)!.resources, scoreMember.data);
    },
    inspectProductionDeviceChain(channelId: string) {
      const channel = routingIndex?.channels.get(channelId);
      if (!channel || !routingIndex || path === null) {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Production channel was not supplied.");
      }
      const states = statesByDevice ??= new Map(storedRenderers?.nativeStates.map(state => [state.deviceId, state]));
      return Object.freeze((channel.deviceIds as string[]).map(deviceId => {
        const device = routingIndex.devices.get(deviceId);
        if (!device || routingIndex.slots.get(deviceId)?.length !== 1) invalid("Unresolved or ambiguous Production device slot.");
        if (typeof device.enabled !== "boolean" || typeof device.bypass !== "boolean") invalid("Invalid Production device flags.");
        const state = states.get(deviceId);
        const plugin = device.plugin === undefined ? null : Object.freeze({ ...record(device.plugin) });
        const policy = device.onUnavailable;
        if (policy !== undefined && policy !== "reportAndPreserve" && policy !== "preserveAndBypass" &&
            policy !== "preserveAndSilence") invalid("Invalid Production device unavailability policy.");
        return Object.freeze({ deviceId, role: requiredString(device.role), enabled: device.enabled, bypass: device.bypass, plugin,
          onUnavailable: policy ?? null,
          state: state ?? null, stateBytes: state?.status === "bound"
            ? bindings.get(bindingKey(path, "productionAsset", state.assetId)) ?? null : null,
        });
      }));
    },
    inspectProductionSidechain,
    inspectProductionSidechains(deviceId: string): readonly OstfpProductionSidechain[] {
      if (typeof deviceId !== "string" || !deviceId) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a saved Production device ID.");
      }
      if (!routingIndex?.devices.has(deviceId) || productionRouting?.cycleStatus !== "not-detected") {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The saved Production device or its routing could not be resolved.");
      }
      const routes = routingIndex.sidechains.get(deviceId) ?? [];
      return Object.freeze(routes.map(({ connection }) => inspectProductionSidechain(requiredString(connection.id))));
    },
    inspectNativeSidechainBinding(connectionId: string, port: OstfpNativeSidechainPort): OstfpNativeSidechainBindingStatus {
      if (!port || ![connectionId, port.deviceId, port.pluginId, port.portId].every(id => typeof id === "string" && id.length) ||
          !["clap", "vst3", "au"].includes(port.format) || !Number.isSafeInteger(port.channels) || port.channels < 1) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a connection ID and a live native sidechain port observation.");
      }
      const connection = routingIndex?.sidechainsById.get(connectionId);
      if (!routingIndex || !connection || connection.targetDeviceId !== port.deviceId || productionRouting?.cycleStatus !== "not-detected") {
        throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The saved sidechain connection or its routing could not be resolved.");
      }
      const device = routingIndex.devices.get(port.deviceId)!;
      const plugin = device.plugin === undefined ? null : record(device.plugin);
      if ((device.rendererSelection !== "native" &&
           (device.rendererSelection !== undefined || device.portableDspGraphId !== undefined)) ||
          plugin?.format !== port.format || plugin.pluginId !== port.pluginId) return "device-mismatch";
      if (connection.targetPortId !== port.portId) return "port-mismatch";
      const source = routingIndex.channels.get(requiredString(connection.sourceChannelId));
      if (audioWidth(source?.audioChannels) !== port.channels) return "width-mismatch";
      return connection.enabled ? "matched" : "disabled";
    },
    productionRouting,
    portableDeviceDependencies: Object.freeze(inspectPortableDevices(routingIndex, dspDocument, resourceUseInspections,
      draftTrackFreezes)),
    dspGraphIds: Object.freeze([...dspGraphIds]),
    resourceUses: Object.freeze(resourceUseInspections),
    unboundResources: Object.freeze(unboundResources),
    readMember(path: string) {
      const member = members.get(path);
      if (member === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Member path was not supplied.");
      return member;
    },
    resolveResource(documentPath: string, resourceKind: string, resourceId: string) {
      const data = bindings.get(bindingKey(documentPath, resourceKind, resourceId));
      if (data === undefined) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No explicit package binding for that resource.");
      return data;
    },
  });
}

function declaredPackageContents(manifest: RecordValue) {
  const score = record(manifest.score);
  const packageVersion = requiredString(manifest.packageVersion);
  const scoreVersion = requiredString(score.version);
  if (manifest.packageFormat !== "OSTFP" || score.format !== "OSTF") invalid("Expected an OSTFP manifest and OSTF Score declaration.");
  const profiles = [
    Object.freeze({ role: "score", path: requiredString(score.path), family: "OSTF", version: scoreVersion, sha256: digest(score.sha256) }),
    ...records(manifest.documents).map(entry => Object.freeze({
      role: requiredString(entry.role), path: requiredString(entry.path), family: requiredString(entry.family),
      version: requiredString(entry.version), sha256: digest(entry.sha256),
    })),
  ];
  const assets = records(manifest.assets).map(entry => Object.freeze({
    id: identifier(entry.id), path: requiredString(entry.path), sha256: digest(entry.sha256),
  }));
  return { packageVersion, scoreVersion, profiles, assets };
}

/** Read one uniquely declared Score or companion by its exact stored path and digest. */
export async function readOstfpDocumentBytes(source: Uint8Array, limits: OstfpLimits, path: string) {
  if (typeof path !== "string" || !path) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a document member path.");
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  const members = await readZip(original, limits);
  const manifest = record(parseJson(members.get("manifest.json")!.copyBytes()));
  const { packageVersion, scoreVersion, profiles, assets } = declaredPackageContents(manifest);
  if (!(packageVersion === "1.4.0" && scoreVersion === "5.4.0" ||
        packageVersion === "2.0.0" && scoreVersion === "6.0.0" ||
        packageVersion === "2.0.0-draft.1" && scoreVersion === "6.0.0-draft.1")) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported OSTFP Manifest and Score version pair.");
  }
  const declaration = profiles.find(row => row.path === path);
  if (!declaration) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No document declared at the requested path.");
  const history = records(manifest.history === undefined ? [] : manifest.history);
  const owners = ["mimetype", "manifest.json", ...profiles.map(row => row.path), ...assets.map(row => row.path),
    ...history.map(row => requiredString(row.path))];
  const key = zipPathKey(path);
  if (owners.filter(name => zipPathKey(name) === key).length !== 1) invalid("Ambiguous document member declaration.");
  const member = members.get(path);
  if (!member || (await member.identify()).sha256 !== declaration.sha256) invalid("Missing document or SHA-256 mismatch.");
  return Object.freeze({ scope: "declared-document-bytes" as const, original, packageVersion, scoreVersion, declaration, member });
}

/** Inspect migration input without changing any original package bytes or version. */
export async function inspectOstfpMigrationSource(source: Uint8Array, limits: OstfpLimits) {
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  const members = await readZip(original, limits);
  const manifest = record(parseJson(members.get("manifest.json")!.copyBytes()));
  const { packageVersion, scoreVersion, profiles, assets } = declaredPackageContents(manifest);
  let inspection: OstfpInspection | null = null;
  let packageDiagnostic: Readonly<{ code: string; message: string }> | null = null;
  if (packageVersion === "1.4.0" && scoreVersion === "5.4.0") {
    try {
      inspection = await inspectOstfpMembers(original, members, "5.4.0");
    } catch (error) {
      if (!(error instanceof SdkError) || !["SDK.UNRESOLVED_RESOURCE", "SDK.UNSUPPORTED_FORMAT"].includes(error.diagnostic.code)) throw error;
      packageDiagnostic = error.diagnostic;
    }
  } else {
    packageDiagnostic = Object.freeze({ code: "SDK.UNSUPPORTED_FORMAT", message: "Only the Manifest 1.4.0 and Score 5.4.0 combination is verified." });
  }
  let specialTrackDiagnostic = null;
  let vocalFailure: SdkError | null = null;
  const takeBlockers: { code: string; pointer: string; path: string }[] = [];
  if (inspection) {
    const score = record(parseJson(inspection.score.original.copyBytes()));
    for (const finding of coreTakeMigrationBlockers(score)) takeBlockers.push({ ...finding, path: inspection.scorePath });
    try {
      if (score.specialTracks === undefined) inspectCoreVocalReferences(score);
      else inspectCoreSpecialTrackReferences(score);
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      if (score.specialTracks === undefined) vocalFailure = error;
      else specialTrackDiagnostic = error.diagnostic;
    }
  }
  const blockers = [
    ...takeBlockers,
    ...(inspection && vocalFailure ? [{ code: "vocal-references-unverified", path: inspection.scorePath,
      ...(vocalFailure.pointer === undefined ? {} : { pointer: vocalFailure.pointer }), diagnostic: vocalFailure.diagnostic }] : []),
    ...(packageDiagnostic ? [{ code: "package-inspection-incomplete" }] : []),
    ...(inspection && specialTrackDiagnostic ? [{ code: "special-track-references-unverified", path: inspection.scorePath,
      pointer: "/specialTracks", diagnostic: specialTrackDiagnostic }] : []),
    ...(inspection?.requiredOpaqueDocumentPaths ?? []).map(path => ({ code: "required-opaque-document", path })),
    ...(inspection?.unresolvedExternalAssetIds ?? []).map(id => ({ code: "unresolved-external-asset", id })),
    ...(inspection?.resourceUses ?? []).filter(use => use.status !== "bound").map(use =>
      ({ code: "unresolved-resource-use", path: use.documentPath, id: use.resourceId, pointer: use.sourcePointer })),
    { code: "target-format-not-finalized" },
  ];
  return Object.freeze({
    original, archiveIdentity: await original.identify(), packageVersion, scoreVersion,
    memberPaths: Object.freeze([...members.keys()]), profiles: Object.freeze(profiles), assets: Object.freeze(assets),
    inventoryStatus: inspection === null ? "declared-only" : "manifest-member-bindings",
    packageDiagnostic, specialTrackDiagnostic, inspection, blockers: Object.freeze(blockers.map(item => Object.freeze(item))),
  });
}


/** Report saved Production Audio Take Group selection diagnostics for an OSTFP package. */
export async function validateOstfpAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000) {
  return inspectAudioTakeGroupDiagnostics(await inspectOstfp(source, limits), maxChecks);
}

/** Report saved Production Audio Take Group selection diagnostics for a candidate OSTFP package. */
export async function validateCandidateAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000) {
  return inspectAudioTakeGroupDiagnostics(await inspectNativeOstfpCandidate(source, limits), maxChecks);
}

function inspectAudioTakeGroupDiagnostics(inspection: OstfpInspection<CoreReadVersion>, maxChecks: number) {
  const { playback } = inspection;
  return Object.freeze({
    scope: "ostfp-audio-take-group-selection" as const,
    productionPresent: playback !== null,
    diagnostics: Object.freeze([...(playback?.selectionDiagnostics ?? []),
      ...inspection.inspectAudioVisitOverrideDiagnostics(maxChecks, true)]),
  });
}

export interface OstfpScoreTitleImpact {
  readonly documentPath: string;
  readonly pointer: string;
  readonly targetPath: string;
  readonly kind: "score-digest" | "companion-digest" | "production-digest";
  readonly currentSha256: string;
  readonly resultingSha256?: string;
}

interface OstfpScoreEditPreview<Edit> {
  readonly packageIdentity: Readonly<ArtifactIdentity>;
  readonly scorePath: string;
  readonly scoreEdit: Readonly<Edit>;
  readonly affectedBindings: readonly OstfpScoreTitleImpact[];
  readonly reviewPaths: readonly string[];
  readonly storedZip32ByteLength?: number;
  readonly storedZip32ExceedsLimits?: boolean;
}

export interface OstfpScoreTitleEditPreview extends OstfpScoreEditPreview<CoreTitleEditPreview> {}
export interface OstfpScoreSubtitleEditPreview extends OstfpScoreEditPreview<CoreSubtitleEditPreview> {}

export interface OstfpScoreSubtitlePresenceEditPreview extends OstfpScoreEditPreview<CoreSubtitlePresenceEditPreview> {}

function companionNeedsScoreReview(role: string, document: RecordValue, draftMigration = false, allowAudioModel = false, allowOpaqueHostExtensions = false): boolean {
  if (role === "productionSession") {
    return (!allowAudioModel && document.audioModel !== undefined) ||
      (!allowOpaqueHostExtensions && records(document.hostExtensions === undefined ? [] : document.hostExtensions).length !== 0);
  }
  const needsExtensionReview = (value: RecordValue) =>
    value.extensions !== undefined && (!draftMigration || Object.keys(record(value.extensions)).length !== 0);
  if (role === "expression") {
    if (needsExtensionReview(document)) return true;
    const reports = records(document.reports === undefined ? [] : document.reports);
    return reports.length !== 0 && (!draftMigration || !supportsAuthoredExpressionReports(document, reports));
  }
  if (role === "dsp") {
    return needsExtensionReview(document) ||
      (!draftMigration && records(document.renderAlternatives === undefined ? [] : document.renderAlternatives).length !== 0) ||
      records(document.graphs).some(needsExtensionReview);
  }
  return true;
}

function inspectDraftAudioModel(production: RecordValue, assets: Map<string, RecordValue>, boundBytes: (id: string) => ByteSequence | undefined,
  score: RecordValue, scoreSha256: string, productionPath: string, report?: DraftAudioModelAudit, baseline = false): void {
  const fail = (pointer: string, message: string, code: DiagnosticCode = "SDK.INVALID_MANIFEST"): never => {
    throw new DraftAudioModelError(code, message, productionPath, pointer);
  };
  const subset = (pointer: string, message: string): never => fail(pointer, message, baseline ? "SDK.UNSUPPORTED_FORMAT" : "SDK.INVALID_MANIFEST");
  const audit = (pointer: string, check: () => void, invalidate?: (failure: DraftAudioModelError, blocked: boolean) => void) => {
    try {
      check();
    } catch (error) {
      if (error instanceof BlockedAudioModelDependency) {
        invalidate?.(error.failure, true);
        return;
      }
      if (!(error instanceof SdkError)) throw error;
      const located = error instanceof DraftAudioModelError ? error :
        new DraftAudioModelError(error.diagnostic.code, error.message, productionPath, pointer);
      if (!report) throw located;
      invalidate?.(located, false);
      report.diagnostic(located);
    }
  };
  type Failures = Map<string, DraftAudioModelError>;
  const requireDependency = (invalid: ReadonlyMap<string, DraftAudioModelError>, id: unknown) => {
    const failure = typeof id === "string" ? invalid.get(id) : undefined;
    if (failure) throw new BlockedAudioModelDependency(failure);
  };
  const remember = (invalid: Failures, id: string) => (failure: DraftAudioModelError) => {
    if (!invalid.has(id)) invalid.set(id, failure);
  };
  const checkLineage = (lineage: ReadonlyMap<string, readonly string[]>, failures: Failures, pointer: string, message: string,
    renderOnlyFailures?: Failures) => {
    const children = new Map<string, string[]>();
    for (const [id, parents] of lineage) for (const parent of parents) {
      const list = children.get(parent) ?? [];
      list.push(id);
      children.set(parent, list);
    }
    const propagate = (rejected: Failures) => {
      const unavailable = [...rejected.keys()];
      for (let i = 0; i < unavailable.length; i++) {
        const parent = unavailable[i]!;
        for (const child of children.get(parent) ?? []) {
          if (rejected.has(child)) continue;
          rejected.set(child, rejected.get(parent)!);
          unavailable.push(child);
        }
      }
    };
    propagate(failures);
    if (renderOnlyFailures) propagate(renderOnlyFailures);
    const pending = new Map([...lineage].filter(([id]) => !failures.has(id)).map(([id, parents]) => [id, parents.length]));
    const ready = [...pending].filter(([, count]) => count === 0).map(([id]) => id);
    for (let i = 0; i < ready.length; i++) for (const child of children.get(ready[i]!) ?? []) {
      const previous = pending.get(child);
      if (previous === undefined) continue;
      pending.set(child, previous - 1);
      if (previous === 1) ready.push(child);
    }
    if (ready.length !== pending.size) {
      const failure = new DraftAudioModelError("SDK.INVALID_MANIFEST", message, productionPath, pointer);
      if (!report) throw failure;
      report.diagnostic(failure);
      for (const [id, count] of pending) if (count > 0) failures.set(id, failure);
    }
  };
  const predecessorIds = (value: unknown, entries: ReadonlyMap<string, unknown>, pointer: string, minimum: number) => {
    if (value === undefined) return [];
    if (!Array.isArray(value) || value.length < minimum || new Set(value).size !== value.length) {
      return fail(pointer, "Invalid Audio Model supersession list.");
    }
    return value.map((item, i) => {
      const id = identifier(item);
      if (!entries.has(id)) fail(`${pointer}/${i}`, "Missing Audio Model supersession predecessor.", "SDK.UNRESOLVED_RESOURCE");
      return id;
    });
  };
  const isBound = (id: string) => boundBytes(id) !== undefined;
  const model = closed(production.audioModel, "Draft Audio Model", "id profileVersion sources",
    "analyses hypotheses objects representations decompositions editPlans renders processors requirements extensions");
  identifier(model.id);
  if (model.profileVersion !== "1.0.0") {
    fail("/audioModel/profileVersion", "Unsupported Audio Model profile version.", "SDK.UNSUPPORTED_FORMAT");
  }
  const sources = new Map<string, { frames: number; channels: number }>();
  const invalidSources: Failures = new Map();
  const sourcePositions = new Map<string, number>();
  const lineage = new Map<string, string[]>();
  const sourceRows = records(model.sources);
  if (!sourceRows.length) invalid("Draft Audio Model requires a source.");
  for (const [sourceIndex, source] of sourceRows.entries()) {
    const pointer = `/audioModel/sources/${sourceIndex}`;
    const id = identifier(source.id);
    if (sourcePositions.has(id)) fail(pointer + "/id", "Duplicate Audio Model source ID.");
    sourcePositions.set(id, sourceIndex);
    audit(pointer, () => {
      closed(source, "Audio Model source", "id assetId assetSha256 role decoding", "decoder originalAssetId channelLabels derivedFromSourceIds extensions");
      const assetId = identifier(source.assetId);
      const asset = assets.get(assetId);
      if (!asset || asset.purpose !== "audioSource" || !isBound(assetId)) {
        return fail(pointer + "/assetId", `Unbound Audio Model source: ${id}.`, "SDK.UNRESOLVED_RESOURCE");
      }
      if (digest(source.assetSha256) !== asset.sha256) fail(pointer + "/assetSha256", `Audio Model source digest mismatch: ${id}.`, "SDK.STALE_ARTIFACT");
      if (!integerIn(asset.frameCount, 1, Number.MAX_SAFE_INTEGER) || !integerIn(asset.audioChannels, 1, 2) ||
          !integerIn(asset.sampleRateHz, 1, 768000) || !["original", "analysis-proxy", "separated", "residual", "rendered", "generated"].includes(requiredString(source.role)) ||
          !["pcm-container", "specified-decoder"].includes(requiredString(source.decoding))) invalid("Invalid Audio Model source.");
      if (source.decoding === "specified-decoder") {
        const decoder = record(source.decoder);
        if (!/^[A-Za-z0-9][A-Za-z0-9._:/-]+$(?![\s\S])/u.test(requiredString(decoder.id))) invalid("Invalid Audio Model decoder identity.");
        requiredString(decoder.version);
      }
      if (source.originalAssetId !== undefined && !isBound(identifier(source.originalAssetId))) {
        fail(pointer + "/originalAssetId", "Unbound Audio Model original asset.", "SDK.UNRESOLVED_RESOURCE");
      }
      if (source.channelLabels !== undefined && (!Array.isArray(source.channelLabels) || source.channelLabels.length !== asset.audioChannels ||
          source.channelLabels.some(label => typeof label !== "string" || !label))) invalid("Audio Model channel labels disagree with source channels.");
      const parents = source.derivedFromSourceIds === undefined ? [] : source.derivedFromSourceIds;
      if (!Array.isArray(parents) || (source.derivedFromSourceIds !== undefined && !parents.length) || new Set(parents).size !== parents.length) invalid("Invalid Audio Model source lineage.");
      lineage.set(id, parents.map(identifier));
      sources.set(id, { frames: asset.frameCount, channels: asset.audioChannels });
    }, remember(invalidSources, id));
  }
  for (const [id, parents] of lineage) for (const [parentIndex, parent] of parents.entries()) {
    const pointer = `/audioModel/sources/${sourcePositions.get(id)}/derivedFromSourceIds/${parentIndex}`;
    if (!sourcePositions.has(parent) && !invalidSources.has(id)) {
      audit(pointer, () => fail(pointer, "Missing Audio Model source parent."), remember(invalidSources, id));
    }
  }
  checkLineage(lineage, invalidSources, "/audioModel/sources", "Cyclic Audio Model source lineage.");
  for (const id of invalidSources.keys()) sources.delete(id);
  const range = (value: unknown, pointer = "/audioModel") => {
    const row = closed(value, "Audio Model range", "sourceId startFrame frameCount", "channels extensions");
    requireDependency(invalidSources, row.sourceId);
    const source = sources.get(identifier(row.sourceId));
    if (!source) return fail(pointer + "/sourceId", "Missing Audio Model range source.", "SDK.UNRESOLVED_RESOURCE");
    if (!integerIn(row.startFrame, 0, source.frames - 1)) return fail(pointer + "/startFrame", "Audio Model range exceeds its source.");
    if (!integerIn(row.frameCount, 1, source.frames - row.startFrame)) fail(pointer + "/frameCount", "Audio Model range exceeds its source.");
    if (row.channels !== undefined && (!Array.isArray(row.channels) || !row.channels.length || new Set(row.channels).size !== row.channels.length ||
        row.channels.some(channel => !integerIn(channel, 0, source.channels - 1)))) fail(pointer + "/channels", "Audio Model range exceeds its source.");
    return row as RecordValue & { sourceId: string; startFrame: number; frameCount: number };
  };
  const index = (value: unknown, name: string) => {
    const entries = new Map<string, RecordValue>();
    for (const row of records(value === undefined ? [] : value)) {
      const id = identifier(row.id);
      if (entries.has(id)) invalid(`Duplicate Audio Model ${name} ID.`);
      entries.set(id, row);
    }
    return entries;
  };
  const references = (value: unknown, entries: ReadonlyMap<string, unknown>, name: string, minimum = 0) => {
    if (!Array.isArray(value) || value.length < minimum || new Set(value).size !== value.length) invalid(`Invalid Audio Model ${name} list.`);
    return value.map(item => {
      const id = identifier(item);
      if (!entries.has(id)) throw new SdkError("SDK.UNRESOLVED_RESOURCE", `Missing Audio Model ${name}: ${id}.`);
      return id;
    });
  };
  const checkEngine = (value: unknown) => {
    const engine = closed(value, "Audio Model engine", "id version",
      "modelId modelVersion modelSha256 configurationSha256 configurationAssetId seed extensions");
    if (!/^[A-Za-z0-9][A-Za-z0-9._:/-]+$(?![\s\S])/u.test(requiredString(engine.id))) invalid("Invalid Audio Model engine ID.");
    requiredString(engine.version);
    for (const field of ["modelId", "modelVersion"]) if (engine[field] !== undefined) requiredString(engine[field]);
    if (engine.modelSha256 !== undefined) digest(engine.modelSha256);
    if (engine.seed !== undefined && !integerIn(engine.seed, 0, Number.MAX_SAFE_INTEGER)) invalid("Invalid Audio Model engine seed.");
    const configurationSha = engine.configurationSha256 === undefined ? undefined : digest(engine.configurationSha256);
    if (engine.configurationAssetId === undefined) return undefined;
    const id = identifier(engine.configurationAssetId);
    if (!isBound(id)) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Unbound Audio Model engine configuration.");
    if (configurationSha !== undefined && configurationSha !== assets.get(id)?.sha256) {
      throw new SdkError("SDK.STALE_ARTIFACT", "Audio Model engine configuration digest mismatch.");
    }
    return id;
  };
  const checkFeature = (value: unknown) => {
    const feature = requiredString(value);
    if (!/[.:/]/u.test(feature)) invalid("Audio Model feature requires a namespace.");
    return feature;
  };
  const actions = ["read", "preserve", "edit", "render", "export"];
  const domains = ["monophonic", "single-instrument-polyphonic", "multi-instrument-mixture", "unpitched"];
  const enumList = (value: unknown, allowed: readonly string[]) => {
    if (!Array.isArray(value) || !value.length || new Set(value).size !== value.length ||
        value.some(item => typeof item !== "string" || !allowed.includes(item))) invalid("Invalid Audio Model capability enumeration.");
    return value as string[];
  };
  const readable = new Set(["audio.sources", "audio.analysis", "audio.objects", "audio.curves", "audio.stftMask", "audio.decomposition",
    "audio.pitch", "audio.gain", "audio.formant", "audio.warp", "audio.replace", "audio.reverse"]);
  const inspectRequirements = (value: unknown) => {
    for (const requirement of records(value === undefined ? [] : value)) {
      closed(requirement, "Audio Model capability requirement", "feature version actions onUnsupported");
      const feature = checkFeature(requirement.feature), version = requiredString(requirement.version);
      const requiredActions = enumList(requirement.actions, actions);
      const policy = requiredString(requirement.onUnsupported);
      if (!["reject", "preserve", "renderedFallback"].includes(policy)) invalid("Invalid Audio Model capability policy.");
      if (requiredActions.includes("read") && (version !== "1.0.0" || !readable.has(feature)) && policy !== "preserve") {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", `Unsupported Audio Model read capability: ${feature} @ ${version}.`);
      }
    }
  };
  inspectRequirements(model.requirements);
  for (const processor of records(model.processors === undefined ? [] : model.processors)) {
    closed(processor, "Audio Model processor", "engine features", "extensions");
    checkEngine(processor.engine);
    const features = records(processor.features);
    if (!features.length) invalid("Audio Model processor has no features.");
    for (const feature of features) {
      closed(feature, "Audio Model processor feature", "feature version actions materialDomains", "extensions");
      checkFeature(feature.feature);
      requiredString(feature.version);
      enumList(feature.actions, actions);
      enumList(feature.materialDomains, domains);
    }
  }
  const sourceRowsById = index(model.sources, "source");
  const sampleRate = (sourceId: string) => assets.get(identifier(sourceRowsById.get(sourceId)!.assetId))!.sampleRateHz;
  const proxyRational = (value: unknown, minimum: number, pointer: string) => {
    const { numerator, denominator } = closed(value, "Audio Model proxy rational", "numerator denominator", "");
    if (!integerIn(numerator, minimum, Number.MAX_SAFE_INTEGER) ||
        !integerIn(denominator, 1, Number.MAX_SAFE_INTEGER)) return fail(pointer, "Invalid Audio Model proxy rational.");
    const n = BigInt(numerator), d = BigInt(denominator);
    const reduced = frameFraction(n, d)!;
    if (reduced[1] !== d) fail(pointer, "Unreduced Audio Model proxy rational.");
    return reduced;
  };
  const analyses = index(model.analyses, "analysis"), hypotheses = index(model.hypotheses, "hypothesis");
  const analysisConfigurations = new Map<string, string>();
  const analysisSources = new Map<string, Set<string>>();
  const invalidAnalyses: Failures = new Map();
  const invalidAnalysisProxies: Failures = new Map();
  const analysisLineage = new Map<string, string[]>();
  for (const [analysisIndex, analysis] of Array.from(analyses.values()).entries()) {
    const id = identifier(analysis.id);
    audit(`/audioModel/analyses/${analysisIndex}`, () => {
      analysisLineage.set(id, predecessorIds(analysis.supersedesAnalysisIds, analyses,
        `/audioModel/analyses/${analysisIndex}/supersedesAnalysisIds`, 0));
      const inputs = records(analysis.inputs);
      const configuration = checkEngine(analysis.engine);
      if (configuration !== undefined) analysisConfigurations.set(identifier(analysis.id), configuration);
      if (!inputs.length || !Array.isArray(analysis.tasks) || !analysis.tasks.length || new Set(analysis.tasks).size !== analysis.tasks.length ||
          !["complete", "partial", "failed"].includes(requiredString(analysis.status))) invalid("Invalid Audio Model analysis.");
      const dependencies = new Set(inputs.map((input, i) => range(input, `/audioModel/analyses/${analysisIndex}/inputs/${i}`).sourceId));
      for (const [proxyIndex, value] of records(analysis.proxyMaps === undefined ? [] : analysis.proxyMaps).entries()) {
        const pointer = `/audioModel/analyses/${analysisIndex}/proxyMaps/${proxyIndex}`;
        audit(pointer, () => {
          const row = closed(value, "Audio Model proxy map",
            "proxySourceId originalSourceId originalOffsetFrames originalFramesPerProxyFrame channelMatrix", "extensions");
          const proxyId = identifier(row.proxySourceId), originalId = identifier(row.originalSourceId);
          requireDependency(invalidSources, proxyId);
          requireDependency(invalidSources, originalId);
          const proxy = sources.get(proxyId), original = sources.get(originalId);
          if (!proxy || !original) return fail(pointer + (proxy ? "/originalSourceId" : "/proxySourceId"), "Missing Audio Model proxy source.", "SDK.UNRESOLVED_RESOURCE");
          if (sourceRowsById.get(proxyId)!.role !== "analysis-proxy") {
            fail(pointer + "/proxySourceId", "Incoherent Audio Model proxy lineage.");
          }
          if (!lineage.get(proxyId)!.includes(originalId)) subset(pointer + "/originalSourceId", "Audio Model proxy needs a direct original-source parent for this check.");
          const [offsetN, offsetD] = proxyRational(row.originalOffsetFrames, 0, pointer + "/originalOffsetFrames");
          const [slopeN, slopeD] = proxyRational(row.originalFramesPerProxyFrame, 1, pointer + "/originalFramesPerProxyFrame");
          const last = offsetN * slopeD + BigInt(proxy.frames - 1) * slopeN * offsetD;
          if (last >= BigInt(original.frames) * offsetD * slopeD) subset(pointer, "Audio Model proxy map exceeds original source.");
          const matrix = row.channelMatrix;
          if (!Array.isArray(matrix) || matrix.length !== proxy.channels || matrix.some(channel =>
            !Array.isArray(channel) || channel.length !== original.channels ||
            channel.some(coefficient => typeof coefficient !== "number" || !Number.isFinite(coefficient)))) {
            fail(pointer + "/channelMatrix", "Invalid Audio Model proxy channel matrix.");
          }
          dependencies.add(proxyId);
          dependencies.add(originalId);
        }, remember(invalidAnalysisProxies, id));
      }
      analysisSources.set(identifier(analysis.id), dependencies);
    }, remember(invalidAnalyses, id));
  }
  checkLineage(analysisLineage, invalidAnalyses, "/audioModel/analyses", "Cyclic Audio Model analysis supersession.", invalidAnalysisProxies);
  const selected = new Set<string>();
  for (const hypothesis of hypotheses.values()) {
    const analysisId = identifier(hypothesis.analysisId);
    if (!analyses.has(analysisId)) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model hypothesis analysis.");
    const key = JSON.stringify([analysisId, identifier(hypothesis.groupId)]);
    if (typeof hypothesis.selected !== "boolean" || !["engine", "user"].includes(requiredString(hypothesis.selectionAuthority)) ||
        (hypothesis.selected && selected.has(key))) invalid("Invalid Audio Model hypothesis selection.");
    if (hypothesis.selected) selected.add(key);
  }
  const musicalObjects = new Set(records(score.musicalModel === undefined ? [] : record(score.musicalModel).objects).map(row => identifier(row.id)));
  const objects = new Map<string, RecordValue>();
  const invalidObjects: Failures = new Map();
  const declaredObjects = index(model.objects, "object");
  const objectLineage = new Map<string, string[]>();
  let resolveRelatedEntity: ReturnType<typeof createDraftEntityResolver> | undefined;
  for (const [objectIndex, [id, object]] of Array.from(declaredObjects).entries()) {
    const pointer = `/audioModel/objects/${objectIndex}`;
    audit(pointer, () => {
      closed(object, "Draft Audio object", "id kind sourceRange provenance isolation",
        "analysisId hypothesisId musicalObjectId relatedEntities pitch instrument confidence parentObjectIds supersedesObjectIds label extensions");
      if (!["mixture", "stem", "note", "percussion", "transient", "noise", "reverberation", "unknown"].includes(requiredString(object.kind)) ||
          !["observed", "estimated", "authored", "generated"].includes(requiredString(object.provenance)) ||
          !["not-separated", "estimated", "recorded-isolated", "generated"].includes(requiredString(object.isolation))) invalid("Invalid Audio Model object declaration.");
      if (object.provenance === "estimated" || object.analysisId !== undefined || object.hypothesisId !== undefined) {
        const analysis = analyses.get(identifier(object.analysisId));
        const hypothesis = hypotheses.get(identifier(object.hypothesisId));
        requireDependency(invalidAnalyses, object.analysisId);
        if (!analysis || !hypothesis || hypothesis.analysisId !== object.analysisId) invalid("Audio Model object analysis and hypothesis disagree.");
      }
      if (object.musicalObjectId !== undefined && !musicalObjects.has(identifier(object.musicalObjectId))) invalid("Missing Musical Model object.");
      range(object.sourceRange, pointer + "/sourceRange");
      for (const [i, related] of records(object.relatedEntities === undefined ? [] : object.relatedEntities).entries()) {
        const itemPath = `${pointer}/relatedEntities/${i}`;
        try {
          resolveRelatedEntity ??= createDraftEntityResolver(score, production, true);
          resolveRelatedEntity(related, itemPath);
        } catch (error) {
          if (!(error instanceof SdkError)) throw error;
          fail(itemPath, error.message, error.diagnostic.code);
        }
      }
      const parents = new Set<string>();
      for (const field of ["parentObjectIds", "supersedesObjectIds"]) {
        const list = object[field];
        if (list === undefined) continue;
        if (!Array.isArray(list) || !list.length || new Set(list).size !== list.length) {
          return fail(`${pointer}/${field}`, "Invalid Audio Model object lineage list.");
        }
        for (const [i, value] of list.entries()) {
          const target = identifier(value);
          if (!declaredObjects.has(target)) fail(`${pointer}/${field}/${i}`, "Missing Audio Model object predecessor.", "SDK.UNRESOLVED_RESOURCE");
          parents.add(target);
        }
      }
      objectLineage.set(id, [...parents]);
      objects.set(id, object);
    }, remember(invalidObjects, id));
  }
  checkLineage(objectLineage, invalidObjects, "/audioModel/objects", "Cyclic Audio Model object lineage.");
  for (const id of invalidObjects.keys()) objects.delete(id);
  const representations = new Map<string, RecordValue>();
  const invalidRepresentations: Failures = new Map();
  const representationFields = new Map([["waveform", "waveform"], ["curve", "curve"], ["stft-mask", "assetId stft"],
    ["opaque", "assetId mediaType formatId formatVersion"]]);
  const inspectedPayloads = new Set<string>();
  const inspectPayload = (reference: unknown, byteCount: bigint, width: number, mask: boolean, pointer: string) => {
    let id: string;
    try {
      id = identifier(reference);
    } catch (error) {
      if (!(error instanceof SdkError)) throw error;
      return fail(pointer, error.message, error.diagnostic.code);
    }
    const bytes = boundBytes(id);
    if (!bytes) return fail(pointer, "Missing Audio Model STFT payload.", "SDK.UNRESOLVED_RESOURCE");
    if (BigInt(bytes.byteLength) !== byteCount) fail(pointer, "Audio Model STFT payload byte length mismatch.");
    const key = JSON.stringify([id, width, mask]);
    if (inspectedPayloads.has(key)) return;
    const data = bytes.copyBytes(), view = new DataView(data.buffer, data.byteOffset, data.byteLength);
    for (let offset = 0; offset < view.byteLength; offset += width) {
      const value = width === 4 ? view.getFloat32(offset, true) : view.getFloat64(offset, true);
      if (!Number.isFinite(value) || (mask && (value < 0 || value > 1))) fail(pointer, "Invalid Audio Model STFT coefficient.");
    }
    inspectedPayloads.add(key);
  };
  for (const [representationIndex, [id, representation]] of Array.from(index(model.representations, "representation")).entries()) {
    const pointer = `/audioModel/representations/${representationIndex}`;
    audit(pointer, () => {
      requireDependency(invalidObjects, representation.objectId);
      const kind = requiredString(representation.kind), fields = representationFields.get(kind);
      if (fields === undefined) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported draft Audio representation.");
      closed(representation, "Draft Audio representation", `id objectId kind ${fields}`, "engine requirements extensions");
      inspectRequirements(representation.requirements);
      if (representation.engine !== undefined) checkEngine(representation.engine);
      if (!objects.has(identifier(representation.objectId))) invalid("Invalid Audio Model representation object or ID.");
      if (kind === "waveform") range(representation.waveform, pointer + "/waveform");
      if (kind === "opaque") {
        const id = identifier(representation.assetId), mediaType = requiredString(representation.mediaType);
        requiredString(representation.formatId);
        requiredString(representation.formatVersion);
        if (!isBound(id)) fail(pointer + "/assetId", "Missing opaque Audio Model payload.", "SDK.UNRESOLVED_RESOURCE");
        const declaredType = assets.get(id)?.mediaType;
        if (declaredType !== undefined && declaredType !== mediaType) invalid("Opaque Audio Model payload media type mismatch.");
      }
      if (kind === "curve") {
        const curve = closed(representation.curve, "Audio Model curve", "sourceId unit interpolation outside points", "extensions");
        requireDependency(invalidSources, curve.sourceId);
        const source = sources.get(identifier(curve.sourceId));
        if (!source) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model curve source.");
        const unit = requiredString(curve.unit), points = records(curve.points);
        if (!["hertz", "cents-offset", "decibels", "linear-gain", "ratio"].includes(unit) || !points.length ||
            !["step", "linear"].includes(requiredString(curve.interpolation)) ||
            !["undefined", "hold"].includes(requiredString(curve.outside))) invalid("Invalid Audio Model curve declaration.");
        let previous = -1;
        for (const point of points) {
          closed(point, "Audio Model curve point", "frame value", "extensions");
          const value = point.value;
          if (!integerIn(point.frame, previous + 1, source.frames) ||
              (value !== null && (typeof value !== "number" || !Number.isFinite(value) ||
                (unit === "hertz" && value <= 0) || (["linear-gain", "ratio"].includes(unit) && value < 0)))) {
            invalid("Invalid Audio Model curve point.");
          }
          previous = point.frame;
        }
      }
      if (kind === "stft-mask") {
        const stft = closed(representation.stft, "Audio Model STFT",
          "sourceId startFrame frameCount fftSize hopFrames window windowPeriodic normalization centering padding sidedness dtype axisOrder dimensions",
          "windowAssetId extensions");
        const span = range({ sourceId: stft.sourceId, startFrame: stft.startFrame, frameCount: stft.frameCount }, pointer + "/stft");
        const fft = stft.fftSize, hop = stft.hopFrames;
        if (!integerIn(fft, 2, 16777216) || !integerIn(hop, 1, 16777216) || typeof stft.windowPeriodic !== "boolean" ||
            !["hann", "hamming", "rectangular", "asset"].includes(requiredString(stft.window)) ||
            !["unitary", "forward", "inverse"].includes(requiredString(stft.normalization)) ||
            !["left", "center"].includes(requiredString(stft.centering)) || !["zero", "reflect", "none"].includes(requiredString(stft.padding)) ||
            !["one-sided", "two-sided"].includes(requiredString(stft.sidedness)) || !["float32le", "float64le"].includes(requiredString(stft.dtype)) ||
            !Array.isArray(stft.axisOrder) || stft.axisOrder.length !== 3 || stft.axisOrder.some((axis, i) => axis !== ["channel", "time", "frequency"][i])) {
          invalid("Invalid Audio Model STFT declaration.");
        }
        const length = BigInt(span.frameCount), hopSize = BigInt(hop), left = stft.centering === "center" ? BigInt(Math.floor(fft / 2)) : 0n;
        const first = stft.padding === "none" ? (left + hopSize - 1n) / hopSize : 0n;
        const lastOrigin = stft.padding === "none" ? length + left - BigInt(fft) : length - 1n;
        const frames = lastOrigin < 0n ? 0n : lastOrigin / hopSize - first + 1n;
        const bins = stft.sidedness === "one-sided" ? Math.floor(fft / 2) + 1 : fft;
        const channels = sources.get(span.sourceId)!.channels, dims = stft.dimensions;
        if (frames < 1n || !Array.isArray(dims) || dims.length !== 3 || dims[0] !== channels || dims[1] !== Number(frames) || dims[2] !== bins) {
          invalid("Audio Model STFT dimensions disagree with transform.");
        }
        const width = stft.dtype === "float32le" ? 4 : 8;
        const invalidate = remember(invalidRepresentations, id);
        const maskPointer = pointer + "/assetId", windowPointer = pointer + "/stft/windowAssetId";
        audit(maskPointer, () => inspectPayload(representation.assetId,
          BigInt(channels) * frames * BigInt(bins * width), width, true, maskPointer), invalidate);
        audit(windowPointer, () => {
          if (stft.window === "asset") {
            if (stft.windowAssetId === undefined) fail(windowPointer, "Audio Model STFT asset window requires a windowAssetId.");
            inspectPayload(stft.windowAssetId, BigInt(fft * 8), 8, false, windowPointer);
          } else if (stft.windowAssetId !== undefined) {
            fail(windowPointer, "Audio Model STFT window asset has no role.");
          }
        }, invalidate);
        if (invalidRepresentations.has(id)) return;
      }
      representations.set(id, representation);
    }, remember(invalidRepresentations, id));
  }
  for (const [decompositionIndex, decomposition] of Array.from(index(model.decompositions, "decomposition").values()).entries()) {
    const pointer = `/audioModel/decompositions/${decompositionIndex}`;
    audit(pointer, () => {
      closed(decomposition, "Audio Model decomposition", "id analysisId hypothesisId input components mixing reconstruction",
        "processAssetId evidence extensions");
      const analysisId = identifier(decomposition.analysisId), hypothesis = hypotheses.get(identifier(decomposition.hypothesisId));
    requireDependency(invalidAnalyses, analysisId);
      if (!analyses.has(analysisId) || !hypothesis) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model decomposition interpretation.");
      if (hypothesis.analysisId !== analysisId) invalid("Audio Model decomposition hypothesis belongs to another analysis.");
      const input = range(decomposition.input, pointer + "/input"), components = records(decomposition.components);
      const channelCount = (span: ReturnType<typeof range>) => Array.isArray(span.channels) ? span.channels.length : sources.get(span.sourceId)!.channels;
      const mixtureChannels = channelCount(input);
      const mixing = requiredString(decomposition.mixing), reconstruction = requiredString(decomposition.reconstruction);
      if (!["linear-sum", "nonlinear-process", "unknown"].includes(mixing) ||
          !["unknown", "approximate", "sample-consistent"].includes(reconstruction) || !components.length) {
        invalid("Invalid Audio Model decomposition declaration.");
      }
      if (mixing === "nonlinear-process" || decomposition.processAssetId !== undefined) {
        if (!isBound(identifier(decomposition.processAssetId))) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model decomposition process asset.");
      }
      if (reconstruction === "sample-consistent" && (mixing !== "linear-sum" || decomposition.evidence === undefined)) {
        fail(pointer + (mixing !== "linear-sum" ? "/mixing" : "/evidence"), "Audio Model sample-consistent reconstruction requires linear summation and evidence.");
      }
      if (decomposition.evidence !== undefined) {
        const evidence = closed(decomposition.evidence, "Audio Model reconstruction evidence",
          "domain maxAbsoluteError comparedFrames method", "extensions");
        requiredString(evidence.method);
        if (evidence.domain !== "normalized-decoded-pcm" || typeof evidence.maxAbsoluteError !== "number" ||
            !Number.isFinite(evidence.maxAbsoluteError) || evidence.maxAbsoluteError < 0) {
          fail(pointer + "/evidence", "Invalid Audio Model reconstruction evidence.");
        }
        if (!integerIn(evidence.comparedFrames, 1, Number.MAX_SAFE_INTEGER) ||
            (reconstruction === "sample-consistent" && evidence.comparedFrames !== input.frameCount)) {
          fail(pointer + "/evidence/comparedFrames", "Invalid Audio Model reconstruction evidence.");
        }
      }
      let hasResidual = false;
      for (const [componentIndex, component] of components.entries()) {
        const componentPointer = `${pointer}/components/${componentIndex}`;
        closed(component, "Audio Model decomposition component", "objectId representationId role gainLinear delayFrames", "channelMatrix extensions");
        const objectId = identifier(component.objectId), representation = representations.get(identifier(component.representationId));
      requireDependency(invalidObjects, objectId);
      requireDependency(invalidRepresentations, component.representationId);
        if (!objects.has(objectId) || !representation) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model decomposition component reference.");
        if (representation.kind !== "waveform" || representation.objectId !== objectId ||
            (component.role !== "signal" && component.role !== "residual") ||
            typeof component.gainLinear !== "number" || !Number.isFinite(component.gainLinear) ||
            !integerIn(component.delayFrames, -Number.MAX_SAFE_INTEGER, Number.MAX_SAFE_INTEGER)) {
          invalid("Invalid Audio Model decomposition component.");
        }
        if (component.role === "residual") {
          if (hasResidual) fail(componentPointer + "/role", "Audio Model decomposition has multiple residuals.");
          hasResidual = true;
        }
        const waveform = range(representation.waveform);
        if (sampleRate(waveform.sourceId) !== sampleRate(input.sourceId)) invalid("Audio Model decomposition sample rate mismatch.");
        const componentChannels = channelCount(waveform), matrix = component.channelMatrix;
        if (matrix === undefined ? mixtureChannels !== componentChannels :
            !Array.isArray(matrix) || matrix.length !== mixtureChannels || matrix.some(row =>
              !Array.isArray(row) || row.length !== componentChannels ||
              row.some(coefficient => typeof coefficient !== "number" || !Number.isFinite(coefficient)))) {
          fail(componentPointer + "/channelMatrix", "Invalid Audio Model decomposition channel matrix.");
        }
      }
    });
  }
  const plans = index(model.editPlans, "edit plan"), renders = index(model.renders, "render");
  const dependencies = new Map<string, Set<string>>();
  const planConfigurations = new Map<string, Set<string>>();
  const unresolvedPlans = new Set<string>();
  const invalidPlans: Failures = new Map();
  const planLineage = new Map<string, string[]>();
  const operationParameters = new Map([["gain", "gainDb"], ["pitch-shift", "cents"], ["formant-shift", "cents"],
    ["reverse", ""], ["time-warp", "anchors pitchPolicy"], ["replace", "replacementRepresentationId"],
    ["pitch-curve", "curveRepresentationId"], ["gain-curve", "curveRepresentationId"], ["spectral-mask", "maskRepresentationId"],
    ["engine-operation", "feature parametersAssetId engine"]]);
  for (const [planIndex, [id, plan]] of Array.from(plans).entries()) {
    audit(`/audioModel/editPlans/${planIndex}`, () => {
      let unresolved = new Set<string>();
      if (plan.state === "unresolved") {
        if (!Array.isArray(plan.unresolvedObjectIds) || !plan.unresolvedObjectIds.length) invalid("Missing unresolved Audio Model object IDs.");
        unresolved = new Set(plan.unresolvedObjectIds.map(identifier));
        if (unresolved.size !== plan.unresolvedObjectIds.length) invalid("Duplicate unresolved Audio Model object ID.");
        unresolvedPlans.add(id);
      } else if (plan.state !== "ready" || plan.unresolvedObjectIds !== undefined) invalid("Invalid Audio Model plan state.");
      inspectRequirements(plan.requirements);
      planLineage.set(id, predecessorIds(plan.supersedesPlanIds, plans, `/audioModel/editPlans/${planIndex}/supersedesPlanIds`, 1));
      if (Array.isArray(plan.inputSourceIds)) for (const sourceId of plan.inputSourceIds) requireDependency(invalidSources, sourceId);
      const sourceIds = new Set(references(plan.inputSourceIds, sources, "plan source", 1));
      const analysisIds = new Set(references(plan.analysisIds, analyses, "plan analysis"));
      const configurations = new Set<string>();
      for (const analysisId of analysisIds) {
        requireDependency(invalidAnalyses, analysisId);
        const proxyFailure = invalidAnalysisProxies.get(analysisId);
        if (proxyFailure) remember(invalidPlans, id)(proxyFailure);
        for (const sourceId of analysisSources.get(analysisId)!) sourceIds.add(sourceId);
        const configuration = analysisConfigurations.get(analysisId);
        if (configuration !== undefined) configurations.add(configuration);
      }
      const hypothesisIds = new Set(references(plan.hypothesisIds, hypotheses, "plan hypothesis"));
      for (const hypothesisId of hypothesisIds) {
        if (!analysisIds.has(hypotheses.get(hypothesisId)!.analysisId as string)) invalid("Audio edit plan does not pin the hypothesis analysis.");
      }
      const operationIds = new Set<string>(), timeTargets = new Set<string>();
      const objectRange = (id: string) => {
        requireDependency(invalidObjects, id);
        const object = objects.get(id);
        if (!object) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Model operation object.");
        if (object.hypothesisId !== undefined && !hypothesisIds.has(identifier(object.hypothesisId))) {
          invalid("Audio edit plan does not pin the operation object hypothesis.");
        }
        const operand = range(object.sourceRange);
        sourceIds.add(operand.sourceId);
        return operand;
      };
      for (const [operationIndex, operation] of records(plan.operations).entries()) {
        const pointer = `/audioModel/editPlans/${planIndex}/operations/${operationIndex}`;
        audit(pointer, () => {
          const kind = requiredString(operation.kind), parameter = operationParameters.get(kind);
          if (parameter === undefined) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unsupported draft Audio Model edit operation.");
          closed(operation, "Audio Model operation", `id kind targetObjectId coordinateSpace ${parameter}`.trimEnd(),
            kind === "pitch-curve" ? "extensions pitchIntent" : "extensions");
          const operationId = identifier(operation.id), targetId = identifier(operation.targetObjectId);
          requireDependency(invalidObjects, targetId);
          if (operationIds.has(operationId) || operation.coordinateSpace !== "original-source-frames") invalid("Invalid Audio Model operation identity or coordinates.");
          operationIds.add(operationId);
          if (!unresolved.has(targetId) && !objects.has(targetId)) fail(pointer + "/targetObjectId", "Missing Audio Model operation object.", "SDK.UNRESOLVED_RESOURCE");
          const target = objects.has(targetId) ? objectRange(targetId) : undefined;
          if (kind === "engine-operation") {
            checkFeature(operation.feature);
            const parameterAsset = identifier(operation.parametersAssetId);
            if (!isBound(parameterAsset)) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Unbound Audio Model operation parameters.");
            configurations.add(parameterAsset);
            const configuration = checkEngine(operation.engine);
            if (configuration !== undefined) configurations.add(configuration);
          }
          if (kind === "pitch-curve" || kind === "gain-curve" || kind === "spectral-mask") {
            requireDependency(invalidRepresentations, operation[parameter]);
            const operand = representations.get(identifier(operation[parameter]));
            if (!operand) return fail(pointer + "/" + parameter, "Missing Audio Model operation representation.", "SDK.UNRESOLVED_RESOURCE");
            objectRange(identifier(operand.objectId));
            const configuration = operand.engine === undefined ? undefined : checkEngine(operand.engine);
            if (configuration !== undefined) configurations.add(configuration);
            if (kind === "spectral-mask") {
              if (operand.kind !== "stft-mask") invalid("Audio Model spectral-mask needs an STFT mask.");
              const stft = record(operand.stft);
              if (target && (stft.sourceId !== target.sourceId || stft.startFrame !== target.startFrame || stft.frameCount !== target.frameCount)) {
                fail(pointer + "/" + parameter, "Audio Model STFT mask does not match target range.");
              }
              configurations.add(identifier(operand.assetId));
              if (stft.windowAssetId !== undefined) configurations.add(identifier(stft.windowAssetId));
            } else {
              if (operand.kind !== "curve") invalid("Audio Model curve operation needs a curve.");
              const curve = record(operand.curve);
              if ((target && curve.sourceId !== target.sourceId) || (kind === "gain-curve" ? curve.unit !== "decibels" :
                  curve.unit !== "hertz" && curve.unit !== "cents-offset")) fail(pointer + "/" + parameter, "Audio Model operation curve has incompatible source or unit.");
              if (operation.pitchIntent !== undefined &&
                  !["correction", "drift", "vibrato", "transition", "other"].includes(requiredString(operation.pitchIntent))) {
                invalid("Invalid Audio Model curve pitch intent.");
              }
            }
          }
          if (kind === "gain" || kind === "pitch-shift" || kind === "formant-shift") {
            const value = operation[parameter];
            if (typeof value !== "number" || !Number.isFinite(value)) fail(pointer + "/" + parameter, "Invalid Audio Model scalar operation.");
          }
          if (kind === "reverse" || kind === "time-warp") {
            if (timeTargets.has(targetId)) invalid("Repeated Audio Model time operation for one object.");
            timeTargets.add(targetId);
          }
          if (kind === "time-warp") {
            const anchors = records(operation.anchors);
            if (anchors.length < 2 || (operation.pitchPolicy !== "preserve" && operation.pitchPolicy !== "follow-rate") ||
                anchors[0]!.outputOffsetFrame !== 0 || (target && (anchors[0]!.sourceFrame !== target.startFrame ||
                anchors.at(-1)!.sourceFrame !== target.startFrame + target.frameCount))) invalid("Invalid Audio Model warp endpoints.");
            let sourceFrame = -1, outputFrame = -1;
            for (const [anchorIndex, anchor] of anchors.entries()) {
              closed(anchor, "Audio Model warp anchor", "sourceFrame outputOffsetFrame", "extensions");
              const anchorPointer = `${pointer}/anchors/${anchorIndex}`;
              if (!integerIn(anchor.sourceFrame, sourceFrame + 1, Number.MAX_SAFE_INTEGER)) {
                return fail(anchorPointer + "/sourceFrame", "Non-increasing Audio Model warp anchors.");
              }
              if (!integerIn(anchor.outputOffsetFrame, outputFrame + 1, Number.MAX_SAFE_INTEGER)) {
                return fail(anchorPointer + "/outputOffsetFrame", "Non-increasing Audio Model warp anchors.");
              }
              sourceFrame = anchor.sourceFrame;
              outputFrame = anchor.outputOffsetFrame;
            }
          }
          if (kind === "replace") {
            requireDependency(invalidRepresentations, operation.replacementRepresentationId);
            const replacement = representations.get(identifier(operation.replacementRepresentationId));
            if (!replacement) return fail(pointer + "/" + parameter, "Missing Audio Model replacement waveform.", "SDK.UNRESOLVED_RESOURCE");
            if (replacement.kind !== "waveform") invalid("Audio Model replacement needs a waveform.");
            objectRange(identifier(replacement.objectId));
            const waveform = range(replacement.waveform);
            if (target && sampleRate(target.sourceId) !== sampleRate(waveform.sourceId)) invalid("Audio Model replacement sample rate mismatch.");
            sourceIds.add(waveform.sourceId);
            const configuration = replacement.engine === undefined ? undefined : checkEngine(replacement.engine);
            if (configuration !== undefined) configurations.add(configuration);
          }
        }, remember(invalidPlans, id));
      }
      dependencies.set(id, sourceIds);
      planConfigurations.set(id, configurations);
    }, remember(invalidPlans, id));
  }
  checkLineage(planLineage, invalidPlans, "/audioModel/editPlans", "Cyclic Audio Model edit-plan supersession.");
  const regions = index(production.audioRegions, "Production region");
  const playback = new Map<string, OstfpPlaybackRegionInspection>();
  const regionMuteAutomation = new Set<string>();
  const regionGainAutomation = new Set<string>();
  if (renders.size) {
    const channels = index(production.channels, "Production channel");
    for (const state of inspectPlayback(production, channels, assets, isBound, productionPath).regions) playback.set(state.id, state);
    for (const lane of records(production.automation === undefined ? [] : production.automation)) {
      const target = record(lane.target);
      if (target.kind === "audioRegion" && target.parameter === "mute") regionMuteAutomation.add(identifier(target.audioRegionId));
      if (target.kind === "audioRegion" && target.parameter === "gainDb") regionGainAutomation.add(identifier(target.audioRegionId));
    }
  }
  const active = (id: string) => ["ordinary", "selected-comp"].includes(playback.get(id)!.selection);
  for (const [renderIndex, render] of Array.from(renders.values()).entries()) {
    const pointer = `/audioModel/renders/${renderIndex}`;
    audit(pointer, () => {
      requireDependency(invalidPlans, render.editPlanId);
      if (render.output && typeof render.output === "object") requireDependency(invalidSources, (render.output as RecordValue).sourceId);
      if (Array.isArray(render.inputs)) for (const input of render.inputs) {
        if (input && typeof input === "object") requireDependency(invalidSources, input.sourceId);
      }
      const configuration = checkEngine(render.engine);
      if (!["unspecified", "same-engine-asserted", "stored-output-only"].includes(requiredString(render.determinism))) invalid("Invalid Audio Model render determinism declaration.");
      const planId = identifier(render.editPlanId);
      const expected = dependencies.get(planId);
      const unresolved = unresolvedPlans.has(planId);
      if (!expected) return fail(pointer + "/editPlanId", "Missing Audio Model render plan.", "SDK.UNRESOLVED_RESOURCE");
      if (digest(render.scoreSha256) !== scoreSha256) fail(pointer + "/scoreSha256", "Audio Model render Score digest mismatch.", "SDK.STALE_ARTIFACT");
      const delta = render.mode === "delta";
      if (render.stage !== "pre-channel-processing" || (!delta && render.mode !== "replacement")) invalid("Invalid Audio Model render stage or mode.");
      const inputs = new Set<string>();
      for (const [inputIndex, pin] of records(render.inputs).entries()) {
        const id = identifier(pin.sourceId);
        const source = sourceRowsById.get(id);
        if (inputs.has(id) || !source || (!baseline && !unresolved && !expected.has(id))) fail(`${pointer}/inputs/${inputIndex}/sourceId`, "Invalid Audio Model render input pin.");
        if (digest(pin.assetSha256) !== source?.assetSha256) fail(`${pointer}/inputs/${inputIndex}/assetSha256`, "Invalid Audio Model render input pin.", baseline ? "SDK.STALE_ARTIFACT" : "SDK.INVALID_MANIFEST");
        inputs.add(id);
      }
      if (!inputs.size || [...expected].some(id => !inputs.has(id))) fail(pointer + "/inputs", "Incomplete Audio Model render source closure.");
      const output = range(render.output, pointer + "/output");
      const source = sourceRowsById.get(output.sourceId)!;
      const inputAssets = new Set([...inputs].map(id => sourceRowsById.get(id)!.assetId));
      if (inputAssets.has(source.assetId)) invalid("Audio Model render output must be distinct.");
      if (!["rendered", "generated"].includes(requiredString(source.role))) {
        if (baseline && lineage.get(output.sourceId)?.length) subset(pointer + "/output/sourceId", "Derived output role is outside this Audio Model check.");
        invalid("Audio Model render output must be distinct.");
      }
      const covered = new Set(references(render.coveredAudioRegionIds, regions, "covered region", 1));
      for (const id of covered) if (!inputAssets.has(regions.get(id)!.sourceAssetId)) invalid("Invalid Audio Model covered region source.");
      const outputs = references(render.outputAudioRegionIds, regions, "output region", 1);
      for (const id of outputs) {
        const region = regions.get(id)!;
        if (covered.has(id) || region.sourceAssetId !== source.assetId || !integerIn(region.sourceStartFrame, output.startFrame, output.startFrame + output.frameCount - 1) ||
            !integerIn(region.sourceFrameCount, 1, output.startFrame + output.frameCount - region.sourceStartFrame)) invalid("Invalid Audio Model render output region.");
      }
      if (delta) {
        const outputChannels = sources.get(output.sourceId)!.channels;
        if (Array.isArray(output.channels) && (output.channels.length !== outputChannels || output.channels.some((value, i) => value !== i))) {
          subset(pointer + "/output/channels", "Audio Model delta requires the full ordered output channel grid.");
        }
        const placement = (region: RecordValue) => {
          const start = region.startTick, duration = region.durationTicks;
          if (!integerIn(start, 0, Number.MAX_SAFE_INTEGER) || !integerIn(duration, 1, Number.MAX_SAFE_INTEGER - start) ||
              region.playbackMode !== "native") invalid("Invalid Audio Model delta timeline or native playback mode.");
          return JSON.stringify([identifier(region.channelId), start, duration]);
        };
        const originals = new Map<string, RecordValue>();
        for (const id of covered) {
          const original = regions.get(id)!, key = placement(original);
          if (originals.has(key)) subset(pointer + "/coveredAudioRegionIds", "Ambiguous Audio Model delta original pairing.");
          originals.set(key, original);
        }
        for (const id of outputs) {
          const region = regions.get(id)!, key = placement(region), original = originals.get(key);
          const asset = original && assets.get(identifier(original.sourceAssetId));
          if (region.gainDb !== 0 || (region.fadeInTicks ?? 0) !== 0 || (region.fadeOutTicks ?? 0) !== 0 ||
              regionGainAutomation.has(id)) invalid("Invalid Audio Model delta sample grid or output gain.");
          if (!original || !asset || !fitsAudioSourceFrames(original, asset) || original.sourceFrameCount !== region.sourceFrameCount ||
              asset.sampleRateHz !== sampleRate(output.sourceId) || asset.audioChannels !== outputChannels) {
            subset(pointer + "/outputAudioRegionIds", "Invalid Audio Model delta sample grid or output gain.");
          }
          originals.delete(key);
        }
        if (originals.size) subset(pointer + "/coveredAudioRegionIds", "Incomplete Audio Model delta region pairing.");
      }
      const participants = [...covered, ...outputs];
      if (participants.some(id => playback.get(id)!.selection === "conflict")) invalid("Conflicting Audio Model render region selection.");
      if (unresolved && outputs.some(id => !["muted", "inactive-comp"].includes(playback.get(id)!.selection) || regionMuteAutomation.has(id))) {
        if (outputs.some(active)) fail(pointer + "/outputAudioRegionIds", "Unresolved Audio Model render must remain inactive.");
        subset(pointer + "/outputAudioRegionIds", "Unresolved Audio Model render must remain inactive.");
      }
      if (outputs.some(active) && (outputs.some(id => !active(id) || playback.get(id)!.status !== "bound") ||
          [...covered].some(id => delta ? !active(id) || playback.get(id)!.status !== "bound" : active(id)) ||
          participants.some(id => regionMuteAutomation.has(id)))) {
        fail(pointer + "/outputAudioRegionIds", `Invalid Audio Model ${delta ? "delta" : "replacement"} playback selection.`);
      }
      const dataAssets = new Set<string>();
      for (const [dataIndex, pin] of records(render.dataInputs === undefined ? [] : render.dataInputs).entries()) {
        const id = identifier(pin.assetId);
        if (dataAssets.has(id) || !isBound(id)) fail(`${pointer}/dataInputs/${dataIndex}/assetId`, "Invalid Audio Model render data pin.");
        if (digest(pin.assetSha256) !== assets.get(id)?.sha256) fail(`${pointer}/dataInputs/${dataIndex}/assetSha256`, "Invalid Audio Model render data pin.", baseline ? "SDK.STALE_ARTIFACT" : "SDK.INVALID_MANIFEST");
        dataAssets.add(id);
      }
      if ((configuration !== undefined && !dataAssets.has(configuration)) ||
          [...planConfigurations.get(planId)!].some(id => !dataAssets.has(id))) fail(pointer + "/dataInputs", "Incomplete Audio Model render configuration closure or representation data.");
    }, (failure, blocked) => {
      if (blocked) report?.defer(identifier(render.id), productionPath, pointer, failure);
    });
  }
}

export class AudioModelPlaybackError extends SdkError {
  constructor(
    readonly reason: "selection-conflict" | "unresolved-plan" | "participant-mute-automation",
    readonly renderId: string,
    readonly editPlanId: string,
    readonly sourceTick: number,
    readonly interval?: Readonly<{ planId: string; visitId: string; startTick: number; endTick: number }>,
  ) {
    super("SDK.INVALID_STRUCTURE", reason === "unresolved-plan"
      ? "Unresolved Audio Model render selected at playback point."
      : reason === "participant-mute-automation" ? "Active Audio Model render has participant mute automation."
      : "Invalid Audio Model render selection at playback point.");
  }
}

function audioRegionMuteLanes(production: RecordValue): RecordValue[] {
  return records(production.automation ?? []).filter(lane => {
    const target = record(lane.target);
    return target.kind === "audioRegion" && target.parameter === "mute";
  });
}

function validateAudioModelPlaybackPoint(production: RecordValue, at: OstfpPlaybackAtInspection): void {
  if (production.audioModel === undefined) return;
  const model = record(production.audioModel);
  const renders = records(model.renders === undefined ? [] : model.renders);
  if (!renders.length) return;
  const unresolved = new Set(records(model.editPlans ?? []).filter(plan => plan.state === "unresolved").map(plan => plan.id));
  const automated = new Set(audioRegionMuteLanes(production).map(lane => record(lane.target).audioRegionId));
  const regions = new Map(at.regions.map(region => [region.id, region]));
  const active = (region: OstfpPlaybackAtRegion) => !region.regionMuted && region.status !== "not-required";
  const atPoint = (ids: unknown) => (ids as string[]).flatMap(id => {
    const region = regions.get(id);
    return region === undefined ? [] : [region];
  });
  for (const render of renders) {
    const outputs = atPoint(render.outputAudioRegionIds);
    if (!outputs.some(active)) continue;
    const renderId = identifier(render.id);
    const editPlanId = identifier(render.editPlanId);
    if (unresolved.has(editPlanId)) {
      throw new AudioModelPlaybackError("unresolved-plan", renderId, editPlanId, at.sourceTick);
    }
    if ([...render.coveredAudioRegionIds as string[], ...render.outputAudioRegionIds as string[]].some(id => automated.has(id))) {
      throw new AudioModelPlaybackError("participant-mute-automation", renderId, editPlanId, at.sourceTick);
    }
    const covered = atPoint(render.coveredAudioRegionIds);
    const invalidOriginals = render.mode === "delta"
      ? covered.length !== outputs.length || covered.some(region => !active(region) || region.status !== "bound")
      : covered.some(active);
    if (invalidOriginals || outputs.some(region => !active(region) || region.status !== "bound")) {
      throw new AudioModelPlaybackError("selection-conflict", renderId, editPlanId, at.sourceTick);
    }
  }
}

function supportsAuthoredExpressionReports(document: RecordValue, reports: RecordValue[]): boolean {
  const lanes = records(document.lanes);
  const laneIds = new Set(lanes.map(lane => requiredString(lane.id)));
  const definitions = records(document.interpretations === undefined ? [] : document.interpretations);
  const interpretations = new Map(definitions.map(item => [requiredString(item.id), item]));
  const reportIds = new Set<string>();
  if (laneIds.size !== lanes.length || interpretations.size !== definitions.length) return false;
  return reports.every(report => {
    const id = requiredString(report.id);
    const interpretation = interpretations.get(requiredString(report.interpretationId));
    const evidence = report.evidenceResourceIds;
    if (reportIds.has(id) || !interpretation || report.basis !== "authored-fixture" ||
        (evidence !== undefined && (!Array.isArray(evidence) || evidence.length !== 0))) return false;
    reportIds.add(id);
    const sources = interpretation.sourceLaneIds;
    if (!Array.isArray(sources) || sources.length === 0 || new Set(sources).size !== sources.length ||
        !sources.every(source => laneIds.has(source))) return false;
    const mappings = records(interpretation.mappings);
    const remaining = new Set(mappings.map(mapping => requiredString(mapping.id)));
    const evaluations = records(report.evaluations);
    if (remaining.size !== mappings.length || remaining.size !== evaluations.length || remaining.size === 0) return false;
    return evaluations.every(evaluation => {
      const contributors = evaluation.contributingLaneIds;
      return remaining.delete(requiredString(evaluation.mappingId)) && Array.isArray(contributors) &&
        new Set(contributors).size === contributors.length && contributors.every(lane => sources.includes(lane));
    });
  });
}

export function companionNeedsDraftMigrationReview(role: string, path: string, project: OstfpInspection, graphIds: ReadonlySet<string>, dspPinned: boolean,
  reissueAudioRenders = false, allowedRenderExtension?: string): boolean {
  const document = record(parseJson(project.readMember(path).copyBytes()));
  if (companionNeedsScoreReview(role, document, true, true)) return true;
  if (role === "productionSession" && document.audioModel !== undefined) {
    try {
      const audio = record(document.audioModel);
      const renders = records(audio.renders === undefined ? [] : audio.renders);
      if (renders.length) {
        if (!reissueAudioRenders) return true;
        const ready = new Set(records(audio.editPlans === undefined ? [] : audio.editPlans)
          .filter(plan => plan.state === "ready").map(plan => plan.id));
        if (renders.some(render => !ready.has(render.editPlanId) || (render.extensions !== undefined &&
            (!allowedRenderExtension || Object.keys(record(render.extensions)).some(key => key !== allowedRenderExtension))))) return true;
      }
      const assets = new Map(records(document.assets === undefined ? [] : document.assets).map(asset => [identifier(asset.id), asset]));
      inspectDraftAudioModel(document, assets, id => {
        try {
          return project.resolveResource(path, "productionAsset", id);
        } catch (error) {
          if (error instanceof SdkError && error.diagnostic.code === "SDK.UNRESOLVED_RESOURCE") return undefined;
          throw error;
        }
      }, record(parseJson(project.score.original.copyBytes())), digest(record(document.score).sha256), path);
    } catch (error) {
      if (error instanceof SdkError) return true;
      throw error;
    }
  }
  return (role === "productionSession" && hasUnboundDraftGraphs(document, graphIds, dspPinned)) ||
    (role === "dsp" && !hasSupportedDraftRenders(document, project.storedRenderers));
}

function hasSupportedDraftRenders(document: RecordValue, stored: OstfpStoredRenderersInspection | null): boolean {
  const renders = records(document.renderAlternatives === undefined ? [] : document.renderAlternatives);
  return renders.length === 0 || (stored !== null && stored.alternatives.length === renders.length &&
    renders.every(item => item.relationship === "unassessed" && item.basis === "authored-fixture") &&
    stored.alternatives.every(item => item.assetStatus === "bound" && item.issues.length === 0));
}

function rejectDraftRenderAssociation(document: RecordValue, stored: OstfpStoredRenderersInspection | null,
                                      path: string, documentId: string): never {
  const code = "SDK.UNRESOLVED_RESOURCE";
  const renders = records(document.renderAlternatives === undefined ? [] : document.renderAlternatives);
  if (document.productionSha256 === undefined && renders.length > 0) {
    throw new CompanionProfileError("Draft retained-render association requires separate review.",
      path, "/productionSha256", documentId, code);
  }
  for (const [index, alternative] of (stored?.alternatives ?? []).entries()) {
    const regionIds = renders[index]?.regionIds;
    if (!Array.isArray(regionIds)) continue;
    const seenRegions = new Set<string>();
    for (const [regionIndex, value] of regionIds.entries()) {
      const region = requiredString(value);
      const pointer = "/renderAlternatives/" + index + "/regionIds/" + regionIndex;
      if (seenRegions.has(region)) {
        throw new CompanionProfileError("Retained render lists the same Production audio Region more than once.",
          path, pointer, alternative.id, code);
      }
      seenRegions.add(region);
      if (alternative.issues.includes("missing-region:" + region)) {
        throw new CompanionProfileError("Retained render references a missing Production audio Region.",
          path, pointer, alternative.id, code);
      }
      if (alternative.issues.includes("region-asset-mismatch:" + region)) {
        throw new CompanionProfileError("Retained render Region refers to a different audio asset.",
          path, pointer, alternative.id, code);
      }
    }
  }
  const referenceIssues = [
    ["unknown-device", "/deviceId", "Retained render references a missing Production device."],
    ["unknown-graph", "/graphId", "Retained render references a missing Portable DSP graph."],
    ["unknown-source-channel", "/coverage/sourceChannelId", "Retained render references a missing Production source channel."],
    ["invalid-coverage-range", "/coverage", "Retained render coverage exceeds the supported Tick range."],
  ] as const;
  const assetCauses = new Map<OstfpStoredAssetStatus, string>([
    ["undeclared", "Retained render audio asset is not declared in Production."],
    ["wrong-kind", "Retained render asset is not declared as an audio source."],
    ["unbound", "Retained render audio asset has no Manifest binding."],
  ]);
  for (const [index, alternative] of (stored?.alternatives ?? []).entries()) {
    for (const [issue, suffix, cause] of referenceIssues) {
      if (alternative.issues.includes(issue)) {
        throw new CompanionProfileError(cause, path, "/renderAlternatives/" + index + suffix, alternative.id, code);
      }
    }
    const cause = assetCauses.get(alternative.assetStatus);
    if (cause !== undefined) {
      throw new CompanionProfileError(cause, path, "/renderAlternatives/" + index + "/audioAssetId", alternative.id, code);
    }
  }
  for (const [index, alternative] of (stored?.alternatives ?? []).entries()) {
    const pointer = "/renderAlternatives/" + index;
    if (alternative.relationship === "approximation") {
      throw new CompanionProfileError("Retained render approximation requires separate review.",
        path, pointer + "/relationship", alternative.id, code);
    }
    if (alternative.basis === "author-declaration") {
      throw new CompanionProfileError("Retained render author declaration requires separate review.",
        path, pointer + "/basis", alternative.id, code);
    }
  }
  throw new SdkError(code, "Draft retained-render association requires separate review.");
}


function hasUnboundDraftGraphs(document: RecordValue, graphIds: ReadonlySet<string>, dspPinned: boolean): boolean {
  return records(document.devices === undefined ? [] : document.devices).some(device =>
    device.portableDspGraphId !== undefined && (!dspPinned || !graphIds.has(requiredString(device.portableDspGraphId))));
}

/** Inventory the verified native digest bindings affected by a Score title edit. */
export async function previewOstfpScoreTitleEdit(
  source: Uint8Array, title: string, limits: OstfpLimits,
): Promise<Readonly<OstfpScoreTitleEditPreview>> {
  const inspection = await inspectOstfp(source, limits);
  const scoreEdit = await previewCoreTitleEdit(inspection.score.original.copyBytes(), title, limits.maxExpandedBytes);
  return previewOstfpScoreEdit(inspection, scoreEdit, title, limits, replaceCoreTitle);
}

/** Inventory digest bindings affected by replacement of an existing Score subtitle. */
export async function previewOstfpScoreSubtitleEdit(
  source: Uint8Array, subtitle: string, limits: OstfpLimits,
): Promise<Readonly<OstfpScoreSubtitleEditPreview>> {
  const inspection = await inspectOstfp(source, limits);
  const scoreEdit = await previewCoreSubtitleEdit(inspection.score.original.copyBytes(), subtitle, limits.maxExpandedBytes);
  return previewOstfpScoreEdit(inspection, scoreEdit, subtitle, limits, replaceCoreSubtitle);
}

/** Preview the package impact of inserting a missing Score subtitle. */
export async function previewOstfpScoreSubtitleAddition(
  source: Uint8Array, subtitle: string, limits: OstfpLimits,
): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>> {
  const inspection = await inspectOstfp(source, limits);
  const scoreEdit = await previewCoreSubtitleAddition(inspection.score.original.copyBytes(), subtitle, limits.maxExpandedBytes);
  return previewOstfpScoreEdit(inspection, scoreEdit, subtitle, limits, addCoreSubtitle);
}

/** Preview the package impact of deleting an existing Score subtitle. */
export async function previewOstfpScoreSubtitleRemoval(
  source: Uint8Array, limits: OstfpLimits,
): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>> {
  const inspection = await inspectOstfp(source, limits);
  const scoreEdit = await previewCoreSubtitleRemoval(inspection.score.original.copyBytes(), limits.maxExpandedBytes);
  return previewOstfpScoreEdit(inspection, scoreEdit, "", limits, removeScoreSubtitle);
}

async function previewOstfpScoreEdit<Edit extends CoreTitleEditPreview | CoreSubtitleEditPreview | CoreSubtitlePresenceEditPreview>(
  inspection: OstfpInspection, scoreEdit: Edit, value: string, limits: OstfpLimits, replaceScore: typeof replaceCoreTitle,
): Promise<Readonly<OstfpScoreEditPreview<Edit>>> {
  const { original, scorePath, score } = inspection;
  const packageIdentity = await original.identify();
  const affectedBindings: OstfpScoreTitleImpact[] = [];
  const reviewPaths = new Set<string>();
  function add(documentPath: string, pointer: string, targetPath: string,
    kind: OstfpScoreTitleImpact["kind"], currentSha256: string): void {
    affectedBindings.push(Object.freeze({ documentPath, pointer, targetPath, kind, currentSha256 }));
  }
  if (scoreEdit.changedPointers.length > 0) {
    const manifest = record(parseJson(inspection.readMember("manifest.json").copyBytes()));
    const descriptors = records(manifest.documents);
    const production = descriptors.find((descriptor) => descriptor.role === "productionSession");
    const productionPath = production === undefined ? undefined : requiredString(production.path);
    add("manifest.json", "/score/sha256", scorePath, "score-digest", scoreEdit.originalIdentity.sha256);
    if (manifestNeedsScoreReview(manifest)) reviewPaths.add("manifest.json");
    for (const [i, descriptor] of descriptors.entries()) {
      const role = requiredString(descriptor.role);
      const path = requiredString(descriptor.path);
      if (!active.has(role)) {
        reviewPaths.add(path);
        continue;
      }
      const document = record(parseJson(inspection.readMember(path).copyBytes()));
      add(path, role === "distributedSession" ? "/scoreSha256" : "/score/sha256",
        scorePath, "score-digest", scoreEdit.originalIdentity.sha256);
      add("manifest.json", `/documents/${i}/sha256`, path, "companion-digest", digest(descriptor.sha256));
      if (productionPath !== undefined && document.productionSha256 !== undefined) {
        add(path, "/productionSha256", productionPath, "production-digest", digest(document.productionSha256));
      }
      if (companionNeedsScoreReview(role, document)) reviewPaths.add(path);
    }
  }
  let output: Pick<OstfpScoreEditPreview<Edit>, "storedZip32ByteLength" | "storedZip32ExceedsLimits"> = {};
  if (affectedBindings.length > 0 && reviewPaths.size === 0) {
    const editedScore = await replaceScore(score.original.copyBytes(), scoreEdit.originalIdentity, value, limits.maxExpandedBytes);
    const { digests, manifest, trailingMembers } = await prepareOstfpScoreMembers(inspection, editedScore, limits);
    const layout = measureStoredOstfp(scorePath, inspection.readMember("mimetype"), manifest, editedScore, trailingMembers, limits);
    output = { storedZip32ByteLength: layout.size, storedZip32ExceedsLimits: layout.exceedsLimits };
    for (const [i, binding] of affectedBindings.entries()) {
      const resultingSha256 = digests.get(binding.targetPath);
      if (resultingSha256 !== undefined) affectedBindings[i] = Object.freeze({ ...binding, resultingSha256 });
    }
  }
  return Object.freeze({ packageIdentity, scorePath, scoreEdit, ...output,
    affectedBindings: Object.freeze(affectedBindings), reviewPaths: Object.freeze([...reviewPaths]) });
}

/** Produce a new minimal OSTFP with a changed Score title and matching Manifest digest. */
export function replaceMinimalOstfpScoreTitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits,
): Promise<ByteSequence> {
  return replaceOstfpScoreString(source, expected, title, limits, false);
}

/** Replace a Score title in OSTFP while retaining all declared local assets and bindings. */
export function replaceOstfpScoreTitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits,
): Promise<ByteSequence> {
  return replaceOstfpScoreString(source, expected, title, limits, true);
}

/** Replace an existing Score subtitle and rebind supported OSTFP companions. */
export function replaceOstfpScoreSubtitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits,
): Promise<ByteSequence> {
  return replaceOstfpScoreString(source, expected, subtitle, limits, true, replaceCoreSubtitle);
}

/** Add a missing Score subtitle and rebind supported OSTFP companions. */
export function addOstfpScoreSubtitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits,
): Promise<ByteSequence> {
  return replaceOstfpScoreString(source, expected, subtitle, limits, true, addCoreSubtitle);
}

/** Remove an existing Score subtitle and rebind supported OSTFP companions. */
export function removeOstfpScoreSubtitle(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
): Promise<ByteSequence> {
  return replaceOstfpScoreString(source, expected, "", limits, true, removeScoreSubtitle);
}

const removeScoreSubtitle: typeof replaceCoreTitle =
  (score, identity, _value, maxBytes) => removeCoreSubtitle(score, identity, maxBytes);

function copyOstfpEditLimits({ maxArchiveBytes, maxMembers, maxExpandedBytes }: OstfpLimits): OstfpLimits {
  return { maxArchiveBytes, maxMembers, maxExpandedBytes };
}

/** Write direct Score Note velocity changes with optional routing-only Production. */
export async function writeOstfpNoteVelocities(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[],
  changes: readonly DraftVelocityChange[], options: {
    readonly candidate?: boolean;
    readonly externalAssets?: ReadonlyMap<string, Uint8Array>;
    readonly reviewedScore?: Readonly<ArtifactIdentity>;
  } = {},
): Promise<ByteSequence> {
  const bounds = copyOstfpEditLimits(limits);
  const { trackId, clipId } = target;
  const selection = [...selectedNoteIds];
  const proposal = copyDraftVelocityChanges(changes);
  const { candidate, externalAssets, reviewedScore } = options;
  const recovery = externalAssets !== undefined || reviewedScore !== undefined;
  if (recovery && (!candidate || externalAssets === undefined || reviewedScore === undefined)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Recovered velocity edits require an edition package, supplied assets and a reviewed Score identity.");
  }
  const supplied = recovery ? captureExternalOstfpAssets(externalAssets, bounds) : undefined;
  const reviewed = supplied === undefined || reviewedScore === undefined
    ? undefined : { score: { ...reviewedScore }, assetCount: supplied.size };
  const inspect = supplied === undefined
    ? candidate ? inspectNativeOstfpCandidate : inspectOstfp
    : async (bytes: Uint8Array, limits: OstfpLimits) => {
      const original = ByteSequence.capture(bytes, limits.maxArchiveBytes);
      return inspectOstfpMembers(original, await readZip(original, limits), "6.0.0",
        { generalEditionReader: true, suppliedExternal: supplied });
    };
  const output = await replaceOstfpScoreString(source, expected, "", bounds, true,
    async (score, _identity, _value, maxBytes) =>
      writeDraftCoreNoteVelocities(score, maxBytes, { trackId, clipId }, selection, proposal).output,
    "velocity", inspect, reviewed);
  await inspect(output.copyBytes(), bounds);
  return output;
}

/** Prepare one baseline or candidate OSTFP output for multiple direct Clip edits. */
export async function writeOstfpVelocityBatch(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, edits: readonly DraftClipVelocityEdit[],
  options: { readonly candidate?: boolean } = {},
): Promise<ByteSequence> {
  const bounds = copyOstfpEditLimits(limits);
  const proposal = copyDraftClipVelocityEdits(edits);
  const inspect = options.candidate ? inspectNativeOstfpCandidate : inspectOstfp;
  const output = await replaceOstfpScoreString(source, expected, "", bounds, true,
    async (score, identity, _value, maxBytes) =>
      (await writeDraftCoreVelocityBatch(score, identity, maxBytes, proposal)).output, "velocity", inspect);
  await inspect(output.copyBytes(), bounds);
  return output;
}

/** Prepare an OSTFP velocity edit restricted to the named Comp's output Notes. */
export async function writeOstfpCompOutputVelocities(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, maxChecks: number,
  groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[],
  options: { readonly candidate?: boolean } = {},
): Promise<ByteSequence> {
  const bounds = copyOstfpEditLimits(limits);
  const selection = [...selectedNoteIds];
  const proposal = copyDraftVelocityChanges(changes);
  const inspect = options.candidate ? inspectNativeOstfpCandidate : inspectOstfp;
  const output = await replaceOstfpScoreString(source, expected, "", bounds, true,
    async (score, identity, _value, maxBytes) =>
      (await writeDraftCoreCompOutputVelocities(score, identity, maxBytes, maxChecks, groupId, compId, selection, proposal)).output,
    "velocity", inspect);
  await inspect(output.copyBytes(), bounds);
  return output;
}

/** Add Scales to an OSTFP 1.4 Score with optional routing-only Production. */
export async function writeOstfpScaleAdditions(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  startTick: number, endTick: number, proposal: Uint8Array, options: { readonly candidate?: boolean } = {},
): Promise<ByteSequence> {
  const bounds = copyOstfpEditLimits(limits);
  const request = copyDraftToolProposal(proposal);
  const inspect = options.candidate ? inspectNativeOstfpCandidate : inspectOstfp;
  const output = await replaceOstfpScoreString(source, expected, "", bounds, true,
    async (score, identity, _value, maxBytes) =>
      (await writeDraftCoreScaleAdditions(score, identity, maxBytes, startTick, endTick, request)).output, "scale", inspect);
  await inspect(output.copyBytes(), bounds);
  return output;
}

/** Return a new OSTFP 2.0 archive after checking a Harmony candidate and its original archive identity. */
export async function materializeOstfpHarmonyCandidate(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  request: HarmonyGenerationRequest, candidate: HarmonyCandidate,
): Promise<ByteSequence> {
  const output = await replaceOstfpScoreString(source, expected, "", limits, true,
    async (score, _identity, _value, maxBytes) =>
      (await materializeHarmonyCandidate(score, request, candidate, maxBytes)).output,
    "harmony", inspectNativeOstfpCandidate);
  await inspectNativeOstfpCandidate(output.copyBytes(), limits);
  return output;
}

/** Return a new OSTFP 2.0 with Melody notes in one Clip and rebind routing-only Production. */
export async function materializeOstfpMelodyCandidate(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  request: MelodyGenerationRequest, candidate: MelodyCandidate,
): Promise<ByteSequence> {
  const output = await replaceOstfpScoreString(source, expected, "", limits, true,
    async (score, _identity, _value, maxBytes) =>
      (await materializeMelodyCandidate(score, request, candidate, maxBytes)).output,
    "add-notes", inspectNativeOstfpCandidate);
  await inspectNativeOstfpCandidate(output.copyBytes(), limits);
  return output;
}

/** Return one OSTFP 2.0 with three verified Phrase parts and rebind routing-only Production. */
export async function materializeOstfpPhraseCandidate(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  request: PhraseGenerationRequest, candidate: PhraseCandidate,
): Promise<ByteSequence> {
  const output = await replaceOstfpScoreString(source, expected, "", limits, true,
    async (score, _identity, _value, maxBytes) =>
      (await materializePhraseCandidate(score, request, candidate, maxBytes)).output,
    "add-notes", inspectNativeOstfpCandidate);
  await inspectNativeOstfpCandidate(output.copyBytes(), limits);
  return output;
}

/** Prepare a Note split in an OSTFP 1.4 package with optional routing-only Production. */
export async function writeOstfpNoteSplits(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, trackId: string, clipId: string,
  selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[],
  options: { readonly candidate?: boolean } = {},
): Promise<ByteSequence> {
  const bounds = copyOstfpEditLimits(limits);
  if (!Array.isArray(selectedIds) || !Array.isArray(newNoteIds)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected Note ID arrays.");
  }
  const selection = [...selectedIds];
  const request = copyDraftToolProposal(proposal);
  const additions = [...newNoteIds];
  const inspect = options.candidate ? inspectNativeOstfpCandidate : inspectOstfp;
  const output = await replaceOstfpScoreString(source, expected, "", bounds, true,
    async (score, identity, _value, maxBytes) =>
      (await writeDraftCoreNoteSplits(score, identity, maxBytes, trackId, clipId, selection, request, additions)).output,
    "split", inspect);
  await inspect(output.copyBytes(), bounds);
  return output;
}

async function replaceOstfpScoreString(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, value: string, limits: OstfpLimits, allowAssets: boolean,
  replaceScore = replaceCoreTitle, editKind?: "velocity" | "scale" | "split" | "harmony" | "add-notes",
  inspect: (source: Uint8Array, limits: OstfpLimits) => Promise<OstfpInspection<CoreReadVersion>> = inspectOstfp,
  recovered?: { readonly score: Readonly<ArtifactIdentity>; readonly assetCount: number },
): Promise<ByteSequence> {
  if (expected === null || typeof expected !== "object") {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an original OSTFP identity.");
  }
  const { sha256, byteLength } = expected;
  if (typeof sha256 !== "string" || !/^[0-9a-f]{64}$/.test(sha256) ||
      !Number.isSafeInteger(byteLength) || byteLength < 0) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a SHA-256 and byte length for the original OSTFP.");
  }
  const inspection = await inspect(source, limits);
  const actual = await inspection.original.identify();
  if (actual.sha256 !== sha256 || actual.byteLength !== byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the Score edit.");
  }
  const manifestBytes = inspection.readMember("manifest.json").copyBytes();
  const manifest = record(parseJson(manifestBytes));
  const documents = records(manifest.documents);
  if (recovered !== undefined) {
    const declared = records(manifest.externalAssets ?? []);
    if (!declared.length || recovered.assetCount !== declared.length) {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Expected verified bytes for every external asset.", "/externalAssets");
    }
    for (const field of ["metadata", "extensions", "history"]) {
      if (manifest[field] !== undefined) {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Recovered Score edits require separate review of opaque package fields.", `/${field}`);
      }
    }
  }
  if (editKind !== undefined) {
    const reviews = collectMusicalScoreEditReviews(inspection, documents, editKind === "add-notes" || recovered !== undefined);
    if (reviews.length) {
      if (editKind === "velocity") throw new OstfpVelocityEditReviewError(reviews);
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "OSTFP Score edit requires separate companion review.");
    }
  }
  const assets = records(manifest.assets);

  const outsideMinimal = !allowAssets && (inspection.memberPaths.length !== 3 ||
    assets.length !== 0 || records(manifest.bindings).length !== 0);
  const oldScore = inspection.score.original;
  const scoreDescriptor = record(manifest.score);
  const expectedScore = { sha256: digest(scoreDescriptor.sha256), byteLength: oldScore.byteLength };
  const editedScore = await replaceScore(oldScore.copyBytes(), expectedScore, value, limits.maxExpandedBytes);
  if (recovered !== undefined && (editedScore.byteLength !== recovered.score.byteLength ||
      (await editedScore.identify()).sha256 !== recovered.score.sha256)) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Edited Score does not match the reviewed Score.", "/score");
  }
  if (editedScore.byteLength === expectedScore.byteLength && (await editedScore.identify()).sha256 === expectedScore.sha256) {
    return inspection.original;
  }
  if ((recovered === undefined && manifestNeedsScoreReview(manifest)) || outsideMinimal) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "OSTFP members or metadata are outside the supported Score edit scope.");
  }
  const prepared = await prepareOstfpScoreMembers(inspection, editedScore, limits);
  if (inspect === inspectNativeOstfpCandidate || recovered !== undefined) {
    const handled = new Set(["mimetype", "manifest.json", inspection.scorePath, ...prepared.trailingMembers.map(([path]) => path)]);
    for (const path of inspection.memberPaths) {
      if (!handled.has(path)) prepared.trailingMembers.push([path, inspection.readMember(path)]);
    }
  }
  return writeStoredOstfp(inspection.scorePath, inspection.readMember("mimetype"),
    prepared.manifest, prepared.score, prepared.trailingMembers, limits);
}

function manifestNeedsScoreReview(manifest: RecordValue): boolean {
  return records(manifest.externalAssets === undefined ? [] : manifest.externalAssets).length !== 0 ||
    manifest.metadata !== undefined || manifest.extensions !== undefined;
}

export interface OstfpVelocityEditReview {
  readonly documentPath: string;
  readonly role: string;
  readonly reasons: readonly string[];
}

export class OstfpVelocityEditReviewError extends SdkError {
  constructor(readonly reviews: readonly OstfpVelocityEditReview[]) {
    super("SDK.UNSUPPORTED_FORMAT", "OSTFP velocity edit requires separate companion review.");
    this.name = "OstfpVelocityEditReviewError";
  }
}

/** Inspect edit dependencies, optionally using authorized external bytes in an edition package. */
export async function inspectOstfpToolsEditScope(
  source: Uint8Array, limits: OstfpLimits, options: {
    readonly candidate?: boolean;
    readonly externalAssets?: ReadonlyMap<string, Uint8Array>;
  } = {},
) {
  if (options.externalAssets !== undefined && !options.candidate) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Host-authorized external assets require edition package edit scope.");
  }
  const inspect = options.candidate ? inspectNativeOstfpCandidate : inspectOstfp;
  const inspection = options.externalAssets === undefined
    ? await inspect(source, limits)
    : await inspectEditionOstfp(source, limits, options.externalAssets);
  const manifest = record(parseJson(inspection.readMember("manifest.json").copyBytes()));
  return Object.freeze({
    archiveIdentity: await inspection.original.identify(),
    packageReviewRequired: manifestNeedsScoreReview(manifest),
    reviews: collectMusicalScoreEditReviews(inspection, records(manifest.documents)),
  });
}

/** Inspect package and companion review requirements before proposing a velocity edit. */
export async function inspectOstfpVelocityEditScope(
  source: Uint8Array, limits: OstfpLimits, options: {
    readonly candidate?: boolean;
    readonly externalAssets?: ReadonlyMap<string, Uint8Array>;
  } = {},
) {
  return inspectOstfpToolsEditScope(source, limits, options);
}

/** Read one opaque Production host extension without changing the package or its source bytes. */
export async function inspectOstfpProductionHostExtension(
  source: Uint8Array, limits: OstfpLimits, namespace: string, version: string,
  options: { readonly candidate?: boolean } = {},
) {
  if (!namespace || !version) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a host namespace and version.");
  const original = ByteSequence.capture(source, limits.maxArchiveBytes);
  const members = await readZip(original, limits);
  const manifest = record(parseJson(members.get("manifest.json")!.copyBytes()));
  const score = record(manifest.score);
  const legacy = !options.candidate && manifest.packageFormat === "OSTFP" && manifest.packageVersion === "1.1.0" &&
    score.format === "OSTF" && score.version === "5.1.0";
  if (!legacy) await inspectOstfpMembers(original, members, options.candidate ? "6.0.0" : "5.4.0");
  const descriptors = records(manifest.documents).filter(document => document.role === "productionSession");
  if (descriptors.length > 1) invalid("Ambiguous Production document.");
  const descriptor = descriptors[0];
  if (!descriptor) return null;
  const documentPath = requiredString(descriptor.path);
  const production = members.get(documentPath);
  if (!production) invalid("Missing Production document.");
  const value = record(parseJson(production.copyBytes()));
  if (legacy) {
    if (descriptor.family !== "OSTF-Production-Session" || descriptor.version !== "0.4.0" ||
        value.profile !== descriptor.family || value.profileVersion !== descriptor.version) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected legacy Production 0.4.0.");
    }
    const scoreBytes = members.get(requiredString(score.path));
    if (!scoreBytes || (await scoreBytes.identify()).sha256 !== digest(score.sha256) ||
        (await production.identify()).sha256 !== digest(descriptor.sha256)) {
      invalid("Legacy Production or Score identity does not match.");
    }
    const scoreDocument = record(parseJson(scoreBytes.copyBytes()));
    const pin = record(value.score);
    if (scoreDocument.format !== score.format || scoreDocument.version !== score.version ||
        pin.formatVersion !== score.version || pin.sha256 !== score.sha256) invalid("Legacy Production Score binding does not match.");
  }
  const matches = records(value.hostExtensions ?? []).filter(row => row.namespace === namespace && row.version === version);
  if (matches.length > 1) throw new SdkError("SDK.INVALID_STRUCTURE", "Ambiguous Production host extension.");
  if (!matches.length) return null;
  return Object.freeze({ documentPath, production, original, data: matches[0]!.data,
    inspectionScope: legacy ? "legacy-production" as const : "package" as const });
}

/** Change the saved selection among existing Audio Comps in a candidate OSTFP. */
export async function writeCandidateAudioCompSelection(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  groupId: string, compId: string | null,
  retirement?: { readonly renderIds: readonly string[]; readonly historyId: string },
): Promise<ByteSequence> {
  const pin = { ...expected };
  const reviewed = retirement && { renderIds: [...retirement.renderIds], historyId: retirement.historyId };
  return writeAudioCompSelection(source, pin, limits, groupId, compId, true, reviewed);
}

/** Change the saved selection while retaining OSTFP 1.4.0 and Core 5.4.0. */
export function writeOstfpAudioCompSelection(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  groupId: string, compId: string | null,
): Promise<ByteSequence> {
  return writeAudioCompSelection(source, { ...expected }, limits, groupId, compId, false);
}

async function writeAudioCompSelection(
  source: Uint8Array, pin: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null,
  candidate: boolean, reviewed?: { readonly renderIds: readonly string[]; readonly historyId: string },
): Promise<ByteSequence> {
  const inspect = candidate ? inspectNativeOstfpCandidate : inspectOstfp;
  const project = await inspect(source, limits);
  const identity = await project.original.identify();
  if (identity.sha256 !== pin.sha256 || identity.byteLength !== pin.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the Audio Comp selection.");
  }
  const edit = await prepareAudioCompSelection(project, groupId, compId, candidate ? undefined : limits);
  if (edit.existingCompId === compId && !reviewed) return project.original;
  if (edit.requiresReview) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Production dependents require separate Audio Comp selection review.");
  }
  const conflict = edit.renderReferences[0];
  if (conflict && !reviewed) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Audio Comp selection changes a saved Audio Model render participant.", conflict.pointer);
  }
  const { manifest, index, path, production, groupIndex, muteChanges } = edit;
  const limit = limits.maxExpandedBytes;
  let updated = replaceValidatedArrayScalars(production.copyBytes(), "audioTakeGroups", "activeCompId",
    new Map([[groupIndex, compId]]), limit);
  if (muteChanges.size) updated = replaceValidatedArrayScalars(updated.copyBytes(), "audioRegions", "mute", muteChanges, limit);
  if (reviewed) {
    const ids = new Set(reviewed.renderIds);
    const affected = new Set(edit.renderReferences.map(reference => reference.renderId));
    if (!ids.size || ids.size !== reviewed.renderIds.length || ids.size !== affected.size ||
        [...ids].some(id => !affected.has(id))) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected exactly the affected Render IDs.");
    }
    const value = record(parseJson(production.copyBytes()));
    const muted = new Set(records(value.audioRegions ?? []).filter((region, i) => muteChanges.get(i) ?? region.mute).map(region => region.id));
    const selectable = new Set<unknown>();
    const groups = records(value.audioTakeGroups ?? []);
    for (const [i, group] of groups.entries()) {
      const active = i === groupIndex ? compId : group.activeCompId;
      const visits = new Set(records(group.visitSelections ?? []).map(visit => visit.compId));
      for (const comp of records(group.comps)) {
        if (comp.id === active || visits.has(comp.id) || group.liveSelection !== undefined) {
          for (const id of comp.outputAudioRegionIds as string[]) selectable.add(id);
        }
      }
    }
    const automated = new Set(audioRegionMuteLanes(value).map(lane => record(lane.target).audioRegionId));
    const omitted = new Set<number>();
    const retiredOutputs = new Set<string>();
    for (const [renderIndex, render] of records(record(value.audioModel).renders).entries()) {
      if (!ids.has(requiredString(render.id))) continue;
      if ((render.outputAudioRegionIds as string[]).some(id => !muted.has(id) || selectable.has(id) || automated.has(id))) {
        throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Retirement requires muted Render outputs outside saved, Visit, live and automated selection.");
      }
      for (const id of render.outputAudioRegionIds as string[]) retiredOutputs.add(id);
      omitted.add(renderIndex);
    }
    updated = omitValidatedRootArrayItems(updated.copyBytes(), "renders", omitted, limit, "audioModel");
    const removedRegions = new Set<string>();
    for (const [i, group] of groups.entries()) {
      const removedComps = new Set<number>();
      for (const [index, comp] of records(group.comps).entries()) {
        const outputs = comp.outputAudioRegionIds as string[];
        if (!outputs.some(id => retiredOutputs.has(id))) continue;
        if (outputs.some(id => !retiredOutputs.has(id))) {
          throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Retirement requires every output of an affected Comp.");
        }
        removedComps.add(index);
        for (const id of outputs) removedRegions.add(id);
      }
      if (removedComps.size) {
        updated = omitValidatedRootArrayItems(updated.copyBytes(), "comps", removedComps, limit, "audioTakeGroups", i);
      }
    }
    if (removedRegions.size) {
      if (records(value.automation ?? []).some(lane => {
        const target = record(lane.target);
        return target.kind === "audioRegion" && removedRegions.has(requiredString(target.audioRegionId));
      })) throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Retirement would remove an automated Comp output.");
      const indices = records(value.audioRegions).flatMap((region, i) => removedRegions.has(requiredString(region.id)) ? [i] : []);
      updated = omitValidatedRootArrayItems(updated.copyBytes(), "audioRegions", new Set(indices), limit);
    }
  }
  let updatedManifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256",
    (await updated.identify()).sha256, limit, index);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(member => !reserved.has(member)).map(member =>
    [member, member === path ? updated : project.readMember(member)] as const);
  if (reviewed) {
    const id = identifier(reviewed.historyId);
    const historyPath = `history/${id}.ostfp`;
    if (!/^[A-Za-z0-9_-]+$/u.test(id)) throw new SdkError("SDK.INVALID_ARGUMENT", "Invalid retirement history ID.");
    const entries = record(parseJson(manifest.copyBytes())).history;
    if (records(entries ?? []).some(entry => entry.id === id) ||
        project.memberPaths.some(member => zipPathKey(member) === zipPathKey(historyPath))) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Retirement history ID or path already exists.");
    }
    const entry = { id, path: historyPath, kind: "project", formatVersion: "2.0.0", ...identity };
    updatedManifest = entries === undefined
      ? insertValidatedNestedString(updatedManifest.copyBytes(), null, "packageVersion", "history", [entry], limit)
      : appendValidatedRootArrayMember(updatedManifest.copyBytes(), "history", entry, limit);
    trailing.push([historyPath, project.original]);
  }
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), updatedManifest,
    project.score.original, trailing, limits);
  const verified = await inspect(output.copyBytes(), limits);
  if (edit.auditBaselineAudioModel) await requireValidBaselineCompAudioModel(verified.original, limits);
  if (inspectAudioTakeGroupDiagnostics(verified, 100000).diagnostics.length) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Updated Audio Take Group selection has diagnostics.");
  }
  return verified.original;
}

/** Inspect saved Render references before changing the default Audio Comp selection. */
export function inspectCandidateAudioCompSelection(
  source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null,
) {
  return inspectAudioCompSelection(source, limits, groupId, compId, true);
}

/** Inspect a fixed OSTFP 1.4.0 Audio Comp selection before saving it. */
export function inspectOstfpAudioCompSelection(
  source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null,
) {
  return inspectAudioCompSelection(source, limits, groupId, compId, false);
}

async function inspectAudioCompSelection(
  source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null, candidate: boolean,
) {
  const inspect = candidate ? inspectNativeOstfpCandidate : inspectOstfp;
  const project = await inspect(source, limits);
  const edit = await prepareAudioCompSelection(project, groupId, compId, candidate ? undefined : limits);
  return Object.freeze({ archiveIdentity: await project.original.identify(), documentPath: edit.path,
    existingCompId: edit.existingCompId, requiresReview: edit.requiresReview,
    renderReferences: Object.freeze(edit.renderReferences) });
}

async function requireValidBaselineCompAudioModel(source: ByteSequence, limits: OstfpLimits): Promise<void> {
  const report = await validateOstfpAudioModel(source.copyBytes(), limits);
  const finding = report.diagnostics[0] ?? report.deferredRenders[0]?.blockedBy;
  if (finding) throw new SdkError(finding.code, finding.message, finding.pointer);
}

async function prepareAudioCompSelection(
  project: OstfpInspection<CoreReadVersion>, groupId: string, compId: string | null, baselineLimits?: OstfpLimits,
) {
  const manifest = project.readMember("manifest.json");
  const manifestValue = record(parseJson(manifest.copyBytes()));
  const documents = records(manifestValue.documents);
  const index = documents.findIndex(doc => doc.role === "productionSession");
  if (index < 0) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Production document.");
  const path = requiredString(documents[index]!.path);
  const production = project.readMember(path);
  const value = record(parseJson(production.copyBytes()));
  const groups = records(value.audioTakeGroups ?? []);
  const groupIndex = groups.findIndex(group => group.id === groupId);
  const group = groups[groupIndex];
  if (!group) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Take Group.");
  const comps = records(group.comps);
  if (compId !== null && !comps.some(comp => comp.id === compId)) {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Audio Comp within the selected group.");
  }
  const diagnostic = inspectAudioTakeGroupDiagnostics(project, 100000).diagnostics[0];
  if (diagnostic) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Original Audio Take Group selection has diagnostics.", diagnostic.pointer);
  }
  const existingCompId = group.activeCompId === null ? null : requiredString(group.activeCompId);
  const auditBaselineAudioModel = baselineLimits !== undefined && value.audioModel !== undefined && existingCompId !== compId;
  if (baselineLimits && auditBaselineAudioModel) await requireValidBaselineCompAudioModel(project.original, baselineLimits);
  if (existingCompId === compId) {
    return { manifest, index, path, production, groupIndex, muteChanges: new Map<number, boolean>(),
      existingCompId, requiresReview: false, renderReferences: [], auditBaselineAudioModel };
  }
  const audioModel = record(value.audioModel ?? {});
  const requiresReview = existingCompId !== compId && (manifestNeedsScoreReview(manifestValue) ||
    audioModel.extensions !== undefined || records(value.hostExtensions ?? []).length > 0 ||
    documents.some(doc => doc.role !== "productionSession"));
  const mutes = new Map<unknown, boolean>();
  for (const comp of comps) {
    for (const regionId of comp.outputAudioRegionIds as string[]) mutes.set(regionId, comp.id !== compId);
  }
  const muteChanges = new Map<number, boolean>();
  const changedRegionIds = new Set<unknown>();
  for (const [regionIndex, region] of records(value.audioRegions ?? []).entries()) {
    const mute = mutes.get(region.id);
    if (mute !== undefined && region.mute !== mute) {
      muteChanges.set(regionIndex, mute);
      changedRegionIds.add(region.id);
    }
  }
  const renderReferences: { readonly renderId: string; readonly regionId: string; readonly pointer: string }[] = [];
  for (const [renderIndex, render] of records(audioModel.renders ?? []).entries()) {
    for (const field of ["coveredAudioRegionIds", "outputAudioRegionIds"] as const) {
      for (const [referenceIndex, regionId] of (render[field] as string[]).entries()) {
        if (changedRegionIds.has(regionId)) renderReferences.push(Object.freeze({
          renderId: requiredString(render.id), regionId, pointer: `/audioModel/renders/${renderIndex}/${field}/${referenceIndex}`,
        }));
      }
    }
  }
  return { manifest, index, path, production, groupIndex, muteChanges, existingCompId, requiresReview, renderReferences,
    auditBaselineAudioModel };
}

/** Stage replacement of one exclusively bound native plug-in state in OSTFP 2.0. */
export async function replaceOstfpPluginState(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  channelId: string, deviceId: string, pluginFormat: "vst3" | "clap" | "au", pluginId: string, state: Uint8Array,
): Promise<ByteSequence> {
  const next = ByteSequence.capture(state, limits.maxExpandedBytes);
  if (!next.byteLength || !channelId || !deviceId || !pluginId || !["vst3", "clap", "au"].includes(pluginFormat)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a channel, native device identity and nonempty plug-in state.");
  }
  const pin = { ...expected };
  const project = await inspectEditionOstfp(source, limits);
  const original = await project.original.identify();
  if (original.sha256 !== pin.sha256 || original.byteLength !== pin.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the plug-in state edit.");
  }
  const manifest = project.readMember("manifest.json");
  const value = record(parseJson(manifest.copyBytes()));
  const documents = records(value.documents);
  if (documents.length !== 1 || documents[0]!.role !== "productionSession" ||
      manifestNeedsScoreReview(value) || value.history !== undefined) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Plug-in state edits require an OSTFP with only a Production companion and no opaque dependencies.");
  }
  const slot = project.inspectProductionDeviceChain(channelId).find(device => device.deviceId === deviceId);
  if (!slot?.stateBytes || slot.state?.status !== "bound") {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing bound state for the selected Production device.");
  }
  if (slot.plugin?.format !== pluginFormat || slot.plugin.pluginId !== pluginId) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Plug-in identity differs from the saved device.");
  }
  const path = requiredString(documents[0]!.path);
  const production = project.readMember(path);
  const productionValue = record(parseJson(production.copyBytes()));
  const resourceId = slot.state.assetId;
  const assets = records(value.assets);
  const resources = records(productionValue.assets);
  const bindings = records(value.bindings);
  const binding = bindings.find(item => item.documentPath === path && item.resourceKind === "productionAsset" &&
    item.resourceId === resourceId);
  const resourceIndex = resources.findIndex(item => item.id === resourceId);
  const assetIndex = assets.findIndex(item => item.id === binding?.assetId);
  const resource = resources[resourceIndex];
  const asset = assets[assetIndex];
  if (productionValue.audioModel !== undefined || records(productionValue.hostExtensions ?? []).length ||
      !resource || resource.purpose !== "pluginState" || typeof resource.sha256 !== "string" ||
      typeof resource.byteLength !== "number" || !asset || asset.purpose !== "pluginState" ||
      records(productionValue.devices).filter(item => item.stateAssetId === resourceId).length !== 1 ||
      bindings.filter(item => item.assetId === asset.id).length !== 1) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Plug-in state must be exclusively bound without opaque Production dependencies.");
  }
  const nextId = await next.identify();
  const previousId = await slot.stateBytes.identify();
  if (nextId.sha256 === previousId.sha256 && nextId.byteLength === previousId.byteLength) return project.original;

  const limit = limits.maxExpandedBytes;
  let updatedProduction = replaceValidatedArrayScalars(production.copyBytes(), "assets", "sha256",
    new Map([[resourceIndex, nextId.sha256]]), limit);
  updatedProduction = replaceValidatedArrayScalars(updatedProduction.copyBytes(), "assets", "byteLength",
    new Map([[resourceIndex, nextId.byteLength]]), limit);
  let updatedManifest = replaceValidatedArrayScalars(manifest.copyBytes(), "assets", "sha256",
    new Map([[assetIndex, nextId.sha256]]), limit);
  updatedManifest = replaceValidatedArrayScalars(updatedManifest.copyBytes(), "assets", "sizeBytes",
    new Map([[assetIndex, nextId.byteLength]]), limit);
  updatedManifest = replaceValidatedNestedString(updatedManifest.copyBytes(), "documents", "sha256",
    (await updatedProduction.identify()).sha256, limit, 0);
  const memberPath = requiredString(asset.path);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(member => !reserved.has(member)).map(member =>
    [member, member === memberPath ? next : member === path ? updatedProduction : project.readMember(member)] as const);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), updatedManifest,
    project.score.original, trailing, limits);
  return (await inspectEditionOstfp(output.copyBytes(), limits)).original;
}

/** Stage a static gain change on one saved Production sidechain connection. */
export async function replaceOstfpSidechainGain(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  connectionId: string, targetDeviceId: string, gainDb: number,
): Promise<ByteSequence> {
  if (typeof connectionId !== "string" || !connectionId || typeof targetDeviceId !== "string" ||
      !targetDeviceId || !Number.isFinite(gainDb) || gainDb < -120 || gainDb > 24) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a connection ID, target device ID and gain between -120 and 24 dB.");
  }
  const pin = { ...expected };
  const project = await inspectEditionOstfp(source, limits);
  const original = await project.original.identify();
  if (original.sha256 !== pin.sha256 || original.byteLength !== pin.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the sidechain gain edit.");
  }
  const manifest = project.readMember("manifest.json");
  const value = record(parseJson(manifest.copyBytes()));
  const documents = records(value.documents);
  if (documents.length !== 1 || documents[0]!.role !== "productionSession" ||
      manifestNeedsScoreReview(value) || value.history !== undefined) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Sidechain gain edits require only a Production companion and no opaque dependencies.");
  }
  const path = requiredString(documents[0]!.path);
  const production = project.readMember(path);
  const before = production.copyBytes();
  const data = record(parseJson(before));
  if (data.audioModel !== undefined || records(data.hostExtensions ?? []).length) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Sidechain gain edits cannot verify Audio Model or host extension dependencies.");
  }
  const routing = project.productionRouting;
  const routes = records(data.sidechainConnections ?? []);
  const index = routes.findIndex(route => route.id === connectionId);
  if (index === -1 || routes.some((route, position) => position !== index && route.id === connectionId) ||
      !routing || routing.issues.length || routing.cycleStatus !== "not-detected") {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a unique sidechain connection in a resolved acyclic Production routing graph.");
  }
  const route = routes[index]!;
  if (route.targetDeviceId !== targetDeviceId) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Sidechain connection addresses a different saved device.");
  }
  if (typeof route.gainDb !== "number" || !Number.isFinite(route.gainDb) || route.gainDb < -120 || route.gainDb > 24) {
    throw new SdkError("SDK.INVALID_STRUCTURE", "Selected sidechain connection has an invalid saved gain.");
  }
  if (route.gainDb === gainDb) return project.original;

  const limit = limits.maxExpandedBytes;
  const updated = replaceValidatedArrayScalars(before, "sidechainConnections", "gainDb", new Map([[index, gainDb]]), limit);
  const updatedManifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256",
    (await updated.identify()).sha256, limit, 0);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(member => !reserved.has(member)).map(member =>
    [member, member === path ? updated : project.readMember(member)] as const);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), updatedManifest,
    project.score.original, trailing, limits);
  return (await inspectEditionOstfp(output.copyBytes(), limits)).original;
}

/** Stage a normalized value change at an existing Source Tick in one saved device step lane. */
export async function replaceOstfpDeviceAutomationPoint(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  laneId: string, atTick: number, value: number,
): Promise<ByteSequence> {
  return editOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, { kind: "replace", value });
}

/** Stage one new normalized point at an unoccupied Source Tick in a saved device step lane. */
export function insertOstfpDeviceAutomationPoint(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  laneId: string, atTick: number, value: number,
): Promise<ByteSequence> {
  return editOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, { kind: "insert", value });
}

/** Stage removal of one point from a saved device step lane with at least two points. */
export function removeOstfpDeviceAutomationPoint(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, laneId: string, atTick: number,
): Promise<ByteSequence> {
  return editOstfpDeviceAutomationPoint(source, expected, limits, laneId, atTick, { kind: "remove" });
}

async function editOstfpDeviceAutomationPoint(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  laneId: string, atTick: number, action: { kind: "replace" | "insert"; value: number } | { kind: "remove" },
): Promise<ByteSequence> {
  if (typeof laneId !== "string" || !laneId || !integerIn(atTick, 0, Number.MAX_SAFE_INTEGER) ||
      (action.kind !== "remove" && (typeof action.value !== "number" || !Number.isFinite(action.value) ||
       action.value < 0 || action.value > 1))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", action.kind === "remove"
      ? "Expected a lane ID and Source Tick."
      : "Expected a lane ID, Source Tick and normalized value in [0, 1].");
  }
  const pin = { ...expected };
  const project = await inspectEditionOstfp(source, limits);
  const original = await project.original.identify();
  if (original.sha256 !== pin.sha256 || original.byteLength !== pin.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the automation edit.");
  }
  const manifest = project.readMember("manifest.json");
  const root = record(parseJson(manifest.copyBytes()));
  const documents = records(root.documents);
  if (documents.length !== 1 || documents[0]!.role !== "productionSession" ||
      manifestNeedsScoreReview(root) || root.history !== undefined) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "The automation edit requires one Production companion without opaque dependencies.");
  }
  const path = requiredString(documents[0]!.path);
  const production = project.readMember(path);
  const productionRoot = record(parseJson(production.copyBytes()));
  if (productionRoot.audioModel !== undefined || records(productionRoot.hostExtensions ?? []).length) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "The automation edit cannot reconcile Production dependencies.");
  }
  const lanes = records(productionRoot.automation ?? []);
  const index = lanes.findIndex(lane => lane.id === laneId);
  if (index < 0) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Saved automation lane is missing.");
  const lane = lanes[index]!;
  if (record(lane.target).kind !== "device" || lane.valueType !== "number" || lane.interpolation !== "step") {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a numeric device step lane.");
  }
  const old = project.inspectProductionAutomation(atTick).find(row => row.laneId === laneId);
  const points = records(lane.points);
  const limit = limits.maxExpandedBytes;
  let updated: ByteSequence;
  if (action.kind === "insert") {
    if (old?.source === "point") {
      throw new SdkError("SDK.INVALID_ARGUMENT", "The requested Source Tick already has a saved point.");
    }
    const next = points.findIndex(point => typeof point.atTick === "number" && point.atTick > atTick);
    updated = insertValidatedArrayMembers(production.copyBytes(), ["automation", index, "points"],
      [{ atTick, value: action.value }], limit, next < 0 ? undefined : next);
  } else {
    const pointIndex = points.findIndex(point => point.atTick === atTick);
    if (pointIndex < 0 || old?.source !== "point") {
      throw new SdkError("SDK.UNRESOLVED_RESOURCE", "The lane has no point at the requested Source Tick.");
    }
    if (action.kind === "remove") {
      if (points.length === 1) {
        throw new SdkError("SDK.INVALID_ARGUMENT", "A saved automation lane must retain at least one point.");
      }
      updated = removeValidatedArrayMember(production.copyBytes(), ["automation", index, "points"], pointIndex, limit);
    } else {
      if (old.value === action.value) return project.original;
      updated = replaceValidatedNestedArrayNumber(production.copyBytes(), "automation", index,
        "points", pointIndex, "value", action.value, limit);
    }
  }
  const updatedManifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256",
    (await updated.identify()).sha256, limit, 0);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(member => !reserved.has(member)).map(member =>
    [member, member === path ? updated : project.readMember(member)] as const);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), updatedManifest,
    project.score.original, trailing, limits);
  const reopened = await inspectEditionOstfp(output.copyBytes(), limits);
  const edited = reopened.inspectProductionAutomation(atTick).find(row => row.laneId === laneId);
  if (action.kind === "remove") {
    if (edited?.source !== "held" && edited?.source !== "unresolved-baseline") {
      invalid("Removed automation point did not reopen as an empty tick.");
    }
  } else if (edited?.source !== "point" || edited.value !== action.value) {
    invalid("Staged automation value did not reopen.");
  }
  return reopened.original;
}

/** Replace one existing opaque payload in a candidate OSTFP without rebinding Score. */
export async function replaceCandidateProductionHostExtension(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  namespace: string, version: string, payload: Uint8Array,
): Promise<ByteSequence> {
  return editCandidateProductionHostExtension(source, expected, limits, namespace, version, "replace", payload);
}

/** Append a new host extension to an existing candidate Production member. */
export function addCandidateProductionHostExtension(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  namespace: string, version: string, payload: Uint8Array,
): Promise<ByteSequence> {
  return editCandidateProductionHostExtension(source, expected, limits, namespace, version, "add", payload);
}

/** Apply a host-reviewed payload from a fixed OSTFP 1.4 source to a candidate. */
export async function transferReviewedProductionHostExtension(
  source: Uint8Array, expectedSource: Readonly<ArtifactIdentity>, target: Uint8Array,
  expectedTarget: Readonly<ArtifactIdentity>, limits: OstfpLimits,
  namespace: string, version: string, reviewedPayload: Uint8Array,
): Promise<ByteSequence> {
  const sourceBytes = ByteSequence.capture(source, limits.maxArchiveBytes);
  const targetBytes = ByteSequence.capture(target, limits.maxArchiveBytes);
  const payload = ByteSequence.capture(reviewedPayload, limits.maxExpandedBytes);
  const sourcePin = { ...expectedSource };
  const targetPin = { ...expectedTarget };
  const identity = await sourceBytes.identify();
  if (identity.sha256 !== sourcePin.sha256 || identity.byteLength !== sourcePin.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Original source OSTFP identity does not match the migration review.");
  }
  const extension = await inspectOstfpProductionHostExtension(sourceBytes.copyBytes(), limits, namespace, version);
  if (!extension || extension.inspectionScope !== "package") {
    throw new SdkError("SDK.UNRESOLVED_RESOURCE", "No matching host extension in reviewed OSTFP 1.4 source.");
  }
  return addCandidateProductionHostExtension(targetBytes.copyBytes(), targetPin, limits, namespace, version, payload.copyBytes());
}

/** Remove a uniquely identified host extension from candidate Production. */
export function removeCandidateProductionHostExtension(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string,
): Promise<ByteSequence> {
  return editCandidateProductionHostExtension(source, expected, limits, namespace, version, "remove");
}

async function editCandidateProductionHostExtension(
  source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string,
  action: "add" | "replace" | "remove", payload?: Uint8Array,
): Promise<ByteSequence> {
  if (!/^[A-Za-z0-9]+(?:\.[A-Za-z0-9-]+)+$/u.test(namespace) || !version) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a host namespace and version.");
  }
  const project = await inspectNativeOstfpCandidate(source, limits);
  const identity = await project.original.identify();
  if (identity.sha256 !== expected.sha256 || identity.byteLength !== expected.byteLength) {
    throw new SdkError("SDK.STALE_ARTIFACT", "Original OSTFP identity does not match the host extension edit.");
  }
  const manifest = project.readMember("manifest.json");
  const documents = records(record(parseJson(manifest.copyBytes())).documents);
  const index = documents.findIndex(doc => doc.role === "productionSession");
  if (index < 0) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Production document.");
  const path = requiredString(documents[index]!.path);
  const production = project.readMember(path);
  const value = record(parseJson(production.copyBytes()));
  const extensions = records(value.hostExtensions ?? []);
  const matches = extensions.filter(item => item.namespace === namespace && item.version === version);
  if (matches.length > 1) throw new SdkError("SDK.INVALID_STRUCTURE", "Ambiguous Production host extension.");
  if (action === "add" && matches.length) throw new SdkError("SDK.INVALID_ARGUMENT", "Production host extension already exists.");
  if (action !== "add" && !matches.length) throw new SdkError("SDK.UNRESOLVED_RESOURCE", "Missing Production host extension.");
  const renders = records(record(value.audioModel ?? {}).renders ?? []);
  if (renders.length || documents.some(doc => doc.family === candidatePackageEvidenceFamily ||
      (["expression", "dsp"].includes(doc.role as string) &&
        record(parseJson(project.readMember(requiredString(doc.path)).copyBytes())).productionSha256 !== undefined))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Production dependencies require separate host extension edit review.");
  }
  const limit = limits.maxExpandedBytes;
  const bytes = production.copyBytes();
  let updated: ByteSequence;
  if (action === "remove") {
    updated = omitValidatedRootArrayItems(bytes, "hostExtensions", new Set([extensions.indexOf(matches[0]!)]), limit);
  } else {
    const data = record(parseJson(ByteSequence.capture(payload!, limit).copyBytes(), "round-trip"));
    if (action === "add") {
      const extension = { namespace, version, data };
      updated = value.hostExtensions === undefined
        ? insertValidatedNestedString(bytes, null, "profileVersion", "hostExtensions", [extension], limit)
        : appendValidatedRootArrayMember(bytes, "hostExtensions", extension, limit);
    } else {
      updated = rewriteValidatedObjectArray(bytes, null, "hostExtensions", extensions.map(item => ({
        strings: {}, appendAfter: "namespace", added: {}, ...(item === matches[0] ? { objects: { data } } : {}),
      })), limit);
    }
  }
  const digest = (await updated.identify()).sha256;
  if (digest === (await production.identify()).sha256) return project.original;
  const updatedManifest = replaceValidatedNestedString(manifest.copyBytes(), "documents", "sha256", digest, limit, index);
  const reserved = new Set(["mimetype", "manifest.json", project.scorePath]);
  const trailing = project.memberPaths.filter(member => !reserved.has(member)).map(member =>
    [member, member === path ? updated : project.readMember(member)] as const);
  const output = writeStoredOstfp(project.scorePath, project.readMember("mimetype"), updatedManifest,
    project.score.original, trailing, limits);
  return (await inspectNativeOstfpCandidate(output.copyBytes(), limits)).original;
}

function preservableNativeVst3Devices(value: unknown): boolean {
  if (value === undefined) return true;
  return Array.isArray(value) && value.every(device => {
    if (!device || typeof device !== "object" ||
        !Object.keys(device).every(key => ["id", "role", "plugin", "enabled", "bypass", "stateAssetId", "onUnavailable"].includes(key)) ||
        !["utility", "instrument"].includes(device.role) || typeof device.enabled !== "boolean" || typeof device.bypass !== "boolean" ||
        (device.onUnavailable !== undefined &&
          !["reportAndPreserve", "preserveAndBypass", "preserveAndSilence"].includes(device.onUnavailable))) return false;
    const plugin = device.plugin;
    return plugin && plugin.format === "vst3" &&
      ["pluginId", "name"].every(key => typeof plugin[key] === "string" && plugin[key].length > 0) &&
      Object.entries(plugin).every(([key, item]) => ["format", "pluginId", "name", "vendor", "version", "namespace"].includes(key) &&
        typeof item === "string" && item.length > 0);
  });
}

function collectMusicalScoreEditReviews(
  inspection: OstfpInspection<CoreReadVersion>, documents: RecordValue[], routingOnly = false,
): readonly OstfpVelocityEditReview[] {
  const reviews: OstfpVelocityEditReview[] = [];
  for (const descriptor of documents) {
    const documentPath = requiredString(descriptor.path);
    const role = requiredString(descriptor.role);
    const reasons: string[] = [];
    if (role === "productionSession") {
      const production = record(parseJson(inspection.readMember(documentPath).copyBytes()));
      if (routingOnly && (["devices", "audioRegions", "audioTakeGroups"].some(key =>
        records(production[key] ?? []).length !== 0) ||
        records(production.assets ?? []).some(asset => asset.purpose !== "other"))) {
        reviews.push(Object.freeze({ documentPath, role, reasons: Object.freeze(["production-routing-only-required"]) }));
        continue;
      }
      const channels = records(production.channels);
      if (Object.keys(production).every(key => ["profile", "profileVersion", "score", "channels", "automation", "notes", "devices", "assets", "audioRegions", "audioTakeGroups"].includes(key)) &&
          (production.notes === undefined || typeof production.notes === "string") &&
          preservableNativeVst3Devices(production.devices) &&
          (!Array.isArray(production.devices) || !production.devices.length || inspection.productionRouting?.issues.length === 0) &&
          channels.every(channel =>
            ["track", "audioTrack", "bus", "master"].includes(channel.kind as string) &&
            Array.isArray(channel.deviceIds) && (channel.deviceIds.length === 0 ||
              (Array.isArray(production.devices) && production.devices.length > 0)) &&
            Object.keys(channel).every(key => ["id", "kind", "trackId", "name", "audioChannels", "gainDb", "pan",
              "mute", "solo", "soloSafe", "deviceIds", "outputChannelId", "sends"].includes(key)))) {
        const score = record(parseJson(inspection.score.original.copyBytes()));
        validateDraftCompanionShape(role, production, score);
        const assets = records(production.assets === undefined ? [] : production.assets);
        const states = inspection.storedRenderers?.nativeStates ?? [];
        const stateIds = new Set(states.map(state => state.assetId));
        if (states.some(state => state.status !== "bound")) reasons.push("production-plugin-state-unresolved");
        if (assets.some(asset => asset.purpose !== "other" && asset.purpose !== "audioSource" &&
            (asset.purpose !== "pluginState" || !stateIds.has(requiredString(asset.id))))) {
          reasons.push("production-asset-purpose");
        } else {
          for (const asset of assets) {
            if (asset.purpose === "audioSource") {
              closed(asset, "Production audio source", "id purpose uri sha256 mediaType sampleRateHz frameCount audioChannels", "byteLength");
              if (!integerIn(asset.sampleRateHz, 1, 768000) || !integerIn(asset.frameCount, 1, Number.MAX_SAFE_INTEGER) ||
                  !integerIn(asset.audioChannels, 1, 2)) invalid("Invalid Production audio source sampling metadata.");
            } else {
              closed(asset, "Production attachment", "id purpose uri sha256", "mediaType byteLength");
            }
            try {
              inspection.resolveResource(documentPath, "productionAsset", requiredString(asset.id));
            } catch (error) {
              if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.UNRESOLVED_RESOURCE") throw error;
              reasons.push("production-asset-unbound");
              break;
            }
          }
        }
        if (inspection.productionRouting?.cycleStatus !== "not-detected") {
          reasons.push("production-routing-invalid");
        } else {
          const groups = records(production.audioTakeGroups === undefined ? [] : production.audioTakeGroups);
          if (groups.some(group => records(group.comps).some(comp => comp.outputMode !== "regions" && comp.outputMode !== "rendered"))) {
            reasons.push("production-audio-state");
          }
          if (!reasons.length && (production.audioRegions !== undefined || groups.length)) {
            const assetsById = new Map(assets.map(asset => [requiredString(asset.id), asset]));
            const channelsById = new Map(channels.map(channel => [requiredString(channel.id), channel]));
            const regions = records(production.audioRegions === undefined ? [] : production.audioRegions);
            for (const region of regions) {
              closed(region, "Production audio region",
                "id channelId sourceAssetId startTick durationTicks sourceStartFrame sourceFrameCount playbackMode gainDb mute",
                "pitchPolicy fadeInTicks fadeOutTicks");
              const { startTick, durationTicks, playbackMode, pitchPolicy, gainDb } = region;
              if (!integerIn(startTick, 0, Number.MAX_SAFE_INTEGER) ||
                  !integerIn(durationTicks, 1, Number.MAX_SAFE_INTEGER - startTick) ||
                  (playbackMode === "fit" ? pitchPolicy !== "preserve" && pitchPolicy !== "followRate"
                    : playbackMode !== "native" || pitchPolicy !== undefined) ||
                  typeof gainDb !== "number" || !(gainDb >= -120 && gainDb <= 24)) {
                invalid("Invalid Production audio region timing or playback fields.");
              }
              const owner = channelsById.get(requiredString(region.channelId));
              if ((owner?.kind !== "track" && owner?.kind !== "audioTrack") ||
                  audioMemberIssue(region, assetsById, durationTicks) !== null) {
                invalid("Invalid Production audio region channel, source frames or fades.");
              }
            }
            if (groups.length) {
              if (inspection.playback?.selectionIssues.length !== 0) invalid("Invalid Production audio Take membership.");
              const regionsById = new Map(regions.map(region => [requiredString(region.id), region]));
              const checkAnchor = takeGroupAnchorCheck(score, () => {});
              for (const group of groups) {
                closed(group, "Production audio Take Group", "id channelId startTick durationTicks takes comps activeCompId", "name sectionId visitSelections liveSelection takeSelectionHistory");
                if (group.sectionId !== undefined) identifier(group.sectionId);
                checkAnchor(group);
                for (const entry of records(group.visitSelections === undefined ? [] : group.visitSelections)) {
                  closed(entry, "Production saved Visit selection", "performancePlanId visitId compId");
                  identifier(entry.performancePlanId);
                  identifier(entry.visitId);
                  if (entry.compId !== null) identifier(entry.compId);
                }
                identifier(group.id);
                identifier(group.channelId);
                const { startTick, durationTicks } = group;
                if (!integerIn(startTick, 0, Number.MAX_SAFE_INTEGER) ||
                    !integerIn(durationTicks, 1, Number.MAX_SAFE_INTEGER - startTick) ||
                    (group.name !== undefined && typeof group.name !== "string")) invalid("Invalid Production audio Take Group.");
                if (group.liveSelection !== undefined) {
                  const policy = closed(group.liveSelection, "Production live selection", "mode", "candidates");
                  for (const candidate of records(policy.candidates === undefined ? [] : policy.candidates)) {
                    closed(candidate, "Production live selection candidate", "compId", "weight");
                    identifier(candidate.compId);
                  }
                }
                for (const entry of records(group.takeSelectionHistory === undefined ? [] : group.takeSelectionHistory)) {
                  closed(entry, "Production selection history entry", "sequence compId", "actorId recordedAt reason");
                  if (entry.compId !== null) identifier(entry.compId);
                  if (entry.actorId !== undefined) identifier(entry.actorId);
                  if ((entry.recordedAt !== undefined && typeof entry.recordedAt !== "string") ||
                      (entry.reason !== undefined && typeof entry.reason !== "string")) invalid("Invalid Production selection history metadata.");
                }
                const compIds = new Set(records(group.comps).map(comp => requiredString(comp.id)));
                inspectSavedTakeSelection(group, id => compIds.has(id));
                const takes = indexTakes(group, () => {});
                if (!takes.size) invalid("Production audio Take Group requires a candidate.");
                for (const take of takes.values()) {
                  closed(take, "Production audio Take candidate", "id kind audioRegionIds", "name laneOrder parentTakeId origin ratings");
                  if (take.parentTakeId !== undefined) identifier(take.parentTakeId);
                  if (take.origin !== undefined) {
                    const origin = closed(take.origin, "Production Take origin", "kind",
                      "actorId participantId sessionId proposalId commitEventId prompt createdAt model sourceUri");
                    if (!["human", "ai", "import", "derived", "unknown"].includes(origin.kind as string)) invalid("Invalid Production Take origin kind.");
                    for (const key of ["actorId", "participantId", "sessionId", "proposalId", "commitEventId"]) {
                      if (origin[key] !== undefined) identifier(origin[key]);
                    }
                    for (const key of ["prompt", "createdAt", "model", "sourceUri"]) {
                      if (origin[key] !== undefined && typeof origin[key] !== "string") invalid("Invalid Production Take origin text.");
                    }
                  }
                  for (const rating of records(take.ratings === undefined ? [] : take.ratings)) {
                    closed(rating, "Production Take rating", "evaluatorId score", "comment");
                    identifier(rating.evaluatorId);
                    if (typeof rating.score !== "number" || !(rating.score >= 0 && rating.score <= 1) ||
                        (rating.comment !== undefined && typeof rating.comment !== "string")) invalid("Invalid Production Take rating.");
                  }
                  identifier(take.id);
                  if (!["take", "variation", "alternative"].includes(take.kind as string) ||
                      (take.name !== undefined && typeof take.name !== "string") ||
                      (take.laneOrder !== undefined && !integerIn(take.laneOrder, 0, Number.MAX_SAFE_INTEGER)) ||
                      !Array.isArray(take.audioRegionIds) || !take.audioRegionIds.length) invalid("Invalid Production audio Take candidate.");
                  for (const ref of take.audioRegionIds) identifier(ref);
                }
                for (const comp of records(group.comps)) {
                  closed(comp, "Production audio Comp", "id compRegions outputAudioRegionIds outputMode", "name transitions");
                  identifier(comp.id);
                  if (comp.name !== undefined && typeof comp.name !== "string") invalid("Invalid Production Comp name.");
                  const sourceRanges: [number, number][] = [];
                  for (const segment of records(comp.compRegions)) {
                    closed(segment, "Production Comp map", "id kind startTick durationTicks",
                      segment.kind === "source" ? "takeId audioRegionId" : "");
                    identifier(segment.id);
                    const [from, to] = visitTickRange(segment.startTick, segment.durationTicks);
                    if (segment.kind !== "source") continue;
                    const last = sourceRanges.at(-1);
                    if (last !== undefined && last[1] === from) last[1] = to;
                    else sourceRanges.push([from, to]);
                  }
                  if (!Array.isArray(comp.outputAudioRegionIds)) invalid("Expected Production Comp output IDs.");
                  const transitions = records(comp.transitions === undefined ? [] : comp.transitions);
                  for (const transition of transitions) {
                    closed(transition, "Production Comp transition", "atTick startTick durationTicks curve");
                  }
                  if (comp.outputMode === "rendered" || transitions.length) continue;
                  const outputRanges = comp.outputAudioRegionIds.map(id => {
                    const output = regionsById.get(identifier(id));
                    if (output === undefined) invalid("Missing Production Comp output.");
                    return visitTickRange(output.startTick, output.durationTicks);
                  }).sort((a, b) => a[0] - b[0]);
                  let next = 0;
                  for (const [start, end] of sourceRanges) {
                    let cursor = start;
                    while (cursor < end && outputRanges[next]?.[0] === cursor) cursor = outputRanges[next++]![1];
                    if (cursor !== end) invalid("Production Comp outputs must exactly cover its source intervals.");
                  }
                  if (next !== outputRanges.length) invalid("Production Comp outputs must exactly cover its source intervals.");
                }
                if (records(group.comps).length) {
                  const cropChecks: OstfpAudioCropCheck[] = [];
                  validateAudioCompMaps(group, [startTick, startTick + durationTicks], takes, regionsById, assetsById,
                    () => {}, score, cropChecks, inspection.score.original);
                  if (cropChecks.some(check => check.status !== "exact" || check.gainStatus !== "exact" || check.fadeStatus !== "exact")) {
                    invalid("Production Comp output must match its source frames, gain and fades.");
                  }
                }
              }
              const visitIssue = groups.some(group => Array.isArray(group.visitSelections) && group.visitSelections.length)
                ? inspection.inspectAudioVisitOverrideDiagnostics(100000)[0] : undefined;
              if (visitIssue) throw new SdkError("SDK.INVALID_STRUCTURE",
                `Production audio Visit selection: ${visitIssue.code}.`, visitIssue.pointer);
              auditTakeIntervals(production, true, () => {}, (code, pointer) => {
                throw new SdkError("SDK.INVALID_STRUCTURE", `Production audio Take interval: ${code}.`, pointer);
              });
            }
          }
          const lanes = records(production.automation === undefined ? [] : production.automation);
          if (!reasons.length && lanes.some(lane => !["channel", "send"].includes(record(lane.target).kind as string))) {
            reasons.push("production-automation-target");
          } else if (!reasons.length) {
            for (const lane of lanes) {
              closed(lane, "Production mixer automation lane", "id target valueType interpolation points");
              const target = record(lane.target);
              closed(target, "Production mixer automation target",
                target.kind === "channel" ? "kind channelId parameter" : "kind sendId parameter");
              for (const point of records(lane.points)) closed(point, "Production mixer automation point", "atTick value");
            }
            if (lanes.length) inspection.inspectProductionAutomation(0);
            continue;
          }
        }
      }
      if ((production.devices !== undefined && (!Array.isArray(production.devices) || production.devices.length > 0)) ||
          channels.some(channel => Array.isArray(channel.deviceIds) && channel.deviceIds.length)) {
        reasons.push("production-device-routing");
      }
      if (!reasons.includes("production-audio-state") &&
          ["audioModel", "audioRegions", "audioTakeGroups"].some(key => Object.hasOwn(production, key))) {
        reasons.push("production-audio-state");
      }
      if (!reasons.length) reasons.push("production-configuration");
    } else if (role === "expression") {
      reasons.push("expression-state");
    } else if (role === "dsp") {
      const dsp = record(parseJson(inspection.readMember(documentPath).copyBytes()));
      reasons.push("dsp-graph");
      if (records(dsp.renderAlternatives ?? []).length) reasons.push("dsp-retained-render");
    } else {
      reasons.push("companion-role");
    }
    reviews.push(Object.freeze({ documentPath, role, reasons: Object.freeze(reasons) }));
  }
  return Object.freeze(reviews);
}

export async function prepareOstfpScoreMembers(inspection: OstfpInspection<CoreReadVersion>, score: ByteSequence, limits: OstfpLimits) {
  const manifestBytes = inspection.readMember("manifest.json").copyBytes();
  const manifest = record(parseJson(manifestBytes));
  const documents = records(manifest.documents);
  const identity = await score.identify();
  let updatedManifest = replaceValidatedNestedString(manifestBytes, "score", "sha256", identity.sha256, limits.maxExpandedBytes);
  const digests = new Map([[inspection.scorePath, identity.sha256]]);
  const trailingMembers: (readonly [string, ByteSequence])[] = [];
  const companions = documents.map((descriptor) => {
    const path = requiredString(descriptor.path);
    const role = requiredString(descriptor.role);
    const bytes = inspection.readMember(path).copyBytes();
    const document = record(parseJson(bytes));
    if (companionNeedsScoreReview(role, document)) {
      throw new SdkError("SDK.UNSUPPORTED_FORMAT", "OSTFP companion requires separate Score edit review.");
    }
    return { path, role, document, updated: replaceValidatedNestedString(
      bytes, "score", "sha256", identity.sha256, limits.maxExpandedBytes) };
  });
  const production = companions.find((companion) => companion.role === "productionSession");
  const productionIdentity = await production?.updated.identify();
  for (const [i, companion] of companions.entries()) {
    let updated = companion.updated;
    if (companion.document.productionSha256 !== undefined && productionIdentity !== undefined) {
      updated = replaceValidatedNestedString(
        updated.copyBytes(), null, "productionSha256", productionIdentity.sha256, limits.maxExpandedBytes);
    }
    const sha256 = (await updated.identify()).sha256;
    updatedManifest = replaceValidatedNestedString(
      updatedManifest.copyBytes(), "documents", "sha256", sha256, limits.maxExpandedBytes, i);
    digests.set(companion.path, sha256);
    trailingMembers.push([companion.path, updated]);
  }
  for (const descriptor of records(manifest.assets)) {
    const path = requiredString(descriptor.path);
    trailingMembers.push([path, inspection.readMember(path)]);
  }
  return { manifest: updatedManifest, score, trailingMembers: trailingMembers, digests };
}
