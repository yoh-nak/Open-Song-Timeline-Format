# Python · Read Lite and convert formats

[![English](../../../../../images/nav/lang-en.svg)](migrate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/migrate.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/migrate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/migrate.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/migrate.md)



Read Lite and convert formats

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [append_candidate_history_snapshot](#append_candidate_history_snapshot) | Keep a checkpoint to restore the current project. | Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well. |
| [author_baseline_projection_provenance](#author_baseline_projection_provenance) | Show a third party where a 5.4 projection came from. | Reproduce the projection and create an external report linking it to the source bytes. |
| [author_migrated_generation_context](#author_migrated_generation_context) | Use a migrated song as input to another generation request. | Create a new Context checked against the earlier snapshot. |
| [author_migrated_generation_request](#author_migrated_generation_request) | Issue a generation request for the migrated Context. | Retain the new Request and its link to the earlier request separately. |
| [author_migrated_reproducibility_subject](#author_migrated_reproducibility_subject) | Carry reproducibility records forward after changing a file version. | Keep the old observation in history and issue a new claim marked unverified. |
| [BaselineAudioRenderProjectionValidation](#baselineaudiorenderprojectionvalidation) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [BaselineAudioRenderProjectionVerification](#baselineaudiorenderprojectionverification) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [BaselinePreparedSessionProjection](#baselinepreparedsessionprojection) | Let another participant verify a session projected for a 5.4 host. | Reissue the state history in version 0.7. Supply the participant list separately to verify the projection. |
| [BaselinePreparedSessionProjectionVerification](#baselinepreparedsessionprojectionverification) | Let another participant verify a session projected for a 5.4 host. | Reissue the state history in version 0.7. Supply the participant list separately to verify the projection. |
| [BaselineProjectionProvenance](#baselineprojectionprovenance) | Show a third party where a 5.4 projection came from. | Reproduce the projection and create an external report linking it to the source bytes. |
| [CandidateAudioRenderMigrationVerification](#candidateaudiorendermigrationverification) | Verify the provenance of a render migrated to a candidate format. | Repeat migration from historical draft materials and compare the target ZIP byte for byte. |
| [CandidateOstfpMigration](#candidateostfpmigration) | Migrate a draft score or package to the subsequent candidate format. | Get candidate-format output for the supported subset. Unchanged package members retain their original bytes. |
| [collapse_to_lite](#collapse_to_lite) | Share a regular score as a smaller Lite file. | Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes. |
| [ConversionResult](#conversionresult) | Show a Core-to-Lite conversion outcome in the application | Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals. |
| [convert_core_to_lite](#convert_core_to_lite) | Share a regular score as a smaller Lite file. | Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes. |
| [convert_core_to_lite_result](#convert_core_to_lite_result) | Show a Core-to-Lite conversion outcome in the application | Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals. |
| [convert_lite_to_core](#convert_lite_to_core) | Send a Lite song to another DAW as a Core file. | Identify both source and result, and save the Core bytes. |
| [convert_ostfp_to_lite](#convert_ostfp_to_lite) | Check whether a packaged score can be exchanged as Lite. | Try conversion with explicit wrapper handling and retain the source project's identity. |
| [convert_ostfp_to_lite_result](#convert_ostfp_to_lite_result) | Inspect what an OSTFP-to-Lite conversion cannot retain | Get the conversion outcome and original archive identity. On refusal, distinguish findings in the Manifest from those in the Score. |
| [DraftAudioRenderMigrationDiagnostic](#draftaudiorendermigrationdiagnostic) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [DraftAudioRenderMigrationValidation](#draftaudiorendermigrationvalidation) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [DraftAudioRenderMigrationVerification](#draftaudiorendermigrationverification) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [DraftAudioRenderProvenanceDiagnostic](#draftaudiorenderprovenancediagnostic) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [DraftAudioRenderProvenanceHop](#draftaudiorenderprovenancehop) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [DraftAudioRenderProvenanceInspection](#draftaudiorenderprovenanceinspection) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [DraftAudioRenderProvenanceLimits](#draftaudiorenderprovenancelimits) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [DraftCoreBaselineProjection](#draftcorebaselineprojection) | Send a supported 6.0 score to a DAW that reads 5.4. | Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back. |
| [DraftHistoryProjectInspection](#drafthistoryprojectinspection) | Inspect a 5.4 package saved in project history. | Read the historical ZIP with a separate size bound. |
| [DraftHistorySnapshotInspection](#drafthistorysnapshotinspection) | Reopen a draft project from immediately before an edit. | Select and inspect the desired snapshot. |
| [DraftOstfpBaselineCompanionBlocker](#draftostfpbaselinecompanionblocker) | Check which sidecar documents can be projected to 5.4. | Identify documents that block projection and the reasons. |
| [DraftOstfpBaselineCompanionInspection](#draftostfpbaselinecompanioninspection) | Check which sidecar documents can be projected to 5.4. | Identify documents that block projection and the reasons. |
| [DraftOstfpBaselineProjection](#draftostfpbaselineprojection) | Open a supported production project in a 5.4 application. | Create a 5.4 package with the active member references rebound. |
| [DraftOstfpBlockedCompanion](#draftostfpblockedcompanion) | Retain sidecar documents that a 5.4 projection cannot represent. | Extract those members along with the identity of the original ZIP. |
| [DraftOstfpBlockedCompanionExtraction](#draftostfpblockedcompanionextraction) | Retain sidecar documents that a 5.4 projection cannot represent. | Extract those members along with the identity of the original ZIP. |
| [expand_lite](#expand_lite) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [expand_lite_bytes](#expand_lite_bytes) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [extract_draft_ostfp_baseline_blocked_companions](#extract_draft_ostfp_baseline_blocked_companions) | Retain sidecar documents that a 5.4 projection cannot represent. | Extract those members along with the identity of the original ZIP. |
| [extract_ostfp_migration_evidence](#extract_ostfp_migration_evidence) | Find the evidence that needs reissuing after migration. | Check the source materials, references and assets to extract the evidence recorded in 5.4. |
| [extract_ostfp_migration_review_companions](#extract_ostfp_migration_review_companions) | Keep sidecars that need human review after migration. | Extract the relevant 5.4 members as original bytes before rebinding references. |
| [HistoricalGenerationCandidate](#historicalgenerationcandidate) | Find the previous request and candidate behind a generation Context. | Link the selected past candidate to the evidence for the new Context. |
| [HistoricalGenerationContext](#historicalgenerationcontext) | Find the previous request and candidate behind a generation Context. | Link the selected past candidate to the evidence for the new Context. |
| [HistoricalGenerationRequest](#historicalgenerationrequest) | Find the previous request and candidate behind a generation Context. | Link the selected past candidate to the evidence for the new Context. |
| [inspect_draft_audio_render_provenance](#inspect_draft_audio_render_provenance) | Trace an audio render through several migrations. | Follow provenance within the supplied search bound and inspect the verified steps and diagnostics. |
| [inspect_draft_history_project](#inspect_draft_history_project) | Inspect a 5.4 package saved in project history. | Read the historical ZIP with a separate size bound. |
| [inspect_draft_history_snapshot](#inspect_draft_history_snapshot) | Reopen a draft project from immediately before an edit. | Select and inspect the desired snapshot. |
| [inspect_draft_ostfp_baseline_companions](#inspect_draft_ostfp_baseline_companions) | Check which sidecar documents can be projected to 5.4. | Identify documents that block projection and the reasons. |
| [inspect_migrated_generation_lineage](#inspect_migrated_generation_lineage) | Find the previous request and candidate behind a generation Context. | Link the selected past candidate to the evidence for the new Context. |
| [LiteCollapseError](#litecollapseerror) | Explain which parts of a score cannot be sent as Lite. | Read the unsupported elements and reasons, then decide whether to send the Core score instead. |
| [LiteCollapseIssue](#litecollapseissue) | Explain which parts of a score cannot be sent as Lite. | Read the unsupported elements and reasons, then decide whether to send the Core score instead. |
| [LiteCollapseReason](#litecollapsereason) | Explain which parts of a score cannot be sent as Lite. | Read the unsupported elements and reasons, then decide whether to send the Core score instead. |
| [LiteConversionLocations](#liteconversionlocations) | Send a Lite song to another DAW as a Core file. | Identify both source and result, and save the Core bytes. |
| [LiteCoreConversion](#litecoreconversion) | Send a Lite song to another DAW as a Core file. | Identify both source and result, and save the Core bytes. |
| [LiteExpansion](#liteexpansion) | Use a compact chord chart or melody in an application that reads Core. | Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file. |
| [LiteOmittedSongField](#liteomittedsongfield) | Allow selected song information to be omitted when exchanging Lite. | Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip. |
| [LiteWindowNote](#litewindownote) | Show the notes in the visible bars of a Lite melody. | Get original start and end ticks at 960 PPQ, pitch and any authored velocity. |
| [matches_migration_history_member](#matches_migration_history_member) | Verify that a history file is the recorded original. | Compare the declared identity with the actual bytes. |
| [migrate_core_to_native_draft](#migrate_core_to_native_draft) | Migrate a standalone 5.4 score to a supported 6.0 draft format. | Identify and retain both migrated Core and original 5.4 materials. |
| [migrate_core_with_supplied_resources](#migrate_core_with_supplied_resources) | Upgrade an older score together with locally supplied recordings | Match every resource by ID and recover the converted score with its original relative URIs and the checked files. |
| [migrate_draft_core_to_candidate](#migrate_draft_core_to_candidate) | Migrate a draft score or package to the subsequent candidate format. | Get candidate-format output for the supported subset. Unchanged package members retain their original bytes. |
| [migrate_draft_ostfp_to_candidate](#migrate_draft_ostfp_to_candidate) | Migrate a draft score or package to the subsequent candidate format. | Get candidate-format output for the supported subset. Unchanged package members retain their original bytes. |
| [migrate_ostfp_to_native_draft](#migrate_ostfp_to_native_draft) | Create a draft-format package from a 5.4 project. | Get a migrated ZIP for a supported version and trace it back to its source. |
| [MigratedGenerationContext](#migratedgenerationcontext) | Use a migrated song as input to another generation request. | Create a new Context checked against the earlier snapshot. |
| [MigratedGenerationRequest](#migratedgenerationrequest) | Issue a generation request for the migrated Context. | Retain the new Request and its link to the earlier request separately. |
| [MigratedReproducibilitySubject](#migratedreproducibilitysubject) | Carry reproducibility records forward after changing a file version. | Keep the old observation in history and issue a new claim marked unverified. |
| [MusicXmlInitialTempoPreview](#musicxmlinitialtempopreview) | Review MusicXML opening tempo before importing it into Core | Review playback and printed tempos, both artifact identities, and the locations of omitted elements. |
| [MusicXmlOstfpRepeatPreview](#musicxmlostfprepeatpreview) | Review a MusicXML repeat before importing it into OSTFP | Review the measure mapping, Visit order, affected members and recording ranges when requested. |
| [MusicXmlRepeatPreview](#musicxmlrepeatpreview) | Review a MusicXML repeat before importing it into an existing Core score | Inspect the measure map, Visit order and SHA-256 values of all three inputs. |
| [MusicXmlTempoError](#musicxmltempoerror) | Identify why a MusicXML tempo import failed | Use the code to distinguish invalid inputs, changes after preview, and tempo conflicts. |
| [NativeCoreMigration](#nativecoremigration) | Migrate a standalone 5.4 score to a supported 6.0 draft format. | Identify and retain both migrated Core and original 5.4 materials. |
| [NativeOstfpMigration](#nativeostfpmigration) | Create a draft-format package from a 5.4 project. | Get a migrated ZIP for a supported version and trace it back to its source. |
| [NativeOstfpMigrationPlan](#nativeostfpmigrationplan) | Check whether a 5.4 project meets migration requirements. | Assess eligibility and coverage while preserving the original ZIP. |
| [OstfpGenerationReissuePlan](#ostfpgenerationreissueplan) | Prepare to rebind old generation requests or Context documents after migration. | Review request history and its associated materials to select items for reissue. |
| [OstfpMigrationEvidence](#ostfpmigrationevidence) | Find the evidence that needs reissuing after migration. | Check the source materials, references and assets to extract the evidence recorded in 5.4. |
| [OstfpMigrationEvidenceBinding](#ostfpmigrationevidencebinding) | Find the evidence that needs reissuing after migration. | Check the source materials, references and assets to extract the evidence recorded in 5.4. |
| [OstfpMigrationEvidenceExtraction](#ostfpmigrationevidenceextraction) | Find the evidence that needs reissuing after migration. | Check the source materials, references and assets to extract the evidence recorded in 5.4. |
| [OstfpMigrationEvidenceResource](#ostfpmigrationevidenceresource) | Find the evidence that needs reissuing after migration. | Check the source materials, references and assets to extract the evidence recorded in 5.4. |
| [plan_native_ostfp_migration](#plan_native_ostfp_migration) | Check whether a 5.4 project meets migration requirements. | Assess eligibility and coverage while preserving the original ZIP. |
| [plan_ostfp_generation_reissue](#plan_ostfp_generation_reissue) | Prepare to rebind old generation requests or Context documents after migration. | Review request history and its associated materials to select items for reissue. |
| [preview_musicxml_initial_tempo](#preview_musicxml_initial_tempo) | Review MusicXML opening tempo before importing it into Core | Review playback and printed tempos, both artifact identities, and the locations of omitted elements. |
| [preview_musicxml_ostfp_repeat](#preview_musicxml_ostfp_repeat) | Review a MusicXML repeat before importing it into OSTFP | Review the measure mapping, Visit order, affected members and recording ranges when requested. |
| [preview_musicxml_repeat](#preview_musicxml_repeat) | Review a MusicXML repeat before importing it into an existing Core score | Inspect the measure map, Visit order and SHA-256 values of all three inputs. |
| [project_candidate_core_to_baseline](#project_candidate_core_to_baseline) | Send a supported 6.0 score to a DAW that reads 5.4. | Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back. |
| [project_candidate_ostfp_to_baseline](#project_candidate_ostfp_to_baseline) | Open a supported production project in a 5.4 application. | Create a 5.4 package with the active member references rebound. |
| [project_core_to_lite](#project_core_to_lite) | Allow selected song information to be omitted when exchanging Lite. | Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip. |
| [project_draft_core_to_baseline](#project_draft_core_to_baseline) | Send a supported 6.0 score to a DAW that reads 5.4. | Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back. |
| [project_draft_ostfp_to_baseline](#project_draft_ostfp_to_baseline) | Open a supported production project in a 5.4 application. | Create a 5.4 package with the active member references rebound. |
| [project_ostfp_to_lite](#project_ostfp_to_lite) | Export a score-only project as a Lite chart for the band | Omit only authorized song subtitles, descriptions or language lists and record where they came from. Attached assets or production documents stop the conversion. |
| [project_ostfp_to_score](#project_ostfp_to_score) | Send only a project's score to another app. | Extract the current score and retain the original OSTFP separately. |
| [read_lite_note_window](#read_lite_note_window) | Show the notes in the visible bars of a Lite melody. | Get original start and end ticks at 960 PPQ, pitch and any authored velocity. |
| [restore_candidate_history_snapshot](#restore_candidate_history_snapshot) | Retrieve a project from an earlier edit. | Read the original ZIP bytes stored in the selected history member. |
| [restore_candidate_migration_source](#restore_candidate_migration_source) | Recover the original 5.4 project from a migration result. | Extract the source retained during migration to restore the original file. |
| [restore_draft_history_snapshot](#restore_draft_history_snapshot) | Retrieve a project from an earlier edit. | Read the original ZIP bytes stored in the selected history member. |
| [restore_draft_migration_source](#restore_draft_migration_source) | Recover the original 5.4 project from a migration result. | Extract the source retained during migration to restore the original file. |
| [RestoredDraftMigrationSource](#restoreddraftmigrationsource) | Recover the original 5.4 project from a migration result. | Extract the source retained during migration to restore the original file. |
| [ScoreProjection](#scoreprojection) | Send only a project's score to another app. | Extract the current score and retain the original OSTFP separately. |
| [stage_musicxml_initial_tempo](#stage_musicxml_initial_tempo) | Stage a Core candidate from reviewed MusicXML with its opening tempo | Check both inputs and return a candidate and conversion report according to the omission policy. |
| [stage_musicxml_ostfp_repeat](#stage_musicxml_ostfp_repeat) | Apply a reviewed MusicXML repeat to OSTFP | Record SHA-256 identities for accepted inputs and the output, and return a candidate with its assets intact. |
| [stage_musicxml_repeat](#stage_musicxml_repeat) | Apply a reviewed MusicXML repeat to Core playback order | Checks all three inputs and returns a candidate containing the new repeat plan and the original score data. |
| [validate_baseline_audio_render_projections](#validate_baseline_audio_render_projections) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [validate_draft_audio_render_migrations](#validate_draft_audio_render_migrations) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [validate_draft_audio_render_score_edits](#validate_draft_audio_render_score_edits) | Check render records reissued after editing score metadata. | Verify links back to the pre-edit snapshot, for one target or the whole set. |
| [verify_baseline_audio_render_projection](#verify_baseline_audio_render_projection) | Reproduce and verify a render projection to 5.4. | Rerun the projection and compare documents and references for a selected render or the whole inspection. |
| [verify_baseline_prepared_session_projection](#verify_baseline_prepared_session_projection) | Let another participant verify a session projected for a 5.4 host. | Reissue the state history in version 0.7. Supply the participant list separately to verify the projection. |
| [verify_candidate_audio_render_migration](#verify_candidate_audio_render_migration) | Verify the provenance of a render migrated to a candidate format. | Repeat migration from historical draft materials and compare the target ZIP byte for byte. |
| [verify_draft_audio_render_migration](#verify_draft_audio_render_migration) | Check that renders migrated from 5.4 still point to the correct assets. | Inspect the whole set or recheck one render against the source project to locate mismatches. |
| [verify_draft_audio_render_score_edit](#verify_draft_audio_render_score_edit) | Check render records reissued after editing score metadata. | Verify links back to the pre-edit snapshot, for one target or the whole set. |

## append_candidate_history_snapshot

[JA](../../../../ja/sdk/reference/python/migrate.md#append_candidate_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#append_candidate_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#append_candidate_history_snapshot)

**When to use**　Keep a checkpoint to restore the current project.

**What you get**　Store the input ZIP as named history. Operations that reissue evidence update the corresponding materials as well.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Append the input candidate ZIP itself as a named checkpoint.

~~~python
append_candidate_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str) -> RestoredDraftMigrationSource
~~~

**Call** `append_candidate_history_snapshot(source, limits, history_id, path)`

**Returns** `RestoredDraftMigrationSource`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L484) · [Operation contract](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## author_baseline_projection_provenance

[JA](../../../../ja/sdk/reference/python/migrate.md#author_baseline_projection_provenance) · [ES](../../../../es/sdk/reference/python/migrate.md#author_baseline_projection_provenance) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_baseline_projection_provenance)

**When to use**　Show a third party where a 5.4 projection came from.

**What you get**　Reproduce the projection and create an external report linking it to the source bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Author an external 5.4 exact-byte provenance report after replaying the projection.

~~~python
author_baseline_projection_provenance(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, identifier: str, draft_uri: str, baseline_uri: str, max_document_bytes: int, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> BaselineProjectionProvenance
~~~

**Call** `author_baseline_projection_provenance(baseline_source, baseline_limits, draft_source, draft_limits, identifier=identifier, draft_uri=draft_uri, baseline_uri=baseline_uri, max_document_bytes=max_document_bytes, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**Returns** `BaselineProjectionProvenance`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1764) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_migrated_generation_context

[JA](../../../../ja/sdk/reference/python/migrate.md#author_migrated_generation_context) · [ES](../../../../es/sdk/reference/python/migrate.md#author_migrated_generation_context) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_migrated_generation_context)

**When to use**　Use a migrated song as input to another generation request.

**What you get**　Create a new Context checked against the earlier snapshot.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

Migrate a verified historical musical snapshot and author a new external draft Context.

~~~python
author_migrated_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits, *, source_context_id: str, context_id: str, max_document_bytes: int) -> MigratedGenerationContext
~~~

**Call** `author_migrated_generation_context(source, limits, snapshot_limits, source_context_id=source_context_id, context_id=context_id, max_document_bytes=max_document_bytes)`

**Returns** `MigratedGenerationContext`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L263) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1329)

## author_migrated_generation_request

[JA](../../../../ja/sdk/reference/python/migrate.md#author_migrated_generation_request) · [ES](../../../../es/sdk/reference/python/migrate.md#author_migrated_generation_request) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_migrated_generation_request)

**When to use**　Issue a generation request for the migrated Context.

**What you get**　Retain the new Request and its link to the earlier request separately.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

Author a new request from the verified migrated Context and return lineage separately.

~~~python
author_migrated_generation_request(source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, candidate_id: str, context_role: str, snapshot_limits: OstfpLimits, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> MigratedGenerationRequest
~~~

**Call** `author_migrated_generation_request(source, limits, draft, draft_limits, context, max_document_bytes, candidate_id=candidate_id, context_role=context_role, snapshot_limits=snapshot_limits, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**Returns** `MigratedGenerationRequest`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L352) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1363)

## author_migrated_reproducibility_subject

[JA](../../../../ja/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject) · [ES](../../../../es/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject) · [ZH](../../../../zh/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject)

**When to use**　Carry reproducibility records forward after changing a file version.

**What you get**　Keep the old observation in history and issue a new claim marked unverified.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Preserve baseline observations in history and author an unknown assertion for the migrated subject.

~~~python
author_migrated_reproducibility_subject(source: bytes | bytearray, limits: OstfpLimits, *, document_path: str, claim_id: str, max_document_bytes: int) -> MigratedReproducibilitySubject
~~~

**Call** `author_migrated_reproducibility_subject(source, limits, document_path=document_path, claim_id=claim_id, max_document_bytes=max_document_bytes)`

**Returns** `MigratedReproducibilitySubject`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1327) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1215)

## BaselineAudioRenderProjectionValidation

[JA](../../../../ja/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation) · [ES](../../../../es/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation)

**When to use**　Reproduce and verify a render projection to 5.4.

**What you get**　Rerun the projection and compare documents and references for a selected render or the whole inspection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
BaselineAudioRenderProjectionValidation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `verified: tuple[BaselineAudioRenderProjectionVerification, ...]` | — |
| `diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]` | — |
| `scope: str` | — |

**Used by** [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1642)

## BaselineAudioRenderProjectionVerification

[JA](../../../../ja/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification) · [ES](../../../../es/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification)

**When to use**　Reproduce and verify a render projection to 5.4.

**What you get**　Rerun the projection and compare documents and references for a selected render or the whole inspection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
BaselineAudioRenderProjectionVerification
~~~

**Public members**

| Declaration | Description |
|---|---|
| `render_id: str` | — |
| `source_render_id: str` | — |
| `draft_identity: ArtifactIdentity` | — |
| `baseline_identity: ArtifactIdentity` | — |
| `production_path: str` | — |

**Used by** [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1633)

## BaselinePreparedSessionProjection

[JA](../../../../ja/sdk/reference/python/migrate.md#baselinepreparedsessionprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#baselinepreparedsessionprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselinepreparedsessionprojection)

**When to use**　Let another participant verify a session projected for a 5.4 host.

**What you get**　Reissue the state history in version 0.7. Supply the participant list separately to verify the projection.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~python
BaselinePreparedSessionProjection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `participants: Sequence[dict[str, object]]` | — |
| `max_document_bytes: int` | — |

**Used by** [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) · [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) · [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline) · [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) · [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1492) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## BaselinePreparedSessionProjectionVerification

[JA](../../../../ja/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification) · [ES](../../../../es/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification)

**When to use**　Let another participant verify a session projected for a 5.4 host.

**What you get**　Reissue the state history in version 0.7. Supply the participant list separately to verify the projection.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~python
BaselinePreparedSessionProjectionVerification
~~~

**Public members**

| Declaration | Description |
|---|---|
| `baseline_identity: ArtifactIdentity` | — |
| `draft_identity: ArtifactIdentity` | — |
| `session_identity: ArtifactIdentity` | — |
| `source_session_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |
| `anchor: dict[str, object]` | — |

**Used by** [verify_baseline_prepared_session_projection](migrate.md#verify_baseline_prepared_session_projection)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1731)

## BaselineProjectionProvenance

[JA](../../../../ja/sdk/reference/python/migrate.md#baselineprojectionprovenance) · [ES](../../../../es/sdk/reference/python/migrate.md#baselineprojectionprovenance) · [ZH](../../../../zh/sdk/reference/python/migrate.md#baselineprojectionprovenance)

**When to use**　Show a third party where a 5.4 projection came from.

**What you get**　Reproduce the projection and create an external report linking it to the source bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~python
BaselineProjectionProvenance
~~~

**Public members**

| Declaration | Description |
|---|---|
| `report: ByteSequence` | — |
| `report_identity: ArtifactIdentity` | — |
| `draft_identity: ArtifactIdentity` | — |
| `baseline_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |

**Used by** [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1756)

## CandidateAudioRenderMigrationVerification

[JA](../../../../ja/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification) · [ES](../../../../es/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification)

**When to use**　Verify the provenance of a render migrated to a candidate format.

**What you get**　Repeat migration from historical draft materials and compare the target ZIP byte for byte.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
CandidateAudioRenderMigrationVerification
~~~

**Public members**

| Declaration | Description |
|---|---|
| `source_history_id: str` | — |
| `source_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |

**Used by** [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1294)

## CandidateOstfpMigration

[JA](../../../../ja/sdk/reference/python/migrate.md#candidateostfpmigration) · [ES](../../../../es/sdk/reference/python/migrate.md#candidateostfpmigration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#candidateostfpmigration)

**When to use**　Migrate a draft score or package to the subsequent candidate format.

**What you get**　Get candidate-format output for the supported subset. Unchanged package members retain their original bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
CandidateOstfpMigration
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**Used by** [migrate_draft_ostfp_to_candidate](migrate.md#migrate_draft_ostfp_to_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1172)

## collapse_to_lite

[JA](../../../../ja/sdk/reference/python/migrate.md#collapse_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#collapse_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#collapse_to_lite)

**When to use**　Share a regular score as a smaller Lite file.

**What you get**　Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Collapse a standalone Core JSON value only if re-expansion reproduces it completely.

~~~python
collapse_to_lite(value: object, max_events: int) -> dict[str, object]
~~~

**Call** `collapse_to_lite(value, max_events)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L493) · [Operation contract](../../API_REFERENCE.md#lite-expansion)

## ConversionResult

[JA](../../../../ja/sdk/reference/python/migrate.md#conversionresult) · [ES](../../../../es/sdk/reference/python/migrate.md#conversionresult) · [ZH](../../../../zh/sdk/reference/python/migrate.md#conversionresult)

**When to use**　Show a Core-to-Lite conversion outcome in the application.

**What you get**　Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Outcome of a scoped conversion and its operation-specific report.

~~~python
ConversionResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `status: Literal['complete', 'partial', 'rejected']` | — |
| `candidate: ByteSequence \| None` | — |
| `report: dict[str, object]` | — |

**Used by** [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) · [stage_musicxml_initial_tempo](migrate.md#stage_musicxml_initial_tempo) · [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) · [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L682) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## convert_core_to_lite

[JA](../../../../ja/sdk/reference/python/migrate.md#convert_core_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_core_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_core_to_lite)

**When to use**　Share a regular score as a smaller Lite file.

**What you get**　Get Lite when expansion can recover the original logical content. Choose the entry point for a Core value or serialized bytes.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Convert standalone Core bytes to Lite after exact logical round-trip validation.

~~~python
convert_core_to_lite(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**Call** `convert_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, locations=locations)`

**Returns** `LiteCoreConversion`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L53) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L3956)

## convert_core_to_lite_result

[JA](../../../../ja/sdk/reference/python/migrate.md#convert_core_to_lite_result) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_core_to_lite_result) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_core_to_lite_result)

**When to use**　Show a Core-to-Lite conversion outcome in the application.

**What you get**　Distinguish complete conversion, partial conversion with authorized omissions and rejection. Use the existing report to locate losses and refusals.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Return the Lite candidate or the structural refusal report for a Core score.

~~~python
convert_core_to_lite_result(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, locations: LiteConversionLocations, *, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None=None) -> ConversionResult
~~~

**Call** `convert_core_to_lite_result(source, max_input_bytes, max_output_bytes, max_events, locations, omit_song_fields=omit_song_fields)`

**Returns** `ConversionResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L690) · [Operation contract](../../API_REFERENCE.md#handle-a-core-to-lite-result) · [Usage example](../../../../../../examples/sdk/lite-projection/result.py#L25)

## convert_lite_to_core

[JA](../../../../ja/sdk/reference/python/migrate.md#convert_lite_to_core) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_lite_to_core) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_lite_to_core)

**When to use**　Send a Lite song to another DAW as a Core file.

**What you get**　Identify both source and result, and save the Core bytes.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Serialize a Lite expansion and identify both exact artifacts.

~~~python
convert_lite_to_core(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**Call** `convert_lite_to_core(source, max_input_bytes, max_output_bytes, max_events, locations=locations)`

**Returns** `LiteCoreConversion`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L42) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../examples/sdk/workshop/arrange.py#L27)

## convert_ostfp_to_lite

[JA](../../../../ja/sdk/reference/python/migrate.md#convert_ostfp_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_ostfp_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_ostfp_to_lite)

**When to use**　Check whether a packaged score can be exchanged as Lite.

**What you get**　Try conversion with explicit wrapper handling and retain the source project's identity.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [OSTFP](../../../../../OVERVIEW.md#project)

Pass None to retain the project identity, or explicitly identify a dispensable wrapper.

~~~python
convert_ostfp_to_lite(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**Call** `convert_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, locations=locations)`

**Returns** `LiteCoreConversion`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L123) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4111)

## convert_ostfp_to_lite_result

[JA](../../../../ja/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) · [ZH](../../../../zh/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result)

**When to use**　Inspect what an OSTFP-to-Lite conversion cannot retain.

**What you get**　Get the conversion outcome and original archive identity. On refusal, distinguish findings in the Manifest from those in the Score.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Return a Lite candidate or the structural refusal report for a project archive.

~~~python
convert_ostfp_to_lite_result(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int, locations: LiteConversionLocations, *, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None=None) -> ConversionResult
~~~

**Call** `convert_ostfp_to_lite_result(source, limits, wrapper_project_id, max_output_bytes, max_events, locations, omit_song_fields=omit_song_fields)`

**Returns** `ConversionResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L704) · [Operation contract](../../API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [Usage example](../../../../../../examples/sdk/lite-projection/result.py#L39)

## DraftAudioRenderMigrationDiagnostic

[JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic)

**When to use**　Check that renders migrated from 5.4 still point to the correct assets.

**What you get**　Inspect the whole set or recheck one render against the source project to locate mismatches.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftAudioRenderMigrationDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L565)

## DraftAudioRenderMigrationValidation

[JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation)

**When to use**　Check that renders migrated from 5.4 still point to the correct assets.

**What you get**　Inspect the whole set or recheck one render against the source project to locate mismatches.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftAudioRenderMigrationValidation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `verified: tuple[DraftAudioRenderMigrationVerification, ...]` | — |
| `diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]` | — |
| `scope: str` | — |

**Used by** [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) · [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L573)

## DraftAudioRenderMigrationVerification

[JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorendermigrationverification) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorendermigrationverification) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorendermigrationverification)

**When to use**　Check that renders migrated from 5.4 still point to the correct assets.

**What you get**　Inspect the whole set or recheck one render against the source project to locate mismatches.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftAudioRenderMigrationVerification
~~~

**Public members**

| Declaration | Description |
|---|---|
| `render_id: str` | — |
| `original_render_id: str` | — |
| `source_history_id: str` | — |
| `production_path: str` | — |
| `history_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |

**Used by** [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) · [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L533)

## DraftAudioRenderProvenanceDiagnostic

[JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic)

**When to use**　Trace an audio render through several migrations.

**What you get**　Follow provenance within the supplied search bound and inspect the verified steps and diagnostics.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftAudioRenderProvenanceDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `hop_index: int` | — |
| `render_id: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L813)

## DraftAudioRenderProvenanceHop

[JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop)

**When to use**　Trace an audio render through several migrations.

**What you get**　Follow provenance within the supplied search bound and inspect the verified steps and diagnostics.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftAudioRenderProvenanceHop
~~~

**Public members**

| Declaration | Description |
|---|---|
| `kind: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L808)

## DraftAudioRenderProvenanceInspection

[JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection)

**When to use**　Trace an audio render through several migrations.

**What you get**　Follow provenance within the supplied search bound and inspect the verified steps and diagnostics.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftAudioRenderProvenanceInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `status: str` | — |
| `hops: tuple[DraftAudioRenderProvenanceHop, ...]` | — |
| `render_id: str` | — |
| `history_archive_bytes: int` | — |
| `history_expanded_bytes: int` | — |
| `diagnostic: DraftAudioRenderProvenanceDiagnostic \| None` | — |

**Used by** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L819)

## DraftAudioRenderProvenanceLimits

[JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits)

**When to use**　Trace an audio render through several migrations.

**What you get**　Follow provenance within the supplied search bound and inspect the verified steps and diagnostics.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftAudioRenderProvenanceLimits
~~~

**Public members**

| Declaration | Description |
|---|---|
| `history_limits: OstfpLimits` | — |
| `max_hops: int` | — |
| `max_total_archive_bytes: int` | — |
| `max_total_expanded_bytes: int` | — |

**Used by** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L800)

## DraftCoreBaselineProjection

[JA](../../../../ja/sdk/reference/python/migrate.md#draftcorebaselineprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftcorebaselineprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftcorebaselineprojection)

**When to use**　Send a supported 6.0 score to a DAW that reads 5.4.

**What you get**　Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
DraftCoreBaselineProjection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: CoreInspection` | — |

**Used by** [project_candidate_core_to_baseline](migrate.md#project_candidate_core_to_baseline) · [project_draft_core_to_baseline](migrate.md#project_draft_core_to_baseline)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1006)

## DraftHistoryProjectInspection

[JA](../../../../ja/sdk/reference/python/migrate.md#drafthistoryprojectinspection) · [ES](../../../../es/sdk/reference/python/migrate.md#drafthistoryprojectinspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#drafthistoryprojectinspection)

**When to use**　Inspect a 5.4 package saved in project history.

**What you get**　Read the historical ZIP with a separate size bound.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftHistoryProjectInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `entry: NativeHistoryEntry` | — |
| `project: OstfpMigrationSource` | — |
| `evidence_profiles: tuple[MigrationProfileDeclaration, ...]` | — |

**Used by** [inspect_draft_history_project](migrate.md#inspect_draft_history_project)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L410)

## DraftHistorySnapshotInspection

[JA](../../../../ja/sdk/reference/python/migrate.md#drafthistorysnapshotinspection) · [ES](../../../../es/sdk/reference/python/migrate.md#drafthistorysnapshotinspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#drafthistorysnapshotinspection)

**When to use**　Reopen a draft project from immediately before an edit.

**What you get**　Select and inspect the desired snapshot.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftHistorySnapshotInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `entry: NativeHistoryEntry` | — |
| `project: OstfpInspection` | — |

**Used by** [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L461)

## DraftOstfpBaselineCompanionBlocker

[JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker)

**When to use**　Check which sidecar documents can be projected to 5.4.

**What you get**　Identify documents that block projection and the reasons.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftOstfpBaselineCompanionBlocker
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: str` | — |
| `path: str` | — |
| `role: str` | — |
| `version: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

**Used by** [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1380)

## DraftOstfpBaselineCompanionInspection

[JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection)

**When to use**　Check which sidecar documents can be projected to 5.4.

**What you get**　Identify documents that block projection and the reasons.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftOstfpBaselineCompanionInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `blockers: tuple[DraftOstfpBaselineCompanionBlocker, ...]` | — |
| `scope: str` | — |

**Used by** [inspect_draft_ostfp_baseline_companions](migrate.md#inspect_draft_ostfp_baseline_companions)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1390)

## DraftOstfpBaselineProjection

[JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpbaselineprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpbaselineprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpbaselineprojection)

**When to use**　Open a supported production project in a 5.4 application.

**What you get**　Create a 5.4 package with the active member references rebound.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftOstfpBaselineProjection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |
| `omitted_history_ids: tuple[str, ...]` | — |
| `prepared_session: BaselinePreparedSession \| None` | — |
| `archived_evidence: tuple['DraftOstfpBlockedCompanion', ...]` | — |

**Used by** [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) · [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1368)

## DraftOstfpBlockedCompanion

[JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpblockedcompanion) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpblockedcompanion) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpblockedcompanion)

**When to use**　Retain sidecar documents that a 5.4 projection cannot represent.

**What you get**　Extract those members along with the identity of the original ZIP.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftOstfpBlockedCompanion
~~~

**Public members**

| Declaration | Description |
|---|---|
| `blocker: _CompanionBlocker` | — |
| `bytes: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1432)

## DraftOstfpBlockedCompanionExtraction

[JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction) · [ZH](../../../../zh/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction)

**When to use**　Retain sidecar documents that a 5.4 projection cannot represent.

**What you get**　Extract those members along with the identity of the original ZIP.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftOstfpBlockedCompanionExtraction
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `entries: tuple[DraftOstfpBlockedCompanion[_CompanionBlocker], ...]` | — |
| `extracted_bytes: int` | — |
| `scope: str` | — |

**Used by** [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [extract_ostfp_migration_review_companions](migrate.md#extract_ostfp_migration_review_companions)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1439)

## expand_lite

[JA](../../../../ja/sdk/reference/python/migrate.md#expand_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#expand_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#expand_lite)

**When to use**　Use a Lite song written as bars and chord names as a full score.

**What you get**　Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

![4 bar chord progression is placed on the score tick.](../../../../../../sdk/reference/music/chord-chart.svg)

Expanding four Lite bars into Core gives one bar each of Am, F, C and G. Each chord lasts 3840 ticks. Use its start and duration to place the chord name over the score.

Expand a JSON logical value under a caller-selected output event limit.

~~~python
expand_lite(value: object, max_events: int) -> dict[str, object]
~~~

**Call** `expand_lite(value, max_events)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L355) · [Operation contract](../../API_REFERENCE.md#lite-expansion)

## expand_lite_bytes

[JA](../../../../ja/sdk/reference/python/migrate.md#expand_lite_bytes) · [ES](../../../../es/sdk/reference/python/migrate.md#expand_lite_bytes) · [ZH](../../../../zh/sdk/reference/python/migrate.md#expand_lite_bytes)

**When to use**　Use a Lite song written as bars and chord names as a full score.

**What you get**　Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Expand bounded Lite UTF-8 bytes while retaining the exact original artifact.

~~~python
expand_lite_bytes(source: bytes | bytearray, max_byte_length: int, max_events: int) -> LiteExpansion
~~~

**Call** `expand_lite_bytes(source, max_byte_length, max_events)`

**Returns** `LiteExpansion`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L21) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../examples/sdk/first-chart/chart.py#L11)

## extract_draft_ostfp_baseline_blocked_companions

[JA](../../../../ja/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [ES](../../../../es/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [ZH](../../../../zh/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions)

**When to use**　Retain sidecar documents that a 5.4 projection cannot represent.

**What you get**　Extract those members along with the identity of the original ZIP.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Preserve blocked companion bytes alongside their exact source ZIP identity.

~~~python
extract_draft_ostfp_baseline_blocked_companions(source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int) -> DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]
~~~

**Call** `extract_draft_ostfp_baseline_blocked_companions(source, limits, max_extracted_bytes)`

**Returns** `DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1447) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## extract_ostfp_migration_evidence

[JA](../../../../ja/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence) · [ES](../../../../es/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence) · [ZH](../../../../zh/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence)

**When to use**　Find the evidence that needs reissuing after migration.

**What you get**　Check the source materials, references and assets to extract the evidence recorded in 5.4.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

Read exact baseline evidence members requiring explicit reissue for draft migration.

~~~python
extract_ostfp_migration_evidence(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationEvidenceExtraction
~~~

**Call** `extract_ostfp_migration_evidence(source, limits)`

**Returns** `OstfpMigrationEvidenceExtraction`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L107) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1193)

## extract_ostfp_migration_review_companions

[JA](../../../../ja/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions) · [ES](../../../../es/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions) · [ZH](../../../../zh/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions)

**When to use**　Keep sidecars that need human review after migration.

**What you get**　Extract the relevant 5.4 members as original bytes before rebinding references.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Extract exact baseline members that need review before draft rebinding.

~~~python
extract_ostfp_migration_review_companions(source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int) -> DraftOstfpBlockedCompanionExtraction[MigrationBlocker]
~~~

**Call** `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)`

**Returns** `DraftOstfpBlockedCompanionExtraction[MigrationBlocker]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1457) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L3211)

## HistoricalGenerationCandidate

[JA](../../../../ja/sdk/reference/python/migrate.md#historicalgenerationcandidate) · [ES](../../../../es/sdk/reference/python/migrate.md#historicalgenerationcandidate) · [ZH](../../../../zh/sdk/reference/python/migrate.md#historicalgenerationcandidate)

**When to use**　Find the previous request and candidate behind a generation Context.

**What you get**　Link the selected past candidate to the evidence for the new Context.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

~~~python
HistoricalGenerationCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `document_path: str` | — |
| `candidate_id: str` | — |
| `request_id: str \| None` | — |
| `base: HistoricalGenerationContext \| None` | — |
| `output: HistoricalGenerationContext \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L156)

## HistoricalGenerationContext

[JA](../../../../ja/sdk/reference/python/migrate.md#historicalgenerationcontext) · [ES](../../../../es/sdk/reference/python/migrate.md#historicalgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/migrate.md#historicalgenerationcontext)

**When to use**　Find the previous request and candidate behind a generation Context.

**What you get**　Link the selected past candidate to the evidence for the new Context.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

~~~python
HistoricalGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `document_path: str` | — |
| `context_id: str` | — |
| `was_active: bool` | — |
| `project_resource_id: str` | — |
| `snapshot_identity: ArtifactIdentity \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L138)

## HistoricalGenerationRequest

[JA](../../../../ja/sdk/reference/python/migrate.md#historicalgenerationrequest) · [ES](../../../../es/sdk/reference/python/migrate.md#historicalgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/migrate.md#historicalgenerationrequest)

**When to use**　Find the previous request and candidate behind a generation Context.

**What you get**　Link the selected past candidate to the evidence for the new Context.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

~~~python
HistoricalGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `document_path: str` | — |
| `request_id: str` | — |
| `base: HistoricalGenerationContext \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L148)

## inspect_draft_audio_render_provenance

[JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance)

**When to use**　Trace an audio render through several migrations.

**What you get**　Follow provenance within the supplied search bound and inspect the verified steps and diagnostics.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Follow one render's declared chain under independent and cumulative history limits.

~~~python
inspect_draft_audio_render_provenance(draft: OstfpInspection, render_id: str, limits: DraftAudioRenderProvenanceLimits) -> DraftAudioRenderProvenanceInspection
~~~

**Call** `inspect_draft_audio_render_provenance(draft, render_id, limits)`

**Returns** `DraftAudioRenderProvenanceInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L828) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_history_project

[JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_history_project) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_history_project) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_history_project)

**When to use**　Inspect a 5.4 package saved in project history.

**What you get**　Read the historical ZIP with a separate size bound.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Explicitly open one historical baseline project under independent ZIP limits.

~~~python
inspect_draft_history_project(draft: OstfpInspection, history_id: str, limits: OstfpLimits) -> DraftHistoryProjectInspection
~~~

**Call** `inspect_draft_history_project(draft, history_id, limits)`

**Returns** `DraftHistoryProjectInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L416) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_history_snapshot

[JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_history_snapshot)

**When to use**　Reopen a draft project from immediately before an edit.

**What you get**　Select and inspect the desired snapshot.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Explicitly open one recorded pre-edit draft project under independent ZIP limits.

~~~python
inspect_draft_history_snapshot(draft: OstfpInspection, history_id: str, limits: OstfpLimits) -> DraftHistorySnapshotInspection
~~~

**Call** `inspect_draft_history_snapshot(draft, history_id, limits)`

**Returns** `DraftHistorySnapshotInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L466) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_ostfp_baseline_companions

[JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions)

**When to use**　Check which sidecar documents can be projected to 5.4.

**What you get**　Identify documents that block projection and the reasons.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Inspect companion compatibility without constructing a baseline package.

~~~python
inspect_draft_ostfp_baseline_companions(source: bytes | bytearray, limits: OstfpLimits) -> DraftOstfpBaselineCompanionInspection
~~~

**Call** `inspect_draft_ostfp_baseline_companions(source, limits)`

**Returns** `DraftOstfpBaselineCompanionInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1421) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## inspect_migrated_generation_lineage

[JA](../../../../ja/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage) · [ZH](../../../../zh/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage)

**When to use**　Find the previous request and candidate behind a generation Context.

**What you get**　Link the selected past candidate to the evidence for the new Context.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

Associate fresh draft Context evidence with one explicitly selected historical candidate.

~~~python
inspect_migrated_generation_lineage(source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits, context: bytes | bytearray, max_context_bytes: int, *, candidate_id: str, context_role: str, snapshot_limits: OstfpLimits) -> dict[str, object]
~~~

**Call** `inspect_migrated_generation_lineage(source, limits, draft, draft_limits, context, max_context_bytes, candidate_id=candidate_id, context_role=context_role, snapshot_limits=snapshot_limits)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L289) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1341)

## LiteCollapseError

[JA](../../../../ja/sdk/reference/python/migrate.md#litecollapseerror) · [ES](../../../../es/sdk/reference/python/migrate.md#litecollapseerror) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecollapseerror)

**When to use**　Explain which parts of a score cannot be sent as Lite.

**What you get**　Read the unsupported elements and reasons, then decide whether to send the Core score instead.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite)

~~~python
LiteCollapseError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, pointer: str, reason: LiteCollapseReason, document_path: str \| None=None, issues: tuple[LiteCollapseIssue, ...] \| None=None, truncated: bool=False) -> None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L472) · [Operation contract](../../API_REFERENCE.md#lite-expansion)

## LiteCollapseIssue

[JA](../../../../ja/sdk/reference/python/migrate.md#litecollapseissue) · [ES](../../../../es/sdk/reference/python/migrate.md#litecollapseissue) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecollapseissue)

**When to use**　Explain which parts of a score cannot be sent as Lite.

**What you get**　Read the unsupported elements and reasons, then decide whether to send the Core score instead.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite)

~~~python
LiteCollapseIssue
~~~

**Public members**

| Declaration | Description |
|---|---|
| `pointer: str` | — |
| `reason: LiteCollapseReason` | — |
| `document_path: str \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L463)

## LiteCollapseReason

[JA](../../../../ja/sdk/reference/python/migrate.md#litecollapsereason) · [ES](../../../../es/sdk/reference/python/migrate.md#litecollapsereason) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecollapsereason)

**When to use**　Explain which parts of a score cannot be sent as Lite.

**What you get**　Read the unsupported elements and reasons, then decide whether to send the Core score instead.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite)

~~~python
LiteCollapseReason = Literal['outside-subset', 'source-member', 'missing-member', 'array-length', 'different-value']
~~~

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L459)

## LiteConversionLocations

[JA](../../../../ja/sdk/reference/python/migrate.md#liteconversionlocations) · [ES](../../../../es/sdk/reference/python/migrate.md#liteconversionlocations) · [ZH](../../../../zh/sdk/reference/python/migrate.md#liteconversionlocations)

**When to use**　Send a Lite song to another DAW as a Core file.

**What you get**　Identify both source and result, and save the Core bytes.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

~~~python
LiteConversionLocations
~~~

**Public members**

| Declaration | Description |
|---|---|
| `source_uri: str` | — |
| `output_uri: str` | — |

**Used by** [convert_core_to_lite](migrate.md#convert_core_to_lite) · [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_lite_to_core](migrate.md#convert_lite_to_core) · [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L28) · [Operation contract](../../API_REFERENCE.md#lite-expansion)

## LiteCoreConversion

[JA](../../../../ja/sdk/reference/python/migrate.md#litecoreconversion) · [ES](../../../../es/sdk/reference/python/migrate.md#litecoreconversion) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litecoreconversion)

**When to use**　Send a Lite song to another DAW as a Core file.

**What you get**　Identify both source and result, and save the Core bytes.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

~~~python
LiteCoreConversion
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `source_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |
| `report: dict[str, object] \| None` | — |

**Used by** [convert_core_to_lite](migrate.md#convert_core_to_lite) · [convert_lite_to_core](migrate.md#convert_lite_to_core) · [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) · [project_core_to_lite](migrate.md#project_core_to_lite) · [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L34)

## LiteExpansion

[JA](../../../../ja/sdk/reference/python/migrate.md#liteexpansion) · [ES](../../../../es/sdk/reference/python/migrate.md#liteexpansion) · [ZH](../../../../zh/sdk/reference/python/migrate.md#liteexpansion)

**When to use**　Use a Lite song written as bars and chord names as a full score.

**What you get**　Get a Core score with bars and chords expanded into tick intervals. The byte-input operation also retains the original Lite file.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

~~~python
LiteExpansion
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `core: dict[str, object]` | — |

**Used by** [expand_lite_bytes](migrate.md#expand_lite_bytes)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L16)

## LiteOmittedSongField

[JA](../../../../ja/sdk/reference/python/migrate.md#liteomittedsongfield) · [ES](../../../../es/sdk/reference/python/migrate.md#liteomittedsongfield) · [ZH](../../../../zh/sdk/reference/python/migrate.md#liteomittedsongfield)

**When to use**　Allow selected song information to be omitted when exchanging Lite.

**What you get**　Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

~~~python
LiteOmittedSongField = Literal['subtitle', 'description', 'languages']
~~~

**Used by** [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) · [project_core_to_lite](migrate.md#project_core_to_lite) · [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L65)

## LiteWindowNote

[JA](../../../../ja/sdk/reference/python/migrate.md#litewindownote) · [ES](../../../../es/sdk/reference/python/migrate.md#litewindownote) · [ZH](../../../../zh/sdk/reference/python/migrate.md#litewindownote)

**When to use**　Read just the melody notes overlapping the displayed bars of a Lite score.

**What you get**　Get original start and end ticks at 960 PPQ, pitch and any authored velocity.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite)

~~~python
LiteWindowNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `pitch: int` | — |
| `velocity: int \| None` | — |

**Used by** [read_lite_note_window](migrate.md#read_lite_note_window)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L8)

## matches_migration_history_member

[JA](../../../../ja/sdk/reference/python/migrate.md#matches_migration_history_member) · [ES](../../../../es/sdk/reference/python/migrate.md#matches_migration_history_member) · [ZH](../../../../zh/sdk/reference/python/migrate.md#matches_migration_history_member)

**When to use**　Verify that a history file is the recorded original.

**What you get**　Compare the declared identity with the actual bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Compare an already bounded history member to its declared exact identity.

~~~python
matches_migration_history_member(member: ByteSequence, expected: ArtifactIdentity) -> bool
~~~

**Call** `matches_migration_history_member(member, expected)`

**Returns** `bool`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L403) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## migrate_core_to_native_draft

[JA](../../../../ja/sdk/reference/python/migrate.md#migrate_core_to_native_draft) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_core_to_native_draft) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_core_to_native_draft)

**When to use**　Migrate a standalone 5.4 score to a supported 6.0 draft format.

**What you get**　Identify and retain both migrated Core and original 5.4 materials.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Migrate standalone 5.4 Core and return both exact artifacts.

~~~python
migrate_core_to_native_draft(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration
~~~

**Call** `migrate_core_to_native_draft(source, max_byte_length)`

**Returns** `NativeCoreMigration`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L962) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/workshop/arrange.py#L28)

## migrate_core_with_supplied_resources

[JA](../../../../ja/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources)

**When to use**　Upgrade an older score together with locally supplied recordings

**What you get**　Match every resource by ID and recover the converted score with its original relative URIs and the checked files.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Compare two WAV files of the same length](../../../../../images/workshop/recording-identity.svg)

Both Daybreak takes run for 15 seconds. The fourth bar differs, and only the original matches the saved digest.

Migrate a standalone 5.4 score to 6.0 with host-selected bytes for every declared resource.

~~~python
migrate_core_with_supplied_resources(source: bytes | bytearray, supplied_resources: dict[str, bytes | bytearray], max_score_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**Call** `migrate_core_with_supplied_resources(source, supplied_resources, max_score_bytes, max_resource_bytes, max_total_resource_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L916) · [Operation contract](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Usage example](../../../../../../examples/sdk/workshop/upgrade-with-media.py#L9)

## migrate_draft_core_to_candidate

[JA](../../../../ja/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate)

**When to use**　Migrate a draft score or package to the subsequent candidate format.

**What you get**　Get candidate-format output for the supported subset. Unchanged package members retain their original bytes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Convert a standalone draft Core in the verified baseline-compatible subset.

~~~python
migrate_draft_core_to_candidate(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration
~~~

**Call** `migrate_draft_core_to_candidate(source, max_byte_length)`

**Returns** `NativeCoreMigration`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L990) · [Operation contract](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Usage example](../../../../../../examples/sdk/workshop/arrange.py#L29)

## migrate_draft_ostfp_to_candidate

[JA](../../../../ja/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate)

**When to use**　Migrate a draft score or package to the subsequent candidate format.

**What you get**　Get candidate-format output for the supported subset. Unchanged package members retain their original bytes.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Convert a scoped draft OSTFP, retaining its original ZIP and unchanged member bytes.

~~~python
migrate_draft_ostfp_to_candidate(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool=False) -> CandidateOstfpMigration
~~~

**Call** `migrate_draft_ostfp_to_candidate(source, limits, reissue_audio_renders=reissue_audio_renders)`

**Returns** `CandidateOstfpMigration`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1180) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../examples/sdk/compare-high-pass-biquad.py#L77)

## migrate_ostfp_to_native_draft

[JA](../../../../ja/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft)

**When to use**　Create a draft-format package from a 5.4 project.

**What you get**　Get a migrated ZIP for a supported version and trace it back to its source.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Write and re-open the draft-1 migration of an eligible baseline package.

~~~python
migrate_ostfp_to_native_draft(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool=False, archive_reproducibility_path: str | None=None, archive_generation_path: str | None=None, archive_optional_supplement_path: str | None=None) -> NativeOstfpMigration
~~~

**Call** `migrate_ostfp_to_native_draft(source, limits, reissue_audio_renders=reissue_audio_renders, archive_reproducibility_path=archive_reproducibility_path, archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)`

**Returns** `NativeOstfpMigration`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1088) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/compare-high-pass-biquad.py#L76)

## MigratedGenerationContext

[JA](../../../../ja/sdk/reference/python/migrate.md#migratedgenerationcontext) · [ES](../../../../es/sdk/reference/python/migrate.md#migratedgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migratedgenerationcontext)

**When to use**　Use a migrated song as input to another generation request.

**What you get**　Create a new Context checked against the earlier snapshot.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

~~~python
MigratedGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `historical: HistoricalGenerationContext` | — |
| `migration: 'NativeOstfpMigration'` | — |
| `context: ByteSequence` | — |
| `context_identity: ArtifactIdentity` | — |

**Used by** [author_migrated_generation_context](migrate.md#author_migrated_generation_context)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L256)

## MigratedGenerationRequest

[JA](../../../../ja/sdk/reference/python/migrate.md#migratedgenerationrequest) · [ES](../../../../es/sdk/reference/python/migrate.md#migratedgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migratedgenerationrequest)

**When to use**　Issue a generation request for the migrated Context.

**What you get**　Retain the new Request and its link to the earlier request separately.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

~~~python
MigratedGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `lineage: dict[str, object]` | — |
| `binding: dict[str, object]` | — |
| `request: ByteSequence` | — |
| `request_identity: ArtifactIdentity` | — |

**Used by** [author_migrated_generation_request](migrate.md#author_migrated_generation_request)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L345)

## MigratedReproducibilitySubject

[JA](../../../../ja/sdk/reference/python/migrate.md#migratedreproducibilitysubject) · [ES](../../../../es/sdk/reference/python/migrate.md#migratedreproducibilitysubject) · [ZH](../../../../zh/sdk/reference/python/migrate.md#migratedreproducibilitysubject)

**When to use**　Carry reproducibility records forward after changing a file version.

**What you get**　Keep the old observation in history and issue a new claim marked unverified.

**Relevant part of OSTF**　[Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~python
MigratedReproducibilitySubject
~~~

**Public members**

| Declaration | Description |
|---|---|
| `migration: NativeOstfpMigration` | — |
| `evidence: ByteSequence` | — |
| `evidence_identity: ArtifactIdentity` | — |
| `historical_document_identity: ArtifactIdentity` | — |

**Used by** [author_migrated_reproducibility_subject](migrate.md#author_migrated_reproducibility_subject)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1320)

## MusicXmlInitialTempoPreview

[JA](../../../../ja/sdk/reference/python/migrate.md#musicxmlinitialtempopreview) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmlinitialtempopreview) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmlinitialtempopreview)

**When to use**　Review MusicXML opening tempo before importing it into Core.

**What you get**　Review playback and printed tempos, both artifact identities, and the locations of omitted elements.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Review data and exact identities for the two opening tempo inputs.

~~~python
MusicXmlInitialTempoPreview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `baseSha256: str` | — |
| `sourceSha256: str` | — |
| `source: dict[str, object]` | — |
| `diagnostics: list[dict[str, object]]` | — |
| `playback: dict[str, object]` | — |
| `notation: dict[str, object]` | — |

**Used by** [preview_musicxml_initial_tempo](migrate.md#preview_musicxml_initial_tempo)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L20)

## MusicXmlOstfpRepeatPreview

[JA](../../../../ja/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview)

**When to use**　Review a MusicXML repeat before importing it into OSTFP.

**What you get**　Review the measure mapping, Visit order, affected members and recording ranges when requested.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Review a finite plan, its archive and the recorded audio it will visit.

~~~python
MusicXmlOstfpRepeatPreview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `kind: Literal['MusicXMLRepeatPackagePreview']` | — |
| `packageSha256: str` | — |
| `changedMembers: list[str]` | — |
| `recordingReview: NotRequired[dict[str, list[dict[str, object]]]]` | — |

**Used by** [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) · [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L21)

## MusicXmlRepeatPreview

[JA](../../../../ja/sdk/reference/python/migrate.md#musicxmlrepeatpreview) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmlrepeatpreview) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmlrepeatpreview)

**When to use**　Review a MusicXML repeat before importing it into an existing Core score.

**What you get**　Inspect the measure map, Visit order and SHA-256 values of all three inputs.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Review a proposed finite plan and the exact XML, Core and mapping inputs.

~~~python
MusicXmlRepeatPreview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `kind: Literal['MusicXMLRepeatImportPreview']` | — |

**Used by** [preview_musicxml_repeat](migrate.md#preview_musicxml_repeat) · [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L31) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXmlTempoError

[JA](../../../../ja/sdk/reference/python/migrate.md#musicxmltempoerror) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmltempoerror) · [ZH](../../../../zh/sdk/reference/python/migrate.md#musicxmltempoerror)

**When to use**　Identify why a MusicXML tempo import failed.

**What you get**　Use the code to distinguish invalid inputs, changes after preview, and tempo conflicts.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

A diagnostic from the bounded MusicXML opening tempo operation.

~~~python
MusicXmlTempoError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: str` | — |
| `__init__(self, code: str, message: str) -> None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musicxml.py#L18) · [Operation contract](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## NativeCoreMigration

[JA](../../../../ja/sdk/reference/python/migrate.md#nativecoremigration) · [ES](../../../../es/sdk/reference/python/migrate.md#nativecoremigration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#nativecoremigration)

**When to use**　Migrate a standalone 5.4 score to a supported 6.0 draft format.

**What you get**　Identify and retain both migrated Core and original 5.4 materials.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
NativeCoreMigration
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: CoreInspection` | — |

**Used by** [migrate_core_to_native_draft](migrate.md#migrate_core_to_native_draft) · [migrate_draft_core_to_candidate](migrate.md#migrate_draft_core_to_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L908)

## NativeOstfpMigration

[JA](../../../../ja/sdk/reference/python/migrate.md#nativeostfpmigration) · [ES](../../../../es/sdk/reference/python/migrate.md#nativeostfpmigration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#nativeostfpmigration)

**When to use**　Create a draft-format package from a 5.4 project.

**What you get**　Get a migrated ZIP for a supported version and trace it back to its source.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
NativeOstfpMigration
~~~

**Public members**

| Declaration | Description |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**Used by** [migrate_ostfp_to_native_draft](migrate.md#migrate_ostfp_to_native_draft)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1048)

## NativeOstfpMigrationPlan

[JA](../../../../ja/sdk/reference/python/migrate.md#nativeostfpmigrationplan) · [ES](../../../../es/sdk/reference/python/migrate.md#nativeostfpmigrationplan) · [ZH](../../../../zh/sdk/reference/python/migrate.md#nativeostfpmigrationplan)

**When to use**　Check whether a 5.4 project meets migration requirements.

**What you get**　Assess eligibility and coverage while preserving the original ZIP.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
NativeOstfpMigrationPlan
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `history_identity: ArtifactIdentity` | — |
| `eligible: bool` | — |
| `blockers: tuple[MigrationBlocker, ...]` | — |
| `reissue_audio_renders: bool` | — |
| `archive_reproducibility_path: str \| None` | — |
| `archive_generation_path: str \| None` | — |
| `archive_optional_supplement_path: str \| None` | — |
| `target_score_version: str` | — |
| `target_package_version: str` | — |

**Used by** [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L39)

## OstfpGenerationReissuePlan

[JA](../../../../ja/sdk/reference/python/migrate.md#ostfpgenerationreissueplan) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpgenerationreissueplan) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpgenerationreissueplan)

**When to use**　Prepare to rebind old generation requests or Context documents after migration.

**What you get**　Review request history and its associated materials to select items for reissue.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

~~~python
OstfpGenerationReissuePlan
~~~

**Public members**

| Declaration | Description |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `contexts: tuple[HistoricalGenerationContext, ...]` | — |
| `requests: tuple[HistoricalGenerationRequest, ...]` | — |
| `candidates: tuple[HistoricalGenerationCandidate, ...]` | — |

**Used by** [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L166)

## OstfpMigrationEvidence

[JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidence) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidence) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidence)

**When to use**　Find the evidence that needs reissuing after migration.

**What you get**　Check the source materials, references and assets to extract the evidence recorded in 5.4.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~python
OstfpMigrationEvidence
~~~

**Public members**

| Declaration | Description |
|---|---|
| `path: str` | — |
| `original: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |
| `resources: tuple[OstfpMigrationEvidenceResource, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L94)

## OstfpMigrationEvidenceBinding

[JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding)

**When to use**　Find the evidence that needs reissuing after migration.

**What you get**　Check the source materials, references and assets to extract the evidence recorded in 5.4.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~python
OstfpMigrationEvidenceBinding
~~~

**Public members**

| Declaration | Description |
|---|---|
| `asset_id: str` | — |
| `asset_path: str` | — |
| `original: ByteSequence` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L75)

## OstfpMigrationEvidenceExtraction

[JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction)

**When to use**　Find the evidence that needs reissuing after migration.

**What you get**　Check the source materials, references and assets to extract the evidence recorded in 5.4.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~python
OstfpMigrationEvidenceExtraction
~~~

**Public members**

| Declaration | Description |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `evidence: tuple[OstfpMigrationEvidence, ...]` | — |

**Used by** [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L102)

## OstfpMigrationEvidenceResource

[JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource) · [ZH](../../../../zh/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource)

**When to use**　Find the evidence that needs reissuing after migration.

**What you get**　Check the source materials, references and assets to extract the evidence recorded in 5.4.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Profiles & evidence](../../../../../OVERVIEW.md#assurance)

~~~python
OstfpMigrationEvidenceResource
~~~

**Public members**

| Declaration | Description |
|---|---|
| `resource_id: str` | — |
| `resource_kind: str` | — |
| `kind: str` | — |
| `uri: str` | — |
| `identity: ArtifactIdentity` | — |
| `media_type: str` | — |
| `dependencies: tuple[str, ...]` | — |
| `binding: OstfpMigrationEvidenceBinding \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L82)

## plan_native_ostfp_migration

[JA](../../../../ja/sdk/reference/python/migrate.md#plan_native_ostfp_migration) · [ES](../../../../es/sdk/reference/python/migrate.md#plan_native_ostfp_migration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#plan_native_ostfp_migration)

**When to use**　Check whether a 5.4 project meets migration requirements.

**What you get**　Assess eligibility and coverage while preserving the original ZIP.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Determine eligibility for the package prototype without writing or rebinding it.

~~~python
plan_native_ostfp_migration(source: OstfpMigrationSource, *, reissue_audio_renders: bool=False, archive_reproducibility_path: str | None=None, archive_generation_path: str | None=None, archive_optional_supplement_path: str | None=None) -> NativeOstfpMigrationPlan
~~~

**Call** `plan_native_ostfp_migration(source, reissue_audio_renders=reissue_audio_renders, archive_reproducibility_path=archive_reproducibility_path, archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)`

**Returns** `NativeOstfpMigrationPlan`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L52) · [Operation contract](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L630)

## plan_ostfp_generation_reissue

[JA](../../../../ja/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue) · [ES](../../../../es/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue) · [ZH](../../../../zh/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue)

**When to use**　Prepare to rebind old generation requests or Context documents after migration.

**What you get**　Review request history and its associated materials to select items for reissue.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project) · [Generation](../../../../../OVERVIEW.md#generation)

Inspect historical Generation contexts before any draft evidence is reissued.

~~~python
plan_ostfp_generation_reissue(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> OstfpGenerationReissuePlan
~~~

**Call** `plan_ostfp_generation_reissue(source, limits, snapshot_limits)`

**Returns** `OstfpGenerationReissuePlan`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L191) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1213)

## preview_musicxml_initial_tempo

[JA](../../../../ja/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [ES](../../../../es/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [ZH](../../../../zh/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo)

**When to use**　Review MusicXML opening tempo before importing it into Core.

**What you get**　Review playback and printed tempos, both artifact identities, and the locations of omitted elements.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Preview a MusicXML 4.0 opening tempo edit against OSTF Core 6.0.0.

~~~python
preview_musicxml_initial_tempo(xml: bytes | bytearray, score: bytes | bytearray, *, measure_id: str | None=None, mark_id: str | None=None) -> MusicXmlInitialTempoPreview
~~~

**Call** `preview_musicxml_initial_tempo(xml, score, measure_id=measure_id, mark_id=mark_id)`

**Returns** `MusicXmlInitialTempoPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L41) · [Operation contract](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Usage example](../../../../../../examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py#L39)

## preview_musicxml_ostfp_repeat

[JA](../../../../ja/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat)

**When to use**　Review a MusicXML repeat before importing it into OSTFP.

**What you get**　Review the measure mapping, Visit order, affected members and recording ranges when requested.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Preview a repeat and the OSTFP member changes before approving it.

~~~python
preview_musicxml_ostfp_repeat(xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, review_recordings: bool=False) -> MusicXmlOstfpRepeatPreview
~~~

**Call** `preview_musicxml_ostfp_repeat(xml, package, mapping, plan_id=plan_id, review_recordings=review_recordings)`

**Returns** `MusicXmlOstfpRepeatPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L116) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## preview_musicxml_repeat

[JA](../../../../ja/sdk/reference/python/migrate.md#preview_musicxml_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#preview_musicxml_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#preview_musicxml_repeat)

**When to use**　Review a MusicXML repeat before importing it into an existing Core score.

**What you get**　Inspect the measure map, Visit order and SHA-256 values of all three inputs.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Review one finite repeat with exact MusicXML, Notation and Core measure ranges.

~~~python
preview_musicxml_repeat(xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str) -> MusicXmlRepeatPreview
~~~

**Call** `preview_musicxml_repeat(xml, score, mapping, plan_id=plan_id)`

**Returns** `MusicXmlRepeatPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L188) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## project_candidate_core_to_baseline

[JA](../../../../ja/sdk/reference/python/migrate.md#project_candidate_core_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_candidate_core_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_candidate_core_to_baseline)

**When to use**　Send a supported 6.0 score to a DAW that reads 5.4.

**What you get**　Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Project a candidate Core to 5.4 when version-only replay reproduces the exact candidate bytes.

~~~python
project_candidate_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection
~~~

**Call** `project_candidate_core_to_baseline(source, max_byte_length)`

**Returns** `DraftCoreBaselineProjection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1030) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L610)

## project_candidate_ostfp_to_baseline

[JA](../../../../ja/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline)

**When to use**　Open a supported production project in a 5.4 application.

**What you get**　Create a 5.4 package with the active member references rebound.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Project a candidate package with supported active companions into fixed 5.4.

~~~python
project_candidate_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> DraftOstfpBaselineProjection
~~~

**Call** `project_candidate_ostfp_to_baseline(source, limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**Returns** `DraftOstfpBaselineProjection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1504) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1684)

## project_core_to_lite

[JA](../../../../ja/sdk/reference/python/migrate.md#project_core_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#project_core_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_core_to_lite)

**When to use**　Allow selected song information to be omitted when exchanging Lite.

**What you get**　Project with explicitly allowed Song omissions. Choose strict conversion for a lossless round trip.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core)

Project standalone Core to Lite with explicitly authorized Song metadata omissions.

~~~python
project_core_to_lite(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...], locations: LiteConversionLocations) -> LiteCoreConversion
~~~

**Call** `project_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, omit_song_fields, locations)`

**Returns** `LiteCoreConversion`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L68) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../examples/sdk/lite-projection/inspect.py#L9)

## project_draft_core_to_baseline

[JA](../../../../ja/sdk/reference/python/migrate.md#project_draft_core_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_draft_core_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_draft_core_to_baseline)

**When to use**　Send a supported 6.0 score to a DAW that reads 5.4.

**What you get**　Get a 5.4 Core projection for the subset that can reproduce the original score when migrated back.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Project standalone draft Core when baseline migration reproduces the exact input.

~~~python
project_draft_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection
~~~

**Call** `project_draft_core_to_baseline(source, max_byte_length)`

**Returns** `DraftCoreBaselineProjection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1014) · [Operation contract](../../API_REFERENCE.md#standalone-draft-core-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1188)

## project_draft_ostfp_to_baseline

[JA](../../../../ja/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline)

**When to use**　Open a supported production project in a 5.4 application.

**What you get**　Create a 5.4 package with the active member references rebound.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Project active members into a newly bound 5.4 OSTFP.

~~~python
project_draft_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> DraftOstfpBaselineProjection
~~~

**Call** `project_draft_ostfp_to_baseline(source, limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**Returns** `DraftOstfpBaselineProjection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1497) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1487)

## project_ostfp_to_lite

[JA](../../../../ja/sdk/reference/python/migrate.md#project_ostfp_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#project_ostfp_to_lite) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_ostfp_to_lite)

**When to use**　Export a score-only project as a Lite chart for the band.

**What you get**　Omit only authorized song subtitles, descriptions or language lists and record where they came from. Attached assets or production documents stop the conversion.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite) · [Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Export a dispensable score-only project as Lite and locate authorized omissions inside its score member.

~~~python
project_ostfp_to_lite(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str, max_output_bytes: int, max_events: int, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...], locations: LiteConversionLocations) -> LiteCoreConversion
~~~

**Call** `project_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, omit_song_fields, locations)`

**Returns** `LiteCoreConversion`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L131) · [Operation contract](../../API_REFERENCE.md#lite-expansion) · [Usage example](../../../../../../examples/sdk/lite-projection/project.py#L8)

## project_ostfp_to_score

[JA](../../../../ja/sdk/reference/python/migrate.md#project_ostfp_to_score) · [ES](../../../../es/sdk/reference/python/migrate.md#project_ostfp_to_score) · [ZH](../../../../zh/sdk/reference/python/migrate.md#project_ostfp_to_score)

**When to use**　Send only a project's score to another app.

**What you get**　Extract the current score and retain the original OSTFP separately.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Project the existing Score and retain the original package separately.

~~~python
project_ostfp_to_score(package_view: OstfpInspection) -> ScoreProjection
~~~

**Call** `project_ostfp_to_score(package_view)`

**Returns** `ScoreProjection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1354) · [Operation contract](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [Usage example](../../../../../../examples/sdk/inspect_ostfp.py#L26)

## read_lite_note_window

[JA](../../../../ja/sdk/reference/python/migrate.md#read_lite_note_window) · [ES](../../../../es/sdk/reference/python/migrate.md#read_lite_note_window) · [ZH](../../../../zh/sdk/reference/python/migrate.md#read_lite_note_window)

**When to use**　Read just the melody notes overlapping the displayed bars of a Lite score.

**What you get**　Get original start and end ticks at 960 PPQ, pitch and any authored velocity.

**Relevant part of OSTF**　[Lite](../../../../../OVERVIEW.md#lite)

![The range chosen in Lite score and the note of the melody crossing the boundaries.](../../../../../images/workshop/lite-note-window.svg)

The bars show when each note sounds. The selection crosses a bar line. For every overlapping note you can read its original start and duration.

Read full note gates intersecting [start_tick, end_tick) in 960-PPQ song coordinates.

~~~python
read_lite_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_events: int) -> list[LiteWindowNote]
~~~

**Call** `read_lite_note_window(source, start_tick, end_tick, max_input_bytes, max_events)`

**Returns** `list[LiteWindowNote]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L17) · [Operation contract](../../API_REFERENCE.md#read-a-lite-note-window) · [Usage example](../../../../../../examples/sdk/note-window/draw.py#L9)

## restore_candidate_history_snapshot

[JA](../../../../ja/sdk/reference/python/migrate.md#restore_candidate_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_candidate_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_candidate_history_snapshot)

**When to use**　Retrieve a project from an earlier edit.

**What you get**　Read the original ZIP bytes stored in the selected history member.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Restore the exact bytes of a selected candidate project history member.

~~~python
restore_candidate_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**Call** `restore_candidate_history_snapshot(source, limits, history_id, history_limits)`

**Returns** `RestoredDraftMigrationSource`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L507) · [Operation contract](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## restore_candidate_migration_source

[JA](../../../../ja/sdk/reference/python/migrate.md#restore_candidate_migration_source) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_candidate_migration_source) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_candidate_migration_source)

**When to use**　Recover the original 5.4 project from a migration result.

**What you get**　Extract the source retained during migration to restore the original file.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Return the exact baseline migration source from a candidate package.

~~~python
restore_candidate_migration_source(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**Call** `restore_candidate_migration_source(source, limits, history_limits)`

**Returns** `RestoredDraftMigrationSource`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L443) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L3240)

## restore_draft_history_snapshot

[JA](../../../../ja/sdk/reference/python/migrate.md#restore_draft_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_draft_history_snapshot) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_draft_history_snapshot)

**When to use**　Retrieve a project from an earlier edit.

**What you get**　Read the original ZIP bytes stored in the selected history member.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Return a selected draft project history member without replaying or applying it.

~~~python
restore_draft_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**Call** `restore_draft_history_snapshot(source, limits, history_id, history_limits)`

**Returns** `RestoredDraftMigrationSource`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L474) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## restore_draft_migration_source

[JA](../../../../ja/sdk/reference/python/migrate.md#restore_draft_migration_source) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_draft_migration_source) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restore_draft_migration_source)

**When to use**　Recover the original 5.4 project from a migration result.

**What you get**　Extract the source retained during migration to restore the original file.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

Return the exact baseline migration source, independently bounded and re-inspected.

~~~python
restore_draft_migration_source(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**Call** `restore_draft_migration_source(source, limits, history_limits)`

**Returns** `RestoredDraftMigrationSource`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L436) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1228)

## RestoredDraftMigrationSource

[JA](../../../../ja/sdk/reference/python/migrate.md#restoreddraftmigrationsource) · [ES](../../../../es/sdk/reference/python/migrate.md#restoreddraftmigrationsource) · [ZH](../../../../zh/sdk/reference/python/migrate.md#restoreddraftmigrationsource)

**When to use**　Recover the original 5.4 project from a migration result.

**What you get**　Extract the source retained during migration to restore the original file.

**Relevant part of OSTF**　[OSTFP](../../../../../OVERVIEW.md#project)

~~~python
RestoredDraftMigrationSource
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `history_id: str` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |

**Used by** [append_candidate_history_snapshot](migrate.md#append_candidate_history_snapshot) · [restore_candidate_history_snapshot](migrate.md#restore_candidate_history_snapshot) · [restore_candidate_migration_source](migrate.md#restore_candidate_migration_source) · [restore_draft_history_snapshot](migrate.md#restore_draft_history_snapshot) · [restore_draft_migration_source](migrate.md#restore_draft_migration_source)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L429)

## ScoreProjection

[JA](../../../../ja/sdk/reference/python/migrate.md#scoreprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#scoreprojection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#scoreprojection)

**When to use**　Send only a project's score to another app.

**What you get**　Extract the current score and retain the original OSTFP separately.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
ScoreProjection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original_package: ByteSequence` | — |
| `output: ByteSequence` | — |
| `omitted_member_paths: tuple[str, ...]` | — |
| `unresolved_external_asset_ids: tuple[str, ...]` | — |
| `direction: str` | — |

**Used by** [project_ostfp_to_score](migrate.md#project_ostfp_to_score)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1346)

## stage_musicxml_initial_tempo

[JA](../../../../ja/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) · [ES](../../../../es/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) · [ZH](../../../../zh/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo)

**When to use**　Stage a Core candidate from reviewed MusicXML with its opening tempo.

**What you get**　Check both inputs and return a candidate and conversion report according to the omission policy.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Stage the reviewed opening tempo edit, refusing reported omissions by default.

~~~python
stage_musicxml_initial_tempo(xml: bytes | bytearray, score: bytes | bytearray, *, expected_source_sha256: str, expected_base_sha256: str, measure_id: str | None=None, mark_id: str | None=None, allow_omissions: bool=False) -> ConversionResult
~~~

**Call** `stage_musicxml_initial_tempo(xml, score, expected_source_sha256=expected_source_sha256, expected_base_sha256=expected_base_sha256, measure_id=measure_id, mark_id=mark_id, allow_omissions=allow_omissions)`

**Returns** `ConversionResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L249) · [Operation contract](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [Usage example](../../../../../../examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py#L40)

## stage_musicxml_ostfp_repeat

[JA](../../../../ja/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat)

**When to use**　Apply a reviewed MusicXML repeat to OSTFP.

**What you get**　Record SHA-256 identities for accepted inputs and the output, and return a candidate with its assets intact.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTFP](../../../../../OVERVIEW.md#project)

Stage an approved repeat without modifying the input OSTFP archive.

~~~python
stage_musicxml_ostfp_repeat(xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, accepted: MusicXmlOstfpRepeatPreview, review_recordings: bool=False, allow_omissions: bool=False) -> ConversionResult
~~~

**Call** `stage_musicxml_ostfp_repeat(xml, package, mapping, plan_id=plan_id, accepted=accepted, review_recordings=review_recordings, allow_omissions=allow_omissions)`

**Returns** `ConversionResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L126) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [Usage example](../../../../../../examples/sdk/musicxml-playback/emit_repeat_conversion_cases.py#L44)

## stage_musicxml_repeat

[JA](../../../../ja/sdk/reference/python/migrate.md#stage_musicxml_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#stage_musicxml_repeat) · [ZH](../../../../zh/sdk/reference/python/migrate.md#stage_musicxml_repeat)

**When to use**　Apply a reviewed MusicXML repeat to Core playback order.

**What you get**　Checks all three inputs and returns a candidate containing the new repeat plan and the original score data.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Stage the accepted repeat plan and report the input and candidate identities.

~~~python
stage_musicxml_repeat(xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, accepted: MusicXmlRepeatPreview, allow_omissions: bool=False) -> ConversionResult
~~~

**Call** `stage_musicxml_repeat(xml, score, mapping, plan_id=plan_id, accepted=accepted, allow_omissions=allow_omissions)`

**Returns** `ConversionResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L196) · [Operation contract](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [Usage example](../../../../../../examples/sdk/musicxml-playback/emit_repeat_conversion_cases.py#L26)

## validate_baseline_audio_render_projections

[JA](../../../../ja/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections) · [ES](../../../../es/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections) · [ZH](../../../../zh/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections)

**When to use**　Reproduce and verify a render projection to 5.4.

**What you get**　Rerun the projection and compare documents and references for a selected render or the whole inspection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Audit declared Render projections with one replay of the supplied draft.

~~~python
validate_baseline_audio_render_projections(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None, candidate_source: bool=False) -> BaselineAudioRenderProjectionValidation
~~~

**Call** `validate_baseline_audio_render_projections(baseline_source, baseline_limits, draft_source, draft_limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes, candidate_source=candidate_source)`

**Returns** `BaselineAudioRenderProjectionValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1662) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## validate_draft_audio_render_migrations

[JA](../../../../ja/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations) · [ES](../../../../es/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations) · [ZH](../../../../zh/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations)

**When to use**　Check that renders migrated from 5.4 still point to the correct assets.

**What you get**　Inspect the whole set or recheck one render against the source project to locate mismatches.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Audit all declared render migration claims with one bounded read of source history.

~~~python
validate_draft_audio_render_migrations(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> DraftAudioRenderMigrationValidation
~~~

**Call** `validate_draft_audio_render_migrations(source, limits, history_limits)`

**Returns** `DraftAudioRenderMigrationValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L754) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_draft_audio_render_score_edits

[JA](../../../../ja/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits) · [ES](../../../../es/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits) · [ZH](../../../../zh/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits)

**When to use**　Check render records reissued after editing score metadata.

**What you get**　Verify links back to the pre-edit snapshot, for one target or the whole set.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Audit declared Score metadata render reissues with one bounded read of pre-edit history.

~~~python
validate_draft_audio_render_score_edits(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> DraftAudioRenderMigrationValidation
~~~

**Call** `validate_draft_audio_render_score_edits(source, limits, history_limits)`

**Returns** `DraftAudioRenderMigrationValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L762) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_baseline_audio_render_projection

[JA](../../../../ja/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection)

**When to use**　Reproduce and verify a render projection to 5.4.

**What you get**　Rerun the projection and compare documents and references for a selected render or the whole inspection.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify a selected baseline Render and all members reproduced by projection.

~~~python
verify_baseline_audio_render_projection(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, render_id: str, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None, candidate_source: bool=False) -> BaselineAudioRenderProjectionVerification
~~~

**Call** `verify_baseline_audio_render_projection(baseline_source, baseline_limits, render_id, draft_source, draft_limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes, candidate_source=candidate_source)`

**Returns** `BaselineAudioRenderProjectionVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1648) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1504)

## verify_baseline_prepared_session_projection

[JA](../../../../ja/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection)

**When to use**　Let another participant verify a session projected for a 5.4 host.

**What you get**　Reissue the state history in version 0.7. Supply the participant list separately to verify the projection.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Reproduce a baseline prepared session using an independently supplied participant roster.

~~~python
verify_baseline_prepared_session_projection(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, prepared_session: BaselinePreparedSessionProjection, *, max_archived_evidence_bytes: int | None=None) -> BaselinePreparedSessionProjectionVerification
~~~

**Call** `verify_baseline_prepared_session_projection(baseline_source, baseline_limits, draft_source, draft_limits, prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**Returns** `BaselinePreparedSessionProjectionVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1740) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_candidate_audio_render_migration

[JA](../../../../ja/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration)

**When to use**　Verify the provenance of a render migrated to a candidate format.

**What you get**　Repeat migration from historical draft materials and compare the target ZIP byte for byte.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify exact candidate ZIP bytes by replaying a selected archived draft Render migration.

~~~python
verify_candidate_audio_render_migration(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> CandidateAudioRenderMigrationVerification
~~~

**Call** `verify_candidate_audio_render_migration(source, limits, history_id, history_limits)`

**Returns** `CandidateAudioRenderMigrationVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1300) · [Operation contract](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## verify_draft_audio_render_migration

[JA](../../../../ja/sdk/reference/python/migrate.md#verify_draft_audio_render_migration) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_draft_audio_render_migration) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_draft_audio_render_migration)

**When to use**　Check that renders migrated from 5.4 still point to the correct assets.

**What you get**　Inspect the whole set or recheck one render against the source project to locate mismatches.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify one reissue against the exact historical project and checked active bindings.

~~~python
verify_draft_audio_render_migration(draft: OstfpInspection, render_id: str, history_limits: OstfpLimits) -> DraftAudioRenderMigrationVerification
~~~

**Call** `verify_draft_audio_render_migration(draft, render_id, history_limits)`

**Returns** `DraftAudioRenderMigrationVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L724) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_audio_render_score_edit

[JA](../../../../ja/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit) · [ZH](../../../../zh/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit)

**When to use**　Check render records reissued after editing score metadata.

**What you get**　Verify links back to the pre-edit snapshot, for one target or the whole set.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify a Score metadata render reissue against its bounded pre-edit snapshot.

~~~python
verify_draft_audio_render_score_edit(draft: OstfpInspection, render_id: str, history_limits: OstfpLimits) -> DraftAudioRenderMigrationVerification
~~~

**Call** `verify_draft_audio_render_score_edit(draft, render_id, history_limits)`

**Returns** `DraftAudioRenderMigrationVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L732) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
