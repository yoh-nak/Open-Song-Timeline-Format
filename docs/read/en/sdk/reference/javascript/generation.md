# JavaScript · Track generation inputs, candidates and adoption

[![English](../../../../../images/nav/lang-en.svg)](generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/generation.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/generation.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/javascript/generation.md)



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
| [generateBass](#generatebass) | Propose one bar of bass in the selected Clip | Get one half note and two quarter notes from the requested root and the written fifth. |
| [generateHarmony](#generateharmony) | Propose a progression for four empty bars offline | Get four chord proposals in an explicit major key. An injected provider uses the same Core representation. |
| [generateMelody](#generatemelody) | I want to propose a bar of melody in an existing empty clip | Receive four quarter-note candidates from the chosen chord and register. |
| [generatePhrase](#generatephrase) | Propose three parts together in one bar | Receive Melody, Bass and Rhythm candidates tied to the same original Core. |
| [generateRhythm](#generaterhythm) | Generate a one-bar beat for the selected Drum Kit | Specify the kick, snare and hi-hat Sound Slots and receive candidate Notes. |
| [GenerationSubmissionLedger](#generationsubmissionledger) | Handle a resubmitted generation request. | Use intake history and its decision to relate the new submission to an earlier one. |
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
| [projectOstfpMusicalSnapshot](#projectostfpmusicalsnapshot) | Send musical state from the current production to an AI system. | Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer. |
| [readDraftAdoption](#readdraftadoption) | Track adoption of a generated candidate from its starting state. | Create an adoption checkpoint and read the saved adoption state later. |
| [readGenerationProviderSubmission](#readgenerationprovidersubmission) | Recover a generation reply lost after the provider accepted the request. | Read the saved job matching the authenticated requester and exact Submit bytes and recover its reply without starting another job. |
| [respondGenerationProviderJob](#respondgenerationproviderjob) | Answer a generation job status query or cancellation request. | The service produces a reply. The caller can inspect the reported state or cancellation decision. |
| [restoreGenerationProviderCheckpoint](#restoregenerationprovidercheckpoint) | Resume a generation service after it stops. | Save a checkpoint and restore the service records from it on restart. |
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

[JA](../../../../ja/sdk/reference/javascript/generation.md#adoptdraftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/javascript/generation.md#adoptdraftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#adoptdraftdspfallbackreplacement)

**When to use**　Adopt a generated candidate that uses a DSP fallback render.

**What you get**　Check the fallback asset and binding before proceeding with supported adoption.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

Atomically adopt a verified Portable DSP fallback replacement and record its receipt.

~~~js
await adoptDraftDspFallbackReplacement(storage, namespace, maxBytes, adoptionId, source, expected, candidate, limits, alternativeId)
~~~

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/native-adoption.ts#L91) · [Operation contract](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adoptDraftGenerationCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#adoptdraftgenerationcandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#adoptdraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#adoptdraftgenerationcandidate)

**When to use**　Adopt a reviewed generation candidate into a project.

**What you get**　Check adoption conditions and obtain the resulting state. Use validation for inspection alone.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~js
await adoptDraftGenerationCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/native-adoption.ts#L60) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L52)

## adoptDraftRenderReplacementCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#adoptdraftrenderreplacementcandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#adoptdraftrenderreplacementcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#adoptdraftrenderreplacementcandidate)

**When to use**　Replace an older render with a verified candidate.

**What you get**　Get the adoption state of the supported render exchange.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Explicit adoption for a package with a verified single-Render replacement.

~~~js
await adoptDraftRenderReplacementCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)
~~~

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/native-adoption.ts#L75) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L811)

## AiConnectionManager

[JA](../../../../ja/sdk/reference/javascript/generation.md#aiconnectionmanager) · [ES](../../../../es/sdk/reference/javascript/generation.md#aiconnectionmanager) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#aiconnectionmanager)

**When to use**　Reuse an authorized AI connection from a DAW or plug-in and check the same job after disconnecting.

**What you get**　Match the client, provider and scope to block late replies after disconnect and prevent duplicate submissions.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [DAW extensions](../../../../../OVERVIEW.md#daw-extensions)

Trusted application-side lifecycle for AI provider adapters. No network or credentials.

~~~js
AiConnectionManager
~~~

**Public members**

| Declaration | Description |
|---|---|
| `instance.connect(grant, transport)` | Register the authorized provider and scope and obtain a connection ID bound to the caller. Register an authorized, negotiated grant and an adapter already bound to that provider. |
| `instance.disconnect(clientId, connectionId)` | End the grant immediately; any provider job may continue. |
| `instance.submit(clientId, connectionId, request, recordAttempt)` | Send the approved data and check the status of the returned job. Send immutable bytes whose disclosure the application has already approved. |
| `instance.resume(clientId, connectionId, request, retained)` | Recover a journaled request on a newly authorized connection using a read-only provider lookup. |
| `instance.status(clientId, connectionId, requestId)` | Check the same request and provider job without starting a new generation. Check an existing job with a current grant for the same client, route and scope. |
| `instance.cancel(clientId, connectionId, requestId)` | Ask the provider to cancel and check whether it confirmed cancellation. Ask to cancel; only a provider response with state cancelled confirms cancellation. |

[Declaration](../../../../../../sdk/typescript/src/ai-connection.ts#L33) · [Operation contract](../../API_REFERENCE.md#manage-a-shared-ai-connection)

## attachBaselineGenerationContext

[JA](../../../../ja/sdk/reference/javascript/generation.md#attachbaselinegenerationcontext) · [ES](../../../../es/sdk/reference/javascript/generation.md#attachbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#attachbaselinegenerationcontext)

**When to use**　Deliver a generated 5.4 Context with the project.

**What you get**　Get a package that contains the specified Context and can be read by another app.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent.

~~~js
await attachBaselineGenerationContext(parentSource, parentLimits, snapshotSource, snapshotLimits, input)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OstfpInspection<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L287) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3282)

## authorBaselineGenerationContext

[JA](../../../../ja/sdk/reference/javascript/generation.md#authorbaselinegenerationcontext) · [ES](../../../../es/sdk/reference/javascript/generation.md#authorbaselinegenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authorbaselinegenerationcontext)

**When to use**　Specify the input song for a 5.4 generation service.

**What you get**　Create a Context bound to the specified song snapshot.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot.

~~~js
await authorBaselineGenerationContext(source, limits, input)
~~~

**Returns** `Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L259) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3262)

## authorDraftGenerationCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#authordraftgenerationcandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#authordraftgenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authordraftgenerationcandidate)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Package a proposed Score and verify its Note scope before returning the candidate.

~~~js
await authorDraftGenerationCandidate(base, limits, request, proposedScore, input)
~~~

**Returns** `Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L520) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../examples/sdk/generation_from_history.mjs#L48)

## authorDraftGenerationOutcome

[JA](../../../../ja/sdk/reference/javascript/generation.md#authordraftgenerationoutcome) · [ES](../../../../es/sdk/reference/javascript/generation.md#authordraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authordraftgenerationoutcome)

**When to use**　Record which candidate a generation request returned.

**What you get**　Create an Outcome or validate it against the supplied request and candidate materials.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Bind a verified request to a distinct output project and context.

~~~js
await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)
~~~

**Returns** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L114) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L42)

## authorDraftGenerationRequest

[JA](../../../../ja/sdk/reference/javascript/generation.md#authordraftgenerationrequest) · [ES](../../../../es/sdk/reference/javascript/generation.md#authordraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#authordraftgenerationrequest)

**When to use**　Request generation for a song and verify the source on receipt.

**What you get**　Create a Request or validate its correspondence with the supplied Context and ZIP.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Bind a single Track and Score Tick interval to exact context bytes.

~~~js
await authorDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)
~~~

**Returns** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L54) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L40)

## commitGenerationProviderCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#commitgenerationprovidercandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#commitgenerationprovidercandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#commitgenerationprovidercandidate)

**When to use**　Record a candidate on the job before returning it from a service.

**What you get**　Obtain the commit result and hand over the candidate linked to its request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit a verified candidate and its next running Job State as one revision.

~~~js
await commitGenerationProviderCandidate(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, publication, resultProject, stateMessageId, maxBytes, maxMessageBytes, limits)
~~~

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2249) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L240)

## commitGenerationProviderJobState

[JA](../../../../ja/sdk/reference/javascript/generation.md#commitgenerationproviderjobstate) · [ES](../../../../es/sdk/reference/javascript/generation.md#commitgenerationproviderjobstate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#commitgenerationproviderjobstate)

**When to use**　Commit progress or termination on a generation service.

**What you get**　Get the committed state update for later queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit a trusted worker update. Publication and cancellation flags use their dedicated operations.

~~~js
await commitGenerationProviderJobState(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, message, maxBytes, maxMessageBytes, limits)
~~~

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2356) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L266)

## commitGenerationProviderSubmit

[JA](../../../../ja/sdk/reference/javascript/generation.md#commitgenerationprovidersubmit) · [ES](../../../../es/sdk/reference/javascript/generation.md#commitgenerationprovidersubmit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#commitgenerationprovidersubmit)

**When to use**　Record a request accepted by a generation service.

**What you get**　Get the committed intake result for subsequent job queries.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Commit an approved Submit before exposing its acceptance or replay response.

~~~js
await commitGenerationProviderSubmit(storage, storageKey, expectedRevision, serviceNamespace, requester, submit, requestPath, proposedJobId, responseMessageId, maxBytes, maxMessageBytes, limits)
~~~

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2197) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L132)

## compareCandidateFrameDurationLimit

[JA](../../../../ja/sdk/reference/javascript/generation.md#comparecandidateframedurationlimit) · [ES](../../../../es/sdk/reference/javascript/generation.md#comparecandidateframedurationlimit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#comparecandidateframedurationlimit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare a range in the bound PCM source's own frame clock with a literal Offer limit.

~~~js
await compareCandidateFrameDurationLimit(archive, limits, offer, maxDocumentBytes, selection)
~~~

**Returns** `Promise<"within-limit" | "incompatible">`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1461) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L99)

## compareCandidateSourceDurationLimit

[JA](../../../../ja/sdk/reference/javascript/generation.md#comparecandidatesourcedurationlimit) · [ES](../../../../es/sdk/reference/javascript/generation.md#comparecandidatesourcedurationlimit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#comparecandidatesourcedurationlimit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare a candidate Score's Source Tick range to the literal decimal Offer limit.

~~~js
compareCandidateSourceDurationLimit(score, offer, maxDocumentBytes, selection)
~~~

**Returns** `"within-limit" | "incompatible"`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1436) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L69)

## compareDraftVisitDurationLimit

[JA](../../../../ja/sdk/reference/javascript/generation.md#comparedraftvisitdurationlimit) · [ES](../../../../es/sdk/reference/javascript/generation.md#comparedraftvisitdurationlimit) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#comparedraftvisitdurationlimit)

**When to use**　Check whether a musical interval fits a generation request's duration limit.

**What you get**　Compare the limit with frames, a source-score range or a performance Visit on the supported clock.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Compare a draft finite Visit range to an Offer's literal decimal duration limit.

~~~js
compareDraftVisitDurationLimit(score, offer, maxDocumentBytes, selection)
~~~

**Returns** `"within-limit" | "incompatible"`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1477) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L71)

## correlateGenerationCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#correlategenerationcandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#correlategenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#correlategenerationcandidate)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate delivery against a retained job without inventing a missing snapshot.

~~~js
correlateGenerationCandidate(candidate, job, prior)
~~~

**Returns** `Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1952) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L42)

## correlateGenerationOffer

[JA](../../../../ja/sdk/reference/javascript/generation.md#correlategenerationoffer) · [ES](../../../../es/sdk/reference/javascript/generation.md#correlategenerationoffer) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#correlategenerationoffer)

**When to use**　Check a service's offer against a request.

**What you get**　Use the capability match to decide where to send the request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate the exact selected capability and one offer against discovery evidence.

~~~js
correlateGenerationOffer(discovery, submit)
~~~

**Returns** `Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1333) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L33)

