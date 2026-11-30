# JavaScript · Open packages and resolve resources

プロジェクトを開き、宣言・素材・参照をたどる。

[言語別索引 / Index](README.md)

## addCandidateProductionHostExtension

![addCandidateProductionHostExtension · function](../figures/typescript/api-addCandidateProductionHostExtension.svg)

Append a new host extension to an existing candidate Production member.

~~~js
await addCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5555) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1570)

## addOstfpScoreSubtitle

![addOstfpScoreSubtitle · function](../figures/typescript/api-addOstfpScoreSubtitle.svg)

Add a missing Score subtitle and rebind supported OSTFP companions.

~~~js
await addOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5110) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## appendCandidateHistorySnapshotAndReissueEvidence

![appendCandidateHistorySnapshotAndReissueEvidence · function](../figures/typescript/api-appendCandidateHistorySnapshotAndReissueEvidence.svg)

Append a candidate checkpoint and explicitly reissue the affected evidence.

~~~js
await appendCandidateHistorySnapshotAndReissueEvidence(source, limits, historyId, path, newIds, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ historyId: string; original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3133) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot)

## attachDraftPackageEvidence

![attachDraftPackageEvidence · function](../figures/typescript/api-attachDraftPackageEvidence.svg)

Author and attach an active draft evidence document without binding its own ZIP identity.

~~~js
await attachDraftPackageEvidence(source, limits, role, id, path, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3088) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3243)

## AudioModelPlaybackError

![AudioModelPlaybackError · class](../figures/typescript/api-AudioModelPlaybackError.svg)

~~~js
AudioModelPlaybackError
~~~

**公開メンバー / Members**

- `new AudioModelPlaybackError(reason, renderId, editPlanId, sourceTick, interval)`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![AudioModelPlaybackError.constructor](../figures/typescript/api-AudioModelPlaybackError.constructor.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4872) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## extractOstfpInterchangeOriginal

![extractOstfpInterchangeOriginal · function](../figures/typescript/api-extractOstfpInterchangeOriginal.svg)

Extract one explicitly retained Interchange original without transforming its bytes.

~~~js
await extractOstfpInterchangeOriginal(source, limits, sourceId)
~~~

**戻り値 / Returns** `Promise<Readonly<{ sourceId: string; resourceId: string; mediaType: string; output: ByteSequence; identity: Readonly<ArtifactIdentity>; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2820) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L937)

## inspectCandidateAudioCompSelection

![inspectCandidateAudioCompSelection · function](../figures/typescript/api-inspectCandidateAudioCompSelection.svg)

Inspect saved Render references before changing the default Audio Comp selection.

**用途**　Candidate Audio Comp Selection — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectCandidateAudioCompSelection(source, limits, groupId, compId)
~~~

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5455) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1077)

## inspectEditionOstfp

![inspectEditionOstfp · function](../figures/typescript/api-inspectEditionOstfp.svg)

Open an edition package for read-only inspection, including all supported companion forms.

**用途**　Edition Ostfp — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectEditionOstfp(source, limits)
~~~

**戻り値 / Returns** `Promise<OstfpInspection<"6.0.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3016) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectNativeOstfpCandidate

![inspectNativeOstfpCandidate · function](../figures/typescript/api-inspectNativeOstfpCandidate.svg)

Open the M5 candidate package within the scoped companion contract.

**用途**　Native Ostfp Candidate — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectNativeOstfpCandidate(source, limits)
~~~

**戻り値 / Returns** `Promise<OstfpInspection<"6.0.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3010) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/check_candidate_score_roundtrip.mjs#L69)

## inspectNativeOstfpDraft

![inspectNativeOstfpDraft · function](../figures/typescript/api-inspectNativeOstfpDraft.svg)

Open a draft-1 package and retain the exact outer and history member bytes.

**用途**　Native Ostfp Draft — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectNativeOstfpDraft(source, limits)
~~~

**戻り値 / Returns** `Promise<OstfpInspection<"6.0.0-draft.1">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3004) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L679)

