/** SDK semantic version, also reported in this binding's Implementation Profile. */
export const SDK_VERSION = "1.1.26" as const;
export { openProject, packageScore } from "./package.js";
export { describeCapabilities, selectOffer } from "./implementation-profile.js";
export { readOstfpDocumentBytes } from "./package.js";
export { makeEfficientProposal, makeFullProjectInventory, makeMusicalSnapshotInventory } from "./efficient_exchange.js";
export { sampleExpressionSourceLane, interpretExpressionVelocity, type ExpressionVelocityReview } from "./expression.js";
export { recordPackagedEqualityObservation, type EqualityObserver } from "./implementation-profile.js";
export { preflightPortableDspSerial, renderPortableDspSerial, type SerialDspInvocation,
  type SerialDspPreflight, type SerialDspPreflightInvocation } from "./dsp-render.js";
export { projectOstfpMusicalSnapshot } from "./musical-snapshot.js";
export { generateHarmony, materializeHarmonyCandidate, type HarmonyCandidate, type HarmonyGeneratedChord,
  type HarmonyGenerationContext, type HarmonyGenerationRequest, type HarmonyProvider, type HarmonyProviderResult } from "./music-generation.js";
export { materializeOstfpHarmonyCandidate, materializeOstfpMelodyCandidate, materializeOstfpPhraseCandidate } from "./package.js";
export { generateMelody, materializeMelodyCandidate, type MelodyCandidate, type MelodyGeneratedNote,
  type MelodyGenerationContext, type MelodyGenerationRequest, type MelodyProvider, type MelodyProviderResult } from "./melody-generation.js";
export { generateBass, materializeBassCandidate, type BassCandidate, type BassGeneratedNote, type BassGenerationContext,
  type BassGenerationRequest, type BassProvider, type BassProviderResult } from "./bass-generation.js";
export { generateRhythm, materializeRhythmCandidate, type RhythmCandidate, type RhythmGeneratedNote, type RhythmGenerationContext,
  type RhythmGenerationRequest, type RhythmHit, type RhythmProvider, type RhythmProviderResult } from "./rhythm-generation.js";
export { generatePhrase, materializePhraseCandidate, type PhraseCandidate, type PhraseGenerationRequest, type PhraseProviders } from "./phrase-generation.js";

import { SdkError } from "./errors.js";
export { SdkError } from "./errors.js";
export type { Diagnostic, DiagnosticCode } from "./errors.js";

/** Identity describes the complete original bytes; it grants no access. */
export interface ArtifactIdentity {
  readonly sha256: string;
  readonly byteLength: number;
}

function requireCount(value: number, label: string): void {
  if (!Number.isSafeInteger(value) || value < 0) {
    throw new SdkError(
      "SDK.INVALID_ARGUMENT",
      `${label} must be a non-negative safe integer.`,
    );
  }
}

/**
 * An owned byte snapshot, with an explicit per-capture resource bound.
 * Accepts local-realm Uint8Array views over ordinary ArrayBuffer only.
 * No source reference or mutable internal buffer is returned.
 */
export class ByteSequence {
  readonly #raw: Uint8Array<ArrayBuffer>;

  private constructor(raw: Uint8Array<ArrayBuffer>) {
    this.#raw = raw;
    Object.freeze(this);
  }