## createGenerationExchangeAiAdapter

[JA](../../../../ja/sdk/reference/javascript/generation.md#creategenerationexchangeaiadapter) · [ES](../../../../es/sdk/reference/javascript/generation.md#creategenerationexchangeaiadapter) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#creategenerationexchangeaiadapter)

**When to use**　Send an approved Generation Exchange request through a shared AI connection.

**What you get**　Create an adapter that sends a frozen Submit and correlates the status and cancellation of the same request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [DAW extensions](../../../../../OVERVIEW.md#daw-extensions)

Bind one authorized frozen Generation Exchange 1.1 Submit to an AI connection adapter.

~~~js
createGenerationExchangeAiAdapter(binding, scopeId, maxMessageBytes, exchange, nextMessageId, recoverSubmission)
~~~

**Returns** `Transport`

[Declaration](../../../../../../sdk/typescript/src/generation-ai-adapter.ts#L16) · [Operation contract](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L142)

## DraftCandidateReportReissueError

[JA](../../../../ja/sdk/reference/javascript/generation.md#draftcandidatereportreissueerror) · [ES](../../../../es/sdk/reference/javascript/generation.md#draftcandidatereportreissueerror) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#draftcandidatereportreissueerror)

**When to use**　Find why a replacement candidate's report cannot be reissued.

**What you get**　Distinguish the errors that blocked reissue in the caller.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~js
DraftCandidateReportReissueError
~~~

**Public members**

| Declaration | Description |
|---|---|
| `instance.documentPath` | — |
| `instance.fields` | — |
| `new DraftCandidateReportReissueError(documentPath, fields)` | — |

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L507) · [Operation contract](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## generateBass

[JA](../../../../ja/sdk/reference/javascript/generation.md#generatebass) · [ES](../../../../es/sdk/reference/javascript/generation.md#generatebass) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generatebass)

**When to use**　Propose one bar of bass in the selected Clip.

**What you get**　Get one half note and two quarter notes from the requested root and the written fifth.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose a half-note root and one quarter Note per remaining beat in an empty Bass Clip.

~~~js
await generateBass(source, request, maxByteLength, provider)
~~~

**Returns** `Promise<BassCandidate>`

[Declaration](../../../../../../sdk/typescript/src/bass-generation.ts#L72) · [Operation contract](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-bass.mjs#L16)

## generateHarmony

[JA](../../../../ja/sdk/reference/javascript/generation.md#generateharmony) · [ES](../../../../es/sdk/reference/javascript/generation.md#generateharmony) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generateharmony)

**When to use**　Propose a progression for four empty bars offline.

**What you get**　Get four chord proposals in an explicit major key. An injected provider uses the same Core representation.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose four Chords from a standalone Core using the offline recipe or an injected provider.

~~~js
await generateHarmony(source, request, maxByteLength, provider)
~~~

**Returns** `Promise<HarmonyCandidate>`

[Declaration](../../../../../../sdk/typescript/src/music-generation.ts#L238) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/local-harmony-provider.mjs#L65)

## generateMelody

[JA](../../../../ja/sdk/reference/javascript/generation.md#generatemelody) · [ES](../../../../es/sdk/reference/javascript/generation.md#generatemelody) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generatemelody)

**When to use**　I want to propose a bar of melody in an existing empty clip.

**What you get**　Receive four quarter-note candidates from the chosen chord and register.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose one Note per beat within one existing empty melodic Clip in fixed 3/4 or 4/4.

~~~js
await generateMelody(source, request, maxByteLength, provider)
~~~

**Returns** `Promise<MelodyCandidate>`

[Declaration](../../../../../../sdk/typescript/src/melody-generation.ts#L237) · [Operation contract](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-melody.mjs#L17)

## generatePhrase

[JA](../../../../ja/sdk/reference/javascript/generation.md#generatephrase) · [ES](../../../../es/sdk/reference/javascript/generation.md#generatephrase) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generatephrase)

**When to use**　Propose three parts together in one bar.

**What you get**　Receive Melody, Bass and Rhythm candidates tied to the same original Core.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Generate Melody, Bass and Rhythm candidates over one shared authored bar.

~~~js
await generatePhrase(source, request, maxByteLength, providers)
~~~

**Returns** `Promise<PhraseCandidate>`

[Declaration](../../../../../../sdk/typescript/src/phrase-generation.ts#L62) · [Operation contract](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Usage example](../../../../../../examples/sdk/offline-phrase-sequence.mjs#L22)

## generateRhythm

[JA](../../../../ja/sdk/reference/javascript/generation.md#generaterhythm) · [ES](../../../../es/sdk/reference/javascript/generation.md#generaterhythm) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generaterhythm)

**When to use**　Generate a one-bar beat for the selected Drum Kit.

**What you get**　Specify the kick, snare and hi-hat Sound Slots and receive candidate Notes.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Propose a one-bar Rhythm for three explicit Drum Kit slots.

~~~js
await generateRhythm(source, request, maxByteLength, provider)
~~~

**Returns** `Promise<RhythmCandidate>`

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L131) · [Operation contract](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-rhythm.mjs#L18)

## GenerationSubmissionLedger

[JA](../../../../ja/sdk/reference/javascript/generation.md#generationsubmissionledger) · [ES](../../../../es/sdk/reference/javascript/generation.md#generationsubmissionledger) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#generationsubmissionledger)

**When to use**　Handle a resubmitted generation request.

**What you get**　Use intake history and its decision to relate the new submission to an earlier one.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Local ledger for authoritatively approved submissions in one durable service namespace.

~~~js
GenerationSubmissionLedger
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new GenerationSubmissionLedger(serviceNamespace)` | — |
| `instance.register(requester, submit, newJobId)` | Registrate the certificated customer's production request and determine whether it is re-received or new job. Register an approved Submit. The requester identity is supplied by the authenticated host. |
| `instance.expire(jobId)` | The designated production jobs are treated as deadline. |
| `instance.markStateLost()` | Recording the loss of Job’s preservation status in the receipt book. |
| `instance.activeJobIds()` | List the IDs of the current work in the receipt book. |
| `instance.verifyAdvancesFrom(previous)` | Check whether the changes from the old book to the present book match with history. |
| `instance.verifyRetainedJob(requester, submit, jobId)` | Make sure the saved job is correctly linked to the customer and the submitted content. |
| `instance.checkpoint(maxBytes)` | Remove the current record as a checkpoint and save it for reopen. |
| `GenerationSubmissionLedger.restore(serviceNamespace, source, maxBytes)` | Read the saved checkpoint in the specified name space and start track again. |

**Used by** [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) · [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1121) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## initializeDraftAdoption

[JA](../../../../ja/sdk/reference/javascript/generation.md#initializedraftadoption) · [ES](../../../../es/sdk/reference/javascript/generation.md#initializedraftadoption) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#initializedraftadoption)

**When to use**　Track adoption of a generated candidate from its starting state.

**What you get**　Create an adoption checkpoint and read the saved adoption state later.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~js
await initializeDraftAdoption(storage, namespace, project, limits, maxBytes)
~~~

**Returns** `Promise<EfficientCheckpointWrite>`

[Declaration](../../../../../../sdk/typescript/src/native-adoption.ts#L54) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L50)

## inspectCandidateGenerationInput

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectcandidategenerationinput) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectcandidategenerationinput) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectcandidategenerationinput)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Inspect the active candidate Generation context and pin the exact package examined.

~~~js
await inspectCandidateGenerationInput(source, limits, contextId, expectedArchive)
~~~

**Returns** `Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpInspection<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L27) · [Operation contract](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspectDraftCandidateRenderDependencies

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectdraftcandidaterenderdependencies) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectdraftcandidaterenderdependencies) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectdraftcandidaterenderdependencies)

**When to use**　Check which assets and documents a candidate render depends on.

**What you get**　List the referenced dependencies to select inputs for verification.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Inspect saved Render dependencies of a proposed Score without packaging a candidate.

~~~js
await inspectDraftCandidateRenderDependencies(source, limits, proposedScore)
~~~

**Returns** `Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L358) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2934)

## inspectEditionGenerationContext

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspecteditiongenerationcontext) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspecteditiongenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspecteditiongenerationcontext)

**When to use**　Check the input documents and song before submitting a generation job.

**What you get**　Inspect the versioned generation Context or input binding to identify the referenced song.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check the exact history-free musical snapshot declared by a full edition Generation document.

~~~js
await inspectEditionGenerationContext(project, snapshotLimits)
~~~

**Returns** `Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L343) · [Operation contract](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectGenerationCancellationReply

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationcancellationreply) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationcancellationreply) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationcancellationreply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a cancellation acknowledgement without projecting a terminal outcome.

~~~js
inspectGenerationCancellationReply(cancelRequest, reply, maxMessageBytes, submit, previous)
~~~

**Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1800) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L106)

## inspectGenerationCandidateBinding

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationcandidatebinding) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationcandidatebinding) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationcandidatebinding)

**When to use**　Check that a candidate arrangement belongs to the expected job.

**What you get**　Compare the candidate identity with the original request and job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a candidate notification and resolve its stored context resources.

~~~js
await inspectGenerationCandidateBinding(message, maxMessageBytes, submit, expectedJobId, projectSource, limits)
~~~

**Returns** `Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1899) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L37)

## inspectGenerationCapabilities

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationcapabilities) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationcapabilities) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationcapabilities)

**When to use**　Choose a generation service for a request.

**What you get**　Read the features and conditions declared by the provider.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Read one explicit discovery exchange and retain its exact request and response.

~~~js
inspectGenerationCapabilities(request, reply, maxMessageBytes)
~~~

**Returns** `Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1302) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L32)

## inspectGenerationClientJob

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationclientjob) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationclientjob) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationclientjob)

