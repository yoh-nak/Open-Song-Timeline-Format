# TypeScript · Open packages and resolve resources

プロジェクトを開き、宣言・素材・参照をたどる。

[言語別索引 / Index](README.md)

## addCandidateProductionHostExtension

![addCandidateProductionHostExtension · function](../figures/typescript/api-addCandidateProductionHostExtension.svg)

Append a new host extension to an existing candidate Production member.

~~~typescript
addCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5555) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1570)

## addOstfpScoreSubtitle

![addOstfpScoreSubtitle · function](../figures/typescript/api-addOstfpScoreSubtitle.svg)

Add a missing Score subtitle and rebind supported OSTFP companions.

~~~typescript
addOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await addOstfpScoreSubtitle(source, expected, subtitle, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5110) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

![appendCandidateHistorySnapshotAndReissueEvidence · function](../figures/typescript/api-appendCandidateHistorySnapshotAndReissueEvidence.svg)

Append a candidate checkpoint and explicitly reissue the affected evidence.

~~~typescript
appendCandidateHistorySnapshotAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3133) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot)

## attachDraftPackageEvidence

![attachDraftPackageEvidence · function](../figures/typescript/api-attachDraftPackageEvidence.svg)

Author and attach an active draft evidence document without binding its own ZIP identity.

~~~typescript
attachDraftPackageEvidence(source: Uint8Array, limits: OstfpLimits, role: PackageEvidenceRole, id: string, path: string, maxDocumentBytes: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3088) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3243)

## AudioModelPlaybackError

![AudioModelPlaybackError · class](../figures/typescript/api-AudioModelPlaybackError.svg)

~~~typescript
AudioModelPlaybackError
~~~

**公開メンバー / Members**

- `constructor(readonly reason: "selection-conflict" | "unresolved-plan" | "participant-mute-automation", readonly renderId: string, readonly editPlanId: string, readonly sourceTick: number, readonly interval?: Readonly<{ planId: string; visitId: string; startTick: number; endTick: number }>): AudioModelPlaybackError`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![AudioModelPlaybackError.constructor](../figures/typescript/api-AudioModelPlaybackError.constructor.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4872) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## DraftAudioModelDeferredRender

![DraftAudioModelDeferredRender · interface](../figures/typescript/api-DraftAudioModelDeferredRender.svg)

~~~typescript
DraftAudioModelDeferredRender
~~~

**公開メンバー / Members**

- `renderId: string`
- `documentPath: string`
- `pointer: string`
- `blockedBy: DraftAudioModelDiagnostic`

**この型を使う操作 / Used by** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3026)

## DraftAudioModelDiagnostic

![DraftAudioModelDiagnostic · interface](../figures/typescript/api-DraftAudioModelDiagnostic.svg)

~~~typescript
DraftAudioModelDiagnostic
~~~

**公開メンバー / Members**

- `documentPath: string`
- `pointer: string`

**この型を使う操作 / Used by** [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) · [validateDraftAudioModel](archive.md#validatedraftaudiomodel) · [validateOstfpAudioModel](archive.md#validateostfpaudiomodel)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3021)

## DraftScoreMetadataEditOptions

![DraftScoreMetadataEditOptions · interface](../figures/typescript/api-DraftScoreMetadataEditOptions.svg)

~~~typescript
DraftScoreMetadataEditOptions
~~~

**公開メンバー / Members**

- `reissueAudioRenders?: boolean`

**この型を使う操作 / Used by** [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) · [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3163)

## extractOstfpInterchangeOriginal

![extractOstfpInterchangeOriginal · function](../figures/typescript/api-extractOstfpInterchangeOriginal.svg)

Extract one explicitly retained Interchange original without transforming its bytes.

~~~typescript
extractOstfpInterchangeOriginal(source: Uint8Array, limits: OstfpLimits, sourceId: string): Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>
~~~

**呼び出し方 / Call** `await extractOstfpInterchangeOriginal(source, limits, sourceId)`

**戻り値 / Returns** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2820) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L937)

## inspectCandidateAudioCompSelection

![inspectCandidateAudioCompSelection · function](../figures/typescript/api-inspectCandidateAudioCompSelection.svg)

Inspect saved Render references before changing the default Audio Comp selection.

**用途**　Candidate Audio Comp Selection — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectCandidateAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**呼び出し方 / Call** `await inspectCandidateAudioCompSelection(source, limits, groupId, compId)`

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5455) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1077)

## inspectEditionOstfp

![inspectEditionOstfp · function](../figures/typescript/api-inspectEditionOstfp.svg)

Open an edition package for read-only inspection, including all supported companion forms.

**用途**　Edition Ostfp — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEditionOstfp(source: Uint8Array, limits: OstfpLimits): Promise<OstfpInspection<"6.0.0">>
~~~

**呼び出し方 / Call** `await inspectEditionOstfp(source, limits)`

**戻り値 / Returns** `Promise<OstfpInspection<"6.0.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3016) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectNativeOstfpCandidate

![inspectNativeOstfpCandidate · function](../figures/typescript/api-inspectNativeOstfpCandidate.svg)

Open the M5 candidate package within the scoped companion contract.

**用途**　Native Ostfp Candidate — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectNativeOstfpCandidate(source: Uint8Array, limits: OstfpLimits): Promise<OstfpInspection<"6.0.0">>
~~~

**呼び出し方 / Call** `await inspectNativeOstfpCandidate(source, limits)`

**戻り値 / Returns** `Promise<OstfpInspection<"6.0.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3010) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

![inspectNativeOstfpDraft · function](../figures/typescript/api-inspectNativeOstfpDraft.svg)

Open a draft-1 package and retain the exact outer and history member bytes.

**用途**　Native Ostfp Draft — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectNativeOstfpDraft(source: Uint8Array, limits: OstfpLimits): Promise<OstfpInspection<"6.0.0-draft.1">>
~~~

**呼び出し方 / Call** `await inspectNativeOstfpDraft(source, limits)`

**戻り値 / Returns** `Promise<OstfpInspection<"6.0.0-draft.1">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3004) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L679)

## inspectOstfp

![inspectOstfp · function](../figures/typescript/api-inspectOstfp.svg)

Inspect a bounded Manifest 1.4.0 / Score 5.4.0 package without writing to disk.

**用途**　Ostfp — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectOstfp(source: Uint8Array, limits: OstfpLimits): Promise<OstfpInspection>
~~~

**呼び出し方 / Call** `await inspectOstfp(source, limits)`

**戻り値 / Returns** `Promise<OstfpInspection>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2758) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-retained-dsp-alternative) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.mjs#L10)

## inspectOstfpAudioCompSelection

