# TypeScript · Track generation inputs, candidates and adoption

生成の入力・候補・採用を追う。

[言語別索引 / Index](README.md)

## adoptDraftDspFallbackReplacement

![adoptDraftDspFallbackReplacement · function](../figures/typescript/api-adoptDraftDspFallbackReplacement.svg)

Atomically adopt a verified Portable DSP fallback replacement and record its receipt.

**用途**　Draft Dsp Fallback Replacement — 検査した候補を採用する。

~~~typescript
adoptDraftDspFallbackReplacement(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await adoptDraftDspFallbackReplacement(storage, namespace, maxBytes, adoptionId, source, expected, candidate, limits, alternativeId)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L91) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adoptDraftGenerationCandidate

![adoptDraftGenerationCandidate · function](../figures/typescript/api-adoptDraftGenerationCandidate.svg)

**用途**　Draft Generation Candidate — 検査した候補を採用する。

~~~typescript
adoptDraftGenerationCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await adoptDraftGenerationCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L60) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L52)

## adoptDraftRenderReplacementCandidate

![adoptDraftRenderReplacementCandidate · function](../figures/typescript/api-adoptDraftRenderReplacementCandidate.svg)

Explicit adoption for a package with a verified single-Render replacement.

**用途**　Draft Render Replacement Candidate — 検査した候補を採用する。

~~~typescript
adoptDraftRenderReplacementCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await adoptDraftRenderReplacementCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L75) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L766)

## attachBaselineGenerationContext

![attachBaselineGenerationContext · function](../figures/typescript/api-attachBaselineGenerationContext.svg)

Bind a newly authored context and an independent snapshot ZIP to a 5.4 parent.

~~~typescript
attachBaselineGenerationContext(parentSource: Uint8Array, parentLimits: OstfpLimits, snapshotSource: Uint8Array, snapshotLimits: OstfpLimits, input: BaselineGenerationContextInput & { readonly documentPath: string; readonly snapshotPath: string; readonly assetId: string }): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OstfpInspection<...>; }>>
~~~

**呼び出し方 / Call** `await attachBaselineGenerationContext(parentSource, parentLimits, snapshotSource, snapshotLimits, input)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OstfpInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L287) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3194)

## authorBaselineGenerationContext

![authorBaselineGenerationContext · function](../figures/typescript/api-authorBaselineGenerationContext.svg)

Author a fresh standalone Generative Music context for a closed 5.4 musical snapshot.

~~~typescript
authorBaselineGenerationContext(source: Uint8Array, limits: OstfpLimits, input: BaselineGenerationContextInput): Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorBaselineGenerationContext(source, limits, input)`

**戻り値 / Returns** `Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L259) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3174)

## authorDraftGenerationCandidate

![authorDraftGenerationCandidate · function](../figures/typescript/api-authorDraftGenerationCandidate.svg)

Package a proposed Score and verify its Note scope before returning the candidate.

~~~typescript
authorDraftGenerationCandidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, proposedScore: Uint8Array, input: { contextId: string; outcomeId: string; maxDocumentBytes: number; evidenceIds?: Partial<Record<PackageEvidenceRole, string>>; archiveExpressionReports?: readonly string[] }): Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>
~~~

**呼び出し方 / Call** `await authorDraftGenerationCandidate(base, limits, request, proposedScore, input)`

**戻り値 / Returns** `Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L520) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L48)

## authorDraftGenerationOutcome

![authorDraftGenerationOutcome · function](../figures/typescript/api-authorDraftGenerationOutcome.svg)

Bind a verified request to a distinct output project and context.