**When to use**　Track a generation job from a client or service.

**What you get**　Keep requests associated with their jobs when handling state and replies.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Reconcile locally supplied job evidence and keep diagnostic notifications outside the state transition path.

~~~js
inspectGenerationClientJob(submit, snapshots, publications, diagnosticMessages, maxDiagnosticBytes)
~~~

**Returns** `Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2070) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L45)

## inspectGenerationDiagnostic

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationdiagnostic) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationdiagnostic) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationdiagnostic)

**When to use**　Show a generation failure or candidate issue to the user.

**What you get**　Read diagnostics attached to a notification or candidate and display them with the corresponding job or candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Read a wire diagnostic, and bind every identity the sender actually supplied.

~~~js
inspectGenerationDiagnostic(message, maxMessageBytes, submit, expectedJobId, expectedReplyTo)
~~~

**Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2034) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationJobHistory

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationjobhistory) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationjobhistory) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationjobhistory)

**When to use**　Trace a generation job's state changes.

**What you get**　Read recorded transitions, intermediate updates and the terminal result.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Validate available history without synthesizing missing sequences.

~~~js
inspectGenerationJobHistory(submit, snapshots, publications)
~~~

**Returns** `Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1983) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L117)

## inspectGenerationJobState

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationjobstate) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationjobstate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationjobstate)