![inspectOstfpAudioCompSelection · function](../figures/typescript/api-inspectOstfpAudioCompSelection.svg)

Inspect a fixed OSTFP 1.4.0 Audio Comp selection before saving it.

**用途**　Ostfp Audio Comp Selection — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectOstfpAudioCompSelection(source: Uint8Array, limits: OstfpLimits, groupId: string, compId: string | null): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>
~~~

**呼び出し方 / Call** `await inspectOstfpAudioCompSelection(source, limits, groupId, compId)`

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5462) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L941)

## inspectOstfpHostInventory

![inspectOstfpHostInventory · function](../figures/typescript/api-inspectOstfpHostInventory.svg)

Return the saved version combination and local binding targets of an inspected OSTFP.

**用途**　Ostfp Host Inventory — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectOstfpHostInventory(project: OstfpInspection<CoreReadVersion>): Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>
~~~

**呼び出し方 / Call** `await inspectOstfpHostInventory(project)`

**戻り値 / Returns** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2347)

## inspectOstfpMigrationSource

![inspectOstfpMigrationSource · function](../figures/typescript/api-inspectOstfpMigrationSource.svg)

Inspect migration input without changing any original package bytes or version.

**用途**　Ostfp Migration Source — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectOstfpMigrationSource(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await inspectOstfpMigrationSource(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3993) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L481)

## inspectOstfpPrefix

![inspectOstfpPrefix · function](../figures/typescript/api-inspectOstfpPrefix.svg)

Recognize the first two local records. Retain the input without extracting any members.

**用途**　Ostfp Prefix — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectOstfpPrefix(source: Uint8Array, maxByteLength: number): OstfpPrefixInspection
~~~

**呼び出し方 / Call** `inspectOstfpPrefix(source, maxByteLength)`

**戻り値 / Returns** `OstfpPrefixInspection`

[宣言 / Source](../../../sdk/typescript/src/ostfp.ts#L11) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

![inspectOstfpProductionHostExtension · function](../figures/typescript/api-inspectOstfpProductionHostExtension.svg)

Read one opaque Production host extension without changing the package or its source bytes.

**用途**　Ostfp Production Host Extension — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectOstfpProductionHostExtension(source: Uint8Array, limits: OstfpLimits, namespace: string, version: string, options: { readonly candidate?: boolean } = {}): Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>
~~~

**呼び出し方 / Call** `await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)`

**戻り値 / Returns** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5282) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1520)

## inspectOstfpVelocityEditScope

![inspectOstfpVelocityEditScope · function](../figures/typescript/api-inspectOstfpVelocityEditScope.svg)

Inspect package and companion review requirements before proposing a velocity edit.

**用途**　Ostfp Velocity Edit Scope — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectOstfpVelocityEditScope(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean } = {}): Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>
~~~

**呼び出し方 / Call** `await inspectOstfpVelocityEditScope(source, limits, options)`

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5268) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1333)

## inspectSuppliedOstfpExternalAsset

![inspectSuppliedOstfpExternalAsset · function](../figures/typescript/api-inspectSuppliedOstfpExternalAsset.svg)

Check bytes supplied by a host after authorization, without fetching the URI.

**用途**　Supplied Ostfp External Asset — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectSuppliedOstfpExternalAsset(project: OstfpInspection<CoreReadVersion>, assetId: string, source: Uint8Array, maxByteLength: number): Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>
~~~

**呼び出し方 / Call** `await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)`

**戻り値 / Returns** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/check_host_external_asset.mjs#L24)

## openProject

![openProject · function](../figures/typescript/api-openProject.svg)

Open a standalone Score or an OSTFP by its bytes and declared edition.

**用途**　Project — 入力を開いて読み取り用の結果を得る。

~~~typescript
openProject(source: Uint8Array, limits: OstfpLimits): Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpInspection<"6.0.0" | "5.4.0">>
~~~

**呼び出し方 / Call** `await openProject(source, limits)`

**戻り値 / Returns** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpInspection<"6.0.0" | "5.4.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2786) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#edition-companion-resources) · [実際の呼び出し / Example](../../../examples/sdk/workshop/read-chart.mjs#L7)

## OstfpAudioCropCheck

![OstfpAudioCropCheck · interface](../figures/typescript/api-OstfpAudioCropCheck.svg)

~~~typescript
OstfpAudioCropCheck
~~~

**公開メンバー / Members**

- `groupId: string`
- `compId: string`
- `outputRegionId: string`
- `candidateRegionId: string | null`
- `status: "exact" | "differs" | "unresolved"`
- `gainStatus: "exact" | "differs" | "unresolved"`
- `fadeStatus: "exact" | "differs" | "unrepresentable" | "unresolved"`
- `idealFrameRange: Readonly<{ start: Readonly<{ numerator: string; denominator: string }>; end: Readonly<{ numerator: string; denominator: string }>; }> | null`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L235)

## OstfpAudioSelectionDiagnostic

![OstfpAudioSelectionDiagnostic · interface](../figures/typescript/api-OstfpAudioSelectionDiagnostic.svg)

~~~typescript
OstfpAudioSelectionDiagnostic
~~~

**公開メンバー / Members**

- `code: "missing-region" | "conflicting-region" | "invalid-take-group-channel" | "missing-active-comp" | "managed-region-automation" | "duplicate-visit-override" | "unresolved-finite-visit" | "invalid-visit-source" | "visit-override-outside-group" | "unresolved-visit-comp" | AudioTransitionCode | AudioMemberCode | AudioCropDiagnosticCode | TakeSelectionDiagnosticCode | TakeGroupReferenceCode | TakeIntervalCode`
- `documentPath: string`
- `pointer: string`
- `subjectId: string`
- `cropCheck?: OstfpAudioCropCheck`

**この型を使う操作 / Used by** [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) · [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L154)

## OstfpAudioVisitInspection

![OstfpAudioVisitInspection · interface](../figures/typescript/api-OstfpAudioVisitInspection.svg)

~~~typescript
OstfpAudioVisitInspection
~~~

**公開メンバー / Members**