## inspectOstfp

![inspectOstfp · function](../figures/typescript/api-inspectOstfp.svg)

Inspect a bounded Manifest 1.4.0 / Score 5.4.0 package without writing to disk.

**用途**　Ostfp — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectOstfp(source, limits)
~~~

**戻り値 / Returns** `Promise<OstfpInspection>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2758) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-retained-dsp-alternative) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.mjs#L10)

## inspectOstfpAudioCompSelection

![inspectOstfpAudioCompSelection · function](../figures/typescript/api-inspectOstfpAudioCompSelection.svg)

Inspect a fixed OSTFP 1.4.0 Audio Comp selection before saving it.

**用途**　Ostfp Audio Comp Selection — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectOstfpAudioCompSelection(source, limits, groupId, compId)
~~~

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; documentPath: string; existingCompId: string | null; requiresReview: boolean; renderReferences: readonly { ...; }[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5462) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L941)

## inspectOstfpHostInventory

![inspectOstfpHostInventory · function](../figures/typescript/api-inspectOstfpHostInventory.svg)

Return the saved version combination and local binding targets of an inspected OSTFP.

**用途**　Ostfp Host Inventory — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectOstfpHostInventory(project)
~~~

**戻り値 / Returns** `Promise<{ history?: Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>; ... 9 more ...; requiredOpaqueDocumentPaths: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2347)

## inspectOstfpMigrationSource

![inspectOstfpMigrationSource · function](../figures/typescript/api-inspectOstfpMigrationSource.svg)

Inspect migration input without changing any original package bytes or version.

**用途**　Ostfp Migration Source — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectOstfpMigrationSource(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; archiveIdentity: Readonly<ArtifactIdentity>; packageVersion: string; scoreVersion: string; memberPaths: readonly string[]; ... 6 more ...; blockers: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3993) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L481)

## inspectOstfpPrefix

![inspectOstfpPrefix · function](../figures/typescript/api-inspectOstfpPrefix.svg)

Recognize the first two local records. Retain the input without extracting any members.

**用途**　Ostfp Prefix — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectOstfpPrefix(source, maxByteLength)
~~~

**戻り値 / Returns** `OstfpPrefixInspection`

