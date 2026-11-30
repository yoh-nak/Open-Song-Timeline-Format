# JavaScript · Track generation inputs, candidates and adoption

生成の入力・候補・採用を追う。

[言語別索引 / Index](README.md)

## adoptDraftDspFallbackReplacement

![adoptDraftDspFallbackReplacement · function](../figures/typescript/api-adoptDraftDspFallbackReplacement.svg)

Atomically adopt a verified Portable DSP fallback replacement and record its receipt.

**用途**　Draft Dsp Fallback Replacement — 検査した候補を採用する。

~~~js
await adoptDraftDspFallbackReplacement(storage, namespace, maxBytes, adoptionId, source, expected, candidate, limits, alternativeId)
~~~

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L91) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adoptDraftGenerationCandidate

![adoptDraftGenerationCandidate · function](../figures/typescript/api-adoptDraftGenerationCandidate.svg)

**用途**　Draft Generation Candidate — 検査した候補を採用する。

~~~js
await adoptDraftGenerationCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L60) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L52)

## adoptDraftRenderReplacementCandidate

![adoptDraftRenderReplacementCandidate · function](../figures/typescript/api-adoptDraftRenderReplacementCandidate.svg)

Explicit adoption for a package with a verified single-Render replacement.

**用途**　Draft Render Replacement Candidate — 検査した候補を採用する。

~~~js
await adoptDraftRenderReplacementCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)
~~~

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L75) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L766)

## attachBaselineGenerationContext

![attachBaselineGenerationContext · function](../figures/typescript/api-attachBaselineGenerationContext.svg)

Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent.

~~~js
await attachBaselineGenerationContext(parentSource, parentLimits, snapshotSource, snapshotLimits, input)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OstfpInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L287) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3194)

## authorBaselineGenerationContext

![authorBaselineGenerationContext · function](../figures/typescript/api-authorBaselineGenerationContext.svg)

Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot.

~~~js
await authorBaselineGenerationContext(source, limits, input)
~~~

**戻り値 / Returns** `Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L259) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3174)

## authorDraftGenerationCandidate

![authorDraftGenerationCandidate · function](../figures/typescript/api-authorDraftGenerationCandidate.svg)

Package a proposed Score and verify its Note scope before returning the candidate.

~~~js
await authorDraftGenerationCandidate(base, limits, request, proposedScore, input)
~~~

**戻り値 / Returns** `Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L520) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L48)

## authorDraftGenerationOutcome

![authorDraftGenerationOutcome · function](../figures/typescript/api-authorDraftGenerationOutcome.svg)

Bind a verified request to a distinct output project and context.

~~~js
await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)
~~~

**戻り値 / Returns** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L114) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L42)

## authorDraftGenerationRequest

![authorDraftGenerationRequest · function](../figures/typescript/api-authorDraftGenerationRequest.svg)

Bind a single Track and Score Tick interval to exact context bytes.

~~~js
await authorDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)
~~~

**戻り値 / Returns** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L54) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L40)

## commitGenerationProviderCandidate

![commitGenerationProviderCandidate · function](../figures/typescript/api-commitGenerationProviderCandidate.svg)

Commit a verified candidate and its next running Job State as one revision.

~~~js
await commitGenerationProviderCandidate(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, publication, resultProject, stateMessageId, maxBytes, maxMessageBytes, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2185) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L240)

## commitGenerationProviderJobState

![commitGenerationProviderJobState · function](../figures/typescript/api-commitGenerationProviderJobState.svg)

Commit a trusted worker update. Publication and cancellation flags use their dedicated operations.

~~~js
await commitGenerationProviderJobState(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, message, maxBytes, maxMessageBytes, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2292) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L306)

## commitGenerationProviderSubmit

![commitGenerationProviderSubmit · function](../figures/typescript/api-commitGenerationProviderSubmit.svg)

Commit an approved Submit before exposing its acceptance or replay response.