**When to use**　Show progress during a long generation job.

**What you get**　Read the job state, progress and updates for display.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Retain the highest bound Job State and distinguish stale delivery from replay.

~~~js
inspectGenerationJobState(message, maxMessageBytes, submit, previous)
~~~

**Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1752) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L43)

## inspectGenerationProjectArtifact

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationprojectartifact) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationprojectartifact) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationprojectartifact)

**When to use**　Inspect project materials referenced by a generation exchange.

**What you get**　Inspect supplied materials for comparison with candidate or request references.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Inspect the ProjectArtifact descriptor from submit or candidate publication.

~~~js
await inspectGenerationProjectArtifact(descriptor, source, limits)
~~~

**Returns** `Promise<GenerationProjectArtifactInspection>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L29) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationStatusReply

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationstatusreply) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationstatusreply) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationstatusreply)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate a polling reply to its actual request and the retained complete snapshot.

~~~js
inspectGenerationStatusReply(statusRequest, reply, maxMessageBytes, submit, previous)
~~~

**Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1832) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L97)

## inspectGenerationSubmission

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationsubmission) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationsubmission) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationsubmission)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Correlate accepted, replayed or rejected Submission to the exact Submit.

~~~js
inspectGenerationSubmission(message, maxMessageBytes, submit)
~~~

**Returns** `Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1718) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L23)