[宣言 / Source](../../../sdk/typescript/src/ostfp.ts#L11) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## inspectOstfpProductionHostExtension

![inspectOstfpProductionHostExtension · function](../figures/typescript/api-inspectOstfpProductionHostExtension.svg)

Read one opaque Production host extension without changing the package or its source bytes.

**用途**　Ostfp Production Host Extension — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectOstfpProductionHostExtension(source, limits, namespace, version, options)
~~~

**戻り値 / Returns** `Promise<Readonly<{ documentPath: string; production: ByteSequence; original: ByteSequence; data: unknown; inspectionScope: "legacy-production" | "package"; }> | null>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5282) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1520)

## inspectOstfpVelocityEditScope

![inspectOstfpVelocityEditScope · function](../figures/typescript/api-inspectOstfpVelocityEditScope.svg)

Inspect package and companion review requirements before proposing a velocity edit.

**用途**　Ostfp Velocity Edit Scope — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectOstfpVelocityEditScope(source, limits, options)
~~~

**戻り値 / Returns** `Promise<Readonly<{ archiveIdentity: Readonly<ArtifactIdentity>; packageReviewRequired: boolean; reviews: readonly OstfpVelocityEditReview[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5268) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1333)

## inspectSuppliedOstfpExternalAsset

![inspectSuppliedOstfpExternalAsset · function](../figures/typescript/api-inspectSuppliedOstfpExternalAsset.svg)

Check bytes supplied by a host after authorization, without fetching the URI.

**用途**　Supplied Ostfp External Asset — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectSuppliedOstfpExternalAsset(project, assetId, source, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<{ assetId: string; archiveIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; declaredSha256: string | null; bytes: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../examples/sdk/check_host_external_asset.mjs#L24)

## openProject

![openProject · function](../figures/typescript/api-openProject.svg)

Open a standalone Score or an OSTFP by its bytes and declared edition.

**用途**　Project — 入力を開いて読み取り用の結果を得る。

~~~js
await openProject(source, limits)
~~~

**戻り値 / Returns** `Promise<CoreInspection<"6.0.0"> | CoreInspection<"5.4.0"> | OstfpInspection<"6.0.0" | "5.4.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2786) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#edition-companion-resources) · [実際の呼び出し / Example](../../../examples/sdk/workshop/read-chart.mjs#L7)

## OstfpVelocityEditReviewError

![OstfpVelocityEditReviewError · class](../figures/typescript/api-OstfpVelocityEditReviewError.svg)

~~~js
OstfpVelocityEditReviewError
~~~

**公開メンバー / Members**

- `new OstfpVelocityEditReviewError(reviews)`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![OstfpVelocityEditReviewError.constructor](../figures/typescript/api-OstfpVelocityEditReviewError.constructor.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5260) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## packageScore

![packageScore · function](../figures/typescript/api-packageScore.svg)

Create a three-member OSTFP from a standalone Score, preserving its original bytes.

~~~js
await packageScore(source, limits, projectId, title)
~~~

**戻り値 / Returns** `Promise<OstfpInspection<"6.0.0" | "5.4.0">>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2765) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#open-a-score-or-project) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L22)

## previewOstfpScoreSubtitleAddition

![previewOstfpScoreSubtitleAddition · function](../figures/typescript/api-previewOstfpScoreSubtitleAddition.svg)

Preview the package impact of inserting a missing Score subtitle.

~~~js
await previewOstfpScoreSubtitleAddition(source, subtitle, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5021) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleEdit

![previewOstfpScoreSubtitleEdit · function](../figures/typescript/api-previewOstfpScoreSubtitleEdit.svg)

Inventory digest bindings affected by replacement of an existing Score subtitle.

~~~js
await previewOstfpScoreSubtitleEdit(source, subtitle, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5012) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreSubtitleRemoval

![previewOstfpScoreSubtitleRemoval · function](../figures/typescript/api-previewOstfpScoreSubtitleRemoval.svg)

Preview the package impact of deleting an existing Score subtitle.

~~~js
await previewOstfpScoreSubtitleRemoval(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<OstfpScoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5030) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewOstfpScoreTitleEdit

![previewOstfpScoreTitleEdit · function](../figures/typescript/api-previewOstfpScoreTitleEdit.svg)

Inventory the verified native digest bindings affected by a Score title edit.

~~~js
await previewOstfpScoreTitleEdit(source, title, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<OstfpScoreTitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5003) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L789)

## readOstfpDocumentBytes

![readOstfpDocumentBytes · function](../figures/typescript/api-readOstfpDocumentBytes.svg)

Read one uniquely declared Score or companion by its exact stored path and digest.

**用途**　Ostfp Document Bytes — 指定した入力から保存済みの情報を読み取る。

~~~js
await readOstfpDocumentBytes(source, limits, path)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "declared-document-bytes"; original: ByteSequence; packageVersion: "1.4.0" | "2.0.0" | "2.0.0-draft.1"; scoreVersion: "6.0.0" | "5.4.0" | "6.0.0-draft.1"; declaration: Readonly<...>; member: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3969) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-declared-ostfp-document)

## removeCandidateProductionHostExtension

![removeCandidateProductionHostExtension · function](../figures/typescript/api-removeCandidateProductionHostExtension.svg)

Remove a uniquely identified host extension from candidate Production.

~~~js
await removeCandidateProductionHostExtension(source, expected, limits, namespace, version)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5585) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1577)

## removeOstfpScoreSubtitle

![removeOstfpScoreSubtitle · function](../figures/typescript/api-removeOstfpScoreSubtitle.svg)

Remove an existing Score subtitle and rebind supported OSTFP companions.