- `cropChecks: readonly OstfpAudioCropCheck[]`
- `groups: readonly { readonly groupId: string; readonly compId: string | null; readonly source: "saved" | "visit" }[]`
- `segments: readonly OstfpAudioVisitSegment[]`
- `slices: readonly OstfpAudioVisitSlice[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L249)

## OstfpAudioVisitSegment

![OstfpAudioVisitSegment · interface](../figures/typescript/api-OstfpAudioVisitSegment.svg)

~~~typescript
OstfpAudioVisitSegment
~~~

**公開メンバー / Members**

- `sourceStartTick: number`
- `sourceEndTick: number`
- `visitStartTick: number`
- `visitEndTick: number`
- `entry: "visit-entry" | "continuous" | "hard-cut"`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L201)

## OstfpAudioVisitSlice

![OstfpAudioVisitSlice · interface](../figures/typescript/api-OstfpAudioVisitSlice.svg)

~~~typescript
OstfpAudioVisitSlice
~~~

**公開メンバー / Members**

- `regionId: string`
- `assetId: string`
- `segmentIndex: number`
- `startTick: number`
- `endTick: number`
- `visitStartTick: number`
- `visitEndTick: number`
- `regionStartOffsetTicks: number`
- `regionEndOffsetTicks: number`
- `regionDurationTicks: number`
- `phase: Readonly< OstfpNativePhase | { mode: "fit"; denominator: string; startNumerator: string; endNumerator: string } >`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L218)

## OstfpAutomationValue

![OstfpAutomationValue · interface](../figures/typescript/api-OstfpAutomationValue.svg)

~~~typescript
OstfpAutomationValue
~~~

**公開メンバー / Members**

- `laneId: string`
- `targetKind: string`
- `targetId: string`
- `parameter: string`
- `source: "static" | "point" | "linear" | "held" | "unresolved-baseline" | "outside-region"`
- `value: number | boolean | null`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L270)

## OstfpFixedVisitEvents

![OstfpFixedVisitEvents · interface](../figures/typescript/api-OstfpFixedVisitEvents.svg)

~~~typescript
OstfpFixedVisitEvents
~~~

**公開メンバー / Members**

- `midiEntryPrograms: readonly OstfpMidiEntryProgram[]`
- `midiEntryState: readonly OstfpMidiEntryState[]`
- `midiEntryOrder: readonly OstfpMidiEntryOrder[]`
- `midiEntryWarnings: readonly OstfpMidiEntryWarning[]`
- `gates: readonly { readonly trackId: string; readonly clipId: string; readonly noteId: string; readonly sourceAttackTick: number; readonly sourceReleaseTick: number; readonly onset: boolean; readonly cut: boolean; readonly conditional: boolean }[]`
- `midiEvents: readonly { readonly trackId: string; readonly clipId: string; readonly eventId: string; readonly targetNoteId: string | null; readonly status: "untargeted" | "target-not-active" | "conditional-target" | "target-active" }[]`
- `unsupportedTrackIds: readonly string[]`
- `clipChoiceDependencyDiagnostics: readonly CoreTakeGroupDiagnostic[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L367)

## OstfpInspection

![OstfpInspection · interface](../figures/typescript/api-OstfpInspection.svg)

~~~typescript
OstfpInspection
~~~

**公開メンバー / Members**

- `inspectPreparedSessionRoute(): Readonly<{ planId: string; visitId: string; anchorIndex: number; route: ReturnType<typeof inspectBoundScorePerformancePlanRoute> }> | null`
- `inspectPerformancePlanRoute(planId: string): ReturnType<typeof inspectBoundScorePerformancePlanRoute>`
- `inspectProductionDeviceChain(channelId: string): readonly OstfpProductionDeviceSlot[]`
- `inspectAudioVisitOverrideDiagnostics(maxChecks: number, includeSavedSelection?: boolean): readonly OstfpAudioSelectionDiagnostic[]`
- `inspectVisitPlayback(planId: string, visitId: string, visitTick: number, maxChecks: number): OstfpVisitPlaybackInspection`
- `inspectPlaybackAt(sourceTick: number): OstfpPlaybackAtInspection`
- `inspectProductionAutomation(sourceTick: number): readonly OstfpAutomationValue[]`
- `inspectLiveAudioComp(groupId: string, options?: OstfpLiveAudioOptions): OstfpLiveAudioInspection`
- `validateVisitAudioModel(planId: string, visitId: string, maxChecks: number, maxIntervals: number): { readonly checkedIntervals: number; readonly visitEndTick: number }`
- `inspectAudioVisit(planId: string, visitId: string, maxChecks: number): OstfpAudioVisitInspection`
- `storedRenderers: OstfpStoredRenderersInspection | null`
- `playback: OstfpPlaybackInspection | null`
- `productionRouting: OstfpProductionRoutingInspection | null`
- `portableDeviceDependencies: readonly OstfpPortableDeviceInspection[]`
- `scope: "manifest-member-bindings"`
- `original: ByteSequence`
- `score: CoreInspection<Version>`
- `history?: Awaited<ReturnType<typeof validateNativeOstfpHistory>>`
- `scorePath: string`
- `memberPaths: readonly string[]`
- `opaqueDocumentPaths: readonly string[]`
- `requiredOpaqueDocumentPaths: readonly string[]`
- `dspGraphIds: readonly string[]`
- `resourceUses: readonly OstfpResourceUseInspection[]`
- `unboundResources: readonly UnboundOstfpResource[]`
- `unresolvedExternalAssetIds: readonly string[]`
- `readMember(path: string): ByteSequence`
- `resolveResource(documentPath: string, resourceKind: string, resourceId: string): ByteSequence`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![OstfpInspection.inspectPreparedSessionRoute](../figures/typescript/api-OstfpInspection.inspectPreparedSessionRoute.svg)
![OstfpInspection.inspectPerformancePlanRoute](../figures/typescript/api-OstfpInspection.inspectPerformancePlanRoute.svg)
![OstfpInspection.inspectProductionDeviceChain](../figures/typescript/api-OstfpInspection.inspectProductionDeviceChain.svg)
![OstfpInspection.inspectAudioVisitOverrideDiagnostics](../figures/typescript/api-OstfpInspection.inspectAudioVisitOverrideDiagnostics.svg)
![OstfpInspection.inspectVisitPlayback](../figures/typescript/api-OstfpInspection.inspectVisitPlayback.svg)
![OstfpInspection.inspectPlaybackAt](../figures/typescript/api-OstfpInspection.inspectPlaybackAt.svg)
![OstfpInspection.inspectProductionAutomation](../figures/typescript/api-OstfpInspection.inspectProductionAutomation.svg)
![OstfpInspection.inspectLiveAudioComp](../figures/typescript/api-OstfpInspection.inspectLiveAudioComp.svg)
![OstfpInspection.validateVisitAudioModel](../figures/typescript/api-OstfpInspection.validateVisitAudioModel.svg)
![OstfpInspection.inspectAudioVisit](../figures/typescript/api-OstfpInspection.inspectAudioVisit.svg)
![OstfpInspection.readMember](../figures/typescript/api-OstfpInspection.readMember.svg)
![OstfpInspection.resolveResource](../figures/typescript/api-OstfpInspection.resolveResource.svg)