~~~typescript
authorDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, maxDocumentBytes: number, id: string): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)`

**戻り値 / Returns** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L114) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L42)

## authorDraftGenerationRequest

![authorDraftGenerationRequest · function](../figures/typescript/api-authorDraftGenerationRequest.svg)

Bind a single Track and Score Tick interval to exact context bytes.

~~~typescript
authorDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, input: DraftGenerationInput): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>
~~~

**呼び出し方 / Call** `await authorDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)`

**戻り値 / Returns** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L54) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L40)

## commitGenerationProviderCandidate

![commitGenerationProviderCandidate · function](../figures/typescript/api-commitGenerationProviderCandidate.svg)

Commit a verified candidate and its next running Job State as one revision.

~~~typescript
commitGenerationProviderCandidate(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, publication: Uint8Array, resultProject: Uint8Array, stateMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>
~~~

**呼び出し方 / Call** `await commitGenerationProviderCandidate(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, publication, resultProject, stateMessageId, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2185) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L240)

## commitGenerationProviderJobState

![commitGenerationProviderJobState · function](../figures/typescript/api-commitGenerationProviderJobState.svg)

Commit a trusted worker update. Publication and cancellation flags use their dedicated operations.

~~~typescript
commitGenerationProviderJobState(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, message: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await commitGenerationProviderJobState(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, message, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2292) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L306)

## commitGenerationProviderSubmit

![commitGenerationProviderSubmit · function](../figures/typescript/api-commitGenerationProviderSubmit.svg)

Commit an approved Submit before exposing its acceptance or replay response.

~~~typescript
commitGenerationProviderSubmit(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, serviceNamespace: string, requester: string, submit: InspectedSubmit, requestPath: string, proposedJobId: string, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>
~~~

**呼び出し方 / Call** `await commitGenerationProviderSubmit(storage, storageKey, expectedRevision, serviceNamespace, requester, submit, requestPath, proposedJobId, responseMessageId, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2133) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L201)

## compareCandidateFrameDurationLimit

![compareCandidateFrameDurationLimit · function](../figures/typescript/api-compareCandidateFrameDurationLimit.svg)

Compare a range in the bound PCM source's own frame clock with a literal Offer limit.

**用途**　Candidate Frame Duration Limit — 入力間の対応や差を調べる。

~~~typescript
compareCandidateFrameDurationLimit(archive: Uint8Array, limits: OstfpLimits, offer: Uint8Array, maxDocumentBytes: number, selection: { assetId: string; startFrame: number; frameCount: number }): Promise<"within-limit" | "incompatible">
~~~

**呼び出し方 / Call** `await compareCandidateFrameDurationLimit(archive, limits, offer, maxDocumentBytes, selection)`

**戻り値 / Returns** `Promise<"within-limit" | "incompatible">`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1417) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L99)

## compareCandidateSourceDurationLimit

![compareCandidateSourceDurationLimit · function](../figures/typescript/api-compareCandidateSourceDurationLimit.svg)

Compare a candidate Score's Source Tick range to the literal decimal Offer limit.

**用途**　Candidate Source Duration Limit — 入力間の対応や差を調べる。

~~~typescript
compareCandidateSourceDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**呼び出し方 / Call** `compareCandidateSourceDurationLimit(score, offer, maxDocumentBytes, selection)`

**戻り値 / Returns** `"within-limit" | "incompatible"`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1392) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L69)

## compareDraftVisitDurationLimit

![compareDraftVisitDurationLimit · function](../figures/typescript/api-compareDraftVisitDurationLimit.svg)

Compare a draft finite Visit range to an Offer's literal decimal duration limit.

**用途**　Draft Visit Duration Limit — 入力間の対応や差を調べる。

~~~typescript
compareDraftVisitDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { performancePlanId: string; visitId: string; startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**呼び出し方 / Call** `compareDraftVisitDurationLimit(score, offer, maxDocumentBytes, selection)`

**戻り値 / Returns** `"within-limit" | "incompatible"`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1433) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L71)

## correlateGenerationCandidate

![correlateGenerationCandidate · function](../figures/typescript/api-correlateGenerationCandidate.svg)

Corroborate delivery against a retained job without inventing a missing snapshot.

~~~typescript
correlateGenerationCandidate(candidate: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>, job: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>, prior?: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...
~~~

**呼び出し方 / Call** `correlateGenerationCandidate(candidate, job, prior)`

**戻り値 / Returns** `Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1888) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L42)