~~~js
await removeOstfpScoreSubtitle(source, expected, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5117) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidatePackageTitleAndReissueEvidence

![replaceCandidatePackageTitleAndReissueEvidence · function](../figures/typescript/api-replaceCandidatePackageTitleAndReissueEvidence.svg)

Edit the candidate Manifest title and explicitly reissue its embedded evidence.

~~~js
await replaceCandidatePackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3124) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence)

## replaceCandidateProductionHostExtension

![replaceCandidateProductionHostExtension · function](../figures/typescript/api-replaceCandidateProductionHostExtension.svg)

Replace one existing opaque payload in a candidate OSTFP without rebinding Score.

~~~js
await replaceCandidateProductionHostExtension(source, expected, limits, namespace, version, payload)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5547) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1582)

## replaceCandidateScoreTitle

![replaceCandidateScoreTitle · function](../figures/typescript/api-replaceCandidateScoreTitle.svg)

Edit the Score title in a candidate OSTFP within the scoped metadata rewrite contract.

~~~js
await replaceCandidateScoreTitle(source, limits, title)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3143) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/candidate_migration_roundtrip.mjs#L20)

## replaceDraftPackageTitleAndReissueEvidence

![replaceDraftPackageTitleAndReissueEvidence · function](../figures/typescript/api-replaceDraftPackageTitleAndReissueEvidence.svg)

Edit the Manifest title and explicitly reissue every embedded evidence binding.

~~~js
await replaceDraftPackageTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3108) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3569)

## replaceDraftScoreTitleAndReissueEvidence

![replaceDraftScoreTitleAndReissueEvidence · function](../figures/typescript/api-replaceDraftScoreTitleAndReissueEvidence.svg)

Edit the Score title, rebind allowed companions and reissue evidence.

~~~js
await replaceDraftScoreTitleAndReissueEvidence(source, limits, title, newIds, maxDocumentBytes, options)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3115) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3245)

## replaceMinimalOstfpScoreTitle

![replaceMinimalOstfpScoreTitle · function](../figures/typescript/api-replaceMinimalOstfpScoreTitle.svg)

Produce a new minimal OSTFP with a changed Score title and matching Manifest digest.

~~~js
await replaceMinimalOstfpScoreTitle(source, expected, title, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5089) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreSubtitle

![replaceOstfpScoreSubtitle · function](../figures/typescript/api-replaceOstfpScoreSubtitle.svg)

Replace an existing Score subtitle and rebind supported OSTFP companions.

~~~js
await replaceOstfpScoreSubtitle(source, expected, subtitle, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5103) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceOstfpScoreTitle

![replaceOstfpScoreTitle · function](../figures/typescript/api-replaceOstfpScoreTitle.svg)

Replace a Score title in OSTFP while retaining all declared local assets and bindings.

~~~js
await replaceOstfpScoreTitle(source, expected, title, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5096) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L802)

## setCandidateScoreSubtitle

![setCandidateScoreSubtitle · function](../figures/typescript/api-setCandidateScoreSubtitle.svg)

Set a candidate Score subtitle, or remove it by supplying null.

~~~js
await setCandidateScoreSubtitle(source, limits, subtitle)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3149) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../examples/sdk/edit_candidate_subtitle_with_local_asset.mjs#L24)

## setDraftScoreSubtitleAndReissueEvidence

![setDraftScoreSubtitleAndReissueEvidence · function](../figures/typescript/api-setDraftScoreSubtitleAndReissueEvidence.svg)

Set a draft Score subtitle, or remove it by supplying null.

~~~js
await setDraftScoreSubtitleAndReissueEvidence(source, limits, subtitle, newIds, maxDocumentBytes, options)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; reissued: readonly Readonly<{ role: PackageEvidenceRole; path: string; oldId: string; id: string; identity: Readonly<...>; original: ByteSequence; }>[]; rebound: readonly string[]; renderHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3155) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3250)

## transferReviewedProductionHostExtension

