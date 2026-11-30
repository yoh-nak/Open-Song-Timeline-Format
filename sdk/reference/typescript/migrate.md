# TypeScript · Read Lite and convert formats

Liteの譜面を読み、版や形式を変換する。

[言語別索引 / Index](README.md)

## appendCandidateHistorySnapshot

![appendCandidateHistorySnapshot · function](../figures/typescript/api-appendCandidateHistorySnapshot.svg)

Append the input candidate ZIP itself as a named checkpoint.

~~~typescript
appendCandidateHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await appendCandidateHistorySnapshot(source, limits, historyId, path)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L369) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot)

## authorBaselineProjectionProvenance

![authorBaselineProjectionProvenance · function](../figures/typescript/api-authorBaselineProjectionProvenance.svg)

Author an external 5.4 exact-byte provenance report after replaying the projection.

~~~typescript
authorBaselineProjectionProvenance(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, input: { id: string; draftUri: string; baselineUri: string; maxDocumentBytes: number; preparedSession?: BaselinePreparedSessionProjection; maxArchivedEvidenceBytes?: number }): Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorBaselineProjectionProvenance(baselineSource, baselineLimits, draftSource, draftLimits, input)`

**戻り値 / Returns** `Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1136) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4106)

## authorMigratedGenerationContext

![authorMigratedGenerationContext · function](../figures/typescript/api-authorMigratedGenerationContext.svg)

Migrate a verified historical musical snapshot and author a new external draft Context.

~~~typescript
authorMigratedGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits, input: { sourceContextId: string; contextId: string; maxDocumentBytes: number }): Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...
~~~

**呼び出し方 / Call** `await authorMigratedGenerationContext(source, limits, snapshotLimits, input)`

**戻り値 / Returns** `Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L151) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L26)

## authorMigratedGenerationRequest

![authorMigratedGenerationRequest · function](../figures/typescript/api-authorMigratedGenerationRequest.svg)

Author a new request from the verified migrated Context and return lineage separately.

~~~typescript
authorMigratedGenerationRequest(source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, selection: MigratedGenerationSelection, input: DraftGenerationInput): Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorMigratedGenerationRequest(source, limits, draft, draftLimits, context, maxDocumentBytes, selection, input)`

**戻り値 / Returns** `Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L236) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L34)

## authorMigratedReproducibilitySubject

![authorMigratedReproducibilitySubject · function](../figures/typescript/api-authorMigratedReproducibilitySubject.svg)

Preserve baseline observations in history and author an unknown assertion for the migrated subject.

~~~typescript
authorMigratedReproducibilitySubject(source: Uint8Array, limits: OstfpLimits, input: { documentPath: string; claimId: string; maxDocumentBytes: number }): Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...
~~~

**呼び出し方 / Call** `await authorMigratedReproducibilitySubject(source, limits, input)`

**戻り値 / Returns** `Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L712) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L558)

## BaselineAudioRenderReplayOptions

![BaselineAudioRenderReplayOptions · interface](../figures/typescript/api-BaselineAudioRenderReplayOptions.svg)

~~~typescript
BaselineAudioRenderReplayOptions
~~~

**公開メンバー / Members**

- `candidateSource?: boolean`

**この型を使う操作 / Used by** [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) · [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1040)

## BaselinePreparedSessionProjection

![BaselinePreparedSessionProjection · interface](../figures/typescript/api-BaselinePreparedSessionProjection.svg)

~~~typescript
BaselinePreparedSessionProjection
~~~

**公開メンバー / Members**

- `participants: readonly BaselineSessionParticipant[]`
- `maxDocumentBytes: number`

**この型を使う操作 / Used by** [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) · [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L818) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## collapseToLite

![collapseToLite · function](../figures/typescript/api-collapseToLite.svg)

Collapse a standalone Core JSON value only if re-expansion reproduces it completely.

**用途**　To Lite — 対応範囲を確認して簡略表現にまとめる。

~~~typescript
collapseToLite(value: unknown, maxEvents: number): Record<string, unknown>
~~~

