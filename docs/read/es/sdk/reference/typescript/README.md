<a id="typescript-api"></a>
# API de TypeScript

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/typescript/README.md)



[Todos los lenguajes del SDK](../../../../../../sdk/reference/README.es.md)

Selecciona un nombre público para consultar su contrato y un ejemplo.

[Mapa de OSTF](../../../../../OVERVIEW.es.md) · [Buscar por área](#by-area)

<a id="原本の一部を読む--read-a-byte-range"></a>
## Leer un rango de byte

~~~typescript
import { ByteSequence, type ArtifactIdentity } from "ostf-sdk-development";
const source = new Uint8Array([60, 64, 67]);
const snapshot = ByteSequence.capture(source, 3);
const identity: Readonly<ArtifactIdentity> = await snapshot.identify();
console.log(identity.byteLength, [...snapshot.copyRange(1, 2, 2)]); // 3 [64, 67]
~~~

`capture` El límite es el original.`copyRange` El límite superior se aplicará a la copia.[ByteSequence](bytes.md#bytesequence) · [Abre los archivos.](archive.md#openproject)

<a id="目的から探す--by-task"></a>
## Buscar por tarea

| Tarea | Primera API que conviene usar |
|---|---|
| Mostrar en un editor vocal dónde empieza una consonante antes de la nota. | [readCorePhonemeWindow](score.md#readcorephonemewindow) |
| Mostrar la letra de la pista seleccionada junto a sus notas en un editor vocal. | [readCoreLyricWindow](score.md#readcorelyricwindow) |
| Buscar las notas guardadas que suenan en una selección del piano roll. | [readCoreNoteWindow](score.md#readcorenotewindow) |
| Mostrar las notas elegidas en cada pasada por un compás repetido. | [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) |
| Mostrar las notas de los compases visibles de una melodía Lite. | [readLiteNoteWindow](migrate.md#readlitenotewindow) |
| Dividir una nota escrita en una partitura independiente. | [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) |
| Ajustar los acentos de las notas seleccionadas en una partitura independiente. | [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) |
| Aplicar ganancia, retardo, recorte duro o saturación suave guardados al audio | [renderPortableDspSerial](audio.md#renderportabledspserial) |
| Leer un carril de expresión en una posición de la partitura. | [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) |
| Usar un cifrado de acordes o melodía Lite en una aplicación que lee Core. | [expandLite](migrate.md#expandlite) |
| Consulta el orden de los compases en una canción con repeticiones o saltos. | [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) |
| Abrir una partitura o proyecto conservando sus bytes originales. | [openProject](archive.md#openproject) |
| Envía a una IA el estado musical de la producción actual. | [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) |
| Comprueba que un arreglo candidato afecte solo al pasaje permitido. | [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) |

<a id="分野別の全項目--all-entries-by-topic"></a>
### Todas las entradas por tema

- [Descubrir herramientas y proponer ediciones](tools.md) (47)
- [Intercambiar cambios y guardar transacciones](exchange.md) (37)
- [Inspeccionar y reanudar sesiones](sessions.md) (15)
- [Seguir las entradas, propuestas y adopciones de una generación](generation.md) (52)
- [Interpretar la expresión y procesar audio](audio.md) (6)
- [Comprobar capacidades y reproducibilidad](evidence.md) (28)
- [Leer Lite y convertir formatos](migrate.md) (61)
- [Abrir proyectos y resolver recursos](archive.md) (102)
- [Consultar partituras, notas, tiempos e historial](score.md) (42)
- [Conservar los bytes originales y consultar diagnósticos](bytes.md) (7)

<a id="by-area"></a>
## Por área

Se puede encontrar en los documentos y contratos de interconexión tratados por API. Se publican varios temas relacionados con la transformación.

### Lite

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#lite)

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

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#core)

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

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#project)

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

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#production)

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
### Expresión y DSP

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#sound)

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
### Sesión distribuida

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#session)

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
### Eficiente intercambio

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#exchange)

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

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#generation)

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
### herramientas OSTF

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#tools)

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
### Perfiles y evidencias

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#assurance)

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
### Utilidades del SDK

[Ver el área en el mapa](../../../../../OVERVIEW.es.md#sdk)

- [ArtifactIdentity](bytes.md#artifactidentity)
- [ByteSequence](bytes.md#bytesequence)
- [Diagnostic](bytes.md#diagnostic)
- [DiagnosticCode](bytes.md#diagnosticcode)
- [identifyBytes](bytes.md#identifybytes)
- [SDK_VERSION](bytes.md#sdk_version)
- [SdkError](bytes.md#sdkerror)


<a id="公開名一覧--az"></a>
## Nombres públicos de la A a la Z

- [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) — Guarda una nueva extensión del anfitrión en una sesión de producción existente.
- [addCoreSubtitle](score.md#addcoresubtitle) — Añade un subtítulo a una partitura que aún no lo tiene.
- [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) — Añade un subtítulo a una partitura que aún no lo tiene.
- [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) — Adopta un candidato generado que utiliza un render de respaldo de DSP.
- [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) — Incorpora al proyecto un candidato de generación ya revisado.
- [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) — Sustituye un render antiguo por un candidato verificado.
- [advanceEfficientProposalStatus](exchange.md#advanceefficientproposalstatus) — Registra el estado de una propuesta de edición y comunícalo a otro participante.
- [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) — Guarda un punto de control para recuperar el proyecto actual.
- [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) — Guarda un punto de control para recuperar el proyecto actual.
- [ArtifactIdentity](bytes.md#artifactidentity) — Identificar los bytes exactos recibidos de otra aplicación.
- [assembleEfficientBlob](exchange.md#assembleefficientblob) — Reconstruye un recurso recibido por fragmentos.
- [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) — Entrega el Context de generación 5.4 junto con el proyecto.
- [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) — Adjunta pruebas al proyecto e identifica el material al que se refieren.
- [attachDraftSessionSnapshot](sessions.md#attachdraftsessionsnapshot) — Prepara el mismo material inicial para todos los músicos.
- [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) — Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.
- [authorBaselineGenerationContext](generation.md#authorbaselinegenerationcontext) — Identifica la canción de entrada para un servicio de generación 5.4.
- [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) — Prepara una partitura común para participantes que usan 5.4.
- [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) — Muestra a terceros la procedencia de una proyección a 5.4.
- [authorDraftEvidence](evidence.md#authordraftevidence) — Adjunta pruebas al proyecto e identifica el material al que se refieren.
- [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) — Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.
- [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) — Registra qué candidato devolvió una solicitud de generación.
- [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) — Solicita generación para una canción y verifica su origen al recibirla.
- [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot) — Prepara el mismo material inicial para todos los músicos.
- [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext) — Usa una canción migrada como entrada de una nueva solicitud de generación.
- [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) — Emite una solicitud de generación para el Context migrado.
- [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) — Conserva el historial de reproducibilidad al cambiar la versión de un archivo.
- [BaselineAudioRenderReplayOptions](migrate.md#baselineaudiorenderreplayoptions) — Reproduce y comprueba la proyección de un render a 5.4.
- [BaselinePreparedSessionProjection](migrate.md#baselinepreparedsessionprojection) — Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.
- [BaselineSessionEventEvidence](sessions.md#baselinesessioneventevidence) — Decide si se puede aceptar un cambio de estado de un participante.
- [BaselineSessionParticipant](sessions.md#baselinesessionparticipant) — Prepara una partitura común para participantes que usan 5.4.
- [ByteSequence](bytes.md#bytesequence) — Conservar los bytes originales al analizar o editar un documento.
- [checkEfficientProposalResources](exchange.md#checkefficientproposalresources) — Comprueba que están disponibles los recursos necesarios para aceptar un cambio.
- [checkImplementationOffer](evidence.md#checkimplementationoffer) — Elige una implementación que admita la operación y cumpla las condiciones.
- [collapseToLite](migrate.md#collapsetolite) — Comparte una partitura normal como archivo Lite más pequeño.
- [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) — Registra los cambios de sesión para recuperarlos al reiniciar.
- [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate) — Registra el candidato en el trabajo antes de devolverlo desde el servicio.
- [commitGenerationProviderJobState](generation.md#commitgenerationproviderjobstate) — Confirma avances o el estado terminal en un servicio de generación.
- [commitGenerationProviderSubmit](generation.md#commitgenerationprovidersubmit) — Registra una solicitud aceptada por el servicio de generación.
- [compareCandidateFrameDurationLimit](generation.md#comparecandidateframedurationlimit) — Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.
- [compareCandidateSourceDurationLimit](generation.md#comparecandidatesourcedurationlimit) — Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.
- [compareDraftVisitDurationLimit](generation.md#comparedraftvisitdurationlimit) — Comprueba si un pasaje cabe en el límite de duración de una solicitud de generación.
- [convertCoreToLite](migrate.md#convertcoretolite) — Comparte una partitura normal como archivo Lite más pequeño.
- [convertLiteToCore](migrate.md#convertlitetocore) — Envía una canción Lite a otro DAW como archivo Core.
- [convertOstfpToLite](migrate.md#convertostfptolite) — Comprueba si una partitura empaquetada se puede intercambiar como Lite.
- [CoreInspection](score.md#coreinspection) — Muestra la información básica de una partitura conservando sus bytes originales.
- [CoreLyricWindow](score.md#corelyricwindow) — Enviar un pasaje vocal con su letra a otro editor.
- [CoreSubtitleEditPreview](score.md#coresubtitleeditpreview) — Revisa la sustitución de un subtítulo existente.
- [CoreSubtitlePresenceEditPreview](score.md#coresubtitlepresenceeditpreview) — Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.
- [CoreTakeGroupDiagnostic](score.md#coretakegroupdiagnostic) — Comprueba las tomas y el montaje guardado antes de cambiar de toma.
- [CoreTitleEditPreview](score.md#coretitleeditpreview) — Revisa un cambio de título antes de confirmarlo.
- [CoreVisitNote](score.md#corevisitnote) — Distinguir las apariciones de una misma nota escrita.
- [CoreWindowAlignment](score.md#corewindowalignment) — Mostrar dónde se sostiene una sílaba durante varias notas.
- [CoreWindowMidiEvent](score.md#corewindowmidievent) — Examinar mensajes simultáneos por tipo, canal escrito y nota de destino.
- [CoreWindowNote](score.md#corewindownote) — Buscar las notas guardadas que suenan en una selección del piano roll.
- [CoreWindowPhoneme](score.md#corewindowphoneme) — Pasar un fonema escrito a otro editor con su tiempo original.
- [correlateGenerationCandidate](generation.md#correlategenerationcandidate) — Comprueba que un arreglo candidato procede del trabajo esperado.
- [correlateGenerationOffer](generation.md#correlategenerationoffer) — Coteja las condiciones ofrecidas por un servicio con una solicitud.
- [describeCapabilities](evidence.md#describecapabilities) — Descubre las capacidades del SDK al iniciar la aplicación.
- [Diagnostic](bytes.md#diagnostic) — Trata los errores de lectura según su causa.
- [DiagnosticCode](bytes.md#diagnosticcode) — Trata los errores de lectura según su causa.
- [DraftAudioModelDeferredRender](archive.md#draftaudiomodeldeferredrender) — Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.
- [DraftAudioModelDiagnostic](archive.md#draftaudiomodeldiagnostic) — Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.
- [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic) — Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.
- [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic) — Rastrea el origen de un render de audio a través de varias migraciones.
- [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop) — Rastrea el origen de un render de audio a través de varias migraciones.
- [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits) — Rastrea el origen de un render de audio a través de varias migraciones.
- [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) — Averigua por qué no se puede reemitir el informe del candidato de sustitución.
- [DraftClipVelocityEdit](tools.md#draftclipvelocityedit) — Aplica cambios de velocidad MIDI en varios clips a la vez.
- [DraftEvidenceInput](evidence.md#draftevidenceinput) — Adjunta pruebas al proyecto e identifica el material al que se refieren.
- [DraftGenerationArtifacts](generation.md#draftgenerationartifacts) — Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.
- [DraftGenerationInput](generation.md#draftgenerationinput) — Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.
- [DraftNoteSplit](tools.md#draftnotesplit) — Recibe una propuesta para dividir una nota sostenida en varios ataques.
- [DraftOstfpBaselineProjectionOptions](migrate.md#draftostfpbaselineprojectionoptions) — Abre un proyecto de producción compatible en una aplicación 5.4.
- [DraftOstfpScaleHost](tools.md#draftostfpscalehost) — Integra las ediciones de escala de la selección con la confirmación y el deshacer del anfitrión.
- [DraftOwnedVelocityChange](tools.md#draftownedvelocitychange) — Comprueba qué notas cambiaría una propuesta de velocidad MIDI.
- [DraftScaleAddition](tools.md#draftscaleaddition) — Comprueba dónde se colocaría una escala propuesta en los compases seleccionados.
- [DraftScalePlacement](tools.md#draftscaleplacement) — Comprueba dónde se colocaría una escala propuesta en los compases seleccionados.
- [DraftScoreMetadataEditOptions](archive.md#draftscoremetadataeditoptions) — Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes.
- [DraftSessionInput](sessions.md#draftsessioninput) — Prepara el mismo material inicial para todos los músicos.
- [DraftSplitNote](tools.md#draftsplitnote) — Recibe una propuesta para dividir una nota sostenida en varios ataques.
- [DraftTimeCoordinate](score.md#drafttimecoordinate) — Expresa una posición de una partitura o proyecto de borrador en otra base temporal.
- [DraftToolTake](tools.md#drafttooltake) — Edita velocidades MIDI en una selección que cambia de toma.
- [DraftVelocityChange](tools.md#draftvelocitychange) — Comprueba qué notas cambiaría una propuesta de velocidad MIDI.
- [DraftVelocityCompRegion](tools.md#draftvelocitycompregion) — Edita velocidades MIDI en una selección que cambia de toma.
- [DraftVelocityHost](tools.md#draftvelocityhost) — Gestiona desde el anfitrión las vistas previas, confirmaciones y deshacer de cambios de velocidad MIDI.
- [DraftVelocityOwnerNotes](tools.md#draftvelocityownernotes) — Separa una selección por la toma o pista propietaria.
- [DraftVelocityOwnerSpan](tools.md#draftvelocityownerspan) — Separa una selección por la toma o pista propietaria.
- [DraftVelocityScopeNote](tools.md#draftvelocityscopenote) — Determina qué notas se pueden editar en una pista, toma o selección.
- [DraftVelocityWriteTarget](tools.md#draftvelocitywritetarget) — Aplica cambios de velocidad MIDI en varios clips a la vez.
- [draftVst3ToolDiscoveryId](tools.md#draftvst3tooldiscoveryid) — Descubre una herramienta OSTF mediante su identificador público de interfaz.
- [EfficientCheckpointRecord](exchange.md#efficientcheckpointrecord) — Reanuda una transacción de edición interrumpida.
- [EfficientCheckpointStorage](exchange.md#efficientcheckpointstorage) — Reanuda una transacción de edición interrumpida.
- [EfficientCheckpointWrite](exchange.md#efficientcheckpointwrite) — Reanuda una transacción de edición interrumpida.
- [EfficientCommitHost](exchange.md#efficientcommithost) — Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión.
- [EfficientCommitReceipt](exchange.md#efficientcommitreceipt) — Devuelve el resultado de una solicitud de confirmación de edición.
- [EfficientInventoryRequest](exchange.md#efficientinventoryrequest) — Lee la solicitud de inventario de un colaborador.
- [EfficientTransactionSnapshot](exchange.md#efficienttransactionsnapshot) — Consulta el estado de una transacción de edición anterior.
- [EfficientTransactionStore](exchange.md#efficienttransactionstore) — Gestiona el progreso y la confirmación de varias solicitudes de edición en el anfitrión.
- [encodeDraftScaleContext](tools.md#encodedraftscalecontext) — Envía a una herramienta los acordes y escalas de los compases seleccionados.
- [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) — Solicita propuestas de edición a herramientas distintas con el mismo contrato.
- [EqualityObserver](evidence.md#equalityobserver) — Contrasta un informe de reproducibilidad con datos reales.
- [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) — Expresa una posición de una partitura o proyecto de borrador en otra base temporal.
- [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap) — Expresa una posición de una partitura o proyecto de borrador en otra base temporal.
- [expandLite](migrate.md#expandlite) — Usar un cifrado de acordes o melodía Lite en una aplicación que lee Core.
- [expandLiteBytes](migrate.md#expandlitebytes) — Usar un cifrado de acordes o melodía Lite en una aplicación que lee Core.
- [ExpressionVelocityReview](audio.md#expressionvelocityreview) — Usar la expresión para proponer una velocidad MIDI.
- [extractDraftOstfpBaselineBlockedCompanions](migrate.md#extractdraftostfpbaselineblockedcompanions) — Conserva los documentos auxiliares que no admite la proyección a 5.4.
- [extractOstfpInterchangeOriginal](archive.md#extractostfpinterchangeoriginal) — Recupera el archivo externo original conservado al importar.
- [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) — Identifica qué pruebas hay que reemitir después de migrar.
- [extractOstfpMigrationReviewCompanions](migrate.md#extractostfpmigrationreviewcompanions) — Conserva los documentos auxiliares que requieren revisión humana tras la migración.
- [GenerationCandidateDiagnostic](generation.md#generationcandidatediagnostic) — Muestra al usuario un fallo de generación o un problema del candidato.
- [GenerationProjectArtifactInspection](generation.md#generationprojectartifactinspection) — Examina los materiales de proyecto referenciados en un intercambio de generación.
- [GenerationProviderJob](generation.md#generationproviderjob) — Sigue un trabajo de generación desde un cliente o servicio.
- [GenerationSubmissionLedger](generation.md#generationsubmissionledger) — Gestiona una solicitud de generación reenviada.
- [identifyBytes](bytes.md#identifybytes) — Identificar los bytes exactos recibidos de otra aplicación.
- [ImplementationOfferRequest](evidence.md#implementationofferrequest) — Elige una implementación que admita la operación y cumpla las condiciones.
- [ImplementationOfferRequirement](evidence.md#implementationofferrequirement) — Elige una implementación que admita la operación y cumpla las condiciones.
- [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) — Registra los cambios de sesión para recuperarlos al reiniciar.
- [initializeDraftAdoption](generation.md#initializedraftadoption) — Sigue la adopción de un candidato generado desde el estado inicial.
- [inspectBaselineSessionStateEvent](sessions.md#inspectbaselinesessionstateevent) — Decide si se puede aceptar un cambio de estado de un participante.
- [inspectBoundInventory](exchange.md#inspectboundinventory) — Coteja el inventario recibido con los archivos locales.
- [inspectCandidateAudioCompSelection](archive.md#inspectcandidateaudiocompselection) — Identifica qué renders dependen de la toma vocal seleccionada.
- [inspectCandidateGenerationInput](generation.md#inspectcandidategenerationinput) — Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.
- [inspectCore](score.md#inspectcore) — Muestra la información básica de una partitura conservando sus bytes originales.
- [inspectCoreMigrationSource](score.md#inspectcoremigrationsource) — Detecta impedimentos antes de migrar una partitura anterior.
- [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) — Rastrea el origen de un render de audio a través de varias migraciones.
- [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies) — Comprueba de qué recursos y documentos depende un render candidato.
- [inspectDraftCoreCompNoteLinks](tools.md#inspectdraftcorecompnotelinks) — Rastrea una nota del montaje hasta la toma original.
- [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) — Examina un paquete 5.4 guardado en el historial del proyecto.
- [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) — Abre desde el historial un proyecto de borrador justo antes de una edición.
- [inspectDraftOstfpBaselineCompanions](migrate.md#inspectdraftostfpbaselinecompanions) — Comprueba qué documentos auxiliares se pueden proyectar a 5.4.
- [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext) — Comprueba los documentos de entrada y la canción antes de enviar un trabajo de generación.
- [inspectEditionOstfp](archive.md#inspecteditionostfp) — Abre un proyecto del formato publicado 6.0 con sus documentos asociados.
- [inspectEfficientBlobChunk](exchange.md#inspectefficientblobchunk) — Examina los fragmentos transferidos de un recurso.
- [inspectEfficientBlobRequest](exchange.md#inspectefficientblobrequest) — Consulta el intervalo de bytes de un recurso grande que necesita otro participante.
- [inspectEfficientCommitRequest](exchange.md#inspectefficientcommitrequest) — Examina una solicitud de confirmación recibida por el anfitrión.
- [inspectEfficientCommitResult](exchange.md#inspectefficientcommitresult) — Devuelve el resultado de una solicitud de confirmación de edición.
- [inspectEfficientFragmentRequest](exchange.md#inspectefficientfragmentrequest) — Devuelve solo la parte de la partitura solicitada por otro participante.
- [inspectEfficientFragmentResponse](exchange.md#inspectefficientfragmentresponse) — Comprueba la respuesta de un fragmento antes de usarlo.
- [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest) — Lee la solicitud de inventario de un colaborador.
- [inspectEfficientInventoryResponse](exchange.md#inspectefficientinventoryresponse) — Consulta qué abarca un inventario de proyecto recibido.
- [inspectEfficientProposal](exchange.md#inspectefficientproposal) — Intercambia propuestas de edición de la canción con un colaborador.
- [inspectEfficientProposalStatus](exchange.md#inspectefficientproposalstatus) — Registra el estado de una propuesta de edición y comunícalo a otro participante.
- [inspectEfficientTransactionRequest](exchange.md#inspectefficienttransactionrequest) — Consulta el estado de una transacción de edición anterior.
- [inspectGenerationCancellationReply](generation.md#inspectgenerationcancellationreply) — Responde a una consulta de estado o cancelación de un trabajo de generación.
- [inspectGenerationCandidateBinding](generation.md#inspectgenerationcandidatebinding) — Comprueba que un arreglo candidato procede del trabajo esperado.
- [inspectGenerationCapabilities](generation.md#inspectgenerationcapabilities) — Elige un servicio al que enviar la solicitud de generación.
- [inspectGenerationClientJob](generation.md#inspectgenerationclientjob) — Sigue un trabajo de generación desde un cliente o servicio.
- [inspectGenerationDiagnostic](generation.md#inspectgenerationdiagnostic) — Muestra al usuario un fallo de generación o un problema del candidato.
- [inspectGenerationJobHistory](generation.md#inspectgenerationjobhistory) — Rastrea los cambios de estado de un trabajo de generación.
- [inspectGenerationJobState](generation.md#inspectgenerationjobstate) — Muestra el progreso de un trabajo de generación prolongado.
- [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) — Examina los materiales de proyecto referenciados en un intercambio de generación.
- [inspectGenerationStatusReply](generation.md#inspectgenerationstatusreply) — Responde a una consulta de estado o cancelación de un trabajo de generación.
- [inspectGenerationSubmission](generation.md#inspectgenerationsubmission) — Comprueba qué materiales referencia una solicitud de generación enviada.
- [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) — Comprueba qué materiales referencia una solicitud de generación enviada.
- [inspectImplementationProfile](evidence.md#inspectimplementationprofile) — Averigua qué funciones declara admitir otra aplicación.
- [inspectImplementationProfileEvidence](evidence.md#inspectimplementationprofileevidence) — Comprueba la estructura y las referencias de las pruebas de una capacidad declarada.
- [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage) — Rastrea la solicitud y el candidato que dieron origen al Context de generación.
- [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) — Leer un Score independiente indicando la versión 6.0.0
- [inspectNativeCoreDraft](score.md#inspectnativecoredraft) — Abre un documento Core experimental anterior.
- [inspectNativeOstfpCandidate](archive.md#inspectnativeostfpcandidate) — Abre un proyecto de una versión candidata o de borrador concreta.
- [inspectNativeOstfpDraft](archive.md#inspectnativeostfpdraft) — Abre un proyecto de una versión candidata o de borrador concreta.
- [inspectOstfp](archive.md#inspectostfp) — Explora la partitura y los recursos de un proyecto.
- [inspectOstfpAudioCompSelection](archive.md#inspectostfpaudiocompselection) — Identifica qué renders dependen de la toma vocal seleccionada.
- [inspectOstfpHostInventory](archive.md#inspectostfphostinventory) — Enumera los documentos y recursos que debe manejar el anfitrión antes de cargar el proyecto.
- [inspectOstfpMigrationSource](archive.md#inspectostfpmigrationsource) — Evalúa un proyecto antiguo antes de migrarlo.
- [inspectOstfpPrefix](archive.md#inspectostfpprefix) — Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.
- [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension) — Entrega los datos de una extensión del anfitrión a un adaptador compatible.
- [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope) — Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.
- [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) — Comprueba que están disponibles los recursos usados en una observación de reproducibilidad.
- [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) — Consulta el orden de los compases en una canción con repeticiones o saltos.
- [inspectSuppliedCoreResource](score.md#inspectsuppliedcoreresource) — Comprobar por ID si el archivo recibido coincide con un recurso del archivo Core
- [inspectSuppliedOstfpExternalAsset](archive.md#inspectsuppliedostfpexternalasset) — Verifica si un recurso de audio obtenido por separado es el que pide el proyecto.
- [interpretExpressionVelocity](audio.md#interpretexpressionvelocity) — Usar la expresión para proponer una velocidad MIDI.
- [InventoryMemberAvailability](exchange.md#inventorymemberavailability) — Decide qué recursos adquirir para una transferencia.
- [LiteCollapseError](migrate.md#litecollapseerror) — Explica qué partes de una partitura no se pueden enviar como Lite.
- [LiteCollapseIssue](migrate.md#litecollapseissue) — Explica qué partes de una partitura no se pueden enviar como Lite.
- [LiteCollapseReason](migrate.md#litecollapsereason) — Explica qué partes de una partitura no se pueden enviar como Lite.
- [LiteConversionLocations](migrate.md#liteconversionlocations) — Envía una canción Lite a otro DAW como archivo Core.
- [LiteOmittedSongField](migrate.md#liteomittedsongfield) — Permite omitir ciertos datos de la canción al intercambiarla en Lite.
- [LiteWindowNote](migrate.md#litewindownote) — Mostrar las notas de los compases visibles de una melodía Lite.
- [makeEfficientBlobChunk](exchange.md#makeefficientblobchunk) — Envía solo la parte necesaria de un recurso grande.
- [makeEfficientCommitResult](exchange.md#makeefficientcommitresult) — Devuelve el resultado de una solicitud de confirmación de edición.
- [makeEfficientProposal](exchange.md#makeefficientproposal) — Intercambia propuestas de edición de la canción con un colaborador.
- [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus) — Registra el estado de una propuesta de edición y comunícalo a otro participante.
- [makeFullProjectInventory](exchange.md#makefullprojectinventory) — Enumera los archivos necesarios para entregar un proyecto.
- [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory) — Comparte la composición de una instantánea musical para generación o colaboración.
- [matchesMigrationHistoryMember](migrate.md#matchesmigrationhistorymember) — Verifica que un archivo del historial sea el original registrado.
- [migrateCoreToNativeDraft](migrate.md#migratecoretonativedraft) — Migra una partitura 5.4 suelta a un formato de borrador 6.0 compatible.
- [migrateCoreWithSuppliedResources](migrate.md#migratecorewithsuppliedresources) — Migrar un archivo antiguo con las grabaciones disponibles
- [MigratedGenerationSelection](migrate.md#migratedgenerationselection) — Rastrea la solicitud y el candidato que dieron origen al Context de generación.
- [migrateDraftCoreToCandidate](migrate.md#migratedraftcoretocandidate) — Migra una partitura o paquete de borrador al formato candidato posterior.
- [migrateDraftOstfpToCandidate](migrate.md#migratedraftostfptocandidate) — Migra una partitura o paquete de borrador al formato candidato posterior.
- [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) — Crea un paquete de borrador a partir de un proyecto 5.4.
- [negotiateDraftTool](tools.md#negotiatedrafttool) — Muestra solo las herramientas que pueden editar la selección actual.
- [ObservationEvidenceOptions](evidence.md#observationevidenceoptions) — Reproduce una observación del paquete con las pruebas indicadas.
- [openProject](archive.md#openproject) — Abrir una partitura o proyecto conservando sus bytes originales.
- [OstfpAudioCropCheck](archive.md#ostfpaudiocropcheck) — Verifica el recorte, la ganancia y los fundidos de una toma del montaje.
- [OstfpAudioSelectionDiagnostic](archive.md#ostfpaudioselectiondiagnostic) — Verifica el recorte, la ganancia y los fundidos de una toma del montaje.
- [OstfpAudioVisitInspection](archive.md#ostfpaudiovisitinspection) — Averigua qué toma y pasaje suenan durante repeticiones o saltos.
- [OstfpAudioVisitSegment](archive.md#ostfpaudiovisitsegment) — Averigua qué toma y pasaje suenan durante repeticiones o saltos.
- [OstfpAudioVisitSlice](archive.md#ostfpaudiovisitslice) — Averigua qué toma y pasaje suenan durante repeticiones o saltos.
- [OstfpAutomationValue](archive.md#ostfpautomationvalue) — Muestra qué valor de parámetro se aplica en la posición del cursor.
- [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents) — Programa notas y eventos MIDI que cruzan límites de Visits finitas.
- [OstfpInspection](archive.md#ostfpinspection) — Explora la partitura y los recursos de un proyecto.
- [OstfpLimits](archive.md#ostfplimits) — Limita el consumo de memoria al abrir un proyecto grande.
- [OstfpLiveAudioInspection](archive.md#ostfpliveaudioinspection) — Elige una toma durante la ejecución según la selección manual o el orden de activación.
- [OstfpLiveAudioOptions](archive.md#ostfpliveaudiooptions) — Elige una toma durante la ejecución según la selección manual o el orden de activación.
- [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder) — Determina el estado MIDI al saltar a un punto de la canción.
- [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram) — Determina el estado MIDI al saltar a un punto de la canción.
- [OstfpMidiEntryState](archive.md#ostfpmidientrystate) — Determina el estado MIDI al saltar a un punto de la canción.
- [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning) — Determina el estado MIDI al saltar a un punto de la canción.
- [OstfpNativePhase](archive.md#ostfpnativephase) — Localiza el punto de lectura al empezar a reproducir dentro de una región de audio.
- [OstfpNativeStateInspection](archive.md#ostfpnativestateinspection) — Busca el recurso necesario para restaurar el estado guardado de un complemento.
- [OstfpPlaybackAtInspection](archive.md#ostfpplaybackatinspection) — Muestra las regiones candidatas y el estado de silencio en un tick concreto.
- [OstfpPlaybackAtRegion](archive.md#ostfpplaybackatregion) — Muestra las regiones candidatas y el estado de silencio en un tick concreto.
- [OstfpPlaybackInspection](archive.md#ostfpplaybackinspection) — Enumera el recurso de audio seleccionado para cada región de la canción.
- [OstfpPlaybackRegionInspection](archive.md#ostfpplaybackregioninspection) — Enumera el recurso de audio seleccionado para cada región de la canción.
- [OstfpPlaybackRouteAt](archive.md#ostfpplaybackrouteat) — Sigue la ruta de audio de un canal hasta la salida principal.
- [OstfpPlaybackRoutingAt](archive.md#ostfpplaybackroutingat) — Sigue la ruta de audio de un canal hasta la salida principal.
- [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection) — Examina el grafo y las conexiones necesarios para ejecutar un dispositivo con Portable DSP.
- [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection) — Examina el grafo y las conexiones necesarios para ejecutar un dispositivo con Portable DSP.
- [OstfpPrefixInspection](archive.md#ostfpprefixinspection) — Reconoce las primeras entradas de OSTFP al detectar el tipo de archivo.
- [OstfpProductionDeviceSlot](archive.md#ostfpproductiondeviceslot) — Muestra el orden y el estado guardados de los efectos de la mesa de mezclas.
- [OstfpProductionRoute](archive.md#ostfpproductionroute) — Sigue la ruta de audio de un canal hasta la salida principal.
- [OstfpProductionRoutingInspection](archive.md#ostfpproductionroutinginspection) — Sigue la ruta de audio de un canal hasta la salida principal.
- [OstfpRenderAlternativeInspection](archive.md#ostfprenderalternativeinspection) — Busca audio de respaldo cuando un complemento no esté disponible.
- [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue) — Averigua por qué no se puede usar un recurso referenciado por un grafo o documento auxiliar.
- [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection) — Averigua por qué no se puede usar un recurso referenciado por un grafo o documento auxiliar.
- [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview) — Revisa la sustitución de un subtítulo existente.
- [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview) — Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.
- [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview) — Revisa un cambio de título antes de confirmarlo.
- [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact) — Revisa un cambio de título antes de confirmarlo.
- [OstfpSidechainInspection](archive.md#ostfpsidechaininspection) — Comprueba qué rutas de señal siguen activas con solo o cadena lateral.
- [OstfpSoloInspection](archive.md#ostfpsoloinspection) — Comprueba qué rutas de señal siguen activas con solo o cadena lateral.
- [OstfpStoredRenderersInspection](archive.md#ostfpstoredrenderersinspection) — Busca audio de respaldo cuando un complemento no esté disponible.
- [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview) — Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.
- [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) — Identifica los documentos dependientes antes de editar la velocidad MIDI en un paquete.
- [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection) — Determina si cada pista suena al repetirse un compás.
- [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection) — Determina si cada pista suena al repetirse un compás.
- [PackagedObservationEvidenceOptions](evidence.md#packagedobservationevidenceoptions) — Reproduce una observación del paquete con las pruebas indicadas.
- [PackageEvidenceRole](evidence.md#packageevidencerole) — Adjunta pruebas al proyecto e identifica el material al que se refieren.
- [packageScore](archive.md#packagescore) — Entrega una partitura suelta en formato de proyecto.
- [parseDraftNoteSplits](tools.md#parsedraftnotesplits) — Recibe una propuesta para dividir una nota sostenida en varios ataques.
- [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) — Comprueba dónde se colocaría una escala propuesta en los compases seleccionados.
- [parseDraftToolDescription](tools.md#parsedrafttooldescription) — Descubre una herramienta OSTF mediante su identificador público de interfaz.
- [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) — Solicita propuestas de edición a herramientas distintas con el mismo contrato.
- [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) — Comprueba qué notas cambiaría una propuesta de velocidad MIDI.
- [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) — Explicar por qué no se pueden comparar dos grabaciones
- [pcmWaveS16leDecoder](evidence.md#pcmwaves16ledecoder) — Identificar el decodificador usado para una grabación WAVE
- [pcmWaveS24leDecoder](evidence.md#pcmwaves24ledecoder) — Identificar el decodificador usado para una grabación WAVE
- [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) — Aplica cambios de velocidad MIDI en varios clips a la vez.
- [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) — Comprueba si un proyecto 5.4 cumple las condiciones de migración.
- [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue) — Prepara la revinculación de solicitudes o documentos Context anteriores tras la migración.
- [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) — Revisa la adición de un subtítulo a una canción que no lo tiene.
- [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit) — Revisa la sustitución de un subtítulo existente.
- [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval) — Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.
- [previewCoreTitleEdit](score.md#previewcoretitleedit) — Revisa un cambio de título antes de confirmarlo.
- [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) — Revisa la adición de un subtítulo a una canción que no lo tiene.
- [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit) — Revisa la sustitución de un subtítulo existente.
- [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval) — Revisa cómo quedaría la partitura al añadir o quitar el subtítulo.
- [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit) — Revisa un cambio de título antes de confirmarlo.
- [projectCandidateCoreToBaseline](migrate.md#projectcandidatecoretobaseline) — Envía una partitura 6.0 compatible a un DAW que lee 5.4.
- [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) — Abre un proyecto de producción compatible en una aplicación 5.4.
- [projectCoreToLite](migrate.md#projectcoretolite) — Permite omitir ciertos datos de la canción al intercambiarla en Lite.
- [projectDraftCoreToBaseline](migrate.md#projectdraftcoretobaseline) — Envía una partitura 6.0 compatible a un DAW que lee 5.4.
- [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) — Abre un proyecto de producción compatible en una aplicación 5.4.
- [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline) — Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.
- [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) — Envía a una IA el estado musical de la producción actual.
- [projectOstfpToLite](migrate.md#projectostfptolite) — Exportar un proyecto con solo el score a Lite para el grupo
- [projectOstfpToScore](migrate.md#projectostfptoscore) — Envía a otra aplicación solo la partitura del proyecto.
- [ProjectSyncClient](tools.md#projectsyncclient) — Para actualizar la vista de la parte trasera de la herramienta, desea eliminar las respuestas retrasadas.
- [ProjectSyncHost](tools.md#projectsynchost) — Quiero informarle de la edición confirmada a varias herramientas que abren la misma canción.
- [ProjectSyncSnapshot](tools.md#projectsyncsnapshot) — Se trata de una revisión de la armonía fuera del alcance de muestra.
- [readBaselineSessionHistory](sessions.md#readbaselinesessionhistory) — Registra los cambios de sesión para recuperarlos al reiniciar.
- [readBlobRange](exchange.md#readblobrange) — Envía solo la parte necesaria de un recurso grande.
- [readCoreLyricWindow](score.md#readcorelyricwindow) — Mostrar la letra de la pista seleccionada junto a sus notas en un editor vocal.
- [readCoreMidiEventWindow](score.md#readcoremidieventwindow) — Mostrar en una pista de control los puntos de CC, presión y bend del clip elegido.
- [readCoreNoteWindow](score.md#readcorenotewindow) — Buscar las notas guardadas que suenan en una selección del piano roll.
- [readCorePhonemeWindow](score.md#readcorephonemewindow) — Mostrar en un editor vocal dónde empieza una consonante antes de la nota.
- [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) — Mostrar las notas elegidas en cada pasada por un compás repetido.
- [readDraftAdoption](generation.md#readdraftadoption) — Sigue la adopción de un candidato generado desde el estado inicial.
- [readDraftScaleContext](tools.md#readdraftscalecontext) — Envía a una herramienta los acordes y escalas de los compases seleccionados.
- [readLiteNoteWindow](migrate.md#readlitenotewindow) — Mostrar las notas de los compases visibles de una melodía Lite.
- [readOstfpDocumentBytes](archive.md#readostfpdocumentbytes) — Extrae una partitura o documento auxiliar tal como se guardó.
- [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) — Contrasta un informe de reproducibilidad con datos reales.
- [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) — Medir la diferencia entre grabaciones de distinta profundidad de bits
- [recomputePackagedObservation](evidence.md#recomputepackagedobservation) — Reproduce una observación del paquete con las pruebas indicadas.
- [reconstructEfficientBlobRecipe](exchange.md#reconstructefficientblobrecipe) — Reconstruye un recurso recibido por fragmentos.
- [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation) — Registra si los recursos locales coinciden en la observación actual.
- [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension) — Elimina del proyecto una extensión concreta del anfitrión.
- [removeCoreSubtitle](score.md#removecoresubtitle) — Elimina un subtítulo guardado.
- [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle) — Elimina un subtítulo guardado.
- [renderPortableDspSerial](audio.md#renderportabledspserial) — Aplicar ganancia, retardo, recorte duro o saturación suave guardados al audio
- [replaceCandidateCoreTitle](score.md#replacecandidatecoretitle) — Cambia el título de la canción en la partitura.
- [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) — Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto.
- [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension) — Aplica al proyecto la configuración revisada de una extensión del anfitrión.
- [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle) — Cambia el título de la canción en la partitura.
- [replaceCoreSubtitle](score.md#replacecoresubtitle) — Corrige el texto de un subtítulo existente.
- [replaceCoreTitle](score.md#replacecoretitle) — Cambia el título de la canción en la partitura.
- [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence) — Mantén las pruebas vinculadas al Manifest actual después de renombrar un proyecto.
- [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) — Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes.
- [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle) — Cambia el título de la canción en la partitura.
- [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle) — Corrige el texto de un subtítulo existente.
- [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle) — Cambia el título de la canción en la partitura.
- [resolveDraftCoreCompOutputNotes](tools.md#resolvedraftcorecompoutputnotes) — Rastrea una nota del montaje hasta la toma original.
- [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) — Edita velocidades MIDI en una selección que cambia de toma.
- [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) — Edita velocidades MIDI en una selección que cambia de toma.
- [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) — Separa una selección por la toma o pista propietaria.
- [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans) — Separa una selección por la toma o pista propietaria.
- [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope) — Determina qué notas se pueden editar en una pista, toma o selección.
- [resolveDraftVelocityTargetRange](tools.md#resolvedraftvelocitytargetrange) — Determina qué notas se pueden editar en una pista, toma o selección.
- [resolveEfficientFragment](exchange.md#resolveefficientfragment) — Localiza los datos locales indicados en una solicitud de fragmento.
- [respondGenerationProviderJob](generation.md#respondgenerationproviderjob) — Responde a una consulta de estado o cancelación de un trabajo de generación.
- [restoreCandidateHistorySnapshot](migrate.md#restorecandidatehistorysnapshot) — Recupera el proyecto en un punto anterior de edición.
- [restoreCandidateMigrationSource](migrate.md#restorecandidatemigrationsource) — Recupera el proyecto 5.4 original a partir del resultado de la migración.
- [restoreDraftHistorySnapshot](migrate.md#restoredrafthistorysnapshot) — Recupera el proyecto en un punto anterior de edición.
- [restoreDraftMigrationSource](migrate.md#restoredraftmigrationsource) — Recupera el proyecto 5.4 original a partir del resultado de la migración.
- [restoreEfficientBlobChunk](exchange.md#restoreefficientblobchunk) — Accede a los bytes de un fragmento transferido.
- [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) — Reanuda un servicio de generación tras una interrupción.
- [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) — Leer un carril de expresión en una posición de la partitura.
- [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint) — Reanuda una transacción de edición interrumpida.
- [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint) — Reanuda un servicio de generación tras una interrupción.
- [SDK_VERSION](bytes.md#sdk_version) — Comprueba qué versión del SDK está instalada.
- [SdkError](bytes.md#sdkerror) — Trata los errores de lectura según su causa.
- [selectOffer](evidence.md#selectoffer) — Elige una implementación que admita la operación y cumpla las condiciones.
- [SerialDspInvocation](audio.md#serialdspinvocation) — Define el formato PCM y los límites antes de ejecutar una cadena DSP en serie.
- [setCandidateCoreSubtitle](score.md#setcandidatecoresubtitle) — Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible.
- [setCandidateScoreSubtitle](archive.md#setcandidatescoresubtitle) — Establece un subtítulo en una partitura 6.0 suelta o un paquete compatible.
- [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) — Cambia el título o subtítulo de una partitura de borrador y mantén coherentes los documentos dependientes.
- [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) — Reanuda una transacción de edición interrumpida.
- [stageDraftNoteSplits](tools.md#stagedraftnotesplits) — Asigna ID a las partes de una nota y comprueba conflictos antes de confirmar.
- [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions) — Comprueba si hay conflictos con escalas o ediciones antes de insertar una escala.
- [ToolCapabilities](tools.md#toolcapabilities) — Muestra solo las herramientas que pueden editar la selección actual.
- [ToolOperation](tools.md#tooloperation) — Muestra solo las herramientas que pueden editar la selección actual.
- [ToolProposalRequest](tools.md#toolproposalrequest) — Solicita propuestas de edición a herramientas distintas con el mismo contrato.
- [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension) — Aplica al proyecto la configuración revisada de una extensión del anfitrión.
- [UnboundOstfpResource](archive.md#unboundostfpresource) — Localiza el recurso del paquete al que apunta un ID en un documento.
- [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext) — Comprueba que el Context de generación guardado sigue correspondiendo a la canción.
- [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) — Reproduce y comprueba la proyección de un render a 5.4.
- [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) — Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.
- [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) — Detecta referencias rotas a grupos de tomas o montajes antes de reproducir.
- [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) — Comprueba las tomas y el montaje guardado antes de cambiar de toma.
- [validateCoreInterchange](score.md#validatecoreinterchange) — Examina el material externo original y sus destinos en la partitura.
- [validateCoreResourceStructure](score.md#validatecoreresourcestructure) — Muestra dónde fallan las declaraciones de recursos en una partitura suelta.
- [validateCoreSongReferences](score.md#validatecoresongreferences) — Comprueba la pista melódica o documento de letra referenciados por una canción.
- [validateCoreSpecialTrackReferences](score.md#validatecorespecialtrackreferences) — Revisa las referencias de una pista especializada antes de abrirla.
- [validateCoreTakeGroups](score.md#validatecoretakegroups) — Comprueba las tomas y el montaje guardado antes de cambiar de toma.
- [validateCoreVocalReferences](score.md#validatecorevocalreferences) — Comprueba letras, voces y notas antes de entregarlas a un programa de canto.
- [validateDraftAudioModel](archive.md#validatedraftaudiomodel) — Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.
- [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations) — Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.
- [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits) — Comprueba los registros de render reemitidos tras editar metadatos de la partitura.
- [validateGenerationCandidate](generation.md#validategenerationcandidate) — Comparte un arreglo generado por IA como candidato para compararlo o adoptarlo.
- [validateNativeOstfpHistory](score.md#validatenativeostfphistory) — Examina el historial de cambios guardado en un paquete.
- [validateOstfp](archive.md#validateostfp) — Explica en qué paso falló la apertura de un proyecto.
- [validateOstfpAudioModel](archive.md#validateostfpaudiomodel) — Comprueba el Audio Model guardado y sus referencias de renderizado antes de reproducir las ediciones no destructivas.
- [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups) — Detecta referencias rotas a grupos de tomas o montajes antes de reproducir.
- [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure) — Encuentra declaraciones de recursos inválidas en una partitura incluida.
- [validateOstfpManifestAssetStructure](archive.md#validateostfpmanifestassetstructure) — Detecta errores en listas de recursos y vínculos antes de cargarlos.
- [validateOstfpManifestStructure](archive.md#validateostfpmanifeststructure) — Valida el documento Manifest por separado.
- [validateOstfpResourceStructure](archive.md#validateostfpresourcestructure) — Examina las entradas de recursos de partituras y documentos DSP en conjunto.
- [validateReproducibilityGraph](evidence.md#validatereproducibilitygraph) — Comprueba la estructura y las referencias de las pruebas de una capacidad declarada.
- [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection) — Reproduce y comprueba la proyección de un render a 5.4.
- [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection) — Permite que otro participante verifique una sesión proyectada para un anfitrión 5.4.
- [verifyBaselineSessionStateHistory](sessions.md#verifybaselinesessionstatehistory) — Verifica el estado de una sesión con los registros de inicio y parada.
- [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration) — Verifica la procedencia de un render migrado a un formato candidato.
- [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration) — Comprueba que los renders migrados desde 5.4 siguen apuntando a los recursos correctos.
- [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit) — Comprueba los registros de render reemitidos tras editar metadatos de la partitura.
- [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement) — Revisa el impacto de sustituir un render antes de aceptar la propuesta.
- [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement) — Revisa la sustitución de un render de respaldo de DSP obsoleto.
- [verifyDraftEvidence](evidence.md#verifydraftevidence) — Verifica que las pruebas externas corresponden al material indicado.
- [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) — Comprueba que un arreglo candidato afecte solo al pasaje permitido.
- [verifyDraftGenerationOutcome](generation.md#verifydraftgenerationoutcome) — Registra qué candidato devolvió una solicitud de generación.
- [verifyDraftGenerationPackageScope](generation.md#verifydraftgenerationpackagescope) — Comprueba que un arreglo candidato afecte solo al pasaje permitido.
- [verifyDraftGenerationRequest](generation.md#verifydraftgenerationrequest) — Solicita generación para una canción y verifica su origen al recibirla.
- [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope) — Revisa el impacto de sustituir un render antes de aceptar la propuesta.
- [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle) — Verifica el estado de una sesión con los registros de inicio y parada.
- [verifyDraftSessionSnapshot](sessions.md#verifydraftsessionsnapshot) — Comprueba que la instantánea de sesión corresponde al proyecto antes de reproducirlo.
- [verifyEfficientFragmentValues](exchange.md#verifyefficientfragmentvalues) — Comprueba la respuesta de un fragmento antes de usarlo.
- [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember) — Compara una solicitud recibida por separado con la guardada en el paquete.
- [verifyImplementationObservationBindings](evidence.md#verifyimplementationobservationbindings) — Comprueba que están disponibles los recursos usados en una observación de reproducibilidad.
- [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit) — Examina la auditoría PCM recibida junto con un proyecto.
- [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins) — Examina la auditoría PCM recibida junto con un proyecto.
- [verifyPcmAuditRecord](evidence.md#verifypcmauditrecord) — Verifica el destino y las condiciones de una auditoría de comparación de audio.
- [verifyPcmAuditScope](evidence.md#verifypcmauditscope) — Verifica el destino y las condiciones de una auditoría de comparación de audio.
- [writeCandidateAudioCompSelection](archive.md#writecandidateaudiocompselection) — Cambia el montaje de audio que estará seleccionado al reabrir el proyecto.
- [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) — Ajusta las velocidades de las notas de salida de un montaje aceptado.
- [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) — Dividir una nota escrita en una partitura independiente.
- [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) — Ajustar los acentos de las notas seleccionadas en una partitura independiente.
- [writeDraftCoreScaleAdditions](tools.md#writedraftcorescaleadditions) — Guarda la escala acordada para que otra aplicación la lea sin la herramienta.
- [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) — Aplica cambios de velocidad MIDI en varios clips a la vez.
- [writeOstfpAudioCompSelection](archive.md#writeostfpaudiocompselection) — Cambia el montaje de audio que estará seleccionado al reabrir el proyecto.
- [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) — Ajusta las velocidades de las notas de salida de un montaje aceptado.
- [writeOstfpNoteSplits](archive.md#writeostfpnotesplits) — Guarda divisiones de notas en un proyecto OSTFP que contiene recursos.
- [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities) — Guarda cambios de velocidad MIDI en un proyecto OSTFP.
- [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions) — Guarda la escala acordada para que otra aplicación la lea sin la herramienta.
- [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch) — Aplica cambios de velocidad MIDI en varios clips a la vez.