## correlateGenerationOffer

![correlateGenerationOffer · function](../figures/typescript/api-correlateGenerationOffer.svg)

Corroborate the exact selected capability and one offer against discovery evidence.

~~~typescript
correlateGenerationOffer(discovery: ReturnType<typeof inspectGenerationCapabilities>, submit: InspectedSubmit): Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>
~~~

**呼び出し方 / Call** `correlateGenerationOffer(discovery, submit)`

**戻り値 / Returns** `Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1297) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L33)

## DraftCandidateReportReissueError

![DraftCandidateReportReissueError · class](../figures/typescript/api-DraftCandidateReportReissueError.svg)

~~~typescript
DraftCandidateReportReissueError
~~~

**公開メンバー / Members**

- `documentPath: string`
- `fields: readonly string[]`
- `constructor(documentPath: string, fields: readonly string[]): DraftCandidateReportReissueError`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![DraftCandidateReportReissueError.constructor](../figures/typescript/api-DraftCandidateReportReissueError.constructor.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L507) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

![DraftGenerationArtifacts · interface](../figures/typescript/api-DraftGenerationArtifacts.svg)

~~~typescript
DraftGenerationArtifacts
~~~

**公開メンバー / Members**

- `project: Uint8Array`
- `context: Uint8Array`

**この型を使う操作 / Used by** [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) · [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) · [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) · [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope)

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L109)

## DraftGenerationInput

![DraftGenerationInput · interface](../figures/typescript/api-DraftGenerationInput.svg)

~~~typescript
DraftGenerationInput
~~~

**公開メンバー / Members**

- `id: string`
- `trackId: string`
- `startTick: number`
- `durationTicks: number`
- `instruction: string`

**この型を使う操作 / Used by** [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) · [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest)

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L11)

## GenerationCandidateDiagnostic

![GenerationCandidateDiagnostic · interface](../figures/typescript/api-GenerationCandidateDiagnostic.svg)

~~~typescript
GenerationCandidateDiagnostic
~~~

**公開メンバー / Members**

- `code: "missing-required-output" | "context-projection" | "resource-binding" | "output-selection" | "output-coverage" | "audio-dependency" | "score-dependency"`
- `severity: "error" | "warning"`
- `status: string`
- `outputId?: unknown`
- `requirementId?: unknown`
- `pointer?: string`
- `evidenceIndex?: number`

**この型を使う操作 / Used by** [validateGenerationCandidate](generation.md#validategenerationcandidate)

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1061)

## GenerationProjectArtifactInspection

![GenerationProjectArtifactInspection · interface](../figures/typescript/api-GenerationProjectArtifactInspection.svg)

~~~typescript
GenerationProjectArtifactInspection
~~~

**公開メンバー / Members**

- `archiveIdentity: Readonly<ArtifactIdentity>`
- `project: OstfpInspection`

**この型を使う操作 / Used by** [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember)

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L23)

## GenerationProviderJob

![GenerationProviderJob · interface](../figures/typescript/api-GenerationProviderJob.svg)

~~~typescript
GenerationProviderJob
~~~

**公開メンバー / Members**

- `requester: string`
- `requestPath: string`
- `submit: InspectedSubmit`
- `history: GenerationHistory`

**この型を使う操作 / Used by** [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2019)

## GenerationSubmissionLedger

![GenerationSubmissionLedger · class](../figures/typescript/api-GenerationSubmissionLedger.svg)

Local ledger for authoritatively approved submissions in one durable service namespace.

~~~typescript
GenerationSubmissionLedger
~~~

**公開メンバー / Members**

- `constructor(readonly serviceNamespace: string): GenerationSubmissionLedger`
- `register(requester: string, submit: InspectedSubmit, newJobId: string): Readonly<{ disposition: "rejected"; code: "SERVICE_STATE_LOST"; }> | Readonly<{ disposition: "rejected"; code: "IDEMPOTENCY_CONFLICT"; }> | Readonly<{ disposition: "rejected"; code: "REQUEST_ID_CONFLICT"; }> | Readonly<...> | Readonly<...> | Readonly<...>` — Register an approved Submit. The requester identity is supplied by the authenticated host.
- `expire(jobId: string): void`
- `markStateLost(): void`
- `activeJobIds(): readonly string[]`
- `verifyAdvancesFrom(previous: GenerationSubmissionLedger): void`
- `verifyRetainedJob(requester: string, submit: InspectedSubmit, jobId: string): void`
- `checkpoint(maxBytes: number): ByteSequence`
- `static restore(serviceNamespace: string, source: Uint8Array, maxBytes: number): GenerationSubmissionLedger`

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

~~~typescript
initializeDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, project: Uint8Array, limits: OstfpLimits, maxBytes: number): Promise<EfficientCheckpointWrite>
~~~

**呼び出し方 / Call** `await initializeDraftAdoption(storage, namespace, project, limits, maxBytes)`

**戻り値 / Returns** `Promise<EfficientCheckpointWrite>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L54) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L50)