  static capture(source: Uint8Array, maxByteLength: number): ByteSequence {
    requireCount(maxByteLength, "maxByteLength");
    if (!(source instanceof Uint8Array)) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "source must be a Uint8Array.");
    }
    // Shared storage can change concurrently while a snapshot is being copied.
    // No unsupported claim of an atomic shared-memory snapshot is made.
    if (!(source.buffer instanceof ArrayBuffer)) {
      throw new SdkError(
        "SDK.UNSUPPORTED_BUFFER",
        "source must use a local-realm ordinary ArrayBuffer, not shared storage.",
      );
    }
    if (source.byteLength > maxByteLength) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "source exceeds maxByteLength.");
    }
    try {
      return new ByteSequence(new Uint8Array(source));
    } catch {
      throw new SdkError(
        "SDK.INVALID_ARGUMENT",
        "source could not be copied into an owned byte snapshot.",
      );
    }
  }

  get byteLength(): number {
    return this.#raw.byteLength;
  }

  /** Returns a new caller-owned buffer, never the stored buffer. */
  copyBytes(): Uint8Array<ArrayBuffer> {
    return new Uint8Array(this.#raw);
  }

  /**
   * Copies [offset, offset + length) without clamping or implicit truncation.
   * A zero-length range at the end is permitted. This is local memory access,
   * not the ResourceResolver or Efficient Exchange readBlobRange protocol.
   */
  copyRange(offset: number, length: number, maxResultBytes: number): Uint8Array<ArrayBuffer> {
    requireCount(offset, "offset");
    requireCount(length, "length");
    requireCount(maxResultBytes, "maxResultBytes");
    if (length > maxResultBytes) {
      throw new SdkError("SDK.RESOURCE_LIMIT", "range exceeds maxResultBytes.");
    }
    if (offset > this.byteLength || length > this.byteLength - offset) {
      throw new SdkError("SDK.OUT_OF_BOUNDS", "range is outside the complete snapshot.");
    }
    return this.#raw.slice(offset, offset + length);
  }

  async identify(): Promise<Readonly<ArtifactIdentity>> {
    const subtle = globalThis.crypto?.subtle;
    if (subtle === undefined) {
      throw new SdkError("SDK.CRYPTO_UNAVAILABLE", "Web Crypto SHA-256 is unavailable.");
    }
    let digest: ArrayBuffer;
    try {
      digest = await subtle.digest("SHA-256", this.#raw);
    } catch {
      throw new SdkError("SDK.CRYPTO_UNAVAILABLE", "Web Crypto SHA-256 did not complete.");
    }
    const sha256 = Array.from(new Uint8Array(digest), (v) => v.toString(16).padStart(2, "0")).join("");
    return Object.freeze({ sha256, byteLength: this.byteLength });
  }
}

/** Copies the input before awaiting a digest, so later caller mutation is isolated. */
export async function identifyBytes(
  source: Uint8Array,
  maxByteLength: number,
): Promise<Readonly<ArtifactIdentity>> {
  return ByteSequence.capture(source, maxByteLength).identify();
}

export { addCoreSubtitle, inspectCore, previewCoreSubtitleAddition, previewCoreSubtitleEdit, previewCoreSubtitleRemoval, previewCoreTitleEdit, removeCoreSubtitle, replaceCandidateCoreTitle, replaceCoreSubtitle, replaceCoreTitle, setCandidateCoreSubtitle } from "./core.js";
export type { CoreInspection, CoreSubtitleEditPreview, CoreSubtitlePresenceEditPreview, CoreTitleEditPreview } from "./core.js";
export { inspectOstfpPrefix } from "./ostfp.js";
export { attachBaselineGenerationContext, authorBaselineGenerationContext, GenerationSubmissionLedger, correlateGenerationCandidate, correlateGenerationOffer, inspectGenerationCancellationReply, inspectGenerationCandidateBinding, inspectGenerationCapabilities, inspectGenerationClientJob, inspectGenerationDiagnostic, inspectGenerationJobHistory, inspectGenerationJobState, inspectGenerationProjectArtifact, inspectGenerationStatusReply, inspectGenerationSubmission, inspectGenerationSubmitBinding, validateBaselineActiveGenerationContext, inspectEditionGenerationContext, validateGenerationCandidate, verifyGenerationRequestMember } from "./generation_exchange.js";
export type { GenerationCandidateDiagnostic, GenerationProjectArtifactInspection } from "./generation_exchange.js";
export { commitGenerationProviderCandidate, commitGenerationProviderJobState, commitGenerationProviderSubmit, respondGenerationProviderJob, restoreGenerationProviderCheckpoint, saveGenerationProviderCheckpoint } from "./generation_exchange.js";
export type { GenerationProviderJob } from "./generation_exchange.js";
export type { OstfpPrefixInspection } from "./ostfp.js";

export { addOstfpScoreSubtitle, inspectOstfp, previewOstfpScoreSubtitleAddition, previewOstfpScoreSubtitleEdit, previewOstfpScoreSubtitleRemoval, previewOstfpScoreTitleEdit, removeOstfpScoreSubtitle, replaceMinimalOstfpScoreTitle, replaceOstfpScoreSubtitle, replaceOstfpScoreTitle, validateCandidateAudioTakeGroups, validateOstfpAudioTakeGroups } from "./package.js";
export type { OstfpAudioSelectionDiagnostic, OstfpScoreSubtitleEditPreview, OstfpScoreSubtitlePresenceEditPreview, OstfpScoreTitleEditPreview, OstfpScoreTitleImpact } from "./package.js";
export type { OstfpInspection, OstfpAutomationValue, OstfpAudioVisitInspection, OstfpAudioCropCheck, OstfpAudioVisitSegment, OstfpAudioVisitSlice, OstfpNativePhase, OstfpLiveAudioOptions, OstfpLiveAudioInspection, OstfpPlaybackInspection, OstfpPlaybackAtInspection, OstfpVisitPlaybackInspection, OstfpFixedVisitEvents, OstfpMidiEntryWarning, OstfpMidiEntryOrder, OstfpMidiEntryState, OstfpMidiEntryProgram, OstfpVisitScoreTrackInspection, OstfpPlaybackRouteAt, OstfpPlaybackRoutingAt, OstfpSoloInspection, OstfpPlaybackAtRegion, OstfpPlaybackRegionInspection, OstfpStoredRenderersInspection, OstfpNativeStateInspection, OstfpRenderAlternativeInspection, OstfpPortableDeviceInspection, OstfpProductionRoute, OstfpProductionRoutingInspection, OstfpPortableRoutingInspection, OstfpSidechainInspection, OstfpResourceMetadataIssue, OstfpResourceUseInspection, UnboundOstfpResource } from "./package.js";
export type { OstfpLimits } from "./zip.js";
export type { OpenedOstfp } from "./package.js";
export { inspectOstfpMigrationSource } from "./package.js";
export type { CoreTakeGroupDiagnostic } from "./validation.js";
export { inspectSuppliedCoreResource, inspectCoreMigrationSource, inspectNativeCoreCandidate, inspectNativeCoreDraft, validateCoreSongReferences,
  validateCoreSpecialTrackReferences, validateCoreTakeGroups, validateCandidateCoreTakeGroups, validateCoreVocalReferences } from "./validation.js";
export { migrateCoreWithSuppliedResources, migrateDraftCoreToCandidate, migrateDraftOstfpToCandidate, projectCandidateCoreToBaseline, projectCandidateOstfpToBaseline,
  verifyCandidateAudioRenderMigration } from "./conversion.js";
export { inspectEditionOstfp, inspectNativeOstfpCandidate, replaceCandidateScoreTitle, setCandidateScoreSubtitle } from "./package.js";
export {
  replaceOstfpPluginState, replaceOstfpSidechainGain, replaceOstfpDeviceAutomationPoint, insertOstfpDeviceAutomationPoint,
  removeOstfpDeviceAutomationPoint,
} from "./package.js";
export { validateCoreInterchange, validateCoreResourceStructure } from "./validation.js";
export { validateOstfp, validateOstfpCoreResourceStructure, validateOstfpManifestAssetStructure, validateOstfpManifestStructure, validateOstfpResourceStructure } from "./package.js";
export { preflightEditionOstfp, validateEditionOstfp, type EditionOstfpPreflight, type EditionOstfpValidationReport } from "./edition-ostfp-validation.js";
export { readCoreSourceFramePositions, readCoreSourceTickPositions, type CoreSourceFramePosition, type CoreSourceTickPosition, type OstfpFitAudioRegionFrame, type OstfpNativeAudioRegionPlacement, type OstfpPlanSourceTick } from "./package.js";
export { extractOstfpInterchangeOriginal } from "./package.js";
export { authorMigratedGenerationContext, authorMigratedGenerationRequest, extractOstfpMigrationEvidence, inspectMigratedGenerationLineage, planOstfpGenerationReissue } from "./conversion.js";
export { appendCandidateHistorySnapshot, authorMigratedReproducibilitySubject, restoreCandidateHistorySnapshot, restoreCandidateMigrationSource, restoreDraftHistorySnapshot, restoreDraftMigrationSource } from "./conversion.js";
export type { MigratedGenerationSelection } from "./conversion.js";
export { authorBaselineProjectionProvenance, extractDraftOstfpBaselineBlockedCompanions, extractOstfpMigrationReviewCompanions, inspectDraftAudioRenderProvenance, inspectDraftHistoryProject, inspectDraftHistorySnapshot, inspectDraftOstfpBaselineCompanions, matchesMigrationHistoryMember, migrateCoreToNativeDraft, migrateOstfpToNativeDraft, planNativeOstfpMigration, projectDraftCoreToBaseline, projectDraftOstfpToBaseline, projectOstfpToScore, validateBaselineAudioRenderProjections, validateDraftAudioRenderMigrations, validateDraftAudioRenderScoreEdits, verifyBaselineAudioRenderProjection, verifyBaselinePreparedSessionProjection, verifyDraftAudioRenderMigration, verifyDraftAudioRenderScoreEdit } from "./conversion.js";
export type { DraftAudioRenderMigrationDiagnostic, DraftAudioRenderProvenanceLimits, DraftAudioRenderProvenanceHop, DraftAudioRenderProvenanceDiagnostic } from "./conversion.js";
export { validateNativeOstfpHistory } from "./native-history.js";
export { appendCandidateHistorySnapshotAndReissueEvidence, AudioModelPlaybackError, attachDraftPackageEvidence, inspectNativeOstfpDraft, replaceCandidatePackageTitleAndReissueEvidence, replaceDraftPackageTitleAndReissueEvidence, replaceDraftScoreTitleAndReissueEvidence, setDraftScoreSubtitleAndReissueEvidence, validateCandidateAudioModel, validateDraftAudioModel, validateOstfpAudioModel } from "./package.js";
export type { BaselineAudioRenderReplayOptions, BaselinePreparedSessionProjection, DraftOstfpBaselineProjectionOptions } from "./conversion.js";
export type { DraftAudioModelDeferredRender, DraftAudioModelDiagnostic } from "./package.js";
export type { DraftScoreMetadataEditOptions } from "./package.js";
export type { PackageEvidenceRole } from "./package-evidence.js";
export { authorDraftEvidence, verifyDraftEvidence, type DraftEvidenceInput } from "./native-evidence.js";
export { authorDraftGenerationRequest, verifyDraftGenerationRequest, inspectCandidateGenerationInput, type DraftGenerationInput } from "./native-generation.js";
export { inspectDraftCandidateRenderDependencies, authorDraftGenerationCandidate, authorDraftGenerationOutcome, verifyDraftGenerationOutcome, type DraftGenerationArtifacts } from "./native-generation.js";
export { DraftCandidateReportReissueError } from "./native-generation.js";
export { verifyDraftCandidateRenderReplacement, verifyDraftRenderReplacementPackageScope, verifyDraftGenerationNoteScope, verifyDraftGenerationPackageScope } from "./native-generation.js";
export { adoptDraftDspFallbackReplacement, adoptDraftGenerationCandidate, adoptDraftRenderReplacementCandidate,
  initializeDraftAdoption, readDraftAdoption } from "./native-adoption.js";
export { authorBaselinePreparedSession, attachDraftSessionSnapshot, authorDraftSessionSnapshot, inspectScorePerformancePlanRoute, verifyDraftSessionSnapshot, type BaselineSessionParticipant, type DraftSessionInput } from "./native-session.js";
export { inspectBaselineSessionStateEvent, projectDraftSessionLifecycleToBaseline, verifyBaselineSessionStateHistory, verifyDraftSessionLifecycle, type BaselineSessionEventEvidence } from "./native-session.js";
export { commitBaselineSessionStateEvent, initializeBaselineSessionHistory, readBaselineSessionHistory } from "./baseline-session-storage.js";
export { checkImplementationOffer, inspectImplementationProfile, inspectImplementationProfileEvidence, inspectPackagedObservationAvailability, PcmComparisonUnavailableError, pcmWaveS16leDecoder, pcmWaveS24leDecoder, recomputeImplementationObservationEquality, recomputeImplementationObservationPcm, recomputePackagedObservation, validateReproducibilityGraph, verifyImplementationObservationBindings, verifyPackagedPcmAudit, verifyPackagedPcmAuditOrigins, verifyPcmAuditRecord, verifyPcmAuditScope, type ImplementationOfferRequest, type ImplementationOfferRequirement, type ObservationEvidenceOptions, type PackagedObservationEvidenceOptions } from "./implementation-profile.js";
export { bindOstfpProductionWave, stageOstfpNativeAudioRegionCrop, stageOstfpNativeAudioRegionMove,
  stageOstfpAudioVisitCompSelection, clearOstfpAudioVisitCompSelection, type ProductionWaveEvidenceReview } from "./production-audio.js";
export { evaluateDraftCoreTimeMap, evaluateDraftOstfpTimeMap, type DraftTimeCoordinate } from "./native-time-map.js";
export { LiteCollapseError, collapseToLite, convertCoreToLite, convertLiteToCore, convertOstfpToLite, expandLite, expandLiteBytes, projectCoreToLite, projectOstfpToLite } from "./lite.js";
export type { LiteCollapseIssue, LiteCollapseReason, LiteConversionLocations, LiteOmittedSongField } from "./lite.js";
export { inspectEfficientInventoryRequest } from "./efficient_exchange.js";
export type { EfficientInventoryRequest, InventoryMemberAvailability } from "./efficient_exchange.js";
export { assembleEfficientBlob, inspectBoundInventory, inspectEfficientBlobChunk, inspectEfficientBlobRequest, inspectEfficientInventoryResponse, makeEfficientBlobChunk, readBlobRange } from "./efficient_exchange.js";
export { restoreEfficientBlobChunk } from "./efficient_exchange.js";
export { inspectEfficientFragmentRequest } from "./efficient_exchange.js";
export { resolveEfficientFragment } from "./efficient_exchange.js";
export { inspectEfficientFragmentResponse } from "./efficient_exchange.js";
export { verifyEfficientFragmentValues } from "./efficient_exchange.js";
export { reconstructEfficientBlobRecipe } from "./efficient_exchange.js";
export { inspectEfficientProposal } from "./efficient_exchange.js";
export { checkEfficientProposalResources } from "./efficient_exchange.js";
export { EfficientTransactionStore, makeEfficientProposalStatus } from "./efficient_transactions.js";
export type { EfficientTransactionSnapshot } from "./efficient_transactions.js";
export { inspectEfficientTransactionRequest } from "./efficient_exchange.js";
export { advanceEfficientProposalStatus, inspectEfficientProposalStatus } from "./efficient_exchange.js";
export { EfficientCommitHost } from "./efficient_commit.js";
export type { EfficientCommitReceipt } from "./efficient_commit.js";
export { inspectEfficientCommitRequest, inspectEfficientCommitResult, makeEfficientCommitResult } from "./efficient_exchange.js";
export { saveEfficientCheckpoint } from "./efficient_checkpoint_storage.js";
export type { EfficientCheckpointRecord, EfficientCheckpointStorage, EfficientCheckpointWrite } from "./efficient_checkpoint_storage.js";
export { compareCandidateFrameDurationLimit, compareCandidateSourceDurationLimit, compareDraftVisitDurationLimit } from "./generation_exchange.js";
export { draftVst3ToolDiscoveryId, encodeDraftToolProposalRequest, negotiateDraftTool, parseDraftToolDescription,
  parseDraftToolProposalRequest } from "./tool-negotiation.js";
export type { ToolCapabilities, ToolOperation, ToolProposalRequest } from "./tool-negotiation.js";
export { parseDraftToolParameterCatalog } from "./tool-parameter-catalog.js";
export { parseDraftGlobalMixInventory } from "./tool-global-inventory.js";
export type { DraftGlobalMixInventory } from "./tool-global-inventory.js";
export { selectDraftGlobalMixParameters } from "./tool-global-inventory.js";
export type { DraftGlobalMixParameterQuery, DraftGlobalMixParameterSelection } from "./tool-global-inventory.js";
export { previewDraftGlobalMixBatch } from "./tool-global-batch.js";
export type { DraftGlobalMixBatchPreview } from "./tool-global-batch.js";
export { checkDraftToolParameterProposal } from "./tool-parameter-proposal.js";
export type { DraftToolParameterBlock, DraftToolParameterDecision } from "./tool-parameter-proposal.js";
export type { DraftToolParameter, DraftToolParameterCatalog } from "./tool-parameter-catalog.js";
export { DraftVelocityHost, inspectDraftCoreCompNoteLinks, parseDraftVelocityChanges, planDraftVelocityClipEdits, resolveDraftCoreCompOutputNotes, resolveDraftCoreVelocityCompSpans, resolveDraftVelocityCompSpans, resolveDraftVelocityOwnerNotes, resolveDraftVelocityOwnerSpans, resolveDraftVelocityScope, resolveDraftVelocityTargetRange,
  writeDraftCoreCompOutputVelocities, writeDraftCoreNoteVelocities, writeDraftCoreVelocityBatch } from "./tool-velocity-host.js";
export type { DraftClipVelocityEdit, DraftOwnedVelocityChange, DraftToolTake, DraftVelocityChange, DraftVelocityCompRegion, DraftVelocityOwnerNotes, DraftVelocityOwnerSpan, DraftVelocityScopeNote, DraftVelocityWriteTarget } from "./tool-velocity-host.js";
export { encodeDraftScaleContext, parseDraftScaleAdditions, readDraftScaleContext, stageDraftScaleAdditions, writeDraftCoreScaleAdditions } from "./tool-scale.js";
export { DraftOstfpScaleHost } from "./tool-scale-host.js";
export { verifyDraftDspFallbackReplacement } from "./dsp-fallback-replacement.js";
export { type OstfpNativeRestoreRequest, assessOstfpNativeRestore } from "./ostfp-native-restore.js";
export { inspectOstfpHostInventory, inspectSuppliedOstfpExternalAsset } from "./ostfp-host-inventory.js";
export { parseDraftNoteSplits, stageDraftNoteSplits, writeDraftCoreNoteSplits } from "./tool-note-split.js";
export type { DraftNoteSplit, DraftSplitNote } from "./tool-note-split.js";
export type { DraftScaleAddition, DraftScalePlacement } from "./tool-scale.js";
export { inspectCandidateAudioCompSelection, inspectOstfpAudioCompSelection, writeCandidateAudioCompSelection, writeOstfpAudioCompSelection, transferReviewedProductionHostExtension, addCandidateProductionHostExtension, removeCandidateProductionHostExtension, replaceCandidateProductionHostExtension, inspectOstfpProductionHostExtension, inspectOstfpToolsEditScope, inspectOstfpVelocityEditScope, OstfpVelocityEditReviewError, writeOstfpCompOutputVelocities, writeOstfpNoteSplits, writeOstfpNoteVelocities, writeOstfpScaleAdditions, writeOstfpVelocityBatch } from "./package.js";
export type { OstfpNativeSidechainBindingStatus, OstfpNativeSidechainPort, OstfpProductionDeviceSlot, OstfpProductionSidechain } from "./package.js";
export type { OstfpVelocityEditReview } from "./package.js";

export { readLiteNoteWindow, type LiteWindowNote } from "./lite-note-window.js";
export { readCoreMidiEventWindow, type CoreWindowMidiEvent, readCorePhonemeWindow, type CoreWindowPhoneme, readCoreLyricWindow, type CoreLyricWindow, type CoreWindowAlignment, readCoreNoteWindow, readCoreVisitNoteWindow, type CoreWindowNote, type CoreVisitNote } from "./validation.js";

export { ProjectSyncClient, ProjectSyncHost } from "./tool-project-sync.js";
export type { ProjectSyncSnapshot } from "./tool-project-sync.js";
export { ExternalOstfSession } from "./external-session.js";
export { AiConnectionManager } from "./ai-connection.js";
export { createGenerationExchangeAiAdapter } from "./generation-ai-adapter.js";
export { readGenerationProviderSubmission } from "./generation_exchange.js";
export { inspectDraftTrackFreezes, type DraftTrackFreezeInspection, type DraftTrackFreezeRecordInspection } from "./track-freeze.js";
export { inspectDraftOstfpTrackFreezes, type DraftBoundTrackFreeze, type DraftOstfpTrackFreezeInspection } from "./track-freeze.js";
export { stageDraftTrackFreeze, stageDraftTrackRerender, type DraftTrackFreezeRequest, type DraftTrackFreezeStaging } from "./track-freeze.js";
export { stageDraftTrackUnfreeze, stageDraftTrackUnfreezeAll,
  type DraftTrackUnfreezeStaging, type DraftTrackUnfreezeAllStaging } from "./track-freeze.js";
export { convertCoreToLiteResult, convertOstfpToLiteResult, type ConversionResult } from "./lite.js";
export { MusicXmlTempoError } from "./musicxml-tempo.js";
export {
  previewMusicXmlInitialTempo, stageMusicXmlInitialTempo,
  type MusicXmlInitialTempoPreview, type MusicXmlTempoOptions, type MusicXmlTempoResult, type MusicXmlTempoStageOptions,
} from "./musicxml-tempo-stage.js";
export {
  previewMusicXmlRepeat, stageMusicXmlRepeat, type MusicXmlRepeatOptions, type MusicXmlRepeatPreview,
  type MusicXmlRepeatResult, type MusicXmlRepeatStageOptions,
} from "./musicxml-repeat-stage.js";
export { previewMusicXmlOstfpRepeat, stageMusicXmlOstfpRepeat, type MusicXmlOstfpRepeatPreview,
  type MusicXmlOstfpRepeatOptions, type MusicXmlOstfpRepeatStageOptions, type MusicXmlOstfpRepeatResult } from "./musicxml-repeat-package.js";

export { stageCoreNotePlacements, type CoreNotePlacement, type CoreNotePlacementOptions } from "./note-staging.js";

export { stageNotationMelody, stagePianoScore, stageNotationSpelling, stageNotationBeams, stageNotationEnding, stageNotationRepeats, stageNotationJump, stageNotationMarks, stageNotationPhrasing, stageNotationGraceNotes, stageNotationCourtesyAccidentals, stageNotationSplits, stageNotationRests, exportNotationMultiMeasureRests, stageNotationMultiMeasureRests, readNotationMultiMeasureRests, stageNotationTransposition } from "./notation-melody.js";
