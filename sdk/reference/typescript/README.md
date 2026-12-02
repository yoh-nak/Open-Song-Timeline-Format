# TypeScript API

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/README.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/README.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/README.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/README.md)

[全言語 / All languages](../README.md)

関数・型・定数から宣言と使用例に進めます。 / Select a public name to see its contract and usage.

[OSTFの全体図 / Ecosystem map](../../../docs/OVERVIEW.md) · [仕様分野から探す / By area](#by-area)

## 原本の一部を読む / Read a byte range

~~~typescript
import { ByteSequence, type ArtifactIdentity } from "ostf-sdk-development";
const source = new Uint8Array([60, 64, 67]);
const snapshot = ByteSequence.capture(source, 3);
const identity: Readonly<ArtifactIdentity> = await snapshot.identify();
console.log(identity.byteLength, [...snapshot.copyRange(1, 2, 2)]); // 3 [64, 67]
~~~

`capture` の上限は原本全体、`copyRange` の上限はコピー先に適用されます。[ByteSequence](bytes.md#bytesequence) · [ファイルを開く](archive.md#openproject)

## 目的から探す / By task

| したいこと | 最初に呼ぶAPI |
|---|---|
| 歌唱エディターでノートに先行する子音の位置を表示したい | [readCorePhonemeWindow](score.md#readcorephonemewindow) |
| 歌唱エディターで選択したトラックの歌詞をノートに重ねたい | [readCoreLyricWindow](score.md#readcorelyricwindow) |
| ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい | [readCoreNoteWindow](score.md#readcorenotewindow) |
| 同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい | [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) |
| 小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい | [readLiteNoteWindow](migrate.md#readlitenotewindow) |
| 単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい | [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) |
| 単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい | [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) |
| 音声に保存済みのゲイン、ディレイ、ハードクリップ、ソフトサチュレーションをかけたい | [renderPortableDspSerial](audio.md#renderportabledspserial) |
| あるtickで表情カーブが指している値を読みたい | [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) |
| 小節数やコード名で書いたLite曲を通常の譜面として扱いたい | [expandLite](migrate.md#expandlite) |
| リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) |
| 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい | [openProject](archive.md#openproject) |
| AIへ現在の制作状態から楽曲部分を渡したい | [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) |
| 部分アレンジが許可した範囲だけを変更したか採用前に確認したい | [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) |

### 分野別の全項目 / All entries by topic

- [ツールを発見し、編集を提案する / Discover tools and propose edits](tools.md) (47)
- [差分を交換してトランザクションを保存する / Exchange changes and persist transactions](exchange.md) (37)
- [セッションの参加・同期・再開を扱う / Inspect and resume sessions](sessions.md) (16)
- [生成の入力・候補・採用を追う / Track generation inputs, candidates and adoption](generation.md) (55)
- [演奏表現と信号処理を扱う / Interpret expression and process audio](audio.md) (6)
- [対応能力・根拠・再現性を確かめる / Check capabilities and reproducibility](evidence.md) (28)
- [Liteファイルを読み、版や形式を変換する / Read Lite and convert formats](migrate.md) (61)
- [プロジェクトを開き、宣言・素材・参照をたどる / Open packages and resolve resources](archive.md) (102)
- [譜面・ノート・時間軸・編集履歴を調べる / Read scores, notes, timing and history](score.md) (42)
- [原本のバイト・版・診断を扱う / Retain bytes and inspect diagnostics](bytes.md) (7)

## By area

APIが扱う文書や相互運用契約で探せます。変換など複数の対象に関わる項目はそれぞれに掲載します。

### Lite

[全体図での位置 / Role](../../../docs/OVERVIEW.md#lite)

- [collapseToLite](migrate.md#collapsetolite)
- [convertCoreToLite](migrate.md#convertcoretolite)
- [convertLiteToCore](migrate.md#convertlitetocore)
- [convertOstfpToLite](migrate.md#convertostfptolite)
- [expandLite](migrate.md#expandlite)
- [expandLiteBytes](migrate.md#expandlitebytes)
- [LiteCollapseError](migrate.md#litecollapseerror)
- [LiteCollapseIssue](migrate.md#litecollapseissue)
- [LiteCollapseReason](migrate.md#litecollapsereason)
- [LiteConversionLocations](migrate.md#liteconversionlocations)
- [LiteOmittedSongField](migrate.md#liteomittedsongfield)
- [LiteWindowNote](migrate.md#litewindownote)
- [projectCoreToLite](migrate.md#projectcoretolite)
- [projectOstfpToLite](migrate.md#projectostfptolite)
- [readLiteNoteWindow](migrate.md#readlitenotewindow)

### Core

[全体図での位置 / Role](../../../docs/OVERVIEW.md#core)

- [addCoreSubtitle](score.md#addcoresubtitle)
- [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle)
- [collapseToLite](migrate.md#collapsetolite)
- [convertCoreToLite](migrate.md#convertcoretolite)
- [convertLiteToCore](migrate.md#convertlitetocore)
- [CoreInspection](score.md#coreinspection)
- [CoreLyricWindow](score.md#corelyricwindow)
- [CoreSubtitleEditPreview](score.md#coresubtitleeditpreview)
- [CoreSubtitlePresenceEditPreview](score.md#coresubtitlepresenceeditpreview)
- [CoreTakeGroupDiagnostic](score.md#coretakegroupdiagnostic)
- [CoreTitleEditPreview](score.md#coretitleeditpreview)
- [CoreVisitNote](score.md#corevisitnote)
- [CoreWindowAlignment](score.md#corewindowalignment)
- [CoreWindowMidiEvent](score.md#corewindowmidievent)
- [CoreWindowNote](score.md#corewindownote)
- [CoreWindowPhoneme](score.md#corewindowphoneme)
- [DraftClipVelocityEdit](tools.md#draftclipvelocityedit)
- [DraftNoteSplit](tools.md#draftnotesplit)
- [DraftOwnedVelocityChange](tools.md#draftownedvelocitychange)
- [DraftScaleAddition](tools.md#draftscaleaddition)
- [DraftScalePlacement](tools.md#draftscaleplacement)
- [DraftScoreMetadataEditOptions](archive.md#draftscoremetadataeditoptions)
- [DraftSplitNote](tools.md#draftsplitnote)
- [DraftTimeCoordinate](score.md#drafttimecoordinate)
- [DraftToolTake](tools.md#drafttooltake)
- [DraftVelocityChange](tools.md#draftvelocitychange)
- [DraftVelocityCompRegion](tools.md#draftvelocitycompregion)
- [DraftVelocityOwnerNotes](tools.md#draftvelocityownernotes)
- [DraftVelocityOwnerSpan](tools.md#draftvelocityownerspan)
- [DraftVelocityScopeNote](tools.md#draftvelocityscopenote)
- [DraftVelocityWriteTarget](tools.md#draftvelocitywritetarget)
- [encodeDraftScaleContext](tools.md#encodedraftscalecontext)
- [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap)
- [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap)
- [expandLite](migrate.md#expandlite)
- [expandLiteBytes](migrate.md#expandlitebytes)
- [ExpressionVelocityReview](audio.md#expressionvelocityreview)
- [inspectCore](score.md#inspectcore)
- [inspectCoreMigrationSource](score.md#inspectcoremigrationsource)
- [inspectDraftCoreCompNoteLinks](tools.md#inspectdraftcorecompnotelinks)
- [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate)
- [inspectNativeCoreDraft](score.md#inspectnativecoredraft)
- [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope)
- [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute)
- [inspectSuppliedCoreResource](score.md#inspectsuppliedcoreresource)
- [interpretExpressionVelocity](audio.md#interpretexpressionvelocity)
- [LiteConversionLocations](migrate.md#liteconversionlocations)
- [LiteOmittedSongField](migrate.md#liteomittedsongfield)
- [migrateCoreToNativeDraft](migrate.md#migratecoretonativedraft)
- [migrateCoreWithSuppliedResources](migrate.md#migratecorewithsuppliedresources)
- [migrateDraftCoreToCandidate](migrate.md#migratedraftcoretocandidate)
- [openProject](archive.md#openproject)
- [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents)
- [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder)
- [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram)
- [OstfpMidiEntryState](archive.md#ostfpmidientrystate)
- [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning)
- [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview)
- [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview)
- [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview)
- [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact)
- [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview)
- [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror)
- [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection)
- [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection)
- [packageScore](archive.md#packagescore)
- [parseDraftNoteSplits](tools.md#parsedraftnotesplits)
- [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions)
- [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges)
- [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)
- [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition)
- [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit)
- [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval)
- [previewCoreTitleEdit](score.md#previewcoretitleedit)
- [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition)
- [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit)
- [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval)
- [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit)
- [projectCandidateCoreToBaseline](migrate.md#projectcandidatecoretobaseline)
- [projectCoreToLite](migrate.md#projectcoretolite)
- [projectDraftCoreToBaseline](migrate.md#projectdraftcoretobaseline)
- [projectOstfpToLite](migrate.md#projectostfptolite)
- [projectOstfpToScore](migrate.md#projectostfptoscore)
- [readCoreLyricWindow](score.md#readcorelyricwindow)
- [readCoreMidiEventWindow](score.md#readcoremidieventwindow)
- [readCoreNoteWindow](score.md#readcorenotewindow)
- [readCorePhonemeWindow](score.md#readcorephonemewindow)
- [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow)
- [readDraftScaleContext](tools.md#readdraftscalecontext)
- [removeCoreSubtitle](score.md#removecoresubtitle)
- [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle)
- [replaceCandidateCoreTitle](score.md#replacecandidatecoretitle)
- [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle)
- [replaceCoreSubtitle](score.md#replacecoresubtitle)
- [replaceCoreTitle](score.md#replacecoretitle)
- [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence)
- [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle)
- [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle)
- [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle)
- [resolveDraftCoreCompOutputNotes](tools.md#resolvedraftcorecompoutputnotes)
- [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans)
- [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans)
- [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes)
- [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans)
- [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope)
- [resolveDraftVelocityTargetRange](tools.md#resolvedraftvelocitytargetrange)
- [setCandidateCoreSubtitle](score.md#setcandidatecoresubtitle)
- [setCandidateScoreSubtitle](archive.md#setcandidatescoresubtitle)
- [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence)
- [stageDraftNoteSplits](tools.md#stagedraftnotesplits)
- [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)
- [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups)
- [validateCoreInterchange](score.md#validatecoreinterchange)
- [validateCoreResourceStructure](score.md#validatecoreresourcestructure)
- [validateCoreSongReferences](score.md#validatecoresongreferences)
- [validateCoreSpecialTrackReferences](score.md#validatecorespecialtrackreferences)
- [validateCoreTakeGroups](score.md#validatecoretakegroups)
- [validateCoreVocalReferences](score.md#validatecorevocalreferences)
- [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure)
- [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities)
- [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits)
- [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities)
- [writeDraftCoreScaleAdditions](tools.md#writedraftcorescaleadditions)
- [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch)
- [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities)
- [writeOstfpNoteSplits](archive.md#writeostfpnotesplits)
- [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)
- [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions)
- [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch)

### OSTFP

[全体図での位置 / Role](../../../docs/OVERVIEW.md#project)

- [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension)
- [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle)
- [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate)
- [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot)
- [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence)
- [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext)
- [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence)
- [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance)
- [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext)
- [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest)
- [BaselineAudioRenderReplayOptions](migrate.md#baselineaudiorenderreplayoptions)
- [convertOstfpToLite](migrate.md#convertostfptolite)
- [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic)
- [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic)
- [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop)
- [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits)
- [DraftOstfpBaselineProjectionOptions](migrate.md#draftostfpbaselineprojectionoptions)
- [DraftOstfpScaleHost](tools.md#draftostfpscalehost)
- [DraftScoreMetadataEditOptions](archive.md#draftscoremetadataeditoptions)
- [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap)
- [extractDraftOstfpBaselineBlockedCompanions](migrate.md#extractdraftostfpbaselineblockedcompanions)
- [extractOstfpInterchangeOriginal](archive.md#extractostfpinterchangeoriginal)
- [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence)
- [extractOstfpMigrationReviewCompanions](migrate.md#extractostfpmigrationreviewcompanions)
- [inspectBoundInventory](exchange.md#inspectboundinventory)
- [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)
- [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject)
- [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot)
- [inspectDraftOstfpBaselineCompanions](migrate.md#inspectdraftostfpbaselinecompanions)
- [inspectEditionOstfp](archive.md#inspecteditionostfp)
- [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage)
- [inspectNativeOstfpCandidate](archive.md#inspectnativeostfpcandidate)
- [inspectNativeOstfpDraft](archive.md#inspectnativeostfpdraft)
- [inspectOstfp](archive.md#inspectostfp)
- [inspectOstfpHostInventory](archive.md#inspectostfphostinventory)
- [inspectOstfpMigrationSource](archive.md#inspectostfpmigrationsource)
- [inspectOstfpPrefix](archive.md#inspectostfpprefix)
- [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension)
- [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope)
- [inspectSuppliedOstfpExternalAsset](archive.md#inspectsuppliedostfpexternalasset)
- [makeFullProjectInventory](exchange.md#makefullprojectinventory)
- [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory)
- [matchesMigrationHistoryMember](migrate.md#matchesmigrationhistorymember)
- [MigratedGenerationSelection](migrate.md#migratedgenerationselection)
- [migrateDraftOstfpToCandidate](migrate.md#migratedraftostfptocandidate)
- [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft)
- [ObservationEvidenceOptions](evidence.md#observationevidenceoptions)
- [openProject](archive.md#openproject)
- [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents)
- [OstfpInspection](archive.md#ostfpinspection)
- [OstfpLimits](archive.md#ostfplimits)
- [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder)
- [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram)
- [OstfpMidiEntryState](archive.md#ostfpmidientrystate)
- [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning)
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection)
- [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue)
- [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection)
- [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview)
- [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview)
- [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview)
- [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact)
- [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview)
- [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror)
- [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection)
- [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection)
- [PackagedObservationEvidenceOptions](evidence.md#packagedobservationevidenceoptions)
- [packageScore](archive.md#packagescore)
- [planNativeOstfpMigration](migrate.md#plannativeostfpmigration)
- [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue)
- [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition)
- [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit)
- [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval)
- [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit)
- [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline)
- [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline)
- [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot)
- [projectOstfpToLite](migrate.md#projectostfptolite)
- [projectOstfpToScore](migrate.md#projectostfptoscore)
- [readOstfpDocumentBytes](archive.md#readostfpdocumentbytes)
- [recomputePackagedObservation](evidence.md#recomputepackagedobservation)
- [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation)
- [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension)
- [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle)
- [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence)
- [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension)
- [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence)
- [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence)
- [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle)
- [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle)
- [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle)
- [restoreCandidateHistorySnapshot](migrate.md#restorecandidatehistorysnapshot)
- [restoreCandidateMigrationSource](migrate.md#restorecandidatemigrationsource)
- [restoreDraftHistorySnapshot](migrate.md#restoredrafthistorysnapshot)
- [restoreDraftMigrationSource](migrate.md#restoredraftmigrationsource)
- [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence)
- [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension)
- [UnboundOstfpResource](archive.md#unboundostfpresource)
- [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext)
- [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections)
- [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations)
- [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits)
- [validateNativeOstfpHistory](score.md#validatenativeostfphistory)
- [validateOstfp](archive.md#validateostfp)
- [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure)
- [validateOstfpManifestAssetStructure](archive.md#validateostfpmanifestassetstructure)
- [validateOstfpManifestStructure](archive.md#validateostfpmanifeststructure)
- [validateOstfpResourceStructure](archive.md#validateostfpresourcestructure)
- [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection)
- [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration)
- [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration)
- [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit)
- [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit)
- [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins)
- [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities)
- [writeOstfpNoteSplits](archive.md#writeostfpnotesplits)
- [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)
- [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions)
- [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch)

### Production

[全体図での位置 / Role](../../../docs/OVERVIEW.md#production)

- [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension)
- [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate)
- [AudioModelPlaybackError](archive.md#audiomodelplaybackerror)
- [BaselineAudioRenderReplayOptions](migrate.md#baselineaudiorenderreplayoptions)
- [DraftAudioModelDeferredRender](archive.md#draftaudiomodeldeferredrender)
- [DraftAudioModelDiagnostic](archive.md#draftaudiomodeldiagnostic)
- [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic)
- [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic)
- [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop)
- [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits)
- [inspectCandidateAudioCompSelection](archive.md#inspectcandidateaudiocompselection)
- [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)
- [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies)
- [inspectOstfpAudioCompSelection](archive.md#inspectostfpaudiocompselection)
- [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension)
- [OstfpAudioCropCheck](archive.md#ostfpaudiocropcheck)
- [OstfpAudioSelectionDiagnostic](archive.md#ostfpaudioselectiondiagnostic)
- [OstfpAudioVisitInspection](archive.md#ostfpaudiovisitinspection)
- [OstfpAudioVisitSegment](archive.md#ostfpaudiovisitsegment)
- [OstfpAudioVisitSlice](archive.md#ostfpaudiovisitslice)
- [OstfpAutomationValue](archive.md#ostfpautomationvalue)
- [OstfpLiveAudioInspection](archive.md#ostfpliveaudioinspection)
- [OstfpLiveAudioOptions](archive.md#ostfpliveaudiooptions)
- [OstfpNativePhase](archive.md#ostfpnativephase)
- [OstfpNativeStateInspection](archive.md#ostfpnativestateinspection)
- [OstfpPlaybackAtInspection](archive.md#ostfpplaybackatinspection)
- [OstfpPlaybackAtRegion](archive.md#ostfpplaybackatregion)
- [OstfpPlaybackInspection](archive.md#ostfpplaybackinspection)
- [OstfpPlaybackRegionInspection](archive.md#ostfpplaybackregioninspection)
- [OstfpPlaybackRouteAt](archive.md#ostfpplaybackrouteat)
- [OstfpPlaybackRoutingAt](archive.md#ostfpplaybackroutingat)
- [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection)
- [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection)
- [OstfpProductionDeviceSlot](archive.md#ostfpproductiondeviceslot)
- [OstfpProductionRoute](archive.md#ostfpproductionroute)
- [OstfpProductionRoutingInspection](archive.md#ostfpproductionroutinginspection)
- [OstfpRenderAlternativeInspection](archive.md#ostfprenderalternativeinspection)
- [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue)
- [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection)
- [OstfpSidechainInspection](archive.md#ostfpsidechaininspection)
- [OstfpSoloInspection](archive.md#ostfpsoloinspection)
- [OstfpStoredRenderersInspection](archive.md#ostfpstoredrenderersinspection)
- [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension)
- [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension)
- [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension)
- [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections)
- [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel)
- [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups)
- [validateDraftAudioModel](archive.md#validatedraftaudiomodel)
- [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations)
- [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits)
- [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)
- [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups)
- [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection)
- [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration)
- [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration)
- [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit)
- [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement)
- [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement)
- [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope)
- [writeCandidateAudioCompSelection](archive.md#writecandidateaudiocompselection)
- [writeOstfpAudioCompSelection](archive.md#writeostfpaudiocompselection)

### Expression & DSP

[全体図での位置 / Role](../../../docs/OVERVIEW.md#sound)

- [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement)
- [ExpressionVelocityReview](audio.md#expressionvelocityreview)
- [interpretExpressionVelocity](audio.md#interpretexpressionvelocity)
- [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection)
- [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection)
- [renderPortableDspSerial](audio.md#renderportabledspserial)
- [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane)
- [SerialDspInvocation](audio.md#serialdspinvocation)
- [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement)

### Distributed Session

[全体図での位置 / Role](../../../docs/OVERVIEW.md#session)

- [attachDraftSessionSnapshot](sessions.md#attachdraftsessionsnapshot)
- [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession)
- [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot)
- [BaselinePreparedSessionProjection](migrate.md#baselinepreparedsessionprojection)
- [BaselineSessionEventEvidence](sessions.md#baselinesessioneventevidence)
- [BaselineSessionParticipant](sessions.md#baselinesessionparticipant)
- [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent)
- [DraftSessionInput](sessions.md#draftsessioninput)
- [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory)
- [inspectBaselineSessionStateEvent](sessions.md#inspectbaselinesessionstateevent)
- [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline)
- [readBaselineSessionHistory](sessions.md#readbaselinesessionhistory)
- [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)
- [verifyBaselineSessionStateHistory](sessions.md#verifybaselinesessionstatehistory)
- [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle)
- [verifyDraftSessionSnapshot](sessions.md#verifydraftsessionsnapshot)

### Efficient Exchange

[全体図での位置 / Role](../../../docs/OVERVIEW.md#exchange)

- [advanceEfficientProposalStatus](exchange.md#advanceefficientproposalstatus)
- [assembleEfficientBlob](exchange.md#assembleefficientblob)
- [checkEfficientProposalResources](exchange.md#checkefficientproposalresources)
- [EfficientCheckpointRecord](exchange.md#efficientcheckpointrecord)
- [EfficientCheckpointStorage](exchange.md#efficientcheckpointstorage)
- [EfficientCheckpointWrite](exchange.md#efficientcheckpointwrite)
- [EfficientCommitHost](exchange.md#efficientcommithost)
- [EfficientCommitReceipt](exchange.md#efficientcommitreceipt)
- [EfficientInventoryRequest](exchange.md#efficientinventoryrequest)
- [EfficientTransactionSnapshot](exchange.md#efficienttransactionsnapshot)
- [EfficientTransactionStore](exchange.md#efficienttransactionstore)
- [inspectBoundInventory](exchange.md#inspectboundinventory)
- [inspectEfficientBlobChunk](exchange.md#inspectefficientblobchunk)
- [inspectEfficientBlobRequest](exchange.md#inspectefficientblobrequest)
- [inspectEfficientCommitRequest](exchange.md#inspectefficientcommitrequest)
- [inspectEfficientCommitResult](exchange.md#inspectefficientcommitresult)
- [inspectEfficientFragmentRequest](exchange.md#inspectefficientfragmentrequest)
- [inspectEfficientFragmentResponse](exchange.md#inspectefficientfragmentresponse)
- [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest)
- [inspectEfficientInventoryResponse](exchange.md#inspectefficientinventoryresponse)
- [inspectEfficientProposal](exchange.md#inspectefficientproposal)
- [inspectEfficientProposalStatus](exchange.md#inspectefficientproposalstatus)
- [inspectEfficientTransactionRequest](exchange.md#inspectefficienttransactionrequest)
- [InventoryMemberAvailability](exchange.md#inventorymemberavailability)
- [makeEfficientBlobChunk](exchange.md#makeefficientblobchunk)
- [makeEfficientCommitResult](exchange.md#makeefficientcommitresult)
- [makeEfficientProposal](exchange.md#makeefficientproposal)
- [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus)
- [makeFullProjectInventory](exchange.md#makefullprojectinventory)
- [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory)
- [readBlobRange](exchange.md#readblobrange)
- [reconstructEfficientBlobRecipe](exchange.md#reconstructefficientblobrecipe)
- [resolveEfficientFragment](exchange.md#resolveefficientfragment)
- [restoreEfficientBlobChunk](exchange.md#restoreefficientblobchunk)
- [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint)
- [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage)
- [verifyEfficientFragmentValues](exchange.md#verifyefficientfragmentvalues)

### Generation

[全体図での位置 / Role](../../../docs/OVERVIEW.md#generation)

- [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement)
- [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate)
- [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate)
- [AiConnectionManager](generation.md#aiconnectionmanager)
- [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext)
- [authorBaselineGenerationContext](generation.md#authorbaselinegenerationcontext)
- [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate)
- [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome)
- [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest)
- [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext)
- [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest)
- [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate)
- [commitGenerationProviderJobState](generation.md#commitgenerationproviderjobstate)
- [commitGenerationProviderSubmit](generation.md#commitgenerationprovidersubmit)
- [compareCandidateFrameDurationLimit](generation.md#comparecandidateframedurationlimit)
- [compareCandidateSourceDurationLimit](generation.md#comparecandidatesourcedurationlimit)
- [compareDraftVisitDurationLimit](generation.md#comparedraftvisitdurationlimit)
- [correlateGenerationCandidate](generation.md#correlategenerationcandidate)
- [correlateGenerationOffer](generation.md#correlategenerationoffer)
- [createGenerationExchangeAiAdapter](generation.md#creategenerationexchangeaiadapter)
- [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror)
- [DraftGenerationArtifacts](generation.md#draftgenerationartifacts)
- [DraftGenerationInput](generation.md#draftgenerationinput)
- [GenerationCandidateDiagnostic](generation.md#generationcandidatediagnostic)
- [GenerationProjectArtifactInspection](generation.md#generationprojectartifactinspection)
- [GenerationProviderJob](generation.md#generationproviderjob)
- [GenerationSubmissionLedger](generation.md#generationsubmissionledger)
- [initializeDraftAdoption](generation.md#initializedraftadoption)
- [inspectCandidateGenerationInput](generation.md#inspectcandidategenerationinput)
- [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies)
- [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext)
- [inspectGenerationCancellationReply](generation.md#inspectgenerationcancellationreply)
- [inspectGenerationCandidateBinding](generation.md#inspectgenerationcandidatebinding)
- [inspectGenerationCapabilities](generation.md#inspectgenerationcapabilities)
- [inspectGenerationClientJob](generation.md#inspectgenerationclientjob)
- [inspectGenerationDiagnostic](generation.md#inspectgenerationdiagnostic)
- [inspectGenerationJobHistory](generation.md#inspectgenerationjobhistory)
- [inspectGenerationJobState](generation.md#inspectgenerationjobstate)
- [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact)
- [inspectGenerationStatusReply](generation.md#inspectgenerationstatusreply)
- [inspectGenerationSubmission](generation.md#inspectgenerationsubmission)
- [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding)
- [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage)
- [MigratedGenerationSelection](migrate.md#migratedgenerationselection)
- [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue)
- [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot)
- [readDraftAdoption](generation.md#readdraftadoption)
- [readGenerationProviderSubmission](generation.md#readgenerationprovidersubmission)
- [respondGenerationProviderJob](generation.md#respondgenerationproviderjob)
- [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint)
- [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)
- [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext)
- [validateGenerationCandidate](generation.md#validategenerationcandidate)
- [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement)
- [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope)
- [verifyDraftGenerationOutcome](generation.md#verifydraftgenerationoutcome)
- [verifyDraftGenerationPackageScope](generation.md#verifydraftgenerationpackagescope)
- [verifyDraftGenerationRequest](generation.md#verifydraftgenerationrequest)
- [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope)
- [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember)

### OSTF Tools

[全体図での位置 / Role](../../../docs/OVERVIEW.md#tools)

- [DraftNoteSplit](tools.md#draftnotesplit)
- [DraftOstfpScaleHost](tools.md#draftostfpscalehost)
- [DraftOwnedVelocityChange](tools.md#draftownedvelocitychange)
- [DraftScaleAddition](tools.md#draftscaleaddition)
- [DraftScalePlacement](tools.md#draftscaleplacement)
- [DraftSplitNote](tools.md#draftsplitnote)
- [DraftVelocityChange](tools.md#draftvelocitychange)
- [DraftVelocityHost](tools.md#draftvelocityhost)
- [draftVst3ToolDiscoveryId](tools.md#draftvst3tooldiscoveryid)
- [encodeDraftScaleContext](tools.md#encodedraftscalecontext)
- [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest)
- [negotiateDraftTool](tools.md#negotiatedrafttool)
- [parseDraftNoteSplits](tools.md#parsedraftnotesplits)
- [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions)
- [parseDraftToolDescription](tools.md#parsedrafttooldescription)
- [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest)
- [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges)
- [ProjectSyncClient](tools.md#projectsyncclient)
- [ProjectSyncHost](tools.md#projectsynchost)
- [ProjectSyncSnapshot](tools.md#projectsyncsnapshot)
- [readDraftScaleContext](tools.md#readdraftscalecontext)
- [stageDraftNoteSplits](tools.md#stagedraftnotesplits)
- [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)
- [ToolCapabilities](tools.md#toolcapabilities)
- [ToolOperation](tools.md#tooloperation)
- [ToolProposalRequest](tools.md#toolproposalrequest)

### DAW extensions

[全体図での位置 / Role](../../../docs/OVERVIEW.md#daw-extensions)

- [AiConnectionManager](generation.md#aiconnectionmanager)
- [createGenerationExchangeAiAdapter](generation.md#creategenerationexchangeaiadapter)
- [ExternalOstfSession](sessions.md#externalostfsession)

### Profiles & Evidence

[全体図での位置 / Role](../../../docs/OVERVIEW.md#assurance)

- [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence)
- [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance)
- [authorDraftEvidence](evidence.md#authordraftevidence)
- [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject)
- [checkImplementationOffer](evidence.md#checkimplementationoffer)
- [describeCapabilities](evidence.md#describecapabilities)
- [DraftEvidenceInput](evidence.md#draftevidenceinput)
- [DraftScoreMetadataEditOptions](archive.md#draftscoremetadataeditoptions)
- [EqualityObserver](evidence.md#equalityobserver)
- [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence)
- [ImplementationOfferRequest](evidence.md#implementationofferrequest)
- [ImplementationOfferRequirement](evidence.md#implementationofferrequirement)
- [inspectImplementationProfile](evidence.md#inspectimplementationprofile)
- [inspectImplementationProfileEvidence](evidence.md#inspectimplementationprofileevidence)
- [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability)
- [ObservationEvidenceOptions](evidence.md#observationevidenceoptions)
- [PackagedObservationEvidenceOptions](evidence.md#packagedobservationevidenceoptions)
- [PackageEvidenceRole](evidence.md#packageevidencerole)
- [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror)
- [pcmWaveS16leDecoder](evidence.md#pcmwaves16ledecoder)
- [pcmWaveS24leDecoder](evidence.md#pcmwaves24ledecoder)
- [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality)
- [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm)
- [recomputePackagedObservation](evidence.md#recomputepackagedobservation)
- [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation)
- [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence)
- [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence)
- [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence)
- [selectOffer](evidence.md#selectoffer)
- [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence)
- [validateReproducibilityGraph](evidence.md#validatereproducibilitygraph)
- [verifyDraftEvidence](evidence.md#verifydraftevidence)
- [verifyImplementationObservationBindings](evidence.md#verifyimplementationobservationbindings)
- [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit)
- [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins)
- [verifyPcmAuditRecord](evidence.md#verifypcmauditrecord)
- [verifyPcmAuditScope](evidence.md#verifypcmauditscope)

### SDK utilities

[全体図での位置 / Role](../../../docs/OVERVIEW.md#sdk)

- [ArtifactIdentity](bytes.md#artifactidentity)
- [ByteSequence](bytes.md#bytesequence)
- [Diagnostic](bytes.md#diagnostic)
- [DiagnosticCode](bytes.md#diagnosticcode)
- [identifyBytes](bytes.md#identifybytes)
- [SDK_VERSION](bytes.md#sdk_version)
- [SdkError](bytes.md#sdkerror)


## 公開名一覧 / A–Z

- [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) — 既存の制作セッションにホストの拡張設定を新規保存したい
- [addCoreSubtitle](score.md#addcoresubtitle) — 副題が未設定の譜面に副題を付けたい
- [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) — 副題が未設定の譜面に副題を付けたい
- [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) — DSPの代替レンダーを用いる生成候補を採用したい
- [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) — 確認した生成候補をプロジェクトに採用したい
- [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) — 古いレンダーを検査済み候補に差し替えたい
- [advanceEfficientProposalStatus](exchange.md#advanceefficientproposalstatus) — 提案がどの段階にあるかを記録し、相手に伝えたい
- [AiConnectionManager](generation.md#aiconnectionmanager) — DAWとプラグインから許可されたAI接続を再利用し、切断後に同じ生成ジョブを照会したい
- [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) — 現在のプロジェクトに戻れるチェックポイントを残したい
- [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) — 現在のプロジェクトに戻れるチェックポイントを残したい
- [ArtifactIdentity](bytes.md#artifactidentity) — 別の保存時点や転送先のデータが元のバイト列と同じか照合したい
- [assembleEfficientBlob](exchange.md#assembleefficientblob) — 分割転送した素材を受信側で復元したい
- [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) — 作成した5.4生成Contextをプロジェクトと一緒に渡したい
- [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) — どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい
- [attachDraftSessionSnapshot](sessions.md#attachdraftsessionsnapshot) — 複数の演奏者が同じ資料で始められるようにしたい
- [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) — 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい
- [authorBaselineGenerationContext](generation.md#authorbaselinegenerationcontext) — 5.4の生成サービスに、今回の入力曲を明示したい
- [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) — 5.4の参加者に共通の譜面でセッションを準備したい
- [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) — 5.4へ投影した資料の由来を第三者に示したい
- [authorDraftEvidence](evidence.md#authordraftevidence) — どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい
- [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) — AIが出した編曲案を、比較や採用のための候補として渡したい
- [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) — 生成依頼の結果としてどの候補が返ったか記録したい
- [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) — ある曲への生成依頼を作り、受信側で元の曲を照合したい
- [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot) — 複数の演奏者が同じ資料で始められるようにしたい
- [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext) — 移行した曲を新しい生成依頼の入力にしたい
- [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) — 移行後のContextに対応する生成依頼を発行したい
- [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) — ファイルの版が変わったあと、再現性の記録を正しく引き継ぎたい
- [BaselineAudioRenderReplayOptions](migrate.md#baselineaudiorenderreplayoptions) — 5.4に投影したレンダーを再現して照合したい
- [BaselinePreparedSessionProjection](migrate.md#baselinepreparedsessionprojection) — 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい
- [BaselineSessionEventEvidence](sessions.md#baselinesessioneventevidence) — 参加者から届いた状態変更を受理できるか判断したい
- [BaselineSessionParticipant](sessions.md#baselinesessionparticipant) — 5.4の参加者に共通の譜面でセッションを準備したい
- [ByteSequence](bytes.md#bytesequence) — 編集で入力バッファーが変わっても、読込時の原本を再利用したい
- [checkEfficientProposalResources](exchange.md#checkefficientproposalresources) — 変更を採用する前に必要な素材がそろっているか知りたい
- [checkImplementationOffer](evidence.md#checkimplementationoffer) — 必要な操作と条件に合う実装を選びたい
- [collapseToLite](migrate.md#collapsetolite) — 通常の譜面を小さなLiteファイルにして共有したい
- [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) — セッションの状態変更を記録し、再開時に読み直したい
- [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate) — サービスから返す生成候補をジョブに記録したい
- [commitGenerationProviderJobState](generation.md#commitgenerationproviderjobstate) — 生成サービスで進捗や終了状態を確定したい
- [commitGenerationProviderSubmit](generation.md#commitgenerationprovidersubmit) — 生成サービス側で受け付けた依頼を記録したい
- [compareCandidateFrameDurationLimit](generation.md#comparecandidateframedurationlimit) — 長さ制限のある生成依頼に演奏区間が収まるか調べたい
- [compareCandidateSourceDurationLimit](generation.md#comparecandidatesourcedurationlimit) — 長さ制限のある生成依頼に演奏区間が収まるか調べたい
- [compareDraftVisitDurationLimit](generation.md#comparedraftvisitdurationlimit) — 長さ制限のある生成依頼に演奏区間が収まるか調べたい
- [convertCoreToLite](migrate.md#convertcoretolite) — 通常の譜面を小さなLiteファイルにして共有したい
- [convertLiteToCore](migrate.md#convertlitetocore) — Liteの曲をCoreファイルとして他のDAWへ渡したい
- [convertOstfpToLite](migrate.md#convertostfptolite) — パッケージの譜面をLiteで渡せるか調べたい
- [CoreInspection](score.md#coreinspection) — 単体譜面の基本情報を表示し、読み込んだ原本も保持したい
- [CoreLyricWindow](score.md#corelyricwindow) — 選んだ歌唱区間を歌詞付きで別のエディターに渡したい
- [CoreSubtitleEditPreview](score.md#coresubtitleeditpreview) — 既存の副題の変更を確定前に見たい
- [CoreSubtitlePresenceEditPreview](score.md#coresubtitlepresenceeditpreview) — 副題の有無を変える際に変更を事前確認したい
- [CoreTakeGroupDiagnostic](score.md#coretakegroupdiagnostic) — テイク切替前に、保存された候補と採用Compが整合しているか確かめたい
- [CoreTitleEditPreview](score.md#coretitleeditpreview) — 曲名変更を確定する前に、元データと変更後の影響を比較したい
- [CoreVisitNote](score.md#corevisitnote) — 同じ元ノートの複数の演奏をピアノロール上で区別したい
- [CoreWindowAlignment](score.md#corewindowalignment) — ひとつの音節を複数音で歌う場所を表示したい
- [CoreWindowMidiEvent](score.md#corewindowmidievent) — 同じ時刻の操作をメッセージ種別ごとに表示し、チャンネル指定や対象ノートを確認したい
- [CoreWindowNote](score.md#corewindownote) — ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい
- [CoreWindowPhoneme](score.md#corewindowphoneme) — 作者が記録した音素を、別のエディターへ時刻付きで渡したい
- [correlateGenerationCandidate](generation.md#correlategenerationcandidate) — 受け取った編曲候補が、依頼していたジョブから来たものか知りたい
- [correlateGenerationOffer](generation.md#correlategenerationoffer) — あるサービスの提示条件が依頼内容と対応するか確かめたい
- [createGenerationExchangeAiAdapter](generation.md#creategenerationexchangeaiadapter) — 共通AI接続から承認済みのGeneration Exchange依頼を送りたい
- [describeCapabilities](evidence.md#describecapabilities) — SDKがどの音楽編集・交換操作に対応しているかアプリの起動時に調べたい
- [Diagnostic](bytes.md#diagnostic) — 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい
- [DiagnosticCode](bytes.md#diagnosticcode) — 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい
- [DraftAudioModelDeferredRender](archive.md#draftaudiomodeldeferredrender) — 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい
- [DraftAudioModelDiagnostic](archive.md#draftaudiomodeldiagnostic) — 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい
- [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic) — 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい
- [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic) — 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい
- [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop) — 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい
- [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits) — 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい
- [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) — 差し替えた候補のレポートを再発行できない原因を調べたい
- [DraftClipVelocityEdit](tools.md#draftclipvelocityedit) — 複数クリップにまたがる強弱の変更をまとめて適用したい
- [DraftEvidenceInput](evidence.md#draftevidenceinput) — どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい
- [DraftGenerationArtifacts](generation.md#draftgenerationartifacts) — AIが出した編曲案を、比較や採用のための候補として渡したい
- [DraftGenerationInput](generation.md#draftgenerationinput) — 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい
- [DraftNoteSplit](tools.md#draftnotesplit) — 長い1音を複数の打点に変える提案を受け取りたい
- [DraftOstfpBaselineProjectionOptions](migrate.md#draftostfpbaselineprojectionoptions) — 対応する制作プロジェクトを5.4アプリで開ける形にしたい
- [DraftOstfpScaleHost](tools.md#draftostfpscalehost) — 選択範囲のスケール編集をホストの確定・Undoに結び付けたい
- [DraftOwnedVelocityChange](tools.md#draftownedvelocitychange) — ツールの強弱案がどのノートを変えるか確認したい
- [DraftScaleAddition](tools.md#draftscaleaddition) — 受け取ったスケール案が、選択小節のどこに配置されるか確認したい
- [DraftScalePlacement](tools.md#draftscaleplacement) — 受け取ったスケール案が、選択小節のどこに配置されるか確認したい
- [DraftScoreMetadataEditOptions](archive.md#draftscoremetadataeditoptions) — 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい
- [DraftSessionInput](sessions.md#draftsessioninput) — 複数の演奏者が同じ資料で始められるようにしたい
- [DraftSplitNote](tools.md#draftsplitnote) — 長い1音を複数の打点に変える提案を受け取りたい
- [DraftTimeCoordinate](score.md#drafttimecoordinate) — 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい
- [DraftToolTake](tools.md#drafttooltake) — テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい
- [DraftVelocityChange](tools.md#draftvelocitychange) — ツールの強弱案がどのノートを変えるか確認したい
- [DraftVelocityCompRegion](tools.md#draftvelocitycompregion) — テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい
- [DraftVelocityHost](tools.md#draftvelocityhost) — ホスト側で強弱変更のプレビュー、確定、取り消しを管理したい
- [DraftVelocityOwnerNotes](tools.md#draftvelocityownernotes) — 選択範囲をテイクやトラックの所有者ごとに分けて編集したい
- [DraftVelocityOwnerSpan](tools.md#draftvelocityownerspan) — 選択範囲をテイクやトラックの所有者ごとに分けて編集したい
- [DraftVelocityScopeNote](tools.md#draftvelocityscopenote) — トラック・テイク・選択範囲の指定から編集可能なノートを決めたい
- [DraftVelocityWriteTarget](tools.md#draftvelocitywritetarget) — 複数クリップにまたがる強弱の変更をまとめて適用したい
- [draftVst3ToolDiscoveryId](tools.md#draftvst3tooldiscoveryid) — プラグイン名に頼らず、OSTFツールに対応しているかを発見したい
- [EfficientCheckpointRecord](exchange.md#efficientcheckpointrecord) — 編集を中断してもトランザクションを再開できるようにしたい
- [EfficientCheckpointStorage](exchange.md#efficientcheckpointstorage) — 編集を中断してもトランザクションを再開できるようにしたい
- [EfficientCheckpointWrite](exchange.md#efficientcheckpointwrite) — 編集を中断してもトランザクションを再開できるようにしたい
- [EfficientCommitHost](exchange.md#efficientcommithost) — 複数の編集要求に対しホスト側で進捗と確定を管理したい
- [EfficientCommitReceipt](exchange.md#efficientcommitreceipt) — 編集の確定要求に対する結果を呼び出し側に返したい
- [EfficientInventoryRequest](exchange.md#efficientinventoryrequest) — 共同制作の相手がどの目録を求めているか読みたい
- [EfficientTransactionSnapshot](exchange.md#efficienttransactionsnapshot) — 以前の編集トランザクションの状態を照会したい
- [EfficientTransactionStore](exchange.md#efficienttransactionstore) — 複数の編集要求に対しホスト側で進捗と確定を管理したい
- [encodeDraftScaleContext](tools.md#encodedraftscalecontext) — 選択した小節のコードとスケールをツールへ渡したい
- [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) — 異なるツールへ同じ契約で編集案を依頼したい
- [EqualityObserver](evidence.md#equalityobserver) — 再現性レポートの一致判定を実データで追試したい
- [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) — 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい
- [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap) — 草案の譜面またはプロジェクトで、指定した位置を別の時間座標で表したい
- [expandLite](migrate.md#expandlite) — 小節数やコード名で書いたLite曲を通常の譜面として扱いたい
- [expandLiteBytes](migrate.md#expandlitebytes) — 小節数やコード名で書いたLite曲を通常の譜面として扱いたい
- [ExpressionVelocityReview](audio.md#expressionvelocityreview) — 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい
- [ExternalOstfSession](sessions.md#externalostfsession) — OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい
- [extractDraftOstfpBaselineBlockedCompanions](migrate.md#extractdraftostfpbaselineblockedcompanions) — 5.4に戻せない付随文書も元の状態で保管したい
- [extractOstfpInterchangeOriginal](archive.md#extractostfpinterchangeoriginal) — 取り込み時に保存した外部形式の原本を取り出したい
- [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) — 移行に伴い再発行すべき既存の根拠資料を特定したい
- [extractOstfpMigrationReviewCompanions](migrate.md#extractostfpmigrationreviewcompanions) — 移行後に人のレビューが必要な付随資料を保管したい
- [GenerationCandidateDiagnostic](generation.md#generationcandidatediagnostic) — 生成の失敗や候補の問題を画面に表示したい
- [GenerationProjectArtifactInspection](generation.md#generationprojectartifactinspection) — 生成交換で参照されたプロジェクト資料を確認したい
- [GenerationProviderJob](generation.md#generationproviderjob) — クライアントまたは生成サービスでジョブを追跡したい
- [GenerationSubmissionLedger](generation.md#generationsubmissionledger) — 同じ生成依頼が再送された場合に受付の扱いを決めたい
- [identifyBytes](bytes.md#identifybytes) — 別の保存時点や転送先のデータが元のバイト列と同じか照合したい
- [ImplementationOfferRequest](evidence.md#implementationofferrequest) — 必要な操作と条件に合う実装を選びたい
- [ImplementationOfferRequirement](evidence.md#implementationofferrequirement) — 必要な操作と条件に合う実装を選びたい
- [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) — セッションの状態変更を記録し、再開時に読み直したい
- [initializeDraftAdoption](generation.md#initializedraftadoption) — 生成候補の採用を、元の状態から追跡したい
- [inspectBaselineSessionStateEvent](sessions.md#inspectbaselinesessionstateevent) — 参加者から届いた状態変更を受理できるか判断したい
- [inspectBoundInventory](exchange.md#inspectboundinventory) — 受信した目録が手元の実ファイルに対応するかを調べたい
- [inspectCandidateAudioCompSelection](archive.md#inspectcandidateaudiocompselection) — 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい
- [inspectCandidateGenerationInput](generation.md#inspectcandidategenerationinput) — 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい
- [inspectCore](score.md#inspectcore) — 単体譜面の基本情報を表示し、読み込んだ原本も保持したい
- [inspectCoreMigrationSource](score.md#inspectcoremigrationsource) — 旧版Scoreを移行する前に何が引っかかるか知りたい
- [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) — 移行を重ねた音声レンダーがどの過去資料に由来するか追いたい
- [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies) — 生成したレンダーの採用前に、どの素材や文書に依存するか調べたい
- [inspectDraftCoreCompNoteLinks](tools.md#inspectdraftcorecompnotelinks) — Compのどの出力ノートが元テイクのノートに由来するか追いたい
- [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) — プロジェクト履歴に入っている5.4資料を開きたい
- [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) — 編集直前の草案プロジェクトを履歴から開きたい
- [inspectDraftOstfpBaselineCompanions](migrate.md#inspectdraftostfpbaselinecompanions) — 5.4に戻す前に、一緒に移せる付随文書を確認したい
- [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext) — 生成器に渡す入力を確定する前に、対象の文書や曲との対応を調べたい
- [inspectEditionOstfp](archive.md#inspecteditionostfp) — 正式版の6.0プロジェクトを、関連文書を含めて開きたい
- [inspectEfficientBlobChunk](exchange.md#inspectefficientblobchunk) — 分割して届いた素材の断片を点検したい
- [inspectEfficientBlobRequest](exchange.md#inspectefficientblobrequest) — 大きな素材のどのバイト範囲を相手が要求しているか知りたい
- [inspectEfficientCommitRequest](exchange.md#inspectefficientcommitrequest) — 編集案を確定するよう要求されたホストで内容を点検したい
- [inspectEfficientCommitResult](exchange.md#inspectefficientcommitresult) — 編集の確定要求に対する結果を呼び出し側に返したい
- [inspectEfficientFragmentRequest](exchange.md#inspectefficientfragmentrequest) — 譜面から相手が指定した部分だけを返したい
- [inspectEfficientFragmentResponse](exchange.md#inspectefficientfragmentresponse) — 受け取った断片を使う前に応答内容や値の対応を点検したい
- [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest) — 共同制作の相手がどの目録を求めているか読みたい
- [inspectEfficientInventoryResponse](exchange.md#inspectefficientinventoryresponse) — プロジェクトの目録を受け取った側で対象を確認したい
- [inspectEfficientProposal](exchange.md#inspectefficientproposal) — 曲への変更案を共同制作者と交換したい
- [inspectEfficientProposalStatus](exchange.md#inspectefficientproposalstatus) — 提案がどの段階にあるかを記録し、相手に伝えたい
- [inspectEfficientTransactionRequest](exchange.md#inspectefficienttransactionrequest) — 以前の編集トランザクションの状態を照会したい
- [inspectGenerationCancellationReply](generation.md#inspectgenerationcancellationreply) — 生成ジョブの状態照会や中止要求に対応したい
- [inspectGenerationCandidateBinding](generation.md#inspectgenerationcandidatebinding) — 受け取った編曲候補が、依頼していたジョブから来たものか知りたい
- [inspectGenerationCapabilities](generation.md#inspectgenerationcapabilities) — どの生成サービスへ依頼を送れるか判断したい
- [inspectGenerationClientJob](generation.md#inspectgenerationclientjob) — クライアントまたは生成サービスでジョブを追跡したい
- [inspectGenerationDiagnostic](generation.md#inspectgenerationdiagnostic) — 生成の失敗や候補の問題を画面に表示したい
- [inspectGenerationJobHistory](generation.md#inspectgenerationjobhistory) — ジョブでいつどの状態に移ったかを調べたい
- [inspectGenerationJobState](generation.md#inspectgenerationjobstate) — 長い生成処理の進み具合を利用者に表示したい
- [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) — 生成交換で参照されたプロジェクト資料を確認したい
- [inspectGenerationStatusReply](generation.md#inspectgenerationstatusreply) — 生成ジョブの状態照会や中止要求に対応したい
- [inspectGenerationSubmission](generation.md#inspectgenerationsubmission) — 送信済みの生成依頼が何を参照しているか確認したい
- [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) — 送信済みの生成依頼が何を参照しているか確認したい
- [inspectImplementationProfile](evidence.md#inspectimplementationprofile) — 他のアプリがどの機能に対応すると宣言しているか知りたい
- [inspectImplementationProfileEvidence](evidence.md#inspectimplementationprofileevidence) — 対応宣言を支える根拠の構造や参照を確認したい
- [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage) — 過去のどの依頼・候補から今の生成Contextが派生したか知りたい
- [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) — 6.0.0の単体Scoreを版指定で読みたい
- [inspectNativeCoreDraft](score.md#inspectnativecoredraft) — 初期の実験版Coreを開きたい
- [inspectNativeOstfpCandidate](archive.md#inspectnativeostfpcandidate) — 特定の候補版・初期草案のプロジェクトを版指定で読みたい
- [inspectNativeOstfpDraft](archive.md#inspectnativeostfpdraft) — 特定の候補版・初期草案のプロジェクトを版指定で読みたい
- [inspectOstfp](archive.md#inspectostfp) — プロジェクト内の譜面と素材をたどりたい
- [inspectOstfpAudioCompSelection](archive.md#inspectostfpaudiocompselection) — 別の歌テイクを採用する前に、今の選択に依存するレンダーを調べたい
- [inspectOstfpHostInventory](archive.md#inspectostfphostinventory) — 読み込む前に、ホストが扱う必要のある文書や素材を棚卸ししたい
- [inspectOstfpMigrationSource](archive.md#inspectostfpmigrationsource) — 旧版プロジェクトを移行してよいか事前に調べたい
- [inspectOstfpPrefix](archive.md#inspectostfpprefix) — ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい
- [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension) — 制作セッションのホスト拡張を扱えるアダプターへ渡したい
- [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope) — パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい
- [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) — 再現性の観測に使われた素材がそろっているか確認したい
- [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) — リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい
- [inspectSuppliedCoreResource](score.md#inspectsuppliedcoreresource) — 単体スコアに記録した素材IDと受け取ったファイルを照合したい
- [inspectSuppliedOstfpExternalAsset](archive.md#inspectsuppliedostfpexternalasset) — 別途入手した音素材がプロジェクトの求めるファイルか確認したい
- [interpretExpressionVelocity](audio.md#interpretexpressionvelocity) — 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい
- [InventoryMemberAvailability](exchange.md#inventorymemberavailability) — 転送リストの各素材について何を用意するか決めたい
- [LiteCollapseError](migrate.md#litecollapseerror) — Liteに変換できなかった譜面の箇所を作者に知らせたい
- [LiteCollapseIssue](migrate.md#litecollapseissue) — Liteに変換できなかった譜面の箇所を作者に知らせたい
- [LiteCollapseReason](migrate.md#litecollapsereason) — Liteに変換できなかった譜面の箇所を作者に知らせたい
- [LiteConversionLocations](migrate.md#liteconversionlocations) — Liteの曲をCoreファイルとして他のDAWへ渡したい
- [LiteOmittedSongField](migrate.md#liteomittedsongfield) — 曲情報の一部を省略してLiteで交換したい
- [LiteWindowNote](migrate.md#litewindownote) — 小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい
- [makeEfficientBlobChunk](exchange.md#makeefficientblobchunk) — 大きな素材の必要箇所だけを送信したい
- [makeEfficientCommitResult](exchange.md#makeefficientcommitresult) — 編集の確定要求に対する結果を呼び出し側に返したい
- [makeEfficientProposal](exchange.md#makeefficientproposal) — 曲への変更案を共同制作者と交換したい
- [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus) — 提案がどの段階にあるかを記録し、相手に伝えたい
- [makeFullProjectInventory](exchange.md#makefullprojectinventory) — 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい
- [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory) — 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい
- [matchesMigrationHistoryMember](migrate.md#matchesmigrationhistorymember) — 取り出した履歴ファイルが記録どおりの原本か確かめたい
- [migrateCoreToNativeDraft](migrate.md#migratecoretonativedraft) — 5.4の単体譜面を6.0草案の対応形式へ移したい
- [migrateCoreWithSuppliedResources](migrate.md#migratecorewithsuppliedresources) — 旧版のスコアと手元の録音を一緒に移行したい
- [MigratedGenerationSelection](migrate.md#migratedgenerationselection) — 過去のどの依頼・候補から今の生成Contextが派生したか知りたい
- [migrateDraftCoreToCandidate](migrate.md#migratedraftcoretocandidate) — 草案形式の譜面やパッケージを後続の候補形式へ移したい
- [migrateDraftOstfpToCandidate](migrate.md#migratedraftostfptocandidate) — 草案形式の譜面やパッケージを後続の候補形式へ移したい
- [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) — 5.4プロジェクトから草案形式のパッケージを作りたい
- [negotiateDraftTool](tools.md#negotiatedrafttool) — 自作ホストで、選択範囲の編集に対応するツールだけを提示したい
- [ObservationEvidenceOptions](evidence.md#observationevidenceoptions) — パッケージ内の観測結果を、指定した根拠資料を使って追試したい
- [openProject](archive.md#openproject) — 利用者が選んだ.ostfまたは.ostfpを編集画面に開きたい
- [OstfpAudioCropCheck](archive.md#ostfpaudiocropcheck) — 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい
- [OstfpAudioSelectionDiagnostic](archive.md#ostfpaudioselectiondiagnostic) — 採用したテイクの切り出し位置・ゲイン・フェードにずれがないか点検したい
- [OstfpAudioVisitInspection](archive.md#ostfpaudiovisitinspection) — 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい
- [OstfpAudioVisitSegment](archive.md#ostfpaudiovisitsegment) — 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい
- [OstfpAudioVisitSlice](archive.md#ostfpaudiovisitslice) — 繰り返しやジャンプを含む演奏で、どのテイクのどの部分を鳴らすか知りたい
- [OstfpAutomationValue](archive.md#ostfpautomationvalue) — 再生カーソルの位置でどのパラメーター値を使うか表示したい
- [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents) — 有限Visitの境界をまたぐMIDIノートやイベントを再生予定に載せたい
- [OstfpInspection](archive.md#ostfpinspection) — プロジェクト内の譜面と素材をたどりたい
- [OstfpLimits](archive.md#ostfplimits) — 大きすぎるプロジェクトを開く際のメモリ使用を制限したい
- [OstfpLiveAudioInspection](archive.md#ostfpliveaudioinspection) — 演奏時に手動指定や起動順などの条件でテイクを選びたい
- [OstfpLiveAudioOptions](archive.md#ostfpliveaudiooptions) — 演奏時に手動指定や起動順などの条件でテイクを選びたい
- [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder) — 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい
- [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram) — 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい
- [OstfpMidiEntryState](archive.md#ostfpmidientrystate) — 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい
- [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning) — 曲の途中へジャンプしても、MIDI音色やコントローラーの開始状態を説明したい
- [OstfpNativePhase](archive.md#ostfpnativephase) — 音声リージョンの途中から再生するとき、元素材のどこを読むか計算したい
- [OstfpNativeStateInspection](archive.md#ostfpnativestateinspection) — 保存済みのプラグイン状態を復元するのに必要な素材を探したい
- [OstfpPlaybackAtInspection](archive.md#ostfpplaybackatinspection) — 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい
- [OstfpPlaybackAtRegion](archive.md#ostfpplaybackatregion) — 特定のtickで鳴る候補のリージョンとミュート状態を画面に表示したい
- [OstfpPlaybackInspection](archive.md#ostfpplaybackinspection) — 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい
- [OstfpPlaybackRegionInspection](archive.md#ostfpplaybackregioninspection) — 開いた曲が各リージョンでどの音声素材を使う予定か一覧にしたい
- [OstfpPlaybackRouteAt](archive.md#ostfpplaybackrouteat) — チャンネルの音がどの経路を通ってマスターへ届くか調べたい
- [OstfpPlaybackRoutingAt](archive.md#ostfpplaybackroutingat) — チャンネルの音がどの経路を通ってマスターへ届くか調べたい
- [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection) — デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい
- [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection) — デバイスをPortable DSPで実現するのに必要なグラフと接続を調べたい
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — ファイル種別を調べる初期段階でOSTFPの先頭配置を識別したい
- [OstfpProductionDeviceSlot](archive.md#ostfpproductiondeviceslot) — ミキサーのエフェクト列を保存時の順番と状態で表示したい
- [OstfpProductionRoute](archive.md#ostfpproductionroute) — チャンネルの音がどの経路を通ってマスターへ届くか調べたい
- [OstfpProductionRoutingInspection](archive.md#ostfpproductionroutinginspection) — チャンネルの音がどの経路を通ってマスターへ届くか調べたい
- [OstfpRenderAlternativeInspection](archive.md#ostfprenderalternativeinspection) — プラグインを使えない環境で、保存された代替レンダーを探したい
- [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue) — グラフや付属文書から指した素材が使えない理由を調べたい
- [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection) — グラフや付属文書から指した素材が使えない理由を調べたい
- [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview) — 既存の副題の変更を確定前に見たい
- [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview) — 副題の有無を変える際に変更を事前確認したい
- [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview) — 曲名変更を確定する前に、元データと変更後の影響を比較したい
- [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact) — 曲名変更を確定する前に、元データと変更後の影響を比較したい
- [OstfpSidechainInspection](archive.md#ostfpsidechaininspection) — ソロ再生やサイドチェーンで実際に残る信号経路を確認したい
- [OstfpSoloInspection](archive.md#ostfpsoloinspection) — ソロ再生やサイドチェーンで実際に残る信号経路を確認したい
- [OstfpStoredRenderersInspection](archive.md#ostfpstoredrenderersinspection) — プラグインを使えない環境で、保存された代替レンダーを探したい
- [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview) — パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい
- [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) — パッケージでノートの強さを変える前に、関連文書のレビュー要否を判断したい
- [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection) — 同じ小節を再演したときのトラックごとの発音条件を知りたい
- [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection) — 同じ小節を再演したときのトラックごとの発音条件を知りたい
- [PackagedObservationEvidenceOptions](evidence.md#packagedobservationevidenceoptions) — パッケージ内の観測結果を、指定した根拠資料を使って追試したい
- [PackageEvidenceRole](evidence.md#packageevidencerole) — どの資料についての根拠かを記録し、プロジェクトと一緒に渡したい
- [packageScore](archive.md#packagescore) — 手元の単体譜面をプロジェクト形式で渡したい
- [parseDraftNoteSplits](tools.md#parsedraftnotesplits) — 長い1音を複数の打点に変える提案を受け取りたい
- [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) — 受け取ったスケール案が、選択小節のどこに配置されるか確認したい
- [parseDraftToolDescription](tools.md#parsedrafttooldescription) — プラグイン名に頼らず、OSTFツールに対応しているかを発見したい
- [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) — 異なるツールへ同じ契約で編集案を依頼したい
- [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) — ツールの強弱案がどのノートを変えるか確認したい
- [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) — 2つの録音を比較できない理由を表示したい
- [pcmWaveS16leDecoder](evidence.md#pcmwaves16ledecoder) — WAVE録音をどのデコーダーで読んだか記録したい
- [pcmWaveS24leDecoder](evidence.md#pcmwaves24ledecoder) — WAVE録音をどのデコーダーで読んだか記録したい
- [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) — 複数クリップにまたがる強弱の変更をまとめて適用したい
- [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) — 移行を始める前に、5.4プロジェクトが対象条件を満たすか調べたい
- [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue) — 古い生成依頼やContextを移行先に結び直す準備をしたい
- [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) — 副題を持たない曲に副題を追加する前に変更案を確認したい
- [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit) — 既存の副題の変更を確定前に見たい
- [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval) — 副題の有無を変える際に変更を事前確認したい
- [previewCoreTitleEdit](score.md#previewcoretitleedit) — 曲名変更を確定する前に、元データと変更後の影響を比較したい
- [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) — 副題を持たない曲に副題を追加する前に変更案を確認したい
- [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit) — 既存の副題の変更を確定前に見たい
- [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval) — 副題の有無を変える際に変更を事前確認したい
- [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit) — 曲名変更を確定する前に、元データと変更後の影響を比較したい
- [projectCandidateCoreToBaseline](migrate.md#projectcandidatecoretobaseline) — 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい
- [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) — 対応する制作プロジェクトを5.4アプリで開ける形にしたい
- [projectCoreToLite](migrate.md#projectcoretolite) — 曲情報の一部を省略してLiteで交換したい
- [projectDraftCoreToBaseline](migrate.md#projectdraftcoretobaseline) — 古いDAWに渡すために対応する6.0譜面を5.4へ戻したい
- [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) — 対応する制作プロジェクトを5.4アプリで開ける形にしたい
- [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline) — 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい
- [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) — AIへ現在の制作状態から楽曲部分を渡したい
- [projectOstfpToLite](migrate.md#projectostfptolite) — スコアだけのプロジェクトをバンド用のLiteファイルに書き出したい
- [projectOstfpToScore](migrate.md#projectostfptoscore) — 素材を含むプロジェクトから譜面だけを別アプリへ渡したい
- [ProjectSyncClient](tools.md#projectsyncclient) — Toolの裏側のビューを更新しながら遅延した応答を破棄したい
- [ProjectSyncHost](tools.md#projectsynchost) — 同じ曲を開いている複数のToolへ確定済みの編集を知らせたい
- [ProjectSyncSnapshot](tools.md#projectsyncsnapshot) — 表示範囲外の和声などを同じ改訂で読み直したい
- [readBaselineSessionHistory](sessions.md#readbaselinesessionhistory) — セッションの状態変更を記録し、再開時に読み直したい
- [readBlobRange](exchange.md#readblobrange) — 大きな素材の必要箇所だけを送信したい
- [readCoreLyricWindow](score.md#readcorelyricwindow) — 歌唱エディターで選択したトラックの歌詞をノートに重ねたい
- [readCoreMidiEventWindow](score.md#readcoremidieventwindow) — コントローラーレーンに選択クリップのCC、アフタータッチ、ベンドなどの打点を表示したい
- [readCoreNoteWindow](score.md#readcorenotewindow) — ピアノロールの選択範囲に鳴っている音を、保存済みのテイクから取り出したい
- [readCorePhonemeWindow](score.md#readcorephonemewindow) — 歌唱エディターでノートに先行する子音の位置を表示したい
- [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) — 同じ小節を繰り返す曲で、2回目に選ばれたテイクの音を再生順に表示したい
- [readDraftAdoption](generation.md#readdraftadoption) — 生成候補の採用を、元の状態から追跡したい
- [readDraftScaleContext](tools.md#readdraftscalecontext) — 選択した小節のコードとスケールをツールへ渡したい
- [readGenerationProviderSubmission](generation.md#readgenerationprovidersubmission) — 提供元が受理した後に失われた生成依頼の応答を確認したい
- [readLiteNoteWindow](migrate.md#readlitenotewindow) — 小さなLite譜面で、表示中の小節に重なる旋律だけを読みたい
- [readOstfpDocumentBytes](archive.md#readostfpdocumentbytes) — パッケージから特定のScoreや付属文書を原本のまま取り出したい
- [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) — 再現性レポートの一致判定を実データで追試したい
- [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) — 異なるビット深度の録音にどれだけ差があるか調べたい
- [recomputePackagedObservation](evidence.md#recomputepackagedobservation) — パッケージ内の観測結果を、指定した根拠資料を使って追試したい
- [reconstructEfficientBlobRecipe](exchange.md#reconstructefficientblobrecipe) — 分割転送した素材を受信側で復元したい
- [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation) — ローカル素材の一致を検証し、今回の観測として記録したい
- [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension) — プロジェクトから指定したホスト拡張だけを外したい
- [removeCoreSubtitle](score.md#removecoresubtitle) — 保存済みの副題を取り除きたい
- [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle) — 保存済みの副題を取り除きたい
- [renderPortableDspSerial](audio.md#renderportabledspserial) — 音声に保存済みのゲイン、ディレイ、ハードクリップ、ソフトサチュレーションをかけたい
- [replaceCandidateCoreTitle](score.md#replacecandidatecoretitle) — 譜面の曲名を書き換えて保存したい
- [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) — プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい
- [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension) — レビューしたホスト拡張の設定をプロジェクトに反映したい
- [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle) — 譜面の曲名を書き換えて保存したい
- [replaceCoreSubtitle](score.md#replacecoresubtitle) — 保存済みの副題を新しい表記に直したい
- [replaceCoreTitle](score.md#replacecoretitle) — 譜面の曲名を書き換えて保存したい
- [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence) — プロジェクト名を変えた後も検証資料が更新後のManifestを指すようにしたい
- [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) — 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい
- [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle) — 譜面の曲名を書き換えて保存したい
- [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle) — 保存済みの副題を新しい表記に直したい
- [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle) — 譜面の曲名を書き換えて保存したい
- [resolveDraftCoreCompOutputNotes](tools.md#resolvedraftcorecompoutputnotes) — Compのどの出力ノートが元テイクのノートに由来するか追いたい
- [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) — テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい
- [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) — テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい
- [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) — 選択範囲をテイクやトラックの所有者ごとに分けて編集したい
- [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans) — 選択範囲をテイクやトラックの所有者ごとに分けて編集したい
- [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope) — トラック・テイク・選択範囲の指定から編集可能なノートを決めたい
- [resolveDraftVelocityTargetRange](tools.md#resolvedraftvelocitytargetrange) — トラック・テイク・選択範囲の指定から編集可能なノートを決めたい
- [resolveEfficientFragment](exchange.md#resolveefficientfragment) — 断片要求に対し、手元の資料から該当部分を探したい
- [respondGenerationProviderJob](generation.md#respondgenerationproviderjob) — 生成ジョブの状態照会や中止要求に対応したい
- [restoreCandidateHistorySnapshot](migrate.md#restorecandidatehistorysnapshot) — 過去の編集時点のプロジェクトを取り出したい
- [restoreCandidateMigrationSource](migrate.md#restorecandidatemigrationsource) — 変換結果から移行前の5.4プロジェクトを回収したい
- [restoreDraftHistorySnapshot](migrate.md#restoredrafthistorysnapshot) — 過去の編集時点のプロジェクトを取り出したい
- [restoreDraftMigrationSource](migrate.md#restoredraftmigrationsource) — 変換結果から移行前の5.4プロジェクトを回収したい
- [restoreEfficientBlobChunk](exchange.md#restoreefficientblobchunk) — 転送されたチャンクの内容をバイト列として利用したい
- [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) — 生成サービスの停止後に受付状態やジョブを引き継ぎたい
- [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) — あるtickで表情カーブが指している値を読みたい
- [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint) — 編集を中断してもトランザクションを再開できるようにしたい
- [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint) — 生成サービスの停止後に受付状態やジョブを引き継ぎたい
- [SDK_VERSION](bytes.md#sdk_version) — 配布パッケージを正しく導入できたか確認したい
- [SdkError](bytes.md#sdkerror) — 読み込みに失敗したとき、上限超過・不正な入力などの原因に応じて処理を変えたい
- [selectOffer](evidence.md#selectoffer) — 必要な操作と条件に合う実装を選びたい
- [SerialDspInvocation](audio.md#serialdspinvocation) — 直列DSPを実行する前に、渡すPCMの形式と処理の上限を決めたい
- [setCandidateCoreSubtitle](score.md#setcandidatecoresubtitle) — 6.0の単体Scoreまたは対応するパッケージで副題を設定したい
- [setCandidateScoreSubtitle](archive.md#setcandidatescoresubtitle) — 6.0の単体Scoreまたは対応するパッケージで副題を設定したい
- [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) — 草案プロジェクトで譜面の題名や副題を変更し、依存文書も整合させたい
- [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) — 編集を中断してもトランザクションを再開できるようにしたい
- [stageDraftNoteSplits](tools.md#stagedraftnotesplits) — ノートの分割案にIDを割り当て、確定前に競合を確認したい
- [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions) — 既存スケールや別の編集と衝突しないことを確認してから追加したい
- [ToolCapabilities](tools.md#toolcapabilities) — 自作ホストで、選択範囲の編集に対応するツールだけを提示したい
- [ToolOperation](tools.md#tooloperation) — 自作ホストで、選択範囲の編集に対応するツールだけを提示したい
- [ToolProposalRequest](tools.md#toolproposalrequest) — 異なるツールへ同じ契約で編集案を依頼したい
- [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension) — レビューしたホスト拡張の設定をプロジェクトに反映したい
- [UnboundOstfpResource](archive.md#unboundostfpresource) — 文書中の資源IDが、パッケージ内のどの素材を指すか点検したい
- [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext) — プロジェクトに保存された生成Contextが今の曲に対応するか確認したい
- [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) — 5.4に投影したレンダーを再現して照合したい
- [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) — 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい
- [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) — テイクグループやCompの参照ミスを再生前に検出したい
- [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) — テイク切替前に、保存された候補と採用Compが整合しているか確かめたい
- [validateCoreInterchange](score.md#validatecoreinterchange) — 譜面に記録された外部形式の元資料と対象を確認したい
- [validateCoreResourceStructure](score.md#validatecoreresourcestructure) — 単体Scoreの資源宣言に問題がある箇所を利用者へ示したい
- [validateCoreSongReferences](score.md#validatecoresongreferences) — 曲情報から指定した旋律トラックや歌詞文書を参照できるか確かめたい
- [validateCoreSpecialTrackReferences](score.md#validatecorespecialtrackreferences) — 専用トラックを開く前に、その参照先を確かめたい
- [validateCoreTakeGroups](score.md#validatecoretakegroups) — テイク切替前に、保存された候補と採用Compが整合しているか確かめたい
- [validateCoreVocalReferences](score.md#validatecorevocalreferences) — 歌詞・声部・ノートの対応を歌唱ソフトへ渡す前に点検したい
- [validateDraftAudioModel](archive.md#validatedraftaudiomodel) — 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい
- [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations) — 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい
- [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits) — 譜面メタデータ編集後に再発行したレンダー記録を確認したい
- [validateGenerationCandidate](generation.md#validategenerationcandidate) — AIが出した編曲案を、比較や採用のための候補として渡したい
- [validateNativeOstfpHistory](score.md#validatenativeostfphistory) — パッケージに残された変更履歴を検査したい
- [validateOstfp](archive.md#validateostfp) — プロジェクトを開けない理由を段階別に利用者に示したい
- [validateOstfpAudioModel](archive.md#validateostfpaudiomodel) — 非破壊編集を再現する前に、保存されたAudio Modelとレンダー参照を点検したい
- [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups) — テイクグループやCompの参照ミスを再生前に検出したい
- [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure) — 内包Scoreの資源宣言で不正な行を見つけたい
- [validateOstfpManifestAssetStructure](archive.md#validateostfpmanifestassetstructure) — 素材一覧と資源束縛を読み込む前に記述ミスを確認したい
- [validateOstfpManifestStructure](archive.md#validateostfpmanifeststructure) — Manifest自体の記述を検査したい
- [validateOstfpResourceStructure](archive.md#validateostfpresourcestructure) — 譜面やDSP文書の資源行をまとめて点検したい
- [validateReproducibilityGraph](evidence.md#validatereproducibilitygraph) — 対応宣言を支える根拠の構造や参照を確認したい
- [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection) — 5.4に投影したレンダーを再現して照合したい
- [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection) — 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい
- [verifyBaselineSessionStateHistory](sessions.md#verifybaselinesessionstatehistory) — セッション開始・停止の記録から現在の状態を検証したい
- [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration) — 候補形式に移行したレンダーの根拠を確認したい
- [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration) — 5.4から移行したレンダーが現在の素材と正しく結び付くか確かめたい
- [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit) — 譜面メタデータ編集後に再発行したレンダー記録を確認したい
- [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement) — 提案されたレンダー差し替えの影響を採用前に点検したい
- [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement) — 古くなったDSPの代替音声を置き換える案を事前点検したい
- [verifyDraftEvidence](evidence.md#verifydraftevidence) — 外部から渡された根拠が指定の資料と対応するか確かめたい
- [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) — 部分アレンジが許可した範囲だけを変更したか採用前に確認したい
- [verifyDraftGenerationOutcome](generation.md#verifydraftgenerationoutcome) — 生成依頼の結果としてどの候補が返ったか記録したい
- [verifyDraftGenerationPackageScope](generation.md#verifydraftgenerationpackagescope) — 部分アレンジが許可した範囲だけを変更したか採用前に確認したい
- [verifyDraftGenerationRequest](generation.md#verifydraftgenerationrequest) — ある曲への生成依頼を作り、受信側で元の曲を照合したい
- [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope) — 提案されたレンダー差し替えの影響を採用前に点検したい
- [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle) — セッション開始・停止の記録から現在の状態を検証したい
- [verifyDraftSessionSnapshot](sessions.md#verifydraftsessionsnapshot) — 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい
- [verifyEfficientFragmentValues](exchange.md#verifyefficientfragmentvalues) — 受け取った断片を使う前に応答内容や値の対応を点検したい
- [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember) — 別途受け取った生成依頼が、パッケージ内に保存された依頼と同じか確かめたい
- [verifyImplementationObservationBindings](evidence.md#verifyimplementationobservationbindings) — 再現性の観測に使われた素材がそろっているか確認したい
- [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit) — プロジェクトと一緒に渡されたPCM監査を点検したい
- [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins) — プロジェクトと一緒に渡されたPCM監査を点検したい
- [verifyPcmAuditRecord](evidence.md#verifypcmauditrecord) — 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい
- [verifyPcmAuditScope](evidence.md#verifypcmauditscope) — 音声比較の監査記録が今回の対象や比較条件に対応するか確かめたい
- [writeCandidateAudioCompSelection](archive.md#writecandidateaudiocompselection) — 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい
- [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) — テイク編集で採用したCompの出力ノートに強弱を付けたい
- [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) — 単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい
- [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) — 単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい
- [writeDraftCoreScaleAdditions](tools.md#writedraftcorescaleadditions) — 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい
- [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) — 複数クリップにまたがる強弱の変更をまとめて適用したい
- [writeOstfpAudioCompSelection](archive.md#writeostfpaudiocompselection) — 編集済みの候補テイクから、次に開いたときに選ばれるAudio Compを切り替えたい
- [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) — テイク編集で採用したCompの出力ノートに強弱を付けたい
- [writeOstfpNoteSplits](archive.md#writeostfpnotesplits) — 素材を含む.ostfpプロジェクトのノートを分割して保存したい
- [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities) — .ostfpプロジェクトに含まれるノートの強弱を調整して保存したい
- [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions) — 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい
- [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch) — 複数クリップにまたがる強弱の変更をまとめて適用したい