</details>

**この型を使う操作 / Used by** [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) · [inspectCandidateGenerationInput](generation.md#inspectcandidategenerationinput) · [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) · [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) · [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L390) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#open-a-score-or-project)

## OstfpLimits

![OstfpLimits · interface](../figures/typescript/api-OstfpLimits.svg)

~~~typescript
OstfpLimits
~~~

**公開メンバー / Members**

- `maxArchiveBytes: number`
- `maxMembers: number`
- `maxExpandedBytes: number`

**この型を使う操作 / Used by** [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) · [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) · [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate)

[宣言 / Source](../../../sdk/typescript/src/zip.ts#L18) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## OstfpLiveAudioInspection

![OstfpLiveAudioInspection · interface](../figures/typescript/api-OstfpLiveAudioInspection.svg)

~~~typescript
OstfpLiveAudioInspection
~~~

**公開メンバー / Members**

- `groupId: string`
- `compId: string | null`
- `source: "saved" | "manual" | "cycle" | "random" | "weighted" | "fallback"`
- `fallbackReason: "unknown-manual-comp" | "missing-launch-index" | "missing-unit-draw" | null`
- `regionIds: readonly string[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L262)

## OstfpLiveAudioOptions

![OstfpLiveAudioOptions · interface](../figures/typescript/api-OstfpLiveAudioOptions.svg)

~~~typescript
OstfpLiveAudioOptions
~~~

**公開メンバー / Members**

- `manualCompId?: string | null`
- `launchIndex?: number`
- `unitDraw?: number`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L256)

## OstfpMidiEntryOrder

![OstfpMidiEntryOrder · interface](../figures/typescript/api-OstfpMidiEntryOrder.svg)

~~~typescript
OstfpMidiEntryOrder
~~~

**公開メンバー / Members**

- `event: OstfpMidiEntryWarning`
- `controller: number | null`
- `order: number`
- `value: number`
- `orderStatus: "unique-key" | "tied-key" | "unresolved-route"`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L342)

## OstfpMidiEntryProgram

![OstfpMidiEntryProgram · interface](../figures/typescript/api-OstfpMidiEntryProgram.svg)

~~~typescript
OstfpMidiEntryProgram
~~~

**公開メンバー / Members**

- `program: OstfpMidiEntryOrder`
- `bankMsb: number | null`
- `bankLsb: number | null`
- `status: "explicit" | "missing-bank" | "ambiguous-order"`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L360)

## OstfpMidiEntryState

![OstfpMidiEntryState · interface](../figures/typescript/api-OstfpMidiEntryState.svg)

~~~typescript
OstfpMidiEntryState
~~~

**公開メンバー / Members**

- `busId: string`
- `channel: number`
- `eventType: OstfpMidiEntryWarning["eventType"]`
- `controller: number | null`
- `sourceEntryTick: number`
- `value: number | null`
- `status: "explicit" | "tied-key"`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L350)

## OstfpMidiEntryWarning

![OstfpMidiEntryWarning · interface](../figures/typescript/api-OstfpMidiEntryWarning.svg)

~~~typescript
OstfpMidiEntryWarning
~~~

**公開メンバー / Members**

- `trackId: string`
- `clipId: string`
- `eventId: string`
- `eventType: "controlChange" | "programChange" | "pitchBend"`
- `channel: number | null`
- `sourceEventTick: number`
- `sourceEntryTick: number`
- `busId: string | null`
- `busStatus: "resolved" | "undeclared" | "missing" | "ambiguous"`
- `effectiveChannel: number | null`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L329)

## OstfpNativePhase

![OstfpNativePhase · type](../figures/typescript/api-OstfpNativePhase.svg)

~~~typescript
type OstfpNativePhase = Readonly<{ mode: "native"; sourceStartFrame: number; sourceFrameCount: number; } & ( { status: "missing-sample-rate" | "invalid-tempo-map" | "missing-tempo" | "precision-limit" } | { status: "integrated"; start: { readonly numerator: string; readonly denominator: string }; end: { readonly numerator: string; readonly denominator: string }; exhaustion: "exhausted-at-entry" | "reaches-window-end" | "within-window" } )>
~~~

[宣言 / Source](../../../sdk/typescript/src/package.ts#L209)

## OstfpNativeStateInspection

![OstfpNativeStateInspection · interface](../figures/typescript/api-OstfpNativeStateInspection.svg)

~~~typescript
OstfpNativeStateInspection
~~~

**公開メンバー / Members**

- `deviceId: string`
- `assetId: string`
- `requiredBySavedSelection: boolean`
- `status: OstfpStoredAssetStatus | "missing-plugin"`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L176)

## OstfpPlaybackAtInspection

![OstfpPlaybackAtInspection · interface](../figures/typescript/api-OstfpPlaybackAtInspection.svg)

~~~typescript
OstfpPlaybackAtInspection
~~~

**公開メンバー / Members**

- `routing: OstfpPlaybackRoutingAt`
- `sourceTick: number`
- `regions: readonly OstfpPlaybackAtRegion[]`
- `deviceStates: readonly { readonly deviceId: string; readonly enabled: boolean; readonly bypass: boolean }[]`
- `portableDevices: readonly OstfpPortableDeviceInspection[]`
- `nativeStateRequirements: readonly Pick<OstfpNativeStateInspection, "deviceId" | "assetId" | "status">[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L307)

## OstfpPlaybackAtRegion

![OstfpPlaybackAtRegion · interface](../figures/typescript/api-OstfpPlaybackAtRegion.svg)

~~~typescript
OstfpPlaybackAtRegion
~~~

**公開メンバー / Members**

- `id: string`
- `channelId: string`
- `assetId: string`
- `selection: AudioRegionSelection`
- `regionMuted: boolean`
- `channelMuted: boolean | null`
- `status: OstfpPlaybackRegionInspection["status"]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L279)

## OstfpPlaybackInspection

![OstfpPlaybackInspection · interface](../figures/typescript/api-OstfpPlaybackInspection.svg)

~~~typescript
OstfpPlaybackInspection
~~~

**公開メンバー / Members**

- `selectionDiagnostics: readonly OstfpAudioSelectionDiagnostic[]`
- `regions: readonly OstfpPlaybackRegionInspection[]`
- `selectionIssues: readonly string[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L168)

## OstfpPlaybackRegionInspection

![OstfpPlaybackRegionInspection · interface](../figures/typescript/api-OstfpPlaybackRegionInspection.svg)

~~~typescript
OstfpPlaybackRegionInspection
~~~

**公開メンバー / Members**

- `id: string`
- `channelId: string`
- `sourceAssetId: string`
- `selection: AudioRegionSelection`
- `status: "not-required" | "selection-conflict" | "invalid-channel" | "undeclared" | "wrong-kind" | "source-frame-range" | "bound" | "unbound"`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L146)

## OstfpPlaybackRouteAt

![OstfpPlaybackRouteAt · interface](../figures/typescript/api-OstfpPlaybackRouteAt.svg)

~~~typescript
OstfpPlaybackRouteAt
~~~

**公開メンバー / Members**

- `gate: "passes" | "disabled" | "muted" | "unresolved"`
- `tapPoint: "preFader" | "postFader" | null`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L289)