~~~js
await commitGenerationProviderSubmit(storage, storageKey, expectedRevision, serviceNamespace, requester, submit, requestPath, proposedJobId, responseMessageId, maxBytes, maxMessageBytes, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2133) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L201)

## compareCandidateFrameDurationLimit

![compareCandidateFrameDurationLimit · function](../figures/typescript/api-compareCandidateFrameDurationLimit.svg)

Compare a range in the bound PCM source's own frame clock with a literal Offer limit.

**用途**　Candidate Frame Duration Limit — 入力間の対応や差を調べる。

~~~js
await compareCandidateFrameDurationLimit(archive, limits, offer, maxDocumentBytes, selection)
~~~

**戻り値 / Returns** `Promise<"within-limit" | "incompatible">`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1417) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L99)

## compareCandidateSourceDurationLimit

![compareCandidateSourceDurationLimit · function](../figures/typescript/api-compareCandidateSourceDurationLimit.svg)

Compare a candidate Score's Source Tick range to the literal decimal Offer limit.

**用途**　Candidate Source Duration Limit — 入力間の対応や差を調べる。

~~~js
compareCandidateSourceDurationLimit(score, offer, maxDocumentBytes, selection)
~~~

**戻り値 / Returns** `"within-limit" | "incompatible"`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1392) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L69)

## compareDraftVisitDurationLimit

![compareDraftVisitDurationLimit · function](../figures/typescript/api-compareDraftVisitDurationLimit.svg)

Compare a draft finite Visit range to an Offer's literal decimal duration limit.

**用途**　Draft Visit Duration Limit — 入力間の対応や差を調べる。

~~~js
compareDraftVisitDurationLimit(score, offer, maxDocumentBytes, selection)
~~~

**戻り値 / Returns** `"within-limit" | "incompatible"`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1433) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L71)

## correlateGenerationCandidate

![correlateGenerationCandidate · function](../figures/typescript/api-correlateGenerationCandidate.svg)

Corroborate delivery against a retained job without inventing a missing snapshot.

~~~js
correlateGenerationCandidate(candidate, job, prior)
~~~

**戻り値 / Returns** `Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1888) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L42)

## correlateGenerationOffer

![correlateGenerationOffer · function](../figures/typescript/api-correlateGenerationOffer.svg)

Corroborate the exact selected capability and one offer against discovery evidence.

~~~js
correlateGenerationOffer(discovery, submit)
~~~

**戻り値 / Returns** `Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1297) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L33)

## DraftCandidateReportReissueError

![DraftCandidateReportReissueError · class](../figures/typescript/api-DraftCandidateReportReissueError.svg)

~~~js
DraftCandidateReportReissueError
~~~

**公開メンバー / Members**

- `instance.documentPath`
- `instance.fields`
- `new DraftCandidateReportReissueError(documentPath, fields)`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![DraftCandidateReportReissueError.constructor](../figures/typescript/api-DraftCandidateReportReissueError.constructor.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L507) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出)

## GenerationSubmissionLedger

![GenerationSubmissionLedger · class](../figures/typescript/api-GenerationSubmissionLedger.svg)

Local ledger for authoritatively approved submissions in one durable service namespace.

~~~js
GenerationSubmissionLedger
~~~

**公開メンバー / Members**

