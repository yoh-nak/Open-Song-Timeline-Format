<a id="ostf-sdk-public-api-index"></a>
# SDKの公開API宣言一覧

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/PUBLIC_API_INDEX.md) [![日本語](../../../images/nav/lang-ja.svg)](PUBLIC_API_INDEX.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/PUBLIC_API_INDEX.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/sdk/PUBLIC_API_INDEX.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../sdk/PUBLIC_API_INDEX.md)



[プログラミング言語によるイラストレーション](../../../../sdk/reference/README.ja.md) 音楽作業から始めるか、いつ使うか、何を提供するか、その宣言を読む名前を選択します。TypeScript インデックスには、タイプのみの輸出が含まれています。Python インデックスは、名前をカバーします。 `ostf_sdk.__all__`. [操作セマンティック、制限と例](API_REFERENCE.md)

<a id="typescript--javascript"></a>
## タイトル / JavaScript

| 公名 | 宣言 |
|---|---|
| `ArtifactIdentity` | [index.ts](../../../../sdk/typescript/src/index.ts#L17) |
| `AudioModelPlaybackError` | [package.ts](../../../../sdk/typescript/src/package.ts#L4872) |
| `BaselineAudioRenderReplayOptions` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1095) |
| `BaselinePreparedSessionProjection` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L873) |
| `BaselineSessionEventEvidence` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L383) |
| `BaselineSessionParticipant` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L377) |
| `ByteSequence` | [index.ts](../../../../sdk/typescript/src/index.ts#L36) |
| `CoreInspection` | [core.ts](../../../../sdk/typescript/src/core.ts#L16) |
| `CoreLyricWindow` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1803) |
| `CoreSubtitleEditPreview` | [core.ts](../../../../sdk/typescript/src/core.ts#L207) |
| `CoreSubtitlePresenceEditPreview` | [core.ts](../../../../sdk/typescript/src/core.ts#L215) |
| `CoreTakeGroupDiagnostic` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1324) |
| `CoreTitleEditPreview` | [core.ts](../../../../sdk/typescript/src/core.ts#L148) |
| `CoreVisitNote` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1706) |
| `CoreWindowAlignment` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1795) |
| `CoreWindowMidiEvent` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1924) |
| `CoreWindowNote` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1607) |
| `CoreWindowPhoneme` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1852) |
| `Diagnostic` | [errors.ts](../../../../sdk/typescript/src/errors.ts#L19) |
| `DiagnosticCode` | [errors.ts](../../../../sdk/typescript/src/errors.ts#L2) |
| `DraftAudioModelDeferredRender` | [package.ts](../../../../sdk/typescript/src/package.ts#L3026) |
| `DraftAudioModelDiagnostic` | [package.ts](../../../../sdk/typescript/src/package.ts#L3021) |
| `DraftAudioRenderMigrationDiagnostic` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1084) |
| `DraftAudioRenderProvenanceDiagnostic` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1467) |
| `DraftAudioRenderProvenanceHop` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1463) |
| `DraftAudioRenderProvenanceLimits` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1456) |
| `DraftCandidateReportReissueError` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L507) |
| `DraftClipVelocityEdit` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L25) |
| `DraftEvidenceInput` | [出身証明書](../../../../sdk/typescript/src/native-evidence.ts#L7) |
| `DraftGenerationArtifacts` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L109) |
| `DraftGenerationInput` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L11) |
| `DraftNoteSplit` | [ツールノート-split.ts](../../../../sdk/typescript/src/tool-note-split.ts#L13) |
| `DraftOstfpBaselineProjectionOptions` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L878) |
| `DraftOstfpScaleHost` | [ツールスケールホスト](../../../../sdk/typescript/src/tool-scale-host.ts#L10) |
| `DraftOwnedVelocityChange` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L192) |
| `DraftScaleAddition` | [ツールスケール.ts](../../../../sdk/typescript/src/tool-scale.ts#L6) |
| `DraftScalePlacement` | [ツールスケール.ts](../../../../sdk/typescript/src/tool-scale.ts#L14) |
| `DraftScoreMetadataEditOptions` | [package.ts](../../../../sdk/typescript/src/package.ts#L3163) |
| `DraftSessionInput` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L8) |
| `DraftSplitNote` | [ツールノート-split.ts](../../../../sdk/typescript/src/tool-note-split.ts#L7) |
| `DraftTimeCoordinate` | [native-time マップ](../../../../sdk/typescript/src/native-time-map.ts#L9) |
| `DraftToolTake` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L7) |
| `DraftVelocityChange` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L19) |
| `DraftVelocityCompRegion` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L68) |
| `DraftVelocityHost` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L368) |
| `DraftVelocityOwnerNotes` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L182) |
| `DraftVelocityOwnerSpan` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L60) |
| `DraftVelocityScopeNote` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L54) |
| `DraftVelocityWriteTarget` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L187) |
| `EfficientCheckpointRecord` | [efficient_checkpoint_storage.ts](../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L4) |
| `EfficientCheckpointStorage` | [efficient_checkpoint_storage.ts](../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L10) |
| `EfficientCheckpointWrite` | [efficient_checkpoint_storage.ts](../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L17) |
| `EfficientCommitHost` | [efficient_commit.ts](../../../../sdk/typescript/src/efficient_commit.ts#L46) |
| `EfficientCommitReceipt` | [efficient_commit.ts](../../../../sdk/typescript/src/efficient_commit.ts#L11) |
| `EfficientInventoryRequest` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L18) |
| `EfficientTransactionSnapshot` | [efficient_transactions.ts](../../../../sdk/typescript/src/efficient_transactions.ts#L12) |
| `EfficientTransactionStore` | [efficient_transactions.ts](../../../../sdk/typescript/src/efficient_transactions.ts#L31) |
| `EqualityObserver` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L844) |
| `ExpressionVelocityReview` | [expression.ts](../../../../sdk/typescript/src/expression.ts#L142) |
| `GenerationCandidateDiagnostic` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1061) |
| `GenerationProjectArtifactInspection` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L23) |
| `GenerationProviderJob` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2019) |
| `GenerationSubmissionLedger` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1085) |
| `ImplementationOfferRequest` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1283) |
| `ImplementationOfferRequirement` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1274) |
| `InventoryMemberAvailability` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L108) |
| `LiteCollapseError` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L522) |
| `LiteCollapseIssue` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L514) |
| `LiteCollapseReason` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L512) |
| `LiteConversionLocations` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L14) |
| `LiteOmittedSongField` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L49) |
| `LiteWindowNote` | [ウィンドウ ウィンドウ ウィンドウ](../../../../sdk/typescript/src/lite-note-window.ts#L4) |
| `MigratedGenerationSelection` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L182) |
| `ObservationEvidenceOptions` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L743) |
| `OstfpAudioCropCheck` | [package.ts](../../../../sdk/typescript/src/package.ts#L235) |
| `OstfpAudioSelectionDiagnostic` | [package.ts](../../../../sdk/typescript/src/package.ts#L154) |
| `OstfpAudioVisitInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L249) |
| `OstfpAudioVisitSegment` | [package.ts](../../../../sdk/typescript/src/package.ts#L201) |
| `OstfpAudioVisitSlice` | [package.ts](../../../../sdk/typescript/src/package.ts#L218) |
| `OstfpAutomationValue` | [package.ts](../../../../sdk/typescript/src/package.ts#L270) |
| `OstfpFixedVisitEvents` | [package.ts](../../../../sdk/typescript/src/package.ts#L367) |
| `OstfpInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L390) |
| `OstfpLimits` | [zip.ts](../../../../sdk/typescript/src/zip.ts#L18) |
| `OstfpLiveAudioInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L262) |
| `OstfpLiveAudioOptions` | [package.ts](../../../../sdk/typescript/src/package.ts#L256) |
| `OstfpMidiEntryOrder` | [package.ts](../../../../sdk/typescript/src/package.ts#L342) |
| `OstfpMidiEntryProgram` | [package.ts](../../../../sdk/typescript/src/package.ts#L360) |
| `OstfpMidiEntryState` | [package.ts](../../../../sdk/typescript/src/package.ts#L350) |
| `OstfpMidiEntryWarning` | [package.ts](../../../../sdk/typescript/src/package.ts#L329) |
| `OstfpNativePhase` | [package.ts](../../../../sdk/typescript/src/package.ts#L209) |
| `OstfpNativeStateInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L176) |
| `OstfpPlaybackAtInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L307) |
| `OstfpPlaybackAtRegion` | [package.ts](../../../../sdk/typescript/src/package.ts#L279) |
| `OstfpPlaybackInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L168) |
| `OstfpPlaybackRegionInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L146) |
| `OstfpPlaybackRouteAt` | [package.ts](../../../../sdk/typescript/src/package.ts#L289) |
| `OstfpPlaybackRoutingAt` | [package.ts](../../../../sdk/typescript/src/package.ts#L301) |
| `OstfpPortableDeviceInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L119) |
| `OstfpPortableRoutingInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L112) |
| `OstfpPrefixInspection` | [ostfp.ts](../../../../sdk/typescript/src/ostfp.ts#L3) |
| `OstfpProductionDeviceSlot` | [package.ts](../../../../sdk/typescript/src/package.ts#L422) |
| `OstfpProductionRoute` | [package.ts](../../../../sdk/typescript/src/package.ts#L130) |
| `OstfpProductionRoutingInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L138) |
| `OstfpRenderAlternativeInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L183) |
| `OstfpResourceMetadataIssue` | [package.ts](../../../../sdk/typescript/src/package.ts#L86) |
| `OstfpResourceUseInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L93) |
| `OstfpScoreSubtitleEditPreview` | [package.ts](../../../../sdk/typescript/src/package.ts#L4087) |
| `OstfpScoreSubtitlePresenceEditPreview` | [package.ts](../../../../sdk/typescript/src/package.ts#L4089) |
| `OstfpScoreTitleEditPreview` | [package.ts](../../../../sdk/typescript/src/package.ts#L4086) |
| `OstfpScoreTitleImpact` | [package.ts](../../../../sdk/typescript/src/package.ts#L4067) |
| `OstfpSidechainInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L104) |
| `OstfpSoloInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L294) |
| `OstfpStoredRenderersInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L196) |
| `OstfpVelocityEditReview` | [package.ts](../../../../sdk/typescript/src/package.ts#L5254) |
| `OstfpVelocityEditReviewError` | [package.ts](../../../../sdk/typescript/src/package.ts#L5260) |
| `OstfpVisitPlaybackInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L381) |
| `OstfpVisitScoreTrackInspection` | [package.ts](../../../../sdk/typescript/src/package.ts#L316) |
| `PackageEvidenceRole` | [パッケージ証拠.ts](../../../../sdk/typescript/src/package-evidence.ts#L9) |
| `PackagedObservationEvidenceOptions` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L749) |
| `PcmComparisonUnavailableError` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L944) |
| `ProjectSyncClient` | [ツールプロジェクト - sync.ts](../../../../sdk/typescript/src/tool-project-sync.ts#L105) |
| `ProjectSyncHost` | [ツールプロジェクト - sync.ts](../../../../sdk/typescript/src/tool-project-sync.ts#L11) |
| `ProjectSyncSnapshot` | [ツールプロジェクト - sync.ts](../../../../sdk/typescript/src/tool-project-sync.ts#L4) |
| `SDK_VERSION` | [index.ts](../../../../sdk/typescript/src/index.ts#L2) |
| `SdkError` | [errors.ts](../../../../sdk/typescript/src/errors.ts#L24) |
| `SerialDspInvocation` | [トップページ > トップページ >](../../../../sdk/typescript/src/dsp-render.ts#L110) |
| `ToolCapabilities` | [ツール交渉.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L12) |
| `ToolOperation` | [ツール交渉.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L6) |
| `ToolProposalRequest` | [ツール交渉.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L17) |
| `UnboundOstfpResource` | [package.ts](../../../../sdk/typescript/src/package.ts#L80) |
| `addCandidateProductionHostExtension` | [package.ts](../../../../sdk/typescript/src/package.ts#L5555) |
| `addCoreSubtitle` | [core.ts](../../../../sdk/typescript/src/core.ts#L269) |
| `addOstfpScoreSubtitle` | [package.ts](../../../../sdk/typescript/src/package.ts#L5110) |
| `adoptDraftDspFallbackReplacement` | [養子縁組:TS](../../../../sdk/typescript/src/native-adoption.ts#L91) |
| `adoptDraftGenerationCandidate` | [養子縁組:TS](../../../../sdk/typescript/src/native-adoption.ts#L60) |
| `adoptDraftRenderReplacementCandidate` | [養子縁組:TS](../../../../sdk/typescript/src/native-adoption.ts#L75) |
| `advanceEfficientProposalStatus` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1375) |
| `appendCandidateHistorySnapshot` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L369) |
| `appendCandidateHistorySnapshotAndReissueEvidence` | [package.ts](../../../../sdk/typescript/src/package.ts#L3133) |
| `assembleEfficientBlob` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L430) |
| `attachBaselineGenerationContext` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L287) |
| `attachDraftPackageEvidence` | [package.ts](../../../../sdk/typescript/src/package.ts#L3088) |
| `attachDraftSessionSnapshot` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L266) |
| `authorBaselineGenerationContext` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L259) |
| `authorBaselinePreparedSession` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L678) |
| `authorBaselineProjectionProvenance` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1191) |
| `authorDraftEvidence` | [出身証明書](../../../../sdk/typescript/src/native-evidence.ts#L14) |
| `authorDraftGenerationCandidate` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L520) |
| `authorDraftGenerationOutcome` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L114) |
| `authorDraftGenerationRequest` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L54) |
| `authorDraftSessionSnapshot` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L48) |
| `authorMigratedGenerationContext` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L151) |
| `authorMigratedGenerationRequest` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L236) |
| `authorMigratedReproducibilitySubject` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L767) |
| `checkEfficientProposalResources` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1240) |
| `checkImplementationOffer` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1307) |
| `collapseToLite` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L548) |
| `commitBaselineSessionStateEvent` | [ベースラインセッションストレージ](../../../../sdk/typescript/src/baseline-session-storage.ts#L74) |
| `commitGenerationProviderCandidate` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2185) |
| `commitGenerationProviderJobState` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2292) |
| `commitGenerationProviderSubmit` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2133) |
| `compareCandidateFrameDurationLimit` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1417) |
| `compareCandidateSourceDurationLimit` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1392) |
| `compareDraftVisitDurationLimit` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1433) |
| `convertCoreToLite` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L38) |
| `convertLiteToCore` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L27) |
| `convertOstfpToLite` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L125) |
| `correlateGenerationCandidate` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1888) |
| `correlateGenerationOffer` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1297) |
| `describeCapabilities` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L16) |
| `draftVst3ToolDiscoveryId` | [ツール交渉.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L4) |
| `encodeDraftScaleContext` | [ツールスケール.ts](../../../../sdk/typescript/src/tool-scale.ts#L53) |
| `encodeDraftToolProposalRequest` | [ツール交渉.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L38) |
| `evaluateDraftCoreTimeMap` | [native-time マップ](../../../../sdk/typescript/src/native-time-map.ts#L52) |
| `evaluateDraftOstfpTimeMap` | [native-time マップ](../../../../sdk/typescript/src/native-time-map.ts#L57) |
| `expandLite` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L415) |
| `expandLiteBytes` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L8) |
| `extractDraftOstfpBaselineBlockedCompanions` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L820) |
| `extractOstfpInterchangeOriginal` | [package.ts](../../../../sdk/typescript/src/package.ts#L2820) |
| `extractOstfpMigrationEvidence` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L47) |
| `extractOstfpMigrationReviewCompanions` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L833) |
| `identifyBytes` | [index.ts](../../../../sdk/typescript/src/index.ts#L114) |
| `initializeBaselineSessionHistory` | [ベースラインセッションストレージ](../../../../sdk/typescript/src/baseline-session-storage.ts#L56) |
| `initializeDraftAdoption` | [養子縁組:TS](../../../../sdk/typescript/src/native-adoption.ts#L54) |
| `inspectBaselineSessionStateEvent` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L390) |
| `inspectBoundInventory` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L186) |
| `inspectCandidateAudioCompSelection` | [package.ts](../../../../sdk/typescript/src/package.ts#L5455) |
| `inspectCandidateGenerationInput` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L27) |
| `inspectCore` | [core.ts](../../../../sdk/typescript/src/core.ts#L25) |
| `inspectCoreMigrationSource` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L617) |
| `inspectDraftAudioRenderProvenance` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1473) |
| `inspectDraftCandidateRenderDependencies` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L358) |
| `inspectDraftCoreCompNoteLinks` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L83) |
| `inspectDraftHistoryProject` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L316) |
| `inspectDraftHistorySnapshot` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L353) |
| `inspectDraftOstfpBaselineCompanions` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L815) |
| `inspectEditionGenerationContext` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L343) |
| `inspectEditionOstfp` | [package.ts](../../../../sdk/typescript/src/package.ts#L3016) |
| `inspectEfficientBlobChunk` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L404) |
| `inspectEfficientBlobRequest` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L392) |
| `inspectEfficientCommitRequest` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1419) |
| `inspectEfficientCommitResult` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1427) |
| `inspectEfficientFragmentRequest` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L548) |
| `inspectEfficientFragmentResponse` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L711) |
| `inspectEfficientInventoryRequest` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L68) |
| `inspectEfficientInventoryResponse` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L196) |
| `inspectEfficientProposal` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L944) |
| `inspectEfficientProposalStatus` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1355) |
| `inspectEfficientTransactionRequest` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1336) |
| `inspectGenerationCancellationReply` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1736) |
| `inspectGenerationCandidateBinding` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1835) |
| `inspectGenerationCapabilities` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1266) |
| `inspectGenerationClientJob` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2006) |
| `inspectGenerationDiagnostic` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1970) |
| `inspectGenerationJobHistory` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1919) |
| `inspectGenerationJobState` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1688) |
| `inspectGenerationProjectArtifact` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L29) |
| `inspectGenerationStatusReply` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1768) |
| `inspectGenerationSubmission` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1654) |
| `inspectGenerationSubmitBinding` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L65) |
| `inspectImplementationProfile` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L193) |
| `inspectImplementationProfileEvidence` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L268) |
| `inspectMigratedGenerationLineage` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L174) |
| `inspectNativeCoreCandidate` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L163) |
| `inspectNativeCoreDraft` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L159) |
| `inspectNativeOstfpCandidate` | [package.ts](../../../../sdk/typescript/src/package.ts#L3010) |
| `inspectNativeOstfpDraft` | [package.ts](../../../../sdk/typescript/src/package.ts#L3004) |
| `inspectOstfp` | [package.ts](../../../../sdk/typescript/src/package.ts#L2758) |
| `inspectOstfpAudioCompSelection` | [package.ts](../../../../sdk/typescript/src/package.ts#L5462) |
| `inspectOstfpHostInventory` | [ホストインベントリー.ts](../../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) |
| `inspectOstfpMigrationSource` | [package.ts](../../../../sdk/typescript/src/package.ts#L3993) |
| `inspectOstfpPrefix` | [ostfp.ts](../../../../sdk/typescript/src/ostfp.ts#L11) |
| `inspectOstfpProductionHostExtension` | [package.ts](../../../../sdk/typescript/src/package.ts#L5282) |
| `inspectOstfpVelocityEditScope` | [package.ts](../../../../sdk/typescript/src/package.ts#L5268) |
| `inspectPackagedObservationAvailability` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L356) |
| `inspectScorePerformancePlanRoute` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L109) |
| `inspectSuppliedCoreResource` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L208) |
| `inspectSuppliedOstfpExternalAsset` | [ホストインベントリー.ts](../../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) |
| `interpretExpressionVelocity` | [expression.ts](../../../../sdk/typescript/src/expression.ts#L147) |
| `makeEfficientBlobChunk` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L523) |
| `makeEfficientCommitResult` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1451) |
| `makeEfficientProposal` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L900) |
| `makeEfficientProposalStatus` | [efficient_transactions.ts](../../../../sdk/typescript/src/efficient_transactions.ts#L192) |
| `makeFullProjectInventory` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L111) |
| `makeMusicalSnapshotInventory` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L120) |
| `matchesMigrationHistoryMember` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L417) |
| `migrateCoreToNativeDraft` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L478) |
| `migrateCoreWithSuppliedResources` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L423) |
| `migrateDraftCoreToCandidate` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L508) |
| `migrateDraftOstfpToCandidate` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L636) |
| `migrateOstfpToNativeDraft` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L559) |
| `negotiateDraftTool` | [ツール交渉.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L80) |
| `openProject` | [package.ts](../../../../sdk/typescript/src/package.ts#L2786) |
| `packageScore` | [package.ts](../../../../sdk/typescript/src/package.ts#L2765) |
| `parseDraftNoteSplits` | [ツールノート-split.ts](../../../../sdk/typescript/src/tool-note-split.ts#L440) |
| `parseDraftScaleAdditions` | [ツールスケール.ts](../../../../sdk/typescript/src/tool-scale.ts#L133) |
| `parseDraftToolDescription` | [ツール交渉.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L58) |
| `parseDraftToolProposalRequest` | [ツール交渉.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L25) |
| `parseDraftVelocityChanges` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L349) |
| `pcmWaveS16leDecoder` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L928) |
| `pcmWaveS24leDecoder` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L930) |
| `planDraftVelocityClipEdits` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L197) |
| `planNativeOstfpMigration` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L28) |
| `planOstfpGenerationReissue` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L86) |
| `previewCoreSubtitleAddition` | [core.ts](../../../../sdk/typescript/src/core.ts#L228) |
| `previewCoreSubtitleEdit` | [core.ts](../../../../sdk/typescript/src/core.ts#L221) |
| `previewCoreSubtitleRemoval` | [core.ts](../../../../sdk/typescript/src/core.ts#L236) |
| `previewCoreTitleEdit` | [core.ts](../../../../sdk/typescript/src/core.ts#L157) |
| `previewOstfpScoreSubtitleAddition` | [package.ts](../../../../sdk/typescript/src/package.ts#L5021) |
| `previewOstfpScoreSubtitleEdit` | [package.ts](../../../../sdk/typescript/src/package.ts#L5012) |
| `previewOstfpScoreSubtitleRemoval` | [package.ts](../../../../sdk/typescript/src/package.ts#L5030) |
| `previewOstfpScoreTitleEdit` | [package.ts](../../../../sdk/typescript/src/package.ts#L5003) |
| `projectCandidateCoreToBaseline` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L541) |
| `projectCandidateOstfpToBaseline` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L890) |
| `projectCoreToLite` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L60) |
| `projectDraftCoreToBaseline` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L522) |
| `projectDraftOstfpToBaseline` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L884) |
| `projectDraftSessionLifecycleToBaseline` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L605) |
| `projectOstfpMusicalSnapshot` | [ミュージカル・スナップショット](../../../../sdk/typescript/src/musical-snapshot.ts#L28) |
| `projectOstfpToLite` | [lite.ts](../../../../sdk/typescript/src/lite.ts#L135) |
| `projectOstfpToScore` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1542) |
| `readBaselineSessionHistory` | [ベースラインセッションストレージ](../../../../sdk/typescript/src/baseline-session-storage.ts#L63) |
| `readBlobRange` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L503) |
| `readCoreLyricWindow` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1810) |
| `readCoreMidiEventWindow` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1940) |
| `readCoreNoteWindow` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1620) |
| `readCorePhonemeWindow` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1866) |
| `readCoreVisitNoteWindow` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1714) |
| `readDraftAdoption` | [養子縁組:TS](../../../../sdk/typescript/src/native-adoption.ts#L32) |
| `readDraftScaleContext` | [ツールスケール.ts](../../../../sdk/typescript/src/tool-scale.ts#L20) |
| `readLiteNoteWindow` | [ウィンドウ ウィンドウ ウィンドウ](../../../../sdk/typescript/src/lite-note-window.ts#L14) |
| `readOstfpDocumentBytes` | [package.ts](../../../../sdk/typescript/src/package.ts#L3969) |
| `recomputeImplementationObservationEquality` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L817) |
| `recomputeImplementationObservationPcm` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1159) |
| `recomputePackagedObservation` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L754) |
| `reconstructEfficientBlobRecipe` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L834) |
| `recordPackagedEqualityObservation` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L853) |
| `removeCandidateProductionHostExtension` | [package.ts](../../../../sdk/typescript/src/package.ts#L5585) |
| `removeCoreSubtitle` | [core.ts](../../../../sdk/typescript/src/core.ts#L276) |
| `removeOstfpScoreSubtitle` | [package.ts](../../../../sdk/typescript/src/package.ts#L5117) |
| `renderPortableDspSerial` | [トップページ > トップページ >](../../../../sdk/typescript/src/dsp-render.ts#L120) |
| `replaceCandidateCoreTitle` | [core.ts](../../../../sdk/typescript/src/core.ts#L193) |
| `replaceCandidatePackageTitleAndReissueEvidence` | [package.ts](../../../../sdk/typescript/src/package.ts#L3124) |
| `replaceCandidateProductionHostExtension` | [package.ts](../../../../sdk/typescript/src/package.ts#L5547) |
| `replaceCandidateScoreTitle` | [package.ts](../../../../sdk/typescript/src/package.ts#L3143) |
| `replaceCoreSubtitle` | [core.ts](../../../../sdk/typescript/src/core.ts#L262) |
| `replaceCoreTitle` | [core.ts](../../../../sdk/typescript/src/core.ts#L186) |
| `replaceDraftPackageTitleAndReissueEvidence` | [package.ts](../../../../sdk/typescript/src/package.ts#L3108) |
| `replaceDraftScoreTitleAndReissueEvidence` | [package.ts](../../../../sdk/typescript/src/package.ts#L3115) |
| `replaceMinimalOstfpScoreTitle` | [package.ts](../../../../sdk/typescript/src/package.ts#L5089) |
| `replaceOstfpScoreSubtitle` | [package.ts](../../../../sdk/typescript/src/package.ts#L5103) |
| `replaceOstfpScoreTitle` | [package.ts](../../../../sdk/typescript/src/package.ts#L5096) |
| `resolveDraftCoreCompOutputNotes` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L92) |
| `resolveDraftCoreVelocityCompSpans` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L74) |
| `resolveDraftVelocityCompSpans` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L159) |
| `resolveDraftVelocityOwnerNotes` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L236) |
| `resolveDraftVelocityOwnerSpans` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L251) |
| `resolveDraftVelocityScope` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L312) |
| `resolveDraftVelocityTargetRange` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L279) |
| `resolveEfficientFragment` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L597) |
| `respondGenerationProviderJob` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2231) |
| `restoreCandidateHistorySnapshot` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L393) |
| `restoreCandidateMigrationSource` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L337) |
| `restoreDraftHistorySnapshot` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L359) |
| `restoreDraftMigrationSource` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L331) |
| `restoreEfficientBlobChunk` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L422) |
| `restoreGenerationProviderCheckpoint` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2040) |
| `sampleExpressionSourceLane` | [expression.ts](../../../../sdk/typescript/src/expression.ts#L50) |
| `saveEfficientCheckpoint` | [efficient_checkpoint_storage.ts](../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L23) |
| `saveGenerationProviderCheckpoint` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2082) |
| `selectOffer` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1316) |
| `setCandidateCoreSubtitle` | [core.ts](../../../../sdk/typescript/src/core.ts#L200) |
| `setCandidateScoreSubtitle` | [package.ts](../../../../sdk/typescript/src/package.ts#L3149) |
| `setDraftScoreSubtitleAndReissueEvidence` | [package.ts](../../../../sdk/typescript/src/package.ts#L3155) |
| `stageDraftNoteSplits` | [ツールノート-split.ts](../../../../sdk/typescript/src/tool-note-split.ts#L409) |
| `stageDraftScaleAdditions` | [ツールスケール.ts](../../../../sdk/typescript/src/tool-scale.ts#L87) |
| `transferReviewedProductionHostExtension` | [package.ts](../../../../sdk/typescript/src/package.ts#L5563) |
| `validateBaselineActiveGenerationContext` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L335) |
| `validateBaselineAudioRenderProjections` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1110) |
| `validateCandidateAudioModel` | [package.ts](../../../../sdk/typescript/src/package.ts#L3059) |
| `validateCandidateAudioTakeGroups` | [package.ts](../../../../sdk/typescript/src/package.ts#L4053) |
| `validateCandidateCoreTakeGroups` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1401) |
| `validateCoreInterchange` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L10) |
| `validateCoreResourceStructure` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L230) |
| `validateCoreSongReferences` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L47) |
| `validateCoreSpecialTrackReferences` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L69) |
| `validateCoreTakeGroups` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1395) |
| `validateCoreVocalReferences` | [validation.ts](../../../../sdk/typescript/src/validation.ts#L55) |
| `validateDraftAudioModel` | [package.ts](../../../../sdk/typescript/src/package.ts#L3054) |
| `validateDraftAudioRenderMigrations` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1407) |
| `validateDraftAudioRenderScoreEdits` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1412) |
| `validateGenerationCandidate` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1795) |
| `validateNativeOstfpHistory` | [ネイティブ・ストーリー](../../../../sdk/typescript/src/native-history.ts#L20) |
| `validateOstfp` | [package.ts](../../../../sdk/typescript/src/package.ts#L2904) |
| `validateOstfpAudioModel` | [package.ts](../../../../sdk/typescript/src/package.ts#L3064) |
| `validateOstfpAudioTakeGroups` | [package.ts](../../../../sdk/typescript/src/package.ts#L4048) |
| `validateOstfpCoreResourceStructure` | [package.ts](../../../../sdk/typescript/src/package.ts#L2869) |
| `validateOstfpManifestAssetStructure` | [package.ts](../../../../sdk/typescript/src/package.ts#L2839) |
| `validateOstfpManifestStructure` | [package.ts](../../../../sdk/typescript/src/package.ts#L2846) |
| `validateOstfpResourceStructure` | [package.ts](../../../../sdk/typescript/src/package.ts#L2877) |
| `validateReproducibilityGraph` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L509) |
| `verifyBaselineAudioRenderProjection` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1100) |
| `verifyBaselinePreparedSessionProjection` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1176) |
| `verifyBaselineSessionStateHistory` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L476) |
| `verifyCandidateAudioRenderMigration` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L745) |
| `verifyDraftAudioRenderMigration` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1375) |
| `verifyDraftAudioRenderScoreEdit` | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1380) |
| `verifyDraftCandidateRenderReplacement` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L386) |
| `verifyDraftDspFallbackReplacement` | [dsp-fallback - 転換](../../../../sdk/typescript/src/dsp-fallback-replacement.ts#L9) |
| `verifyDraftEvidence` | [出身証明書](../../../../sdk/typescript/src/native-evidence.ts#L44) |
| `verifyDraftGenerationNoteScope` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L188) |
| `verifyDraftGenerationOutcome` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L148) |
| `verifyDraftGenerationPackageScope` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L236) |
| `verifyDraftGenerationRequest` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L90) |
| `verifyDraftRenderReplacementPackageScope` | [原産地・世代](../../../../sdk/typescript/src/native-generation.ts#L424) |
| `verifyDraftSessionLifecycle` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L291) |
| `verifyDraftSessionSnapshot` | [出身セッション.ts](../../../../sdk/typescript/src/native-session.ts#L258) |
| `verifyEfficientFragmentValues` | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L785) |
| `verifyGenerationRequestMember` | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L53) |
| `verifyImplementationObservationBindings` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L314) |
| `verifyPackagedPcmAudit` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1094) |
| `verifyPackagedPcmAuditOrigins` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1057) |
| `verifyPcmAuditRecord` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1029) |
| `verifyPcmAuditScope` | [実施プロフィール.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1112) |
| `writeCandidateAudioCompSelection` | [package.ts](../../../../sdk/typescript/src/package.ts#L5325) |
| `writeDraftCoreCompOutputVelocities` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L114) |
| `writeDraftCoreNoteSplits` | [ツールノート-split.ts](../../../../sdk/typescript/src/tool-note-split.ts#L19) |
| `writeDraftCoreNoteVelocities` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L446) |
| `writeDraftCoreScaleAdditions` | [ツールスケール.ts](../../../../sdk/typescript/src/tool-scale.ts#L61) |
| `writeDraftCoreVelocityBatch` | [ツール - スピード - host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L33) |
| `writeOstfpAudioCompSelection` | [package.ts](../../../../sdk/typescript/src/package.ts#L5336) |
| `writeOstfpCompOutputVelocities` | [package.ts](../../../../sdk/typescript/src/package.ts#L5154) |
| `writeOstfpNoteSplits` | [package.ts](../../../../sdk/typescript/src/package.ts#L5182) |
| `writeOstfpNoteVelocities` | [package.ts](../../../../sdk/typescript/src/package.ts#L5127) |
| `writeOstfpScaleAdditions` | [package.ts](../../../../sdk/typescript/src/package.ts#L5169) |
| `writeOstfpVelocityBatch` | [package.ts](../../../../sdk/typescript/src/package.ts#L5141) |

## TypeScript / JavaScript · storage/sqlite

| 公名 | 宣言 |
|---|---|
| `SqliteEfficientCheckpointStorage` | [sqlite.mjs](../../../../sdk/typescript/storage/sqlite.mjs#L4) |

<a id="python--ostf_sdk"></a>
## パイソン · ostf_sdk

| 公名 | 宣言 |
|---|---|
| `ArtifactIdentity` | [☆ ☆ ☆ ☆ ☆ ☆](../../../../sdk/python/src/ostf_sdk/__init__.py#L90) |
| `AudioModelPlaybackError` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5430) |
| `BaselineActiveGenerationContextDiagnostic` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L476) |
| `BaselineActiveGenerationContextValidation` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L484) |
| `BaselineAudioRenderProjectionValidation` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1642) |
| `BaselineAudioRenderProjectionVerification` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1633) |
| `BaselineGenerationContext` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L384) |
| `BaselineGenerationContextAttachment` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L420) |
| `BaselinePreparedSession` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L442) |
| `BaselinePreparedSessionProjection` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1492) |
| `BaselinePreparedSessionProjectionVerification` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1731) |
| `BaselineProjectionProvenance` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1756) |
| `BoundInventoryInspection` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L129) |
| `ByteSequence` | [☆ ☆ ☆ ☆ ☆ ☆](../../../../sdk/python/src/ostf_sdk/__init__.py#L110) |
| `CandidateAudioCompRenderReference` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5982) |
| `CandidateAudioCompSelectionInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5989) |
| `CandidateAudioRenderMigrationVerification` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1294) |
| `CandidateGenerationInput` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L32) |
| `CandidateOstfpMigration` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1172) |
| `CandidateRenderDependency` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L363) |
| `CoreInspection` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L20) |
| `CoreInterchangeInspection` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L17) |
| `CoreLyricWindow` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L2026) |
| `CoreMigrationSource` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L756) |
| `CoreResourceStructureDiagnostic` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L231) |
| `CoreResourceStructureInspection` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L237) |
| `CoreSongReferenceInspection` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L32) |
| `CoreSpecialTrackReferenceInspection` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L92) |
| `CoreSubtitleEditPreview` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L212) |
| `CoreSubtitlePresenceEditPreview` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L221) |
| `CoreTakeGroupDiagnostic` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L1526) |
| `CoreTakeGroupInspection` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L1532) |
| `CoreTitleEditPreview` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L156) |
| `CoreVisitNote` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L1926) |
| `CoreVocalReferenceInspection` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L72) |
| `CoreWindowAlignment` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L2016) |
| `CoreWindowMidiEvent` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L2150) |
| `CoreWindowNote` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L1827) |
| `CoreWindowPhoneme` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L2074) |
| `DRAFT_VST3_TOOL_DISCOVERY_ID` | [_tool_negotiation.py トップページ](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L10) |
| `Diagnostic` | [☆ ☆ ☆ ☆ ☆ ☆](../../../../sdk/python/src/ostf_sdk/__init__.py#L75) |
| `DraftAdoptionCheckpoint` | [_native_adoption.py 入手](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L26) |
| `DraftAudioModelDeferredRender` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3353) |
| `DraftAudioModelDiagnostic` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3345) |
| `DraftAudioModelValidation` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3361) |
| `DraftAudioRenderMigrationDiagnostic` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L565) |
| `DraftAudioRenderMigrationValidation` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L573) |
| `DraftAudioRenderMigrationVerification` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L533) |
| `DraftAudioRenderProvenanceDiagnostic` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L813) |
| `DraftAudioRenderProvenanceHop` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L808) |
| `DraftAudioRenderProvenanceInspection` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L819) |
| `DraftAudioRenderProvenanceLimits` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L800) |
| `DraftCandidateRenderDependencies` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L374) |
| `DraftCandidateRenderReplacementVerification` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L417) |
| `DraftCandidateReportReissueError` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L576) |
| `DraftClipVelocityEdit` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L22) |
| `DraftCoreBaselineProjection` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1006) |
| `DraftCoreNoteSplitOutput` | [_tool_note_split.py を参照](../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L14) |
| `DraftCoreVelocityOutput` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L50) |
| `DraftDspFallbackReplacement` | [_dsp_fallback_replacement.py リリース](../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L12) |
| `DraftEvidenceVerification` | [_native_evidence.py の記事一覧](../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L45) |
| `DraftGenerationArtifacts` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L127) |
| `DraftGenerationCandidate` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L355) |
| `DraftGenerationOutcomeVerification` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L161) |
| `DraftGenerationRequestVerification` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L98) |
| `DraftHistoryProjectInspection` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L410) |
| `DraftHistorySnapshotInspection` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L461) |
| `DraftOstfpBaselineCompanionBlocker` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1380) |
| `DraftOstfpBaselineCompanionInspection` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1390) |
| `DraftOstfpBaselineProjection` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1368) |
| `DraftOstfpBlockedCompanion` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1432) |
| `DraftOstfpBlockedCompanionExtraction` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1439) |
| `DraftOstfpScaleHost` | [_tool_scale_host.py の略](../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L29) |
| `DraftOstfpScaleSelection` | [_tool_scale_host.py の略](../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L20) |
| `DraftOstfpScaleSnapshot` | [_tool_scale_host.py の略](../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L14) |
| `DraftScaleContext` | [_tool_scale.py で](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L20) |
| `DraftSessionSnapshotVerification` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L251) |
| `DraftTimeMapEvaluation` | [_native_time_map.py の詳細](../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L15) |
| `DraftVelocityChange` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L15) |
| `EfficientBlobChunk` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L452) |
| `EfficientBlobRequest` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L442) |
| `EfficientCheckpointRecord` | [_efficient_checkpoint_storage.py を参照](../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L10) |
| `EfficientCheckpointStorage` | [_efficient_checkpoint_storage.py を参照](../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L22) |
| `EfficientCheckpointWrite` | [_efficient_checkpoint_storage.py を参照](../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L16) |
| `EfficientCommitHost` | [_efficient_commit.py エピソード](../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L45) |
| `EfficientCommitReceipt` | [_efficient_commit.py エピソード](../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L18) |
| `EfficientCommitRequest` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1608) |
| `EfficientCommitResult` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1618) |
| `EfficientFragmentRequest` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L633) |
| `EfficientFragmentResponse` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L803) |
| `EfficientInventoryRequest` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L31) |
| `EfficientProposalInspection` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1034) |
| `EfficientProposalResources` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1399) |
| `EfficientProposalStatus` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1532) |
| `EfficientStatusDiagnostic` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1524) |
| `EfficientTransactionRequest` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1493) |
| `EfficientTransactionSnapshot` | [_efficient_transactions.py トランザクション](../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L18) |
| `EfficientTransactionStore` | [_efficient_transactions.py トランザクション](../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L27) |
| `FragmentSelector` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L624) |
| `FullProjectInventory` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L168) |
| `GenerationCancellationReply` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2153) |
| `GenerationCandidateBinding` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L336) |
| `GenerationCandidateCorrelation` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2233) |
| `GenerationCandidateDiagnostic` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1362) |
| `GenerationCapabilities` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1618) |
| `GenerationClientJob` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2385) |
| `GenerationDiagnosticNotice` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2333) |
| `GenerationJobHistory` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2266) |
| `GenerationJobProgress` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1415) |
| `GenerationJobSnapshot` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1423) |
| `GenerationJobUpdate` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1443) |
| `GenerationOfferCorrelation` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1633) |
| `GenerationProjectArtifactInspection` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L39) |
| `GenerationProviderCandidateResult` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2590) |
| `GenerationProviderCheckpoint` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2413) |
| `GenerationProviderJob` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2405) |
| `GenerationProviderJobStateResult` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2747) |
| `GenerationProviderSubmitResult` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2529) |
| `GenerationStatusReply` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2195) |
| `GenerationSubmission` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1436) |
| `GenerationSubmissionDecision` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1460) |
| `GenerationSubmissionLedger` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1466) |
| `GenerationSubmitBinding` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L95) |
| `HistoricalGenerationCandidate` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L156) |
| `HistoricalGenerationContext` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L138) |
| `HistoricalGenerationRequest` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L148) |
| `InventoryBindingEvidence` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L120) |
| `InventoryMember` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L103) |
| `InventoryMemberAvailability` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L114) |
| `LiteCollapseError` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L472) |
| `LiteCollapseIssue` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L463) |
| `LiteCollapseReason` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L459) |
| `LiteConversionLocations` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L28) |
| `LiteCoreConversion` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L34) |
| `LiteExpansion` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L16) |
| `LiteOmittedSongField` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L65) |
| `LiteWindowNote` | [_lite_note_window.py の記事一覧](../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L8) |
| `MigratedGenerationContext` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L256) |
| `MigratedGenerationRequest` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L345) |
| `MigratedReproducibilitySubject` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1320) |
| `MusicalSnapshotProjection` | [_musical_snapshot.py 音楽](../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L11) |
| `NativeCoreMigration` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L908) |
| `NativeHistoryEntry` | [_native_history.py の記事](../../../../sdk/python/src/ostf_sdk/_native_history.py#L17) |
| `NativeHistoryValidation` | [_native_history.py の記事](../../../../sdk/python/src/ostf_sdk/_native_history.py#L27) |
| `NativeOstfpMigration` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1048) |
| `NativeOstfpMigrationPlan` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L39) |
| `OstfpAudioCropCheck` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L305) |
| `OstfpAudioSelectionDiagnostic` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L197) |
| `OstfpAudioTakeGroupValidation` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4301) |
| `OstfpAudioVisitGroup` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L249) |
| `OstfpAudioVisitInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L317) |
| `OstfpAudioVisitSegment` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L256) |
| `OstfpAudioVisitSlice` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L290) |
| `OstfpAutomationValue` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L341) |
| `OstfpCoreResourceStructureDiagnostic` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3131) |
| `OstfpCoreResourceStructureInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3186) |
| `OstfpDocumentBytes` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4365) |
| `OstfpFitPhase` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L282) |
| `OstfpFixedVisitEvents` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L496) |
| `OstfpFixedVisitGate` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L433) |
| `OstfpFixedVisitMidiEvent` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L445) |
| `OstfpFrameFraction` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L265) |
| `OstfpGenerationReissuePlan` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L166) |
| `OstfpInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L530) |
| `OstfpInterchangeOriginal` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3102) |
| `OstfpLimits` | [ジップ・ピ](../../../../sdk/python/src/ostf_sdk/_zip.py#L12) |
| `OstfpLiveAudioInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L329) |
| `OstfpManifestAssetStructureInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3136) |
| `OstfpManifestStructureInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3154) |
| `OstfpMidiEntryOrder` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L468) |
| `OstfpMidiEntryProgram` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L488) |
| `OstfpMidiEntryState` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L477) |
| `OstfpMidiEntryWarning` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L454) |
| `OstfpMigrationEvidence` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L94) |
| `OstfpMigrationEvidenceBinding` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L75) |
| `OstfpMigrationEvidenceExtraction` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L102) |
| `OstfpMigrationEvidenceResource` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L82) |
| `OstfpMigrationSource` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4333) |
| `OstfpNativePhase` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L271) |
| `OstfpNativeStateInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L221) |
| `OstfpPlaybackAtInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L405) |
| `OstfpPlaybackAtRegion` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L351) |
| `OstfpPlaybackDeviceState` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L362) |
| `OstfpPlaybackInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L211) |
| `OstfpPlaybackNativeState` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L369) |
| `OstfpPlaybackRegionInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L170) |
| `OstfpPlaybackRouteAt` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L379) |
| `OstfpPlaybackRoutingAt` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L398) |
| `OstfpPortableDeviceInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L129) |
| `OstfpPortableRoutingInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L121) |
| `OstfpPrefixInspection` | [トップページ > パイ](../../../../sdk/python/src/ostf_sdk/_ostfp.py#L13) |
| `OstfpProductionDeviceSlot` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L518) |
| `OstfpProductionHostExtension` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5811) |
| `OstfpProductionRoute` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L141) |
| `OstfpProductionRoutingInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L156) |
| `OstfpProductionRoutingIssue` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L150) |
| `OstfpRenderAlternativeInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L229) |
| `OstfpResourceMetadataIssue` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L90) |
| `OstfpResourceStructureInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3204) |
| `OstfpResourceUseInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L94) |
| `OstfpScoreSubtitleEditPreview` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4499) |
| `OstfpScoreSubtitlePresenceEditPreview` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4504) |
| `OstfpScoreTitleEditPreview` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4494) |
| `OstfpScoreTitleImpact` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4470) |
| `OstfpSidechainInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L112) |
| `OstfpSoloInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L390) |
| `OstfpStoredRenderersInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L243) |
| `OstfpValidationReport` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3233) |
| `OstfpVelocityEditReview` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5778) |
| `OstfpVelocityEditReviewError` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5784) |
| `OstfpVelocityEditScope` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5791) |
| `OstfpVisitPlaybackInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L508) |
| `OstfpVisitScoreTrackInspection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L419) |
| `PCM_WAVE_S16LE_DECODER` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L981) |
| `PCM_WAVE_S24LE_DECODER` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L982) |
| `PcmComparisonUnavailableError` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L998) |
| `ProjectSyncClient` | [_tool_project_シンク](../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L107) |
| `ProjectSyncHost` | [_tool_project_シンク](../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L16) |
| `ProjectSyncSnapshot` | [_tool_project_シンク](../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L10) |
| `ProjectTransferInventory` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L162) |
| `RestoredDraftMigrationSource` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L429) |
| `SDK_VERSION` | [☆ ☆ ☆ ☆ ☆ ☆](../../../../sdk/python/src/ostf_sdk/__init__.py#L7) |
| `ScoreProjection` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1346) |
| `SdkError` | [☆ ☆ ☆ ☆ ☆ ☆](../../../../sdk/python/src/ostf_sdk/__init__.py#L82) |
| `SqliteEfficientCheckpointStorage` | [_efficient_checkpoint_sqlite.py を参照](../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_sqlite.py#L11) |
| `ToolAgreement` | [_tool_negotiation.py トップページ](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L24) |
| `ToolCapabilities` | [_tool_negotiation.py トップページ](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L19) |
| `ToolOperation` | [_tool_negotiation.py トップページ](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L13) |
| `ToolProposalRequest` | [_tool_negotiation.py トップページ](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L29) |
| `UnboundOstfpResource` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L82) |
| `add_candidate_production_host_extension` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L6081) |
| `add_core_subtitle` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L274) |
| `add_ostfp_score_subtitle` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5632) |
| `adopt_draft_dsp_fallback_replacement` | [_native_adoption.py 入手](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L101) |
| `adopt_draft_generation_candidate` | [_native_adoption.py 入手](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L66) |
| `adopt_draft_render_replacement_candidate` | [_native_adoption.py 入手](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L81) |
| `advance_efficient_proposal_status` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1566) |
| `append_candidate_history_snapshot` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L484) |
| `append_candidate_history_snapshot_and_reissue_evidence` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3448) |
| `assemble_efficient_blob` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L511) |
| `attach_baseline_generation_context` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L428) |
| `attach_draft_package_evidence` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3415) |
| `attach_draft_session_snapshot` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L324) |
| `author_baseline_generation_context` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L392) |
| `author_baseline_prepared_session` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L755) |
| `author_baseline_projection_provenance` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1764) |
| `author_draft_evidence` | [_native_evidence.py の記事一覧](../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L14) |
| `author_draft_generation_candidate` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L600) |
| `author_draft_generation_outcome` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L132) |
| `author_draft_generation_request` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L17) |
| `author_draft_session_snapshot` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L27) |
| `author_migrated_generation_context` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L263) |
| `author_migrated_generation_request` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L352) |
| `author_migrated_reproducibility_subject` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1327) |
| `check_efficient_proposal_resources` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1406) |
| `check_implementation_offer` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1325) |
| `collapse_to_lite` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L493) |
| `commit_baseline_session_state_event` | [_baseline_session_storage.py レポート](../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L75) |
| `commit_generation_provider_candidate` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2598) |
| `commit_generation_provider_job_state` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2754) |
| `commit_generation_provider_submit` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2536) |
| `compare_candidate_frame_duration_limit` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1813) |
| `compare_candidate_source_duration_limit` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1793) |
| `compare_draft_visit_duration_limit` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1831) |
| `convert_core_to_lite` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L53) |
| `convert_lite_to_core` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L42) |
| `convert_ostfp_to_lite` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L123) |
| `correlate_generation_candidate` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2239) |
| `correlate_generation_offer` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1710) |
| `describe_capabilities` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L21) |
| `encode_draft_scale_context` | [_tool_scale.py で](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L59) |
| `encode_draft_tool_proposal_request` | [_tool_negotiation.py トップページ](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L50) |
| `evaluate_draft_core_time_map` | [_native_time_map.py の詳細](../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L63) |
| `evaluate_draft_ostfp_time_map` | [_native_time_map.py の詳細](../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L72) |
| `expand_lite` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L355) |
| `expand_lite_bytes` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L21) |
| `extract_draft_ostfp_baseline_blocked_companions` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1447) |
| `extract_ostfp_interchange_original` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3110) |
| `extract_ostfp_migration_evidence` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L107) |
| `extract_ostfp_migration_review_companions` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1457) |
| `identify_bytes` | [☆ ☆ ☆ ☆ ☆ ☆](../../../../sdk/python/src/ostf_sdk/__init__.py#L162) |
| `initialize_baseline_session_history` | [_baseline_session_storage.py レポート](../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L54) |
| `initialize_draft_adoption` | [_native_adoption.py 入手](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L59) |
| `inspect_baseline_session_state_event` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L452) |
| `inspect_bound_inventory` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L245) |
| `inspect_candidate_audio_comp_selection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5997) |
| `inspect_candidate_generation_input` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L42) |
| `inspect_core` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L28) |
| `inspect_core_migration_source` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L769) |
| `inspect_draft_audio_render_provenance` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L828) |
| `inspect_draft_candidate_render_dependencies` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L397) |
| `inspect_draft_core_comp_note_links` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L73) |
| `inspect_draft_history_project` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L416) |
| `inspect_draft_history_snapshot` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L466) |
| `inspect_draft_ostfp_baseline_companions` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1421) |
| `inspect_edition_generation_context` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L506) |
| `inspect_edition_ostfp` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3684) |
| `inspect_efficient_blob_chunk` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L481) |
| `inspect_efficient_blob_request` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L468) |
| `inspect_efficient_commit_request` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1632) |
| `inspect_efficient_commit_result` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1640) |
| `inspect_efficient_fragment_request` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L643) |
| `inspect_efficient_fragment_response` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L813) |
| `inspect_efficient_inventory_request` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L82) |
| `inspect_efficient_inventory_response` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L255) |
| `inspect_efficient_proposal` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1115) |
| `inspect_efficient_proposal_status` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1544) |
| `inspect_efficient_transaction_request` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1502) |
| `inspect_generation_cancellation_reply` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2161) |
| `inspect_generation_candidate_binding` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1306) |
| `inspect_generation_capabilities` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1675) |
| `inspect_generation_client_job` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2390) |
| `inspect_generation_diagnostic` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2342) |
| `inspect_generation_job_history` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2273) |
| `inspect_generation_job_state` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2102) |
| `inspect_generation_project_artifact` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L44) |
| `inspect_generation_status_reply` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2203) |
| `inspect_generation_submission` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2069) |
| `inspect_generation_submit_binding` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L106) |
| `inspect_implementation_profile` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L200) |
| `inspect_implementation_profile_evidence` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L288) |
| `inspect_migrated_generation_lineage` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L289) |
| `inspect_native_core_candidate` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L193) |
| `inspect_native_core_draft` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L188) |
| `inspect_native_ostfp_candidate` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3678) |
| `inspect_native_ostfp_draft` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3338) |
| `inspect_ostfp` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3044) |
| `inspect_ostfp_audio_comp_selection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L6006) |
| `inspect_ostfp_host_inventory` | [_ostfp_host_inventory.py の記事一覧](../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L8) |
| `inspect_ostfp_migration_source` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4400) |
| `inspect_ostfp_prefix` | [トップページ > パイ](../../../../sdk/python/src/ostf_sdk/_ostfp.py#L18) |
| `inspect_ostfp_production_host_extension` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5819) |
| `inspect_ostfp_velocity_edit_scope` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5797) |
| `inspect_packaged_observation_availability` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L373) |
| `inspect_score_performance_plan_route` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L123) |
| `inspect_supplied_core_resource` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L253) |
| `inspect_supplied_ostfp_external_asset` | [_ostfp_host_inventory.py の記事一覧](../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L46) |
| `interpret_expression_velocity` | [エクスペリエンス.py](../../../../sdk/python/src/ostf_sdk/_expression.py#L186) |
| `make_efficient_blob_chunk` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L596) |
| `make_efficient_commit_result` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1667) |
| `make_efficient_proposal` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1058) |
| `make_efficient_proposal_status` | [_efficient_transactions.py トランザクション](../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L206) |
| `make_full_project_inventory` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L172) |
| `make_musical_snapshot_inventory` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L181) |
| `matches_migration_history_member` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L403) |
| `migrate_core_to_native_draft` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L962) |
| `migrate_core_with_supplied_resources` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L916) |
| `migrate_draft_core_to_candidate` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L990) |
| `migrate_draft_ostfp_to_candidate` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1180) |
| `migrate_ostfp_to_native_draft` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1088) |
| `negotiate_draft_tool` | [_tool_negotiation.py トップページ](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L87) |
| `open_project` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3075) |
| `package_score` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3051) |
| `parse_draft_note_splits` | [_tool_note_split.py を参照](../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L455) |
| `parse_draft_scale_additions` | [_tool_scale.py で](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L138) |
| `parse_draft_tool_description` | [_tool_negotiation.py トップページ](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L65) |
| `parse_draft_tool_proposal_request` | [_tool_negotiation.py トップページ](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L36) |
| `parse_draft_velocity_changes` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L317) |
| `plan_draft_velocity_clip_edits` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L207) |
| `plan_native_ostfp_migration` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L52) |
| `plan_ostfp_generation_reissue` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L191) |
| `preview_core_subtitle_addition` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L236) |
| `preview_core_subtitle_edit` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L229) |
| `preview_core_subtitle_removal` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L245) |
| `preview_core_title_edit` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L164) |
| `preview_ostfp_score_subtitle_addition` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5538) |
| `preview_ostfp_score_subtitle_edit` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5527) |
| `preview_ostfp_score_subtitle_removal` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5549) |
| `preview_ostfp_score_title_edit` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5516) |
| `project_candidate_core_to_baseline` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1030) |
| `project_candidate_ostfp_to_baseline` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1504) |
| `project_core_to_lite` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L68) |
| `project_draft_core_to_baseline` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1014) |
| `project_draft_ostfp_to_baseline` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1497) |
| `project_draft_session_lifecycle_to_baseline` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L687) |
| `project_ostfp_musical_snapshot` | [_musical_snapshot.py 音楽](../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L30) |
| `project_ostfp_to_lite` | [レイアウト](../../../../sdk/python/src/ostf_sdk/_lite.py#L131) |
| `project_ostfp_to_score` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1354) |
| `read_baseline_session_history` | [_baseline_session_storage.py レポート](../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L62) |
| `read_blob_range` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L575) |
| `read_core_lyric_window` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L2034) |
| `read_core_midi_event_window` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L2177) |
| `read_core_note_window` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L1839) |
| `read_core_phoneme_window` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L2089) |
| `read_core_visit_note_window` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L1934) |
| `read_draft_adoption` | [_native_adoption.py 入手](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L32) |
| `read_draft_scale_context` | [_tool_scale.py で](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L29) |
| `read_lite_note_window` | [_lite_note_window.py の記事一覧](../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L17) |
| `read_ostfp_document_bytes` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4374) |
| `recompute_implementation_observation_equality` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L867) |
| `recompute_implementation_observation_pcm` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1205) |
| `recompute_packaged_observation` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L399) |
| `reconstruct_efficient_blob_recipe` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L962) |
| `record_packaged_equality_observation` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L908) |
| `remove_candidate_production_host_extension` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L6107) |
| `remove_core_subtitle` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L281) |
| `remove_ostfp_score_subtitle` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5640) |
| `render_portable_dsp_serial` | [_dsp_render.py を参照](../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L148) |
| `replace_candidate_core_title` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L196) |
| `replace_candidate_package_title_and_reissue_evidence` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3460) |
| `replace_candidate_production_host_extension` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L6073) |
| `replace_candidate_score_title` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3531) |
| `replace_core_subtitle` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L267) |
| `replace_core_title` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L189) |
| `replace_draft_package_title_and_reissue_evidence` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3441) |
| `replace_draft_score_title_and_reissue_evidence` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3470) |
| `replace_minimal_ostfp_score_title` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5610) |
| `replace_ostfp_score_subtitle` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5624) |
| `replace_ostfp_score_title` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5617) |
| `resolve_draft_core_comp_output_notes` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L83) |
| `resolve_draft_core_velocity_comp_spans` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L64) |
| `resolve_draft_velocity_comp_spans` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L150) |
| `resolve_draft_velocity_owner_notes` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L240) |
| `resolve_draft_velocity_owner_spans` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L173) |
| `resolve_draft_velocity_scope` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L291) |
| `resolve_draft_velocity_target_range` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L260) |
| `resolve_efficient_fragment` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L701) |
| `respond_generation_provider_job` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2664) |
| `restore_candidate_history_snapshot` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L507) |
| `restore_candidate_migration_source` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L443) |
| `restore_draft_history_snapshot` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L474) |
| `restore_draft_migration_source` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L436) |
| `restore_efficient_blob_chunk` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L502) |
| `restore_generation_provider_checkpoint` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2424) |
| `sample_expression_source_lane` | [エクスペリエンス.py](../../../../sdk/python/src/ostf_sdk/_expression.py#L65) |
| `save_efficient_checkpoint` | [_efficient_checkpoint_storage.py を参照](../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L32) |
| `save_generation_provider_checkpoint` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2472) |
| `select_offer` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1336) |
| `set_candidate_core_subtitle` | [トップ > パイ](../../../../sdk/python/src/ostf_sdk/_core.py#L203) |
| `set_candidate_score_subtitle` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3537) |
| `set_draft_score_subtitle_and_reissue_evidence` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3479) |
| `stage_draft_note_splits` | [_tool_note_split.py を参照](../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L426) |
| `stage_draft_scale_additions` | [_tool_scale.py で](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L97) |
| `transfer_reviewed_production_host_extension` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L6089) |
| `validate_baseline_active_generation_context` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L493) |
| `validate_baseline_audio_render_projections` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1662) |
| `validate_candidate_audio_model` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3384) |
| `validate_candidate_audio_take_groups` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4455) |
| `validate_candidate_core_take_groups` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L1617) |
| `validate_core_interchange` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L23) |
| `validate_core_resource_structure` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L276) |
| `validate_core_song_references` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L63) |
| `validate_core_special_track_references` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L97) |
| `validate_core_take_groups` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L1611) |
| `validate_core_vocal_references` | [認定PY](../../../../sdk/python/src/ostf_sdk/_validation.py#L79) |
| `validate_draft_audio_model` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3379) |
| `validate_draft_audio_render_migrations` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L754) |
| `validate_draft_audio_render_score_edits` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L762) |
| `validate_generation_candidate` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1372) |
| `validate_native_ostfp_history` | [_native_history.py の記事](../../../../sdk/python/src/ostf_sdk/_native_history.py#L42) |
| `validate_ostfp` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3244) |
| `validate_ostfp_audio_model` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3389) |
| `validate_ostfp_audio_take_groups` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L4448) |
| `validate_ostfp_core_resource_structure` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3192) |
| `validate_ostfp_manifest_asset_structure` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3143) |
| `validate_ostfp_manifest_structure` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3161) |
| `validate_ostfp_resource_structure` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L3210) |
| `validate_reproducibility_graph` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L604) |
| `verify_baseline_audio_render_projection` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1648) |
| `verify_baseline_prepared_session_projection` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1740) |
| `verify_baseline_session_state_history` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L541) |
| `verify_candidate_audio_render_migration` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1300) |
| `verify_draft_audio_render_migration` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L724) |
| `verify_draft_audio_render_score_edit` | [コンバージョン.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L732) |
| `verify_draft_candidate_render_replacement` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L443) |
| `verify_draft_dsp_fallback_replacement` | [_dsp_fallback_replacement.py リリース](../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L21) |
| `verify_draft_evidence` | [_native_evidence.py の記事一覧](../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L51) |
| `verify_draft_generation_note_scope` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L209) |
| `verify_draft_generation_outcome` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L168) |
| `verify_draft_generation_package_scope` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L268) |
| `verify_draft_generation_request` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L104) |
| `verify_draft_render_replacement_package_scope` | [_native_generation.py の記事](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L481) |
| `verify_draft_session_lifecycle` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L350) |
| `verify_draft_session_snapshot` | [_native_session.py 出身](../../../../sdk/python/src/ostf_sdk/_native_session.py#L260) |
| `verify_efficient_fragment_values` | [_efficient_exchange.py の略](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L893) |
| `verify_generation_request_member` | [_generation_exchange.py の略。](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L61) |
| `verify_implementation_observation_bindings` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L336) |
| `verify_packaged_pcm_audit` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1134) |
| `verify_packaged_pcm_audit_origins` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1101) |
| `verify_pcm_audit_record` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1075) |
| `verify_pcm_audit_scope` | [_implementation_profile.py プロフィール](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1157) |
| `write_candidate_audio_comp_selection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5865) |
| `write_draft_core_comp_output_velocities` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L110) |
| `write_draft_core_note_splits` | [_tool_note_split.py を参照](../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L20) |
| `write_draft_core_note_velocities` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L336) |
| `write_draft_core_scale_additions` | [_tool_scale.py で](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L70) |
| `write_draft_core_velocity_batch` | [_tool_velocity.py で](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L29) |
| `write_ostfp_audio_comp_selection` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5874) |
| `write_ostfp_comp_output_velocities` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5684) |
| `write_ostfp_note_splits` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5717) |
| `write_ostfp_note_velocities` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5653) |
| `write_ostfp_scale_additions` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5702) |
| `write_ostfp_velocity_batch` | [パッケージ パッケージ](../../../../sdk/python/src/ostf_sdk/_package.py#L5669) |