## OstfpPlaybackRoutingAt

![OstfpPlaybackRoutingAt · interface](../figures/typescript/api-OstfpPlaybackRoutingAt.svg)

~~~typescript
OstfpPlaybackRoutingAt
~~~

**公開メンバー / Members**

- `solo: OstfpSoloInspection | null`
- `edges: readonly OstfpPlaybackRouteAt[]`
- `masterPathChannelIds: readonly string[] | null`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L301)

## OstfpPortableDeviceInspection

![OstfpPortableDeviceInspection · interface](../figures/typescript/api-OstfpPortableDeviceInspection.svg)

~~~typescript
OstfpPortableDeviceInspection
~~~

**公開メンバー / Members**

- `routing: OstfpPortableRoutingInspection | null`
- `deviceId: string`
- `enabled: boolean`
- `bypass: boolean`
- `graphId: string | null`
- `status: "disabled" | "missing-graph" | "role-mismatch" | "missing-production-pin" | "invalid-connections" | "instantaneous-cycle" | "mapped"`
- `outputNodeIds: readonly string[]`
- `resourceUses: readonly OstfpResourceUseInspection[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L119)

## OstfpPortableRoutingInspection

![OstfpPortableRoutingInspection · interface](../figures/typescript/api-OstfpPortableRoutingInspection.svg)

~~~typescript
OstfpPortableRoutingInspection
~~~

**公開メンバー / Members**

- `channelId: string | null`
- `slotStatus: "missing-slot" | "ambiguous-slot" | "slot-width-mismatch" | "mapped"`
- `sidechains: readonly OstfpSidechainInspection[]`
- `missingRequiredSidechainPortIds: readonly string[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L112)

## OstfpPrefixInspection

![OstfpPrefixInspection · interface](../figures/typescript/api-OstfpPrefixInspection.svg)

~~~typescript
OstfpPrefixInspection
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `scope: "local-header-prefix"`

**この型を使う操作 / Used by** [inspectOstfpPrefix](archive.md#inspectostfpprefix)

[宣言 / Source](../../../sdk/typescript/src/ostfp.ts#L3)

## OstfpProductionDeviceSlot

![OstfpProductionDeviceSlot · interface](../figures/typescript/api-OstfpProductionDeviceSlot.svg)

~~~typescript
OstfpProductionDeviceSlot
~~~

**公開メンバー / Members**

- `deviceId: string`
- `role: string`
- `enabled: boolean`
- `bypass: boolean`
- `onUnavailable: "reportAndPreserve" | "preserveAndBypass" | "preserveAndSilence" | null`
- `plugin: Readonly<RecordValue> | null`
- `state: OstfpNativeStateInspection | null`
- `stateBytes: ByteSequence | null`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L422)

## OstfpProductionRoute

![OstfpProductionRoute · interface](../figures/typescript/api-OstfpProductionRoute.svg)

~~~typescript
OstfpProductionRoute
~~~

**公開メンバー / Members**

- `kind: "output" | "send" | "sidechain"`
- `sourceChannelId: string`
- `targetChannelId: string`
- `enabled: boolean`
- `id?: string`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L130)

## OstfpProductionRoutingInspection

![OstfpProductionRoutingInspection · interface](../figures/typescript/api-OstfpProductionRoutingInspection.svg)

~~~typescript
OstfpProductionRoutingInspection
~~~

**公開メンバー / Members**

- `edges: readonly OstfpProductionRoute[]`
- `issues: readonly { readonly path: string; readonly code: string }[]`
- `cycleStatus: "detected" | "indeterminate" | "not-detected"`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L138)

## OstfpRenderAlternativeInspection

![OstfpRenderAlternativeInspection · interface](../figures/typescript/api-OstfpRenderAlternativeInspection.svg)

~~~typescript
OstfpRenderAlternativeInspection
~~~

**公開メンバー / Members**

- `id: string`
- `relationship?: "unassessed" | "approximation"`
- `basis?: "author-declaration" | "authored-fixture"`
- `deviceId: string`
- `graphId: string`
- `assetId: string`
- `assetStatus: OstfpStoredAssetStatus`
- `regionIds: readonly string[]`
- `savedRegionIds: readonly string[]`
- `issues: readonly string[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L183)

## OstfpResourceMetadataIssue

![OstfpResourceMetadataIssue · type](../figures/typescript/api-OstfpResourceMetadataIssue.svg)

~~~typescript
type OstfpResourceMetadataIssue = | "coefficient-byte-length" | "sample-rate" | "audio-channels" | "source-frame-range" | "sample-loop-range"
~~~

[宣言 / Source](../../../sdk/typescript/src/package.ts#L86)

## OstfpResourceUseInspection

![OstfpResourceUseInspection · interface](../figures/typescript/api-OstfpResourceUseInspection.svg)

~~~typescript
OstfpResourceUseInspection
~~~

**公開メンバー / Members**

- `dspGraphId: string | null`
- `metadataIssues: readonly OstfpResourceMetadataIssue[]`
- `documentPath: string`
- `sourcePointer: string`
- `targetDocumentPath: string | null`
- `resourceKind: string`
- `resourceId: string`
- `status: "bound" | "unbound" | "undeclared" | "wrong-kind" | "missing-production" | "missing-production-pin"`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L93)

## OstfpScoreSubtitleEditPreview

![OstfpScoreSubtitleEditPreview · interface](../figures/typescript/api-OstfpScoreSubtitleEditPreview.svg)

Preview for a Score subtitle replacement.

~~~typescript
OstfpScoreSubtitleEditPreview
~~~

**この型を使う操作 / Used by** [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4087)

## OstfpScoreSubtitlePresenceEditPreview

![OstfpScoreSubtitlePresenceEditPreview · interface](../figures/typescript/api-OstfpScoreSubtitlePresenceEditPreview.svg)

Preview for adding or removing the Score subtitle.

~~~typescript
OstfpScoreSubtitlePresenceEditPreview
~~~

**この型を使う操作 / Used by** [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) · [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4089)

## OstfpScoreTitleEditPreview

![OstfpScoreTitleEditPreview · interface](../figures/typescript/api-OstfpScoreTitleEditPreview.svg)

Preview for a Score title replacement.

~~~typescript
OstfpScoreTitleEditPreview
~~~

**この型を使う操作 / Used by** [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4086)

## OstfpScoreTitleImpact

![OstfpScoreTitleImpact · interface](../figures/typescript/api-OstfpScoreTitleImpact.svg)

~~~typescript
OstfpScoreTitleImpact
~~~

**公開メンバー / Members**

- `documentPath: string`
- `pointer: string`
- `targetPath: string`
- `kind: "score-digest" | "companion-digest" | "production-digest"`
- `currentSha256: string`
- `resultingSha256?: string`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4067)

## OstfpSidechainInspection

![OstfpSidechainInspection · interface](../figures/typescript/api-OstfpSidechainInspection.svg)

~~~typescript
OstfpSidechainInspection
~~~

**公開メンバー / Members**

- `id: string`
- `sourceChannelId: string`
- `targetPortId: string`
- `enabled: boolean`
- `status: "unknown-port" | "duplicate-target" | "invalid-target" | "missing-source" | "invalid-source" | "width-mismatch" | "disabled" | "mapped"`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L104)

## OstfpSoloInspection

![OstfpSoloInspection · interface](../figures/typescript/api-OstfpSoloInspection.svg)

~~~typescript
OstfpSoloInspection
~~~

**公開メンバー / Members**

- `active: boolean`
- `selectedSourceChannelIds: readonly string[]`
- `sourceChannelIdsWithMasterPath: readonly string[]`
- `eligibleSidechainIds: readonly string[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L294)