![transferReviewedProductionHostExtension · function](../figures/typescript/api-transferReviewedProductionHostExtension.svg)

Apply a host-reviewed payload from a fixed OSTFP 1.4 source to a candidate.

~~~js
await transferReviewedProductionHostExtension(source, expectedSource, target, expectedTarget, limits, namespace, version, reviewedPayload)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5563) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1558)

## validateCandidateAudioModel

![validateCandidateAudioModel · function](../figures/typescript/api-validateCandidateAudioModel.svg)

Report Audio Model findings in a candidate OSTFP package.

**用途**　Candidate Audio Model — 対象範囲を検査し、診断を得る。

~~~js
await validateCandidateAudioModel(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "candidate-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3059) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2720)

## validateCandidateAudioTakeGroups

![validateCandidateAudioTakeGroups · function](../figures/typescript/api-validateCandidateAudioTakeGroups.svg)

Report saved Production Audio Take Group selection diagnostics for a candidate OSTFP package.

**用途**　Candidate Audio Take Groups — 対象範囲を検査し、診断を得る。

~~~js
await validateCandidateAudioTakeGroups(source, limits, maxChecks)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4053) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L983)

## validateDraftAudioModel

![validateDraftAudioModel · function](../figures/typescript/api-validateDraftAudioModel.svg)

Report Audio Model findings from the native package reader.

**用途**　Draft Audio Model — 対象範囲を検査し、診断を得る。

~~~js
await validateDraftAudioModel(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "draft-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3054) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2493)

## validateOstfp

![validateOstfp · function](../figures/typescript/api-validateOstfp.svg)

Run bounded baseline package checks, retaining captured bytes when a stage fails.

**用途**　Ostfp — 対象範囲を検査し、診断を得る。

~~~js
await validateOstfp(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ stage: "manifest"; original: ByteSequence; manifest: ByteSequence | null; project: null; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; error: null; }> | ... 5 more ... | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2904) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpの段階別validator) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L886)

## validateOstfpAudioModel

![validateOstfpAudioModel · function](../figures/typescript/api-validateOstfpAudioModel.svg)

Inspect the supported Audio Model semantics of a baseline OSTFP project.

**用途**　Ostfp Audio Model — 対象範囲を検査し、診断を得る。

~~~js
await validateOstfpAudioModel(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-5.4-audio-model"; diagnostics: readonly DraftAudioModelDiagnostic[]; deferredRenders: readonly DraftAudioModelDeferredRender[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L3064) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3275)

## validateOstfpAudioTakeGroups

![validateOstfpAudioTakeGroups · function](../figures/typescript/api-validateOstfpAudioTakeGroups.svg)

Report saved Production Audio Take Group selection diagnostics for an OSTFP package.

**用途**　Ostfp Audio Take Groups — 対象範囲を検査し、診断を得る。

~~~js
await validateOstfpAudioTakeGroups(source, limits, maxChecks)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-audio-take-group-selection"; productionPresent: boolean; diagnostics: readonly OstfpAudioSelectionDiagnostic[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L4048) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L891)

## validateOstfpCoreResourceStructure

![validateOstfpCoreResourceStructure · function](../figures/typescript/api-validateOstfpCoreResourceStructure.svg)

Report resource structure findings at the actual Manifest Score member path.

**用途**　Ostfp Core Resource Structure — 対象範囲を検査し、診断を得る。

~~~js
await validateOstfpCoreResourceStructure(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-core-resource-structure"; project: OstfpInspection<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2869) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpのscore資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L846)

## validateOstfpManifestAssetStructure

![validateOstfpManifestAssetStructure · function](../figures/typescript/api-validateOstfpManifestAssetStructure.svg)

Report Manifest asset and binding structure without resolving the declarations.

**用途**　Ostfp Manifest Asset Structure — 対象範囲を検査し、診断を得る。

~~~js
await validateOstfpManifestAssetStructure(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-manifest-asset-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2839) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L850)

## validateOstfpManifestStructure

![validateOstfpManifestStructure · function](../figures/typescript/api-validateOstfpManifestStructure.svg)

Report bounded Manifest 1.4.0 structure before member or resource resolution.

**用途**　Ostfp Manifest Structure — 対象範囲を検査し、診断を得る。

~~~js
await validateOstfpManifestStructure(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-manifest-structure"; original: ByteSequence; manifest: ByteSequence; diagnostics: readonly Readonly<{ pointer: string; keyword: string; memberPath: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2846) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-manifest-140の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L851)

## validateOstfpResourceStructure

![validateOstfpResourceStructure · function](../figures/typescript/api-validateOstfpResourceStructure.svg)

Report baseline Score and supported companion resource structure findings.

**用途**　Ostfp Resource Structure — 対象範囲を検査し、診断を得る。

~~~js
await validateOstfpResourceStructure(source, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ scope: "ostfp-resource-structure"; project: OstfpInspection<"5.4.0">; diagnostics: readonly Readonly<{ memberPath: string; pointer: string; keyword: string; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L2877) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L1063)

## writeCandidateAudioCompSelection

![writeCandidateAudioCompSelection · function](../figures/typescript/api-writeCandidateAudioCompSelection.svg)

Change the saved selection among existing Audio Comps in a candidate OSTFP.

**用途**　Candidate Audio Comp Selection — 指定範囲の編集結果を書き出す。

~~~js
await writeCandidateAudioCompSelection(source, expected, limits, groupId, compId, retirement)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5325) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L1014)