**呼び出し方 / Call** `collapseToLite(value, maxEvents)`

**戻り値 / Returns** `Record<string, unknown>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L468) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## convertCoreToLite

![convertCoreToLite · function](../figures/typescript/api-convertCoreToLite.svg)

Convert standalone Core bytes to Lite only after exact logical round-trip validation.

~~~typescript
convertCoreToLite(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, locations)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L30) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5093)

## convertLiteToCore

![convertLiteToCore · function](../figures/typescript/api-convertLiteToCore.svg)

Serialize a Lite expansion and identify both exact artifacts.

~~~typescript
convertLiteToCore(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents, locations)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5053)

## convertOstfpToLite

![convertOstfpToLite · function](../figures/typescript/api-convertOstfpToLite.svg)

Pass null to retain the project identity, or explicitly identify a dispensable wrapper.

~~~typescript
convertOstfpToLite(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L98) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5171)

## DraftAudioRenderMigrationDiagnostic

![DraftAudioRenderMigrationDiagnostic · interface](../figures/typescript/api-DraftAudioRenderMigrationDiagnostic.svg)

~~~typescript
DraftAudioRenderMigrationDiagnostic
~~~

**公開メンバー / Members**

- `documentPath: string`
- `pointer: string`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1029)

## DraftAudioRenderProvenanceDiagnostic

![DraftAudioRenderProvenanceDiagnostic · interface](../figures/typescript/api-DraftAudioRenderProvenanceDiagnostic.svg)

~~~typescript
DraftAudioRenderProvenanceDiagnostic
~~~

**公開メンバー / Members**

- `hopIndex: number`
- `renderId: string`

**この型を使う操作 / Used by** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1412)

## DraftAudioRenderProvenanceHop

![DraftAudioRenderProvenanceHop · interface](../figures/typescript/api-DraftAudioRenderProvenanceHop.svg)

~~~typescript
DraftAudioRenderProvenanceHop
~~~

**公開メンバー / Members**

- `kind: "score-edit" | "migration"`

**この型を使う操作 / Used by** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1408)

## DraftAudioRenderProvenanceLimits

![DraftAudioRenderProvenanceLimits · interface](../figures/typescript/api-DraftAudioRenderProvenanceLimits.svg)

~~~typescript
DraftAudioRenderProvenanceLimits
~~~

**公開メンバー / Members**

- `historyLimits: OstfpLimits`
- `maxHops: number`
- `maxTotalArchiveBytes: number`
- `maxTotalExpandedBytes: number`

**この型を使う操作 / Used by** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1401)

## DraftOstfpBaselineProjectionOptions

![DraftOstfpBaselineProjectionOptions · interface](../figures/typescript/api-DraftOstfpBaselineProjectionOptions.svg)

~~~typescript
DraftOstfpBaselineProjectionOptions
~~~

**公開メンバー / Members**

- `preparedSession?: BaselinePreparedSessionProjection`
- `maxArchivedEvidenceBytes?: number`

**この型を使う操作 / Used by** [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) · [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) · [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L823)

## expandLite

![expandLite · function](../figures/typescript/api-expandLite.svg)

Expand a JSON logical value to fresh Core 5.4.0 under a caller-selected output event limit.

**用途**　Lite — 簡略表現を展開する。

~~~typescript
expandLite(value: unknown, maxEvents: number): { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }
~~~

**呼び出し方 / Call** `expandLite(value, maxEvents)`

**戻り値 / Returns** `{ format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L335) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## expandLiteBytes

![expandLiteBytes · function](../figures/typescript/api-expandLiteBytes.svg)

Expand bounded Lite UTF-8 bytes while retaining the exact original artifact.

**用途**　Lite Bytes — 簡略表現を展開する。