## OstfpStoredRenderersInspection

![OstfpStoredRenderersInspection · interface](../figures/typescript/api-OstfpStoredRenderersInspection.svg)

~~~typescript
OstfpStoredRenderersInspection
~~~

**公開メンバー / Members**

- `nativeStates: readonly OstfpNativeStateInspection[]`
- `alternatives: readonly OstfpRenderAlternativeInspection[]`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L196)

## OstfpVelocityEditReview

![OstfpVelocityEditReview · interface](../figures/typescript/api-OstfpVelocityEditReview.svg)

~~~typescript
OstfpVelocityEditReview
~~~

**公開メンバー / Members**

- `documentPath: string`
- `role: string`
- `reasons: readonly string[]`

**この型を使う操作 / Used by** [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope)

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5254)

## OstfpVelocityEditReviewError

![OstfpVelocityEditReviewError · class](../figures/typescript/api-OstfpVelocityEditReviewError.svg)

~~~typescript
OstfpVelocityEditReviewError
~~~

**公開メンバー / Members**

- `constructor(readonly reviews: readonly OstfpVelocityEditReview[]): OstfpVelocityEditReviewError`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![OstfpVelocityEditReviewError.constructor](../figures/typescript/api-OstfpVelocityEditReviewError.constructor.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5260) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVisitPlaybackInspection

![OstfpVisitPlaybackInspection · interface](../figures/typescript/api-OstfpVisitPlaybackInspection.svg)

~~~typescript
OstfpVisitPlaybackInspection
~~~

**公開メンバー / Members**

- `fixedEvents: OstfpFixedVisitEvents`
- `scoreTracks: readonly OstfpVisitScoreTrackInspection[]`
- `visitTick: number`
- `segmentIndex: number`
- `visit: OstfpAudioVisitInspection`
- `playback: OstfpPlaybackAtInspection`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L381)

## OstfpVisitScoreTrackInspection

![OstfpVisitScoreTrackInspection · interface](../figures/typescript/api-OstfpVisitScoreTrackInspection.svg)

~~~typescript
OstfpVisitScoreTrackInspection
~~~

**公開メンバー / Members**

- `trackId: string`
- `channelId: string | null`
- `enabled: boolean`
- `realization: "fixed" | "open" | "silent" | "unspecified"`
- `realizationSource: "part" | "plan-default"`
- `playingRole: string | null`
- `playingRoleSource: "visit-part" | "direction" | "track" | null`
- `status: "track-disabled" | "fixed-input" | "requires-realization" | "silent" | "unspecified"`
- `soloSelected: boolean | null`
- `masterPath: boolean | null`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L316)

## packageScore

![packageScore · function](../figures/typescript/api-packageScore.svg)

Create a three-member OSTFP from a standalone Score, preserving its original bytes.

~~~typescript
packageScore(source: Uint8Array, limits: OstfpLimits, projectId: string, title: string): Promise<OstfpInspection<"6.0.0" | "5.4.0">>
~~~

**呼び出し方 / Call** `await packageScore(source, limits, projectId, title)`

**戻り値 / Returns** `Promise<OstfpInspection<"6.0.0" | "5.4.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2765) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#open-a-score-or-project) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L22)

## previewOstfpScoreSubtitleAddition

![previewOstfpScoreSubtitleAddition · function](../figures/typescript/api-previewOstfpScoreSubtitleAddition.svg)

Preview the package impact of inserting a missing Score subtitle.

~~~typescript
previewOstfpScoreSubtitleAddition(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**呼び出し方 / Call** `await previewOstfpScoreSubtitleAddition(source, subtitle, limits)`

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5021) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

![previewOstfpScoreSubtitleEdit · function](../figures/typescript/api-previewOstfpScoreSubtitleEdit.svg)

Inventory digest bindings affected by replacement of an existing Score subtitle.

~~~typescript
previewOstfpScoreSubtitleEdit(source: Uint8Array, subtitle: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitleEditPreview>>
~~~

**呼び出し方 / Call** `await previewOstfpScoreSubtitleEdit(source, subtitle, limits)`

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5012) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

![previewOstfpScoreSubtitleRemoval · function](../figures/typescript/api-previewOstfpScoreSubtitleRemoval.svg)

Preview the package impact of deleting an existing Score subtitle.

~~~typescript
previewOstfpScoreSubtitleRemoval(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>
~~~

**呼び出し方 / Call** `await previewOstfpScoreSubtitleRemoval(source, limits)`

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5030) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

![previewOstfpScoreTitleEdit · function](../figures/typescript/api-previewOstfpScoreTitleEdit.svg)

Inventory the verified native digest bindings affected by a Score title edit.

~~~typescript
previewOstfpScoreTitleEdit(source: Uint8Array, title: string, limits: OstfpLimits): Promise<Readonly<OstfpScoreTitleEditPreview>>
~~~

**呼び出し方 / Call** `await previewOstfpScoreTitleEdit(source, title, limits)`

**戻り値 / Returns** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5003) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L789)

## readOstfpDocumentBytes

![readOstfpDocumentBytes · function](../figures/typescript/api-readOstfpDocumentBytes.svg)

Read one uniquely declared Score or companion by its exact stored path and digest.

**用途**　Ostfp Document Bytes — 指定した入力から保存済みの情報を読み取る。

~~~typescript
readOstfpDocumentBytes(source: Uint8Array, limits: OstfpLimits, path: string): Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>
~~~

**呼び出し方 / Call** `await readOstfpDocumentBytes(source, limits, path)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3969) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-declared-ostfp-document)