## writeOstfpAudioCompSelection

![writeOstfpAudioCompSelection · function](../figures/typescript/api-writeOstfpAudioCompSelection.svg)

Change the saved selection while retaining OSTFP 1.4.0 and Core 5.4.0.

**用途**　Ostfp Audio Comp Selection — 指定範囲の編集結果を書き出す。

~~~js
await writeOstfpAudioCompSelection(source, expected, limits, groupId, compId)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5336) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L898)

## writeOstfpCompOutputVelocities

![writeOstfpCompOutputVelocities · function](../figures/typescript/api-writeOstfpCompOutputVelocities.svg)

Prepare an OSTFP velocity edit restricted to the named Comp's output Notes.

**用途**　Ostfp Comp Output Velocities — 指定範囲の編集結果を書き出す。

~~~js
await writeOstfpCompOutputVelocities(source, expected, limits, maxChecks, groupId, compId, selectedNoteIds, changes, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5154) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L444)

## writeOstfpNoteSplits

![writeOstfpNoteSplits · function](../figures/typescript/api-writeOstfpNoteSplits.svg)

Prepare a Note split in an OSTFP 1.4 package with optional routing-only Production.

**用途**　Ostfp Note Splits — 指定範囲の編集結果を書き出す。

~~~js
await writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5182) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L583)

## writeOstfpNoteVelocities

![writeOstfpNoteVelocities · function](../figures/typescript/api-writeOstfpNoteVelocities.svg)

Write direct Score Note velocity changes with optional routing-only Production.

**用途**　Ostfp Note Velocities — 指定範囲の編集結果を書き出す。

~~~js
await writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5127) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L636)

## writeOstfpScaleAdditions

![writeOstfpScaleAdditions · function](../figures/typescript/api-writeOstfpScaleAdditions.svg)

Add Scales to an OSTFP 1.4 Score with optional routing-only Production.

**用途**　Ostfp Scale Additions — 指定範囲の編集結果を書き出す。

~~~js
await writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5169) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L626)

## writeOstfpVelocityBatch

![writeOstfpVelocityBatch · function](../figures/typescript/api-writeOstfpVelocityBatch.svg)

Prepare one baseline or candidate OSTFP output for multiple direct Clip edits.

**用途**　Ostfp Velocity Batch — 指定範囲の編集結果を書き出す。

~~~js
await writeOstfpVelocityBatch(source, expected, limits, edits, options)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/package.ts#L5141) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L512)