~~~typescript
expandLiteBytes(source: Uint8Array, maxByteLength: number, maxEvents: number): { original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...
~~~

**呼び出し方 / Call** `expandLiteBytes(source, maxByteLength, maxEvents)`

**戻り値 / Returns** `{ original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L8) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../examples/sdk/first-chart/chart.mjs#L7)

## extractDraftOstfpBaselineBlockedCompanions

![extractDraftOstfpBaselineBlockedCompanions · function](../figures/typescript/api-extractDraftOstfpBaselineBlockedCompanions.svg)

Preserve blocked companion bytes alongside their exact source ZIP identity.

~~~typescript
extractDraftOstfpBaselineBlockedCompanions(source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number): Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>
~~~

**呼び出し方 / Call** `await extractDraftOstfpBaselineBlockedCompanions(source, limits, maxExtractedBytes)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L765) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4164)

## extractOstfpMigrationEvidence

![extractOstfpMigrationEvidence · function](../figures/typescript/api-extractOstfpMigrationEvidence.svg)

Read exact baseline evidence members requiring explicit reissue for draft migration.

~~~typescript
extractOstfpMigrationEvidence(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...
~~~

**呼び出し方 / Call** `await extractOstfpMigrationEvidence(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L47) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L539)

## extractOstfpMigrationReviewCompanions

![extractOstfpMigrationReviewCompanions · function](../figures/typescript/api-extractOstfpMigrationReviewCompanions.svg)

Extract exact baseline members that need review before draft rebinding.

~~~typescript
extractOstfpMigrationReviewCompanions(source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number): Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>
~~~

**呼び出し方 / Call** `await extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L778) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2109)

## inspectDraftAudioRenderProvenance

![inspectDraftAudioRenderProvenance · function](../figures/typescript/api-inspectDraftAudioRenderProvenance.svg)

Follow one render's declared chain under independent and cumulative history limits.

**用途**　Draft Audio Render Provenance — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectDraftAudioRenderProvenance(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, limits: DraftAudioRenderProvenanceLimits): Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>
~~~

**呼び出し方 / Call** `await inspectDraftAudioRenderProvenance(draft, renderId, limits)`

**戻り値 / Returns** `Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1418) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3766)

## inspectDraftHistoryProject

![inspectDraftHistoryProject · function](../figures/typescript/api-inspectDraftHistoryProject.svg)

Explicitly open one historical baseline project under independent ZIP limits.

**用途**　Draft History Project — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectDraftHistoryProject(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits): Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await inspectDraftHistoryProject(draft, historyId, limits)`

**戻り値 / Returns** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L316) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3414)

## inspectDraftHistorySnapshot

![inspectDraftHistorySnapshot · function](../figures/typescript/api-inspectDraftHistorySnapshot.svg)

Explicitly open one recorded pre-edit draft project under independent ZIP limits.

**用途**　Draft History Snapshot — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectDraftHistorySnapshot(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits): Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpInspection<"6.0.0-draft.1">; }>>
~~~

**呼び出し方 / Call** `await inspectDraftHistorySnapshot(draft, historyId, limits)`

**戻り値 / Returns** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpInspection<"6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L353) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3581)

## inspectDraftOstfpBaselineCompanions

![inspectDraftOstfpBaselineCompanions · function](../figures/typescript/api-inspectDraftOstfpBaselineCompanions.svg)

Inspect companion compatibility without constructing a baseline package.

**用途**　Draft Ostfp Baseline Companions — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectDraftOstfpBaselineCompanions(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `/documents/${number}`; }>[]; }>>
~~~

**呼び出し方 / Call** `await inspectDraftOstfpBaselineCompanions(source, limits)`

**戻り値 / Returns** ``Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `/documents/${number}`; }>[]; }>>``

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L760) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4128)

## inspectMigratedGenerationLineage

![inspectMigratedGenerationLineage · function](../figures/typescript/api-inspectMigratedGenerationLineage.svg)

Associate fresh draft Context evidence with one explicitly selected historical candidate.

**用途**　Migrated Generation Lineage — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectMigratedGenerationLineage(source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits, context: Uint8Array, maxContextBytes: number, selection: MigratedGenerationSelection): Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await inspectMigratedGenerationLineage(source, limits, draft, draftLimits, context, maxContextBytes, selection)`

**戻り値 / Returns** `Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L174) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L631)