## inspectGenerationSubmitBinding

[JA](../../../../ja/sdk/reference/javascript/generation.md#inspectgenerationsubmitbinding) · [ES](../../../../es/sdk/reference/javascript/generation.md#inspectgenerationsubmitbinding) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#inspectgenerationsubmitbinding)

**When to use**　Check what a submitted generation request refers to.

**What you get**　Trace the submission and request identities to detect a mix-up with another request.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check frozen Submit bytes and the independently obtained request project.

~~~js
await inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OstfpInspection<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindin...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L65) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L118)

## materializeBassCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#materializebasscandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#materializebasscandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#materializebasscandidate)

**When to use**　Verify the bass candidate and create a separate Core.

**What you get**　Check the original Score and selection and receive Core with Notes added only in the target Clip.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Verify the candidate and return a separate Core with the selected Clip's Notes inserted.

~~~js
await materializeBassCandidate(source, request, candidate, maxByteLength)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>`

[Declaration](../../../../../../sdk/typescript/src/bass-generation.ts#L92) · [Operation contract](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-bass.mjs#L17)

## materializeHarmonyCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#materializeharmonycandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#materializeharmonycandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#materializeharmonycandidate)

**When to use**　Check a chord candidate against the base Score and prepare a Core for review.

**What you get**　Verify scope, candidate and source bytes to obtain a Core with only its chord array extended.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Revalidate a candidate against the exact authorized Core and return a new Score for review.

~~~js
await materializeHarmonyCandidate(source, request, candidate, maxByteLength)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>`

