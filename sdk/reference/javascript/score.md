# JavaScript · Read scores, notes, timing and history

譜面・ノート・時間軸・編集履歴を調べる。

[言語別索引 / Index](README.md)

## addCoreSubtitle

![addCoreSubtitle · function](../figures/typescript/api-addCoreSubtitle.svg)

Insert an original-language subtitle when the field is absent.

~~~js
await addCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L269) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## evaluateDraftCoreTimeMap

![evaluateDraftCoreTimeMap · function](../figures/typescript/api-evaluateDraftCoreTimeMap.svg)

Evaluate a verified standalone draft Score's non-audio map.

~~~js
evaluateDraftCoreTimeMap(source, maxByteLength, mapId, input)
~~~

**戻り値 / Returns** `Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>`

[宣言 / Source](../../../sdk/typescript/src/native-time-map.ts#L52) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3900)

## evaluateDraftOstfpTimeMap

![evaluateDraftOstfpTimeMap · function](../figures/typescript/api-evaluateDraftOstfpTimeMap.svg)

Evaluate a map with the package's verified Production ownership context.

~~~js
await evaluateDraftOstfpTimeMap(source, limits, mapId, input)
~~~

**戻り値 / Returns** `Promise<Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-time-map.ts#L57) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3940)

## inspectCore

![inspectCore · function](../figures/typescript/api-inspectCore.svg)

Inspect Core metadata and retain exact bytes. Throws on failure of the bounded checks.

**用途**　Core — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectCore(source, maxByteLength)
~~~

**戻り値 / Returns** `CoreInspection`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L25) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../examples/sdk/preserve_core.mjs#L10)

## inspectCoreMigrationSource

![inspectCoreMigrationSource · function](../figures/typescript/api-inspectCoreMigrationSource.svg)

Preserve standalone Core bytes and inspect version, resources and supported references.

**用途**　Core Migration Source — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectCoreMigrationSource(source, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; identity: Readonly<ArtifactIdentity>; format: "OSTF"; version: string; inventoryStatus: "declared-only" | "core-metadata"; ... 4 more ...; blockers: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L581) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L474)

## inspectNativeCoreCandidate

![inspectNativeCoreCandidate · function](../figures/typescript/api-inspectNativeCoreCandidate.svg)

Inspect candidate Core metadata and Song references, retaining exact input bytes.

**用途**　Native Core Candidate — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectNativeCoreCandidate(source, maxByteLength)
~~~

**戻り値 / Returns** `CoreInspection<"6.0.0">`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L162) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../examples/sdk/check_candidate_score_roundtrip.mjs#L57)

## inspectNativeCoreDraft

![inspectNativeCoreDraft · function](../figures/typescript/api-inspectNativeCoreDraft.svg)

Inspect draft Core metadata and Song references, retaining the exact input bytes.

**用途**　Native Core Draft — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectNativeCoreDraft(source, maxByteLength)
~~~

**戻り値 / Returns** `CoreInspection<"6.0.0-draft.1">`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L158) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3857)

## previewCoreSubtitleAddition

![previewCoreSubtitleAddition · function](../figures/typescript/api-previewCoreSubtitleAddition.svg)

Preview insertion of a missing subtitle.

~~~js
await previewCoreSubtitleAddition(source, subtitle, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L228) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleEdit

![previewCoreSubtitleEdit · function](../figures/typescript/api-previewCoreSubtitleEdit.svg)

Preview replacement of an existing standalone Core subtitle.

~~~js
await previewCoreSubtitleEdit(source, subtitle, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<CoreSubtitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L221) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleRemoval

![previewCoreSubtitleRemoval · function](../figures/typescript/api-previewCoreSubtitleRemoval.svg)

Preview deletion of an existing subtitle.

~~~js
await previewCoreSubtitleRemoval(source, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L236) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreTitleEdit

![previewCoreTitleEdit · function](../figures/typescript/api-previewCoreTitleEdit.svg)

Preview the exact standalone Core bytes that a title edit would produce.

~~~js
await previewCoreTitleEdit(source, title, maxByteLength)
~~~

**戻り値 / Returns** `Promise<Readonly<CoreTitleEditPreview>>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L157) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## readCoreNoteWindow

![readCoreNoteWindow · function](../figures/typescript/api-readCoreNoteWindow.svg)

Read eligible saved Score notes on the source clock, in track/clip/note order.

**用途**　Core Note Window — 指定した入力から保存済みの情報を読み取る。

~~~js
readCoreNoteWindow(source, startTick, endTick, maxInputBytes, maxChecks, trackId, clipId)
~~~