## LiteCollapseError

![LiteCollapseError · class](../figures/typescript/api-LiteCollapseError.svg)

~~~typescript
LiteCollapseError
~~~

**公開メンバー / Members**

- `issues: readonly LiteCollapseIssue[]`
- `report?: Readonly<Record<string, unknown>>`
- `constructor(readonly pointer: string, readonly reason: LiteCollapseReason, readonly documentPath?: string, issues: readonly LiteCollapseIssue[] = [{ pointer, reason }], readonly truncated = false): LiteCollapseError`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![LiteCollapseError.constructor](../figures/typescript/api-LiteCollapseError.constructor.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L442) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion)

## LiteCollapseIssue

![LiteCollapseIssue · interface](../figures/typescript/api-LiteCollapseIssue.svg)

~~~typescript
LiteCollapseIssue
~~~

**公開メンバー / Members**

- `pointer: string`
- `reason: LiteCollapseReason`
- `documentPath?: string`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L434)

## LiteCollapseReason

![LiteCollapseReason · type](../figures/typescript/api-LiteCollapseReason.svg)

~~~typescript
type LiteCollapseReason = "outside-subset" | "source-member" | "missing-member" | "array-length" | "different-value"
~~~

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L432)

## LiteConversionLocations

![LiteConversionLocations · interface](../figures/typescript/api-LiteConversionLocations.svg)

~~~typescript
LiteConversionLocations
~~~

**公開メンバー / Members**

- `sourceUri: string`
- `outputUri: string`

**この型を使う操作 / Used by** [convertCoreToLite](migrate.md#convertcoretolite) · [convertLiteToCore](migrate.md#convertlitetocore) · [convertOstfpToLite](migrate.md#convertostfptolite) · [projectCoreToLite](migrate.md#projectcoretolite)

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L14) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion)

## LiteOmittedSongField

![LiteOmittedSongField · type](../figures/typescript/api-LiteOmittedSongField.svg)

~~~typescript
type LiteOmittedSongField = "subtitle" | "description" | "languages"
~~~

**この型を使う操作 / Used by** [projectCoreToLite](migrate.md#projectcoretolite)

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L40)

## LiteWindowNote

![LiteWindowNote · interface](../figures/typescript/api-LiteWindowNote.svg)

~~~typescript
LiteWindowNote
~~~

**公開メンバー / Members**

- `id: string`
- `clipId: string`
- `startTick: number`
- `endTick: number`
- `pitch: number`
- `velocity?: number`

**この型を使う操作 / Used by** [readLiteNoteWindow](migrate.md#readlitenotewindow)

[宣言 / Source](../../../sdk/typescript/src/lite-note-window.ts#L4)

## matchesMigrationHistoryMember

![matchesMigrationHistoryMember · function](../figures/typescript/api-matchesMigrationHistoryMember.svg)

Compare an already bounded history member to its declared exact identity.

~~~typescript
matchesMigrationHistoryMember(member: ByteSequence, expected: ArtifactIdentity): Promise<boolean>
~~~

**呼び出し方 / Call** `await matchesMigrationHistoryMember(member, expected)`

**戻り値 / Returns** `Promise<boolean>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L417) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4722)

## migrateCoreToNativeDraft

![migrateCoreToNativeDraft · function](../figures/typescript/api-migrateCoreToNativeDraft.svg)

Migrate standalone 5.4 Core and return both exact artifacts.

**用途**　Core To Native Draft — 対応する版へデータを移行する。

~~~typescript
migrateCoreToNativeDraft(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**呼び出し方 / Call** `await migrateCoreToNativeDraft(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L423) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L463)

## MigratedGenerationSelection

![MigratedGenerationSelection · interface](../figures/typescript/api-MigratedGenerationSelection.svg)

~~~typescript
MigratedGenerationSelection
~~~

**公開メンバー / Members**

- `candidateId: string`
- `contextRole: "base" | "output"`
- `snapshotLimits: OstfpLimits`

**この型を使う操作 / Used by** [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) · [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage)

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L182)