## inspectCandidateGenerationInput

![inspectCandidateGenerationInput · function](../figures/typescript/api-inspectCandidateGenerationInput.svg)

Inspect the active candidate Generation context and pin the exact package examined.

**用途**　Candidate Generation Input — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectCandidateGenerationInput(source: Uint8Array, limits: OstfpLimits, contextId: string, expectedArchive?: ArtifactIdentity): Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpInspection<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await inspectCandidateGenerationInput(source, limits, contextId, expectedArchive)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpInspection<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-an-active-generation-input)

## inspectDraftCandidateRenderDependencies

![inspectDraftCandidateRenderDependencies · function](../figures/typescript/api-inspectDraftCandidateRenderDependencies.svg)

Inspect saved Render dependencies of a proposed Score without packaging a candidate.

**用途**　Draft Candidate Render Dependencies — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectDraftCandidateRenderDependencies(source: Uint8Array, limits: OstfpLimits, proposedScore: Uint8Array): Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>
~~~

**呼び出し方 / Call** `await inspectDraftCandidateRenderDependencies(source, limits, proposedScore)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L358) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2846)

## inspectEditionGenerationContext

![inspectEditionGenerationContext · function](../figures/typescript/api-inspectEditionGenerationContext.svg)

Check the exact history-free musical snapshot declared by a full edition Generation document.

**用途**　Edition Generation Context — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEditionGenerationContext(project: OstfpInspection<"6.0.0">, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await inspectEditionGenerationContext(project, snapshotLimits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L343) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectGenerationCancellationReply

![inspectGenerationCancellationReply · function](../figures/typescript/api-inspectGenerationCancellationReply.svg)

Correlate a cancellation acknowledgement without projecting a terminal outcome.

**用途**　Generation Cancellation Reply — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationCancellationReply(cancelRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: ReturnType<typeof jobSnapshot>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**呼び出し方 / Call** `inspectGenerationCancellationReply(cancelRequest, reply, maxMessageBytes, submit, previous)`

**戻り値 / Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1736) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L106)

## inspectGenerationCandidateBinding

![inspectGenerationCandidateBinding · function](../figures/typescript/api-inspectGenerationCandidateBinding.svg)

Correlate a candidate notification and resolve its stored context resources.

**用途**　Generation Candidate Binding — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationCandidateBinding(message: Uint8Array, maxMessageBytes: number, submit: Awaited<ReturnType<typeof inspectGenerationSubmitBinding>>, expectedJobId: string, projectSource: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...
~~~

**呼び出し方 / Call** `await inspectGenerationCandidateBinding(message, maxMessageBytes, submit, expectedJobId, projectSource, limits)`

**戻り値 / Returns** `Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1835) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L37)

