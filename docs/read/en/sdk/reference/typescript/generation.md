# TypeScript · Track generation inputs, candidates and adoption

[![English](../../../../../images/nav/lang-en.svg)](generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/generation.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/generation.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/typescript/generation.md)



Track generation inputs, candidates and adoption

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [adoptDraftDspFallbackReplacement](#adoptdraftdspfallbackreplacement) | Adopt a generated candidate that uses a DSP fallback render. | Check the fallback asset and binding before proceeding with supported adoption. |
| [adoptDraftGenerationCandidate](#adoptdraftgenerationcandidate) | Adopt a reviewed generation candidate into a project. | Check adoption conditions and obtain the resulting state. Use validation for inspection alone. |
| [adoptDraftRenderReplacementCandidate](#adoptdraftrenderreplacementcandidate) | Replace an older render with a verified candidate. | Get the adoption state of the supported render exchange. |
| [AiConnectionManager](#aiconnectionmanager) | Reuse an authorized AI connection from a DAW or plug-in and check the same job after disconnecting. | Match the client, provider and scope to block late replies after disconnect and prevent duplicate submissions. |
| [attachBaselineGenerationContext](#attachbaselinegenerationcontext) | Deliver a generated 5.4 Context with the project. | Get a package that contains the specified Context and can be read by another app. |
| [authorBaselineGenerationContext](#authorbaselinegenerationcontext) | Specify the input song for a 5.4 generation service. | Create a Context bound to the specified song snapshot. |
| [authorDraftGenerationCandidate](#authordraftgenerationcandidate) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [authorDraftGenerationOutcome](#authordraftgenerationoutcome) | Record which candidate a generation request returned. | Create an Outcome or validate it against the supplied request and candidate materials. |
| [authorDraftGenerationRequest](#authordraftgenerationrequest) | Request generation for a song and verify the source on receipt. | Create a Request or validate its correspondence with the supplied Context and ZIP. |
| [BassCandidate](#basscandidate) | Preview bass timing and pitch before applying the candidate | Read Clip-local onset and duration in ticks and MIDI pitch. |
| [BassGeneratedNote](#bassgeneratednote) | Preview bass timing and pitch before applying the candidate | Read Clip-local onset and duration in ticks and MIDI pitch. |
| [BassGenerationContext](#bassgenerationcontext) | Supply authorized bass pitches to an external provider | Read the original Score identity, root and fifth pitches, bar, Clip location and PPQ. |
| [BassGenerationRequest](#bassgenerationrequest) | Specify the insertion point and root pitch for bass | Supply the existing Track, empty Clip, bar start and MIDI root. |
| [BassProvider](#bassprovider) | Choose the three bass notes with an external generator | Identify the generator and return the root or fifth index for each slot. |
| [BassProviderResult](#bassproviderresult) | Choose the three bass notes with an external generator | Identify the generator and return the root or fifth index for each slot. |
| [commitGenerationProviderCandidate](#commitgenerationprovidercandidate) | Record a candidate on the job before returning it from a service. | Obtain the commit result and hand over the candidate linked to its request. |
| [commitGenerationProviderJobState](#commitgenerationproviderjobstate) | Commit progress or termination on a generation service. | Get the committed state update for later queries. |
| [commitGenerationProviderSubmit](#commitgenerationprovidersubmit) | Record a request accepted by a generation service. | Get the committed intake result for subsequent job queries. |
| [compareCandidateFrameDurationLimit](#comparecandidateframedurationlimit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [compareCandidateSourceDurationLimit](#comparecandidatesourcedurationlimit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [compareDraftVisitDurationLimit](#comparedraftvisitdurationlimit) | Check whether a musical interval fits a generation request's duration limit. | Compare the limit with frames, a source-score range or a performance Visit on the supported clock. |
| [correlateGenerationCandidate](#correlategenerationcandidate) | Check that a candidate arrangement belongs to the expected job. | Compare the candidate identity with the original request and job. |
| [correlateGenerationOffer](#correlategenerationoffer) | Check a service's offer against a request. | Use the capability match to decide where to send the request. |
| [createGenerationExchangeAiAdapter](#creategenerationexchangeaiadapter) | Send an approved Generation Exchange request through a shared AI connection. | Create an adapter that sends a frozen Submit and correlates the status and cancellation of the same request. |
| [DraftCandidateReportReissueError](#draftcandidatereportreissueerror) | Find why a replacement candidate's report cannot be reissued. | Distinguish the errors that blocked reissue in the caller. |
| [DraftGenerationArtifacts](#draftgenerationartifacts) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [DraftGenerationInput](#draftgenerationinput) | Check the input documents and song before submitting a generation job. | Inspect the versioned generation Context or input binding to identify the referenced song. |
| [generateBass](#generatebass) | Propose one bar of bass in the selected Clip | Get one half note and two quarter notes from the requested root and the written fifth. |
| [generateHarmony](#generateharmony) | Propose a progression for four empty bars offline | Get four chord proposals in an explicit major key. An injected provider uses the same Core representation. |
| [generateMelody](#generatemelody) | I want to propose a bar of melody in an existing empty clip | Receive four quarter-note candidates from the chosen chord and register. |
| [generatePhrase](#generatephrase) | Propose three parts together in one bar | Receive Melody, Bass and Rhythm candidates tied to the same original Core. |
| [generateRhythm](#generaterhythm) | Generate a one-bar beat for the selected Drum Kit | Specify the kick, snare and hi-hat Sound Slots and receive candidate Notes. |
| [GenerationCandidateDiagnostic](#generationcandidatediagnostic) | Show a generation failure or candidate issue to the user. | Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate. |
| [GenerationProjectArtifactInspection](#generationprojectartifactinspection) | Inspect project materials referenced by a generation exchange. | Inspect supplied materials for comparison with candidate or request references. |
| [GenerationProviderJob](#generationproviderjob) | Track a generation job from a client or service. | Keep requests associated with their jobs when handling state and replies. |
| [GenerationSubmissionLedger](#generationsubmissionledger) | Handle a resubmitted generation request. | Use intake history and its decision to relate the new submission to an earlier one. |
| [HarmonyCandidate](#harmonycandidate) | Review chords before changing the song | Get the proposed chords for the explicit base Score and request. |
| [HarmonyGeneratedChord](#harmonygeneratedchord) | Display chord names and their saved positions | Read the ID, start, duration, root and intervals in Core form. |
| [HarmonyGenerationContext](#harmonygenerationcontext) | Let the Provider check the requested key, meter, bar positions and cadence. | Supplies the original byte identity, key, PPQ, range, fixed meter, cadence and seed. Distinguishes 3/4 from 6/8 when their bars have the same length. |
| [HarmonyGenerationRequest](#harmonygenerationrequest) | Set the key, start, protected ranges and ending | Request a four-bar candidate in major, natural minor or harmonic minor. Select a repeatable progression with a seed. |
| [HarmonyProvider](#harmonyprovider) | Use a rule-based or external provider in the same generation workflow | Provide a function that returns four scale degrees from the common input. |
| [HarmonyProviderResult](#harmonyproviderresult) | Identify the engine and requested scale degrees | Supply the engine ID, version and four degrees in bar order. |
| [initializeDraftAdoption](#initializedraftadoption) | Track adoption of a generated candidate from its starting state. | Create an adoption checkpoint and read the saved adoption state later. |
| [inspectCandidateGenerationInput](#inspectcandidategenerationinput) | Check the input documents and song before submitting a generation job. | Inspect the versioned generation Context or input binding to identify the referenced song. |
| [inspectDraftCandidateRenderDependencies](#inspectdraftcandidaterenderdependencies) | Check which assets and documents a candidate render depends on. | List the referenced dependencies to select inputs for verification. |
| [inspectEditionGenerationContext](#inspecteditiongenerationcontext) | Check the input documents and song before submitting a generation job. | Inspect the versioned generation Context or input binding to identify the referenced song. |
| [inspectGenerationCancellationReply](#inspectgenerationcancellationreply) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [inspectGenerationCandidateBinding](#inspectgenerationcandidatebinding) | Check that a candidate arrangement belongs to the expected job. | Compare the candidate identity with the original request and job. |
| [inspectGenerationCapabilities](#inspectgenerationcapabilities) | Choose a generation service for a request. | Read the features and conditions declared by the provider. |
| [inspectGenerationClientJob](#inspectgenerationclientjob) | Track a generation job from a client or service. | Keep requests associated with their jobs when handling state and replies. |
| [inspectGenerationDiagnostic](#inspectgenerationdiagnostic) | Show a generation failure or candidate issue to the user. | Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate. |
| [inspectGenerationJobHistory](#inspectgenerationjobhistory) | Trace a generation job's state changes. | Read recorded transitions, intermediate updates and the terminal result. |
| [inspectGenerationJobState](#inspectgenerationjobstate) | Show progress during a long generation job. | Read the job state, progress and updates for display. |
| [inspectGenerationProjectArtifact](#inspectgenerationprojectartifact) | Inspect project materials referenced by a generation exchange. | Inspect supplied materials for comparison with candidate or request references. |
| [inspectGenerationStatusReply](#inspectgenerationstatusreply) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [inspectGenerationSubmission](#inspectgenerationsubmission) | Check what a submitted generation request refers to. | Trace the submission and request identities to detect a mix-up with another request. |
| [inspectGenerationSubmitBinding](#inspectgenerationsubmitbinding) | Check what a submitted generation request refers to. | Trace the submission and request identities to detect a mix-up with another request. |
| [materializeBassCandidate](#materializebasscandidate) | Verify the bass candidate and create a separate Core | Check the original Score and selection and receive Core with Notes added only in the target Clip. |
| [materializeHarmonyCandidate](#materializeharmonycandidate) | Check a chord candidate against the base Score and prepare a Core for review | Verify scope, candidate and source bytes to obtain a Core with only its chord array extended. |
| [materializeMelodyCandidate](#materializemelodycandidate) | I want to verify a melody proposal and prepare a Core for review | Verify the source bytes, selected scope and candidate, then receive a Core with notes inserted only in the target clip. |
| [materializePhraseCandidate](#materializephrasecandidate) | Apply three reviewed parts to the Score in one edit | Check all parts against the same original bytes and receive a separate Core with notes in all three Clips. |
| [materializeRhythmCandidate](#materializerhythmcandidate) | Verify the beat candidate and apply it to the selected Clip | Check the original Core and get a separate Core with slot Notes added only to the chosen Clip. |
| [MelodyCandidate](#melodycandidate) | I want to view the timing and pitch of a melody before applying it | Review proposed notes with clip-local ticks and MIDI pitch. |
| [MelodyGeneratedNote](#melodygeneratednote) | I want to view the timing and pitch of a melody before applying it | Review proposed notes with clip-local ticks and MIDI pitch. |
| [MelodyGenerationContext](#melodygenerationcontext) | I want the provider to see the source identity and allowed pitches | Receive the position, three allowed pitches, PPQ and source Core identity. |
| [MelodyGenerationRequest](#melodygenerationrequest) | I want to indicate the clip, position and register of the melody | Pass a track, clip, bar, MIDI root pitch, optional velocity and protected ranges. |
| [MelodyProvider](#melodyprovider) | I want a custom provider to choose four notes within the bar | Return four indices of allowed pitches and the engine identity. |
| [MelodyProviderResult](#melodyproviderresult) | I want a custom provider to choose four notes within the bar | Return four indices of allowed pitches and the engine identity. |
| [PhraseCandidate](#phrasecandidate) | Compare the three proposals before applying them | Inspect the original Core identity and each part's candidate. |
| [PhraseGenerationRequest](#phrasegenerationrequest) | Select the three generation targets within the same bar | Combine requests for Melody, Bass and Rhythm on distinct Tracks. |
| [PhraseProviders](#phraseproviders) | Replace the generator for one part | Supply a Provider for the chosen part and use the built-in engines for the others. |
| [projectOstfpMusicalSnapshot](#projectostfpmusicalsnapshot) | Send musical state from the current production to an AI system. | Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer. |
| [readDraftAdoption](#readdraftadoption) | Track adoption of a generated candidate from its starting state. | Create an adoption checkpoint and read the saved adoption state later. |
| [readGenerationProviderSubmission](#readgenerationprovidersubmission) | Recover a generation reply lost after the provider accepted the request. | Read the saved job matching the authenticated requester and exact Submit bytes and recover its reply without starting another job. |
| [respondGenerationProviderJob](#respondgenerationproviderjob) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [restoreGenerationProviderCheckpoint](#restoregenerationprovidercheckpoint) | Resume a generation service after it stops. | Save a checkpoint and restore the service records from it on restart. |
| [RhythmCandidate](#rhythmcandidate) | Preview the drum timing and sound slots before applying | Read the candidate onset, duration and Sound Slot ID. |
| [RhythmGeneratedNote](#rhythmgeneratednote) | Preview the drum timing and sound slots before applying | Read the candidate onset, duration and Sound Slot ID. |
| [RhythmGenerationContext](#rhythmgenerationcontext) | Supply rhythm scope and sounds to an external provider | Supply the original Score identity, timeline position, kit ID and authorized slot IDs. |
| [RhythmGenerationRequest](#rhythmgenerationrequest) | Choose the drum Clip, bar, kit and slots | Supply the Track and Clip, kit ID, three Sound Slot IDs and the start position. |
| [RhythmHit](#rhythmhit) | Choose the Drum Kit hits in another generator | Return an eighth-note position and slot index for each hit. |
| [RhythmProvider](#rhythmprovider) | Choose the Drum Kit hits in another generator | Return an eighth-note position and slot index for each hit. |
| [RhythmProviderResult](#rhythmproviderresult) | Choose the Drum Kit hits in another generator | Return an eighth-note position and slot index for each hit. |
| [saveGenerationProviderCheckpoint](#savegenerationprovidercheckpoint) | Resume a generation service after it stops. | Save a checkpoint and restore the service records from it on restart. |
| [validateBaselineActiveGenerationContext](#validatebaselineactivegenerationcontext) | Check that a saved generation Context still matches the song. | Read the active Context check and the locations of any problems. |
| [validateGenerationCandidate](#validategenerationcandidate) | Share an AI arrangement as a candidate for comparison or adoption. | Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio. |
| [verifyDraftCandidateRenderReplacement](#verifydraftcandidaterenderreplacement) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [verifyDraftGenerationNoteScope](#verifydraftgenerationnotescope) | Check whether an arrangement candidate changed only the permitted passage. | Inspect note ranges or package differences to decide whether to accept the candidate. |
| [verifyDraftGenerationOutcome](#verifydraftgenerationoutcome) | Record which candidate a generation request returned. | Create an Outcome or validate it against the supplied request and candidate materials. |
| [verifyDraftGenerationPackageScope](#verifydraftgenerationpackagescope) | Check whether an arrangement candidate changed only the permitted passage. | Inspect note ranges or package differences to decide whether to accept the candidate. |
| [verifyDraftGenerationRequest](#verifydraftgenerationrequest) | Request generation for a song and verify the source on receipt. | Create a Request or validate its correspondence with the supplied Context and ZIP. |
| [verifyDraftRenderReplacementPackageScope](#verifydraftrenderreplacementpackagescope) | Review the impact of a proposed render replacement. | Compare supported dependencies and package differences, including the saved audio under inspection. |
| [verifyGenerationRequestMember](#verifygenerationrequestmember) | Compare a separately received request with the one stored in a package. | Check the Request bytes at the explicitly supplied member path. |

## adoptDraftDspFallbackReplacement

[JA](../../../../ja/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement)

**When to use**　Adopt a generated candidate that uses a DSP fallback render.

**What you get**　Check the fallback asset and binding before proceeding with supported adoption.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

Atomically adopt a verified Portable DSP fallback replacement and record its receipt.

~~~typescript
adoptDraftDspFallbackReplacement(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**Call** `await adoptDraftDspFallbackReplacement(storage, namespace, maxBytes, adoptionId, source, expected, candidate, limits, alternativeId)`

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/native-adoption.ts#L91) · [Operation contract](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adoptDraftGenerationCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate)

**When to use**　Adopt a reviewed generation candidate into a project.

**What you get**　Check adoption conditions and obtain the resulting state. Use validation for inspection alone.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~typescript
adoptDraftGenerationCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**Call** `await adoptDraftGenerationCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes)`

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/native-adoption.ts#L60) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L52)

## adoptDraftRenderReplacementCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate)

**When to use**　Replace an older render with a verified candidate.

**What you get**　Get the adoption state of the supported render exchange.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Explicit adoption for a package with a verified single-Render replacement.

~~~typescript
adoptDraftRenderReplacementCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**Call** `await adoptDraftRenderReplacementCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/native-adoption.ts#L75) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1107)

## AiConnectionManager

[JA](../../../../ja/sdk/reference/typescript/generation.md#aiconnectionmanager) · [ES](../../../../es/sdk/reference/typescript/generation.md#aiconnectionmanager) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#aiconnectionmanager)

**When to use**　Reuse an authorized AI connection from a DAW or plug-in and check the same job after disconnecting.

**What you get**　Match the client, provider and scope to block late replies after disconnect and prevent duplicate submissions.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [DAW extensions](../../../../../OVERVIEW.md#daw-extensions)

Trusted application-side lifecycle for AI provider adapters. No network or credentials.

~~~typescript
AiConnectionManager
~~~

**Public members**

| Declaration | Description |
|---|---|
| `connect(grant: Grant, transport: Transport): string` | Register the authorized provider and scope and obtain a connection ID bound to the caller. Register an authorized, negotiated grant and an adapter already bound to that provider. |
| `disconnect(clientId: string, connectionId: string): void` | End the grant immediately; any provider job may continue. |
| `submit(clientId: string, connectionId: string, request: ApprovedRequest, recordAttempt?: (attempt: Attempt) => Promise<boolean>): Promise<Job>` | Send the approved data and check the status of the returned job. Send immutable bytes whose disclosure the application has already approved. |
| `resume(clientId: string, connectionId: string, request: ApprovedRequest, retained: Attempt): Promise<Job>` | Recover a journaled request on a newly authorized connection using a read-only provider lookup. |
| `status(clientId: string, connectionId: string, requestId: string): Promise<Job>` | Check the same request and provider job without starting a new generation. Check an existing job with a current grant for the same client, route and scope. |
| `cancel(clientId: string, connectionId: string, requestId: string): Promise<Job>` | Ask the provider to cancel and check whether it confirmed cancellation. Ask to cancel; only a provider response with state cancelled confirms cancellation. |

[Declaration](../../../../../../sdk/typescript/src/ai-connection.ts#L33) · [Operation contract](../../API_REFERENCE.md#manage-a-shared-ai-connection)

## attachBaselineGenerationContext

[JA](../../../../ja/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext)

**When to use**　Deliver a generated 5.4 Context with the project.

**What you get**　Get a package that contains the specified Context and can be read by another app.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent.

~~~typescript
attachBaselineGenerationContext(parentSource: Uint8Array, parentLimits: OstfpLimits, snapshotSource: Uint8Array, snapshotLimits: OstfpLimits, input: BaselineGenerationContextInput & { readonly documentPath: string; readonly snapshotPath: string; readonly assetId: string }): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OpenedOstfp<...>; }>>
~~~

**Call** `await attachBaselineGenerationContext(parentSource, parentLimits, snapshotSource, snapshotLimits, input)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OpenedOstfp<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L287) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3641)

## authorBaselineGenerationContext

[JA](../../../../ja/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext)

**When to use**　Specify the input song for a 5.4 generation service.

**What you get**　Create a Context bound to the specified song snapshot.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot.

~~~typescript
authorBaselineGenerationContext(source: Uint8Array, limits: OstfpLimits, input: BaselineGenerationContextInput): Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>
~~~

**Call** `await authorBaselineGenerationContext(source, limits, input)`

**Returns** `Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L259) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3621)

## authorDraftGenerationCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#authordraftgenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#authordraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authordraftgenerationcandidate)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Package a proposed Score and verify its Note scope before returning the candidate.

~~~typescript
authorDraftGenerationCandidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, proposedScore: Uint8Array, input: { contextId: string; outcomeId: string; maxDocumentBytes: number; evidenceIds?: Partial<Record<PackageEvidenceRole, string>>; archiveExpressionReports?: readonly string[] }): Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>
~~~

**Call** `await authorDraftGenerationCandidate(base, limits, request, proposedScore, input)`

**Returns** `Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L520) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../examples/sdk/generation_from_history.mjs#L48)

## authorDraftGenerationOutcome

[JA](../../../../ja/sdk/reference/typescript/generation.md#authordraftgenerationoutcome) · [ES](../../../../es/sdk/reference/typescript/generation.md#authordraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authordraftgenerationoutcome)

**When to use**　Record which candidate a generation request returned.

**What you get**　Create an Outcome or validate it against the supplied request and candidate materials.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Bind a verified request to a distinct output project and context.

~~~typescript
authorDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, maxDocumentBytes: number, id: string): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>
~~~

**Call** `await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)`

**Returns** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L114) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L42)

## authorDraftGenerationRequest

[JA](../../../../ja/sdk/reference/typescript/generation.md#authordraftgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#authordraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#authordraftgenerationrequest)

**When to use**　Request generation for a song and verify the source on receipt.

**What you get**　Create a Request or validate its correspondence with the supplied Context and ZIP.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Bind a single Track and Score Tick interval to exact context bytes.

~~~typescript
authorDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, input: DraftGenerationInput): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>
~~~

**Call** `await authorDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)`

**Returns** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L54) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L40)

## BassCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#basscandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#basscandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#basscandidate)

**When to use**　Preview bass timing and pitch before applying the candidate.

**What you get**　Read Clip-local onset and duration in ticks and MIDI pitch.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
BassCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `requestId: string` | — |
| `context: BassGenerationContext` | — |
| `provider: BassProviderResult` | — |
| `notes: readonly BassGeneratedNote[]` | — |

**Used by** [generateBass](generation.md#generatebass) · [materializeBassCandidate](generation.md#materializebasscandidate)

[Declaration](../../../../../../sdk/typescript/src/bass-generation.ts#L35)

## BassGeneratedNote

[JA](../../../../ja/sdk/reference/typescript/generation.md#bassgeneratednote) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassgeneratednote) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassgeneratednote)

**When to use**　Preview bass timing and pitch before applying the candidate.

**What you get**　Read Clip-local onset and duration in ticks and MIDI pitch.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

A Note with a Clip-local start and duration in ticks.

~~~typescript
type BassGeneratedNote = MelodyGeneratedNote
~~~

[Declaration](../../../../../../sdk/typescript/src/bass-generation.ts#L8)

## BassGenerationContext

[JA](../../../../ja/sdk/reference/typescript/generation.md#bassgenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassgenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassgenerationcontext)

**When to use**　Supply authorized bass pitches to an external provider.

**What you get**　Read the original Score identity, root and fifth pitches, bar, Clip location and PPQ.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
BassGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `bassPitches: readonly [number, number]` | Root and written fifth in the requested root's register. |
| `beatsPerBar?: 2 \| 3` | Two dotted-quarter beats in 6/8, or three quarter beats in 3/4. Omission means four quarter beats. |
| `meter?: "6/8"` | — |
| `beatTicks?: number` | Dotted-quarter duration in Source Ticks for 6/8. Otherwise use ppq. |

[Declaration](../../../../../../sdk/typescript/src/bass-generation.ts#L10)

## BassGenerationRequest

[JA](../../../../ja/sdk/reference/typescript/generation.md#bassgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassgenerationrequest)

**When to use**　Specify the insertion point and root pitch for bass.

**What you get**　Supply the existing Track, empty Clip, bar start and MIDI root.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
type BassGenerationRequest = MelodyGenerationRequest
~~~

**Used by** [generateBass](generation.md#generatebass) · [materializeBassCandidate](generation.md#materializebasscandidate)

[Declaration](../../../../../../sdk/typescript/src/bass-generation.ts#L7)

## BassProvider

[JA](../../../../ja/sdk/reference/typescript/generation.md#bassprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassprovider)

**When to use**　Choose the three bass notes with an external generator.

**What you get**　Identify the generator and return the root or fifth index for each slot.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
type BassProvider = (context: BassGenerationContext) => BassProviderResult | Promise<BassProviderResult>
~~~

**Used by** [generateBass](generation.md#generatebass)

[Declaration](../../../../../../sdk/typescript/src/bass-generation.ts#L33)

## BassProviderResult

[JA](../../../../ja/sdk/reference/typescript/generation.md#bassproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#bassproviderresult)

**When to use**　Choose the three bass notes with an external generator.

**What you get**　Identify the generator and return the root or fifth index for each slot.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
BassProviderResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `pitchIndices: readonly number[]` | One index into bassPitches for each note slot. Fixed 3/4 and 6/8 bars use two slots. |

[Declaration](../../../../../../sdk/typescript/src/bass-generation.ts#L26)

## commitGenerationProviderCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate)

**When to use**　Record a candidate on the job before returning it from a service.

**What you get**　Obtain the commit result and hand over the candidate linked to its request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit a verified candidate and its next running Job State as one revision.

~~~typescript
commitGenerationProviderCandidate(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, publication: Uint8Array, resultProject: Uint8Array, stateMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>
~~~

**Call** `await commitGenerationProviderCandidate(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, publication, resultProject, stateMessageId, maxBytes, maxMessageBytes, limits)`

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2249) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L240)

## commitGenerationProviderJobState

[JA](../../../../ja/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate) · [ES](../../../../es/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate)

**When to use**　Commit progress or termination on a generation service.

**What you get**　Get the committed state update for later queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit a trusted worker update. Publication and cancellation flags use their dedicated operations.

~~~typescript
commitGenerationProviderJobState(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, message: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>
~~~

**Call** `await commitGenerationProviderJobState(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, message, maxBytes, maxMessageBytes, limits)`

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2356) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L266)

## commitGenerationProviderSubmit

[JA](../../../../ja/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit) · [ES](../../../../es/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit)

**When to use**　Record a request accepted by a generation service.

**What you get**　Get the committed intake result for subsequent job queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit an approved Submit before exposing its acceptance or replay response.

~~~typescript
commitGenerationProviderSubmit(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, serviceNamespace: string, requester: string, submit: InspectedSubmit, requestPath: string, proposedJobId: string, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>
~~~

**Call** `await commitGenerationProviderSubmit(storage, storageKey, expectedRevision, serviceNamespace, requester, submit, requestPath, proposedJobId, responseMessageId, maxBytes, maxMessageBytes, limits)`

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2197) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L132)

## compareCandidateFrameDurationLimit

[JA](../../../../ja/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit) · [ES](../../../../es/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare a range in the bound PCM source's own frame clock with a literal Offer limit.

~~~typescript
compareCandidateFrameDurationLimit(archive: Uint8Array, limits: OstfpLimits, offer: Uint8Array, maxDocumentBytes: number, selection: { assetId: string; startFrame: number; frameCount: number }): Promise<"within-limit" | "incompatible">
~~~

**Call** `await compareCandidateFrameDurationLimit(archive, limits, offer, maxDocumentBytes, selection)`

**Returns** `Promise<"within-limit" | "incompatible">`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1461) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L153)

## compareCandidateSourceDurationLimit

[JA](../../../../ja/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit) · [ES](../../../../es/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare a candidate Score's Source Tick range to the literal decimal Offer limit.

~~~typescript
compareCandidateSourceDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**Call** `compareCandidateSourceDurationLimit(score, offer, maxDocumentBytes, selection)`

**Returns** `"within-limit" | "incompatible"`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1436) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L80)

## compareDraftVisitDurationLimit

[JA](../../../../ja/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit) · [ES](../../../../es/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare a draft finite Visit range to an Offer's literal decimal duration limit.

~~~typescript
compareDraftVisitDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { performancePlanId: string; visitId: string; startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**Call** `compareDraftVisitDurationLimit(score, offer, maxDocumentBytes, selection)`

**Returns** `"within-limit" | "incompatible"`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1477) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L82)

## correlateGenerationCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#correlategenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#correlategenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#correlategenerationcandidate)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate delivery against a retained job without inventing a missing snapshot.

~~~typescript
correlateGenerationCandidate(candidate: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>, job: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>, prior?: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...
~~~

**Call** `correlateGenerationCandidate(candidate, job, prior)`

**Returns** `Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1952) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L42)

## correlateGenerationOffer

[JA](../../../../ja/sdk/reference/typescript/generation.md#correlategenerationoffer) · [ES](../../../../es/sdk/reference/typescript/generation.md#correlategenerationoffer) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#correlategenerationoffer)

**When to use**　Check a service's offer against a request.

**What you get**　Use the capability match to decide where to send the request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate the exact selected capability and one offer against discovery evidence.

~~~typescript
correlateGenerationOffer(discovery: ReturnType<typeof inspectGenerationCapabilities>, submit: InspectedSubmit): Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>
~~~

**Call** `correlateGenerationOffer(discovery, submit)`

**Returns** `Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1333) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L33)

## createGenerationExchangeAiAdapter

[JA](../../../../ja/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter) · [ES](../../../../es/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter)

**When to use**　Send an approved Generation Exchange request through a shared AI connection.

**What you get**　Create an adapter that sends a frozen Submit and correlates the status and cancellation of the same request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [DAW extensions](../../../../../OVERVIEW.md#daw-extensions)

Bind one authorized frozen Generation Exchange 1.1 Submit to an AI connection adapter.

~~~typescript
createGenerationExchangeAiAdapter(binding: Binding, scopeId: string, maxMessageBytes: number, exchange: (message: ByteSequence) => Promise<ByteSequence>, nextMessageId: () => string, recoverSubmission?: (original: ByteSequence) => Promise<ByteSequence | undefined>): Transport
~~~

**Call** `createGenerationExchangeAiAdapter(binding, scopeId, maxMessageBytes, exchange, nextMessageId, recoverSubmission)`

**Returns** `Transport`

[Declaration](../../../../../../sdk/typescript/src/generation-ai-adapter.ts#L16) · [Operation contract](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L142)

## DraftCandidateReportReissueError

[JA](../../../../ja/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror) · [ES](../../../../es/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror)

**When to use**　Find why a replacement candidate's report cannot be reissued.

**What you get**　Distinguish the errors that blocked reissue in the caller.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
DraftCandidateReportReissueError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `documentPath: string` | — |
| `fields: readonly string[]` | — |
| `constructor(documentPath: string, fields: readonly string[]): DraftCandidateReportReissueError` | — |

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L507) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

[JA](../../../../ja/sdk/reference/typescript/generation.md#draftgenerationartifacts) · [ES](../../../../es/sdk/reference/typescript/generation.md#draftgenerationartifacts) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#draftgenerationartifacts)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
DraftGenerationArtifacts
~~~

**Public members**

| Declaration | Description |
|---|---|
| `project: Uint8Array` | — |
| `context: Uint8Array` | — |

**Used by** [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) · [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) · [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) · [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope)

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L109)

## DraftGenerationInput

[JA](../../../../ja/sdk/reference/typescript/generation.md#draftgenerationinput) · [ES](../../../../es/sdk/reference/typescript/generation.md#draftgenerationinput) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#draftgenerationinput)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
DraftGenerationInput
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `trackId: string` | — |
| `startTick: number` | — |
| `durationTicks: number` | — |
| `instruction: string` | — |

**Used by** [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) · [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest)

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L11)

## generateBass

[JA](../../../../ja/sdk/reference/typescript/generation.md#generatebass) · [ES](../../../../es/sdk/reference/typescript/generation.md#generatebass) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generatebass)

**When to use**　Propose one bar of bass in the selected Clip.

**What you get**　Get one half note and two quarter notes from the requested root and the written fifth.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose a root and fifth pattern in one empty Bass Clip in a 3/4, 4/4 or 6/8 bar.

~~~typescript
generateBass(source: Uint8Array, request: BassGenerationRequest, maxByteLength: number, provider?: BassProvider): Promise<BassCandidate>
~~~

**Call** `await generateBass(source, request, maxByteLength, provider)`

**Returns** `Promise<BassCandidate>`

[Declaration](../../../../../../sdk/typescript/src/bass-generation.ts#L79) · [Operation contract](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-bass.mjs#L18)

## generateHarmony

[JA](../../../../ja/sdk/reference/typescript/generation.md#generateharmony) · [ES](../../../../es/sdk/reference/typescript/generation.md#generateharmony) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generateharmony)

**When to use**　Propose a progression for four empty bars offline.

**What you get**　Get four chord proposals in an explicit major key. An injected provider uses the same Core representation.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose four Chords from a standalone Core using the offline recipe or an injected provider.

~~~typescript
generateHarmony(source: Uint8Array, request: HarmonyGenerationRequest, maxByteLength: number, provider?: HarmonyProvider): Promise<HarmonyCandidate>
~~~

**Call** `await generateHarmony(source, request, maxByteLength, provider)`

**Returns** `Promise<HarmonyCandidate>`

[Declaration](../../../../../../sdk/typescript/src/music-generation.ts#L238) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/compose-offline.mjs#L114)

## generateMelody

[JA](../../../../ja/sdk/reference/typescript/generation.md#generatemelody) · [ES](../../../../es/sdk/reference/typescript/generation.md#generatemelody) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generatemelody)

**When to use**　I want to propose a bar of melody in an existing empty clip.

**What you get**　Receive four quarter-note candidates from the chosen chord and register.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose one Note per beat within one existing empty melodic Clip in a 3/4, 4/4 or 6/8 bar.

~~~typescript
generateMelody(source: Uint8Array, request: MelodyGenerationRequest, maxByteLength: number, provider?: MelodyProvider): Promise<MelodyCandidate>
~~~

**Call** `await generateMelody(source, request, maxByteLength, provider)`

**Returns** `Promise<MelodyCandidate>`

[Declaration](../../../../../../sdk/typescript/src/melody-generation.ts#L250) · [Operation contract](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-melody.mjs#L20)

## generatePhrase

[JA](../../../../ja/sdk/reference/typescript/generation.md#generatephrase) · [ES](../../../../es/sdk/reference/typescript/generation.md#generatephrase) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generatephrase)

**When to use**　Propose three parts together in one bar.

**What you get**　Receive Melody, Bass and Rhythm candidates tied to the same original Core.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Generate Melody, Bass and Rhythm candidates over one shared authored bar.

~~~typescript
generatePhrase(source: Uint8Array, request: PhraseGenerationRequest, maxByteLength: number, providers?: PhraseProviders): Promise<PhraseCandidate>
~~~

**Call** `await generatePhrase(source, request, maxByteLength, providers)`

**Returns** `Promise<PhraseCandidate>`

[Declaration](../../../../../../sdk/typescript/src/phrase-generation.ts#L62) · [Operation contract](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Usage example](../../../../../../examples/sdk/compose-offline.mjs#L158)

## generateRhythm

[JA](../../../../ja/sdk/reference/typescript/generation.md#generaterhythm) · [ES](../../../../es/sdk/reference/typescript/generation.md#generaterhythm) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generaterhythm)

**When to use**　Generate a one-bar beat for the selected Drum Kit.

**What you get**　Specify the kick, snare and hi-hat Sound Slots and receive candidate Notes.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose a one-bar Rhythm for three explicit Drum Kit slots.

~~~typescript
generateRhythm(source: Uint8Array, request: RhythmGenerationRequest, maxByteLength: number, provider?: RhythmProvider): Promise<RhythmCandidate>
~~~

**Call** `await generateRhythm(source, request, maxByteLength, provider)`

**Returns** `Promise<RhythmCandidate>`

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L134) · [Operation contract](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-rhythm.mjs#L22)

## GenerationCandidateDiagnostic

[JA](../../../../ja/sdk/reference/typescript/generation.md#generationcandidatediagnostic) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationcandidatediagnostic) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationcandidatediagnostic)

**When to use**　Show a generation failure or candidate issue to the user.

**What you get**　Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
GenerationCandidateDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: "missing-required-output" \| "context-projection" \| "resource-binding" \| "output-selection" \| "output-coverage" \| "audio-dependency" \| "score-dependency"` | — |
| `severity: "error" \| "warning"` | — |
| `status: string` | — |
| `outputId?: unknown` | — |
| `requirementId?: unknown` | — |
| `pointer?: string` | — |
| `evidenceIndex?: number` | — |

**Used by** [validateGenerationCandidate](generation.md#validategenerationcandidate)

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1097)

## GenerationProjectArtifactInspection

[JA](../../../../ja/sdk/reference/typescript/generation.md#generationprojectartifactinspection) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationprojectartifactinspection) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationprojectartifactinspection)

**When to use**　Inspect project materials referenced by a generation exchange.

**What you get**　Inspect supplied materials for comparison with candidate or request references.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
GenerationProjectArtifactInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `archiveIdentity: Readonly<ArtifactIdentity>` | — |
| `project: OstfpInspection` | — |

**Used by** [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember)

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L23)

## GenerationProviderJob

[JA](../../../../ja/sdk/reference/typescript/generation.md#generationproviderjob) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationproviderjob) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationproviderjob)

**When to use**　Track a generation job from a client or service.

**What you get**　Keep requests associated with their jobs when handling state and replies.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
GenerationProviderJob
~~~

**Public members**

| Declaration | Description |
|---|---|
| `requester: string` | — |
| `requestPath: string` | — |
| `submit: InspectedSubmit` | — |
| `history: GenerationHistory` | — |

**Used by** [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2083)

## GenerationSubmissionLedger

[JA](../../../../ja/sdk/reference/typescript/generation.md#generationsubmissionledger) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationsubmissionledger) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#generationsubmissionledger)

**When to use**　Handle a resubmitted generation request.

**What you get**　Use intake history and its decision to relate the new submission to an earlier one.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Local ledger for authoritatively approved submissions in one durable service namespace.

~~~typescript
GenerationSubmissionLedger
~~~

**Public members**

| Declaration | Description |
|---|---|
| `constructor(readonly serviceNamespace: string): GenerationSubmissionLedger` | — |
| `register(requester: string, submit: InspectedSubmit, newJobId: string): Readonly<{ disposition: "rejected"; code: "SERVICE_STATE_LOST"; }> \| Readonly<{ disposition: "rejected"; code: "IDEMPOTENCY_CONFLICT"; }> \| Readonly<{ disposition: "rejected"; code: "REQUEST_ID_CONFLICT"; }> \| Readonly<...> \| Readonly<...> \| Readonly<...>` | Registrate the certificated customer's production request and determine whether it is re-received or new job. Register an approved Submit. The requester identity is supplied by the authenticated host. |
| `expire(jobId: string): void` | The designated production jobs are treated as deadline. |
| `markStateLost(): void` | Recording the loss of Job’s preservation status in the receipt book. |
| `activeJobIds(): readonly string[]` | List the IDs of the current work in the receipt book. |
| `verifyAdvancesFrom(previous: GenerationSubmissionLedger): void` | Check whether the changes from the old book to the present book match with history. |
| `verifyRetainedJob(requester: string, submit: InspectedSubmit, jobId: string): void` | Make sure the saved job is correctly linked to the customer and the submitted content. |
| `checkpoint(maxBytes: number): ByteSequence` | Remove the current record as a checkpoint and save it for reopen. |
| `static restore(serviceNamespace: string, source: Uint8Array, maxBytes: number): GenerationSubmissionLedger` | Read the saved checkpoint in the specified name space and start track again. |

**Used by** [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) · [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1121) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## HarmonyCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#harmonycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonycandidate)

**When to use**　Review chords before changing the song.

**What you get**　Get the proposed chords for the explicit base Score and request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
HarmonyCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `requestId: string` | — |
| `context: HarmonyGenerationContext` | — |
| `provider: HarmonyProviderResult` | — |
| `chords: readonly HarmonyGeneratedChord[]` | — |

**Used by** [generateHarmony](generation.md#generateharmony) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) · [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate)

[Declaration](../../../../../../sdk/typescript/src/music-generation.ts#L56)

## HarmonyGeneratedChord

[JA](../../../../ja/sdk/reference/typescript/generation.md#harmonygeneratedchord) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonygeneratedchord) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonygeneratedchord)

**When to use**　Display chord names and their saved positions.

**What you get**　Read the ID, start, duration, root and intervals in Core form.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
HarmonyGeneratedChord
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `label: string` | — |
| `root: Pitch` | — |
| `intervals: readonly number[]` | — |

[Declaration](../../../../../../sdk/typescript/src/music-generation.ts#L47)

## HarmonyGenerationContext

[JA](../../../../ja/sdk/reference/typescript/generation.md#harmonygenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonygenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonygenerationcontext)

**When to use**　Let the Provider check the requested key, meter, bar positions and cadence.

**What you get**　Supplies the original byte identity, key, PPQ, range, fixed meter, cadence and seed. Distinguishes 3/4 from 6/8 when their bars have the same length.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
HarmonyGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `key: string` | — |
| `ppq: number` | — |
| `startTick: number` | — |
| `ticksPerBar: number` | — |
| `meter?: "3/4" \| "4/4" \| "6/8"` | Meter of the four selected bars. Older candidates may omit this field. |
| `mode?: HarmonyGenerationRequest["mode"]` | — |
| `ending?: HarmonyGenerationRequest["ending"]` | — |
| `seed?: number` | — |

[Declaration](../../../../../../sdk/typescript/src/music-generation.ts#L25)

## HarmonyGenerationRequest

[JA](../../../../ja/sdk/reference/typescript/generation.md#harmonygenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonygenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonygenerationrequest)

**When to use**　Set the key, start, protected ranges and ending.

**What you get**　Request a four-bar candidate in major, natural minor or harmonic minor. Select a repeatable progression with a seed.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
HarmonyGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `key: string` | Tonic with explicit spelling, such as "C", "F#" or "Db". |
| `mode?: "major" \| "minor" \| "harmonic-minor"` | Defaults to major. Use "minor" for natural minor and "harmonic-minor" for a raised seventh. |
| `protectedRanges?: readonly Range[]` | — |
| `ending?: "tonic" \| "dominant" \| "plagal"` | Optional ending. Tonic is I, dominant is V, and plagal requires IV to I. |
| `seed?: number` | Optional unsigned 32-bit seed for deterministic recipe selection. |

**Used by** [generateHarmony](generation.md#generateharmony) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) · [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate)

[Declaration](../../../../../../sdk/typescript/src/music-generation.ts#L11)

## HarmonyProvider

[JA](../../../../ja/sdk/reference/typescript/generation.md#harmonyprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonyprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonyprovider)

**When to use**　Use a rule-based or external provider in the same generation workflow.

**What you get**　Provide a function that returns four scale degrees from the common input.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
type HarmonyProvider = (context: HarmonyGenerationContext) => HarmonyProviderResult | Promise<HarmonyProviderResult>
~~~

**Used by** [generateHarmony](generation.md#generateharmony)

[Declaration](../../../../../../sdk/typescript/src/music-generation.ts#L45) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## HarmonyProviderResult

[JA](../../../../ja/sdk/reference/typescript/generation.md#harmonyproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonyproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#harmonyproviderresult)

**When to use**　Identify the engine and requested scale degrees.

**What you get**　Supply the engine ID, version and four degrees in bar order.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
HarmonyProviderResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `degrees: readonly number[]` | Four diatonic triad degrees, in source-bar order. |

[Declaration](../../../../../../sdk/typescript/src/music-generation.ts#L38)

## initializeDraftAdoption

[JA](../../../../ja/sdk/reference/typescript/generation.md#initializedraftadoption) · [ES](../../../../es/sdk/reference/typescript/generation.md#initializedraftadoption) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#initializedraftadoption)

**When to use**　Track adoption of a generated candidate from its starting state.

**What you get**　Create an adoption checkpoint and read the saved adoption state later.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
initializeDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, project: Uint8Array, limits: OstfpLimits, maxBytes: number): Promise<EfficientCheckpointWrite>
~~~

**Call** `await initializeDraftAdoption(storage, namespace, project, limits, maxBytes)`

**Returns** `Promise<EfficientCheckpointWrite>`

[Declaration](../../../../../../sdk/typescript/src/native-adoption.ts#L54) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L50)

## inspectCandidateGenerationInput

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectcandidategenerationinput) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectcandidategenerationinput) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectcandidategenerationinput)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Inspect the active candidate Generation context and pin the exact package examined.

~~~typescript
inspectCandidateGenerationInput(source: Uint8Array, limits: OstfpLimits, contextId: string, expectedArchive?: ArtifactIdentity): Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpWithExternalAssets<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>
~~~

**Call** `await inspectCandidateGenerationInput(source, limits, contextId, expectedArchive)`

**Returns** `Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpWithExternalAssets<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L27) · [Operation contract](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspectDraftCandidateRenderDependencies

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies)

**When to use**　Check which assets and documents a candidate render depends on.

**What you get**　List the referenced dependencies to select inputs for verification.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Inspect saved Render dependencies of a proposed Score without packaging a candidate.

~~~typescript
inspectDraftCandidateRenderDependencies(source: Uint8Array, limits: OstfpLimits, proposedScore: Uint8Array): Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>
~~~

**Call** `await inspectDraftCandidateRenderDependencies(source, limits, proposedScore)`

**Returns** `Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L358) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3293)

## inspectEditionGenerationContext

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check the exact history-free musical snapshot declared by a full edition Generation document.

~~~typescript
inspectEditionGenerationContext(project: OstfpInspection<"6.0.0">, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**Call** `await inspectEditionGenerationContext(project, snapshotLimits)`

**Returns** `Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L343) · [Operation contract](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectGenerationCancellationReply

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a cancellation acknowledgement without projecting a terminal outcome.

~~~typescript
inspectGenerationCancellationReply(cancelRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: ReturnType<typeof jobSnapshot>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**Call** `inspectGenerationCancellationReply(cancelRequest, reply, maxMessageBytes, submit, previous)`

**Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1800) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L106)

## inspectGenerationCandidateBinding

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a candidate notification and resolve its stored context resources.

~~~typescript
inspectGenerationCandidateBinding(message: Uint8Array, maxMessageBytes: number, submit: Awaited<ReturnType<typeof inspectGenerationSubmitBinding>>, expectedJobId: string, projectSource: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...
~~~

**Call** `await inspectGenerationCandidateBinding(message, maxMessageBytes, submit, expectedJobId, projectSource, limits)`

**Returns** `Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1899) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L37)

## inspectGenerationCapabilities

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationcapabilities) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationcapabilities) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationcapabilities)

**When to use**　Choose a generation service for a request.

**What you get**　Read the features and conditions declared by the provider.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Read one explicit discovery exchange and retain its exact request and response.

~~~typescript
inspectGenerationCapabilities(request: Uint8Array, reply: Uint8Array, maxMessageBytes: number): Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>
~~~

**Call** `inspectGenerationCapabilities(request, reply, maxMessageBytes)`

**Returns** `Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1302) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L32)

## inspectGenerationClientJob

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationclientjob) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationclientjob) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationclientjob)

**When to use**　Track a generation job from a client or service.

**What you get**　Keep requests associated with their jobs when handling state and replies.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Reconcile locally supplied job evidence and keep diagnostic notifications outside the state transition path.

~~~typescript
inspectGenerationClientJob(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[], diagnosticMessages: readonly Uint8Array[], maxDiagnosticBytes: number): Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...
~~~

**Call** `inspectGenerationClientJob(submit, snapshots, publications, diagnosticMessages, maxDiagnosticBytes)`

**Returns** `Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2070) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L45)

## inspectGenerationDiagnostic

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic)

**When to use**　Show a generation failure or candidate issue to the user.

**What you get**　Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Read a wire diagnostic, and bind every identity the sender actually supplied.

~~~typescript
inspectGenerationDiagnostic(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, expectedJobId?: string, expectedReplyTo?: string): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...
~~~

**Call** `inspectGenerationDiagnostic(message, maxMessageBytes, submit, expectedJobId, expectedReplyTo)`

**Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2034) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationJobHistory

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationjobhistory) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationjobhistory) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationjobhistory)

**When to use**　Trace a generation job's state changes.

**What you get**　Read recorded transitions, intermediate updates and the terminal result.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Validate available history without synthesizing missing sequences.

~~~typescript
inspectGenerationJobHistory(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[] = []): Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......
~~~

**Call** `inspectGenerationJobHistory(submit, snapshots, publications)`

**Returns** `Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1983) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L117)

## inspectGenerationJobState

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationjobstate) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationjobstate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationjobstate)

**When to use**　Show progress during a long generation job.

**What you get**　Read the job state, progress and updates for display.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Retain the highest bound Job State and distinguish stale delivery from replay.

~~~typescript
inspectGenerationJobState(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...
~~~

**Call** `inspectGenerationJobState(message, maxMessageBytes, submit, previous)`

**Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1752) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L43)

## inspectGenerationProjectArtifact

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact)

**When to use**　Inspect project materials referenced by a generation exchange.

**What you get**　Inspect supplied materials for comparison with candidate or request references.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Inspect the ProjectArtifact descriptor from submit or candidate publication.

~~~typescript
inspectGenerationProjectArtifact(descriptor: unknown, source: Uint8Array, limits: OstfpLimits): Promise<GenerationProjectArtifactInspection>
~~~

**Call** `await inspectGenerationProjectArtifact(descriptor, source, limits)`

**Returns** `Promise<GenerationProjectArtifactInspection>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L29) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationStatusReply

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationstatusreply) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationstatusreply) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationstatusreply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a polling reply to its actual request and the retained complete snapshot.

~~~typescript
inspectGenerationStatusReply(statusRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**Call** `inspectGenerationStatusReply(statusRequest, reply, maxMessageBytes, submit, previous)`

**Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1832) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L97)

## inspectGenerationSubmission

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationsubmission) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationsubmission) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationsubmission)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate accepted, replayed or rejected Submission to the exact Submit.

~~~typescript
inspectGenerationSubmission(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit): Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>
~~~

**Call** `inspectGenerationSubmission(message, maxMessageBytes, submit)`

**Returns** `Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1718) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L23)

## inspectGenerationSubmitBinding

[JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check frozen Submit bytes and the independently obtained request project.

~~~typescript
inspectGenerationSubmitBinding(message: Uint8Array, maxMessageBytes: number, maxRequestBytes: number, projectSource: Uint8Array, limits: OstfpLimits, requestPath: string): Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OpenedOstfp<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindings: ...
~~~

**Call** `await inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)`

**Returns** `Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OpenedOstfp<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindings: ...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L65) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L118)

## materializeBassCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#materializebasscandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializebasscandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializebasscandidate)

**When to use**　Verify the bass candidate and create a separate Core.

**What you get**　Check the original Score and selection and receive Core with Notes added only in the target Clip.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Verify the candidate and return a separate Core with the selected Clip's Notes inserted.

~~~typescript
materializeBassCandidate(source: Uint8Array, request: BassGenerationRequest, candidate: BassCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>
~~~

**Call** `await materializeBassCandidate(source, request, candidate, maxByteLength)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>`

[Declaration](../../../../../../sdk/typescript/src/bass-generation.ts#L100) · [Operation contract](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-bass.mjs#L19)

## materializeHarmonyCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#materializeharmonycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializeharmonycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializeharmonycandidate)

**When to use**　Check a chord candidate against the base Score and prepare a Core for review.

**What you get**　Verify scope, candidate and source bytes to obtain a Core with only its chord array extended.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Revalidate a candidate against the exact authorized Core and return a new Score for review.

~~~typescript
materializeHarmonyCandidate(source: Uint8Array, request: HarmonyGenerationRequest, candidate: HarmonyCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>
~~~

**Call** `await materializeHarmonyCandidate(source, request, candidate, maxByteLength)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>`

[Declaration](../../../../../../sdk/typescript/src/music-generation.ts#L251) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/compose-offline.mjs#L132)

## materializeMelodyCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#materializemelodycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializemelodycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializemelodycandidate)

**When to use**　I want to verify a melody proposal and prepare a Core for review.

**What you get**　Verify the source bytes, selected scope and candidate, then receive a Core with notes inserted only in the target clip.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Recheck the candidate and return a separate Core with only the scoped Notes inserted.

~~~typescript
materializeMelodyCandidate(source: Uint8Array, request: MelodyGenerationRequest, candidate: MelodyCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>
~~~

**Call** `await materializeMelodyCandidate(source, request, candidate, maxByteLength)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>`

[Declaration](../../../../../../sdk/typescript/src/melody-generation.ts#L273) · [Operation contract](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-melody.mjs#L35)

## materializePhraseCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#materializephrasecandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializephrasecandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializephrasecandidate)

**When to use**　Apply three reviewed parts to the Score in one edit.

**What you get**　Check all parts against the same original bytes and receive a separate Core with notes in all three Clips.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Verify all three candidates against the original Core, then return one combined Core.

~~~typescript
materializePhraseCandidate(source: Uint8Array, request: PhraseGenerationRequest, candidate: PhraseCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>
~~~

**Call** `await materializePhraseCandidate(source, request, candidate, maxByteLength)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/phrase-generation.ts#L79) · [Operation contract](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Usage example](../../../../../../examples/sdk/compose-offline.mjs#L167)

## materializeRhythmCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#materializerhythmcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializerhythmcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#materializerhythmcandidate)

**When to use**　Verify the beat candidate and apply it to the selected Clip.

**What you get**　Check the original Core and get a separate Core with slot Notes added only to the chosen Clip.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Verify the Rhythm candidate and return a separate Core with its selected Clip edited.

~~~typescript
materializeRhythmCandidate(source: Uint8Array, request: RhythmGenerationRequest, candidate: RhythmCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>
~~~

**Call** `await materializeRhythmCandidate(source, request, candidate, maxByteLength)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>`

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L157) · [Operation contract](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-rhythm.mjs#L23)

## MelodyCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#melodycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodycandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodycandidate)

**When to use**　I want to view the timing and pitch of a melody before applying it.

**What you get**　Review proposed notes with clip-local ticks and MIDI pitch.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
MelodyCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `requestId: string` | — |
| `context: MelodyGenerationContext` | — |
| `provider: MelodyProviderResult` | — |
| `notes: readonly MelodyGeneratedNote[]` | — |

**Used by** [generateMelody](generation.md#generatemelody) · [materializeMelodyCandidate](generation.md#materializemelodycandidate) · [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate)

[Declaration](../../../../../../sdk/typescript/src/melody-generation.ts#L56)

## MelodyGeneratedNote

[JA](../../../../ja/sdk/reference/typescript/generation.md#melodygeneratednote) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodygeneratednote) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodygeneratednote)

**When to use**　I want to view the timing and pitch of a melody before applying it.

**What you get**　Review proposed notes with clip-local ticks and MIDI pitch.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
MelodyGeneratedNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `start: number` | Clip-local Tick. |
| `duration: number` | — |
| `pitch: number` | — |
| `velocity?: number` | — |

[Declaration](../../../../../../sdk/typescript/src/melody-generation.ts#L47)

## MelodyGenerationContext

[JA](../../../../ja/sdk/reference/typescript/generation.md#melodygenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodygenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodygenerationcontext)

**When to use**　I want the provider to see the source identity and allowed pitches.

**What you get**　Receive the position, three allowed pitches, PPQ and source Core identity.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
MelodyGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `chordPitches: readonly number[]` | — |
| `beatsPerBar?: 2 \| 3` | Two dotted-quarter beats in 6/8, or three quarter beats in 3/4. Omission means four quarter beats. |
| `meter?: "6/8"` | Present for fixed compound meter. |
| `beatTicks?: number` | Dotted-quarter duration in Source Ticks for 6/8. Otherwise use ppq. |

[Declaration](../../../../../../sdk/typescript/src/melody-generation.ts#L22)

## MelodyGenerationRequest

[JA](../../../../ja/sdk/reference/typescript/generation.md#melodygenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodygenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodygenerationrequest)

**When to use**　I want to indicate the clip, position and register of the melody.

**What you get**　Pass a track, clip, bar, MIDI root pitch, optional velocity and protected ranges.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
MelodyGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `rootPitch: number` | — |
| `velocity?: number` | — |
| `protectedRanges?: readonly Readonly<{ startTick: number; endTick: number }>[]` | — |

**Used by** [generateMelody](generation.md#generatemelody) · [materializeMelodyCandidate](generation.md#materializemelodycandidate) · [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate)

[Declaration](../../../../../../sdk/typescript/src/melody-generation.ts#L10)

## MelodyProvider

[JA](../../../../ja/sdk/reference/typescript/generation.md#melodyprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodyprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodyprovider)

**When to use**　I want a custom provider to choose four notes within the bar.

**What you get**　Return four indices of allowed pitches and the engine identity.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
type MelodyProvider = (context: MelodyGenerationContext) => MelodyProviderResult | Promise<MelodyProviderResult>
~~~

**Used by** [generateMelody](generation.md#generatemelody)

[Declaration](../../../../../../sdk/typescript/src/melody-generation.ts#L45)

## MelodyProviderResult

[JA](../../../../ja/sdk/reference/typescript/generation.md#melodyproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodyproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#melodyproviderresult)

**When to use**　I want a custom provider to choose four notes within the bar.

**What you get**　Return four indices of allowed pitches and the engine identity.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
MelodyProviderResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `pitchIndices: readonly number[]` | One index into chordPitches per beat. |

[Declaration](../../../../../../sdk/typescript/src/melody-generation.ts#L38)

## PhraseCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#phrasecandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#phrasecandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#phrasecandidate)

**When to use**　Compare the three proposals before applying them.

**What you get**　Inspect the original Core identity and each part's candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
PhraseCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `requestId: string` | — |
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `melody: MelodyCandidate` | — |
| `bass: BassCandidate` | — |
| `rhythm: RhythmCandidate` | — |

**Used by** [generatePhrase](generation.md#generatephrase) · [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) · [materializePhraseCandidate](generation.md#materializephrasecandidate)

[Declaration](../../../../../../sdk/typescript/src/phrase-generation.ts#L23)

## PhraseGenerationRequest

[JA](../../../../ja/sdk/reference/typescript/generation.md#phrasegenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#phrasegenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#phrasegenerationrequest)

**When to use**　Select the three generation targets within the same bar.

**What you get**　Combine requests for Melody, Bass and Rhythm on distinct Tracks.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
PhraseGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `melody: MelodyGenerationRequest` | — |
| `bass: BassGenerationRequest` | — |
| `rhythm: RhythmGenerationRequest` | — |

**Used by** [generatePhrase](generation.md#generatephrase) · [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) · [materializePhraseCandidate](generation.md#materializephrasecandidate)

[Declaration](../../../../../../sdk/typescript/src/phrase-generation.ts#L10)

## PhraseProviders

[JA](../../../../ja/sdk/reference/typescript/generation.md#phraseproviders) · [ES](../../../../es/sdk/reference/typescript/generation.md#phraseproviders) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#phraseproviders)

**When to use**　Replace the generator for one part.

**What you get**　Supply a Provider for the chosen part and use the built-in engines for the others.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
PhraseProviders
~~~

**Public members**

| Declaration | Description |
|---|---|
| `melody?: MelodyProvider` | — |
| `bass?: BassProvider` | — |
| `rhythm?: RhythmProvider` | — |

**Used by** [generatePhrase](generation.md#generatephrase)

[Declaration](../../../../../../sdk/typescript/src/phrase-generation.ts#L17)

## projectOstfpMusicalSnapshot

[JA](../../../../ja/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot) · [ES](../../../../es/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot)

**When to use**　Send musical state from the current production to an AI system.

**What you get**　Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Project a fixed 5.4 OSTFP to an independent history-free Score and its musical dependencies.

~~~typescript
projectOstfpMusicalSnapshot(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; snapshot: OpenedOstfp<"5.4.0">; omittedMemberPaths: readonly string[]; }>>
~~~

**Call** `await projectOstfpMusicalSnapshot(source, limits)`

**Returns** `Promise<Readonly<{ original: ByteSequence; snapshot: OpenedOstfp<"5.4.0">; omittedMemberPaths: readonly string[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/musical-snapshot.ts#L28) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../examples/sdk/musical_snapshot.mjs#L6)

## readDraftAdoption

[JA](../../../../ja/sdk/reference/typescript/generation.md#readdraftadoption) · [ES](../../../../es/sdk/reference/typescript/generation.md#readdraftadoption) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#readdraftadoption)

**When to use**　Track adoption of a generated candidate from its starting state.

**What you get**　Create an adoption checkpoint and read the saved adoption state later.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~typescript
readDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number): Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>
~~~

**Call** `await readDraftAdoption(storage, namespace, maxBytes)`

**Returns** `Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>`

[Declaration](../../../../../../sdk/typescript/src/native-adoption.ts#L32) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L59)

## readGenerationProviderSubmission

[JA](../../../../ja/sdk/reference/typescript/generation.md#readgenerationprovidersubmission) · [ES](../../../../es/sdk/reference/typescript/generation.md#readgenerationprovidersubmission) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#readgenerationprovidersubmission)

**When to use**　Recover a generation reply lost after the provider accepted the request.

**What you get**　Read the saved job matching the authenticated requester and exact Submit bytes and recover its reply without starting another job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Recover a retained Submission for the authenticated requester without writing or creating work.

~~~typescript
readGenerationProviderSubmission(storage: EfficientCheckpointStorage, storageKey: string, serviceNamespace: string, requester: string, originalSubmit: Uint8Array, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits, authorize?: () => boolean | Promise<boolean>): Promise<ByteSequence | undefined>
~~~

**Call** `await readGenerationProviderSubmission(storage, storageKey, serviceNamespace, requester, originalSubmit, responseMessageId, maxBytes, maxMessageBytes, limits, authorize)`

**Returns** `Promise<ByteSequence | undefined>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2393) · [Operation contract](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L66)

## respondGenerationProviderJob

[JA](../../../../ja/sdk/reference/typescript/generation.md#respondgenerationproviderjob) · [ES](../../../../es/sdk/reference/typescript/generation.md#respondgenerationproviderjob) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#respondgenerationproviderjob)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Reply to a job control request using the authenticated host's requester scope.

~~~typescript
respondGenerationProviderJob(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, message: Uint8Array, responseMessageId: string, allowCancel: boolean, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>
~~~

**Call** `await respondGenerationProviderJob(storage, storageKey, expectedRevision, serviceNamespace, requester, message, responseMessageId, allowCancel, maxBytes, maxMessageBytes, limits)`

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2295) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L75)

## restoreGenerationProviderCheckpoint

[JA](../../../../ja/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint) · [ES](../../../../es/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint)

**When to use**　Resume a generation service after it stops.

**What you get**　Save a checkpoint and restore the service records from it on restart.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Restore and recheck the original messages and archives in a joint provider checkpoint.

~~~typescript
restoreGenerationProviderCheckpoint(serviceNamespace: string, source: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...
~~~

**Call** `await restoreGenerationProviderCheckpoint(serviceNamespace, source, maxBytes, maxMessageBytes, limits)`

**Returns** `Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2104) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L108)

## RhythmCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmcandidate)

**When to use**　Preview the drum timing and sound slots before applying.

**What you get**　Read the candidate onset, duration and Sound Slot ID.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
RhythmCandidate
~~~

**Public members**

| Declaration | Description |
|---|---|
| `requestId: string` | — |
| `context: RhythmGenerationContext` | — |
| `provider: RhythmProviderResult` | — |
| `notes: readonly RhythmGeneratedNote[]` | — |

**Used by** [generateRhythm](generation.md#generaterhythm) · [materializeRhythmCandidate](generation.md#materializerhythmcandidate)

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L52)

## RhythmGeneratedNote

[JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmgeneratednote) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmgeneratednote) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmgeneratednote)

**When to use**　Preview the drum timing and sound slots before applying.

**What you get**　Read the candidate onset, duration and Sound Slot ID.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
RhythmGeneratedNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `soundSlotId: string` | — |
| `velocity?: number` | — |

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L44)

## RhythmGenerationContext

[JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmgenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmgenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmgenerationcontext)

**When to use**　Supply rhythm scope and sounds to an external provider.

**What you get**　Supply the original Score identity, timeline position, kit ID and authorized slot IDs.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
RhythmGenerationContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `kitId: string` | — |
| `slotIds: readonly [string, string, string]` | Kick, snare, closed hat in this order. |
| `beatsPerBar?: 3` | Present for 3/4. When both meter fields are absent, the bar is 4/4. |
| `meter?: "6/8"` | A compound bar groups the six eighth-note steps as 3 + 3. |

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L14)

## RhythmGenerationRequest

[JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmgenerationrequest)

**When to use**　Choose the drum Clip, bar, kit and slots.

**What you get**　Supply the Track and Clip, kit ID, three Sound Slot IDs and the start position.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
RhythmGenerationRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `kitId: string` | — |
| `kickSlotId: string` | — |
| `snareSlotId: string` | — |
| `hatSlotId: string` | — |

**Used by** [generateRhythm](generation.md#generaterhythm) · [materializeRhythmCandidate](generation.md#materializerhythmcandidate)

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L7)

## RhythmHit

[JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmhit) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmhit) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmhit)

**When to use**　Choose the Drum Kit hits in another generator.

**What you get**　Return an eighth-note position and slot index for each hit.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Select one eighth-note step and a slot index within the three role assignments.

~~~typescript
RhythmHit
~~~

**Public members**

| Declaration | Description |
|---|---|
| `step: number` | Zero-based eighth-note position within the selected bar. |
| `slotIndex: number` | — |

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L30)

## RhythmProvider

[JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmprovider) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmprovider)

**When to use**　Choose the Drum Kit hits in another generator.

**What you get**　Return an eighth-note position and slot index for each hit.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
type RhythmProvider = (context: RhythmGenerationContext) => RhythmProviderResult | Promise<RhythmProviderResult>
~~~

**Used by** [generateRhythm](generation.md#generaterhythm)

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L42)

## RhythmProviderResult

[JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmproviderresult) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#rhythmproviderresult)

**When to use**　Choose the Drum Kit hits in another generator.

**What you get**　Return an eighth-note position and slot index for each hit.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
RhythmProviderResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `hits: readonly RhythmHit[]` | — |

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L36)

## saveGenerationProviderCheckpoint

[JA](../../../../ja/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint) · [ES](../../../../es/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint)

**When to use**　Resume a generation service after it stops.

**What you get**　Save a checkpoint and restore the service records from it on restart.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Validate and atomically publish one complete provider checkpoint through revisioned storage.

~~~typescript
saveGenerationProviderCheckpoint(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, ledger: GenerationSubmissionLedger, jobs: readonly GenerationProviderJob[], maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>
~~~

**Call** `await saveGenerationProviderCheckpoint(storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits)`

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2146) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L111)

## validateBaselineActiveGenerationContext

[JA](../../../../ja/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext)

**When to use**　Check that a saved generation Context still matches the song.

**What you get**　Read the active Context check and the locations of any problems.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Validate the selected active context without requiring an exchange request.

~~~typescript
validateBaselineActiveGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**Call** `await validateBaselineActiveGenerationContext(source, limits, snapshotLimits)`

**Returns** `Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L335) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2798)

## validateGenerationCandidate

[JA](../../../../ja/sdk/reference/typescript/generation.md#validategenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#validategenerationcandidate) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#validategenerationcandidate)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Report local diagnostics from an inspected candidate while retaining its original evidence.

~~~typescript
validateGenerationCandidate(binding: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): readonly GenerationCandidateDiagnostic[]
~~~

**Call** `validateGenerationCandidate(binding)`

**Returns** `readonly GenerationCandidateDiagnostic[]`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1859) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L41)

## verifyDraftCandidateRenderReplacement

[JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement)

**When to use**　Review the impact of a proposed render replacement.

**What you get**　Compare supported dependencies and package differences, including the saved audio under inspection.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Check independently supplied replacement Render bindings without admitting a Note-only candidate.

~~~typescript
verifyDraftCandidateRenderReplacement(source: Uint8Array, sourceLimits: OstfpLimits, candidate: Uint8Array, candidateLimits: OstfpLimits, proposedScore: Uint8Array, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>
~~~

**Call** `await verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId)`

**Returns** `Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L386) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3318)

## verifyDraftGenerationNoteScope

[JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope)

**When to use**　Check whether an arrangement candidate changed only the permitted passage.

**What you get**　Inspect note ranges or package differences to decide whether to accept the candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check Score-only Note differences after binding the outcome to the exact artifacts.

~~~typescript
verifyDraftGenerationNoteScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>
~~~

**Call** `await verifyDraftGenerationNoteScope(base, output, limits, request, outcome, maxDocumentBytes)`

**Returns** `Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L188) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4942)

## verifyDraftGenerationOutcome

[JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome)

**When to use**　Record which candidate a generation request returned.

**What you get**　Create an Outcome or validate it against the supplied request and candidate materials.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify a received outcome without applying or adopting the candidate.

~~~typescript
verifyDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...
~~~

**Call** `await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes)`

**Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L148) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4927)

## verifyDraftGenerationPackageScope

[JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope)

**When to use**　Check whether an arrangement candidate changed only the permitted passage.

**What you get**　Inspect note ranges or package differences to decide whether to accept the candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify the bounded package delta, including exact dependent digest updates.

~~~typescript
verifyDraftGenerationPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....
~~~

**Call** `await verifyDraftGenerationPackageScope(base, output, limits, request, outcome, maxDocumentBytes)`

**Returns** `Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L236) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4528)

## verifyDraftGenerationRequest

[JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftgenerationrequest)

**When to use**　Request generation for a song and verify the source on receipt.

**What you get**　Create a Request or validate its correspondence with the supplied Context and ZIP.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify an external generation request with the supplied context and ZIP.

~~~typescript
verifyDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, request: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpWithExternalAssets<...>; }>>
~~~

**Call** `await verifyDraftGenerationRequest(source, limits, context, request, maxDocumentBytes)`

**Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpWithExternalAssets<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L90) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/generation_from_history.mjs#L43)

## verifyDraftRenderReplacementPackageScope

[JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope)

**When to use**　Review the impact of a proposed render replacement.

**What you get**　Compare supported dependencies and package differences, including the saved audio under inspection.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Verify a single replacement Render package delta and the exact bound generation outcome.

~~~typescript
verifyDraftRenderReplacementPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...
~~~

**Call** `await verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**Returns** `Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L424) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3343)

## verifyGenerationRequestMember

[JA](../../../../ja/sdk/reference/typescript/generation.md#verifygenerationrequestmember) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifygenerationrequestmember) · [ZH](../../../../zh/sdk/reference/typescript/generation.md#verifygenerationrequestmember)

**When to use**　Compare a separately received request with the one stored in a package.

**What you get**　Check the Request bytes at the explicitly supplied member path.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate the exact Request bytes at a caller-selected package member path.

~~~typescript
verifyGenerationRequestMember(artifact: GenerationProjectArtifactInspection, path: string, requestSha256: unknown, requestByteLength: unknown): Promise<ByteSequence>
~~~

**Call** `await verifyGenerationRequestMember(artifact, path, requestSha256, requestByteLength)`

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L53) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