## migrateDraftCoreToCandidate

![migrateDraftCoreToCandidate · function](../figures/typescript/api-migrateDraftCoreToCandidate.svg)

Convert a standalone draft Core in the verified baseline-compatible subset.

**用途**　Draft Core To Candidate — 対応する版へデータを移行する。

~~~typescript
migrateDraftCoreToCandidate(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**呼び出し方 / Call** `await migrateDraftCoreToCandidate(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L453) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L464)

## migrateDraftOstfpToCandidate

![migrateDraftOstfpToCandidate · function](../figures/typescript/api-migrateDraftOstfpToCandidate.svg)

Convert a scoped draft OSTFP, retaining its original ZIP and unchanged member bytes.

**用途**　Draft Ostfp To Candidate — 対応する版へデータを移行する。

~~~typescript
migrateDraftOstfpToCandidate(source: Uint8Array, limits: OstfpLimits, options: { readonly reissueAudioRenders?: boolean } = {}): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpInspection<...>; }>>
~~~

**呼び出し方 / Call** `await migrateDraftOstfpToCandidate(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L581) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L18)

## migrateOstfpToNativeDraft

![migrateOstfpToNativeDraft · function](../figures/typescript/api-migrateOstfpToNativeDraft.svg)

Write and re-open the draft-1 migration of an eligible baseline package.

**用途**　Ostfp To Native Draft — 対応する版へデータを移行する。

~~~typescript
migrateOstfpToNativeDraft(source: Uint8Array, limits: OstfpLimits, options: OstfpMigrationOptions = {}): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...
~~~

**呼び出し方 / Call** `await migrateOstfpToNativeDraft(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L504) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L17)

## planNativeOstfpMigration

![planNativeOstfpMigration · function](../figures/typescript/api-planNativeOstfpMigration.svg)

Determine eligibility for the package prototype without writing or rebinding it.

~~~typescript
planNativeOstfpMigration(source: Awaited<ReturnType<typeof inspectOstfpMigrationSource>>, options: OstfpMigrationOptions = {}): Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>
~~~

**呼び出し方 / Call** `planNativeOstfpMigration(source, options)`

**戻り値 / Returns** `Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L28) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L481)

## planOstfpGenerationReissue

![planOstfpGenerationReissue · function](../figures/typescript/api-planOstfpGenerationReissue.svg)

Inspect historical Generation contexts before any draft evidence is reissued.

~~~typescript
planOstfpGenerationReissue(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...
~~~

**呼び出し方 / Call** `await planOstfpGenerationReissue(source, limits, snapshotLimits)`

**戻り値 / Returns** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L86) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L22)

## projectCandidateCoreToBaseline

![projectCandidateCoreToBaseline · function](../figures/typescript/api-projectCandidateCoreToBaseline.svg)

Project a candidate Core to 5.4 when version-only replay reproduces the exact candidate bytes.

**用途**　Candidate Core To Baseline — 目的に必要なデータを取り出す。

~~~typescript
projectCandidateCoreToBaseline(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**呼び出し方 / Call** `await projectCandidateCoreToBaseline(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L486) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L462)

## projectCandidateOstfpToBaseline

![projectCandidateOstfpToBaseline · function](../figures/typescript/api-projectCandidateOstfpToBaseline.svg)

Project a candidate package with supported active companions into fixed 5.4.

**用途**　Candidate Ostfp To Baseline — 目的に必要なデータを取り出す。

~~~typescript
projectCandidateOstfpToBaseline(source: Uint8Array, limits: OstfpLimits, options: DraftOstfpBaselineProjectionOptions = {}): Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...
~~~

**呼び出し方 / Call** `await projectCandidateOstfpToBaseline(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L835) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L21)

## projectCoreToLite

![projectCoreToLite · function](../figures/typescript/api-projectCoreToLite.svg)

Project standalone Core to Lite with explicitly authorized Song metadata omissions.

**用途**　Core To Lite — 目的に必要なデータを取り出す。