**戻り値 / Returns** `CoreWindowNote[]`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1584) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-core-note-window) · [実際の呼び出し / Example](../../../examples/sdk/core-note-window/read.mjs#L4)

## removeCoreSubtitle

![removeCoreSubtitle · function](../figures/typescript/api-removeCoreSubtitle.svg)

Delete an existing original-language subtitle.

~~~js
await removeCoreSubtitle(source, expected, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L276) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidateCoreTitle

![replaceCandidateCoreTitle · function](../figures/typescript/api-replaceCandidateCoreTitle.svg)

Produce a candidate Core revision with only the /song/title token changed.

~~~js
await replaceCandidateCoreTitle(source, expected, title, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L193) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## replaceCoreSubtitle

![replaceCoreSubtitle · function](../figures/typescript/api-replaceCoreSubtitle.svg)

Replace an existing original-language subtitle in standalone Core.

~~~js
await replaceCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L262) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCoreTitle

![replaceCoreTitle · function](../figures/typescript/api-replaceCoreTitle.svg)

Produce a standalone Core revision with only the /song/title token changed.

~~~js
await replaceCoreTitle(source, expected, title, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L186) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## setCandidateCoreSubtitle

![setCandidateCoreSubtitle · function](../figures/typescript/api-setCandidateCoreSubtitle.svg)

Set the subtitle of a standalone candidate Core, or remove it with null.

~~~js
await setCandidateCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/core.ts#L200) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## validateCandidateCoreTakeGroups

![validateCandidateCoreTakeGroups · function](../figures/typescript/api-validateCandidateCoreTakeGroups.svg)

Validate inherited Take Group and Clip Choice semantics in a candidate Core Score.

**用途**　Candidate Core Take Groups — 対象範囲を検査し、診断を得る。

~~~js
validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"6.0.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1365) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L109)

## validateCoreInterchange

![validateCoreInterchange · function](../figures/typescript/api-validateCoreInterchange.svg)

Validate Interchange references and declared digests without opening source URIs.

**用途**　Core Interchange — 対象範囲を検査し、診断を得る。

~~~js
validateCoreInterchange(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ core: CoreInspection<"5.4.0">; requiredResourceIds: readonly string[]; deferredTargets: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L9) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#interchange元資料の参照) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L923)

## validateCoreResourceStructure

![validateCoreResourceStructure · function](../figures/typescript/api-validateCoreResourceStructure.svg)

Report structural findings for the pinned Core 5.4 resource rows.

**用途**　Core Resource Structure — 対象範囲を検査し、診断を得る。

~~~js
validateCoreResourceStructure(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-resource-structure"; core: CoreInspection<"5.4.0">; diagnostics: readonly Readonly<{ pointer: string; keyword: string; }>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L194) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-54-資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L822)

## validateCoreSongReferences

![validateCoreSongReferences · function](../figures/typescript/api-validateCoreSongReferences.svg)

Validate Core song-to-melody and song-to-lyric-document references.

**用途**　Core Song References — 対象範囲を検査し、診断を得る。

~~~js
validateCoreSongReferences(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-song-references"; core: CoreInspection<"5.4.0">; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L46) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.mjs#L16)

## validateCoreSpecialTrackReferences

![validateCoreSpecialTrackReferences · function](../figures/typescript/api-validateCoreSpecialTrackReferences.svg)

Validate the local targets of Special Tracks declarations in a baseline Core.

**用途**　Core Special Track References — 対象範囲を検査し、診断を得る。

~~~js
validateCoreSpecialTrackReferences(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-special-track-references"; core: CoreInspection<"5.4.0">; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L68) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2083)

## validateCoreTakeGroups

![validateCoreTakeGroups · function](../figures/typescript/api-validateCoreTakeGroups.svg)

Validate group IDs, owner references, local Comp IDs and saved selections in an OSTF 5.4 Score.

**用途**　Core Take Groups — 対象範囲を検査し、診断を得る。

~~~js
validateCoreTakeGroups(source, maxByteLength, maxChecks)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"5.4.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L1359) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validateCoreVocalReferences

![validateCoreVocalReferences · function](../figures/typescript/api-validateCoreVocalReferences.svg)

Validate Core lyric and voice references independently of Special Tracks.

**用途**　Core Vocal References — 対象範囲を検査し、診断を得る。

~~~js
validateCoreVocalReferences(source, maxByteLength)
~~~

**戻り値 / Returns** `Readonly<{ scope: "core-vocal-references"; core: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; documentIds: readonly string[]; voiceIds: readonly string[]; }>`

[宣言 / Source](../../../sdk/typescript/src/validation.ts#L54) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2061)

## validateNativeOstfpHistory

![validateNativeOstfpHistory · function](../figures/typescript/api-validateNativeOstfpHistory.svg)

Validate native history fields against bounded ZIP members and previously resolved active paths.

**用途**　Native Ostfp History — 対象範囲を検査し、診断を得る。

~~~js
await validateNativeOstfpHistory(manifest, members, activePaths)
~~~

**戻り値 / Returns** `Promise<Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-history.ts#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3991)
