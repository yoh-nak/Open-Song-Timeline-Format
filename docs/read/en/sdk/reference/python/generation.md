# Python · Track generation inputs, candidates and adoption

[![English](../../../../../images/nav/lang-en.svg)](generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/generation.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/generation.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/generation.md)



Track generation inputs, candidates and adoption

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [adopt_draft_dsp_fallback_replacement](#adopt_draft_dsp_fallback_replacement) | Adopt a generated candidate that uses a DSP fallback render. | Check the fallback asset and binding before proceeding with supported adoption. |
| [adopt_draft_generation_candidate](#adopt_draft_generation_candidate) | Adopt a reviewed generation candidate into a project. | Check adoption conditions and obtain the resulting state. Use validation for inspection alone. |
| [adopt_draft_render_replacement_candidate](#adopt_draft_render_replacement_candidate) | Replace an older render with a verified candidate. | Get the adoption state of the supported render exchange. |
| [AiConnectionManager](#aiconnectionmanager) | Reuse an authorized AI connection from a DAW or plug-in and check the same job after disconnecting. | Match the client, provider and scope to block late replies after disconnect and prevent duplicate submissions. |
| [attach_baseline_generation_context](#attach_baseline_generation_context) | Deliver a generated 5.4 Context with the project. | Get a package that contains the specified Context and can be read by another app. |
| [author_baseline_generation_context](#author_baseline_generation_context) | Specify the input song for a 5.4 generation service. | Create a Context bound to the specified song snapshot. |
| [author_draft_generation_candidate](#author_draft_generation_candidate) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [author_draft_generation_outcome](#author_draft_generation_outcome) | Record which candidate a generation request returned. | Create an Outcome or validate it against the supplied request and candidate materials. |
| [author_draft_generation_request](#author_draft_generation_request) | Request generation for a song and verify the source on receipt. | Create a Request or validate its correspondence with the supplied Context and ZIP. |
| [BaselineActiveGenerationContextDiagnostic](#baselineactivegenerationcontextdiagnostic) | Check that a saved generation Context still matches the song. | Read the active Context check and the locations of any problems. |
| [BaselineActiveGenerationContextValidation](#baselineactivegenerationcontextvalidation) | Check that a saved generation Context still matches the song. | Read the active Context check and the locations of any problems. |
| [BaselineGenerationContext](#baselinegenerationcontext) | Specify the input song for a 5.4 generation service. | Create a Context bound to the specified song snapshot. |
| [BaselineGenerationContextAttachment](#baselinegenerationcontextattachment) | Deliver a generated 5.4 Context with the project. | Get a package that contains the specified Context and can be read by another app. |
| [BassCandidate](#basscandidate) | Preview bass timing and pitch before applying the candidate | Read Clip-local onset and duration in ticks and MIDI pitch. |
| [BassCoreOutput](#basscoreoutput) | Inspect the Core with bass added and its original input | Get the original, updated Core, inspection and verified candidate. |
| [BassGeneratedNote](#bassgeneratednote) | Preview bass timing and pitch before applying the candidate | Read Clip-local onset and duration in ticks and MIDI pitch. |
| [BassGenerationContext](#bassgenerationcontext) | Supply authorized bass pitches to an external provider | Read the original Score identity, root and fifth pitches, bar, Clip location and PPQ. |
| [BassGenerationRequest](#bassgenerationrequest) | Specify the insertion point and root pitch for bass | Supply the existing Track, empty Clip, bar start and MIDI root. |
| [BassProvider](#bassprovider) | Choose the three bass notes with an external generator | Identify the generator and return the root or fifth index for each slot. |
| [BassProviderResult](#bassproviderresult) | Choose the three bass notes with an external generator | Identify the generator and return the root or fifth index for each slot. |
| [CandidateGenerationInput](#candidategenerationinput) | Check the input documents and song before submitting a generation job. | Inspect the versioned generation Context or input binding to identify the referenced song. |
| [CandidateRenderDependency](#candidaterenderdependency) | Check which assets and documents a candidate render depends on. | List the referenced dependencies to select inputs for verification. |
| [commit_generation_provider_candidate](#commit_generation_provider_candidate) | Record a candidate on the job before returning it from a service. | Obtain the commit result and hand over the candidate linked to its request. |
| [commit_generation_provider_job_state](#commit_generation_provider_job_state) | Commit progress or termination on a generation service. | Get the committed state update for later queries. |
| [commit_generation_provider_submit](#commit_generation_provider_submit) | Record a request accepted by a generation service. | Get the committed intake result for subsequent job queries. |
| [compare_candidate_frame_duration_limit](#compare_candidate_frame_duration_limit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [compare_candidate_source_duration_limit](#compare_candidate_source_duration_limit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [compare_draft_visit_duration_limit](#compare_draft_visit_duration_limit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [correlate_generation_candidate](#correlate_generation_candidate) | Check that a candidate arrangement belongs to the expected job. | Compare the candidate identity with the original request and job. |
| [correlate_generation_offer](#correlate_generation_offer) | Check a service's offer against a request. | Use the capability match to decide where to send the request. |
| [create_generation_exchange_ai_adapter](#create_generation_exchange_ai_adapter) | Send an approved Generation Exchange request through a shared AI connection. | Create an adapter that sends a frozen Submit and correlates the status and cancellation of the same request. |
| [DraftAdoptionCheckpoint](#draftadoptioncheckpoint) | Track adoption of a generated candidate from its starting state. | Create an adoption checkpoint and read the saved adoption state later. |
| [DraftCandidateRenderDependencies](#draftcandidaterenderdependencies) | Check which assets and documents a candidate render depends on. | List the referenced dependencies to select inputs for verification. |
| [DraftCandidateRenderReplacementVerification](#draftcandidaterenderreplacementverification) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [DraftCandidateReportReissueError](#draftcandidatereportreissueerror) | Find why a replacement candidate's report cannot be reissued. | Distinguish the errors that blocked reissue in the caller. |
| [DraftGenerationArtifacts](#draftgenerationartifacts) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [DraftGenerationCandidate](#draftgenerationcandidate) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [DraftGenerationOutcomeVerification](#draftgenerationoutcomeverification) | Record which candidate a generation request returned. | Create an Outcome or validate it against the supplied request and candidate materials. |
| [DraftGenerationRequestVerification](#draftgenerationrequestverification) | Request generation for a song and verify the source on receipt. | Create a Request or validate its correspondence with the supplied Context and ZIP. |
| [generate_bass](#generate_bass) | Propose one bar of bass in the selected Clip | Get one half note and two quarter notes from the requested root and the written fifth. |
| [generate_harmony](#generate_harmony) | Propose a progression for four empty bars offline | Get four chord proposals in an explicit major key. An injected provider uses the same Core representation. |
| [generate_melody](#generate_melody) | I want to propose a bar of melody in an existing empty clip | Receive four quarter-note candidates from the chosen chord and register. |
| [generate_phrase](#generate_phrase) | Propose three parts together in one bar | Receive Melody, Bass and Rhythm candidates tied to the same original Core. |
| [generate_rhythm](#generate_rhythm) | Generate a one-bar beat for the selected Drum Kit | Specify the kick, snare and hi-hat Sound Slots and receive candidate Notes. |
| [GenerationCancellationReply](#generationcancellationreply) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [GenerationCandidateBinding](#generationcandidatebinding) | Check that a candidate arrangement belongs to the expected job. | Compare the candidate identity with the original request and job. |
| [GenerationCandidateCorrelation](#generationcandidatecorrelation) | Check that a candidate arrangement belongs to the expected job. | Compare the candidate identity with the original request and job. |
| [GenerationCandidateDiagnostic](#generationcandidatediagnostic) | Show a generation failure or candidate issue to the user. | Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate. |
| [GenerationCapabilities](#generationcapabilities) | Choose a generation service for a request. | Read the features and conditions declared by the provider. |
| [GenerationClientJob](#generationclientjob) | Track a generation job from a client or service. | Keep requests associated with their jobs when handling state and replies. |
| [GenerationDiagnosticNotice](#generationdiagnosticnotice) | Show a generation failure or candidate issue to the user. | Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate. |
| [GenerationJobHistory](#generationjobhistory) | Trace a generation job's state changes. | Read recorded transitions, intermediate updates and the terminal result. |
| [GenerationJobProgress](#generationjobprogress) | Show progress during a long generation job. | Read the job state, progress and updates for display. |
| [GenerationJobSnapshot](#generationjobsnapshot) | Show progress during a long generation job. | Read the job state, progress and updates for display. |
| [GenerationJobUpdate](#generationjobupdate) | Show progress during a long generation job. | Read the job state, progress and updates for display. |
| [GenerationOfferCorrelation](#generationoffercorrelation) | Check a service's offer against a request. | Use the capability match to decide where to send the request. |
| [GenerationProjectArtifactInspection](#generationprojectartifactinspection) | Inspect project materials referenced by a generation exchange. | Inspect supplied materials for comparison with candidate or request references. |
| [GenerationProviderCandidateResult](#generationprovidercandidateresult) | Record a candidate on the job before returning it from a service. | Obtain the commit result and hand over the candidate linked to its request. |
| [GenerationProviderCheckpoint](#generationprovidercheckpoint) | Resume a generation service after it stops. | Save a checkpoint and restore the service records from it on restart. |
| [GenerationProviderJob](#generationproviderjob) | Track a generation job from a client or service. | Keep requests associated with their jobs when handling state and replies. |
| [GenerationProviderJobStateResult](#generationproviderjobstateresult) | Commit progress or termination on a generation service. | Get the committed state update for later queries. |
| [GenerationProviderSubmitResult](#generationprovidersubmitresult) | Record a request accepted by a generation service. | Get the committed intake result for subsequent job queries. |
| [GenerationStatusReply](#generationstatusreply) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [GenerationSubmission](#generationsubmission) | Check what a submitted generation request refers to. | Trace the submission and request identities to detect a mix-up with another request. |
| [GenerationSubmissionDecision](#generationsubmissiondecision) | Handle a resubmitted generation request. | Use intake history and its decision to relate the new submission to an earlier one. |
| [GenerationSubmissionLedger](#generationsubmissionledger) | Handle a resubmitted generation request. | Use intake history and its decision to relate the new submission to an earlier one. |
| [GenerationSubmitBinding](#generationsubmitbinding) | Check what a submitted generation request refers to. | Trace the submission and request identities to detect a mix-up with another request. |
| [HarmonyCandidate](#harmonycandidate) | Review chords before changing the song | Get the proposed chords for the explicit base Score and request. |
| [HarmonyCoreOutput](#harmonycoreoutput) | Inspect the Score before and after generation | Get original and output bytes, inspection and candidate. |
| [HarmonyGeneratedChord](#harmonygeneratedchord) | Display chord names and their saved positions | Read the ID, start, duration, root and intervals in Core form. |
| [HarmonyGenerationContext](#harmonygenerationcontext) | Let the Provider check the requested key, meter, bar positions and cadence. | Supplies the original byte identity, key, PPQ, range, fixed meter, cadence and seed. Distinguishes 3/4 from 6/8 when their bars have the same length. |
| [HarmonyGenerationRequest](#harmonygenerationrequest) | Set the key, start, protected ranges and ending | Request a four-bar candidate in major, natural minor or harmonic minor. Select a repeatable progression with a seed. |
| [HarmonyProvider](#harmonyprovider) | Use a rule-based or external provider in the same generation workflow | Provide a function that returns four scale degrees from the common input. |
| [HarmonyProviderResult](#harmonyproviderresult) | Identify the engine and requested scale degrees | Supply the engine ID, version and four degrees in bar order. |
| [initialize_draft_adoption](#initialize_draft_adoption) | Track adoption of a generated candidate from its starting state. | Create an adoption checkpoint and read the saved adoption state later. |
| [inspect_candidate_generation_input](#inspect_candidate_generation_input) | Check the input documents and song before submitting a generation job. | Inspect the versioned generation Context or input binding to identify the referenced song. |
| [inspect_draft_candidate_render_dependencies](#inspect_draft_candidate_render_dependencies) | Check which assets and documents a candidate render depends on. | List the referenced dependencies to select inputs for verification. |
| [inspect_edition_generation_context](#inspect_edition_generation_context) | Check the input documents and song before submitting a generation job. | Inspect the versioned generation Context or input binding to identify the referenced song. |
| [inspect_generation_cancellation_reply](#inspect_generation_cancellation_reply) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [inspect_generation_candidate_binding](#inspect_generation_candidate_binding) | Check that a candidate arrangement belongs to the expected job. | Compare the candidate identity with the original request and job. |
| [inspect_generation_capabilities](#inspect_generation_capabilities) | Choose a generation service for a request. | Read the features and conditions declared by the provider. |
| [inspect_generation_client_job](#inspect_generation_client_job) | Track a generation job from a client or service. | Keep requests associated with their jobs when handling state and replies. |
| [inspect_generation_diagnostic](#inspect_generation_diagnostic) | Show a generation failure or candidate issue to the user. | Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate. |
| [inspect_generation_job_history](#inspect_generation_job_history) | Trace a generation job's state changes. | Read recorded transitions, intermediate updates and the terminal result. |
| [inspect_generation_job_state](#inspect_generation_job_state) | Show progress during a long generation job. | Read the job state, progress and updates for display. |
| [inspect_generation_project_artifact](#inspect_generation_project_artifact) | Inspect project materials referenced by a generation exchange. | Inspect supplied materials for comparison with candidate or request references. |
| [inspect_generation_status_reply](#inspect_generation_status_reply) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [inspect_generation_submission](#inspect_generation_submission) | Check what a submitted generation request refers to. | Trace the submission and request identities to detect a mix-up with another request. |
| [inspect_generation_submit_binding](#inspect_generation_submit_binding) | Check what a submitted generation request refers to. | Trace the submission and request identities to detect a mix-up with another request. |
| [materialize_bass_candidate](#materialize_bass_candidate) | Verify the bass candidate and create a separate Core | Check the original Score and selection and receive Core with Notes added only in the target Clip. |
| [materialize_harmony_candidate](#materialize_harmony_candidate) | Check a chord candidate against the base Score and prepare a Core for review | Verify scope, candidate and source bytes to obtain a Core with only its chord array extended. |
| [materialize_melody_candidate](#materialize_melody_candidate) | I want to verify a melody proposal and prepare a Core for review | Verify the source bytes, selected scope and candidate, then receive a Core with notes inserted only in the target clip. |
| [materialize_phrase_candidate](#materialize_phrase_candidate) | Apply three reviewed parts to the Score in one edit | Check all parts against the same original bytes and receive a separate Core with notes in all three Clips. |
| [materialize_rhythm_candidate](#materialize_rhythm_candidate) | Verify the beat candidate and apply it to the selected Clip | Check the original Core and get a separate Core with slot Notes added only to the chosen Clip. |
| [MelodyCandidate](#melodycandidate) | I want to view the timing and pitch of a melody before applying it | Review proposed notes with clip-local ticks and MIDI pitch. |
| [MelodyCoreOutput](#melodycoreoutput) | I want to access the generated result and the original Core | Receive the input, updated Core, inspection and verified candidate. |
| [MelodyGeneratedNote](#melodygeneratednote) | I want to view the timing and pitch of a melody before applying it | Review proposed notes with clip-local ticks and MIDI pitch. |
| [MelodyGenerationContext](#melodygenerationcontext) | I want the provider to see the source identity and allowed pitches | Receive the position, three allowed pitches, PPQ and source Core identity. |
| [MelodyGenerationRequest](#melodygenerationrequest) | I want to indicate the clip, position and register of the melody | Pass a track, clip, bar, MIDI root pitch, optional velocity and protected ranges. |
| [MelodyProvider](#melodyprovider) | I want a custom provider to choose four notes within the bar | Return four indices of allowed pitches and the engine identity. |
| [MelodyProviderResult](#melodyproviderresult) | I want a custom provider to choose four notes within the bar | Return four indices of allowed pitches and the engine identity. |
| [MusicalSnapshotProjection](#musicalsnapshotprojection) | Send musical state from the current production to an AI system. | Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer. |
| [PhraseCandidate](#phrasecandidate) | Compare the three proposals before applying them | Inspect the original Core identity and each part's candidate. |
| [PhraseCoreOutput](#phrasecoreoutput) | Inspect the original and the Core with the combined edit | Receive the Core to save, the original, the inspection and the verified Phrase. |
| [PhraseGenerationRequest](#phrasegenerationrequest) | Select the three generation targets within the same bar | Combine requests for Melody, Bass and Rhythm on distinct Tracks. |
| [PhraseProviders](#phraseproviders) | Replace the generator for one part | Supply a Provider for the chosen part and use the built-in engines for the others. |
| [project_ostfp_musical_snapshot](#project_ostfp_musical_snapshot) | Send musical state from the current production to an AI system. | Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer. |
| [read_draft_adoption](#read_draft_adoption) | Track adoption of a generated candidate from its starting state. | Create an adoption checkpoint and read the saved adoption state later. |
| [read_generation_provider_submission](#read_generation_provider_submission) | Recover a generation reply lost after the provider accepted the request. | Read the saved job matching the authenticated requester and exact Submit bytes and recover its reply without starting another job. |
| [respond_generation_provider_job](#respond_generation_provider_job) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [restore_generation_provider_checkpoint](#restore_generation_provider_checkpoint) | Resume a generation service after it stops. | Save a checkpoint and restore the service records from it on restart. |
| [RhythmCandidate](#rhythmcandidate) | Preview the drum timing and sound slots before applying | Read the candidate onset, duration and Sound Slot ID. |
| [RhythmCoreOutput](#rhythmcoreoutput) | Inspect the drum score before and after applying the verified candidate | Get the original, updated Core, inspection result and verified candidate. |
| [RhythmGeneratedNote](#rhythmgeneratednote) | Preview the drum timing and sound slots before applying | Read the candidate onset, duration and Sound Slot ID. |
| [RhythmGenerationContext](#rhythmgenerationcontext) | Supply rhythm scope and sounds to an external provider | Supply the original Score identity, timeline position, kit ID and authorized slot IDs. |
| [RhythmGenerationRequest](#rhythmgenerationrequest) | Choose the drum Clip, bar, kit and slots | Supply the Track and Clip, kit ID, three Sound Slot IDs and the start position. |
| [RhythmHit](#rhythmhit) | Choose the Drum Kit hits in another generator | Return an eighth-note position and slot index for each hit. |
| [RhythmProvider](#rhythmprovider) | Choose the Drum Kit hits in another generator | Return an eighth-note position and slot index for each hit. |
| [RhythmProviderResult](#rhythmproviderresult) | Choose the Drum Kit hits in another generator | Return an eighth-note position and slot index for each hit. |
| [save_generation_provider_checkpoint](#save_generation_provider_checkpoint) | Resume a generation service after it stops. | Save a checkpoint and restore the service records from it on restart. |
| [validate_baseline_active_generation_context](#validate_baseline_active_generation_context) | Check that a saved generation Context still matches the song. | Read the active Context check and the locations of any problems. |
| [validate_generation_candidate](#validate_generation_candidate) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [verify_draft_candidate_render_replacement](#verify_draft_candidate_render_replacement) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [verify_draft_generation_note_scope](#verify_draft_generation_note_scope) | Check whether an arrangement candidate changed only the permitted passage. | Inspect note ranges or package differences to decide whether to accept the candidate. |
| [verify_draft_generation_outcome](#verify_draft_generation_outcome) | Record which candidate a generation request returned. | Create an Outcome or validate it against the supplied request and candidate materials. |
| [verify_draft_generation_package_scope](#verify_draft_generation_package_scope) | Check whether an arrangement candidate changed only the permitted passage. | Inspect note ranges or package differences to decide whether to accept the candidate. |
| [verify_draft_generation_request](#verify_draft_generation_request) | Request generation for a song and verify the source on receipt. | Create a Request or validate its correspondence with the supplied Context and ZIP. |
| [verify_draft_render_replacement_package_scope](#verify_draft_render_replacement_package_scope) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [verify_generation_request_member](#verify_generation_request_member) | Compare a separately received request with the one stored in a package. | Check the Request bytes at the explicitly supplied member path. |

## adopt_draft_dsp_fallback_replacement

[JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement)

**When to use**　Adopt a generated candidate that uses a DSP fallback render.

**What you get**　Check the fallback asset and binding before proceeding with supported adoption.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

Atomically adopt a verified Portable DSP fallback replacement and record its receipt.

~~~python
adopt_draft_dsp_fallback_replacement(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> dict[str, object]
~~~

**Call** `adopt_draft_dsp_fallback_replacement(storage, namespace, max_bytes, adoption_id, source, expected, candidate, limits, alternative_id)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L101) · [Operation contract](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adopt_draft_generation_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_generation_candidate)

**When to use**　Adopt a reviewed generation candidate into a project.

**What you get**　Check adoption conditions and obtain the resulting state. Use validation for inspection alone.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
adopt_draft_generation_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**Call** `adopt_draft_generation_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L66) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft_adoption_replay.py#L25)

## adopt_draft_render_replacement_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate)

**When to use**　Replace an older render with a verified candidate.

**What you get**　Get the adoption state of the supported render exchange.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Explicit adoption for a package with a verified single-Render replacement.

~~~python
adopt_draft_render_replacement_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**Call** `adopt_draft_render_replacement_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L81) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1516)

## AiConnectionManager

[JA](../../../../ja/sdk/reference/python/generation.md#aiconnectionmanager) · [ES](../../../../es/sdk/reference/python/generation.md#aiconnectionmanager) · [ZH](../../../../zh/sdk/reference/python/generation.md#aiconnectionmanager)

**When to use**　Reuse an authorized AI connection from a DAW or plug-in and check the same job after disconnecting.

**What you get**　Match the client, provider and scope to block late replies after disconnect and prevent duplicate submissions.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [DAW extensions](../../../../../OVERVIEW.md#daw-extensions)

Manage authorized AI connections in one application event loop.

~~~python
AiConnectionManager
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self) -> None` | — |
| `connect(self, grant: _Grant, transport: _Transport) -> str` | Register the authorized provider and scope and obtain a connection ID bound to the caller. Register an authorized grant and an adapter bound to its provider. |
| `disconnect(self, client_id: str, connection_id: str) -> None` | Revoke the connection immediately. Provider jobs may continue. |
| `submit(self, client_id: str, connection_id: str, request: _Request, record_attempt: Callable[[_Attempt], Awaitable[bool]] \| None=None) -> _Job` | Send the approved data and check the status of the returned job. Send immutable bytes whose disclosure the application has approved. |
| `resume(self, client_id: str, connection_id: str, request: _Request, retained: _Attempt) -> _Job` | Recover a journaled request on a newly authorized connection without sending a Submit. |
| `status(self, client_id: str, connection_id: str, request_id: str) -> _Job` | Check the same request and provider job without starting a new generation. Check the recorded request through the same authorized provider route. |
| `cancel(self, client_id: str, connection_id: str, request_id: str) -> _Job` | Ask the provider to cancel and check whether it confirmed cancellation. Request cancellation. Only provider state 'cancelled' confirms it. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_ai_connection.py#L80) · [Operation contract](../../API_REFERENCE.md#manage-a-shared-ai-connection)

## attach_baseline_generation_context

[JA](../../../../ja/sdk/reference/python/generation.md#attach_baseline_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#attach_baseline_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#attach_baseline_generation_context)

**When to use**　Deliver a generated 5.4 Context with the project.

**What you get**　Get a package that contains the specified Context and can be read by another app.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent.

~~~python
attach_baseline_generation_context(parent_source: bytes | bytearray, parent_limits: OstfpLimits, snapshot_source: bytes | bytearray, snapshot_limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int, document_path: str, snapshot_path: str, asset_id: str) -> BaselineGenerationContextAttachment
~~~

**Call** `attach_baseline_generation_context(parent_source, parent_limits, snapshot_source, snapshot_limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes, document_path=document_path, snapshot_path=snapshot_path, asset_id=asset_id)`

**Returns** `BaselineGenerationContextAttachment`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L428) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_baseline_generation_context

[JA](../../../../ja/sdk/reference/python/generation.md#author_baseline_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#author_baseline_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_baseline_generation_context)

**When to use**　Specify the input song for a 5.4 generation service.

**What you get**　Create a Context bound to the specified song snapshot.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot.

~~~python
author_baseline_generation_context(source: bytes | bytearray, limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int) -> BaselineGenerationContext
~~~

**Call** `author_baseline_generation_context(source, limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes)`

**Returns** `BaselineGenerationContext`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L392) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_generation_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_candidate)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Package a proposed Score and verify its Note scope before returning the candidate.

~~~python
author_draft_generation_candidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, proposed_score: bytes | bytearray, *, context_id: str, outcome_id: str, max_document_bytes: int, evidence_ids: dict[str, str] | None=None, archive_expression_reports: tuple[str, ...]=()) -> DraftGenerationCandidate
~~~

**Call** `author_draft_generation_candidate(base, limits, request, proposed_score, context_id=context_id, outcome_id=outcome_id, max_document_bytes=max_document_bytes, evidence_ids=evidence_ids, archive_expression_reports=archive_expression_reports)`

**Returns** `DraftGenerationCandidate`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L600) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1386)

## author_draft_generation_outcome

[JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_outcome) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_outcome) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_outcome)

**When to use**　Record which candidate a generation request returned.

**What you get**　Create an Outcome or validate it against the supplied request and candidate materials.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Bind a verified request to a distinct output project and context.

~~~python
author_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, max_document_bytes: int, identifier: str) -> dict[str, object]
~~~

**Call** `author_draft_generation_outcome(base, output, limits, request, max_document_bytes, identifier)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L132) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1616)

## author_draft_generation_request

[JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_request) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_request) · [ZH](../../../../zh/sdk/reference/python/generation.md#author_draft_generation_request)

**When to use**　Request generation for a song and verify the source on receipt.

**What you get**　Create a Request or validate its correspondence with the supplied Context and ZIP.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Bind a single Track and Score Tick interval to exact context bytes.

~~~python
author_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> dict[str, object]
~~~

**Call** `author_draft_generation_request(source, limits, context, max_document_bytes, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L17) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1438)

## BaselineActiveGenerationContextDiagnostic

[JA](../../../../ja/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic)

**When to use**　Check that a saved generation Context still matches the song.

**What you get**　Read the active Context check and the locations of any problems.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
BaselineActiveGenerationContextDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L476)

## BaselineActiveGenerationContextValidation

[JA](../../../../ja/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation) · [ES](../../../../es/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation)

**When to use**　Check that a saved generation Context still matches the song.

**What you get**　Read the active Context check and the locations of any problems.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
BaselineActiveGenerationContextValidation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `status: str` | — |
| `diagnostics: tuple[BaselineActiveGenerationContextDiagnostic, ...]` | — |
| `document_path: str \| None` | — |
| `context_id: str \| None` | — |
| `snapshot_identity: ArtifactIdentity \| None` | — |
| `scope: str` | — |

**Used by** [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) · [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L484)

## BaselineGenerationContext

[JA](../../../../ja/sdk/reference/python/generation.md#baselinegenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#baselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselinegenerationcontext)

**When to use**　Specify the input song for a 5.4 generation service.

**What you get**　Create a Context bound to the specified song snapshot.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
BaselineGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `snapshot: ByteSequence` | — |
| `snapshot_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |

**Used by** [author_baseline_generation_context](generation.md#author_baseline_generation_context)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L384)

## BaselineGenerationContextAttachment

[JA](../../../../ja/sdk/reference/python/generation.md#baselinegenerationcontextattachment) · [ES](../../../../es/sdk/reference/python/generation.md#baselinegenerationcontextattachment) · [ZH](../../../../zh/sdk/reference/python/generation.md#baselinegenerationcontextattachment)

**When to use**　Deliver a generated 5.4 Context with the project.

**What you get**　Get a package that contains the specified Context and can be read by another app.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
BaselineGenerationContextAttachment
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `snapshot_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**Used by** [attach_baseline_generation_context](generation.md#attach_baseline_generation_context)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L420)

## BassCandidate

[JA](../../../../ja/sdk/reference/python/generation.md#basscandidate) · [ES](../../../../es/sdk/reference/python/generation.md#basscandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#basscandidate)

**When to use**　Preview bass timing and pitch before applying the candidate.

**What you get**　Read Clip-local onset and duration in ticks and MIDI pitch.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
BassCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `request_id: str` | — |
| `context: BassGenerationContext` | — |
| `provider: BassProviderResult` | — |
| `notes: tuple[BassGeneratedNote, ...]` | — |

**Used by** [generate_bass](generation.md#generate_bass) · [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L56)

## BassCoreOutput

[JA](../../../../ja/sdk/reference/python/generation.md#basscoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#basscoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#basscoreoutput)

**When to use**　Inspect the Core with bass added and its original input.

**What you get**　Get the original, updated Core, inspection and verified candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
BassCoreOutput
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: BassCandidate` | — |

**Used by** [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L64)

## BassGeneratedNote

[JA](../../../../ja/sdk/reference/python/generation.md#bassgeneratednote) · [ES](../../../../es/sdk/reference/python/generation.md#bassgeneratednote) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassgeneratednote)

**When to use**　Preview bass timing and pitch before applying the candidate.

**What you get**　Read Clip-local onset and duration in ticks and MIDI pitch.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

A Note with a Clip-local start and duration in ticks.

~~~python
BassGeneratedNote
~~~

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L51)

## BassGenerationContext

[JA](../../../../ja/sdk/reference/python/generation.md#bassgenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#bassgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassgenerationcontext)

**When to use**　Supply authorized bass pitches to an external provider.

**What you get**　Read the original Score identity, root and fifth pitches, bar, Clip location and PPQ.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
BassGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `bass_pitches: tuple[int, int]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |
| `beat_ticks: int \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L27)

## BassGenerationRequest

[JA](../../../../ja/sdk/reference/python/generation.md#bassgenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#bassgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassgenerationrequest)

**When to use**　Specify the insertion point and root pitch for bass.

**What you get**　Supply the existing Track, empty Clip, bar start and MIDI root.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
BassGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `root_pitch: int` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**Used by** [generate_bass](generation.md#generate_bass) · [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L16)

## BassProvider

[JA](../../../../ja/sdk/reference/python/generation.md#bassprovider) · [ES](../../../../es/sdk/reference/python/generation.md#bassprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassprovider)

**When to use**　Choose the three bass notes with an external generator.

**What you get**　Identify the generator and return the root or fifth index for each slot.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
BassProvider = Callable[[BassGenerationContext], BassProviderResult]
~~~

**Used by** [generate_bass](generation.md#generate_bass)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L47)

## BassProviderResult

[JA](../../../../ja/sdk/reference/python/generation.md#bassproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#bassproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#bassproviderresult)

**When to use**　Choose the three bass notes with an external generator.

**What you get**　Identify the generator and return the root or fifth index for each slot.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
BassProviderResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `pitch_indices: tuple[int, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L41)

## CandidateGenerationInput

[JA](../../../../ja/sdk/reference/python/generation.md#candidategenerationinput) · [ES](../../../../es/sdk/reference/python/generation.md#candidategenerationinput) · [ZH](../../../../zh/sdk/reference/python/generation.md#candidategenerationinput)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
CandidateGenerationInput
~~~

**Public members**

| Declaration | Description |
|---|---|
| `project: OstfpInspection` | — |
| `context_id: str` | — |
| `context_path: str` | — |
| `context: ByteSequence` | — |
| `archive_identity: ArtifactIdentity` | — |
| `context_identity: ArtifactIdentity` | — |
| `scope: str` | — |

**Used by** [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L32)

## CandidateRenderDependency

[JA](../../../../ja/sdk/reference/python/generation.md#candidaterenderdependency) · [ES](../../../../es/sdk/reference/python/generation.md#candidaterenderdependency) · [ZH](../../../../zh/sdk/reference/python/generation.md#candidaterenderdependency)

**When to use**　Check which assets and documents a candidate render depends on.

**What you get**　List the referenced dependencies to select inputs for verification.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

~~~python
CandidateRenderDependency
~~~

**Public members**

| Declaration | Description |
|---|---|
| `render_id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `previous_score_sha256: str` | — |
| `candidate_score_sha256: str` | — |
| `output_asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L363)

## commit_generation_provider_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_candidate)

**When to use**　Record a candidate on the job before returning it from a service.

**What you get**　Obtain the commit result and hand over the candidate linked to its request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit a verified candidate and its next running Job State as one revision.

~~~python
commit_generation_provider_candidate(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, publication: bytes | bytearray, result_project: bytes | bytearray, state_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCandidateResult
~~~

**Call** `commit_generation_provider_candidate(storage, storage_key, expected_revision, service_namespace, requester, job_id, publication, result_project, state_message_id, max_bytes, max_message_bytes, limits)`

**Returns** `GenerationProviderCandidateResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2657) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## commit_generation_provider_job_state

[JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_job_state) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_job_state) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_job_state)

**When to use**　Commit progress or termination on a generation service.

**What you get**　Get the committed state update for later queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit a trusted worker update. Publication and cancellation use their dedicated operations.

~~~python
commit_generation_provider_job_state(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, message: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderJobStateResult
~~~

**Call** `commit_generation_provider_job_state(storage, storage_key, expected_revision, service_namespace, requester, job_id, message, max_bytes, max_message_bytes, limits)`

**Returns** `GenerationProviderJobStateResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2813) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L142)

## commit_generation_provider_submit

[JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_submit) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_submit) · [ZH](../../../../zh/sdk/reference/python/generation.md#commit_generation_provider_submit)

**When to use**　Record a request accepted by a generation service.

**What you get**　Get the committed intake result for subsequent job queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit an approved Submit before exposing its acceptance or replay response.

~~~python
commit_generation_provider_submit(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, service_namespace: str, requester: str, submit: GenerationSubmitBinding, request_path: str, proposed_job_id: str, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**Call** `commit_generation_provider_submit(storage, storage_key, expected_revision, service_namespace, requester, submit, request_path, proposed_job_id, response_message_id, max_bytes, max_message_bytes, limits)`

**Returns** `GenerationProviderSubmitResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2595) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L58)

## compare_candidate_frame_duration_limit

[JA](../../../../ja/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare Source Frames of bound PCM audio with a literal decimal Offer limit.

~~~python
compare_candidate_frame_duration_limit(archive: bytes | bytearray, limits: OstfpLimits, offer: bytes | bytearray, max_document_bytes: int, *, asset_id: str, start_frame: int, frame_count: int) -> str
~~~

**Call** `compare_candidate_frame_duration_limit(archive, limits, offer, max_document_bytes, asset_id=asset_id, start_frame=start_frame, frame_count=frame_count)`

**Returns** `str`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1851) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L522)

## compare_candidate_source_duration_limit

[JA](../../../../ja/sdk/reference/python/generation.md#compare_candidate_source_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_candidate_source_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_candidate_source_duration_limit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare a candidate Score's Source Tick range to the literal decimal Offer limit.

~~~python
compare_candidate_source_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, start_tick: int, duration_ticks: int) -> str
~~~

**Call** `compare_candidate_source_duration_limit(score, offer, max_document_bytes, start_tick=start_tick, duration_ticks=duration_ticks)`

**Returns** `str`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1831) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L476)

## compare_draft_visit_duration_limit

[JA](../../../../ja/sdk/reference/python/generation.md#compare_draft_visit_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_draft_visit_duration_limit) · [ZH](../../../../zh/sdk/reference/python/generation.md#compare_draft_visit_duration_limit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare a draft finite Visit range to an Offer's literal decimal duration limit.

~~~python
compare_draft_visit_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, performance_plan_id: str, visit_id: str, start_tick: int, duration_ticks: int) -> str
~~~

**Call** `compare_draft_visit_duration_limit(score, offer, max_document_bytes, performance_plan_id=performance_plan_id, visit_id=visit_id, start_tick=start_tick, duration_ticks=duration_ticks)`

**Returns** `str`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1869) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L479)

## correlate_generation_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#correlate_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#correlate_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#correlate_generation_candidate)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate delivery against a retained job without inventing a missing snapshot.

~~~python
correlate_generation_candidate(candidate: GenerationCandidateBinding, job: GenerationJobSnapshot, prior: GenerationCandidateBinding | None=None) -> GenerationCandidateCorrelation
~~~

**Call** `correlate_generation_candidate(candidate, job, prior)`

**Returns** `GenerationCandidateCorrelation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2298) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L51)

## correlate_generation_offer

[JA](../../../../ja/sdk/reference/python/generation.md#correlate_generation_offer) · [ES](../../../../es/sdk/reference/python/generation.md#correlate_generation_offer) · [ZH](../../../../zh/sdk/reference/python/generation.md#correlate_generation_offer)

**When to use**　Check a service's offer against a request.

**What you get**　Use the capability match to decide where to send the request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate the exact selected capability and one offer against discovery evidence.

~~~python
correlate_generation_offer(discovery: GenerationCapabilities, submit: GenerationSubmitBinding) -> GenerationOfferCorrelation
~~~

**Call** `correlate_generation_offer(discovery, submit)`

**Returns** `GenerationOfferCorrelation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1742) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L42)

## create_generation_exchange_ai_adapter

[JA](../../../../ja/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter) · [ES](../../../../es/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter) · [ZH](../../../../zh/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter)

**When to use**　Send an approved Generation Exchange request through a shared AI connection.

**What you get**　Create an adapter that sends a frozen Submit and correlates the status and cancellation of the same request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [DAW extensions](../../../../../OVERVIEW.md#daw-extensions)

Bind one authorized frozen Generation Exchange 1.1 Submit to an adapter.

~~~python
create_generation_exchange_ai_adapter(binding: GenerationSubmitBinding, scope_id: str, max_message_bytes: int, exchange: Callable[[ByteSequence], Awaitable[ByteSequence]], next_message_id: Callable[[], str], recover_submission: Callable[[ByteSequence], Awaitable[ByteSequence | None]] | None=None) -> _Transport
~~~

**Call** `create_generation_exchange_ai_adapter(binding, scope_id, max_message_bytes, exchange, next_message_id, recover_submission)`

**Returns** `_Transport`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_ai_adapter.py#L20) · [Operation contract](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L90)

## DraftAdoptionCheckpoint

[JA](../../../../ja/sdk/reference/python/generation.md#draftadoptioncheckpoint) · [ES](../../../../es/sdk/reference/python/generation.md#draftadoptioncheckpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftadoptioncheckpoint)

**When to use**　Track adoption of a generated candidate from its starting state.

**What you get**　Create an adoption checkpoint and read the saved adoption state later.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftAdoptionCheckpoint
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: str` | — |
| `project: ByteSequence` | — |
| `receipts: tuple[dict[str, object], ...]` | — |

**Used by** [read_draft_adoption](generation.md#read_draft_adoption)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L26)

## DraftCandidateRenderDependencies

[JA](../../../../ja/sdk/reference/python/generation.md#draftcandidaterenderdependencies) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidaterenderdependencies) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidaterenderdependencies)

**When to use**　Check which assets and documents a candidate render depends on.

**What you get**　List the referenced dependencies to select inputs for verification.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

~~~python
DraftCandidateRenderDependencies
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `original_score_identity: ArtifactIdentity` | — |
| `candidate_score_identity: ArtifactIdentity` | — |
| `dependencies: tuple[CandidateRenderDependency, ...]` | — |
| `scope: str` | — |

**Used by** [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L374)

## DraftCandidateRenderReplacementVerification

[JA](../../../../ja/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification)

**When to use**　Review the impact of a proposed render replacement.

**What you get**　Compare supported dependencies and package differences, including the saved audio under inspection.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

~~~python
DraftCandidateRenderReplacementVerification
~~~

**Public members**

| Declaration | Description |
|---|---|
| `previous_render_id: str` | — |
| `replacement_render_id: str` | — |
| `document_path: str` | — |
| `score_identity: ArtifactIdentity` | — |
| `previous_asset_id: str` | — |
| `previous_identity: ArtifactIdentity` | — |
| `asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |
| `source_identity: ArtifactIdentity` | — |
| `candidate_identity: ArtifactIdentity` | — |
| `scope: str` | — |

**Used by** [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L417)

## DraftCandidateReportReissueError

[JA](../../../../ja/sdk/reference/python/generation.md#draftcandidatereportreissueerror) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidatereportreissueerror) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftcandidatereportreissueerror)

**When to use**　Find why a replacement candidate's report cannot be reissued.

**What you get**　Distinguish the errors that blocked reissue in the caller.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftCandidateReportReissueError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, document_path: str, fields: tuple[str, ...]) -> None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L576) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

[JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationartifacts) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationartifacts) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationartifacts)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftGenerationArtifacts
~~~

**Public members**

| Declaration | Description |
|---|---|
| `project: bytes \| bytearray` | — |
| `context: bytes \| bytearray` | — |

**Used by** [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) · [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) · [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L127)

## DraftGenerationCandidate

[JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationcandidate) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationcandidate)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftGenerationCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `candidate: ByteSequence` | — |
| `context: ByteSequence` | — |
| `outcome: ByteSequence` | — |
| `verification: dict[str, object]` | — |

**Used by** [author_draft_generation_candidate](generation.md#author_draft_generation_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L355)

## DraftGenerationOutcomeVerification

[JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationoutcomeverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationoutcomeverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationoutcomeverification)

**When to use**　Record which candidate a generation request returned.

**What you get**　Create an Outcome or validate it against the supplied request and candidate materials.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftGenerationOutcomeVerification
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `verified_request: DraftGenerationRequestVerification` | — |
| `output_project: OstfpInspection` | — |

**Used by** [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L161)

## DraftGenerationRequestVerification

[JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationrequestverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationrequestverification) · [ZH](../../../../zh/sdk/reference/python/generation.md#draftgenerationrequestverification)

**When to use**　Request generation for a song and verify the source on receipt.

**What you get**　Create a Request or validate its correspondence with the supplied Context and ZIP.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
DraftGenerationRequestVerification
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `project: OstfpInspection` | — |

**Used by** [verify_draft_generation_request](generation.md#verify_draft_generation_request)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L98)

## generate_bass

[JA](../../../../ja/sdk/reference/python/generation.md#generate_bass) · [ES](../../../../es/sdk/reference/python/generation.md#generate_bass) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_bass)

**When to use**　Propose one bar of bass in the selected Clip.

**What you get**　Get one half note and two quarter notes from the requested root and the written fifth.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose a root and fifth pattern in one empty Bass Clip in a 3/4, 4/4 or 6/8 bar.

~~~python
generate_bass(source: bytes, request: BassGenerationRequest, max_byte_length: int, provider: BassProvider | None=None) -> BassCandidate
~~~

**Call** `generate_bass(source, request, max_byte_length, provider)`

**Returns** `BassCandidate`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L106) · [Operation contract](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-bass.py#L21)

## generate_harmony

[JA](../../../../ja/sdk/reference/python/generation.md#generate_harmony) · [ES](../../../../es/sdk/reference/python/generation.md#generate_harmony) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_harmony)

**When to use**　Propose a progression for four empty bars offline.

**What you get**　Get four chord proposals in an explicit major key. An injected provider uses the same Core representation.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose four Chords using the built-in offline recipe or a caller's provider.

~~~python
generate_harmony(source: bytes, request: HarmonyGenerationRequest, max_byte_length: int, provider: HarmonyProvider | None=None) -> HarmonyCandidate
~~~

**Call** `generate_harmony(source, request, max_byte_length, provider)`

**Returns** `HarmonyCandidate`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L229) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/compose-offline.py#L77)

## generate_melody

[JA](../../../../ja/sdk/reference/python/generation.md#generate_melody) · [ES](../../../../es/sdk/reference/python/generation.md#generate_melody) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_melody)

**When to use**　I want to propose a bar of melody in an existing empty clip.

**What you get**　Receive four quarter-note candidates from the chosen chord and register.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose one Note per beat within one empty melodic Clip in a 3/4, 4/4 or 6/8 bar.

~~~python
generate_melody(source: bytes, request: MelodyGenerationRequest, max_byte_length: int, provider: MelodyProvider | None=None) -> MelodyCandidate
~~~

**Call** `generate_melody(source, request, max_byte_length, provider)`

**Returns** `MelodyCandidate`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L261) · [Operation contract](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-melody.py#L24)

## generate_phrase

[JA](../../../../ja/sdk/reference/python/generation.md#generate_phrase) · [ES](../../../../es/sdk/reference/python/generation.md#generate_phrase) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_phrase)

**When to use**　Propose three parts together in one bar.

**What you get**　Receive Melody, Bass and Rhythm candidates tied to the same original Core.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Generate Melody, Bass and Rhythm candidates over one shared authored bar.

~~~python
generate_phrase(source: bytes, request: PhraseGenerationRequest, max_byte_length: int, providers: PhraseProviders | None=None) -> PhraseCandidate
~~~

**Call** `generate_phrase(source, request, max_byte_length, providers)`

**Returns** `PhraseCandidate`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L69) · [Operation contract](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Usage example](../../../../../../examples/sdk/compose-offline.py#L108)

## generate_rhythm

[JA](../../../../ja/sdk/reference/python/generation.md#generate_rhythm) · [ES](../../../../es/sdk/reference/python/generation.md#generate_rhythm) · [ZH](../../../../zh/sdk/reference/python/generation.md#generate_rhythm)

**When to use**　Generate a one-bar beat for the selected Drum Kit.

**What you get**　Specify the kick, snare and hi-hat Sound Slots and receive candidate Notes.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose a one-bar Rhythm for three explicit Drum Kit slots.

~~~python
generate_rhythm(source: bytes, request: RhythmGenerationRequest, max_byte_length: int, provider: RhythmProvider | None=None) -> RhythmCandidate
~~~

**Call** `generate_rhythm(source, request, max_byte_length, provider)`

**Returns** `RhythmCandidate`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L162) · [Operation contract](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-rhythm.py#L21)

## GenerationCancellationReply

[JA](../../../../ja/sdk/reference/python/generation.md#generationcancellationreply) · [ES](../../../../es/sdk/reference/python/generation.md#generationcancellationreply) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcancellationreply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationCancellationReply
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original_request: ByteSequence` | — |
| `disposition: str` | — |
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**Used by** [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2212)

## GenerationCandidateBinding

[JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatebinding) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatebinding) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatebinding)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationCandidateBinding
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `artifact: GenerationProjectArtifactInspection` | — |
| `published_at_sequence: int` | — |
| `candidate_id: str` | — |
| `job_id: str` | — |
| `request_id: str` | — |
| `request_sha256: str` | — |
| `base_context_bytes: ByteSequence` | — |
| `output_context_bytes: ByteSequence` | — |
| `base_context: OstfpInspection` | — |
| `output_context: OstfpInspection` | — |
| `active_context_status: str` | — |
| `base_context_status: str` | — |
| `output_selections: tuple[GenerationOutputSelection, ...]` | — |
| `missing_required_output_ids: tuple[object, ...]` | — |
| `resource_bindings: tuple[GenerationResourceBinding, ...]` | — |

**Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [validate_generation_candidate](generation.md#validate_generation_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L336)

## GenerationCandidateCorrelation

[JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatecorrelation) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatecorrelation) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatecorrelation)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationCandidateCorrelation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `status: str` | — |
| `candidate: GenerationCandidateBinding` | — |
| `job: GenerationJobSnapshot` | — |

**Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2292)

## GenerationCandidateDiagnostic

[JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatediagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatediagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcandidatediagnostic)

**When to use**　Show a generation failure or candidate issue to the user.

**What you get**　Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationCandidateDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: str` | — |
| `severity: str` | — |
| `status: str` | — |
| `output_id: object` | — |
| `requirement_id: object` | — |
| `pointer: str \| None` | — |
| `evidence_index: int \| None` | — |

**Used by** [validate_generation_candidate](generation.md#validate_generation_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1394)

## GenerationCapabilities

[JA](../../../../ja/sdk/reference/python/generation.md#generationcapabilities) · [ES](../../../../es/sdk/reference/python/generation.md#generationcapabilities) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationcapabilities)

**When to use**　Choose a generation service for a request.

**What you get**　Read the features and conditions declared by the provider.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationCapabilities
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original_request: ByteSequence` | — |
| `original_reply: ByteSequence` | — |
| `coverage: str` | — |
| `capability_ids: tuple[str, ...]` | — |

**Used by** [correlate_generation_offer](generation.md#correlate_generation_offer) · [inspect_generation_capabilities](generation.md#inspect_generation_capabilities)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1650)

## GenerationClientJob

[JA](../../../../ja/sdk/reference/python/generation.md#generationclientjob) · [ES](../../../../es/sdk/reference/python/generation.md#generationclientjob) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationclientjob)

**When to use**　Track a generation job from a client or service.

**What you get**　Keep requests associated with their jobs when handling state and replies.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationClientJob
~~~

**Public members**

| Declaration | Description |
|---|---|
| `history: GenerationJobHistory` | — |
| `diagnostics: tuple[GenerationDiagnosticNotice, ...]` | — |

**Used by** [inspect_generation_client_job](generation.md#inspect_generation_client_job)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2444)

## GenerationDiagnosticNotice

[JA](../../../../ja/sdk/reference/python/generation.md#generationdiagnosticnotice) · [ES](../../../../es/sdk/reference/python/generation.md#generationdiagnosticnotice) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationdiagnosticnotice)

**When to use**　Show a generation failure or candidate issue to the user.

**What you get**　Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationDiagnosticNotice
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `job_id: str \| None` | — |
| `request_sha256: str \| None` | — |
| `diagnostics: tuple[GenerationWireDiagnostic, ...]` | — |

**Used by** [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2392)

## GenerationJobHistory

[JA](../../../../ja/sdk/reference/python/generation.md#generationjobhistory) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobhistory) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobhistory)

**When to use**　Trace a generation job's state changes.

**What you get**　Read recorded transitions, intermediate updates and the terminal result.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationJobHistory
~~~

**Public members**

| Declaration | Description |
|---|---|
| `current: GenerationJobSnapshot` | — |
| `snapshots: tuple[GenerationJobSnapshot, ...]` | — |
| `candidates: tuple[GenerationCandidateCorrelation, ...]` | — |
| `missing_publication_ids: tuple[str, ...]` | — |

**Used by** [inspect_generation_job_history](generation.md#inspect_generation_job_history)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2325)

## GenerationJobProgress

[JA](../../../../ja/sdk/reference/python/generation.md#generationjobprogress) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobprogress) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobprogress)

**When to use**　Show progress during a long generation job.

**What you get**　Read the job state, progress and updates for display.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationJobProgress
~~~

**Public members**

| Declaration | Description |
|---|---|
| `phase_id: str` | — |
| `completed_units: int` | — |
| `total_units: int` | — |
| `unit: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1447)

## GenerationJobSnapshot

[JA](../../../../ja/sdk/reference/python/generation.md#generationjobsnapshot) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobsnapshot) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobsnapshot)

**When to use**　Show progress during a long generation job.

**What you get**　Read the job state, progress and updates for display.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationJobSnapshot
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `job_id: str` | — |
| `request_id: str` | — |
| `request_sha256: str` | — |
| `sequence: int` | — |
| `state: str` | — |
| `cancellation_requested: bool` | — |
| `candidate_ids: tuple[str, ...]` | — |
| `progress: GenerationJobProgress \| None` | — |

**Used by** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1455)

## GenerationJobUpdate

[JA](../../../../ja/sdk/reference/python/generation.md#generationjobupdate) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobupdate) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationjobupdate)

**When to use**　Show progress during a long generation job.

**What you get**　Read the job state, progress and updates for display.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationJobUpdate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**Used by** [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1475)

## GenerationOfferCorrelation

[JA](../../../../ja/sdk/reference/python/generation.md#generationoffercorrelation) · [ES](../../../../es/sdk/reference/python/generation.md#generationoffercorrelation) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationoffercorrelation)

**When to use**　Check a service's offer against a request.

**What you get**　Use the capability match to decide where to send the request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationOfferCorrelation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `capability_id: object` | — |
| `offer_id: object` | — |
| `status: str` | — |
| `findings: tuple[GenerationOfferFinding, ...]` | — |
| `resource_ids: tuple[str, ...]` | — |

**Used by** [correlate_generation_offer](generation.md#correlate_generation_offer)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1665)

## GenerationProjectArtifactInspection

[JA](../../../../ja/sdk/reference/python/generation.md#generationprojectartifactinspection) · [ES](../../../../es/sdk/reference/python/generation.md#generationprojectartifactinspection) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprojectartifactinspection)

**When to use**　Inspect project materials referenced by a generation exchange.

**What you get**　Inspect supplied materials for comparison with candidate or request references.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProjectArtifactInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `project: OstfpInspection` | — |

**Used by** [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) · [verify_generation_request_member](generation.md#verify_generation_request_member)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L39)

## GenerationProviderCandidateResult

[JA](../../../../ja/sdk/reference/python/generation.md#generationprovidercandidateresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidercandidateresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidercandidateresult)

**When to use**　Record a candidate on the job before returning it from a service.

**What you get**　Obtain the commit result and hand over the candidate linked to its request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProviderCandidateResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `publication: ByteSequence \| None` | — |
| `job_state: ByteSequence \| None` | — |

**Used by** [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2649)

## GenerationProviderCheckpoint

[JA](../../../../ja/sdk/reference/python/generation.md#generationprovidercheckpoint) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidercheckpoint)

**When to use**　Resume a generation service after it stops.

**What you get**　Save a checkpoint and restore the service records from it on restart.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProviderCheckpoint
~~~

**Public members**

| Declaration | Description |
|---|---|
| `ledger: GenerationSubmissionLedger` | — |
| `jobs: tuple[GenerationProviderJob, ...]` | — |

**Used by** [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2472)

## GenerationProviderJob

[JA](../../../../ja/sdk/reference/python/generation.md#generationproviderjob) · [ES](../../../../es/sdk/reference/python/generation.md#generationproviderjob) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationproviderjob)

**When to use**　Track a generation job from a client or service.

**What you get**　Keep requests associated with their jobs when handling state and replies.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProviderJob
~~~

**Public members**

| Declaration | Description |
|---|---|
| `requester: str` | — |
| `request_path: str` | — |
| `submit: GenerationSubmitBinding` | — |
| `history: GenerationJobHistory` | — |

**Used by** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2464)

## GenerationProviderJobStateResult

[JA](../../../../ja/sdk/reference/python/generation.md#generationproviderjobstateresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationproviderjobstateresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationproviderjobstateresult)

**When to use**　Commit progress or termination on a generation service.

**What you get**　Get the committed state update for later queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProviderJobStateResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `job_state: ByteSequence \| None` | — |

**Used by** [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2806)

## GenerationProviderSubmitResult

[JA](../../../../ja/sdk/reference/python/generation.md#generationprovidersubmitresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidersubmitresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationprovidersubmitresult)

**When to use**　Record a request accepted by a generation service.

**What you get**　Get the committed intake result for subsequent job queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationProviderSubmitResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `response: ByteSequence \| None` | — |

**Used by** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [respond_generation_provider_job](generation.md#respond_generation_provider_job)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2588)

## GenerationStatusReply

[JA](../../../../ja/sdk/reference/python/generation.md#generationstatusreply) · [ES](../../../../es/sdk/reference/python/generation.md#generationstatusreply) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationstatusreply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationStatusReply
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original_request: ByteSequence` | — |
| `reply_binding: str` | — |
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**Used by** [inspect_generation_status_reply](generation.md#inspect_generation_status_reply)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2254)

## GenerationSubmission

[JA](../../../../ja/sdk/reference/python/generation.md#generationsubmission) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmission) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmission)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationSubmission
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `disposition: str` | — |
| `job: GenerationJobSnapshot \| None` | — |

**Used by** [inspect_generation_submission](generation.md#inspect_generation_submission)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1468)

## GenerationSubmissionDecision

[JA](../../../../ja/sdk/reference/python/generation.md#generationsubmissiondecision) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmissiondecision) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmissiondecision)

**When to use**　Handle a resubmitted generation request.

**What you get**　Use intake history and its decision to relate the new submission to an earlier one.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationSubmissionDecision
~~~

**Public members**

| Declaration | Description |
|---|---|
| `disposition: str` | — |
| `job_id: str \| None` | — |
| `code: str \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1492)

## GenerationSubmissionLedger

[JA](../../../../ja/sdk/reference/python/generation.md#generationsubmissionledger) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmissionledger) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmissionledger)

**When to use**　Handle a resubmitted generation request.

**What you get**　Use intake history and its decision to relate the new submission to an earlier one.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Local ledger for authoritatively approved submissions in one service namespace.

~~~python
GenerationSubmissionLedger
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, service_namespace: str) -> None` | — |
| `service_namespace: str (property)` | — |
| `register(self, requester: str, submit: GenerationSubmitBinding, new_job_id: str) -> GenerationSubmissionDecision` | Registrate the certificated customer's production request and determine whether it is re-received or new job. Register an approved Submit for an identity authenticated by the host. |
| `expire(self, job_id: str) -> None` | The designated production jobs are treated as deadline. |
| `mark_state_lost(self) -> None` | Recording the loss of Job’s preservation status in the receipt book. |
| `active_job_ids(self) -> tuple[str, ...]` | List the IDs of the current work in the receipt book. |
| `verify_advances_from(self, previous: 'GenerationSubmissionLedger') -> None` | Check whether the changes from the old book to the present book match with history. |
| `verify_retained_job(self, requester: str, submit: GenerationSubmitBinding, job_id: str) -> None` | Make sure the saved job is correctly linked to the customer and the submitted content. |
| `checkpoint(self, max_bytes: int) -> ByteSequence` | Remove the current record as a checkpoint and save it for reopen. |
| `@classmethod restore(cls, service_namespace: str, source: bytes \| bytearray, max_bytes: int) -> 'GenerationSubmissionLedger'` | Read the saved checkpoint in the specified name space and start track again. |

**Used by** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1498) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## GenerationSubmitBinding

[JA](../../../../ja/sdk/reference/python/generation.md#generationsubmitbinding) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmitbinding) · [ZH](../../../../zh/sdk/reference/python/generation.md#generationsubmitbinding)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
GenerationSubmitBinding
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `request_bytes: ByteSequence` | — |
| `request_identity: ArtifactIdentity` | — |
| `project: GenerationProjectArtifactInspection` | — |
| `base_context: OstfpInspection` | — |
| `active_context_status: str` | — |
| `scope_anchors: tuple[GenerationScopeAnchor, ...]` | — |
| `resource_bindings: tuple[GenerationResourceBinding, ...]` | — |

**Used by** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [correlate_generation_offer](generation.md#correlate_generation_offer) · [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L95)

## HarmonyCandidate

[JA](../../../../ja/sdk/reference/python/generation.md#harmonycandidate) · [ES](../../../../es/sdk/reference/python/generation.md#harmonycandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonycandidate)

**When to use**　Review chords before changing the song.

**What you get**　Get the proposed chords for the explicit base Score and request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
HarmonyCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `request_id: str` | — |
| `context: HarmonyGenerationContext` | — |
| `provider: HarmonyProviderResult` | — |
| `chords: tuple[HarmonyGeneratedChord, ...]` | — |

**Used by** [generate_harmony](generation.md#generate_harmony) · [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) · [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L80)

## HarmonyCoreOutput

[JA](../../../../ja/sdk/reference/python/generation.md#harmonycoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#harmonycoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonycoreoutput)

**When to use**　Inspect the Score before and after generation.

**What you get**　Get original and output bytes, inspection and candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
HarmonyCoreOutput
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: HarmonyCandidate` | — |

**Used by** [materialize_harmony_candidate](generation.md#materialize_harmony_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L88)

## HarmonyGeneratedChord

[JA](../../../../ja/sdk/reference/python/generation.md#harmonygeneratedchord) · [ES](../../../../es/sdk/reference/python/generation.md#harmonygeneratedchord) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonygeneratedchord)

**When to use**　Display chord names and their saved positions.

**What you get**　Read the ID, start, duration, root and intervals in Core form.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
HarmonyGeneratedChord
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `label: str` | — |
| `root: tuple[str, int]` | — |
| `intervals: tuple[int, ...]` | — |
| `as_dict(self) -> dict[str, object]` | Convert job identification information into a dictionary that is easily compatible with other materials. Return the Core Chord object with its existing JSON field names. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L65)

## HarmonyGenerationContext

[JA](../../../../ja/sdk/reference/python/generation.md#harmonygenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#harmonygenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonygenerationcontext)

**When to use**　Let the Provider check the requested key, meter, bar positions and cadence.

**What you get**　Supplies the original byte identity, key, PPQ, range, fixed meter, cadence and seed. Distinguishes 3/4 from 6/8 when their bars have the same length.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
HarmonyGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `key: str` | — |
| `ppq: int` | — |
| `start_tick: int` | — |
| `ticks_per_bar: int` | — |
| `ending: Literal['tonic', 'dominant', 'plagal'] \| None` | — |
| `mode: Literal['major', 'minor', 'harmonic-minor'] \| None` | — |
| `seed: int \| None` | — |
| `meter: Literal['3/4', '4/4', '6/8'] \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L42)

## HarmonyGenerationRequest

[JA](../../../../ja/sdk/reference/python/generation.md#harmonygenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#harmonygenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonygenerationrequest)

**When to use**　Set the key, start, protected ranges and ending.

**What you get**　Request a four-bar candidate in major, natural minor or harmonic minor. Select a repeatable progression with a seed.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
HarmonyGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `start_tick: int` | — |
| `key: str` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |
| `ending: Literal['tonic', 'dominant', 'plagal'] \| None` | — |
| `mode: Literal['major', 'minor', 'harmonic-minor'] \| None` | — |
| `seed: int \| None` | — |

**Used by** [generate_harmony](generation.md#generate_harmony) · [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) · [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L31)

## HarmonyProvider

[JA](../../../../ja/sdk/reference/python/generation.md#harmonyprovider) · [ES](../../../../es/sdk/reference/python/generation.md#harmonyprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonyprovider)

**When to use**　Use a rule-based or external provider in the same generation workflow.

**What you get**　Provide a function that returns four scale degrees from the common input.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
HarmonyProvider = Callable[[HarmonyGenerationContext], HarmonyProviderResult]
~~~

**Used by** [generate_harmony](generation.md#generate_harmony)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L61) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## HarmonyProviderResult

[JA](../../../../ja/sdk/reference/python/generation.md#harmonyproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#harmonyproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#harmonyproviderresult)

**When to use**　Identify the engine and requested scale degrees.

**What you get**　Supply the engine ID, version and four degrees in bar order.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
HarmonyProviderResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `degrees: tuple[int, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L55)

## initialize_draft_adoption

[JA](../../../../ja/sdk/reference/python/generation.md#initialize_draft_adoption) · [ES](../../../../es/sdk/reference/python/generation.md#initialize_draft_adoption) · [ZH](../../../../zh/sdk/reference/python/generation.md#initialize_draft_adoption)

**When to use**　Track adoption of a generated candidate from its starting state.

**What you get**　Create an adoption checkpoint and read the saved adoption state later.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
initialize_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, project: bytes | bytearray, limits: OstfpLimits, max_bytes: int)
~~~

**Call** `initialize_draft_adoption(storage, namespace, project, limits, max_bytes)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L59) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1384)

## inspect_candidate_generation_input

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_candidate_generation_input) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_candidate_generation_input) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_candidate_generation_input)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Inspect the active candidate Generation context and pin the exact package examined.

~~~python
inspect_candidate_generation_input(source: bytes | bytearray, limits: OstfpLimits, context_id: str, expected_archive: ArtifactIdentity | None=None) -> CandidateGenerationInput
~~~

**Call** `inspect_candidate_generation_input(source, limits, context_id, expected_archive)`

**Returns** `CandidateGenerationInput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L42) · [Operation contract](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspect_draft_candidate_render_dependencies

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies)

**When to use**　Check which assets and documents a candidate render depends on.

**What you get**　List the referenced dependencies to select inputs for verification.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Inspect saved Render dependencies of a proposed Score without packaging a candidate.

~~~python
inspect_draft_candidate_render_dependencies(source: bytes | bytearray, limits: OstfpLimits, proposed_score: bytes | bytearray) -> DraftCandidateRenderDependencies
~~~

**Call** `inspect_draft_candidate_render_dependencies(source, limits, proposed_score)`

**Returns** `DraftCandidateRenderDependencies`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L397) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## inspect_edition_generation_context

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_edition_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_edition_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_edition_generation_context)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check the exact history-free musical snapshot declared by a full edition Generation document.

~~~python
inspect_edition_generation_context(project: OstfpInspection, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**Call** `inspect_edition_generation_context(project, snapshot_limits)`

**Returns** `BaselineActiveGenerationContextValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L506) · [Operation contract](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspect_generation_cancellation_reply

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_cancellation_reply) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_cancellation_reply) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_cancellation_reply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a cancellation acknowledgement without projecting a terminal outcome.

~~~python
inspect_generation_cancellation_reply(cancel_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationCancellationReply
~~~

**Call** `inspect_generation_cancellation_reply(cancel_request, reply, max_message_bytes, submit, previous)`

**Returns** `GenerationCancellationReply`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2220) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L129)

## inspect_generation_candidate_binding

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_candidate_binding) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_candidate_binding) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_candidate_binding)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a candidate notification and resolve its stored context resources.

~~~python
inspect_generation_candidate_binding(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str, project_source: bytes | bytearray, limits: OstfpLimits) -> GenerationCandidateBinding
~~~

**Call** `inspect_generation_candidate_binding(message, max_message_bytes, submit, expected_job_id, project_source, limits)`

**Returns** `GenerationCandidateBinding`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1338) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L46)

## inspect_generation_capabilities

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_capabilities) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_capabilities) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_capabilities)

**When to use**　Choose a generation service for a request.

**What you get**　Read the features and conditions declared by the provider.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Read one explicit discovery exchange and retain its exact request and response.

~~~python
inspect_generation_capabilities(request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int) -> GenerationCapabilities
~~~

**Call** `inspect_generation_capabilities(request, reply, max_message_bytes)`

**Returns** `GenerationCapabilities`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1707) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L41)

## inspect_generation_client_job

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_client_job) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_client_job) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_client_job)

**When to use**　Track a generation job from a client or service.

**What you get**　Keep requests associated with their jobs when handling state and replies.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Reconcile locally supplied job evidence without using diagnostics as state transitions.

~~~python
inspect_generation_client_job(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...], diagnostic_messages: tuple[bytes | bytearray, ...], max_diagnostic_bytes: int) -> GenerationClientJob
~~~

**Call** `inspect_generation_client_job(submit, snapshots, publications, diagnostic_messages, max_diagnostic_bytes)`

**Returns** `GenerationClientJob`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2449) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L54)

## inspect_generation_diagnostic

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_diagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_diagnostic) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_diagnostic)

**When to use**　Show a generation failure or candidate issue to the user.

**What you get**　Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Read a wire diagnostic and bind every identity the sender actually supplied.

~~~python
inspect_generation_diagnostic(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str | None=None, expected_reply_to: str | None=None) -> GenerationDiagnosticNotice
~~~

**Call** `inspect_generation_diagnostic(message, max_message_bytes, submit, expected_job_id, expected_reply_to)`

**Returns** `GenerationDiagnosticNotice`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2401) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_job_history

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_job_history) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_job_history) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_job_history)

**When to use**　Trace a generation job's state changes.

**What you get**　Read recorded transitions, intermediate updates and the terminal result.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Validate available history without synthesizing missing sequences.

~~~python
inspect_generation_job_history(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...]=()) -> GenerationJobHistory
~~~

**Call** `inspect_generation_job_history(submit, snapshots, publications)`

**Returns** `GenerationJobHistory`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2332) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L140)

## inspect_generation_job_state

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_job_state) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_job_state) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_job_state)

**When to use**　Show progress during a long generation job.

**What you get**　Read the job state, progress and updates for display.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Retain the highest bound Job State and distinguish stale delivery from replay.

~~~python
inspect_generation_job_state(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationJobUpdate
~~~

**Call** `inspect_generation_job_state(message, max_message_bytes, submit, previous)`

**Returns** `GenerationJobUpdate`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2161) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L52)

## inspect_generation_project_artifact

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_project_artifact) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_project_artifact) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_project_artifact)

**When to use**　Inspect project materials referenced by a generation exchange.

**What you get**　Inspect supplied materials for comparison with candidate or request references.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Inspect the ProjectArtifact descriptor from submit or candidate publication.

~~~python
inspect_generation_project_artifact(descriptor: object, source: bytes | bytearray, limits: OstfpLimits) -> GenerationProjectArtifactInspection
~~~

**Call** `inspect_generation_project_artifact(descriptor, source, limits)`

**Returns** `GenerationProjectArtifactInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L44) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_status_reply

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_status_reply) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_status_reply) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_status_reply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a polling reply to its actual request and the retained complete snapshot.

~~~python
inspect_generation_status_reply(status_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationStatusReply
~~~

**Call** `inspect_generation_status_reply(status_request, reply, max_message_bytes, submit, previous)`

**Returns** `GenerationStatusReply`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2262) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L116)

## inspect_generation_submission

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_submission) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_submission) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_submission)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate accepted, replayed or rejected Submission to the exact Submit.

~~~python
inspect_generation_submission(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding) -> GenerationSubmission
~~~

**Call** `inspect_generation_submission(message, max_message_bytes, submit)`

**Returns** `GenerationSubmission`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2128) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L35)

## inspect_generation_submit_binding

[JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_submit_binding) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_submit_binding) · [ZH](../../../../zh/sdk/reference/python/generation.md#inspect_generation_submit_binding)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check frozen Submit bytes and the independently obtained request project.

~~~python
inspect_generation_submit_binding(message: bytes | bytearray, max_message_bytes: int, max_request_bytes: int, project_source: bytes | bytearray, limits: OstfpLimits, request_path: str) -> GenerationSubmitBinding
~~~

**Call** `inspect_generation_submit_binding(message, max_message_bytes, max_request_bytes, project_source, limits, request_path)`

**Returns** `GenerationSubmitBinding`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L106) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L37)

## materialize_bass_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#materialize_bass_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_bass_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_bass_candidate)

**When to use**　Verify the bass candidate and create a separate Core.

**What you get**　Check the original Score and selection and receive Core with Notes added only in the target Clip.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Verify the candidate and return a separate Core with the selected Clip's Notes inserted.

~~~python
materialize_bass_candidate(source: bytes, request: BassGenerationRequest, candidate: BassCandidate, max_byte_length: int) -> BassCoreOutput
~~~

**Call** `materialize_bass_candidate(source, request, candidate, max_byte_length)`

**Returns** `BassCoreOutput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L126) · [Operation contract](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-bass.py#L22)

## materialize_harmony_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#materialize_harmony_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_harmony_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_harmony_candidate)

**When to use**　Check a chord candidate against the base Score and prepare a Core for review.

**What you get**　Verify scope, candidate and source bytes to obtain a Core with only its chord array extended.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Revalidate an authorized candidate and return a new standalone Score for review.

~~~python
materialize_harmony_candidate(source: bytes, request: HarmonyGenerationRequest, candidate: HarmonyCandidate, max_byte_length: int) -> HarmonyCoreOutput
~~~

**Call** `materialize_harmony_candidate(source, request, candidate, max_byte_length)`

**Returns** `HarmonyCoreOutput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L242) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/compose-offline.py#L87)

## materialize_melody_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#materialize_melody_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_melody_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_melody_candidate)

**When to use**　I want to verify a melody proposal and prepare a Core for review.

**What you get**　Verify the source bytes, selected scope and candidate, then receive a Core with notes inserted only in the target clip.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Recheck the candidate and return a separate Core with only the scoped Notes inserted.

~~~python
materialize_melody_candidate(source: bytes, request: MelodyGenerationRequest, candidate: MelodyCandidate, max_byte_length: int) -> MelodyCoreOutput
~~~

**Call** `materialize_melody_candidate(source, request, candidate, max_byte_length)`

**Returns** `MelodyCoreOutput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L285) · [Operation contract](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-melody.py#L37)

## materialize_phrase_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#materialize_phrase_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_phrase_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_phrase_candidate)

**When to use**　Apply three reviewed parts to the Score in one edit.

**What you get**　Check all parts against the same original bytes and receive a separate Core with notes in all three Clips.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Verify all three candidates against the original Core, then return one combined Core.

~~~python
materialize_phrase_candidate(source: bytes, request: PhraseGenerationRequest, candidate: PhraseCandidate, max_byte_length: int) -> PhraseCoreOutput
~~~

**Call** `materialize_phrase_candidate(source, request, candidate, max_byte_length)`

**Returns** `PhraseCoreOutput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L89) · [Operation contract](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Usage example](../../../../../../examples/sdk/compose-offline.py#L116)

## materialize_rhythm_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#materialize_rhythm_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_rhythm_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#materialize_rhythm_candidate)

**When to use**　Verify the beat candidate and apply it to the selected Clip.

**What you get**　Check the original Core and get a separate Core with slot Notes added only to the chosen Clip.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Verify the Rhythm candidate and return a separate Core with its selected Clip edited.

~~~python
materialize_rhythm_candidate(source: bytes, request: RhythmGenerationRequest, candidate: RhythmCandidate, max_byte_length: int) -> RhythmCoreOutput
~~~

**Call** `materialize_rhythm_candidate(source, request, candidate, max_byte_length)`

**Returns** `RhythmCoreOutput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L183) · [Operation contract](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-rhythm.py#L22)

## MelodyCandidate

[JA](../../../../ja/sdk/reference/python/generation.md#melodycandidate) · [ES](../../../../es/sdk/reference/python/generation.md#melodycandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodycandidate)

**When to use**　I want to view the timing and pitch of a melody before applying it.

**What you get**　Review proposed notes with clip-local ticks and MIDI pitch.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
MelodyCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `request_id: str` | — |
| `context: MelodyGenerationContext` | — |
| `provider: MelodyProviderResult` | — |
| `notes: tuple[MelodyGeneratedNote, ...]` | — |

**Used by** [generate_melody](generation.md#generate_melody) · [materialize_melody_candidate](generation.md#materialize_melody_candidate) · [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L72)

## MelodyCoreOutput

[JA](../../../../ja/sdk/reference/python/generation.md#melodycoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#melodycoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodycoreoutput)

**When to use**　I want to access the generated result and the original Core.

**What you get**　Receive the input, updated Core, inspection and verified candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
MelodyCoreOutput
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: MelodyCandidate` | — |

**Used by** [materialize_melody_candidate](generation.md#materialize_melody_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L80)

## MelodyGeneratedNote

[JA](../../../../ja/sdk/reference/python/generation.md#melodygeneratednote) · [ES](../../../../es/sdk/reference/python/generation.md#melodygeneratednote) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodygeneratednote)

**When to use**　I want to view the timing and pitch of a melody before applying it.

**What you get**　Review proposed notes with clip-local ticks and MIDI pitch.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
MelodyGeneratedNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `pitch: int` | — |
| `velocity: int \| None` | — |
| `as_dict(self) -> dict[str, object]` | Convert job identification information into a dictionary that is easily compatible with other materials. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L57)

## MelodyGenerationContext

[JA](../../../../ja/sdk/reference/python/generation.md#melodygenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#melodygenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodygenerationcontext)

**When to use**　I want the provider to see the source identity and allowed pitches.

**What you get**　Receive the position, three allowed pitches, PPQ and source Core identity.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
MelodyGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `chord_pitches: tuple[int, ...]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |
| `beat_ticks: int \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L33)

## MelodyGenerationRequest

[JA](../../../../ja/sdk/reference/python/generation.md#melodygenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#melodygenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodygenerationrequest)

**When to use**　I want to indicate the clip, position and register of the melody.

**What you get**　Pass a track, clip, bar, MIDI root pitch, optional velocity and protected ranges.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
MelodyGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `root_pitch: int` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**Used by** [generate_melody](generation.md#generate_melody) · [materialize_melody_candidate](generation.md#materialize_melody_candidate) · [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L22)

## MelodyProvider

[JA](../../../../ja/sdk/reference/python/generation.md#melodyprovider) · [ES](../../../../es/sdk/reference/python/generation.md#melodyprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodyprovider)

**When to use**　I want a custom provider to choose four notes within the bar.

**What you get**　Return four indices of allowed pitches and the engine identity.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
MelodyProvider = Callable[[MelodyGenerationContext], MelodyProviderResult]
~~~

**Used by** [generate_melody](generation.md#generate_melody)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L53)

## MelodyProviderResult

[JA](../../../../ja/sdk/reference/python/generation.md#melodyproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#melodyproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#melodyproviderresult)

**When to use**　I want a custom provider to choose four notes within the bar.

**What you get**　Return four indices of allowed pitches and the engine identity.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
MelodyProviderResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `pitch_indices: tuple[int, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L47)

## MusicalSnapshotProjection

[JA](../../../../ja/sdk/reference/python/generation.md#musicalsnapshotprojection) · [ES](../../../../es/sdk/reference/python/generation.md#musicalsnapshotprojection) · [ZH](../../../../zh/sdk/reference/python/generation.md#musicalsnapshotprojection)

**When to use**　Send musical state from the current production to an AI system.

**What you get**　Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
MusicalSnapshotProjection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `snapshot: OstfpInspection` | — |
| `omitted_member_paths: tuple[str, ...]` | — |

**Used by** [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L11)

## PhraseCandidate

[JA](../../../../ja/sdk/reference/python/generation.md#phrasecandidate) · [ES](../../../../es/sdk/reference/python/generation.md#phrasecandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#phrasecandidate)

**When to use**　Compare the three proposals before applying them.

**What you get**　Inspect the original Core identity and each part's candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
PhraseCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `request_id: str` | — |
| `base_identity: ArtifactIdentity` | — |
| `melody: MelodyCandidate` | — |
| `bass: BassCandidate` | — |
| `rhythm: RhythmCandidate` | — |

**Used by** [generate_phrase](generation.md#generate_phrase) · [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) · [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L33)

## PhraseCoreOutput

[JA](../../../../ja/sdk/reference/python/generation.md#phrasecoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#phrasecoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#phrasecoreoutput)

**When to use**　Inspect the original and the Core with the combined edit.

**What you get**　Receive the Core to save, the original, the inspection and the verified Phrase.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
PhraseCoreOutput
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: PhraseCandidate` | — |

**Used by** [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L42)

## PhraseGenerationRequest

[JA](../../../../ja/sdk/reference/python/generation.md#phrasegenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#phrasegenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#phrasegenerationrequest)

**When to use**　Select the three generation targets within the same bar.

**What you get**　Combine requests for Melody, Bass and Rhythm on distinct Tracks.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
PhraseGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `melody: MelodyGenerationRequest` | — |
| `bass: BassGenerationRequest` | — |
| `rhythm: RhythmGenerationRequest` | — |

**Used by** [generate_phrase](generation.md#generate_phrase) · [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) · [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L18)

## PhraseProviders

[JA](../../../../ja/sdk/reference/python/generation.md#phraseproviders) · [ES](../../../../es/sdk/reference/python/generation.md#phraseproviders) · [ZH](../../../../zh/sdk/reference/python/generation.md#phraseproviders)

**When to use**　Replace the generator for one part.

**What you get**　Supply a Provider for the chosen part and use the built-in engines for the others.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
PhraseProviders
~~~

**Public members**

| Declaration | Description |
|---|---|
| `melody: MelodyProvider \| None` | — |
| `bass: BassProvider \| None` | — |
| `rhythm: RhythmProvider \| None` | — |

**Used by** [generate_phrase](generation.md#generate_phrase)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L26)

## project_ostfp_musical_snapshot

[JA](../../../../ja/sdk/reference/python/generation.md#project_ostfp_musical_snapshot) · [ES](../../../../es/sdk/reference/python/generation.md#project_ostfp_musical_snapshot) · [ZH](../../../../zh/sdk/reference/python/generation.md#project_ostfp_musical_snapshot)

**When to use**　Send musical state from the current production to an AI system.

**What you get**　Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Keep the Score and supported active musical owners, including assets also used by history.

~~~python
project_ostfp_musical_snapshot(source: bytes | bytearray, limits: OstfpLimits) -> MusicalSnapshotProjection
~~~

**Call** `project_ostfp_musical_snapshot(source, limits)`

**Returns** `MusicalSnapshotProjection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L30) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4331)

## read_draft_adoption

[JA](../../../../ja/sdk/reference/python/generation.md#read_draft_adoption) · [ES](../../../../es/sdk/reference/python/generation.md#read_draft_adoption) · [ZH](../../../../zh/sdk/reference/python/generation.md#read_draft_adoption)

**When to use**　Track adoption of a generated candidate from its starting state.

**What you get**　Create an adoption checkpoint and read the saved adoption state later.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~python
read_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int) -> DraftAdoptionCheckpoint | None
~~~

**Call** `read_draft_adoption(storage, namespace, max_bytes)`

**Returns** `DraftAdoptionCheckpoint | None`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L32) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft_adoption_replay.py#L28)

## read_generation_provider_submission

[JA](../../../../ja/sdk/reference/python/generation.md#read_generation_provider_submission) · [ES](../../../../es/sdk/reference/python/generation.md#read_generation_provider_submission) · [ZH](../../../../zh/sdk/reference/python/generation.md#read_generation_provider_submission)

**When to use**　Recover a generation reply lost after the provider accepted the request.

**What you get**　Read the saved job matching the authenticated requester and exact Submit bytes and recover its reply without starting another job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Recover the authenticated requester's retained Submission without creating work.

~~~python
read_generation_provider_submission(storage: EfficientCheckpointStorage, storage_key: str, service_namespace: str, requester: str, original_submit: bytes | bytearray, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits, *, authorize: Callable[[], bool] | None=None) -> ByteSequence | None
~~~

**Call** `read_generation_provider_submission(storage, storage_key, service_namespace, requester, original_submit, response_message_id, max_bytes, max_message_bytes, limits, authorize=authorize)`

**Returns** `ByteSequence | None`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2861) · [Operation contract](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L79)

## respond_generation_provider_job

[JA](../../../../ja/sdk/reference/python/generation.md#respond_generation_provider_job) · [ES](../../../../es/sdk/reference/python/generation.md#respond_generation_provider_job) · [ZH](../../../../zh/sdk/reference/python/generation.md#respond_generation_provider_job)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Reply to a job control request using the authenticated host's requester scope.

~~~python
respond_generation_provider_job(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, message: bytes | bytearray, response_message_id: str, allow_cancel: bool, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**Call** `respond_generation_provider_job(storage, storage_key, expected_revision, service_namespace, requester, message, response_message_id, allow_cancel, max_bytes, max_message_bytes, limits)`

**Returns** `GenerationProviderSubmitResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2723) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L63)

## restore_generation_provider_checkpoint

[JA](../../../../ja/sdk/reference/python/generation.md#restore_generation_provider_checkpoint) · [ES](../../../../es/sdk/reference/python/generation.md#restore_generation_provider_checkpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#restore_generation_provider_checkpoint)

**When to use**　Resume a generation service after it stops.

**What you get**　Save a checkpoint and restore the service records from it on restart.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Restore and recheck original messages and archives in a joint provider checkpoint.

~~~python
restore_generation_provider_checkpoint(service_namespace: str, source: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCheckpoint
~~~

**Call** `restore_generation_provider_checkpoint(service_namespace, source, max_bytes, max_message_bytes, limits)`

**Returns** `GenerationProviderCheckpoint`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2483) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L150)

## RhythmCandidate

[JA](../../../../ja/sdk/reference/python/generation.md#rhythmcandidate) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmcandidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmcandidate)

**When to use**　Preview the drum timing and sound slots before applying.

**What you get**　Read the candidate onset, duration and Sound Slot ID.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
RhythmCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `request_id: str` | — |
| `context: RhythmGenerationContext` | — |
| `provider: RhythmProviderResult` | — |
| `notes: tuple[RhythmGeneratedNote, ...]` | — |

**Used by** [generate_rhythm](generation.md#generate_rhythm) · [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L76)

## RhythmCoreOutput

[JA](../../../../ja/sdk/reference/python/generation.md#rhythmcoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmcoreoutput) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmcoreoutput)

**When to use**　Inspect the drum score before and after applying the verified candidate.

**What you get**　Get the original, updated Core, inspection result and verified candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
RhythmCoreOutput
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: RhythmCandidate` | — |

**Used by** [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L84)

## RhythmGeneratedNote

[JA](../../../../ja/sdk/reference/python/generation.md#rhythmgeneratednote) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmgeneratednote) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmgeneratednote)

**When to use**　Preview the drum timing and sound slots before applying.

**What you get**　Read the candidate onset, duration and Sound Slot ID.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
RhythmGeneratedNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `sound_slot_id: str` | — |
| `velocity: int \| None` | — |
| `as_dict(self) -> dict[str, object]` | Convert job identification information into a dictionary that is easily compatible with other materials. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L61)

## RhythmGenerationContext

[JA](../../../../ja/sdk/reference/python/generation.md#rhythmgenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmgenerationcontext) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmgenerationcontext)

**When to use**　Supply rhythm scope and sounds to an external provider.

**What you get**　Supply the original Score identity, timeline position, kit ID and authorized slot IDs.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
RhythmGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `kit_id: str` | — |
| `slot_ids: tuple[str, str, str]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L30)

## RhythmGenerationRequest

[JA](../../../../ja/sdk/reference/python/generation.md#rhythmgenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmgenerationrequest) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmgenerationrequest)

**When to use**　Choose the drum Clip, bar, kit and slots.

**What you get**　Supply the Track and Clip, kit ID, three Sound Slot IDs and the start position.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
RhythmGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `kit_id: str` | — |
| `kick_slot_id: str` | — |
| `snare_slot_id: str` | — |
| `hat_slot_id: str` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**Used by** [generate_rhythm](generation.md#generate_rhythm) · [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L16)

## RhythmHit

[JA](../../../../ja/sdk/reference/python/generation.md#rhythmhit) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmhit) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmhit)

**When to use**　Choose the Drum Kit hits in another generator.

**What you get**　Return an eighth-note position and slot index for each hit.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Select one eighth-note step and a slot index within the three role assignments.

~~~python
RhythmHit
~~~

**Public members**

| Declaration | Description |
|---|---|
| `step: int` | — |
| `slot_index: int` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L44)

## RhythmProvider

[JA](../../../../ja/sdk/reference/python/generation.md#rhythmprovider) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmprovider) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmprovider)

**When to use**　Choose the Drum Kit hits in another generator.

**What you get**　Return an eighth-note position and slot index for each hit.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
RhythmProvider = Callable[[RhythmGenerationContext], RhythmProviderResult]
~~~

**Used by** [generate_rhythm](generation.md#generate_rhythm)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L57)

## RhythmProviderResult

[JA](../../../../ja/sdk/reference/python/generation.md#rhythmproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmproviderresult) · [ZH](../../../../zh/sdk/reference/python/generation.md#rhythmproviderresult)

**When to use**　Choose the Drum Kit hits in another generator.

**What you get**　Return an eighth-note position and slot index for each hit.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~python
RhythmProviderResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `hits: tuple[RhythmHit, ...]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L51)

## save_generation_provider_checkpoint

[JA](../../../../ja/sdk/reference/python/generation.md#save_generation_provider_checkpoint) · [ES](../../../../es/sdk/reference/python/generation.md#save_generation_provider_checkpoint) · [ZH](../../../../zh/sdk/reference/python/generation.md#save_generation_provider_checkpoint)

**When to use**　Resume a generation service after it stops.

**What you get**　Save a checkpoint and restore the service records from it on restart.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Validate and atomically publish one complete provider checkpoint.

~~~python
save_generation_provider_checkpoint(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, ledger: GenerationSubmissionLedger, jobs: tuple[GenerationProviderJob, ...], max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> EfficientCheckpointWrite
~~~

**Call** `save_generation_provider_checkpoint(storage, storage_key, expected_revision, ledger, jobs, max_bytes, max_message_bytes, limits)`

**Returns** `EfficientCheckpointWrite`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2531) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L154)

## validate_baseline_active_generation_context

[JA](../../../../ja/sdk/reference/python/generation.md#validate_baseline_active_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#validate_baseline_active_generation_context) · [ZH](../../../../zh/sdk/reference/python/generation.md#validate_baseline_active_generation_context)

**When to use**　Check that a saved generation Context still matches the song.

**What you get**　Read the active Context check and the locations of any problems.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Validate the selected active context without requiring an exchange request.

~~~python
validate_baseline_active_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**Call** `validate_baseline_active_generation_context(source, limits, snapshot_limits)`

**Returns** `BaselineActiveGenerationContextValidation`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L493) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1087)

## validate_generation_candidate

[JA](../../../../ja/sdk/reference/python/generation.md#validate_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#validate_generation_candidate) · [ZH](../../../../zh/sdk/reference/python/generation.md#validate_generation_candidate)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Report local diagnostics while retaining the candidate and its original evidence.

~~~python
validate_generation_candidate(binding: GenerationCandidateBinding) -> tuple[GenerationCandidateDiagnostic, ...]
~~~

**Call** `validate_generation_candidate(binding)`

**Returns** `tuple[GenerationCandidateDiagnostic, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1404) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_generation_exchange.py#L50)

## verify_draft_candidate_render_replacement

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement)

**When to use**　Review the impact of a proposed render replacement.

**What you get**　Compare supported dependencies and package differences, including the saved audio under inspection.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Check independently supplied replacement bindings without admitting a Note-only candidate.

~~~python
verify_draft_candidate_render_replacement(source: bytes | bytearray, source_limits: OstfpLimits, candidate: bytes | bytearray, candidate_limits: OstfpLimits, proposed_score: bytes | bytearray, previous_render_id: str, replacement_render_id: str) -> DraftCandidateRenderReplacementVerification
~~~

**Call** `verify_draft_candidate_render_replacement(source, source_limits, candidate, candidate_limits, proposed_score, previous_render_id, replacement_render_id)`

**Returns** `DraftCandidateRenderReplacementVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L443) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_draft_generation_note_scope

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_note_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_note_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_note_scope)

**When to use**　Check whether an arrangement candidate changed only the permitted passage.

**What you get**　Inspect note ranges or package differences to decide whether to accept the candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check Score-only Note differences after exact outcome verification.

~~~python
verify_draft_generation_note_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**Call** `verify_draft_generation_note_scope(base, output, limits, request, outcome, max_document_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L209) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_generation_outcome

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_outcome) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_outcome) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_outcome)

**When to use**　Record which candidate a generation request returned.

**What you get**　Create an Outcome or validate it against the supplied request and candidate materials.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify a received outcome without applying or adopting the candidate.

~~~python
verify_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> DraftGenerationOutcomeVerification
~~~

**Call** `verify_draft_generation_outcome(base, output, limits, request, outcome, max_document_bytes)`

**Returns** `DraftGenerationOutcomeVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L168) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1648)

## verify_draft_generation_package_scope

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_package_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_package_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_package_scope)

**When to use**　Check whether an arrangement candidate changed only the permitted passage.

**What you get**　Inspect note ranges or package differences to decide whether to accept the candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify a bounded package delta, including exact dependent digest updates.

~~~python
verify_draft_generation_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**Call** `verify_draft_generation_package_scope(base, output, limits, request, outcome, max_document_bytes)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L268) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1671)

## verify_draft_generation_request

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_request) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_request) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_generation_request)

**When to use**　Request generation for a song and verify the source on receipt.

**What you get**　Create a Request or validate its correspondence with the supplied Context and ZIP.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify an external generation request with the supplied context and ZIP.

~~~python
verify_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, request: bytes | bytearray, max_document_bytes: int) -> DraftGenerationRequestVerification
~~~

**Call** `verify_draft_generation_request(source, limits, context, request, max_document_bytes)`

**Returns** `DraftGenerationRequestVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L104) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L1373)

## verify_draft_render_replacement_package_scope

[JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope)

**When to use**　Review the impact of a proposed render replacement.

**What you get**　Compare supported dependencies and package differences, including the saved audio under inspection.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Verify a single replacement Render package delta and the exact bound generation outcome.

~~~python
verify_draft_render_replacement_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**Call** `verify_draft_render_replacement_package_scope(base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L481) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_generation_request_member

[JA](../../../../ja/sdk/reference/python/generation.md#verify_generation_request_member) · [ES](../../../../es/sdk/reference/python/generation.md#verify_generation_request_member) · [ZH](../../../../zh/sdk/reference/python/generation.md#verify_generation_request_member)

**When to use**　Compare a separately received request with the one stored in a package.

**What you get**　Check the Request bytes at the explicitly supplied member path.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate the exact Request bytes at a caller-selected package member path.

~~~python
verify_generation_request_member(artifact: GenerationProjectArtifactInspection, path: str, request_sha256: object, request_byte_length: object) -> ByteSequence
~~~

**Call** `verify_generation_request_member(artifact, path, request_sha256, request_byte_length)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L61) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
