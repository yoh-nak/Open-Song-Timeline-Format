# TypeScript API

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/typescript/README.md)



[All SDK bindings](../../../../../../sdk/reference/README.md)

Select a public name to see its contract and usage.

[OSTF ecosystem map](../../../../../OVERVIEW.md) · [Browse by area](#by-area)

<a id="原本の一部を読む--read-a-byte-range"></a>
## Read a byte range

~~~typescript
import { ByteSequence, type ArtifactIdentity } from "ostf-sdk-development";
const source = new Uint8Array([60, 64, 67]);
const snapshot = ByteSequence.capture(source, 3);
const identity: Readonly<ArtifactIdentity> = await snapshot.identify();
console.log(identity.byteLength, [...snapshot.copyRange(1, 2, 2)]); // 3 [64, 67]
~~~

`capture` The top limit is the original.`copyRange` The upper limit is applied to the copy first.[ByteSequence](bytes.md#bytesequence) · [Open the file.](archive.md#openproject)

<a id="目的から探す--by-task"></a>
## Find an API by task

| Task | Start with this API |
|---|---|
| Show where a singer starts a consonant before the note. | [readCorePhonemeWindow](score.md#readcorephonemewindow) |
| Display the selected track’s lyrics alongside its notes in a vocal editor. | [readCoreLyricWindow](score.md#readcorelyricwindow) |
| Find saved notes sounding in a piano-roll selection. | [readCoreNoteWindow](score.md#readcorenotewindow) |
| Show the notes selected on each pass through a repeated bar. | [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) |
| Show the notes in the visible bars of a Lite melody. | [readLiteNoteWindow](migrate.md#readlitenotewindow) |
| Split an authored note in a standalone score. | [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) |
| Adjust the accents of selected notes in a standalone score. | [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) |
| Apply saved gain, delay, hard clipping or soft saturation to audio | [renderPortableDspSerial](audio.md#renderportabledspserial) |
| Read an expression lane at a score position. | [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) |
| Use a compact chord chart or melody in an application that reads Core. | [expandLite](migrate.md#expandlite) |
| Find the order of bars when a song repeats or jumps. | [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) |
| Open a score or project while retaining its original bytes. | [openProject](archive.md#openproject) |
| Send musical state from the current production to an AI system. | [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) |
| Check whether an arrangement candidate changed only the permitted passage. | [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### All entries by topic

- [Discover tools and propose edits](tools.md) (47)
- [Exchange changes and persist transactions](exchange.md) (37)
- [Inspect and resume sessions](sessions.md) (15)
- [Track generation inputs, candidates and adoption](generation.md) (52)
- [Interpret expression and process audio](audio.md) (6)
- [Check capabilities and reproducibility](evidence.md) (28)
- [Read Lite and convert formats](migrate.md) (61)
- [Open packages and resolve resources](archive.md) (102)
- [Read scores, notes, timing and history](score.md) (42)
- [Retain bytes and inspect diagnostics](bytes.md) (7)

## By area

You can find in the documents and interoperability contracts that the API deals with. A number of subjects involving the conversion are published in each.

### Lite

[See this area on the map](../../../../../OVERVIEW.md#lite)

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

[See this area on the map](../../../../../OVERVIEW.md#core)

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

[See this area on the map](../../../../../OVERVIEW.md#project)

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

[See this area on the map](../../../../../OVERVIEW.md#production)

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

[See this area on the map](../../../../../OVERVIEW.md#sound)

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

[See this area on the map](../../../../../OVERVIEW.md#session)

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

[See this area on the map](../../../../../OVERVIEW.md#exchange)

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

[See this area on the map](../../../../../OVERVIEW.md#generation)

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

### OSTF Tools

[See this area on the map](../../../../../OVERVIEW.md#tools)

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

### Profiles & evidence

[See this area on the map](../../../../../OVERVIEW.md#assurance)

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

[See this area on the map](../../../../../OVERVIEW.md#sdk)

- [ArtifactIdentity](bytes.md#artifactidentity)
- [ByteSequence](bytes.md#bytesequence)
- [Diagnostic](bytes.md#diagnostic)
- [DiagnosticCode](bytes.md#diagnosticcode)
- [identifyBytes](bytes.md#identifybytes)
- [SDK_VERSION](bytes.md#sdk_version)
- [SdkError](bytes.md#sdkerror)


<a id="公開名一覧--az"></a>
## All public names (A–Z)

- [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) — Save new host-extension settings in an existing production session.
- [addCoreSubtitle](score.md#addcoresubtitle) — Add a subtitle to a score that has none.
- [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) — Add a subtitle to a score that has none.
- [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) — Adopt a generated candidate that uses a DSP fallback render.
- [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) — Adopt a reviewed generation candidate into a project.
- [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) — Replace an older render with a verified candidate.
- [advanceEfficientProposalStatus](exchange.md#advanceefficientproposalstatus) — Track an edit proposal and tell a peer its current state.
- [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) — Keep a checkpoint to restore the current project.
- [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) — Keep a checkpoint to restore the current project.
- [ArtifactIdentity](bytes.md#artifactidentity) — Identify the exact bytes received from another application.
- [assembleEfficientBlob](exchange.md#assembleefficientblob) — Reconstruct an asset received in fragments.
- [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) — Deliver a generated 5.4 Context with the project.
- [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) — Attach evidence to the project and identify what it describes.
- [attachDraftSessionSnapshot](sessions.md#attachdraftsessionsnapshot) — Prepare the same starting material for all musicians.
- [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) — Check a saved Audio Model and its render references before replaying nondestructive edits.
- [authorBaselineGenerationContext](generation.md#authorbaselinegenerationcontext) — Specify the input song for a 5.4 generation service.
- [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) — Prepare a shared score for session participants using 5.4.
- [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) — Show a third party where a 5.4 projection came from.
- [authorDraftEvidence](evidence.md#authordraftevidence) — Attach evidence to the project and identify what it describes.
- [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) — Share an AI arrangement as a candidate for comparison or adoption.
- [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) — Record which candidate a generation request returned.
- [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) — Request generation for a song and verify the source on receipt.
- [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot) — Prepare the same starting material for all musicians.
- [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext) — Use a migrated song as input to another generation request.
- [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) — Issue a generation request for the migrated Context.
- [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) — Carry reproducibility records forward after changing a file version.
- [BaselineAudioRenderReplayOptions](migrate.md#baselineaudiorenderreplayoptions) — Reproduce and verify a render projection to 5.4.
- [BaselinePreparedSessionProjection](migrate.md#baselinepreparedsessionprojection) — Let another participant verify a session projected for a 5.4 host.
- [BaselineSessionEventEvidence](sessions.md#baselinesessioneventevidence) — Decide whether to accept a participant's state change.
- [BaselineSessionParticipant](sessions.md#baselinesessionparticipant) — Prepare a shared score for session participants using 5.4.
- [ByteSequence](bytes.md#bytesequence) — Keep the original bytes while inspecting or editing a document.
- [checkEfficientProposalResources](exchange.md#checkefficientproposalresources) — Check that the assets required to accept a change are available.
- [checkImplementationOffer](evidence.md#checkimplementationoffer) — Choose an implementation that meets the required operation and conditions.
- [collapseToLite](migrate.md#collapsetolite) — Share a regular score as a smaller Lite file.
- [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) — Record session changes and read them back after a restart.
- [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate) — Record a candidate on the job before returning it from a service.
- [commitGenerationProviderJobState](generation.md#commitgenerationproviderjobstate) — Commit progress or termination on a generation service.
- [commitGenerationProviderSubmit](generation.md#commitgenerationprovidersubmit) — Record a request accepted by a generation service.
- [compareCandidateFrameDurationLimit](generation.md#comparecandidateframedurationlimit) — Check whether a musical interval fits a generation request's duration limit.
- [compareCandidateSourceDurationLimit](generation.md#comparecandidatesourcedurationlimit) — Check whether a musical interval fits a generation request's duration limit.
- [compareDraftVisitDurationLimit](generation.md#comparedraftvisitdurationlimit) — Check whether a musical interval fits a generation request's duration limit.
- [convertCoreToLite](migrate.md#convertcoretolite) — Share a regular score as a smaller Lite file.
- [convertLiteToCore](migrate.md#convertlitetocore) — Send a Lite song to another DAW as a Core file.
- [convertOstfpToLite](migrate.md#convertostfptolite) — Check whether a packaged score can be exchanged as Lite.
- [CoreInspection](score.md#coreinspection) — Display a score's basic information while retaining its original bytes.
- [CoreLyricWindow](score.md#corelyricwindow) — Send a selected vocal passage to another editor with its lyrics.
- [CoreSubtitleEditPreview](score.md#coresubtitleeditpreview) — Preview replacing an existing subtitle.
- [CoreSubtitlePresenceEditPreview](score.md#coresubtitlepresenceeditpreview) — Preview adding or removing the score subtitle.
- [CoreTakeGroupDiagnostic](score.md#coretakegroupdiagnostic) — Check takes and the saved comp before switching takes.
- [CoreTitleEditPreview](score.md#coretitleeditpreview) — Preview a title change before committing the edit.
- [CoreVisitNote](score.md#corevisitnote) — Distinguish repeated appearances of one written note.
- [CoreWindowAlignment](score.md#corewindowalignment) — Show where a singer sustains one syllable across several notes.
- [CoreWindowMidiEvent](score.md#corewindowmidievent) — Inspect simultaneous messages by type, authored channel and target note.
- [CoreWindowNote](score.md#corewindownote) — Find saved notes sounding in a piano-roll selection.
- [CoreWindowPhoneme](score.md#corewindowphoneme) — Pass a timed phoneme to another editor without guessing its pronunciation.
- [correlateGenerationCandidate](generation.md#correlategenerationcandidate) — Check that a candidate arrangement belongs to the expected job.
- [correlateGenerationOffer](generation.md#correlategenerationoffer) — Check a service's offer against a request.
- [describeCapabilities](evidence.md#describecapabilities) — Discover SDK capabilities when an application starts.
- [Diagnostic](bytes.md#diagnostic) — Handle read errors according to their cause.
- [DiagnosticCode](bytes.md#diagnosticcode) — Handle read errors according to their cause.
- [DraftAudioModelDeferredRender](archive.md#draftaudiomodeldeferredrender) — Check a saved Audio Model and its render references before replaying nondestructive edits.
- [DraftAudioModelDiagnostic](archive.md#draftaudiomodeldiagnostic) — Check a saved Audio Model and its render references before replaying nondestructive edits.
- [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic) — Check that renders migrated from 5.4 still point to the correct assets.
- [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic) — Trace an audio render through several migrations.
- [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop) — Trace an audio render through several migrations.
- [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits) — Trace an audio render through several migrations.
- [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) — Find why a replacement candidate's report cannot be reissued.
- [DraftClipVelocityEdit](tools.md#draftclipvelocityedit) — Apply note velocity edits across several clips together.
- [DraftEvidenceInput](evidence.md#draftevidenceinput) — Attach evidence to the project and identify what it describes.
- [DraftGenerationArtifacts](generation.md#draftgenerationartifacts) — Share an AI arrangement as a candidate for comparison or adoption.
- [DraftGenerationInput](generation.md#draftgenerationinput) — Check the input documents and song before submitting a generation job.
- [DraftNoteSplit](tools.md#draftnotesplit) — Receive a proposal to split a sustained note into several attacks.
- [DraftOstfpBaselineProjectionOptions](migrate.md#draftostfpbaselineprojectionoptions) — Open a supported production project in a 5.4 application.
- [DraftOstfpScaleHost](tools.md#draftostfpscalehost) — Integrate scale edits on a selection with host commit and Undo.
- [DraftOwnedVelocityChange](tools.md#draftownedvelocitychange) — See which notes a proposed velocity change would affect.
- [DraftScaleAddition](tools.md#draftscaleaddition) — Check where a proposed scale would be placed in the selected bars.
- [DraftScalePlacement](tools.md#draftscaleplacement) — Check where a proposed scale would be placed in the selected bars.
- [DraftScoreMetadataEditOptions](archive.md#draftscoremetadataeditoptions) — Change a draft score title or subtitle and keep dependent documents consistent.
- [DraftSessionInput](sessions.md#draftsessioninput) — Prepare the same starting material for all musicians.
- [DraftSplitNote](tools.md#draftsplitnote) — Receive a proposal to split a sustained note into several attacks.
- [DraftTimeCoordinate](score.md#drafttimecoordinate) — Convert a position in a draft score or project to another clock.
- [DraftToolTake](tools.md#drafttooltake) — Edit velocities across a selection that changes take partway through.
- [DraftVelocityChange](tools.md#draftvelocitychange) — See which notes a proposed velocity change would affect.
- [DraftVelocityCompRegion](tools.md#draftvelocitycompregion) — Edit velocities across a selection that changes take partway through.
- [DraftVelocityHost](tools.md#draftvelocityhost) — Manage velocity previews, commits and Undo in a host.
- [DraftVelocityOwnerNotes](tools.md#draftvelocityownernotes) — Split an edit selection by take or track owner.
- [DraftVelocityOwnerSpan](tools.md#draftvelocityownerspan) — Split an edit selection by take or track owner.
- [DraftVelocityScopeNote](tools.md#draftvelocityscopenote) — Determine which notes can be edited in a track, take or selection.
- [DraftVelocityWriteTarget](tools.md#draftvelocitywritetarget) — Apply note velocity edits across several clips together.
- [draftVst3ToolDiscoveryId](tools.md#draftvst3tooldiscoveryid) — Discover an OSTF tool by its public interface ID.
- [EfficientCheckpointRecord](exchange.md#efficientcheckpointrecord) — Resume an interrupted edit transaction.
- [EfficientCheckpointStorage](exchange.md#efficientcheckpointstorage) — Resume an interrupted edit transaction.
- [EfficientCheckpointWrite](exchange.md#efficientcheckpointwrite) — Resume an interrupted edit transaction.
- [EfficientCommitHost](exchange.md#efficientcommithost) — Manage progress and commits for multiple edit requests in a host.
- [EfficientCommitReceipt](exchange.md#efficientcommitreceipt) — Return the outcome of an edit commit request.
- [EfficientInventoryRequest](exchange.md#efficientinventoryrequest) — Read a collaborator's inventory request.
- [EfficientTransactionSnapshot](exchange.md#efficienttransactionsnapshot) — Query the state of an earlier edit transaction.
- [EfficientTransactionStore](exchange.md#efficienttransactionstore) — Manage progress and commits for multiple edit requests in a host.
- [encodeDraftScaleContext](tools.md#encodedraftscalecontext) — Send the chords and scales of selected bars to a tool.
- [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) — Request an edit proposal from different tools through the same contract.
- [EqualityObserver](evidence.md#equalityobserver) — Recheck a reproducibility report against actual data.
- [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) — Convert a position in a draft score or project to another clock.
- [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap) — Convert a position in a draft score or project to another clock.
- [expandLite](migrate.md#expandlite) — Use a compact chord chart or melody in an application that reads Core.
- [expandLiteBytes](migrate.md#expandlitebytes) — Use a compact chord chart or melody in an application that reads Core.
- [ExpressionVelocityReview](audio.md#expressionvelocityreview) — Use expression to propose a MIDI note velocity.
- [extractDraftOstfpBaselineBlockedCompanions](migrate.md#extractdraftostfpbaselineblockedcompanions) — Retain sidecar documents that a 5.4 projection cannot represent.
- [extractOstfpInterchangeOriginal](archive.md#extractostfpinterchangeoriginal) — Recover the original external file retained during import.
- [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) — Find the evidence that needs reissuing after migration.
- [extractOstfpMigrationReviewCompanions](migrate.md#extractostfpmigrationreviewcompanions) — Keep sidecars that need human review after migration.
- [GenerationCandidateDiagnostic](generation.md#generationcandidatediagnostic) — Show a generation failure or candidate issue to the user.
- [GenerationProjectArtifactInspection](generation.md#generationprojectartifactinspection) — Inspect project materials referenced by a generation exchange.
- [GenerationProviderJob](generation.md#generationproviderjob) — Track a generation job from a client or service.
- [GenerationSubmissionLedger](generation.md#generationsubmissionledger) — Handle a resubmitted generation request.
- [identifyBytes](bytes.md#identifybytes) — Identify the exact bytes received from another application.
- [ImplementationOfferRequest](evidence.md#implementationofferrequest) — Choose an implementation that meets the required operation and conditions.
- [ImplementationOfferRequirement](evidence.md#implementationofferrequirement) — Choose an implementation that meets the required operation and conditions.
- [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) — Record session changes and read them back after a restart.
- [initializeDraftAdoption](generation.md#initializedraftadoption) — Track adoption of a generated candidate from its starting state.
- [inspectBaselineSessionStateEvent](sessions.md#inspectbaselinesessionstateevent) — Decide whether to accept a participant's state change.
- [inspectBoundInventory](exchange.md#inspectboundinventory) — Check the received inventory against local files.
- [inspectCandidateAudioCompSelection](archive.md#inspectcandidateaudiocompselection) — Identify renders affected by choosing another vocal take.
- [inspectCandidateGenerationInput](generation.md#inspectcandidategenerationinput) — Check the input documents and song before submitting a generation job.
- [inspectCore](score.md#inspectcore) — Display a score's basic information while retaining its original bytes.
- [inspectCoreMigrationSource](score.md#inspectcoremigrationsource) — Find blockers before migrating an older score.
- [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) — Trace an audio render through several migrations.
- [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies) — Check which assets and documents a candidate render depends on.
- [inspectDraftCoreCompNoteLinks](tools.md#inspectdraftcorecompnotelinks) — Trace a comp output note back to its source take.
- [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) — Inspect a 5.4 package saved in project history.
- [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) — Reopen a draft project from immediately before an edit.
- [inspectDraftOstfpBaselineCompanions](migrate.md#inspectdraftostfpbaselinecompanions) — Check which sidecar documents can be projected to 5.4.
- [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext) — Check the input documents and song before submitting a generation job.
- [inspectEditionOstfp](archive.md#inspecteditionostfp) — Open a released 6.0 project with its associated documents.
- [inspectEfficientBlobChunk](exchange.md#inspectefficientblobchunk) — Inspect chunks of a transferred asset.
- [inspectEfficientBlobRequest](exchange.md#inspectefficientblobrequest) — Read the byte range a peer needs from a large asset.
- [inspectEfficientCommitRequest](exchange.md#inspectefficientcommitrequest) — Inspect an incoming commit request in the host.
- [inspectEfficientCommitResult](exchange.md#inspectefficientcommitresult) — Return the outcome of an edit commit request.
- [inspectEfficientFragmentRequest](exchange.md#inspectefficientfragmentrequest) — Return only the portion of a score requested by a peer.
- [inspectEfficientFragmentResponse](exchange.md#inspectefficientfragmentresponse) — Check a fragment response before using its contents.
- [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest) — Read a collaborator's inventory request.
- [inspectEfficientInventoryResponse](exchange.md#inspectefficientinventoryresponse) — Inspect what a received project inventory covers.
- [inspectEfficientProposal](exchange.md#inspectefficientproposal) — Exchange proposed song edits with a collaborator.
- [inspectEfficientProposalStatus](exchange.md#inspectefficientproposalstatus) — Track an edit proposal and tell a peer its current state.
- [inspectEfficientTransactionRequest](exchange.md#inspectefficienttransactionrequest) — Query the state of an earlier edit transaction.
- [inspectGenerationCancellationReply](generation.md#inspectgenerationcancellationreply) — Answer a generation job status query or cancellation request.
- [inspectGenerationCandidateBinding](generation.md#inspectgenerationcandidatebinding) — Check that a candidate arrangement belongs to the expected job.
- [inspectGenerationCapabilities](generation.md#inspectgenerationcapabilities) — Choose a generation service for a request.
- [inspectGenerationClientJob](generation.md#inspectgenerationclientjob) — Track a generation job from a client or service.
- [inspectGenerationDiagnostic](generation.md#inspectgenerationdiagnostic) — Show a generation failure or candidate issue to the user.
- [inspectGenerationJobHistory](generation.md#inspectgenerationjobhistory) — Trace a generation job's state changes.
- [inspectGenerationJobState](generation.md#inspectgenerationjobstate) — Show progress during a long generation job.
- [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) — Inspect project materials referenced by a generation exchange.
- [inspectGenerationStatusReply](generation.md#inspectgenerationstatusreply) — Answer a generation job status query or cancellation request.
- [inspectGenerationSubmission](generation.md#inspectgenerationsubmission) — Check what a submitted generation request refers to.
- [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) — Check what a submitted generation request refers to.
- [inspectImplementationProfile](evidence.md#inspectimplementationprofile) — Find out what another app declares it supports.
- [inspectImplementationProfileEvidence](evidence.md#inspectimplementationprofileevidence) — Check the structure and references of evidence supporting a capability claim.
- [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage) — Find the previous request and candidate behind a generation Context.
- [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) — Read a standalone Score by specifying version 6.0.0
- [inspectNativeCoreDraft](score.md#inspectnativecoredraft) — Open an early experimental Core document.
- [inspectNativeOstfpCandidate](archive.md#inspectnativeostfpcandidate) — Open a project written in a specific candidate or early draft version.
- [inspectNativeOstfpDraft](archive.md#inspectnativeostfpdraft) — Open a project written in a specific candidate or early draft version.
- [inspectOstfp](archive.md#inspectostfp) — Explore the score and resources inside a project.
- [inspectOstfpAudioCompSelection](archive.md#inspectostfpaudiocompselection) — Identify renders affected by choosing another vocal take.
- [inspectOstfpHostInventory](archive.md#inspectostfphostinventory) — List documents and assets a host must handle before loading.
- [inspectOstfpMigrationSource](archive.md#inspectostfpmigrationsource) — Assess an older project before migration.
- [inspectOstfpPrefix](archive.md#inspectostfpprefix) — Recognize the leading entries of an OSTFP archive during file detection.
- [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension) — Pass production host-extension data to a compatible adapter.
- [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope) — Identify dependent package documents before changing note velocities.
- [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) — Check whether the assets used for a reproducibility observation are available.
- [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) — Find the order of bars when a song repeats or jumps.
- [inspectSuppliedCoreResource](score.md#inspectsuppliedcoreresource) — Check that a received file matches a standalone score resource by ID
- [inspectSuppliedOstfpExternalAsset](archive.md#inspectsuppliedostfpexternalasset) — Check whether a separately obtained audio asset is the one a project requires.
- [interpretExpressionVelocity](audio.md#interpretexpressionvelocity) — Use expression to propose a MIDI note velocity.
- [InventoryMemberAvailability](exchange.md#inventorymemberavailability) — Decide which assets to acquire for a transfer.
- [LiteCollapseError](migrate.md#litecollapseerror) — Explain which parts of a score cannot be sent as Lite.
- [LiteCollapseIssue](migrate.md#litecollapseissue) — Explain which parts of a score cannot be sent as Lite.
- [LiteCollapseReason](migrate.md#litecollapsereason) — Explain which parts of a score cannot be sent as Lite.
- [LiteConversionLocations](migrate.md#liteconversionlocations) — Send a Lite song to another DAW as a Core file.
- [LiteOmittedSongField](migrate.md#liteomittedsongfield) — Allow selected song information to be omitted when exchanging Lite.
- [LiteWindowNote](migrate.md#litewindownote) — Show the notes in the visible bars of a Lite melody.
- [makeEfficientBlobChunk](exchange.md#makeefficientblobchunk) — Send only the required part of a large asset.
- [makeEfficientCommitResult](exchange.md#makeefficientcommitresult) — Return the outcome of an edit commit request.
- [makeEfficientProposal](exchange.md#makeefficientproposal) — Exchange proposed song edits with a collaborator.
- [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus) — Track an edit proposal and tell a peer its current state.
- [makeFullProjectInventory](exchange.md#makefullprojectinventory) — List the files required to hand over a project.
- [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory) — Share the contents of a musical snapshot for generation or collaboration.
- [matchesMigrationHistoryMember](migrate.md#matchesmigrationhistorymember) — Verify that a history file is the recorded original.
- [migrateCoreToNativeDraft](migrate.md#migratecoretonativedraft) — Migrate a standalone 5.4 score to a supported 6.0 draft format.
- [migrateCoreWithSuppliedResources](migrate.md#migratecorewithsuppliedresources) — Upgrade an older score together with locally supplied recordings
- [MigratedGenerationSelection](migrate.md#migratedgenerationselection) — Find the previous request and candidate behind a generation Context.
- [migrateDraftCoreToCandidate](migrate.md#migratedraftcoretocandidate) — Migrate a draft score or package to the subsequent candidate format.
- [migrateDraftOstfpToCandidate](migrate.md#migratedraftostfptocandidate) — Migrate a draft score or package to the subsequent candidate format.
- [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) — Create a draft-format package from a 5.4 project.
- [negotiateDraftTool](tools.md#negotiatedrafttool) — Show only the tools that can edit the current selection.
- [ObservationEvidenceOptions](evidence.md#observationevidenceoptions) — Recheck a package observation using specified evidence.
- [openProject](archive.md#openproject) — Open a score or project while retaining its original bytes.
- [OstfpAudioCropCheck](archive.md#ostfpaudiocropcheck) — Check the trim, gain and fades of a comped take.
- [OstfpAudioSelectionDiagnostic](archive.md#ostfpaudioselectiondiagnostic) — Check the trim, gain and fades of a comped take.
- [OstfpAudioVisitInspection](archive.md#ostfpaudiovisitinspection) — Determine which take and passage plays during repetitions or jumps.
- [OstfpAudioVisitSegment](archive.md#ostfpaudiovisitsegment) — Determine which take and passage plays during repetitions or jumps.
- [OstfpAudioVisitSlice](archive.md#ostfpaudiovisitslice) — Determine which take and passage plays during repetitions or jumps.
- [OstfpAutomationValue](archive.md#ostfpautomationvalue) — Show which parameter value applies at the playback cursor.
- [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents) — Schedule MIDI notes and events across finite Visit boundaries.
- [OstfpInspection](archive.md#ostfpinspection) — Explore the score and resources inside a project.
- [OstfpLimits](archive.md#ostfplimits) — Bound memory use when opening a large project.
- [OstfpLiveAudioInspection](archive.md#ostfpliveaudioinspection) — Select a take at playback using manual choices or activation order.
- [OstfpLiveAudioOptions](archive.md#ostfpliveaudiooptions) — Select a take at playback using manual choices or activation order.
- [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder) — Determine the starting MIDI state after jumping into a song.
- [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram) — Determine the starting MIDI state after jumping into a song.
- [OstfpMidiEntryState](archive.md#ostfpmidientrystate) — Determine the starting MIDI state after jumping into a song.
- [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning) — Determine the starting MIDI state after jumping into a song.
- [OstfpNativePhase](archive.md#ostfpnativephase) — Find the source offset when starting playback inside an audio region.
- [OstfpNativeStateInspection](archive.md#ostfpnativestateinspection) — Find the asset needed to restore a saved plug-in state.
- [OstfpPlaybackAtInspection](archive.md#ostfpplaybackatinspection) — Show candidate regions and mute state at a given tick.
- [OstfpPlaybackAtRegion](archive.md#ostfpplaybackatregion) — Show candidate regions and mute state at a given tick.
- [OstfpPlaybackInspection](archive.md#ostfpplaybackinspection) — List the audio asset selected for each region of a song.
- [OstfpPlaybackRegionInspection](archive.md#ostfpplaybackregioninspection) — List the audio asset selected for each region of a song.
- [OstfpPlaybackRouteAt](archive.md#ostfpplaybackrouteat) — Trace a channel's audio route to the master output.
- [OstfpPlaybackRoutingAt](archive.md#ostfpplaybackroutingat) — Trace a channel's audio route to the master output.
- [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection) — Inspect the graph and connections needed to run a device with Portable DSP.
- [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection) — Inspect the graph and connections needed to run a device with Portable DSP.
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — Recognize the leading entries of an OSTFP archive during file detection.
- [OstfpProductionDeviceSlot](archive.md#ostfpproductiondeviceslot) — Display the saved order and state of mixer inserts.
- [OstfpProductionRoute](archive.md#ostfpproductionroute) — Trace a channel's audio route to the master output.
- [OstfpProductionRoutingInspection](archive.md#ostfpproductionroutinginspection) — Trace a channel's audio route to the master output.
- [OstfpRenderAlternativeInspection](archive.md#ostfprenderalternativeinspection) — Locate fallback audio when a plug-in is unavailable.
- [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue) — Find why an asset referenced by a graph or sidecar cannot be used.
- [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection) — Find why an asset referenced by a graph or sidecar cannot be used.
- [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview) — Preview replacing an existing subtitle.
- [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview) — Preview adding or removing the score subtitle.
- [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview) — Preview a title change before committing the edit.
- [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact) — Preview a title change before committing the edit.
- [OstfpSidechainInspection](archive.md#ostfpsidechaininspection) — Check which signal paths remain active under solo or sidechaining.
- [OstfpSoloInspection](archive.md#ostfpsoloinspection) — Check which signal paths remain active under solo or sidechaining.
- [OstfpStoredRenderersInspection](archive.md#ostfpstoredrenderersinspection) — Locate fallback audio when a plug-in is unavailable.
- [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview) — Identify dependent package documents before changing note velocities.
- [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) — Identify dependent package documents before changing note velocities.
- [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection) — Determine whether each track sounds on a repeat.
- [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection) — Determine whether each track sounds on a repeat.
- [PackagedObservationEvidenceOptions](evidence.md#packagedobservationevidenceoptions) — Recheck a package observation using specified evidence.
- [PackageEvidenceRole](evidence.md#packageevidencerole) — Attach evidence to the project and identify what it describes.
- [packageScore](archive.md#packagescore) — Give someone a standalone score as a project.
- [parseDraftNoteSplits](tools.md#parsedraftnotesplits) — Receive a proposal to split a sustained note into several attacks.
- [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) — Check where a proposed scale would be placed in the selected bars.
- [parseDraftToolDescription](tools.md#parsedrafttooldescription) — Discover an OSTF tool by its public interface ID.
- [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) — Request an edit proposal from different tools through the same contract.
- [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) — See which notes a proposed velocity change would affect.
- [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) — Explain why two recordings cannot be compared
- [pcmWaveS16leDecoder](evidence.md#pcmwaves16ledecoder) — Identify the decoder used for a WAVE recording
- [pcmWaveS24leDecoder](evidence.md#pcmwaves24ledecoder) — Identify the decoder used for a WAVE recording
- [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) — Apply note velocity edits across several clips together.
- [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) — Check whether a 5.4 project meets migration requirements.
- [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue) — Prepare to rebind old generation requests or Context documents after migration.
- [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) — Preview adding a subtitle to a song that has none.
- [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit) — Preview replacing an existing subtitle.
- [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval) — Preview adding or removing the score subtitle.
- [previewCoreTitleEdit](score.md#previewcoretitleedit) — Preview a title change before committing the edit.
- [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) — Preview adding a subtitle to a song that has none.
- [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit) — Preview replacing an existing subtitle.
- [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval) — Preview adding or removing the score subtitle.
- [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit) — Preview a title change before committing the edit.
- [projectCandidateCoreToBaseline](migrate.md#projectcandidatecoretobaseline) — Send a supported 6.0 score to a DAW that reads 5.4.
- [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) — Open a supported production project in a 5.4 application.
- [projectCoreToLite](migrate.md#projectcoretolite) — Allow selected song information to be omitted when exchanging Lite.
- [projectDraftCoreToBaseline](migrate.md#projectdraftcoretobaseline) — Send a supported 6.0 score to a DAW that reads 5.4.
- [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) — Open a supported production project in a 5.4 application.
- [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline) — Let another participant verify a session projected for a 5.4 host.
- [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) — Send musical state from the current production to an AI system.
- [projectOstfpToLite](migrate.md#projectostfptolite) — Export a score-only project as a Lite chart for the band
- [projectOstfpToScore](migrate.md#projectostfptoscore) — Send only a project's score to another app.
- [ProjectSyncClient](tools.md#projectsyncclient) — Updated the back view of the tool, I want to destroy the delayed response.
- [ProjectSyncHost](tools.md#projectsynchost) — I want to inform you of the confirmed editing to multiple tools that open the same song.
- [ProjectSyncSnapshot](tools.md#projectsyncsnapshot) — I would like to read the harmony outside the display range and so on with the same modification.
- [readBaselineSessionHistory](sessions.md#readbaselinesessionhistory) — Record session changes and read them back after a restart.
- [readBlobRange](exchange.md#readblobrange) — Send only the required part of a large asset.
- [readCoreLyricWindow](score.md#readcorelyricwindow) — Display the selected track’s lyrics alongside its notes in a vocal editor.
- [readCoreMidiEventWindow](score.md#readcoremidieventwindow) — Show CC, aftertouch and bend points for a selected clip in a controller lane.
- [readCoreNoteWindow](score.md#readcorenotewindow) — Find saved notes sounding in a piano-roll selection.
- [readCorePhonemeWindow](score.md#readcorephonemewindow) — Show where a singer starts a consonant before the note.
- [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) — Show the notes selected on each pass through a repeated bar.
- [readDraftAdoption](generation.md#readdraftadoption) — Track adoption of a generated candidate from its starting state.
- [readDraftScaleContext](tools.md#readdraftscalecontext) — Send the chords and scales of selected bars to a tool.
- [readLiteNoteWindow](migrate.md#readlitenotewindow) — Show the notes in the visible bars of a Lite melody.
- [readOstfpDocumentBytes](archive.md#readostfpdocumentbytes) — Extract a specific score or sidecar exactly as stored.
- [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) — Recheck a reproducibility report against actual data.
- [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) — Measure the difference between recordings of different bit depths
- [recomputePackagedObservation](evidence.md#recomputepackagedobservation) — Recheck a package observation using specified evidence.
- [reconstructEfficientBlobRecipe](exchange.md#reconstructefficientblobrecipe) — Reconstruct an asset received in fragments.
- [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation) — Record whether local assets match in the current observation.
- [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension) — Remove one specified host extension from a project.
- [removeCoreSubtitle](score.md#removecoresubtitle) — Remove a saved subtitle.
- [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle) — Remove a saved subtitle.
- [renderPortableDspSerial](audio.md#renderportabledspserial) — Apply saved gain, delay, hard clipping or soft saturation to audio
- [replaceCandidateCoreTitle](score.md#replacecandidatecoretitle) — Change the song title stored in a score.
- [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) — Keep evidence linked to the current Manifest after renaming a project.
- [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension) — Apply reviewed host-extension settings to a project.
- [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle) — Change the song title stored in a score.
- [replaceCoreSubtitle](score.md#replacecoresubtitle) — Correct the wording of an existing subtitle.
- [replaceCoreTitle](score.md#replacecoretitle) — Change the song title stored in a score.
- [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence) — Keep evidence linked to the current Manifest after renaming a project.
- [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) — Change a draft score title or subtitle and keep dependent documents consistent.
- [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle) — Change the song title stored in a score.
- [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle) — Correct the wording of an existing subtitle.
- [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle) — Change the song title stored in a score.
- [resolveDraftCoreCompOutputNotes](tools.md#resolvedraftcorecompoutputnotes) — Trace a comp output note back to its source take.
- [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) — Edit velocities across a selection that changes take partway through.
- [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) — Edit velocities across a selection that changes take partway through.
- [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) — Split an edit selection by take or track owner.
- [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans) — Split an edit selection by take or track owner.
- [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope) — Determine which notes can be edited in a track, take or selection.
- [resolveDraftVelocityTargetRange](tools.md#resolvedraftvelocitytargetrange) — Determine which notes can be edited in a track, take or selection.
- [resolveEfficientFragment](exchange.md#resolveefficientfragment) — Locate the local data requested in a fragment request.
- [respondGenerationProviderJob](generation.md#respondgenerationproviderjob) — Answer a generation job status query or cancellation request.
- [restoreCandidateHistorySnapshot](migrate.md#restorecandidatehistorysnapshot) — Retrieve a project from an earlier edit.
- [restoreCandidateMigrationSource](migrate.md#restorecandidatemigrationsource) — Recover the original 5.4 project from a migration result.
- [restoreDraftHistorySnapshot](migrate.md#restoredrafthistorysnapshot) — Retrieve a project from an earlier edit.
- [restoreDraftMigrationSource](migrate.md#restoredraftmigrationsource) — Recover the original 5.4 project from a migration result.
- [restoreEfficientBlobChunk](exchange.md#restoreefficientblobchunk) — Use a transferred chunk's payload as bytes.
- [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) — Resume a generation service after it stops.
- [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) — Read an expression lane at a score position.
- [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint) — Resume an interrupted edit transaction.
- [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint) — Resume a generation service after it stops.
- [SDK_VERSION](bytes.md#sdk_version) — Check which SDK distribution is installed.
- [SdkError](bytes.md#sdkerror) — Handle read errors according to their cause.
- [selectOffer](evidence.md#selectoffer) — Choose an implementation that meets the required operation and conditions.
- [SerialDspInvocation](audio.md#serialdspinvocation) — Choose PCM format and resource limits before running a serial DSP chain.
- [setCandidateCoreSubtitle](score.md#setcandidatecoresubtitle) — Set a subtitle in a standalone 6.0 score or supported package.
- [setCandidateScoreSubtitle](archive.md#setcandidatescoresubtitle) — Set a subtitle in a standalone 6.0 score or supported package.
- [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) — Change a draft score title or subtitle and keep dependent documents consistent.
- [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) — Resume an interrupted edit transaction.
- [stageDraftNoteSplits](tools.md#stagedraftnotesplits) — Assign IDs to a note split and check conflicts before committing.
- [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions) — Check for clashes with existing scales or edits before inserting a scale.
- [ToolCapabilities](tools.md#toolcapabilities) — Show only the tools that can edit the current selection.
- [ToolOperation](tools.md#tooloperation) — Show only the tools that can edit the current selection.
- [ToolProposalRequest](tools.md#toolproposalrequest) — Request an edit proposal from different tools through the same contract.
- [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension) — Apply reviewed host-extension settings to a project.
- [UnboundOstfpResource](archive.md#unboundostfpresource) — Locate the package asset referenced by a document resource ID.
- [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext) — Check that a saved generation Context still matches the song.
- [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) — Reproduce and verify a render projection to 5.4.
- [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) — Check a saved Audio Model and its render references before replaying nondestructive edits.
- [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) — Catch broken take group or comp references before playback.
- [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) — Check takes and the saved comp before switching takes.
- [validateCoreInterchange](score.md#validatecoreinterchange) — Inspect external source material and its targets in a score.
- [validateCoreResourceStructure](score.md#validatecoreresourcestructure) — Show where resource declarations in a standalone score are invalid.
- [validateCoreSongReferences](score.md#validatecoresongreferences) — Check the melody track or lyrics document referenced by a song.
- [validateCoreSpecialTrackReferences](score.md#validatecorespecialtrackreferences) — Check a specialized track's references before opening it.
- [validateCoreTakeGroups](score.md#validatecoretakegroups) — Check takes and the saved comp before switching takes.
- [validateCoreVocalReferences](score.md#validatecorevocalreferences) — Check lyrics, voices and notes before handing data to a singing application.
- [validateDraftAudioModel](archive.md#validatedraftaudiomodel) — Check a saved Audio Model and its render references before replaying nondestructive edits.
- [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations) — Check that renders migrated from 5.4 still point to the correct assets.
- [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits) — Check render records reissued after editing score metadata.
- [validateGenerationCandidate](generation.md#validategenerationcandidate) — Share an AI arrangement as a candidate for comparison or adoption.
- [validateNativeOstfpHistory](score.md#validatenativeostfphistory) — Inspect the edit history stored in a package.
- [validateOstfp](archive.md#validateostfp) — Explain which step failed when opening a project.
- [validateOstfpAudioModel](archive.md#validateostfpaudiomodel) — Check a saved Audio Model and its render references before replaying nondestructive edits.
- [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups) — Catch broken take group or comp references before playback.
- [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure) — Find invalid resource declarations in an embedded score.
- [validateOstfpManifestAssetStructure](archive.md#validateostfpmanifestassetstructure) — Catch errors in asset lists and resource bindings before loading them.
- [validateOstfpManifestStructure](archive.md#validateostfpmanifeststructure) — Validate the Manifest document on its own.
- [validateOstfpResourceStructure](archive.md#validateostfpresourcestructure) — Check resource entries across score and DSP documents.
- [validateReproducibilityGraph](evidence.md#validatereproducibilitygraph) — Check the structure and references of evidence supporting a capability claim.
- [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection) — Reproduce and verify a render projection to 5.4.
- [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection) — Let another participant verify a session projected for a 5.4 host.
- [verifyBaselineSessionStateHistory](sessions.md#verifybaselinesessionstatehistory) — Verify session state from start and stop records.
- [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration) — Verify the provenance of a render migrated to a candidate format.
- [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration) — Check that renders migrated from 5.4 still point to the correct assets.
- [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit) — Check render records reissued after editing score metadata.
- [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement) — Review the impact of a proposed render replacement.
- [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement) — Preview replacing a stale DSP fallback render.
- [verifyDraftEvidence](evidence.md#verifydraftevidence) — Verify that external evidence describes the intended material.
- [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) — Check whether an arrangement candidate changed only the permitted passage.
- [verifyDraftGenerationOutcome](generation.md#verifydraftgenerationoutcome) — Record which candidate a generation request returned.
- [verifyDraftGenerationPackageScope](generation.md#verifydraftgenerationpackagescope) — Check whether an arrangement candidate changed only the permitted passage.
- [verifyDraftGenerationRequest](generation.md#verifydraftgenerationrequest) — Request generation for a song and verify the source on receipt.
- [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope) — Review the impact of a proposed render replacement.
- [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle) — Verify session state from start and stop records.
- [verifyDraftSessionSnapshot](sessions.md#verifydraftsessionsnapshot) — Check that a session snapshot refers to this project before playing.
- [verifyEfficientFragmentValues](exchange.md#verifyefficientfragmentvalues) — Check a fragment response before using its contents.
- [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember) — Compare a separately received request with the one stored in a package.
- [verifyImplementationObservationBindings](evidence.md#verifyimplementationobservationbindings) — Check whether the assets used for a reproducibility observation are available.
- [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit) — Inspect the PCM audit delivered with a project.
- [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins) — Inspect the PCM audit delivered with a project.
- [verifyPcmAuditRecord](evidence.md#verifypcmauditrecord) — Verify the target and conditions of an audio comparison audit.
- [verifyPcmAuditScope](evidence.md#verifypcmauditscope) — Verify the target and conditions of an audio comparison audit.
- [writeCandidateAudioCompSelection](archive.md#writecandidateaudiocompselection) — Change which audio comp will be selected when the project reopens.
- [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) — Adjust the velocities of output notes from an accepted comp.
- [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) — Split an authored note in a standalone score.
- [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) — Adjust the accents of selected notes in a standalone score.
- [writeDraftCoreScaleAdditions](tools.md#writedraftcorescaleadditions) — Save an agreed scale so another application can read it without the tool.
- [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) — Apply note velocity edits across several clips together.
- [writeOstfpAudioCompSelection](archive.md#writeostfpaudiocompselection) — Change which audio comp will be selected when the project reopens.
- [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) — Adjust the velocities of output notes from an accepted comp.
- [writeOstfpNoteSplits](archive.md#writeostfpnotesplits) — Save note splits in an OSTFP project that also contains assets.
- [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities) — Save note velocity edits inside an OSTFP project.
- [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions) — Save an agreed scale so another application can read it without the tool.
- [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch) — Apply note velocity edits across several clips together.