## inspectGenerationCapabilities

![inspectGenerationCapabilities · function](../figures/typescript/api-inspectGenerationCapabilities.svg)

Read one explicit discovery exchange and retain its exact request and response.

**用途**　Generation Capabilities — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationCapabilities(request: Uint8Array, reply: Uint8Array, maxMessageBytes: number): Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>
~~~

**呼び出し方 / Call** `inspectGenerationCapabilities(request, reply, maxMessageBytes)`

**戻り値 / Returns** `Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1266) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L32)

## inspectGenerationClientJob

![inspectGenerationClientJob · function](../figures/typescript/api-inspectGenerationClientJob.svg)

Reconcile locally supplied job evidence and keep diagnostic notifications outside the state transition path.

**用途**　Generation Client Job — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationClientJob(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[], diagnosticMessages: readonly Uint8Array[], maxDiagnosticBytes: number): Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...
~~~

**呼び出し方 / Call** `inspectGenerationClientJob(submit, snapshots, publications, diagnosticMessages, maxDiagnosticBytes)`

**戻り値 / Returns** `Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2006) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L45)

## inspectGenerationDiagnostic

![inspectGenerationDiagnostic · function](../figures/typescript/api-inspectGenerationDiagnostic.svg)

Read a wire diagnostic, and bind every identity the sender actually supplied.

**用途**　Generation Diagnostic — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationDiagnostic(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, expectedJobId?: string, expectedReplyTo?: string): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...
~~~

**呼び出し方 / Call** `inspectGenerationDiagnostic(message, maxMessageBytes, submit, expectedJobId, expectedReplyTo)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1970) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationJobHistory

![inspectGenerationJobHistory · function](../figures/typescript/api-inspectGenerationJobHistory.svg)

Validate available history without synthesizing missing sequences.

**用途**　Generation Job History — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationJobHistory(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[] = []): Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......
~~~

**呼び出し方 / Call** `inspectGenerationJobHistory(submit, snapshots, publications)`

**戻り値 / Returns** `Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1919) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L117)

## inspectGenerationJobState

![inspectGenerationJobState · function](../figures/typescript/api-inspectGenerationJobState.svg)

Retain the highest bound Job State and distinguish stale delivery from replay.

**用途**　Generation Job State — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationJobState(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...
~~~

**呼び出し方 / Call** `inspectGenerationJobState(message, maxMessageBytes, submit, previous)`

**戻り値 / Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1688) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L43)

## inspectGenerationProjectArtifact

![inspectGenerationProjectArtifact · function](../figures/typescript/api-inspectGenerationProjectArtifact.svg)

Inspect the ProjectArtifact descriptor from submit or candidate publication.

**用途**　Generation Project Artifact — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationProjectArtifact(descriptor: unknown, source: Uint8Array, limits: OstfpLimits): Promise<GenerationProjectArtifactInspection>
~~~

**呼び出し方 / Call** `await inspectGenerationProjectArtifact(descriptor, source, limits)`

**戻り値 / Returns** `Promise<GenerationProjectArtifactInspection>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L29) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationStatusReply

![inspectGenerationStatusReply · function](../figures/typescript/api-inspectGenerationStatusReply.svg)

Correlate a polling reply to its actual request and the retained complete snapshot.

**用途**　Generation Status Reply — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationStatusReply(statusRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**呼び出し方 / Call** `inspectGenerationStatusReply(statusRequest, reply, maxMessageBytes, submit, previous)`

**戻り値 / Returns** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1768) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L97)

## inspectGenerationSubmission

![inspectGenerationSubmission · function](../figures/typescript/api-inspectGenerationSubmission.svg)

Correlate accepted, replayed or rejected Submission to the exact Submit.

**用途**　Generation Submission — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationSubmission(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit): Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>
~~~

**呼び出し方 / Call** `inspectGenerationSubmission(message, maxMessageBytes, submit)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1654) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L23)