## removeCandidateProductionHostExtension

![removeCandidateProductionHostExtension · function](../figures/typescript/api-removeCandidateProductionHostExtension.svg)

Remove a uniquely identified host extension from candidate Production.

~~~typescript
removeCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5585) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1577)

## removeOstfpScoreSubtitle

![removeOstfpScoreSubtitle · function](../figures/typescript/api-removeOstfpScoreSubtitle.svg)

Remove an existing Score subtitle and rebind supported OSTFP companions.

~~~typescript
removeOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await removeOstfpScoreSubtitle(source, expected, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5117) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

![replaceCandidatePackageTitleAndReissueEvidence · function](../figures/typescript/api-replaceCandidatePackageTitleAndReissueEvidence.svg)

Edit the candidate Manifest title and explicitly reissue its embedded evidence.

~~~typescript
replaceCandidatePackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3124) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence)

## replaceCandidateProductionHostExtension

![replaceCandidateProductionHostExtension · function](../figures/typescript/api-replaceCandidateProductionHostExtension.svg)

Replace one existing opaque payload in a candidate OSTFP without rebinding Score.

~~~typescript
replaceCandidateProductionHostExtension(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, payload: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5547) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1582)

## replaceCandidateScoreTitle

![replaceCandidateScoreTitle · function](../figures/typescript/api-replaceCandidateScoreTitle.svg)

Edit the Score title in a candidate OSTFP within the scoped metadata rewrite contract.

~~~typescript
replaceCandidateScoreTitle(source: Uint8Array, limits: OstfpLimits, title: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await replaceCandidateScoreTitle(source, limits, title)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3143) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

![replaceDraftPackageTitleAndReissueEvidence · function](../figures/typescript/api-replaceDraftPackageTitleAndReissueEvidence.svg)

Edit the Manifest title and explicitly reissue every embedded evidence binding.

~~~typescript
replaceDraftPackageTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3108) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3569)

## replaceDraftScoreTitleAndReissueEvidence

![replaceDraftScoreTitleAndReissueEvidence · function](../figures/typescript/api-replaceDraftScoreTitleAndReissueEvidence.svg)

Edit the Score title, rebind allowed companions and reissue evidence.

~~~typescript
replaceDraftScoreTitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, title: string, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3115) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3245)

## replaceMinimalOstfpScoreTitle

![replaceMinimalOstfpScoreTitle · function](../figures/typescript/api-replaceMinimalOstfpScoreTitle.svg)

Produce a new minimal OSTFP with a changed Score title and matching Manifest digest.

~~~typescript
replaceMinimalOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceMinimalOstfpScoreTitle(source, expected, title, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5089) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreSubtitle

![replaceOstfpScoreSubtitle · function](../figures/typescript/api-replaceOstfpScoreSubtitle.svg)

Replace an existing Score subtitle and rebind supported OSTFP companions.

~~~typescript
replaceOstfpScoreSubtitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, subtitle: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5103) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

![replaceOstfpScoreTitle · function](../figures/typescript/api-replaceOstfpScoreTitle.svg)

Replace a Score title in OSTFP while retaining all declared local assets and bindings.

~~~typescript
replaceOstfpScoreTitle(source: Uint8Array, expected: Readonly<ArtifactIdentity>, title: string, limits: OstfpLimits): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await replaceOstfpScoreTitle(source, expected, title, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5096) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L802)

## setCandidateScoreSubtitle

![setCandidateScoreSubtitle · function](../figures/typescript/api-setCandidateScoreSubtitle.svg)

Set a candidate Score subtitle, or remove it by supplying null.

~~~typescript
setCandidateScoreSubtitle(source: Uint8Array, limits: OstfpLimits, subtitle: string | null): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await setCandidateScoreSubtitle(source, limits, subtitle)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3149) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

![setDraftScoreSubtitleAndReissueEvidence · function](../figures/typescript/api-setDraftScoreSubtitleAndReissueEvidence.svg)

Set a draft Score subtitle, or remove it by supplying null.

~~~typescript
setDraftScoreSubtitleAndReissueEvidence(source: Uint8Array, limits: OstfpLimits, subtitle: string | null, newIds: Readonly<Partial<Record<PackageEvidenceRole, string>>>, maxDocumentBytes: number, options: DraftScoreMetadataEditOptions = {}): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>
~~~

**呼び出し方 / Call** `await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3155) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3250)

## transferReviewedProductionHostExtension

![transferReviewedProductionHostExtension · function](../figures/typescript/api-transferReviewedProductionHostExtension.svg)

Apply a host-reviewed payload from a fixed OSTFP 1.4 source to a candidate.

~~~typescript
transferReviewedProductionHostExtension(source: Uint8Array, expectedSource: Readonly<ArtifactIdentity>, target: Uint8Array, expectedTarget: Readonly<ArtifactIdentity>, limits: OstfpLimits, namespace: string, version: string, reviewedPayload: Uint8Array): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5563) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1558)

## UnboundOstfpResource

![UnboundOstfpResource · interface](../figures/typescript/api-UnboundOstfpResource.svg)

~~~typescript
UnboundOstfpResource
~~~

**公開メンバー / Members**

- `documentPath: string`
- `resourceKind: string`
- `resourceId: string`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L80)

## validateCandidateAudioModel

![validateCandidateAudioModel · function](../figures/typescript/api-validateCandidateAudioModel.svg)

Report Audio Model findings in a candidate OSTFP package.

**用途**　Candidate Audio Model — 対象範囲を検査し、診断を得る。

~~~typescript
validateCandidateAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**呼び出し方 / Call** `await validateCandidateAudioModel(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3059) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2720)

## validateCandidateAudioTakeGroups

![validateCandidateAudioTakeGroups · function](../figures/typescript/api-validateCandidateAudioTakeGroups.svg)

Report saved Production Audio Take Group selection diagnostics for a candidate OSTFP package.

**用途**　Candidate Audio Take Groups — 対象範囲を検査し、診断を得る。

