# TypeScript API

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/typescript/README.md)



[所有 SDK 编程语言](../../../../../../sdk/reference/README.zh.md)

选择公开名称，查看操作约定与示例。

[OSTF 全景图](../../../../../OVERVIEW.zh.md) · [按规范领域查找](#by-area)

<a id="原本の一部を読む--read-a-byte-range"></a>
## 阅读一个比特范围

~~~typescript
import { ByteSequence, type ArtifactIdentity } from "ostf-sdk-development";
const source = new Uint8Array([60, 64, 67]);
const snapshot = ByteSequence.capture(source, 3);
const identity: Readonly<ArtifactIdentity> = await snapshot.identify();
console.log(identity.byteLength, [...snapshot.copyRange(1, 2, 2)]); // 3 [64, 67]
~~~

`capture` 原始是全部的,`copyRange` 上限将适用于复制。[ByteSequence](bytes.md#bytesequence) · [打开文件](archive.md#openproject)

<a id="目的から探す--by-task"></a>
## 按用途查找

| 目标 | 首先调用的 API |
|---|---|
| 在歌唱编辑器中显示提前发出的辅音。 | [readCorePhonemeWindow](score.md#readcorephonemewindow) |
| 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | [readCoreLyricWindow](score.md#readcorelyricwindow) |
| 查找钢琴卷帘选区中正在发声的已保存音符。 | [readCoreNoteWindow](score.md#readcorenotewindow) |
| 显示每次经过同一小节时采用的音符。 | [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) |
| 显示 Lite 旋律可见小节中的音符。 | [readLiteNoteWindow](migrate.md#readlitenotewindow) |
| 拆分独立乐谱中的已有音符。 | [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) |
| 调整独立乐谱中选定音符的重音。 | [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) |
| 对音频应用已保存的增益、延迟、硬削波或软饱和 | [renderPortableDspSerial](audio.md#renderportabledspserial) |
| 在乐谱指定位置读取表情轨。 | [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) |
| 在读取 Core 的应用中使用精简和弦谱或旋律。 | [expandLite](migrate.md#expandlite) |
| 查看有反复和跳转的歌曲中各小节的演奏顺序。 | [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) |
| 打开乐谱或工程并保留其原始字节。 | [openProject](archive.md#openproject) |
| 把当前制作状态中的音乐数据交给 AI。 | [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) |
| 采纳局部编曲前核对改动是否限于允许范围。 | [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 按主题列出所有条目

- [发现工具并提出编辑建议](tools.md) (47)
- [交换更改并保存事务](exchange.md) (37)
- [检查与恢复会话](sessions.md) (15)
- [跟踪生成输入、候选与采用](generation.md) (52)
- [解释演奏表情与处理音频](audio.md) (6)
- [检查能力与可复现性](evidence.md) (28)
- [读取 Lite 并转换格式](migrate.md) (61)
- [打开工程并解析资源](archive.md) (102)
- [读取乐谱、音符、时间与编辑历史](score.md) (42)
- [保留原始字节并查看诊断](bytes.md) (7)

<a id="by-area"></a>
## 按领域

您可以在 API 处理的文件和相互操作合同中查找。各个主题,如转换等,各个主题都将被列入。

### Lite

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#lite)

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

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#core)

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

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#project)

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

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#production)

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

<a id="expression--dsp"></a>
### 表达和DSP

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#sound)

- [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement)
- [ExpressionVelocityReview](audio.md#expressionvelocityreview)
- [interpretExpressionVelocity](audio.md#interpretexpressionvelocity)
- [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection)
- [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection)
- [renderPortableDspSerial](audio.md#renderportabledspserial)
- [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane)
- [SerialDspInvocation](audio.md#serialdspinvocation)
- [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement)

<a id="distributed-session"></a>
### 分布式会议

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#session)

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

<a id="efficient-exchange"></a>
### 有效交换

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#exchange)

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

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#generation)

- [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement)
- [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate)
- [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate)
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

<a id="ostf-tools"></a>
### OSTF 工具

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#tools)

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

<a id="profiles--evidence"></a>
### 能力声明与验证记录

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#assurance)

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

<a id="sdk-utilities"></a>
### SDK 通用功能

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#sdk)

- [ArtifactIdentity](bytes.md#artifactidentity)
- [ByteSequence](bytes.md#bytesequence)
- [Diagnostic](bytes.md#diagnostic)
- [DiagnosticCode](bytes.md#diagnosticcode)
- [identifyBytes](bytes.md#identifybytes)
- [SDK_VERSION](bytes.md#sdk_version)
- [SdkError](bytes.md#sdkerror)


<a id="公開名一覧--az"></a>
## 公开名称索引

- [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) — 在已有制作会话中保存新的宿主扩展设置。
- [addCoreSubtitle](score.md#addcoresubtitle) — 为尚未设置副标题的乐谱添加副标题。
- [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) — 为尚未设置副标题的乐谱添加副标题。
- [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) — 采纳使用 DSP 替代渲染的生成候选。
- [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) — 将已检查的生成候选采纳到项目中。
- [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) — 将旧渲染替换为已核实的候选。
- [advanceEfficientProposalStatus](exchange.md#advanceefficientproposalstatus) — 跟踪编辑提案并告知对方其当前状态。
- [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) — 保存可恢复当前项目的检查点。
- [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) — 保存可恢复当前项目的检查点。
- [ArtifactIdentity](bytes.md#artifactidentity) — 识别从其他应用收到的确切字节。
- [assembleEfficientBlob](exchange.md#assembleefficientblob) — 在接收端重建分片传输的素材。
- [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) — 将已创建的 5.4 生成 Context 随项目交付。
- [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) — 把证据随项目交付，并注明它对应哪份资料。
- [attachDraftSessionSnapshot](sessions.md#attachdraftsessionsnapshot) — 为所有演奏者准备相同的起始资料。
- [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) — 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。
- [authorBaselineGenerationContext](generation.md#authorbaselinegenerationcontext) — 向 5.4 生成服务明确本次输入的歌曲。
- [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) — 为使用 5.4 的会话参与者准备同一份乐谱。
- [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) — 向第三方说明 5.4 投影资料的来源。
- [authorDraftEvidence](evidence.md#authordraftevidence) — 把证据随项目交付，并注明它对应哪份资料。
- [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) — 将 AI 编曲作为候选方案交给对方比较或采纳。
- [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) — 记录生成请求返回了哪个候选结果。
- [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) — 为一首歌创建生成请求，并在接收端核对来源。
- [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot) — 为所有演奏者准备相同的起始资料。
- [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext) — 将迁移后的歌曲用作新生成请求的输入。
- [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) — 为迁移后的 Context 签发生成请求。
- [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) — 文件换版后继承其可复现性记录。
- [BaselineAudioRenderReplayOptions](migrate.md#baselineaudiorenderreplayoptions) — 重放并核对投影到 5.4 的渲染记录。
- [BaselinePreparedSessionProjection](migrate.md#baselinepreparedsessionprojection) — 让另一位参与者复核面向 5.4 宿主的会话。
- [BaselineSessionEventEvidence](sessions.md#baselinesessioneventevidence) — 判断能否接受参与者发来的状态变更。
- [BaselineSessionParticipant](sessions.md#baselinesessionparticipant) — 为使用 5.4 的会话参与者准备同一份乐谱。
- [ByteSequence](bytes.md#bytesequence) — 检查或编辑文档时保留原始字节。
- [checkEfficientProposalResources](exchange.md#checkefficientproposalresources) — 采纳变更前检查所需素材是否齐备。
- [checkImplementationOffer](evidence.md#checkimplementationoffer) — 为所需操作及条件选择合适的实现。
- [collapseToLite](migrate.md#collapsetolite) — 把常规乐谱转成较小的 Lite 文件来分享。
- [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) — 记录会话状态变更，在重启后重新读取。
- [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate) — 将服务返回的生成候选记录到任务。
- [commitGenerationProviderJobState](generation.md#commitgenerationproviderjobstate) — 在生成服务中提交进度或结束状态。
- [commitGenerationProviderSubmit](generation.md#commitgenerationprovidersubmit) — 记录生成服务已受理的请求。
- [compareCandidateFrameDurationLimit](generation.md#comparecandidateframedurationlimit) — 检查一段演奏是否符合生成请求的时长限制。
- [compareCandidateSourceDurationLimit](generation.md#comparecandidatesourcedurationlimit) — 检查一段演奏是否符合生成请求的时长限制。
- [compareDraftVisitDurationLimit](generation.md#comparedraftvisitdurationlimit) — 检查一段演奏是否符合生成请求的时长限制。
- [convertCoreToLite](migrate.md#convertcoretolite) — 把常规乐谱转成较小的 Lite 文件来分享。
- [convertLiteToCore](migrate.md#convertlitetocore) — 把 Lite 歌曲作为 Core 文件交给其他 DAW。
- [convertOstfpToLite](migrate.md#convertostfptolite) — 检查是否能将包内乐谱作为 Lite 交付。
- [CoreInspection](score.md#coreinspection) — 显示独立乐谱的基本信息，同时保留原始数据。
- [CoreLyricWindow](score.md#corelyricwindow) — 将所选唱段连同歌词发送给另一个编辑器。
- [CoreSubtitleEditPreview](score.md#coresubtitleeditpreview) — 预览替换已有副标题的效果。
- [CoreSubtitlePresenceEditPreview](score.md#coresubtitlepresenceeditpreview) — 预览添加或删除乐谱副标题的效果。
- [CoreTakeGroupDiagnostic](score.md#coretakegroupdiagnostic) — 切换录音片段前核对各条 take 与保存的 comp。
- [CoreTitleEditPreview](score.md#coretitleeditpreview) — 提交曲名修改前比较其影响。
- [CoreVisitNote](score.md#corevisitnote) — 区分同一谱面音符的多次演奏。
- [CoreWindowAlignment](score.md#corewindowalignment) — 显示一个音节在哪几个音符上延唱。
- [CoreWindowMidiEvent](score.md#corewindowmidievent) — 按类型查看同时发生的操作，核对作者写入的通道及目标音符。
- [CoreWindowNote](score.md#corewindownote) — 查找钢琴卷帘选区中正在发声的已保存音符。
- [CoreWindowPhoneme](score.md#corewindowphoneme) — 把作者写入的音素及原始时刻交给其他编辑器。
- [correlateGenerationCandidate](generation.md#correlategenerationcandidate) — 核对候选编曲是否来自预期的任务。
- [correlateGenerationOffer](generation.md#correlategenerationoffer) — 检查服务提供的条件是否符合请求。
- [describeCapabilities](evidence.md#describecapabilities) — 应用启动时查询 SDK 支持哪些音乐编辑或交换操作。
- [Diagnostic](bytes.md#diagnostic) — 按读取失败原因分别处理错误。
- [DiagnosticCode](bytes.md#diagnosticcode) — 按读取失败原因分别处理错误。
- [DraftAudioModelDeferredRender](archive.md#draftaudiomodeldeferredrender) — 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。
- [DraftAudioModelDiagnostic](archive.md#draftaudiomodeldiagnostic) — 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。
- [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic) — 核对从 5.4 迁移的渲染是否仍对应正确素材。
- [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic) — 追溯多次迁移后的音频渲染来源。
- [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop) — 追溯多次迁移后的音频渲染来源。
- [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits) — 追溯多次迁移后的音频渲染来源。
- [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) — 查明为何无法为替换后的候选重新签发报告。
- [DraftClipVelocityEdit](tools.md#draftclipvelocityedit) — 一次修改多个片段中的音符力度。
- [DraftEvidenceInput](evidence.md#draftevidenceinput) — 把证据随项目交付，并注明它对应哪份资料。
- [DraftGenerationArtifacts](generation.md#draftgenerationartifacts) — 将 AI 编曲作为候选方案交给对方比较或采纳。
- [DraftGenerationInput](generation.md#draftgenerationinput) — 确定生成任务输入前，核对文档与歌曲。
- [DraftNoteSplit](tools.md#draftnotesplit) — 接收将长音拆成多次起音的提案。
- [DraftOstfpBaselineProjectionOptions](migrate.md#draftostfpbaselineprojectionoptions) — 让 5.4 应用能打开受支持的制作项目。
- [DraftOstfpScaleHost](tools.md#draftostfpscalehost) — 把选区音阶编辑接入宿主的提交和撤销。
- [DraftOwnedVelocityChange](tools.md#draftownedvelocitychange) — 查看工具的力度提案将改变哪些音符。
- [DraftScaleAddition](tools.md#draftscaleaddition) — 核对建议的音阶将放在所选小节的什么位置。
- [DraftScalePlacement](tools.md#draftscaleplacement) — 核对建议的音阶将放在所选小节的什么位置。
- [DraftScoreMetadataEditOptions](archive.md#draftscoremetadataeditoptions) — 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。
- [DraftSessionInput](sessions.md#draftsessioninput) — 为所有演奏者准备相同的起始资料。
- [DraftSplitNote](tools.md#draftsplitnote) — 接收将长音拆成多次起音的提案。
- [DraftTimeCoordinate](score.md#drafttimecoordinate) — 将草案乐谱或项目中的位置换算到另一时间坐标。
- [DraftToolTake](tools.md#drafttooltake) — 编辑中途切换 take 的选区内的音符力度。
- [DraftVelocityChange](tools.md#draftvelocitychange) — 查看工具的力度提案将改变哪些音符。
- [DraftVelocityCompRegion](tools.md#draftvelocitycompregion) — 编辑中途切换 take 的选区内的音符力度。
- [DraftVelocityHost](tools.md#draftvelocityhost) — 在宿主中管理力度编辑的预览、提交与撤销。
- [DraftVelocityOwnerNotes](tools.md#draftvelocityownernotes) — 按所属 take 或轨道拆分待编辑选区。
- [DraftVelocityOwnerSpan](tools.md#draftvelocityownerspan) — 按所属 take 或轨道拆分待编辑选区。
- [DraftVelocityScopeNote](tools.md#draftvelocityscopenote) — 按轨道、take 或选区确定可编辑的音符。
- [DraftVelocityWriteTarget](tools.md#draftvelocitywritetarget) — 一次修改多个片段中的音符力度。
- [draftVst3ToolDiscoveryId](tools.md#draftvst3tooldiscoveryid) — 通过公共接口 ID 发现支持 OSTF 的工具。
- [EfficientCheckpointRecord](exchange.md#efficientcheckpointrecord) — 在编辑中断后恢复事务。
- [EfficientCheckpointStorage](exchange.md#efficientcheckpointstorage) — 在编辑中断后恢复事务。
- [EfficientCheckpointWrite](exchange.md#efficientcheckpointwrite) — 在编辑中断后恢复事务。
- [EfficientCommitHost](exchange.md#efficientcommithost) — 在宿主中管理多条编辑请求的进度与提交。
- [EfficientCommitReceipt](exchange.md#efficientcommitreceipt) — 向调用方返回编辑提交请求的结果。
- [EfficientInventoryRequest](exchange.md#efficientinventoryrequest) — 读取合作者发来的清单请求。
- [EfficientTransactionSnapshot](exchange.md#efficienttransactionsnapshot) — 查询先前编辑事务的状态。
- [EfficientTransactionStore](exchange.md#efficienttransactionstore) — 在宿主中管理多条编辑请求的进度与提交。
- [encodeDraftScaleContext](tools.md#encodedraftscalecontext) — 把选中小节的和弦与音阶交给工具。
- [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) — 使用同一约定向不同工具请求编辑提案。
- [EqualityObserver](evidence.md#equalityobserver) — 用实际数据复核可复现性报告的匹配结论。
- [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) — 将草案乐谱或项目中的位置换算到另一时间坐标。
- [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap) — 将草案乐谱或项目中的位置换算到另一时间坐标。
- [expandLite](migrate.md#expandlite) — 在读取 Core 的应用中使用精简和弦谱或旋律。
- [expandLiteBytes](migrate.md#expandlitebytes) — 在读取 Core 的应用中使用精简和弦谱或旋律。
- [ExpressionVelocityReview](audio.md#expressionvelocityreview) — 根据表情提出 MIDI 音符力度。
- [extractDraftOstfpBaselineBlockedCompanions](migrate.md#extractdraftostfpbaselineblockedcompanions) — 以原始状态保留无法投影到 5.4 的附属文档。
- [extractOstfpInterchangeOriginal](archive.md#extractostfpinterchangeoriginal) — 提取导入时保留的外部格式原件。
- [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) — 确定哪些既有证据需随迁移重新签发。
- [extractOstfpMigrationReviewCompanions](migrate.md#extractostfpmigrationreviewcompanions) — 保留迁移后需要人工复核的附属资料。
- [GenerationCandidateDiagnostic](generation.md#generationcandidatediagnostic) — 向用户显示生成失败或候选问题。
- [GenerationProjectArtifactInspection](generation.md#generationprojectartifactinspection) — 检查生成交换引用的项目资料。
- [GenerationProviderJob](generation.md#generationproviderjob) — 从客户端或生成服务跟踪任务。
- [GenerationSubmissionLedger](generation.md#generationsubmissionledger) — 处理重复发送的生成请求。
- [identifyBytes](bytes.md#identifybytes) — 识别从其他应用收到的确切字节。
- [ImplementationOfferRequest](evidence.md#implementationofferrequest) — 为所需操作及条件选择合适的实现。
- [ImplementationOfferRequirement](evidence.md#implementationofferrequirement) — 为所需操作及条件选择合适的实现。
- [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) — 记录会话状态变更，在重启后重新读取。
- [initializeDraftAdoption](generation.md#initializedraftadoption) — 从初始状态开始跟踪生成候选的采纳过程。
- [inspectBaselineSessionStateEvent](sessions.md#inspectbaselinesessionstateevent) — 判断能否接受参与者发来的状态变更。
- [inspectBoundInventory](exchange.md#inspectboundinventory) — 核对收到的清单与本地文件。
- [inspectCandidateAudioCompSelection](archive.md#inspectcandidateaudiocompselection) — 改用另一条人声 take 前，找出受影响的渲染。
- [inspectCandidateGenerationInput](generation.md#inspectcandidategenerationinput) — 确定生成任务输入前，核对文档与歌曲。
- [inspectCore](score.md#inspectcore) — 显示独立乐谱的基本信息，同时保留原始数据。
- [inspectCoreMigrationSource](score.md#inspectcoremigrationsource) — 迁移旧版 Score 前查找阻碍项。
- [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) — 追溯多次迁移后的音频渲染来源。
- [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies) — 采纳生成的渲染前检查其依赖哪些素材和文档。
- [inspectDraftCoreCompNoteLinks](tools.md#inspectdraftcorecompnotelinks) — 追踪 comp 输出音符来自哪条原始 take。
- [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) — 打开项目历史中保存的 5.4 资料。
- [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) — 从历史中重新打开编辑前的草案项目。
- [inspectDraftOstfpBaselineCompanions](migrate.md#inspectdraftostfpbaselinecompanions) — 降到 5.4 前检查哪些附属文档可随之迁移。
- [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext) — 确定生成任务输入前，核对文档与歌曲。
- [inspectEditionOstfp](archive.md#inspecteditionostfp) — 连同关联文档打开正式 6.0 项目。
- [inspectEfficientBlobChunk](exchange.md#inspectefficientblobchunk) — 检查分片传输来的素材。
- [inspectEfficientBlobRequest](exchange.md#inspectefficientblobrequest) — 确定对方请求的大型素材字节范围。
- [inspectEfficientCommitRequest](exchange.md#inspectefficientcommitrequest) — 在宿主中检查收到的提交请求。
- [inspectEfficientCommitResult](exchange.md#inspectefficientcommitresult) — 向调用方返回编辑提交请求的结果。
- [inspectEfficientFragmentRequest](exchange.md#inspectefficientfragmentrequest) — 仅返回对方请求的那部分乐谱。
- [inspectEfficientFragmentResponse](exchange.md#inspectefficientfragmentresponse) — 使用收到的片段前检查其响应和值。
- [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest) — 读取合作者发来的清单请求。
- [inspectEfficientInventoryResponse](exchange.md#inspectefficientinventoryresponse) — 在接收端核对项目清单的目标。
- [inspectEfficientProposal](exchange.md#inspectefficientproposal) — 与合作者交换歌曲的编辑提案。
- [inspectEfficientProposalStatus](exchange.md#inspectefficientproposalstatus) — 跟踪编辑提案并告知对方其当前状态。
- [inspectEfficientTransactionRequest](exchange.md#inspectefficienttransactionrequest) — 查询先前编辑事务的状态。
- [inspectGenerationCancellationReply](generation.md#inspectgenerationcancellationreply) — 响应生成任务的状态查询或取消请求。
- [inspectGenerationCandidateBinding](generation.md#inspectgenerationcandidatebinding) — 核对候选编曲是否来自预期的任务。
- [inspectGenerationCapabilities](generation.md#inspectgenerationcapabilities) — 选择可接收生成请求的服务。
- [inspectGenerationClientJob](generation.md#inspectgenerationclientjob) — 从客户端或生成服务跟踪任务。
- [inspectGenerationDiagnostic](generation.md#inspectgenerationdiagnostic) — 向用户显示生成失败或候选问题。
- [inspectGenerationJobHistory](generation.md#inspectgenerationjobhistory) — 追踪生成任务的状态变更。
- [inspectGenerationJobState](generation.md#inspectgenerationjobstate) — 在耗时的生成任务中显示进度。
- [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) — 检查生成交换引用的项目资料。
- [inspectGenerationStatusReply](generation.md#inspectgenerationstatusreply) — 响应生成任务的状态查询或取消请求。
- [inspectGenerationSubmission](generation.md#inspectgenerationsubmission) — 检查已提交的生成请求引用了哪些内容。
- [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) — 检查已提交的生成请求引用了哪些内容。
- [inspectImplementationProfile](evidence.md#inspectimplementationprofile) — 查询其他应用声明支持的功能。
- [inspectImplementationProfileEvidence](evidence.md#inspectimplementationprofileevidence) — 检查支持能力声明的证据结构和引用。
- [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage) — 追溯当前生成 Context 源自哪个请求和候选。
- [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) — 按版本 6.0.0 读取独立的 Score
- [inspectNativeCoreDraft](score.md#inspectnativecoredraft) — 打开早期实验版 Core 文档。
- [inspectNativeOstfpCandidate](archive.md#inspectnativeostfpcandidate) — 按指定候选版或早期草案版打开项目。
- [inspectNativeOstfpDraft](archive.md#inspectnativeostfpdraft) — 按指定候选版或早期草案版打开项目。
- [inspectOstfp](archive.md#inspectostfp) — 查看项目内的乐谱和资源。
- [inspectOstfpAudioCompSelection](archive.md#inspectostfpaudiocompselection) — 改用另一条人声 take 前，找出受影响的渲染。
- [inspectOstfpHostInventory](archive.md#inspectostfphostinventory) — 加载前盘点宿主需处理的文档与素材。
- [inspectOstfpMigrationSource](archive.md#inspectostfpmigrationsource) — 迁移前评估旧版项目。
- [inspectOstfpPrefix](archive.md#inspectostfpprefix) — 在文件类型识别阶段检查 OSTFP 的起始布局。
- [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension) — 将制作会话的宿主扩展交给兼容的适配器。
- [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope) — 修改包内音符力度前，找出需要复核的关联文档。
- [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) — 确认可复现性观测使用的素材是否齐备。
- [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) — 查看有反复和跳转的歌曲中各小节的演奏顺序。
- [inspectSuppliedCoreResource](score.md#inspectsuppliedcoreresource) — 按 ID 检查收到的文件是否匹配独立 Core 资源
- [inspectSuppliedOstfpExternalAsset](archive.md#inspectsuppliedostfpexternalasset) — 检查另行取得的声音素材是否为项目要求的文件。
- [interpretExpressionVelocity](audio.md#interpretexpressionvelocity) — 根据表情提出 MIDI 音符力度。
- [InventoryMemberAvailability](exchange.md#inventorymemberavailability) — 确定传输清单中哪些素材需要获取。
- [LiteCollapseError](migrate.md#litecollapseerror) — 向作者解释乐谱中哪些部分无法转为 Lite。
- [LiteCollapseIssue](migrate.md#litecollapseissue) — 向作者解释乐谱中哪些部分无法转为 Lite。
- [LiteCollapseReason](migrate.md#litecollapsereason) — 向作者解释乐谱中哪些部分无法转为 Lite。
- [LiteConversionLocations](migrate.md#liteconversionlocations) — 把 Lite 歌曲作为 Core 文件交给其他 DAW。
- [LiteOmittedSongField](migrate.md#liteomittedsongfield) — 以 Lite 交换时允许省略部分歌曲信息。
- [LiteWindowNote](migrate.md#litewindownote) — 显示 Lite 旋律可见小节中的音符。
- [makeEfficientBlobChunk](exchange.md#makeefficientblobchunk) — 只发送大型素材中所需的部分。
- [makeEfficientCommitResult](exchange.md#makeefficientcommitresult) — 向调用方返回编辑提交请求的结果。
- [makeEfficientProposal](exchange.md#makeefficientproposal) — 与合作者交换歌曲的编辑提案。
- [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus) — 跟踪编辑提案并告知对方其当前状态。
- [makeFullProjectInventory](exchange.md#makefullprojectinventory) — 传输前列出交付整个项目所需的文件。
- [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory) — 共享供生成或协作使用的音乐快照组成。
- [matchesMigrationHistoryMember](migrate.md#matchesmigrationhistorymember) — 核对提取的历史文件是否就是记录的原件。
- [migrateCoreToNativeDraft](migrate.md#migratecoretonativedraft) — 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。
- [migrateCoreWithSuppliedResources](migrate.md#migratecorewithsuppliedresources) — 连同本地录音迁移旧歌曲文件
- [MigratedGenerationSelection](migrate.md#migratedgenerationselection) — 追溯当前生成 Context 源自哪个请求和候选。
- [migrateDraftCoreToCandidate](migrate.md#migratedraftcoretocandidate) — 将草案格式的乐谱或项目包迁移到后续候选格式。
- [migrateDraftOstfpToCandidate](migrate.md#migratedraftostfptocandidate) — 将草案格式的乐谱或项目包迁移到后续候选格式。
- [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) — 从 5.4 项目创建草案格式的包。
- [negotiateDraftTool](tools.md#negotiatedrafttool) — 在宿主中只显示能编辑当前选区的工具。
- [ObservationEvidenceOptions](evidence.md#observationevidenceoptions) — 使用指定证据重新验证包内观测。
- [openProject](archive.md#openproject) — 打开乐谱或工程并保留其原始字节。
- [OstfpAudioCropCheck](archive.md#ostfpaudiocropcheck) — 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。
- [OstfpAudioSelectionDiagnostic](archive.md#ostfpaudioselectiondiagnostic) — 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。
- [OstfpAudioVisitInspection](archive.md#ostfpaudiovisitinspection) — 在反复或跳转时确定实际播放哪条 take 的哪一段。
- [OstfpAudioVisitSegment](archive.md#ostfpaudiovisitsegment) — 在反复或跳转时确定实际播放哪条 take 的哪一段。
- [OstfpAudioVisitSlice](archive.md#ostfpaudiovisitslice) — 在反复或跳转时确定实际播放哪条 take 的哪一段。
- [OstfpAutomationValue](archive.md#ostfpautomationvalue) — 显示播放光标位置应使用的参数值。
- [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents) — 调度跨越有限 Visit 边界的 MIDI 音符和事件。
- [OstfpInspection](archive.md#ostfpinspection) — 查看项目内的乐谱和资源。
- [OstfpLimits](archive.md#ostfplimits) — 限制打开大型项目时的内存用量。
- [OstfpLiveAudioInspection](archive.md#ostfpliveaudioinspection) — 演奏时按手动指定或激活顺序等条件选择 take。
- [OstfpLiveAudioOptions](archive.md#ostfpliveaudiooptions) — 演奏时按手动指定或激活顺序等条件选择 take。
- [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder) — 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。
- [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram) — 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。
- [OstfpMidiEntryState](archive.md#ostfpmidientrystate) — 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。
- [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning) — 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。
- [OstfpNativePhase](archive.md#ostfpnativephase) — 从音频区域中段播放时，计算应从原素材何处读取。
- [OstfpNativeStateInspection](archive.md#ostfpnativestateinspection) — 找到恢复插件已保存状态所需的素材。
- [OstfpPlaybackAtInspection](archive.md#ostfpplaybackatinspection) — 显示指定 tick 的候选区域及静音状态。
- [OstfpPlaybackAtRegion](archive.md#ostfpplaybackatregion) — 显示指定 tick 的候选区域及静音状态。
- [OstfpPlaybackInspection](archive.md#ostfpplaybackinspection) — 列出歌曲各区域预定使用的音频素材。
- [OstfpPlaybackRegionInspection](archive.md#ostfpplaybackregioninspection) — 列出歌曲各区域预定使用的音频素材。
- [OstfpPlaybackRouteAt](archive.md#ostfpplaybackrouteat) — 追踪某个通道到主输出的音频路径。
- [OstfpPlaybackRoutingAt](archive.md#ostfpplaybackroutingat) — 追踪某个通道到主输出的音频路径。
- [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection) — 检查以 Portable DSP 运行设备所需的图及连接。
- [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection) — 检查以 Portable DSP 运行设备所需的图及连接。
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — 在文件类型识别阶段检查 OSTFP 的起始布局。
- [OstfpProductionDeviceSlot](archive.md#ostfpproductiondeviceslot) — 按保存的顺序和状态显示混音器效果链。
- [OstfpProductionRoute](archive.md#ostfpproductionroute) — 追踪某个通道到主输出的音频路径。
- [OstfpProductionRoutingInspection](archive.md#ostfpproductionroutinginspection) — 追踪某个通道到主输出的音频路径。
- [OstfpRenderAlternativeInspection](archive.md#ostfprenderalternativeinspection) — 缺少插件时查找已保存的替代渲染。
- [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue) — 查明图或附属文档引用的素材为何不可用。
- [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection) — 查明图或附属文档引用的素材为何不可用。
- [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview) — 预览替换已有副标题的效果。
- [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview) — 预览添加或删除乐谱副标题的效果。
- [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview) — 提交曲名修改前比较其影响。
- [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact) — 提交曲名修改前比较其影响。
- [OstfpSidechainInspection](archive.md#ostfpsidechaininspection) — 检查独奏或侧链下仍然生效的信号路径。
- [OstfpSoloInspection](archive.md#ostfpsoloinspection) — 检查独奏或侧链下仍然生效的信号路径。
- [OstfpStoredRenderersInspection](archive.md#ostfpstoredrenderersinspection) — 缺少插件时查找已保存的替代渲染。
- [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview) — 修改包内音符力度前，找出需要复核的关联文档。
- [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) — 修改包内音符力度前，找出需要复核的关联文档。
- [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection) — 判断同一小节重奏时各轨道是否发声。
- [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection) — 判断同一小节重奏时各轨道是否发声。
- [PackagedObservationEvidenceOptions](evidence.md#packagedobservationevidenceoptions) — 使用指定证据重新验证包内观测。
- [PackageEvidenceRole](evidence.md#packageevidencerole) — 把证据随项目交付，并注明它对应哪份资料。
- [packageScore](archive.md#packagescore) — 把手头的独立乐谱以项目形式交付。
- [parseDraftNoteSplits](tools.md#parsedraftnotesplits) — 接收将长音拆成多次起音的提案。
- [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) — 核对建议的音阶将放在所选小节的什么位置。
- [parseDraftToolDescription](tools.md#parsedrafttooldescription) — 通过公共接口 ID 发现支持 OSTF 的工具。
- [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) — 使用同一约定向不同工具请求编辑提案。
- [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) — 查看工具的力度提案将改变哪些音符。
- [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) — 说明两段录音无法比较的原因
- [pcmWaveS16leDecoder](evidence.md#pcmwaves16ledecoder) — 标记读取 WAVE 录音所用的解码器
- [pcmWaveS24leDecoder](evidence.md#pcmwaves24ledecoder) — 标记读取 WAVE 录音所用的解码器
- [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) — 一次修改多个片段中的音符力度。
- [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) — 开始迁移前核对 5.4 项目是否满足条件。
- [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue) — 准备将旧生成请求或 Context 重新绑定到迁移结果。
- [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) — 向歌曲添加首个副标题前预览修改。
- [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit) — 预览替换已有副标题的效果。
- [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval) — 预览添加或删除乐谱副标题的效果。
- [previewCoreTitleEdit](score.md#previewcoretitleedit) — 提交曲名修改前比较其影响。
- [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) — 向歌曲添加首个副标题前预览修改。
- [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit) — 预览替换已有副标题的效果。
- [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval) — 预览添加或删除乐谱副标题的效果。
- [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit) — 提交曲名修改前比较其影响。
- [projectCandidateCoreToBaseline](migrate.md#projectcandidatecoretobaseline) — 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。
- [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) — 让 5.4 应用能打开受支持的制作项目。
- [projectCoreToLite](migrate.md#projectcoretolite) — 以 Lite 交换时允许省略部分歌曲信息。
- [projectDraftCoreToBaseline](migrate.md#projectdraftcoretobaseline) — 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。
- [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) — 让 5.4 应用能打开受支持的制作项目。
- [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline) — 让另一位参与者复核面向 5.4 宿主的会话。
- [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) — 把当前制作状态中的音乐数据交给 AI。
- [projectOstfpToLite](migrate.md#projectostfptolite) — 将仅含 Score 的项目导出为乐队使用的 Lite 文件
- [projectOstfpToScore](migrate.md#projectostfptoscore) — 只将含素材项目中的乐谱交给另一应用。
- [ProjectSyncClient](tools.md#projectsyncclient) — 更新工具的背面视图时,想破坏迟到的回复。
- [ProjectSyncHost](tools.md#projectsynchost) — 我想告诉你确定的编辑到多个工具打开相同的歌曲。
- [ProjectSyncSnapshot](tools.md#projectsyncsnapshot) — 希望在外界的 Harmony 等,以相同的修改重新阅读。
- [readBaselineSessionHistory](sessions.md#readbaselinesessionhistory) — 记录会话状态变更，在重启后重新读取。
- [readBlobRange](exchange.md#readblobrange) — 只发送大型素材中所需的部分。
- [readCoreLyricWindow](score.md#readcorelyricwindow) — 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。
- [readCoreMidiEventWindow](score.md#readcoremidieventwindow) — 在控制器轨中显示所选片段的 CC、触后和弯音控制点。
- [readCoreNoteWindow](score.md#readcorenotewindow) — 查找钢琴卷帘选区中正在发声的已保存音符。
- [readCorePhonemeWindow](score.md#readcorephonemewindow) — 在歌唱编辑器中显示提前发出的辅音。
- [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) — 显示每次经过同一小节时采用的音符。
- [readDraftAdoption](generation.md#readdraftadoption) — 从初始状态开始跟踪生成候选的采纳过程。
- [readDraftScaleContext](tools.md#readdraftscalecontext) — 把选中小节的和弦与音阶交给工具。
- [readLiteNoteWindow](migrate.md#readlitenotewindow) — 显示 Lite 旋律可见小节中的音符。
- [readOstfpDocumentBytes](archive.md#readostfpdocumentbytes) — 从包中按原样提取指定乐谱或附属文档。
- [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) — 用实际数据复核可复现性报告的匹配结论。
- [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) — 测量不同位深录音之间的差异
- [recomputePackagedObservation](evidence.md#recomputepackagedobservation) — 使用指定证据重新验证包内观测。
- [reconstructEfficientBlobRecipe](exchange.md#reconstructefficientblobrecipe) — 在接收端重建分片传输的素材。
- [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation) — 验证本地素材是否一致，并记录本次观测。
- [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension) — 仅移除项目中指定的宿主扩展。
- [removeCoreSubtitle](score.md#removecoresubtitle) — 删除已保存的副标题。
- [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle) — 删除已保存的副标题。
- [renderPortableDspSerial](audio.md#renderportabledspserial) — 对音频应用已保存的增益、延迟、硬削波或软饱和
- [replaceCandidateCoreTitle](score.md#replacecandidatecoretitle) — 修改并保存乐谱里的曲名。
- [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) — 更改项目名后，使证据仍关联到更新的 Manifest。
- [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension) — 将已复核的宿主扩展设置应用到项目。
- [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle) — 修改并保存乐谱里的曲名。
- [replaceCoreSubtitle](score.md#replacecoresubtitle) — 修正已有副标题的文字。
- [replaceCoreTitle](score.md#replacecoretitle) — 修改并保存乐谱里的曲名。
- [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence) — 更改项目名后，使证据仍关联到更新的 Manifest。
- [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) — 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。
- [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle) — 修改并保存乐谱里的曲名。
- [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle) — 修正已有副标题的文字。
- [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle) — 修改并保存乐谱里的曲名。
- [resolveDraftCoreCompOutputNotes](tools.md#resolvedraftcorecompoutputnotes) — 追踪 comp 输出音符来自哪条原始 take。
- [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) — 编辑中途切换 take 的选区内的音符力度。
- [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) — 编辑中途切换 take 的选区内的音符力度。
- [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) — 按所属 take 或轨道拆分待编辑选区。
- [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans) — 按所属 take 或轨道拆分待编辑选区。
- [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope) — 按轨道、take 或选区确定可编辑的音符。
- [resolveDraftVelocityTargetRange](tools.md#resolvedraftvelocitytargetrange) — 按轨道、take 或选区确定可编辑的音符。
- [resolveEfficientFragment](exchange.md#resolveefficientfragment) — 根据片段请求在本地资料中寻找相应部分。
- [respondGenerationProviderJob](generation.md#respondgenerationproviderjob) — 响应生成任务的状态查询或取消请求。
- [restoreCandidateHistorySnapshot](migrate.md#restorecandidatehistorysnapshot) — 取回先前编辑时的项目。
- [restoreCandidateMigrationSource](migrate.md#restorecandidatemigrationsource) — 从迁移结果中找回原来的 5.4 项目。
- [restoreDraftHistorySnapshot](migrate.md#restoredrafthistorysnapshot) — 取回先前编辑时的项目。
- [restoreDraftMigrationSource](migrate.md#restoredraftmigrationsource) — 从迁移结果中找回原来的 5.4 项目。
- [restoreEfficientBlobChunk](exchange.md#restoreefficientblobchunk) — 以字节序列使用已传输分片的内容。
- [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) — 生成服务中断后恢复受理状态和任务。
- [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) — 在乐谱指定位置读取表情轨。
- [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint) — 在编辑中断后恢复事务。
- [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint) — 生成服务中断后恢复受理状态和任务。
- [SDK_VERSION](bytes.md#sdk_version) — 确认当前安装并运行的 SDK 版本。
- [SdkError](bytes.md#sdkerror) — 按读取失败原因分别处理错误。
- [selectOffer](evidence.md#selectoffer) — 为所需操作及条件选择合适的实现。
- [SerialDspInvocation](audio.md#serialdspinvocation) — 运行串联 DSP 前确定 PCM 格式与处理上限。
- [setCandidateCoreSubtitle](score.md#setcandidatecoresubtitle) — 为独立 6.0 乐谱或受支持的项目包设置副标题。
- [setCandidateScoreSubtitle](archive.md#setcandidatescoresubtitle) — 为独立 6.0 乐谱或受支持的项目包设置副标题。
- [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) — 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。
- [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) — 在编辑中断后恢复事务。
- [stageDraftNoteSplits](tools.md#stagedraftnotesplits) — 给分割音符分配 ID，提交前检查冲突。
- [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions) — 添加音阶前检查与现有音阶或其他编辑的冲突。
- [ToolCapabilities](tools.md#toolcapabilities) — 在宿主中只显示能编辑当前选区的工具。
- [ToolOperation](tools.md#tooloperation) — 在宿主中只显示能编辑当前选区的工具。
- [ToolProposalRequest](tools.md#toolproposalrequest) — 使用同一约定向不同工具请求编辑提案。
- [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension) — 将已复核的宿主扩展设置应用到项目。
- [UnboundOstfpResource](archive.md#unboundostfpresource) — 根据文档资源 ID 找到包内素材。
- [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext) — 核对项目中保存的生成 Context 是否仍对应当前歌曲。
- [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) — 重放并核对投影到 5.4 的渲染记录。
- [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) — 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。
- [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) — 播放前发现 take 组或 comp 的引用错误。
- [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) — 切换录音片段前核对各条 take 与保存的 comp。
- [validateCoreInterchange](score.md#validatecoreinterchange) — 检查乐谱中记录的外部格式来源资料与目标。
- [validateCoreResourceStructure](score.md#validatecoreresourcestructure) — 向用户标明独立乐谱中资源声明的问题位置。
- [validateCoreSongReferences](score.md#validatecoresongreferences) — 核对歌曲信息引用的旋律轨道或歌词文档。
- [validateCoreSpecialTrackReferences](score.md#validatecorespecialtrackreferences) — 打开专用轨道前核对其引用。
- [validateCoreTakeGroups](score.md#validatecoretakegroups) — 切换录音片段前核对各条 take 与保存的 comp。
- [validateCoreVocalReferences](score.md#validatecorevocalreferences) — 向歌声软件交付数据前，核对歌词、声部与音符。
- [validateDraftAudioModel](archive.md#validatedraftaudiomodel) — 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。
- [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations) — 核对从 5.4 迁移的渲染是否仍对应正确素材。
- [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits) — 检查乐谱元数据编辑后重新签发的渲染记录。
- [validateGenerationCandidate](generation.md#validategenerationcandidate) — 将 AI 编曲作为候选方案交给对方比较或采纳。
- [validateNativeOstfpHistory](score.md#validatenativeostfphistory) — 检查包内保存的变更历史。
- [validateOstfp](archive.md#validateostfp) — 向用户说明打开项目失败在哪一步。
- [validateOstfpAudioModel](archive.md#validateostfpaudiomodel) — 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。
- [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups) — 播放前发现 take 组或 comp 的引用错误。
- [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure) — 查找内嵌乐谱中的无效资源声明。
- [validateOstfpManifestAssetStructure](archive.md#validateostfpmanifestassetstructure) — 读取素材清单与资源绑定前发现写错的条目。
- [validateOstfpManifestStructure](archive.md#validateostfpmanifeststructure) — 单独检查 Manifest 文档。
- [validateOstfpResourceStructure](archive.md#validateostfpresourcestructure) — 集中检查乐谱和 DSP 文档的资源条目。
- [validateReproducibilityGraph](evidence.md#validatereproducibilitygraph) — 检查支持能力声明的证据结构和引用。
- [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection) — 重放并核对投影到 5.4 的渲染记录。
- [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection) — 让另一位参与者复核面向 5.4 宿主的会话。
- [verifyBaselineSessionStateHistory](sessions.md#verifybaselinesessionstatehistory) — 用开始、停止记录验证会话当前状态。
- [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration) — 核实迁移到候选格式的渲染依据。
- [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration) — 核对从 5.4 迁移的渲染是否仍对应正确素材。
- [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit) — 检查乐谱元数据编辑后重新签发的渲染记录。
- [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement) — 采纳渲染替换提案前检查其影响。
- [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement) — 事先检查替换过期 DSP 备用音频的提案。
- [verifyDraftEvidence](evidence.md#verifydraftevidence) — 核实外部证据是否指向指定资料。
- [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) — 采纳局部编曲前核对改动是否限于允许范围。
- [verifyDraftGenerationOutcome](generation.md#verifydraftgenerationoutcome) — 记录生成请求返回了哪个候选结果。
- [verifyDraftGenerationPackageScope](generation.md#verifydraftgenerationpackagescope) — 采纳局部编曲前核对改动是否限于允许范围。
- [verifyDraftGenerationRequest](generation.md#verifydraftgenerationrequest) — 为一首歌创建生成请求，并在接收端核对来源。
- [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope) — 采纳渲染替换提案前检查其影响。
- [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle) — 用开始、停止记录验证会话当前状态。
- [verifyDraftSessionSnapshot](sessions.md#verifydraftsessionsnapshot) — 开始演奏前确认快照是否指向当前项目。
- [verifyEfficientFragmentValues](exchange.md#verifyefficientfragmentvalues) — 使用收到的片段前检查其响应和值。
- [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember) — 核对另行收到的生成请求与包中所存的请求是否相同。
- [verifyImplementationObservationBindings](evidence.md#verifyimplementationobservationbindings) — 确认可复现性观测使用的素材是否齐备。
- [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit) — 检查随项目交付的 PCM 审核记录。
- [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins) — 检查随项目交付的 PCM 审核记录。
- [verifyPcmAuditRecord](evidence.md#verifypcmauditrecord) — 核对音频比较审核的目标和条件。
- [verifyPcmAuditScope](evidence.md#verifypcmauditscope) — 核对音频比较审核的目标和条件。
- [writeCandidateAudioCompSelection](archive.md#writecandidateaudiocompselection) — 切换下次打开项目时选中的音频 comp。
- [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) — 修改已采纳 comp 输出音符的力度。
- [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) — 拆分独立乐谱中的已有音符。
- [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) — 调整独立乐谱中选定音符的重音。
- [writeDraftCoreScaleAdditions](tools.md#writedraftcorescaleadditions) — 把已协商的音阶写入歌曲，使其他应用能直接读取。
- [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) — 一次修改多个片段中的音符力度。
- [writeOstfpAudioCompSelection](archive.md#writeostfpaudiocompselection) — 切换下次打开项目时选中的音频 comp。
- [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) — 修改已采纳 comp 输出音符的力度。
- [writeOstfpNoteSplits](archive.md#writeostfpnotesplits) — 分割并保存含素材的 OSTFP 项目内的音符。
- [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities) — 调整并保存 OSTFP 项目中的音符力度。
- [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions) — 把已协商的音阶写入歌曲，使其他应用能直接读取。
- [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch) — 一次修改多个片段中的音符力度。