## inspectGenerationSubmitBinding

![inspectGenerationSubmitBinding · function](../figures/typescript/api-inspectGenerationSubmitBinding.svg)

Check frozen Submit bytes and the independently obtained request project.

**用途**　Generation Submit Binding — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectGenerationSubmitBinding(message: Uint8Array, maxMessageBytes: number, maxRequestBytes: number, projectSource: Uint8Array, limits: OstfpLimits, requestPath: string): Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OstfpInspection<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindin...
~~~

**呼び出し方 / Call** `await inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OstfpInspection<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindin...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L17)

## projectOstfpMusicalSnapshot

![projectOstfpMusicalSnapshot · function](../figures/typescript/api-projectOstfpMusicalSnapshot.svg)

Project a fixed 5.4 OSTFP to an independent history-free Score and its musical dependencies.

**用途**　Ostfp Musical Snapshot — 目的に必要なデータを取り出す。

~~~typescript
projectOstfpMusicalSnapshot(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; snapshot: OstfpInspection<"5.4.0">; omittedMemberPaths: readonly string[]; }>>
~~~

**呼び出し方 / Call** `await projectOstfpMusicalSnapshot(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; snapshot: OstfpInspection<"5.4.0">; omittedMemberPaths: readonly string[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/musical-snapshot.ts#L28) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/musical_snapshot.mjs#L6)

## readDraftAdoption

![readDraftAdoption · function](../figures/typescript/api-readDraftAdoption.svg)

**用途**　Draft Adoption — 指定した入力から保存済みの情報を読み取る。

~~~typescript
readDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number): Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>
~~~

**呼び出し方 / Call** `await readDraftAdoption(storage, namespace, maxBytes)`

**戻り値 / Returns** `Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>`

[宣言 / Source](../../../sdk/typescript/src/native-adoption.ts#L32) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/draft-adoption.mjs#L59)

## respondGenerationProviderJob

![respondGenerationProviderJob · function](../figures/typescript/api-respondGenerationProviderJob.svg)

Reply to a job control request using the authenticated host's requester scope.

~~~typescript
respondGenerationProviderJob(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, message: Uint8Array, responseMessageId: string, allowCancel: boolean, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await respondGenerationProviderJob(storage, storageKey, expectedRevision, serviceNamespace, requester, message, responseMessageId, allowCancel, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2231) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L279)

## restoreGenerationProviderCheckpoint

![restoreGenerationProviderCheckpoint · function](../figures/typescript/api-restoreGenerationProviderCheckpoint.svg)

Restore and recheck the original messages and archives in a joint provider checkpoint.

~~~typescript
restoreGenerationProviderCheckpoint(serviceNamespace: string, source: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...
~~~

**呼び出し方 / Call** `await restoreGenerationProviderCheckpoint(serviceNamespace, source, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2040) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L249)

## saveGenerationProviderCheckpoint

![saveGenerationProviderCheckpoint · function](../figures/typescript/api-saveGenerationProviderCheckpoint.svg)

Validate and atomically publish one complete provider checkpoint through revisioned storage.

~~~typescript
saveGenerationProviderCheckpoint(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, ledger: GenerationSubmissionLedger, jobs: readonly GenerationProviderJob[], maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>
~~~

**呼び出し方 / Call** `await saveGenerationProviderCheckpoint(storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L2082) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L172)

## validateBaselineActiveGenerationContext

![validateBaselineActiveGenerationContext · function](../figures/typescript/api-validateBaselineActiveGenerationContext.svg)

Validate the selected active context without requiring an exchange request.

**用途**　Baseline Active Generation Context — 対象範囲を検査し、診断を得る。

~~~typescript
validateBaselineActiveGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await validateBaselineActiveGenerationContext(source, limits, snapshotLimits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L335) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2351)

## validateGenerationCandidate

![validateGenerationCandidate · function](../figures/typescript/api-validateGenerationCandidate.svg)

Report local diagnostics from an inspected candidate while retaining its original evidence.

**用途**　Generation Candidate — 対象範囲を検査し、診断を得る。

~~~typescript
validateGenerationCandidate(binding: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): readonly GenerationCandidateDiagnostic[]
~~~

**呼び出し方 / Call** `validateGenerationCandidate(binding)`

**戻り値 / Returns** `readonly GenerationCandidateDiagnostic[]`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L1795) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/generation-exchange.test.mjs#L41)