- `new GenerationSubmissionLedger(serviceNamespace)`
- `instance.register(requester, submit, newJobId)` — Register an approved Submit. The requester identity is supplied by the authenticated host.
- `instance.expire(jobId)`
- `instance.markStateLost()`
- `instance.activeJobIds()`
- `instance.verifyAdvancesFrom(previous)`
- `instance.verifyRetainedJob(requester, submit, jobId)`
- `instance.checkpoint(maxBytes)`
- `GenerationSubmissionLedger.restore(serviceNamespace, source, maxBytes)`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![GenerationSubmissionLedger.constructor](../figures/typescript/api-GenerationSubmissionLedger.constructor.svg)
![GenerationSubmissionLedger.register](../figures/typescript/api-GenerationSubmissionLedger.register.svg)
![GenerationSubmissionLedger.expire](../figures/typescript/api-GenerationSubmissionLedger.expire.svg)
![GenerationSubmissionLedger.markStateLost](../figures/typescript/api-GenerationSubmissionLedger.markStateLost.svg)
![GenerationSubmissionLedger.activeJobIds](../figures/typescript/api-GenerationSubmissionLedger.activeJobIds.svg)
![GenerationSubmissionLedger.verifyAdvancesFrom](../figures/typescript/api-GenerationSubmissionLedger.verifyAdvancesFrom.svg)
![GenerationSubmissionLedger.verifyRetainedJob](../figures/typescript/api-GenerationSubmissionLedger.verifyRetainedJob.svg)
![GenerationSubmissionLedger.checkpoint](../figures/typescript/api-GenerationSubmissionLedger.checkpoint.svg)
![GenerationSubmissionLedger.restore](../figures/typescript/api-GenerationSubmissionLedger.restore.svg)

</details>

**この型を使う操作 / Used by** [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) · [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1085) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## initializeDraftAdoption

![initializeDraftAdoption · function](../figures/typescript/api-initializeDraftAdoption.svg)

~~~js
await initializeDraftAdoption(storage, namespace, project, limits, maxBytes)
~~~

**戻り値 / Returns** `Promise<EfficientCheckpointWrite>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L54) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L50)

## inspectCandidateGenerationInput

![inspectCandidateGenerationInput · function](../figures/typescript/api-inspectCandidateGenerationInput.svg)

Inspect the active candidate Generation context and pin the exact package examined.

**用途**　Candidate Generation Input — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectCandidateGenerationInput(source, limits, contextId, expectedArchive)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpInspection<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-an-active-generation-input)

## inspectDraftCandidateRenderDependencies

![inspectDraftCandidateRenderDependencies · function](../figures/typescript/api-inspectDraftCandidateRenderDependencies.svg)

Inspect saved Render dependencies of a proposed Score without packaging a candidate.

**用途**　Draft Candidate Render Dependencies — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectDraftCandidateRenderDependencies(source, limits, proposedScore)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L358) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2846)

## inspectEditionGenerationContext

![inspectEditionGenerationContext · function](../figures/typescript/api-inspectEditionGenerationContext.svg)

Check the exact history-free musical snapshot declared by a full edition Generation document.

**用途**　Edition Generation Context — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectEditionGenerationContext(project, snapshotLimits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L343) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectGenerationCancellationReply

![inspectGenerationCancellationReply · function](../figures/typescript/api-inspectGenerationCancellationReply.svg)

Correlate a cancellation acknowledgement without projecting a terminal outcome.

**用途**　Generation Cancellation Reply — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectGenerationCancellationReply(cancelRequest, reply, maxMessageBytes, submit, previous)
~~~

**戻り値 / Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1736) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L106)

## inspectGenerationCandidateBinding

![inspectGenerationCandidateBinding · function](../figures/typescript/api-inspectGenerationCandidateBinding.svg)

Correlate a candidate notification and resolve its stored context resources.

**用途**　Generation Candidate Binding — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectGenerationCandidateBinding(message, maxMessageBytes, submit, expectedJobId, projectSource, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1835) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L37)

## inspectGenerationCapabilities

![inspectGenerationCapabilities · function](../figures/typescript/api-inspectGenerationCapabilities.svg)

Read one explicit discovery exchange and retain its exact request and response.

**用途**　Generation Capabilities — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectGenerationCapabilities(request, reply, maxMessageBytes)
~~~

**戻り値 / Returns** `Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1266) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L32)

## inspectGenerationClientJob

![inspectGenerationClientJob · function](../figures/typescript/api-inspectGenerationClientJob.svg)

Reconcile locally supplied job evidence and keep diagnostic notifications outside the state transition path.

**用途**　Generation Client Job — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectGenerationClientJob(submit, snapshots, publications, diagnosticMessages, maxDiagnosticBytes)
~~~