~~~typescript
validateCandidateAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**呼び出し方 / Call** `await validateCandidateAudioTakeGroups(source, limits, maxChecks)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4053) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L983)

## validateDraftAudioModel

![validateDraftAudioModel · function](../figures/typescript/api-validateDraftAudioModel.svg)

Report Audio Model findings from the native package reader.

**用途**　Draft Audio Model — 対象範囲を検査し、診断を得る。

~~~typescript
validateDraftAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**呼び出し方 / Call** `await validateDraftAudioModel(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3054) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2493)

## validateOstfp

![validateOstfp · function](../figures/typescript/api-validateOstfp.svg)

Run bounded baseline package checks, retaining captured bytes when a stage fails.

**用途**　Ostfp — 対象範囲を検査し、診断を得る。

~~~typescript
validateOstfp(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>
~~~

**呼び出し方 / Call** `await validateOstfp(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2904) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpの段階別validator) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L886)

## validateOstfpAudioModel

![validateOstfpAudioModel · function](../figures/typescript/api-validateOstfpAudioModel.svg)

Inspect the supported Audio Model semantics of a baseline OSTFP project.

**用途**　Ostfp Audio Model — 対象範囲を検査し、診断を得る。

~~~typescript
validateOstfpAudioModel(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpAudioModel(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3064) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3275)

## validateOstfpAudioTakeGroups

![validateOstfpAudioTakeGroups · function](../figures/typescript/api-validateOstfpAudioTakeGroups.svg)

Report saved Production Audio Take Group selection diagnostics for an OSTFP package.

**用途**　Ostfp Audio Take Groups — 対象範囲を検査し、診断を得る。

~~~typescript
validateOstfpAudioTakeGroups(source: Uint8Array, limits: OstfpLimits, maxChecks = 100000): Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpAudioTakeGroups(source, limits, maxChecks)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4048) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L891)

## validateOstfpCoreResourceStructure

![validateOstfpCoreResourceStructure · function](../figures/typescript/api-validateOstfpCoreResourceStructure.svg)

Report resource structure findings at the actual Manifest Score member path.

**用途**　Ostfp Core Resource Structure — 対象範囲を検査し、診断を得る。

~~~typescript
validateOstfpCoreResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OstfpInspection<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpCoreResourceStructure(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OstfpInspection<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2869) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpのscore資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L846)

## validateOstfpManifestAssetStructure

![validateOstfpManifestAssetStructure · function](../figures/typescript/api-validateOstfpManifestAssetStructure.svg)

Report Manifest asset and binding structure without resolving the declarations.

**用途**　Ostfp Manifest Asset Structure — 対象範囲を検査し、診断を得る。

~~~typescript
validateOstfpManifestAssetStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpManifestAssetStructure(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2839) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L850)

## validateOstfpManifestStructure

![validateOstfpManifestStructure · function](../figures/typescript/api-validateOstfpManifestStructure.svg)

Report bounded Manifest 1.4.0 structure before member or resource resolution.

**用途**　Ostfp Manifest Structure — 対象範囲を検査し、診断を得る。

~~~typescript
validateOstfpManifestStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpManifestStructure(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2846) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-manifest-140の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L851)

## validateOstfpResourceStructure

![validateOstfpResourceStructure · function](../figures/typescript/api-validateOstfpResourceStructure.svg)

Report baseline Score and supported companion resource structure findings.

**用途**　Ostfp Resource Structure — 対象範囲を検査し、診断を得る。

~~~typescript
validateOstfpResourceStructure(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OstfpInspection<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>
~~~

**呼び出し方 / Call** `await validateOstfpResourceStructure(source, limits)`

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OstfpInspection<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2877) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1063)

## writeCandidateAudioCompSelection

![writeCandidateAudioCompSelection · function](../figures/typescript/api-writeCandidateAudioCompSelection.svg)

Change the saved selection among existing Audio Comps in a candidate OSTFP.

**用途**　Candidate Audio Comp Selection — 指定範囲の編集結果を書き出す。

~~~typescript
writeCandidateAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null, retirement?: { readonly renderIds: readonly string[]; readonly historyId: string }): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5325) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1014)

## writeOstfpAudioCompSelection

![writeOstfpAudioCompSelection · function](../figures/typescript/api-writeOstfpAudioCompSelection.svg)

Change the saved selection while retaining OSTFP 1.4.0 and Core 5.4.0.

**用途**　Ostfp Audio Comp Selection — 指定範囲の編集結果を書き出す。

~~~typescript
writeOstfpAudioCompSelection(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, groupId: string, compId: string | null): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5336) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L898)

## writeOstfpCompOutputVelocities

![writeOstfpCompOutputVelocities · function](../figures/typescript/api-writeOstfpCompOutputVelocities.svg)

Prepare an OSTFP velocity edit restricted to the named Comp's output Notes.

**用途**　Ostfp Comp Output Velocities — 指定範囲の編集結果を書き出す。

~~~typescript
writeOstfpCompOutputVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5154) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L444)

## writeOstfpNoteSplits

![writeOstfpNoteSplits · function](../figures/typescript/api-writeOstfpNoteSplits.svg)

Prepare a Note split in an OSTFP 1.4 package with optional routing-only Production.

**用途**　Ostfp Note Splits — 指定範囲の編集結果を書き出す。

~~~typescript
writeOstfpNoteSplits(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5182) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L583)

## writeOstfpNoteVelocities

![writeOstfpNoteVelocities · function](../figures/typescript/api-writeOstfpNoteVelocities.svg)

Write direct Score Note velocity changes with optional routing-only Production.

**用途**　Ostfp Note Velocities — 指定範囲の編集結果を書き出す。

~~~typescript
writeOstfpNoteVelocities(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5127) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L636)

## writeOstfpScaleAdditions

![writeOstfpScaleAdditions · function](../figures/typescript/api-writeOstfpScaleAdditions.svg)

Add Scales to an OSTFP 1.4 Score with optional routing-only Production.

**用途**　Ostfp Scale Additions — 指定範囲の編集結果を書き出す。

~~~typescript
writeOstfpScaleAdditions(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, startTick: number, endTick: number, proposal: Uint8Array, options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5169) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L626)

## writeOstfpVelocityBatch

![writeOstfpVelocityBatch · function](../figures/typescript/api-writeOstfpVelocityBatch.svg)

Prepare one baseline or candidate OSTFP output for multiple direct Clip edits.

**用途**　Ostfp Velocity Batch — 指定範囲の編集結果を書き出す。

~~~typescript
writeOstfpVelocityBatch(source: Uint8Array, expected: Readonly<ArtifactIdentity>, limits: OstfpLimits, edits: readonly DraftClipVelocityEdit[], options: { readonly candidate?: boolean } = {}): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await writeOstfpVelocityBatch(source, expected, limits, edits, options)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5141) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L512)