~~~typescript
projectCoreToLite(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/lite.ts#L51) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#lite-expansion) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5239)

## projectDraftCoreToBaseline

![projectDraftCoreToBaseline · function](../figures/typescript/api-projectDraftCoreToBaseline.svg)

Project standalone draft Core when the baseline migration reproduces the exact input.

**用途**　Draft Core To Baseline — 目的に必要なデータを取り出す。

~~~typescript
projectDraftCoreToBaseline(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**呼び出し方 / Call** `await projectDraftCoreToBaseline(source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L467) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-draft-core-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L535)

## projectDraftOstfpToBaseline

![projectDraftOstfpToBaseline · function](../figures/typescript/api-projectDraftOstfpToBaseline.svg)

Project current active draft members into a 5.4 package with newly bound companions.

**用途**　Draft Ostfp To Baseline — 目的に必要なデータを取り出す。

~~~typescript
projectDraftOstfpToBaseline(source: Uint8Array, limits: OstfpLimits, options: DraftOstfpBaselineProjectionOptions = {}): Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...
~~~

**呼び出し方 / Call** `await projectDraftOstfpToBaseline(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L829) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L740)

## projectOstfpToScore

![projectOstfpToScore · function](../figures/typescript/api-projectOstfpToScore.svg)

Explicitly project a package to its existing Score; retain the package separately.

**用途**　Ostfp To Score — 目的に必要なデータを取り出す。

~~~typescript
projectOstfpToScore(packageView: OstfpInspection): Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>
~~~

**呼び出し方 / Call** `projectOstfpToScore(packageView)`

**戻り値 / Returns** `Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1487) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.mjs#L18)

## readLiteNoteWindow

![readLiteNoteWindow · function](../figures/typescript/api-readLiteNoteWindow.svg)

Read full note gates intersecting [startTick, endTick) in 960-PPQ song coordinates.

**用途**　Lite Note Window — 指定した入力から保存済みの情報を読み取る。

~~~typescript
readLiteNoteWindow(source: Uint8Array, startTick: number, endTick: number, maxInputBytes: number, maxEvents: number): LiteWindowNote[]
~~~

**呼び出し方 / Call** `readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)`

**戻り値 / Returns** `LiteWindowNote[]`

[宣言 / Source](../../../sdk/typescript/src/lite-note-window.ts#L14) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-lite-note-window) · [実際の呼び出し / Example](../../../examples/sdk/note-window/read.mjs#L4)

## restoreCandidateHistorySnapshot

![restoreCandidateHistorySnapshot · function](../figures/typescript/api-restoreCandidateHistorySnapshot.svg)

Restore the exact bytes of a selected candidate project history member.

~~~typescript
restoreCandidateHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>
~~~

**呼び出し方 / Call** `await restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L393) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot)

## restoreCandidateMigrationSource

![restoreCandidateMigrationSource · function](../figures/typescript/api-restoreCandidateMigrationSource.svg)

Return the exact baseline migration source from a candidate package.

~~~typescript
restoreCandidateMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await restoreCandidateMigrationSource(source, limits, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L337) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L22)

## restoreDraftHistorySnapshot

![restoreDraftHistorySnapshot · function](../figures/typescript/api-restoreDraftHistorySnapshot.svg)

Return a selected draft project history member without replaying or applying it.

~~~typescript
restoreDraftHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>
~~~