**戻り値 / Returns** `Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2006) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L45)

## inspectGenerationDiagnostic

![inspectGenerationDiagnostic · function](../figures/typescript/api-inspectGenerationDiagnostic.svg)

Read a wire diagnostic, and bind every identity the sender actually supplied.

**用途**　Generation Diagnostic — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectGenerationDiagnostic(message, maxMessageBytes, submit, expectedJobId, expectedReplyTo)
~~~

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1970) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationJobHistory

![inspectGenerationJobHistory · function](../figures/typescript/api-inspectGenerationJobHistory.svg)

Validate available history without synthesizing missing sequences.

**用途**　Generation Job History — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectGenerationJobHistory(submit, snapshots, publications)
~~~

**戻り値 / Returns** `Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1919) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L117)

## inspectGenerationJobState

![inspectGenerationJobState · function](../figures/typescript/api-inspectGenerationJobState.svg)

Retain the highest bound Job State and distinguish stale delivery from replay.

**用途**　Generation Job State — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectGenerationJobState(message, maxMessageBytes, submit, previous)
~~~

**戻り値 / Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1688) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L43)

## inspectGenerationProjectArtifact

![inspectGenerationProjectArtifact · function](../figures/typescript/api-inspectGenerationProjectArtifact.svg)

Inspect the ProjectArtifact descriptor from submit or candidate publication.

**用途**　Generation Project Artifact — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectGenerationProjectArtifact(descriptor, source, limits)
~~~

**戻り値 / Returns** `Promise<GenerationProjectArtifactInspection>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L29) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationStatusReply

![inspectGenerationStatusReply · function](../figures/typescript/api-inspectGenerationStatusReply.svg)

Correlate a polling reply to its actual request and the retained complete snapshot.

**用途**　Generation Status Reply — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectGenerationStatusReply(statusRequest, reply, maxMessageBytes, submit, previous)
~~~

**戻り値 / Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1768) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L97)

## inspectGenerationSubmission

![inspectGenerationSubmission · function](../figures/typescript/api-inspectGenerationSubmission.svg)

Correlate accepted, replayed or rejected Submission to the exact Submit.

**用途**　Generation Submission — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectGenerationSubmission(message, maxMessageBytes, submit)
~~~

**戻り値 / Returns** `Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1654) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L23)

## inspectGenerationSubmitBinding

![inspectGenerationSubmitBinding · function](../figures/typescript/api-inspectGenerationSubmitBinding.svg)

Check frozen Submit bytes and the independently obtained request project.

**用途**　Generation Submit Binding — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OstfpInspection<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindin...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L17)

## projectOstfpMusicalSnapshot

![projectOstfpMusicalSnapshot · function](../figures/typescript/api-projectOstfpMusicalSnapshot.svg)

Project a fixed 5.4 OSTFP to an independent history-free Score and its musical dependencies.

**用途**　Ostfp Musical Snapshot — 目的に必要なデータを取り出す。

