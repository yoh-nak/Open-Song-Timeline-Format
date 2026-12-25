# TypeScript · Read Lite and convert formats

[![English](../../../../../images/nav/lang-en.svg)](migrate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/migrate.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/migrate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/migrate.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/typescript/migrate.md)



Read Lite and convert formats

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [appendCandidateHistorySnapshot](#appendcandidatehistorysnapshot) | Keep a checkpoint to restore the current project. | Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well. |
| [authorBaselineProjectionProvenance](#authorbaselineprojectionprovenance) | Show a third party where a 5.4 projection came from. | Reproduce the projection and create an external report linking it to the source bytes. |
| [authorMigratedGenerationContext](#authormigratedgenerationcontext) | Use a migrated song as input to another generation request. | Create a new Context checked against the earlier snapshot. |
| [authorMigratedGenerationRequest](#authormigratedgenerationrequest) | Issue a generation request for the migrated Context. | Retain the new Request and its link to the earlier request separately. |
| [authorMigratedReproducibilitySubject](#authormigratedreproducibilitysubject) | Carry reproducibility records forward after changing a file version. | Keep the old observation in history and issue a new claim marked unverified. |
| [BaselineAudioRenderReplayOptions](#baselineaudiorenderreplayoptions) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [BaselinePreparedSessionProjection](#baselinepreparedsessionprojection) | Let another participant verify a session projected for a 5.4 host. | Reissue the state history in version 0.7. Supply the participant list separately to verify the projection. |
| [collapseToLite](#collapsetolite) | Share a regular score as a smaller Lite file. | Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes. |
| [ConversionResult](#conversionresult) | Show a Core-to-Lite conversion outcome in the application | Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals. |
| [convertCoreToLite](#convertcoretolite) | Share a regular score as a smaller Lite file. | Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes. |
| [convertCoreToLiteResult](#convertcoretoliteresult) | Show a Core-to-Lite conversion outcome in the application | Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals. |
| [convertLiteToCore](#convertlitetocore) | Send a Lite song to another DAW as a Core file. | Identify both source and result, and save the Core bytes. |
| [convertOstfpToLite](#convertostfptolite) | Check whether a packaged score can be exchanged as Lite. | Try conversion with explicit wrapper handling and retain the source project's identity. |
| [convertOstfpToLiteResult](#convertostfptoliteresult) | Inspect what an OSTFP-to-Lite conversion cannot retain | Get the conversion outcome and original archive identity. On refusal, distinguish findings in the Manifest from those in the Score. |
| [DraftAudioRenderMigrationDiagnostic](#draftaudiorendermigrationdiagnostic) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [DraftAudioRenderProvenanceDiagnostic](#draftaudiorenderprovenancediagnostic) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [DraftAudioRenderProvenanceHop](#draftaudiorenderprovenancehop) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [DraftAudioRenderProvenanceLimits](#draftaudiorenderprovenancelimits) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [DraftOstfpBaselineProjectionOptions](#draftostfpbaselineprojectionoptions) | Open a supported production project in a 5.4 application. | Create a 5.4 package with the active member references rebound. |
| [expandLite](#expandlite) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [expandLiteBytes](#expandlitebytes) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [extractDraftOstfpBaselineBlockedCompanions](#extractdraftostfpbaselineblockedcompanions) | Retain sidecar documents that a 5.4 projection cannot represent. | Extract those members along with the identity of the original ZIP. |
| [extractOstfpMigrationEvidence](#extractostfpmigrationevidence) | Find the evidence that needs reissuing after migration. | Check the source materials, references and assets to extract the evidence recorded in 5.4. |
| [extractOstfpMigrationReviewCompanions](#extractostfpmigrationreviewcompanions) | Keep sidecars that need human review after migration. | Extract the relevant 5.4 members as original bytes before rebinding references. |
| [inspectDraftAudioRenderProvenance](#inspectdraftaudiorenderprovenance) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [inspectDraftHistoryProject](#inspectdrafthistoryproject) | Inspect a 5.4 package saved in project history. | Read the historical ZIP with a separate size bound. |
| [inspectDraftHistorySnapshot](#inspectdrafthistorysnapshot) | Reopen a draft project from immediately before an edit. | Select and inspect the desired snapshot. |
| [inspectDraftOstfpBaselineCompanions](#inspectdraftostfpbaselinecompanions) | Check which sidecar documents can be projected to 5.4. | Identify documents that block projection and the reasons. |
| [inspectMigratedGenerationLineage](#inspectmigratedgenerationlineage) | Find the previous request and candidate behind a generation Context. | Link the selected past candidate to the evidence for the new Context. |
| [LiteCollapseError](#litecollapseerror) | Explain which parts of a score cannot be sent as Lite. | Read the unsupported elements and reasons, then decide whether to send the Core score instead. |
| [LiteCollapseIssue](#litecollapseissue) | Explain which parts of a score cannot be sent as Lite. | Read the unsupported elements and reasons, then decide whether to send the Core score instead. |
| [LiteCollapseReason](#litecollapsereason) | Explain which parts of a score cannot be sent as Lite. | Read the unsupported elements and reasons, then decide whether to send the Core score instead. |
| [LiteConversionLocations](#liteconversionlocations) | Send a Lite song to another DAW as a Core file. | Identify both source and result, and save the Core bytes. |
| [LiteOmittedSongField](#liteomittedsongfield) | Allow selected song information to be omitted when exchanging Lite. | Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip. |
| [LiteWindowNote](#litewindownote) | Show the notes in the visible bars of a Lite melody. | Get original start and end ticks at 960 PPQ, pitch and any authored velocity. |
| [matchesMigrationHistoryMember](#matchesmigrationhistorymember) | Verify that a history file is the recorded original. | Compare the declared identity with the actual bytes. |
| [migrateCoreToNativeDraft](#migratecoretonativedraft) | Migrate a standalone 5.4 score to a supported 6.0 draft format. | Identify and retain both migrated Core and original 5.4 materials. |
| [migrateCoreWithSuppliedResources](#migratecorewithsuppliedresources) | Upgrade an older score together with locally supplied recordings | Match every resource by ID and recover the converted score with its original relative URIs and the checked files. |
| [MigratedGenerationSelection](#migratedgenerationselection) | Find the previous request and candidate behind a generation Context. | Link the selected past candidate to the evidence for the new Context. |
| [migrateDraftCoreToCandidate](#migratedraftcoretocandidate) | Migrate a draft score or package to the subsequent candidate format. | Get candidate-format output for the supported subset. Unchanged package members retain their original bytes. |
| [migrateDraftOstfpToCandidate](#migratedraftostfptocandidate) | Migrate a draft score or package to the subsequent candidate format. | Get candidate-format output for the supported subset. Unchanged package members retain their original bytes. |
| [migrateOstfpToNativeDraft](#migrateostfptonativedraft) | Create a draft-format package from a 5.4 project. | Get a migrated ZIP for a supported version and trace it back to its source. |
| [MusicXmlInitialTempoPreview](#musicxmlinitialtempopreview) | Review MusicXML opening tempo before importing it into Core | Review playback and printed tempos, both artifact identities, and the locations of omitted elements. |
| [MusicXmlOstfpRepeatOptions](#musicxmlostfprepeatoptions) | Request a recording review for the repeat | Choose the target Performance Plan and whether to review recordings. |
| [MusicXmlOstfpRepeatPreview](#musicxmlostfprepeatpreview) | Review a MusicXML repeat before importing it into OSTFP | Review the measure mapping, visit order and changed members. |
| [MusicXmlOstfpRepeatResult](#musicxmlostfprepeatresult) | Review the staged OSTFP repeat and changed members | Receive the staged archive, changed members, and input and output identities. |
| [MusicXmlOstfpRepeatStageOptions](#musicxmlostfprepeatstageoptions) | Apply an approved OSTFP repeat preview | Specify the target plan and the policy for formatting omissions. |
| [MusicXmlRepeatOptions](#musicxmlrepeatoptions) | Choose the Performance Plan ID to add to Core. | Specify an ID for the candidate and match an identical saved plan. |
| [MusicXmlRepeatPreview](#musicxmlrepeatpreview) | Review a MusicXML repeat before importing it into an existing Core score | Inspect the measure map, Visit order and SHA-256 values of all three inputs. |
| [MusicXmlRepeatResult](#musicxmlrepeatresult) | Inspect the repeat import result and conversion losses. | Read the complete, partial or rejected outcome and the input and output identities. |
| [MusicXmlRepeatStageOptions](#musicxmlrepeatstageoptions) | Specify the reviewed repeat and permitted formatting omissions. | Verify the staged candidate against the preview and omission policy. |
| [MusicXmlTempoError](#musicxmltempoerror) | Identify why a MusicXML tempo import failed | Use the code to distinguish invalid inputs, changes after preview, and tempo conflicts. |
| [MusicXmlTempoOptions](#musicxmltempooptions) | Map a printed tempo mark to its opening measure | Specify the mapped opening measure and the ID for a new tempo mark. |
| [MusicXmlTempoResult](#musicxmltemporesult) | Display whether an opening tempo import is complete or partial | Distinguish complete, partial and rejected outcomes and inspect the candidate and omission locations. |
| [MusicXmlTempoStageOptions](#musicxmltempostageoptions) | Check whether the original XML or Core changed after review | Use both SHA-256 digests and the omission policy to check a candidate before applying it. |
| [planNativeOstfpMigration](#plannativeostfpmigration) | Check whether a 5.4 project meets migration requirements. | Assess eligibility and coverage while preserving the original ZIP. |
| [planOstfpGenerationReissue](#planostfpgenerationreissue) | Prepare to rebind old generation requests or Context documents after migration. | Review request history and its associated materials to select items for reissue. |
| [previewMusicXmlInitialTempo](#previewmusicxmlinitialtempo) | Review MusicXML opening tempo before importing it into Core | Review playback and printed tempos, both artifact identities, and the locations of omitted elements. |
| [previewMusicXmlOstfpRepeat](#previewmusicxmlostfprepeat) | Review a MusicXML repeat before importing it into OSTFP | Review the measure mapping, visit order and changed members. |
| [previewMusicXmlRepeat](#previewmusicxmlrepeat) | Review a MusicXML repeat before importing it into an existing Core score | Inspect the measure map, Visit order and SHA-256 values of all three inputs. |
| [projectCandidateCoreToBaseline](#projectcandidatecoretobaseline) | Send a supported 6.0 score to a DAW that reads 5.4. | Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back. |
| [projectCandidateOstfpToBaseline](#projectcandidateostfptobaseline) | Open a supported production project in a 5.4 application. | Create a 5.4 package with the active member references rebound. |
| [projectCoreToLite](#projectcoretolite) | Allow selected song information to be omitted when exchanging Lite. | Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip. |
| [projectDraftCoreToBaseline](#projectdraftcoretobaseline) | Send a supported 6.0 score to a DAW that reads 5.4. | Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back. |
| [projectDraftOstfpToBaseline](#projectdraftostfptobaseline) | Open a supported production project in a 5.4 application. | Create a 5.4 package with the active member references rebound. |
| [projectOstfpToLite](#projectostfptolite) | Export a score-only project as a Lite chart for the band | Omit only authorized song subtitles, descriptions or language lists and record where they came from. Attached assets or production documents stop the conversion. |
| [projectOstfpToScore](#projectostfptoscore) | Send only a project's score to another app. | Extract the current score and retain the original OSTFP separately. |
| [readLiteNoteWindow](#readlitenotewindow) | Show the notes in the visible bars of a Lite melody. | Get original start and end ticks at 960 PPQ, pitch and any authored velocity. |
| [restoreCandidateHistorySnapshot](#restorecandidatehistorysnapshot) | Retrieve a project from an earlier edit. | Read the original ZIP bytes stored in the selected history member. |
| [restoreCandidateMigrationSource](#restorecandidatemigrationsource) | Recover the original 5.4 project from a migration result. | Extract the source retained during migration to restore the original file. |
| [restoreDraftHistorySnapshot](#restoredrafthistorysnapshot) | Retrieve a project from an earlier edit. | Read the original ZIP bytes stored in the selected history member. |
| [restoreDraftMigrationSource](#restoredraftmigrationsource) | Recover the original 5.4 project from a migration result. | Extract the source retained during migration to restore the original file. |
| [stageMusicXmlInitialTempo](#stagemusicxmlinitialtempo) | Stage a Core candidate from reviewed MusicXML with its opening tempo | Check both inputs and return a candidate and conversion report according to the omission policy. |
| [stageMusicXmlOstfpRepeat](#stagemusicxmlostfprepeat) | Apply a reviewed MusicXML repeat to OSTFP | Record SHA-256 identities for accepted inputs and the output, and return a candidate with its assets intact. |
| [stageMusicXmlRepeat](#stagemusicxmlrepeat) | Apply a reviewed MusicXML repeat to Core playback order | Checks all three inputs and returns a candidate containing the new repeat plan and the original score data. |
| [validateBaselineAudioRenderProjections](#validatebaselineaudiorenderprojections) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [validateDraftAudioRenderMigrations](#validatedraftaudiorendermigrations) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [validateDraftAudioRenderScoreEdits](#validatedraftaudiorenderscoreedits) | Check render records reissued after editing score metadata. | Verify links back to the pre-edit snapshot, for one target or the whole set. |
| [verifyBaselineAudioRenderProjection](#verifybaselineaudiorenderprojection) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [verifyBaselinePreparedSessionProjection](#verifybaselinepreparedsessionprojection) | Let another participant verify a session projected for a 5.4 host. | Reissue the state history in version 0.7. Supply the participant list separately to verify the projection. |
| [verifyCandidateAudioRenderMigration](#verifycandidateaudiorendermigration) | Verify the provenance of a render migrated to a candidate format. | Repeat migration from historical draft materials and compare the target ZIP byte for byte. |
| [verifyDraftAudioRenderMigration](#verifydraftaudiorendermigration) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [verifyDraftAudioRenderScoreEdit](#verifydraftaudiorenderscoreedit) | Check render records reissued after editing score metadata. | Verify links back to the pre-edit snapshot, for one target or the whole set. |

## appendCandidateHistorySnapshot

[JA](../../../../ja/sdk/reference/typescript/migrate.md#appendcandidatehistorysnapshot) · [ES](../../../../es/sdk/reference/typescript/migrate.md#appendcandidatehistorysnapshot) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#appendcandidatehistorysnapshot)

**When to use**　Keep a checkpoint to restore the current project.

**What you get**　Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Append the input candidate ZIP itself as a named checkpoint.

~~~typescript
appendCandidateHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**Call** `await appendCandidateHistorySnapshot(source, limits, historyId, path)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L369) · [Operation contract](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## authorBaselineProjectionProvenance

[JA](../../../../ja/sdk/reference/typescript/migrate.md#authorbaselineprojectionprovenance) · [ES](../../../../es/sdk/reference/typescript/migrate.md#authorbaselineprojectionprovenance) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#authorbaselineprojectionprovenance)

**When to use**　Show a third party where a 5.4 projection came from.

**What you get**　Reproduce the projection and create an external report linking it to the source bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Author an external 5.4 exact-byte provenance report after replaying the projection.

~~~typescript
authorBaselineProjectionProvenance(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, input: { id: string; draftUri: string; baselineUri: string; maxDocumentBytes: number; preparedSession?: BaselinePreparedSessionProjection; maxArchivedEvidenceBytes?: number }): Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>
~~~

**Call** `await authorBaselineProjectionProvenance(baselineSource, baselineLimits, draftSource, draftLimits, input)`

**Returns** `Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1191) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4616)

## authorMigratedGenerationContext

[JA](../../../../ja/sdk/reference/typescript/migrate.md#authormigratedgenerationcontext) · [ES](../../../../es/sdk/reference/typescript/migrate.md#authormigratedgenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#authormigratedgenerationcontext)

**When to use**　Use a migrated song as input to another generation request.

**What you get**　Create a new Context checked against the earlier snapshot.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

Migrate a verified historical musical snapshot and author a new external draft Context.

~~~typescript
authorMigratedGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits, input: { sourceContextId: string; contextId: string; maxDocumentBytes: number }): Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...
~~~

**Call** `await authorMigratedGenerationContext(source, limits, snapshotLimits, input)`

**Returns** `Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L151) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../examples/sdk/generation_from_history.mjs#L26)

## authorMigratedGenerationRequest

[JA](../../../../ja/sdk/reference/typescript/migrate.md#authormigratedgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/migrate.md#authormigratedgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#authormigratedgenerationrequest)

**When to use**　Issue a generation request for the migrated Context.

**What you get**　Retain the new Request and its link to the earlier request separately.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

Author a new request from the verified migrated Context and return lineage separately.

~~~typescript
authorMigratedGenerationRequest(source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, selection: MigratedGenerationSelection, input: DraftGenerationInput): Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>
~~~

**Call** `await authorMigratedGenerationRequest(source, limits, draft, draftLimits, context, maxDocumentBytes, selection, input)`

**Returns** `Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L236) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../examples/sdk/generation_from_history.mjs#L34)

## authorMigratedReproducibilitySubject

[JA](../../../../ja/sdk/reference/typescript/migrate.md#authormigratedreproducibilitysubject) · [ES](../../../../es/sdk/reference/typescript/migrate.md#authormigratedreproducibilitysubject) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#authormigratedreproducibilitysubject)

**When to use**　Carry reproducibility records forward after changing a file version.

**What you get**　Keep the old observation in history and issue a new claim marked unverified.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Preserve baseline observations in history and author an unknown assertion for the migrated subject.

~~~typescript
authorMigratedReproducibilitySubject(source: Uint8Array, limits: OstfpLimits, input: { documentPath: string; claimId: string; maxDocumentBytes: number }): Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...
~~~

**Call** `await authorMigratedReproducibilitySubject(source, limits, input)`

**Returns** `Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L767) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L919)

## BaselineAudioRenderReplayOptions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#baselineaudiorenderreplayoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#baselineaudiorenderreplayoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#baselineaudiorenderreplayoptions)

**When to use**　Reproduce and verify a render projection to 5.4.

**What you get**　Rerun the projection and compare documents and references for a selected render or the whole inspection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
BaselineAudioRenderReplayOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `candidateSource?: boolean` | — |

**Used by** [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) · [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection)

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1095)

## BaselinePreparedSessionProjection

[JA](../../../../ja/sdk/reference/typescript/migrate.md#baselinepreparedsessionprojection) · [ES](../../../../es/sdk/reference/typescript/migrate.md#baselinepreparedsessionprojection) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#baselinepreparedsessionprojection)

**When to use**　Let another participant verify a session projected for a 5.4 host.

**What you get**　Reissue the state history in version 0.7. Supply the participant list separately to verify the projection.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~typescript
BaselinePreparedSessionProjection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `participants: readonly BaselineSessionParticipant[]` | — |
| `maxDocumentBytes: number` | — |

**Used by** [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) · [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L873) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## collapseToLite

[JA](../../../../ja/sdk/reference/typescript/migrate.md#collapsetolite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#collapsetolite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#collapsetolite)

**When to use**　Share a regular score as a smaller Lite file.

**What you get**　Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Collapse a standalone Core JSON value only if re-expansion reproduces it completely.

~~~typescript
collapseToLite(value: unknown, maxEvents: number): Record<string, unknown>
~~~

**Call** `collapseToLite(value, maxEvents)`

**Returns** `Record<string, unknown>`

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L548) · [Operation contract](../../API_REFERENCE.md#sdk-contract-coverage)

## ConversionResult

[JA](../../../../ja/sdk/reference/typescript/migrate.md#conversionresult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#conversionresult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#conversionresult)

**When to use**　Show a Core-to-Lite conversion outcome in the application.

**What you get**　Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Outcome of a Lite conversion and its existing conversion report.

~~~typescript
type ConversionResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: ReturnType<typeof completedReport> } | { readonly status: "rejected"; readonly candidate?: never; readonly report: Readonly<Record<string, unknown>> }
~~~

**Used by** [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult)

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L726) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## convertCoreToLite

[JA](../../../../ja/sdk/reference/typescript/migrate.md#convertcoretolite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#convertcoretolite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#convertcoretolite)

**When to use**　Share a regular score as a smaller Lite file.

**What you get**　Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Convert standalone Core bytes to Lite only after exact logical round-trip validation.

~~~typescript
convertCoreToLite(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**Call** `await convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, locations)`

**Returns** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L38) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5597)

## convertCoreToLiteResult

[JA](../../../../ja/sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#convertcoretoliteresult)

**When to use**　Show a Core-to-Lite conversion outcome in the application.

**What you get**　Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Return the Lite candidate or the structural refusal report for a Core score.

~~~typescript
convertCoreToLiteResult(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[]): Promise<ConversionResult>
~~~

**Call** `await convertCoreToLiteResult(source, maxInputBytes, maxOutputBytes, maxEvents, locations, omitSongFields)`

**Returns** `Promise<ConversionResult>`

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L732) · [Operation contract](../../API_REFERENCE.md#handle-a-core-to-lite-result) · [Usage example](../../../../../../examples/sdk/lite-projection/result.mjs#L26)

## convertLiteToCore

[JA](../../../../ja/sdk/reference/typescript/migrate.md#convertlitetocore) · [ES](../../../../es/sdk/reference/typescript/migrate.md#convertlitetocore) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#convertlitetocore)

**When to use**　Send a Lite song to another DAW as a Core file.

**What you get**　Identify both source and result, and save the Core bytes.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Serialize a Lite expansion and identify both exact artifacts.

~~~typescript
convertLiteToCore(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**Call** `await convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents, locations)`

**Returns** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L27) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5563)

## convertOstfpToLite

[JA](../../../../ja/sdk/reference/typescript/migrate.md#convertostfptolite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#convertostfptolite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#convertostfptolite)

**When to use**　Check whether a packaged score can be exchanged as Lite.

**What you get**　Try conversion with explicit wrapper handling and retain the source project's identity.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [OSTFP](../../../../../OVERVIEW.md#project)

Pass null to retain the project identity, or explicitly identify a dispensable wrapper.

~~~typescript
convertOstfpToLite(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**Call** `await convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations)`

**Returns** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L125) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5698)

## convertOstfpToLiteResult

[JA](../../../../ja/sdk/reference/typescript/migrate.md#convertostfptoliteresult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#convertostfptoliteresult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#convertostfptoliteresult)

**When to use**　Inspect what an OSTFP-to-Lite conversion cannot retain.

**What you get**　Get the conversion outcome and original archive identity. On refusal, distinguish findings in the Manifest from those in the Score.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return a Lite candidate or the structural refusal report for a project archive.

~~~typescript
convertOstfpToLiteResult(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number, locations: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[]): Promise<ConversionResult>
~~~

**Call** `await convertOstfpToLiteResult(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations, omitSongFields)`

**Returns** `Promise<ConversionResult>`

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L742) · [Operation contract](../../API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [Usage example](../../../../../../examples/sdk/lite-projection/result.mjs#L40)

## DraftAudioRenderMigrationDiagnostic

[JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorendermigrationdiagnostic) · [ES](../../../../es/sdk/reference/typescript/migrate.md#draftaudiorendermigrationdiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#draftaudiorendermigrationdiagnostic)

**When to use**　Check that renders migrated from 5.4 still point to the correct assets.

**What you get**　Inspect the whole set or recheck one render against the source project to locate mismatches.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
DraftAudioRenderMigrationDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1084)

## DraftAudioRenderProvenanceDiagnostic

[JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancediagnostic) · [ES](../../../../es/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancediagnostic) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancediagnostic)

**When to use**　Trace an audio render through several migrations.

**What you get**　Follow provenance within the supplied search bound and inspect the verified steps and diagnostics.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
DraftAudioRenderProvenanceDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `hopIndex: number` | — |
| `renderId: string` | — |

**Used by** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1467)

## DraftAudioRenderProvenanceHop

[JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancehop) · [ES](../../../../es/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancehop) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancehop)

**When to use**　Trace an audio render through several migrations.

**What you get**　Follow provenance within the supplied search bound and inspect the verified steps and diagnostics.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
DraftAudioRenderProvenanceHop
~~~

**Public members**

| Declaration | Description |
|---|---|
| `kind: "score-edit" \| "migration"` | — |

**Used by** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1463)

## DraftAudioRenderProvenanceLimits

[JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancelimits) · [ES](../../../../es/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancelimits) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancelimits)

**When to use**　Trace an audio render through several migrations.

**What you get**　Follow provenance within the supplied search bound and inspect the verified steps and diagnostics.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
DraftAudioRenderProvenanceLimits
~~~

**Public members**

| Declaration | Description |
|---|---|
| `historyLimits: OstfpLimits` | — |
| `maxHops: number` | — |
| `maxTotalArchiveBytes: number` | — |
| `maxTotalExpandedBytes: number` | — |

**Used by** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1456)

## DraftOstfpBaselineProjectionOptions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#draftostfpbaselineprojectionoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#draftostfpbaselineprojectionoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#draftostfpbaselineprojectionoptions)

**When to use**　Open a supported production project in a 5.4 application.

**What you get**　Create a 5.4 package with the active member references rebound.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
DraftOstfpBaselineProjectionOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `preparedSession?: BaselinePreparedSessionProjection` | — |
| `maxArchivedEvidenceBytes?: number` | — |

**Used by** [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) · [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) · [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L878)

## expandLite

[JA](../../../../ja/sdk/reference/typescript/migrate.md#expandlite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#expandlite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#expandlite)

**When to use**　Use a Lite song written as bars and chord names as a full score.

**What you get**　Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

![4 bar chord progression is placed on the score tick.](../../../../../../sdk/reference/music/chord-chart.svg)

Expanding four Lite bars into Core gives one bar each of Am, F, C and G. Each chord lasts 3840 ticks. Use its start and duration to place the chord name over the score.

Expand a JSON logical value to fresh Core 5.4.0 under a caller-selected output event limit.

~~~typescript
expandLite(value: unknown, maxEvents: number): { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }
~~~

**Call** `expandLite(value, maxEvents)`

**Returns** `{ format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }`

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L415) · [Operation contract](../../API_REFERENCE.md#sdk-contract-coverage)

## expandLiteBytes

[JA](../../../../ja/sdk/reference/typescript/migrate.md#expandlitebytes) · [ES](../../../../es/sdk/reference/typescript/migrate.md#expandlitebytes) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#expandlitebytes)

**When to use**　Use a Lite song written as bars and chord names as a full score.

**What you get**　Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Expand bounded Lite UTF-8 bytes while retaining the exact original artifact.

~~~typescript
expandLiteBytes(source: Uint8Array, maxByteLength: number, maxEvents: number): { original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...
~~~

**Call** `expandLiteBytes(source, maxByteLength, maxEvents)`

**Returns** `{ original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...`

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L8) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../examples/sdk/first-chart/chart.mjs#L7)

## extractDraftOstfpBaselineBlockedCompanions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#extractdraftostfpbaselineblockedcompanions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#extractdraftostfpbaselineblockedcompanions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#extractdraftostfpbaselineblockedcompanions)

**When to use**　Retain sidecar documents that a 5.4 projection cannot represent.

**What you get**　Extract those members along with the identity of the original ZIP.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Preserve blocked companion bytes alongside their exact source ZIP identity.

~~~typescript
extractDraftOstfpBaselineBlockedCompanions(source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number): Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>
~~~

**Call** `await extractDraftOstfpBaselineBlockedCompanions(source, limits, maxExtractedBytes)`

**Returns** `Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L820) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4674)

## extractOstfpMigrationEvidence

[JA](../../../../ja/sdk/reference/typescript/migrate.md#extractostfpmigrationevidence) · [ES](../../../../es/sdk/reference/typescript/migrate.md#extractostfpmigrationevidence) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#extractostfpmigrationevidence)

**When to use**　Find the evidence that needs reissuing after migration.

**What you get**　Check the source materials, references and assets to extract the evidence recorded in 5.4.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Read exact baseline evidence members requiring explicit reissue for draft migration.

~~~typescript
extractOstfpMigrationEvidence(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...
~~~

**Call** `await extractOstfpMigrationEvidence(source, limits)`

**Returns** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L47) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L900)

## extractOstfpMigrationReviewCompanions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#extractostfpmigrationreviewcompanions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#extractostfpmigrationreviewcompanions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#extractostfpmigrationreviewcompanions)

**When to use**　Keep sidecars that need human review after migration.

**What you get**　Extract the relevant 5.4 members as original bytes before rebinding references.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Extract exact baseline members that need review before draft rebinding.

~~~typescript
extractOstfpMigrationReviewCompanions(source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number): Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>
~~~

**Call** `await extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)`

**Returns** `Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L833) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2583)

## inspectDraftAudioRenderProvenance

[JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdraftaudiorenderprovenance) · [ES](../../../../es/sdk/reference/typescript/migrate.md#inspectdraftaudiorenderprovenance) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#inspectdraftaudiorenderprovenance)

**When to use**　Trace an audio render through several migrations.

**What you get**　Follow provenance within the supplied search bound and inspect the verified steps and diagnostics.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Follow one render's declared chain under independent and cumulative history limits.

~~~typescript
inspectDraftAudioRenderProvenance(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, limits: DraftAudioRenderProvenanceLimits): Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>
~~~

**Call** `await inspectDraftAudioRenderProvenance(draft, renderId, limits)`

**Returns** `Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1473) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4276)

## inspectDraftHistoryProject

[JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdrafthistoryproject) · [ES](../../../../es/sdk/reference/typescript/migrate.md#inspectdrafthistoryproject) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#inspectdrafthistoryproject)

**When to use**　Inspect a 5.4 package saved in project history.

**What you get**　Read the historical ZIP with a separate size bound.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Explicitly open one historical baseline project under independent ZIP limits.

~~~typescript
inspectDraftHistoryProject(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits): Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>
~~~

**Call** `await inspectDraftHistoryProject(draft, historyId, limits)`

**Returns** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L316) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3924)

## inspectDraftHistorySnapshot

[JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdrafthistorysnapshot) · [ES](../../../../es/sdk/reference/typescript/migrate.md#inspectdrafthistorysnapshot) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#inspectdrafthistorysnapshot)

**When to use**　Reopen a draft project from immediately before an edit.

**What you get**　Select and inspect the desired snapshot.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Explicitly open one recorded pre-edit draft project under independent ZIP limits.

~~~typescript
inspectDraftHistorySnapshot(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits): Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpWithExternalAssets<"6.0.0-draft.1">; }>>
~~~

**Call** `await inspectDraftHistorySnapshot(draft, historyId, limits)`

**Returns** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpWithExternalAssets<"6.0.0-draft.1">; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L353) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4091)

## inspectDraftOstfpBaselineCompanions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdraftostfpbaselinecompanions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#inspectdraftostfpbaselinecompanions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#inspectdraftostfpbaselinecompanions)

**When to use**　Check which sidecar documents can be projected to 5.4.

**What you get**　Identify documents that block projection and the reasons.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect companion compatibility without constructing a baseline package.

~~~typescript
inspectDraftOstfpBaselineCompanions(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `/documents/${number}`; }>[]; }>>
~~~

**Call** `await inspectDraftOstfpBaselineCompanions(source, limits)`

**Returns** ``Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `/documents/${number}`; }>[]; }>>``

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L815) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4638)

## inspectMigratedGenerationLineage

[JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectmigratedgenerationlineage) · [ES](../../../../es/sdk/reference/typescript/migrate.md#inspectmigratedgenerationlineage) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#inspectmigratedgenerationlineage)

**When to use**　Find the previous request and candidate behind a generation Context.

**What you get**　Link the selected past candidate to the evidence for the new Context.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

Associate fresh draft Context evidence with one explicitly selected historical candidate.

~~~typescript
inspectMigratedGenerationLineage(source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits, context: Uint8Array, maxContextBytes: number, selection: MigratedGenerationSelection): Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>
~~~

**Call** `await inspectMigratedGenerationLineage(source, limits, draft, draftLimits, context, maxContextBytes, selection)`

**Returns** `Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L174) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L992)

## LiteCollapseError

[JA](../../../../ja/sdk/reference/typescript/migrate.md#litecollapseerror) · [ES](../../../../es/sdk/reference/typescript/migrate.md#litecollapseerror) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#litecollapseerror)

**When to use**　Explain which parts of a score cannot be sent as Lite.

**What you get**　Read the unsupported elements and reasons, then decide whether to send the Core score instead.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite)

~~~typescript
LiteCollapseError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `issues: readonly LiteCollapseIssue[]` | — |
| `report?: Readonly<Record<string, unknown>>` | — |
| `constructor(readonly pointer: string, readonly reason: LiteCollapseReason, readonly documentPath?: string, issues: readonly LiteCollapseIssue[] = [{ pointer, reason }], readonly truncated = false): LiteCollapseError` | — |

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L522) · [Operation contract](../../API_REFERENCE.md#lite-expansion)

## LiteCollapseIssue

[JA](../../../../ja/sdk/reference/typescript/migrate.md#litecollapseissue) · [ES](../../../../es/sdk/reference/typescript/migrate.md#litecollapseissue) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#litecollapseissue)

**When to use**　Explain which parts of a score cannot be sent as Lite.

**What you get**　Read the unsupported elements and reasons, then decide whether to send the Core score instead.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite)

~~~typescript
LiteCollapseIssue
~~~

**Public members**

| Declaration | Description |
|---|---|
| `pointer: string` | — |
| `reason: LiteCollapseReason` | — |
| `documentPath?: string` | — |

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L514)

## LiteCollapseReason

[JA](../../../../ja/sdk/reference/typescript/migrate.md#litecollapsereason) · [ES](../../../../es/sdk/reference/typescript/migrate.md#litecollapsereason) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#litecollapsereason)

**When to use**　Explain which parts of a score cannot be sent as Lite.

**What you get**　Read the unsupported elements and reasons, then decide whether to send the Core score instead.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite)

~~~typescript
type LiteCollapseReason = "outside-subset" | "source-member" | "missing-member" | "array-length" | "different-value"
~~~

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L512)

## LiteConversionLocations

[JA](../../../../ja/sdk/reference/typescript/migrate.md#liteconversionlocations) · [ES](../../../../es/sdk/reference/typescript/migrate.md#liteconversionlocations) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#liteconversionlocations)

**When to use**　Send a Lite song to another DAW as a Core file.

**What you get**　Identify both source and result, and save the Core bytes.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
LiteConversionLocations
~~~

**Public members**

| Declaration | Description |
|---|---|
| `sourceUri: string` | — |
| `outputUri: string` | — |

**Used by** [convertCoreToLite](migrate.md#convertcoretolite) · [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertLiteToCore](migrate.md#convertlitetocore) · [convertOstfpToLite](migrate.md#convertostfptolite) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult)

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L14) · [Operation contract](../../API_REFERENCE.md#lite-expansion)

## LiteOmittedSongField

[JA](../../../../ja/sdk/reference/typescript/migrate.md#liteomittedsongfield) · [ES](../../../../es/sdk/reference/typescript/migrate.md#liteomittedsongfield) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#liteomittedsongfield)

**When to use**　Allow selected song information to be omitted when exchanging Lite.

**What you get**　Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
type LiteOmittedSongField = "subtitle" | "description" | "languages"
~~~

**Used by** [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) · [projectCoreToLite](migrate.md#projectcoretolite) · [projectOstfpToLite](migrate.md#projectostfptolite)

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L49)

## LiteWindowNote

[JA](../../../../ja/sdk/reference/typescript/migrate.md#litewindownote) · [ES](../../../../es/sdk/reference/typescript/migrate.md#litewindownote) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#litewindownote)

**When to use**　Read just the melody notes overlapping the displayed bars of a Lite score.

**What you get**　Get original start and end ticks at 960 PPQ, pitch and any authored velocity.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite)

~~~typescript
LiteWindowNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `pitch: number` | — |
| `velocity?: number` | — |

**Used by** [readLiteNoteWindow](migrate.md#readlitenotewindow)

[Declaration](../../../../../../sdk/typescript/src/lite-note-window.ts#L4)

## matchesMigrationHistoryMember

[JA](../../../../ja/sdk/reference/typescript/migrate.md#matchesmigrationhistorymember) · [ES](../../../../es/sdk/reference/typescript/migrate.md#matchesmigrationhistorymember) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#matchesmigrationhistorymember)

**When to use**　Verify that a history file is the recorded original.

**What you get**　Compare the declared identity with the actual bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Compare an already bounded history member to its declared exact identity.

~~~typescript
matchesMigrationHistoryMember(member: ByteSequence, expected: ArtifactIdentity): Promise<boolean>
~~~

**Call** `await matchesMigrationHistoryMember(member, expected)`

**Returns** `Promise<boolean>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L417) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5232)

## migrateCoreToNativeDraft

[JA](../../../../ja/sdk/reference/typescript/migrate.md#migratecoretonativedraft) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migratecoretonativedraft) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migratecoretonativedraft)

**When to use**　Migrate a standalone 5.4 score to a supported 6.0 draft format.

**What you get**　Identify and retain both migrated Core and original 5.4 materials.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Migrate standalone 5.4 Core and return both exact artifacts.

~~~typescript
migrateCoreToNativeDraft(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**Call** `await migrateCoreToNativeDraft(source, maxByteLength)`

**Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L478) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L822)

## migrateCoreWithSuppliedResources

[JA](../../../../ja/sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources)

**When to use**　Upgrade an older score together with locally supplied recordings

**What you get**　Match every resource by ID and recover the converted score with its original relative URIs and the checked files.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Compare two WAV files of the same length](../../../../../images/workshop/recording-identity.svg)

Both Daybreak takes run for 15 seconds. The fourth bar differs, and only the original matches the saved digest.

Migrate a standalone 5.4 score to 6.0 with the host-selected bytes for every declared resource.

~~~typescript
migrateCoreWithSuppliedResources(source: Uint8Array, suppliedResources: ReadonlyMap<string, Uint8Array>, maxScoreBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number): Promise<Readonly<{ migration: Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<...>; inspection: CoreInspection<...>; }>; resources: readonly Readonly<...>[]; }>>
~~~

**Call** `await migrateCoreWithSuppliedResources(source, suppliedResources, maxScoreBytes, maxResourceBytes, maxTotalResourceBytes)`

**Returns** `Promise<Readonly<{ migration: Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<...>; inspection: CoreInspection<...>; }>; resources: readonly Readonly<...>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L423) · [Operation contract](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Usage example](../../../../../../examples/sdk/workshop/upgrade-with-media.mjs#L7)

## MigratedGenerationSelection

[JA](../../../../ja/sdk/reference/typescript/migrate.md#migratedgenerationselection) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migratedgenerationselection) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migratedgenerationselection)

**When to use**　Find the previous request and candidate behind a generation Context.

**What you get**　Link the selected past candidate to the evidence for the new Context.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
MigratedGenerationSelection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `candidateId: string` | — |
| `contextRole: "base" \| "output"` | — |
| `snapshotLimits: OstfpLimits` | — |

**Used by** [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) · [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage)

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L182)

## migrateDraftCoreToCandidate

[JA](../../../../ja/sdk/reference/typescript/migrate.md#migratedraftcoretocandidate) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migratedraftcoretocandidate) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migratedraftcoretocandidate)

**When to use**　Migrate a draft score or package to the subsequent candidate format.

**What you get**　Get candidate-format output for the supported subset. Unchanged package members retain their original bytes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Convert a standalone draft Core in the verified baseline-compatible subset.

~~~typescript
migrateDraftCoreToCandidate(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**Call** `await migrateDraftCoreToCandidate(source, maxByteLength)`

**Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L508) · [Operation contract](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L823)

## migrateDraftOstfpToCandidate

[JA](../../../../ja/sdk/reference/typescript/migrate.md#migratedraftostfptocandidate) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migratedraftostfptocandidate) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migratedraftostfptocandidate)

**When to use**　Migrate a draft score or package to the subsequent candidate format.

**What you get**　Get candidate-format output for the supported subset. Unchanged package members retain their original bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Convert a scoped draft OSTFP, retaining its original ZIP and unchanged member bytes.

~~~typescript
migrateDraftOstfpToCandidate(source: Uint8Array, limits: OstfpLimits, options: { readonly reissueAudioRenders?: boolean } = {}): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpWithExternalAssets<...>; }>>
~~~

**Call** `await migrateDraftOstfpToCandidate(source, limits, options)`

**Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpWithExternalAssets<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L636) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L18)

## migrateOstfpToNativeDraft

[JA](../../../../ja/sdk/reference/typescript/migrate.md#migrateostfptonativedraft) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migrateostfptonativedraft) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#migrateostfptonativedraft)

**When to use**　Create a draft-format package from a 5.4 project.

**What you get**　Get a migrated ZIP for a supported version and trace it back to its source.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Write and re-open the draft-1 migration of an eligible baseline package.

~~~typescript
migrateOstfpToNativeDraft(source: Uint8Array, limits: OstfpLimits, options: OstfpMigrationOptions = {}): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...
~~~

**Call** `await migrateOstfpToNativeDraft(source, limits, options)`

**Returns** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L559) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L17)

## MusicXmlInitialTempoPreview

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlinitialtempopreview) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlinitialtempopreview) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlinitialtempopreview)

**When to use**　Review MusicXML opening tempo before importing it into Core.

**What you get**　Review playback and printed tempos, both artifact identities, and the locations of omitted elements.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Review data and exact identities for the two opening tempo inputs.

~~~typescript
type MusicXmlInitialTempoPreview = ReturnType<typeof preview> & { readonly baseSha256: string; readonly sourceSha256: string; }
~~~

**Used by** [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo)

[Declaration](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L33)

## MusicXmlOstfpRepeatOptions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlostfprepeatoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlostfprepeatoptions)

**When to use**　Request a recording review for the repeat

**What you get**　Choose the target Performance Plan and whether to review recordings.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Select the finite plan and optionally review the source frames of native recordings.

~~~typescript
MusicXmlOstfpRepeatOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `reviewRecordings?: boolean` | — |

**Used by** [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat)

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L34)

## MusicXmlOstfpRepeatPreview

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatpreview) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlostfprepeatpreview) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlostfprepeatpreview)

**When to use**　Review a MusicXML repeat before importing it into OSTFP.

**What you get**　Review the measure mapping, visit order and changed members.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Review the finite repeat, exact archive identity and members that would change.

~~~typescript
type MusicXmlOstfpRepeatPreview = Omit<MusicXmlRepeatPreview, "kind"> & { readonly kind: "MusicXMLRepeatPackagePreview"; readonly packageSha256: string; readonly changedMembers: readonly string[]; readonly recordingReview?: Awaited<ReturnType<typeof reviewNativeRecordings>>; }
~~~

**Used by** [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat)

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L26)

## MusicXmlOstfpRepeatResult

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatresult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlostfprepeatresult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlostfprepeatresult)

**When to use**　Review the staged OSTFP repeat and changed members

**What you get**　Receive the staged archive, changed members, and input and output identities.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

A staged package or strict refusal with the proposed omissions.

~~~typescript
type MusicXmlOstfpRepeatResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: PackageReport & { readonly output: PackageIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: PackageReport }
~~~

**Used by** [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat)

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L52)

## MusicXmlOstfpRepeatStageOptions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatstageoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlostfprepeatstageoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlostfprepeatstageoptions)

**When to use**　Apply an approved OSTFP repeat preview

**What you get**　Specify the target plan and the policy for formatting omissions.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Supply the reviewed package plan and decide whether to omit unsupported formatting.

~~~typescript
MusicXmlOstfpRepeatStageOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `accepted: MusicXmlOstfpRepeatPreview` | — |
| `allowOmissions?: boolean` | — |

**Used by** [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat)

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L39)

## MusicXmlRepeatOptions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlrepeatoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlrepeatoptions)

**When to use**　Choose the Performance Plan ID to add to Core.

**What you get**　Specify an ID for the candidate and match an identical saved plan.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Identify the finite Performance Plan in the existing Core score.

~~~typescript
MusicXmlRepeatOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `planId: string` | — |

**Used by** [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat)

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L13)

## MusicXmlRepeatPreview

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatpreview) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlrepeatpreview) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlrepeatpreview)

**When to use**　Review a MusicXML repeat before importing it into an existing Core score.

**What you get**　Inspect the measure map, Visit order and SHA-256 values of all three inputs.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Review the finite Visits and the exact identities of the XML, Core and measure map.

~~~typescript
type MusicXmlRepeatPreview = ReturnType<typeof planRepeat> & { readonly sourceSha256: string; readonly baseSha256: string; readonly mappingSha256: string; }
~~~

**Used by** [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat)

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L24) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXmlRepeatResult

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatresult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlrepeatresult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlrepeatresult)

**When to use**　Inspect the repeat import result and conversion losses.

**What you get**　Read the complete, partial or rejected outcome and the input and output identities.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

A staged repeat candidate or a strict refusal with the formatting omissions.

~~~typescript
type MusicXmlRepeatResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: RepeatReport & { readonly output: CoreIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: RepeatReport }
~~~

**Used by** [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat)

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L40)

## MusicXmlRepeatStageOptions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatstageoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlrepeatstageoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmlrepeatstageoptions)

**When to use**　Specify the reviewed repeat and permitted formatting omissions.

**What you get**　Verify the staged candidate against the preview and omission policy.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Supply the exact preview and explicitly decide whether to omit unsupported formatting.

~~~typescript
MusicXmlRepeatStageOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `accepted: MusicXmlRepeatPreview` | — |
| `allowOmissions?: boolean` | — |

**Used by** [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat)

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L18)

## MusicXmlTempoError

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltempoerror) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmltempoerror) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmltempoerror)

**When to use**　Identify why a MusicXML tempo import failed.

**What you get**　Use the code to distinguish invalid inputs, changes after preview, and tempo conflicts.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

A diagnostic from the bounded MusicXML opening tempo operation.

~~~typescript
MusicXmlTempoError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `constructor(readonly code: string, message: string): MusicXmlTempoError` | — |

[Declaration](../../../../../../sdk/typescript/src/musicxml-tempo.ts#L13) · [Operation contract](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## MusicXmlTempoOptions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltempooptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmltempooptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmltempooptions)

**When to use**　Map a printed tempo mark to its opening measure.

**What you get**　Specify the mapped opening measure and the ID for a new tempo mark.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Notation IDs used to map or insert a printed opening tempo mark.

~~~typescript
MusicXmlTempoOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `measureId?: string` | — |
| `markId?: string` | — |

**Used by** [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo)

[Declaration](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L20)

## MusicXmlTempoResult

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltemporesult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmltemporesult) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmltemporesult)

**When to use**　Display whether an opening tempo import is complete or partial.

**What you get**　Distinguish complete, partial and rejected outcomes and inspect the candidate and omission locations.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

A staged opening tempo candidate or a strict refusal with omission locations.

~~~typescript
type MusicXmlTempoResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: TempoReport & { readonly output: CoreIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: TempoReport }
~~~

**Used by** [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo)

[Declaration](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L48)

## MusicXmlTempoStageOptions

[JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltempostageoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmltempostageoptions) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#musicxmltempostageoptions)

**When to use**　Check whether the original XML or Core changed after review.

**What you get**　Use both SHA-256 digests and the omission policy to check a candidate before applying it.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

The reviewed XML and Core identities and the caller's omission policy.

~~~typescript
MusicXmlTempoStageOptions
~~~

**Public members**

| Declaration | Description |
|---|---|
| `expectedSourceSha256: string` | — |
| `expectedBaseSha256: string` | — |
| `allowOmissions?: boolean` | — |

**Used by** [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo)

[Declaration](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L26)

## planNativeOstfpMigration

[JA](../../../../ja/sdk/reference/typescript/migrate.md#plannativeostfpmigration) · [ES](../../../../es/sdk/reference/typescript/migrate.md#plannativeostfpmigration) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#plannativeostfpmigration)

**When to use**　Check whether a 5.4 project meets migration requirements.

**What you get**　Assess eligibility and coverage while preserving the original ZIP.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Determine eligibility for the package prototype without writing or rebinding it.

~~~typescript
planNativeOstfpMigration(source: Awaited<ReturnType<typeof inspectOstfpMigrationSource>>, options: OstfpMigrationOptions = {}): Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>
~~~

**Call** `planNativeOstfpMigration(source, options)`

**Returns** `Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L28) · [Operation contract](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## planOstfpGenerationReissue

[JA](../../../../ja/sdk/reference/typescript/migrate.md#planostfpgenerationreissue) · [ES](../../../../es/sdk/reference/typescript/migrate.md#planostfpgenerationreissue) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#planostfpgenerationreissue)

**When to use**　Prepare to rebind old generation requests or Context documents after migration.

**What you get**　Review request history and its associated materials to select items for reissue.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

Inspect historical Generation contexts before any draft evidence is reissued.

~~~typescript
planOstfpGenerationReissue(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...
~~~

**Call** `await planOstfpGenerationReissue(source, limits, snapshotLimits)`

**Returns** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L86) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../examples/sdk/generation_from_history.mjs#L22)

## previewMusicXmlInitialTempo

[JA](../../../../ja/sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [ES](../../../../es/sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo)

**When to use**　Review MusicXML opening tempo before importing it into Core.

**What you get**　Review playback and printed tempos, both artifact identities, and the locations of omitted elements.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview a MusicXML 4.0 opening tempo edit against OSTF Core 6.0.0.

~~~typescript
previewMusicXmlInitialTempo(xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoOptions = {}): Promise<MusicXmlInitialTempoPreview>
~~~

**Call** `await previewMusicXmlInitialTempo(xml, score, options)`

**Returns** `Promise<MusicXmlInitialTempoPreview>`

[Declaration](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L184) · [Operation contract](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Usage example](../../../../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L83)

## previewMusicXmlOstfpRepeat

[JA](../../../../ja/sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [ES](../../../../es/sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat)

**When to use**　Review a MusicXML repeat before importing it into OSTFP.

**What you get**　Review the measure mapping, visit order and changed members.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview a finite MusicXML repeat in OSTFP 2.0 and optionally review native recording windows.

~~~typescript
previewMusicXmlOstfpRepeat(xml: Uint8Array, packageBytes: Uint8Array, mapping: Uint8Array, { planId, reviewRecordings = false }: MusicXmlOstfpRepeatOptions): Promise<MusicXmlOstfpRepeatPreview>
~~~

**Call** `await previewMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, reviewRecordings = false })`

**Returns** `Promise<MusicXmlOstfpRepeatPreview>`

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L186) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [Usage example](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L252)

## previewMusicXmlRepeat

[JA](../../../../ja/sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [ES](../../../../es/sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#previewmusicxmlrepeat)

**When to use**　Review a MusicXML repeat before importing it into an existing Core score.

**What you get**　Inspect the measure map, Visit order and SHA-256 values of all three inputs.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview a finite MusicXML repeat against explicitly mapped measures of a Core 6.0.0 score.

~~~typescript
previewMusicXmlRepeat(xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, { planId }: MusicXmlRepeatOptions): Promise<MusicXmlRepeatPreview>
~~~

**Call** `await previewMusicXmlRepeat(xml, score, mapping, { planId })`

**Returns** `Promise<MusicXmlRepeatPreview>`

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L161) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [Usage example](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L35)

## projectCandidateCoreToBaseline

[JA](../../../../ja/sdk/reference/typescript/migrate.md#projectcandidatecoretobaseline) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectcandidatecoretobaseline) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectcandidatecoretobaseline)

**When to use**　Send a supported 6.0 score to a DAW that reads 5.4.

**What you get**　Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Project a candidate Core to 5.4 when version-only replay reproduces the exact candidate bytes.

~~~typescript
projectCandidateCoreToBaseline(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**Call** `await projectCandidateCoreToBaseline(source, maxByteLength)`

**Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L541) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L821)

## projectCandidateOstfpToBaseline

[JA](../../../../ja/sdk/reference/typescript/migrate.md#projectcandidateostfptobaseline) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectcandidateostfptobaseline) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectcandidateostfptobaseline)

**When to use**　Open a supported production project in a 5.4 application.

**What you get**　Create a 5.4 package with the active member references rebound.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Project a candidate package with supported active companions into fixed 5.4.

~~~typescript
projectCandidateOstfpToBaseline(source: Uint8Array, limits: OstfpLimits, options: DraftOstfpBaselineProjectionOptions = {}): Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...
~~~

**Call** `await projectCandidateOstfpToBaseline(source, limits, options)`

**Returns** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L890) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L21)

## projectCoreToLite

[JA](../../../../ja/sdk/reference/typescript/migrate.md#projectcoretolite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectcoretolite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectcoretolite)

**When to use**　Allow selected song information to be omitted when exchanging Lite.

**What you get**　Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Project standalone Core to Lite with explicitly authorized Song metadata omissions.

~~~typescript
projectCoreToLite(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>
~~~

**Call** `await projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)`

**Returns** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L60) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../examples/sdk/lite-projection/inspect.mjs#L6)

## projectDraftCoreToBaseline

[JA](../../../../ja/sdk/reference/typescript/migrate.md#projectdraftcoretobaseline) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectdraftcoretobaseline) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectdraftcoretobaseline)

**When to use**　Send a supported 6.0 score to a DAW that reads 5.4.

**What you get**　Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Project standalone draft Core when the baseline migration reproduces the exact input.

~~~typescript
projectDraftCoreToBaseline(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**Call** `await projectDraftCoreToBaseline(source, maxByteLength)`

**Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L522) · [Operation contract](../../API_REFERENCE.md#standalone-draft-core-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L896)

## projectDraftOstfpToBaseline

[JA](../../../../ja/sdk/reference/typescript/migrate.md#projectdraftostfptobaseline) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectdraftostfptobaseline) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectdraftostfptobaseline)

**When to use**　Open a supported production project in a 5.4 application.

**What you get**　Create a 5.4 package with the active member references rebound.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Project current active draft members into a 5.4 package with newly bound companions.

~~~typescript
projectDraftOstfpToBaseline(source: Uint8Array, limits: OstfpLimits, options: DraftOstfpBaselineProjectionOptions = {}): Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...
~~~

**Call** `await projectDraftOstfpToBaseline(source, limits, options)`

**Returns** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L884) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1101)

## projectOstfpToLite

[JA](../../../../ja/sdk/reference/typescript/migrate.md#projectostfptolite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectostfptolite) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectostfptolite)

**When to use**　Export a score-only project as a Lite chart for the band.

**What you get**　Omit only authorized song subtitles, descriptions or language lists and record where they came from. Attached assets or production documents stop the conversion.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Export a dispensable score-only project as Lite, recording every authorized Song omission at its archive member.

~~~typescript
projectOstfpToLite(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string, maxOutputBytes: number, maxEvents: number, omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>
~~~

**Call** `await projectOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, omitSongFields, locations)`

**Returns** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[Declaration](../../../../../../sdk/typescript/src/lite.ts#L135) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../examples/sdk/lite-projection/project.mjs#L6)

## projectOstfpToScore

[JA](../../../../ja/sdk/reference/typescript/migrate.md#projectostfptoscore) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectostfptoscore) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#projectostfptoscore)

**When to use**　Send only a project's score to another app.

**What you get**　Extract the current score and retain the original OSTFP separately.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Explicitly project a package to its existing Score; retain the package separately.

~~~typescript
projectOstfpToScore(packageView: OstfpInspection): Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>
~~~

**Call** `projectOstfpToScore(packageView)`

**Returns** `Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1542) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../examples/sdk/inspect_ostfp.mjs#L19)

## readLiteNoteWindow

[JA](../../../../ja/sdk/reference/typescript/migrate.md#readlitenotewindow) · [ES](../../../../es/sdk/reference/typescript/migrate.md#readlitenotewindow) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#readlitenotewindow)

**When to use**　Read just the melody notes overlapping the displayed bars of a Lite score.

**What you get**　Get original start and end ticks at 960 PPQ, pitch and any authored velocity.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite)

![The range chosen in Lite score and the note of the melody crossing the boundaries.](../../../../../images/workshop/lite-note-window.svg)

The bars show when each note sounds. The selection crosses a bar line. For every overlapping note you can read its original start and duration.

Read full note gates intersecting [startTick, endTick) in 960-PPQ song coordinates.

~~~typescript
readLiteNoteWindow(source: Uint8Array, startTick: number, endTick: number, maxInputBytes: number, maxEvents: number): LiteWindowNote[]
~~~

**Call** `readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)`

**Returns** `LiteWindowNote[]`

[Declaration](../../../../../../sdk/typescript/src/lite-note-window.ts#L14) · [Operation contract](../../API_REFERENCE.md#read-a-lite-note-window) · [Usage example](../../../../../../examples/sdk/note-window/read.mjs#L4)

## restoreCandidateHistorySnapshot

[JA](../../../../ja/sdk/reference/typescript/migrate.md#restorecandidatehistorysnapshot) · [ES](../../../../es/sdk/reference/typescript/migrate.md#restorecandidatehistorysnapshot) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#restorecandidatehistorysnapshot)

**When to use**　Retrieve a project from an earlier edit.

**What you get**　Read the original ZIP bytes stored in the selected history member.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Restore the exact bytes of a selected candidate project history member.

~~~typescript
restoreCandidateHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>
~~~

**Call** `await restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)`

**Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L393) · [Operation contract](../../API_REFERENCE.md#candidate-ostfp-history-snapshot) · [Usage example](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L15)

## restoreCandidateMigrationSource

[JA](../../../../ja/sdk/reference/typescript/migrate.md#restorecandidatemigrationsource) · [ES](../../../../es/sdk/reference/typescript/migrate.md#restorecandidatemigrationsource) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#restorecandidatemigrationsource)

**When to use**　Recover the original 5.4 project from a migration result.

**What you get**　Extract the source retained during migration to restore the original file.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Return the exact baseline migration source from a candidate package.

~~~typescript
restoreCandidateMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**Call** `await restoreCandidateMigrationSource(source, limits, historyLimits)`

**Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L337) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L22)

## restoreDraftHistorySnapshot

[JA](../../../../ja/sdk/reference/typescript/migrate.md#restoredrafthistorysnapshot) · [ES](../../../../es/sdk/reference/typescript/migrate.md#restoredrafthistorysnapshot) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#restoredrafthistorysnapshot)

**When to use**　Retrieve a project from an earlier edit.

**What you get**　Read the original ZIP bytes stored in the selected history member.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Return a selected draft project history member without replaying or applying it.

~~~typescript
restoreDraftHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>
~~~

**Call** `await restoreDraftHistorySnapshot(source, limits, historyId, historyLimits)`

**Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L359) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## restoreDraftMigrationSource

[JA](../../../../ja/sdk/reference/typescript/migrate.md#restoredraftmigrationsource) · [ES](../../../../es/sdk/reference/typescript/migrate.md#restoredraftmigrationsource) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#restoredraftmigrationsource)

**When to use**　Recover the original 5.4 project from a migration result.

**What you get**　Extract the source retained during migration to restore the original file.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Return the exact baseline migration source, independently bounded and re-inspected.

~~~typescript
restoreDraftMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**Call** `await restoreDraftMigrationSource(source, limits, historyLimits)`

**Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L331) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../examples/sdk/generation_from_history.mjs#L18)

## stageMusicXmlInitialTempo

[JA](../../../../ja/sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) · [ES](../../../../es/sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo)

**When to use**　Stage a Core candidate from reviewed MusicXML with its opening tempo.

**What you get**　Check both inputs and return a candidate and conversion report according to the omission policy.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Stage the reviewed opening tempo edit, refusing reported omissions by default.

~~~typescript
stageMusicXmlInitialTempo(xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoStageOptions): Promise<MusicXmlTempoResult>
~~~

**Call** `await stageMusicXmlInitialTempo(xml, score, options)`

**Returns** `Promise<MusicXmlTempoResult>`

[Declaration](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L194) · [Operation contract](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Usage example](../../../../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L86)

## stageMusicXmlOstfpRepeat

[JA](../../../../ja/sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) · [ES](../../../../es/sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat)

**When to use**　Apply a reviewed MusicXML repeat to OSTFP.

**What you get**　Record SHA-256 identities for accepted inputs and the output, and return a candidate with its assets intact.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Stage a reviewed OSTFP repeat and rebind the changed Score and companion without changing the assets.

~~~typescript
stageMusicXmlOstfpRepeat(xml: Uint8Array, packageBytes: Uint8Array, mapping: Uint8Array, { planId, accepted, allowOmissions = false, reviewRecordings = false }: MusicXmlOstfpRepeatStageOptions): Promise<MusicXmlOstfpRepeatResult>
~~~

**Call** `await stageMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, accepted, allowOmissions = false, reviewRecordings = false })`

**Returns** `Promise<MusicXmlOstfpRepeatResult>`

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L195) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [Usage example](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L254)

## stageMusicXmlRepeat

[JA](../../../../ja/sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [ES](../../../../es/sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#stagemusicxmlrepeat)

**When to use**　Apply a reviewed MusicXML repeat to Core playback order.

**What you get**　Checks all three inputs and returns a candidate containing the new repeat plan and the original score data.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Stage the accepted repeat plan, checking all three inputs and any proposed formatting omissions.

~~~typescript
stageMusicXmlRepeat(xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, { planId, accepted, allowOmissions = false }: MusicXmlRepeatStageOptions): Promise<MusicXmlRepeatResult>
~~~

**Call** `await stageMusicXmlRepeat(xml, score, mapping, { planId, accepted, allowOmissions = false })`

**Returns** `Promise<MusicXmlRepeatResult>`

[Declaration](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L186) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [Usage example](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L39)

## validateBaselineAudioRenderProjections

[JA](../../../../ja/sdk/reference/typescript/migrate.md#validatebaselineaudiorenderprojections) · [ES](../../../../es/sdk/reference/typescript/migrate.md#validatebaselineaudiorenderprojections) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#validatebaselineaudiorenderprojections)

**When to use**　Reproduce and verify a render projection to 5.4.

**What you get**　Rerun the projection and compare documents and references for a selected render or the whole inspection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Audit declared baseline Render projections with one replay of the supplied draft.

~~~typescript
validateBaselineAudioRenderProjections(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {}): Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>
~~~

**Call** `await validateBaselineAudioRenderProjections(baselineSource, baselineLimits, draftSource, draftLimits, options)`

**Returns** `Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1110) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3894)

## validateDraftAudioRenderMigrations

[JA](../../../../ja/sdk/reference/typescript/migrate.md#validatedraftaudiorendermigrations) · [ES](../../../../es/sdk/reference/typescript/migrate.md#validatedraftaudiorendermigrations) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#validatedraftaudiorendermigrations)

**When to use**　Check that renders migrated from 5.4 still point to the correct assets.

**What you get**　Inspect the whole set or recheck one render against the source project to locate mismatches.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Audit all declared render migration claims with a single bounded read of the source history.

~~~typescript
validateDraftAudioRenderMigrations(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...
~~~

**Call** `await validateDraftAudioRenderMigrations(source, limits, historyLimits)`

**Returns** `Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1407) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4222)

## validateDraftAudioRenderScoreEdits

[JA](../../../../ja/sdk/reference/typescript/migrate.md#validatedraftaudiorenderscoreedits) · [ES](../../../../es/sdk/reference/typescript/migrate.md#validatedraftaudiorenderscoreedits) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#validatedraftaudiorenderscoreedits)

**When to use**　Check render records reissued after editing score metadata.

**What you get**　Verify links back to the pre-edit snapshot, for one target or the whole set.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Audit declared Score metadata render reissues with one bounded read of pre-edit history.

~~~typescript
validateDraftAudioRenderScoreEdits(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...
~~~

**Call** `await validateDraftAudioRenderScoreEdits(source, limits, historyLimits)`

**Returns** `Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1412) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4207)

## verifyBaselineAudioRenderProjection

[JA](../../../../ja/sdk/reference/typescript/migrate.md#verifybaselineaudiorenderprojection) · [ES](../../../../es/sdk/reference/typescript/migrate.md#verifybaselineaudiorenderprojection) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#verifybaselineaudiorenderprojection)

**When to use**　Reproduce and verify a render projection to 5.4.

**What you get**　Rerun the projection and compare documents and references for a selected render or the whole inspection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify a selected baseline Render and all members reproduced by the projection.

~~~typescript
verifyBaselineAudioRenderProjection(baselineSource: Uint8Array, baselineLimits: OstfpLimits, renderId: string, draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {}): Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>
~~~

**Call** `await verifyBaselineAudioRenderProjection(baselineSource, baselineLimits, renderId, draftSource, draftLimits, options)`

**Returns** `Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1100) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1116)

## verifyBaselinePreparedSessionProjection

[JA](../../../../ja/sdk/reference/typescript/migrate.md#verifybaselinepreparedsessionprojection) · [ES](../../../../es/sdk/reference/typescript/migrate.md#verifybaselinepreparedsessionprojection) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#verifybaselinepreparedsessionprojection)

**When to use**　Let another participant verify a session projected for a 5.4 host.

**What you get**　Reissue the state history in version 0.7. Supply the participant list separately to verify the projection.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Reproduce a baseline prepared session using an independently supplied participant roster.

~~~typescript
verifyBaselinePreparedSessionProjection(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, preparedSession: BaselinePreparedSessionProjection, options: Pick<DraftOstfpBaselineProjectionOptions, "maxArchivedEvidenceBytes"> = {}): Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>
~~~

**Call** `await verifyBaselinePreparedSessionProjection(baselineSource, baselineLimits, draftSource, draftLimits, preparedSession, options)`

**Returns** `Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1176) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4183)

## verifyCandidateAudioRenderMigration

[JA](../../../../ja/sdk/reference/typescript/migrate.md#verifycandidateaudiorendermigration) · [ES](../../../../es/sdk/reference/typescript/migrate.md#verifycandidateaudiorendermigration) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#verifycandidateaudiorendermigration)

**When to use**　Verify the provenance of a render migrated to a candidate format.

**What you get**　Repeat migration from historical draft materials and compare the target ZIP byte for byte.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify exact candidate ZIP bytes by replaying a selected archived draft Render migration.

~~~typescript
verifyCandidateAudioRenderMigration(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**Call** `await verifyCandidateAudioRenderMigration(source, limits, historyId, historyLimits)`

**Returns** `Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L745) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3852)

## verifyDraftAudioRenderMigration

[JA](../../../../ja/sdk/reference/typescript/migrate.md#verifydraftaudiorendermigration) · [ES](../../../../es/sdk/reference/typescript/migrate.md#verifydraftaudiorendermigration) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#verifydraftaudiorendermigration)

**When to use**　Check that renders migrated from 5.4 still point to the correct assets.

**What you get**　Inspect the whole set or recheck one render against the source project to locate mismatches.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify one reissue using the checked bindings of both archives and the exact migration transform.

~~~typescript
verifyDraftAudioRenderMigration(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits): Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>
~~~

**Call** `await verifyDraftAudioRenderMigration(draft, renderId, historyLimits)`

**Returns** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1375) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3935)

## verifyDraftAudioRenderScoreEdit

[JA](../../../../ja/sdk/reference/typescript/migrate.md#verifydraftaudiorenderscoreedit) · [ES](../../../../es/sdk/reference/typescript/migrate.md#verifydraftaudiorenderscoreedit) · [ZH](../../../../zh/sdk/reference/typescript/migrate.md#verifydraftaudiorenderscoreedit)

**When to use**　Check render records reissued after editing score metadata.

**What you get**　Verify links back to the pre-edit snapshot, for one target or the whole set.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify a Score metadata render reissue against its bounded pre-edit snapshot.

~~~typescript
verifyDraftAudioRenderScoreEdit(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits): Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>
~~~

**Call** `await verifyDraftAudioRenderScoreEdit(draft, renderId, historyLimits)`

**Returns** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/conversion.ts#L1380) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4105)