**呼び出し方 / Call** `await restoreDraftHistorySnapshot(source, limits, historyId, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L359) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出)

## restoreDraftMigrationSource

![restoreDraftMigrationSource · function](../figures/typescript/api-restoreDraftMigrationSource.svg)

Return the exact baseline migration source, independently bounded and re-inspected.

~~~typescript
restoreDraftMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await restoreDraftMigrationSource(source, limits, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L331) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../examples/sdk/generation_from_history.mjs#L18)

## validateBaselineAudioRenderProjections

![validateBaselineAudioRenderProjections · function](../figures/typescript/api-validateBaselineAudioRenderProjections.svg)

Audit declared baseline Render projections with one replay of the supplied draft.

**用途**　Baseline Audio Render Projections — 対象範囲を検査し、診断を得る。

~~~typescript
validateBaselineAudioRenderProjections(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {}): Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await validateBaselineAudioRenderProjections(baselineSource, baselineLimits, draftSource, draftLimits, options)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1055) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3384)

## validateDraftAudioRenderMigrations

![validateDraftAudioRenderMigrations · function](../figures/typescript/api-validateDraftAudioRenderMigrations.svg)

Audit all declared render migration claims with a single bounded read of the source history.

**用途**　Draft Audio Render Migrations — 対象範囲を検査し、診断を得る。

~~~typescript
validateDraftAudioRenderMigrations(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...
~~~

**呼び出し方 / Call** `await validateDraftAudioRenderMigrations(source, limits, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1352) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3712)

## validateDraftAudioRenderScoreEdits

![validateDraftAudioRenderScoreEdits · function](../figures/typescript/api-validateDraftAudioRenderScoreEdits.svg)

Audit declared Score metadata render reissues with one bounded read of pre-edit history.

**用途**　Draft Audio Render Score Edits — 対象範囲を検査し、診断を得る。

~~~typescript
validateDraftAudioRenderScoreEdits(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...
~~~

**呼び出し方 / Call** `await validateDraftAudioRenderScoreEdits(source, limits, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1357) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3697)

## verifyBaselineAudioRenderProjection

![verifyBaselineAudioRenderProjection · function](../figures/typescript/api-verifyBaselineAudioRenderProjection.svg)

Verify a selected baseline Render and all members reproduced by the projection.

**用途**　Baseline Audio Render Projection — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyBaselineAudioRenderProjection(baselineSource: Uint8Array, baselineLimits: OstfpLimits, renderId: string, draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {}): Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>
~~~

**呼び出し方 / Call** `await verifyBaselineAudioRenderProjection(baselineSource, baselineLimits, renderId, draftSource, draftLimits, options)`

**戻り値 / Returns** `Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1045) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L755)

## verifyBaselinePreparedSessionProjection

![verifyBaselinePreparedSessionProjection · function](../figures/typescript/api-verifyBaselinePreparedSessionProjection.svg)

Reproduce a baseline prepared session using an independently supplied participant roster.

**用途**　Baseline Prepared Session Projection — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyBaselinePreparedSessionProjection(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, preparedSession: BaselinePreparedSessionProjection, options: Pick<DraftOstfpBaselineProjectionOptions, "maxArchivedEvidenceBytes"> = {}): Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await verifyBaselinePreparedSessionProjection(baselineSource, baselineLimits, draftSource, draftLimits, preparedSession, options)`

**戻り値 / Returns** `Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1121) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3673)

## verifyCandidateAudioRenderMigration

![verifyCandidateAudioRenderMigration · function](../figures/typescript/api-verifyCandidateAudioRenderMigration.svg)

Verify exact candidate ZIP bytes by replaying a selected archived draft Render migration.

**用途**　Candidate Audio Render Migration — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyCandidateAudioRenderMigration(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await verifyCandidateAudioRenderMigration(source, limits, historyId, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L690) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3342)

## verifyDraftAudioRenderMigration

![verifyDraftAudioRenderMigration · function](../figures/typescript/api-verifyDraftAudioRenderMigration.svg)

Verify one reissue using the checked bindings of both archives and the exact migration transform.

**用途**　Draft Audio Render Migration — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftAudioRenderMigration(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits): Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await verifyDraftAudioRenderMigration(draft, renderId, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1320) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3425)

## verifyDraftAudioRenderScoreEdit

![verifyDraftAudioRenderScoreEdit · function](../figures/typescript/api-verifyDraftAudioRenderScoreEdit.svg)

Verify a Score metadata render reissue against its bounded pre-edit snapshot.

**用途**　Draft Audio Render Score Edit — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftAudioRenderScoreEdit(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits): Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await verifyDraftAudioRenderScoreEdit(draft, renderId, historyLimits)`

**戻り値 / Returns** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/conversion.ts#L1325) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3595)