[Declaration](../../../../../../sdk/typescript/src/music-generation.ts#L251) · [Operation contract](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [Usage example](../../../../../../examples/sdk/local-harmony-provider.mjs#L66)

## materializeMelodyCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#materializemelodycandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#materializemelodycandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#materializemelodycandidate)

**When to use**　I want to verify a melody proposal and prepare a Core for review.

**What you get**　Verify the source bytes, selected scope and candidate, then receive a Core with notes inserted only in the target clip.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Recheck the candidate and return a separate Core with only the scoped Notes inserted.

~~~js
await materializeMelodyCandidate(source, request, candidate, maxByteLength)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>`

[Declaration](../../../../../../sdk/typescript/src/melody-generation.ts#L259) · [Operation contract](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-melody.mjs#L32)

## materializePhraseCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#materializephrasecandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#materializephrasecandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#materializephrasecandidate)

**When to use**　Apply three reviewed parts to the Score in one edit.

**What you get**　Check all parts against the same original bytes and receive a separate Core with notes in all three Clips.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Verify all three candidates against the original Core, then return one combined Core.

~~~js
await materializePhraseCandidate(source, request, candidate, maxByteLength)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/phrase-generation.ts#L79) · [Operation contract](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [Usage example](../../../../../../examples/sdk/offline-phrase-sequence.mjs#L23)

## materializeRhythmCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#materializerhythmcandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#materializerhythmcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#materializerhythmcandidate)

**When to use**　Verify the beat candidate and apply it to the selected Clip.

**What you get**　Check the original Core and get a separate Core with slot Notes added only to the chosen Clip.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Core](../../../../../OVERVIEW.md#core)

Verify the Rhythm candidate and return a separate Core with its selected Clip edited.

~~~js
await materializeRhythmCandidate(source, request, candidate, maxByteLength)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>`

[Declaration](../../../../../../sdk/typescript/src/rhythm-generation.ts#L153) · [Operation contract](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Usage example](../../../../../../examples/sdk/offline-rhythm.mjs#L19)

## projectOstfpMusicalSnapshot

[JA](../../../../ja/sdk/reference/javascript/generation.md#projectostfpmusicalsnapshot) · [ES](../../../../es/sdk/reference/javascript/generation.md#projectostfpmusicalsnapshot) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#projectostfpmusicalsnapshot)

**When to use**　Send musical state from the current production to an AI system.

**What you get**　Get a snapshot based on the score, active expression and DSP. Use the full-project inventory for a complete project transfer.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Project a fixed 5.4 OSTFP to an independent history-free Score and its musical dependencies.

~~~js
await projectOstfpMusicalSnapshot(source, limits)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; snapshot: OstfpInspection<"5.4.0">; omittedMemberPaths: readonly string[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/musical-snapshot.ts#L28) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../examples/sdk/musical_snapshot.mjs#L6)

## readDraftAdoption

[JA](../../../../ja/sdk/reference/javascript/generation.md#readdraftadoption) · [ES](../../../../es/sdk/reference/javascript/generation.md#readdraftadoption) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#readdraftadoption)

**When to use**　Track adoption of a generated candidate from its starting state.

**What you get**　Create an adoption checkpoint and read the saved adoption state later.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

~~~js
await readDraftAdoption(storage, namespace, maxBytes)
~~~

**Returns** `Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>`

[Declaration](../../../../../../sdk/typescript/src/native-adoption.ts#L32) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/draft-adoption.mjs#L59)

## readGenerationProviderSubmission

[JA](../../../../ja/sdk/reference/javascript/generation.md#readgenerationprovidersubmission) · [ES](../../../../es/sdk/reference/javascript/generation.md#readgenerationprovidersubmission) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#readgenerationprovidersubmission)

**When to use**　Recover a generation reply lost after the provider accepted the request.

**What you get**　Read the saved job matching the authenticated requester and exact Submit bytes and recover its reply without starting another job.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Recover a retained Submission for the authenticated requester without writing or creating work.

~~~js
await readGenerationProviderSubmission(storage, storageKey, serviceNamespace, requester, originalSubmit, responseMessageId, maxBytes, maxMessageBytes, limits, authorize)
~~~

**Returns** `Promise<ByteSequence | undefined>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2393) · [Operation contract](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L66)

## respondGenerationProviderJob

[JA](../../../../ja/sdk/reference/javascript/generation.md#respondgenerationproviderjob) · [ES](../../../../es/sdk/reference/javascript/generation.md#respondgenerationproviderjob) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#respondgenerationproviderjob)

**When to use**　Answer a generation job status query or cancellation request.

**What you get**　The service produces a reply. The caller can inspect the reported state or cancellation decision.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Reply to a job control request using the authenticated host's requester scope.

~~~js
await respondGenerationProviderJob(storage, storageKey, expectedRevision, serviceNamespace, requester, message, responseMessageId, allowCancel, maxBytes, maxMessageBytes, limits)
~~~

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2295) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L75)

## restoreGenerationProviderCheckpoint

[JA](../../../../ja/sdk/reference/javascript/generation.md#restoregenerationprovidercheckpoint) · [ES](../../../../es/sdk/reference/javascript/generation.md#restoregenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#restoregenerationprovidercheckpoint)

**When to use**　Resume a generation service after it stops.

**What you get**　Save a checkpoint and restore the service records from it on restart.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Restore and recheck the original messages and archives in a joint provider checkpoint.

~~~js
await restoreGenerationProviderCheckpoint(serviceNamespace, source, maxBytes, maxMessageBytes, limits)
~~~

**Returns** `Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2104) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L108)

## saveGenerationProviderCheckpoint

[JA](../../../../ja/sdk/reference/javascript/generation.md#savegenerationprovidercheckpoint) · [ES](../../../../es/sdk/reference/javascript/generation.md#savegenerationprovidercheckpoint) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#savegenerationprovidercheckpoint)

**When to use**　Resume a generation service after it stops.

**What you get**　Save a checkpoint and restore the service records from it on restart.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Validate and atomically publish one complete provider checkpoint through revisioned storage.

~~~js
await saveGenerationProviderCheckpoint(storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits)
~~~

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L2146) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L111)

## validateBaselineActiveGenerationContext

[JA](../../../../ja/sdk/reference/javascript/generation.md#validatebaselineactivegenerationcontext) · [ES](../../../../es/sdk/reference/javascript/generation.md#validatebaselineactivegenerationcontext) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#validatebaselineactivegenerationcontext)

**When to use**　Check that a saved generation Context still matches the song.

**What you get**　Read the active Context check and the locations of any problems.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [OSTFP](../../../../../OVERVIEW.md#project)

Validate the selected active context without requiring an exchange request.

~~~js
await validateBaselineActiveGenerationContext(source, limits, snapshotLimits)
~~~

**Returns** `Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L335) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2439)

## validateGenerationCandidate

[JA](../../../../ja/sdk/reference/javascript/generation.md#validategenerationcandidate) · [ES](../../../../es/sdk/reference/javascript/generation.md#validategenerationcandidate) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#validategenerationcandidate)

**When to use**　Share an AI arrangement as a candidate for comparison or adoption.

**What you get**　Create or inspect the candidate document and its evidence. The caller supplies the generated notes or audio.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Report local diagnostics from an inspected candidate while retaining its original evidence.

~~~js
validateGenerationCandidate(binding)
~~~

**Returns** `readonly GenerationCandidateDiagnostic[]`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L1859) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L41)

## verifyDraftCandidateRenderReplacement

[JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftcandidaterenderreplacement) · [ES](../../../../es/sdk/reference/javascript/generation.md#verifydraftcandidaterenderreplacement) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftcandidaterenderreplacement)

**When to use**　Review the impact of a proposed render replacement.

**What you get**　Compare supported dependencies and package differences, including the saved audio under inspection.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Check independently supplied replacement Render bindings without admitting a Note-only candidate.

~~~js
await verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId)
~~~

**Returns** `Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L386) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2959)

## verifyDraftGenerationNoteScope

[JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationnotescope) · [ES](../../../../es/sdk/reference/javascript/generation.md#verifydraftgenerationnotescope) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationnotescope)

**When to use**　Check whether an arrangement candidate changed only the permitted passage.

**What you get**　Inspect note ranges or package differences to decide whether to accept the candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Check Score-only Note differences after binding the outcome to the exact artifacts.

~~~js
await verifyDraftGenerationNoteScope(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L188) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4583)

## verifyDraftGenerationOutcome

[JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationoutcome) · [ES](../../../../es/sdk/reference/javascript/generation.md#verifydraftgenerationoutcome) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationoutcome)

**When to use**　Record which candidate a generation request returned.

**What you get**　Create an Outcome or validate it against the supplied request and candidate materials.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify a received outcome without applying or adopting the candidate.

~~~js
await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L148) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4568)

## verifyDraftGenerationPackageScope

[JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationpackagescope) · [ES](../../../../es/sdk/reference/javascript/generation.md#verifydraftgenerationpackagescope) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationpackagescope)

**When to use**　Check whether an arrangement candidate changed only the permitted passage.

**What you get**　Inspect note ranges or package differences to decide whether to accept the candidate.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify the bounded package delta, including exact dependent digest updates.

~~~js
await verifyDraftGenerationPackageScope(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L236) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4169)

## verifyDraftGenerationRequest

[JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftgenerationrequest) · [ES](../../../../es/sdk/reference/javascript/generation.md#verifydraftgenerationrequest) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftgenerationrequest)

**When to use**　Request generation for a song and verify the source on receipt.

**What you get**　Create a Request or validate its correspondence with the supplied Context and ZIP.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Verify an external generation request with the supplied context and ZIP.

~~~js
await verifyDraftGenerationRequest(source, limits, context, request, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpInspection<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L90) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../examples/sdk/generation_from_history.mjs#L43)

## verifyDraftRenderReplacementPackageScope

[JA](../../../../ja/sdk/reference/javascript/generation.md#verifydraftrenderreplacementpackagescope) · [ES](../../../../es/sdk/reference/javascript/generation.md#verifydraftrenderreplacementpackagescope) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifydraftrenderreplacementpackagescope)

**When to use**　Review the impact of a proposed render replacement.

**What you get**　Compare supported dependencies and package differences, including the saved audio under inspection.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation) · [Production](../../../../../OVERVIEW.md#production)

Verify a single replacement Render package delta and the exact bound generation outcome.

~~~js
await verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)
~~~

**Returns** `Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...`

[Declaration](../../../../../../sdk/typescript/src/native-generation.ts#L424) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2984)

## verifyGenerationRequestMember

[JA](../../../../ja/sdk/reference/javascript/generation.md#verifygenerationrequestmember) · [ES](../../../../es/sdk/reference/javascript/generation.md#verifygenerationrequestmember) · [ZH](../../../../zh/sdk/reference/javascript/generation.md#verifygenerationrequestmember)

**When to use**　Compare a separately received request with the one stored in a package.

**What you get**　Check the Request bytes at the explicitly supplied member path.

**Relevant part of OSTF**　[Generation](../../../../../OVERVIEW.md#generation)

Corroborate the exact Request bytes at a caller-selected package member path.

~~~js
await verifyGenerationRequestMember(artifact, path, requestSha256, requestByteLength)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/generation_exchange.ts#L53) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