~~~js
await projectOstfpMusicalSnapshot(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; snapshot: OstfpInspection<"5.4.0">; omittedMemberPaths: readonly string[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/musical-snapshot.ts#L28) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/musical_snapshot.mjs#L6)

## readDraftAdoption

![readDraftAdoption · function](../figures/typescript/api-readDraftAdoption.svg)

**用途**　Draft Adoption — 指定した入力から保存済みの情報を読み取る。

~~~js
await readDraftAdoption(storage, namespace, maxBytes)
~~~

**戻り値 / Returns** `Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L32) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L59)

## respondGenerationProviderJob

![respondGenerationProviderJob · function](../figures/typescript/api-respondGenerationProviderJob.svg)

Reply to a job control request using the authenticated host's requester scope.

~~~js
await respondGenerationProviderJob(storage, storageKey, expectedRevision, serviceNamespace, requester, message, responseMessageId, allowCancel, maxBytes, maxMessageBytes, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2231) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L279)

## restoreGenerationProviderCheckpoint

![restoreGenerationProviderCheckpoint · function](../figures/typescript/api-restoreGenerationProviderCheckpoint.svg)

Restore and recheck the original messages and archives in a joint provider checkpoint.

~~~js
await restoreGenerationProviderCheckpoint(serviceNamespace, source, maxBytes, maxMessageBytes, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2040) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L249)

## saveGenerationProviderCheckpoint

![saveGenerationProviderCheckpoint · function](../figures/typescript/api-saveGenerationProviderCheckpoint.svg)

Validate and atomically publish one complete provider checkpoint through revisioned storage.

~~~js
await saveGenerationProviderCheckpoint(storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2082) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L172)

## validateBaselineActiveGenerationContext

![validateBaselineActiveGenerationContext · function](../figures/typescript/api-validateBaselineActiveGenerationContext.svg)

Validate the selected active context without requiring an exchange request.

**用途**　Baseline Active Generation Context — 対象範囲を検査し、診断を得る。

~~~js
await validateBaselineActiveGenerationContext(source, limits, snapshotLimits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L335) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2351)

## validateGenerationCandidate

![validateGenerationCandidate · function](../figures/typescript/api-validateGenerationCandidate.svg)

Report local diagnostics from an inspected candidate while retaining its original evidence.

**用途**　Generation Candidate — 対象範囲を検査し、診断を得る。

~~~js
validateGenerationCandidate(binding)
~~~

**戻り値 / Returns** `readonly GenerationCandidateDiagnostic[]`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1795) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L41)

## verifyDraftCandidateRenderReplacement

![verifyDraftCandidateRenderReplacement · function](../figures/typescript/api-verifyDraftCandidateRenderReplacement.svg)

Check independently supplied replacement Render bindings without admitting a Note-only candidate.

**用途**　Draft Candidate Render Replacement — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L386) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2871)

## verifyDraftGenerationNoteScope

![verifyDraftGenerationNoteScope · function](../figures/typescript/api-verifyDraftGenerationNoteScope.svg)

Check Score-only Note differences after binding the outcome to the exact artifacts.

**用途**　Draft Generation Note Scope — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyDraftGenerationNoteScope(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L188) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4495)

## verifyDraftGenerationOutcome

![verifyDraftGenerationOutcome · function](../figures/typescript/api-verifyDraftGenerationOutcome.svg)

Verify a received outcome without applying or adopting the candidate.

**用途**　Draft Generation Outcome — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L148) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4480)

## verifyDraftGenerationPackageScope

![verifyDraftGenerationPackageScope · function](../figures/typescript/api-verifyDraftGenerationPackageScope.svg)

Verify the bounded package delta, including exact dependent digest updates.

**用途**　Draft Generation Package Scope — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyDraftGenerationPackageScope(base, output, limits, request, outcome, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L236) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4081)

## verifyDraftGenerationRequest

![verifyDraftGenerationRequest · function](../figures/typescript/api-verifyDraftGenerationRequest.svg)

Verify an external generation request with the supplied context and ZIP.

**用途**　Draft Generation Request — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyDraftGenerationRequest(source, limits, context, request, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L90) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L43)

## verifyDraftRenderReplacementPackageScope

![verifyDraftRenderReplacementPackageScope · function](../figures/typescript/api-verifyDraftRenderReplacementPackageScope.svg)

Verify a single replacement Render package delta and the exact bound generation outcome.

**用途**　Draft Render Replacement Package Scope — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)
~~~

**戻り値 / Returns** `Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L424) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2896)

## verifyGenerationRequestMember

![verifyGenerationRequestMember · function](../figures/typescript/api-verifyGenerationRequestMember.svg)

Corroborate the exact Request bytes at a caller-selected package member path.

**用途**　Generation Request Member — 参照・識別情報・条件の一致を確認する。

~~~js
await verifyGenerationRequestMember(artifact, path, requestSha256, requestByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L53) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)