## verifyDraftCandidateRenderReplacement

![verifyDraftCandidateRenderReplacement · function](../figures/typescript/api-verifyDraftCandidateRenderReplacement.svg)

Check independently supplied replacement Render bindings without admitting a Note-only candidate.

**用途**　Draft Candidate Render Replacement — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftCandidateRenderReplacement(source: Uint8Array, sourceLimits: OstfpLimits, candidate: Uint8Array, candidateLimits: OstfpLimits, proposedScore: Uint8Array, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L386) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2871)

## verifyDraftGenerationNoteScope

![verifyDraftGenerationNoteScope · function](../figures/typescript/api-verifyDraftGenerationNoteScope.svg)

Check Score-only Note differences after binding the outcome to the exact artifacts.

**用途**　Draft Generation Note Scope — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftGenerationNoteScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>
~~~

**呼び出し方 / Call** `await verifyDraftGenerationNoteScope(base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L188) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4495)

## verifyDraftGenerationOutcome

![verifyDraftGenerationOutcome · function](../figures/typescript/api-verifyDraftGenerationOutcome.svg)

Verify a received outcome without applying or adopting the candidate.

**用途**　Draft Generation Outcome — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...
~~~

**呼び出し方 / Call** `await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L148) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4480)

## verifyDraftGenerationPackageScope

![verifyDraftGenerationPackageScope · function](../figures/typescript/api-verifyDraftGenerationPackageScope.svg)

Verify the bounded package delta, including exact dependent digest updates.

**用途**　Draft Generation Package Scope — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftGenerationPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....
~~~

**呼び出し方 / Call** `await verifyDraftGenerationPackageScope(base, output, limits, request, outcome, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L236) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4081)

## verifyDraftGenerationRequest

![verifyDraftGenerationRequest · function](../figures/typescript/api-verifyDraftGenerationRequest.svg)

Verify an external generation request with the supplied context and ZIP.

**用途**　Draft Generation Request — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, request: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpInspection<...>; }>>
~~~

**呼び出し方 / Call** `await verifyDraftGenerationRequest(source, limits, context, request, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L90) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L43)

## verifyDraftRenderReplacementPackageScope

![verifyDraftRenderReplacementPackageScope · function](../figures/typescript/api-verifyDraftRenderReplacementPackageScope.svg)

Verify a single replacement Render package delta and the exact bound generation outcome.

**用途**　Draft Render Replacement Package Scope — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftRenderReplacementPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...
~~~

**呼び出し方 / Call** `await verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**戻り値 / Returns** `Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...`

[宣言 / Source](../../../sdk/typescript/src/native-generation.ts#L424) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2896)

## verifyGenerationRequestMember

![verifyGenerationRequestMember · function](../figures/typescript/api-verifyGenerationRequestMember.svg)

Corroborate the exact Request bytes at a caller-selected package member path.

**用途**　Generation Request Member — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyGenerationRequestMember(artifact: GenerationProjectArtifactInspection, path: string, requestSha256: unknown, requestByteLength: unknown): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await verifyGenerationRequestMember(artifact, path, requestSha256, requestByteLength)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/generation_exchange.ts#L53) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)
