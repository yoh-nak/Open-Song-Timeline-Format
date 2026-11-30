# Python · Read scores, notes, timing and history

譜面・ノート・時間軸・編集履歴を調べる。

[言語別索引 / Index](README.md)

## add_core_subtitle

![add_core_subtitle · function](../figures/python/api-add_core_subtitle.svg)

Insert an original-language subtitle when the field is absent.

~~~python
add_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `add_core_subtitle(source, expected, subtitle, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L274) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## CoreInspection

![CoreInspection · class](../figures/python/api-CoreInspection.svg)

~~~python
CoreInspection
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `format: str`
- `version: str`
- `title: str`
- `ppq: int`

**この型を使う操作 / Used by** [inspect_core](score.md#inspect_core) · [inspect_native_core_candidate](score.md#inspect_native_core_candidate) · [inspect_native_core_draft](score.md#inspect_native_core_draft) · [open_project](archive.md#open_project)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#open-a-score-or-project)

## CoreInterchangeInspection

![CoreInterchangeInspection · class](../figures/python/api-CoreInterchangeInspection.svg)

~~~python
CoreInterchangeInspection
~~~

**公開メンバー / Members**

- `core: CoreInspection`
- `required_resource_ids: tuple[str, ...]`
- `deferred_targets: tuple[str, ...]`

**この型を使う操作 / Used by** [validate_core_interchange](score.md#validate_core_interchange)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L17)

## CoreMigrationSource

![CoreMigrationSource · class](../figures/python/api-CoreMigrationSource.svg)

~~~python
CoreMigrationSource
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `identity: ArtifactIdentity`
- `format: str`
- `version: str`
- `inventory_status: str`
- `inspection: CoreInspection | None`
- `song_reference_diagnostic: Diagnostic | None`
- `resources: tuple[CoreMigrationResource, ...]`
- `blockers: tuple[CoreMigrationBlocker, ...]`
- `special_track_diagnostic: Diagnostic | None`

**この型を使う操作 / Used by** [inspect_core_migration_source](score.md#inspect_core_migration_source)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L723)

## CoreResourceStructureDiagnostic

![CoreResourceStructureDiagnostic · class](../figures/python/api-CoreResourceStructureDiagnostic.svg)

~~~python
CoreResourceStructureDiagnostic
~~~

**公開メンバー / Members**

- `pointer: str`
- `keyword: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L231)

## CoreResourceStructureInspection

![CoreResourceStructureInspection · class](../figures/python/api-CoreResourceStructureInspection.svg)

~~~python
CoreResourceStructureInspection
~~~

**公開メンバー / Members**

- `core: CoreInspection`
- `diagnostics: tuple[CoreResourceStructureDiagnostic, ...]`
- `scope: str`

**この型を使う操作 / Used by** [validate_core_resource_structure](score.md#validate_core_resource_structure)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L237)

## CoreSongReferenceInspection

![CoreSongReferenceInspection · class](../figures/python/api-CoreSongReferenceInspection.svg)

~~~python
CoreSongReferenceInspection
~~~

**公開メンバー / Members**

- `core: CoreInspection`
- `scope: str`

**この型を使う操作 / Used by** [validate_core_song_references](score.md#validate_core_song_references)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L32)

## CoreSpecialTrackReferenceInspection

![CoreSpecialTrackReferenceInspection · class](../figures/python/api-CoreSpecialTrackReferenceInspection.svg)

~~~python
CoreSpecialTrackReferenceInspection
~~~

**公開メンバー / Members**

- `core: CoreInspection`
- `scope: str`

**この型を使う操作 / Used by** [validate_core_special_track_references](score.md#validate_core_special_track_references)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L92)

## CoreSubtitleEditPreview

![CoreSubtitleEditPreview · class](../figures/python/api-CoreSubtitleEditPreview.svg)

~~~python
CoreSubtitleEditPreview
~~~

**公開メンバー / Members**

- `original_identity: ArtifactIdentity`
- `result_identity: ArtifactIdentity`
- `previous_subtitle: str`
- `next_subtitle: str`
- `changed_pointers: tuple[Literal['/song/subtitle'], ...]`

**この型を使う操作 / Used by** [preview_core_subtitle_edit](score.md#preview_core_subtitle_edit)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L212)

## CoreSubtitlePresenceEditPreview

![CoreSubtitlePresenceEditPreview · class](../figures/python/api-CoreSubtitlePresenceEditPreview.svg)

~~~python
CoreSubtitlePresenceEditPreview
~~~

**公開メンバー / Members**

- `original_identity: ArtifactIdentity`
- `result_identity: ArtifactIdentity`
- `previous_subtitle: str | None`
- `next_subtitle: str | None`
- `changed_pointers: tuple[Literal['/song/subtitle'], ...]`

**この型を使う操作 / Used by** [preview_core_subtitle_addition](score.md#preview_core_subtitle_addition) · [preview_core_subtitle_removal](score.md#preview_core_subtitle_removal)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L221)

## CoreTakeGroupDiagnostic

![CoreTakeGroupDiagnostic · class](../figures/python/api-CoreTakeGroupDiagnostic.svg)

~~~python
CoreTakeGroupDiagnostic
~~~

**公開メンバー / Members**

- `code: Literal['invalid-id', 'duplicate-id', 'unresolved-track', 'unresolved-active-comp'] | TakeSelectionDiagnosticCode | TakeGroupReferenceCode | TakeIntervalCode | VisitOverrideCode | ClipChoiceDiagnosticCode`
- `pointer: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1493)

## CoreTakeGroupInspection

![CoreTakeGroupInspection · class](../figures/python/api-CoreTakeGroupInspection.svg)

~~~python
CoreTakeGroupInspection
~~~

**公開メンバー / Members**

- `core: CoreInspection`
- `diagnostics: tuple[CoreTakeGroupDiagnostic, ...]`
- `scope: str`

**この型を使う操作 / Used by** [validate_candidate_core_take_groups](score.md#validate_candidate_core_take_groups) · [validate_core_take_groups](score.md#validate_core_take_groups)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1499)

## CoreTitleEditPreview

![CoreTitleEditPreview · class](../figures/python/api-CoreTitleEditPreview.svg)

~~~python
CoreTitleEditPreview
~~~

**公開メンバー / Members**

- `original_identity: ArtifactIdentity`
- `result_identity: ArtifactIdentity`
- `previous_title: str`
- `next_title: str`
- `changed_pointers: tuple[Literal['/song/title'], ...]`

**この型を使う操作 / Used by** [preview_core_title_edit](score.md#preview_core_title_edit)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L156)

## CoreVocalReferenceInspection

![CoreVocalReferenceInspection · class](../figures/python/api-CoreVocalReferenceInspection.svg)

~~~python
CoreVocalReferenceInspection
~~~

**公開メンバー / Members**

- `core: CoreInspection`
- `document_ids: tuple[str, ...]`
- `voice_ids: tuple[str, ...]`
- `scope: str`

**この型を使う操作 / Used by** [validate_core_vocal_references](score.md#validate_core_vocal_references)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L72)

## CoreWindowNote

![CoreWindowNote · class](../figures/python/api-CoreWindowNote.svg)

~~~python
CoreWindowNote
~~~

**公開メンバー / Members**

- `track_id: str`
- `clip_id: str`
- `id: str`
- `start_tick: int`
- `end_tick: int`
- `pitch: int | None`
- `sound_slot_id: str | None`
- `velocity: int | None`
- `probability: float`

**この型を使う操作 / Used by** [read_core_note_window](score.md#read_core_note_window)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1794)

## DraftTimeMapEvaluation

![DraftTimeMapEvaluation · class](../figures/python/api-DraftTimeMapEvaluation.svg)

~~~python
DraftTimeMapEvaluation
~~~

**公開メンバー / Members**

- `map_id: str`
- `from_clock_id: str`
- `to_clock_id: str`
- `coordinate: Fraction`

**この型を使う操作 / Used by** [evaluate_draft_core_time_map](score.md#evaluate_draft_core_time_map) · [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_time_map.py#L15)

## evaluate_draft_core_time_map

![evaluate_draft_core_time_map · function](../figures/python/api-evaluate_draft_core_time_map.svg)

Evaluate a verified standalone draft Score's non-audio map.

~~~python
evaluate_draft_core_time_map(source: bytes | bytearray, max_byte_length: int, map_id: str, numerator: int, denominator: int) -> DraftTimeMapEvaluation
~~~

**呼び出し方 / Call** `evaluate_draft_core_time_map(source, max_byte_length, map_id, numerator, denominator)`

**戻り値 / Returns** `DraftTimeMapEvaluation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_time_map.py#L63) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## evaluate_draft_ostfp_time_map

![evaluate_draft_ostfp_time_map · function](../figures/python/api-evaluate_draft_ostfp_time_map.svg)

Evaluate a map with the package's verified Production ownership context.

~~~python
evaluate_draft_ostfp_time_map(source: bytes | bytearray, limits: OstfpLimits, map_id: str, numerator: int, denominator: int) -> DraftTimeMapEvaluation
~~~

**呼び出し方 / Call** `evaluate_draft_ostfp_time_map(source, limits, map_id, numerator, denominator)`

**戻り値 / Returns** `DraftTimeMapEvaluation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_time_map.py#L72) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_core

![inspect_core · function](../figures/python/api-inspect_core.svg)

Inspect Core metadata and retain exact bytes, or raise SdkError.

**用途**　core — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_core(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**呼び出し方 / Call** `inspect_core(source, max_byte_length)`

**戻り値 / Returns** `CoreInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L28) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../examples/sdk/preserve_core.py#L16)

## inspect_core_migration_source

![inspect_core_migration_source · function](../figures/python/api-inspect_core_migration_source.svg)

Preserve standalone Core bytes and inspect version, resources and supported references.

**用途**　core migration source — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_core_migration_source(source: bytes | bytearray, max_byte_length: int) -> CoreMigrationSource
~~~

**呼び出し方 / Call** `inspect_core_migration_source(source, max_byte_length)`

**戻り値 / Returns** `CoreMigrationSource`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L736) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L431)

## inspect_native_core_candidate

![inspect_native_core_candidate · function](../figures/python/api-inspect_native_core_candidate.svg)

Inspect candidate Core metadata and Song references, retaining exact input bytes.

**用途**　native core candidate — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_native_core_candidate(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**呼び出し方 / Call** `inspect_native_core_candidate(source, max_byte_length)`

**戻り値 / Returns** `CoreInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L193) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2839)

## inspect_native_core_draft

![inspect_native_core_draft · function](../figures/python/api-inspect_native_core_draft.svg)

Inspect draft Core metadata and Song references, retaining exact input bytes.

**用途**　native core draft — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_native_core_draft(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**呼び出し方 / Call** `inspect_native_core_draft(source, max_byte_length)`

**戻り値 / Returns** `CoreInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L188) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3092)

## NativeHistoryEntry

![NativeHistoryEntry · class](../figures/python/api-NativeHistoryEntry.svg)

~~~python
NativeHistoryEntry
~~~

**公開メンバー / Members**

- `id: str`
- `path: str`
- `kind: str`
- `format_version: str`
- `sha256: str`
- `byte_length: int`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_history.py#L17)

## NativeHistoryValidation

![NativeHistoryValidation · class](../figures/python/api-NativeHistoryValidation.svg)

~~~python
NativeHistoryValidation
~~~

**公開メンバー / Members**

- `entries: tuple[NativeHistoryEntry, ...]`
- `source_history_id: str | None`

**この型を使う操作 / Used by** [validate_native_ostfp_history](score.md#validate_native_ostfp_history)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_history.py#L27)

## preview_core_subtitle_addition

![preview_core_subtitle_addition · function](../figures/python/api-preview_core_subtitle_addition.svg)

Preview insertion of a missing subtitle.

~~~python
preview_core_subtitle_addition(source: bytes | bytearray, subtitle: str, max_byte_length: int) -> CoreSubtitlePresenceEditPreview
~~~

**呼び出し方 / Call** `preview_core_subtitle_addition(source, subtitle, max_byte_length)`

**戻り値 / Returns** `CoreSubtitlePresenceEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L236) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_subtitle_edit

![preview_core_subtitle_edit · function](../figures/python/api-preview_core_subtitle_edit.svg)

Preview replacement of an existing standalone Core subtitle.

~~~python
preview_core_subtitle_edit(source: bytes | bytearray, subtitle: str, max_byte_length: int) -> CoreSubtitleEditPreview
~~~

**呼び出し方 / Call** `preview_core_subtitle_edit(source, subtitle, max_byte_length)`

**戻り値 / Returns** `CoreSubtitleEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L229) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_subtitle_removal

![preview_core_subtitle_removal · function](../figures/python/api-preview_core_subtitle_removal.svg)

Preview deletion of an existing subtitle.

~~~python
preview_core_subtitle_removal(source: bytes | bytearray, max_byte_length: int) -> CoreSubtitlePresenceEditPreview
~~~

**呼び出し方 / Call** `preview_core_subtitle_removal(source, max_byte_length)`

**戻り値 / Returns** `CoreSubtitlePresenceEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L245) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_title_edit

![preview_core_title_edit · function](../figures/python/api-preview_core_title_edit.svg)

Preview the exact standalone Core bytes that a title edit would produce.

~~~python
preview_core_title_edit(source: bytes | bytearray, title: str, max_byte_length: int) -> CoreTitleEditPreview
~~~

**呼び出し方 / Call** `preview_core_title_edit(source, title, max_byte_length)`

**戻り値 / Returns** `CoreTitleEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L164) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## read_core_note_window

![read_core_note_window · function](../figures/python/api-read_core_note_window.svg)

Read eligible saved Score notes on the source clock, in track/clip/note order.

**用途**　core note window — 指定した入力から保存済みの情報を読み取る。

~~~python
read_core_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int, track_id: str | None=None, clip_id: str | None=None) -> list[CoreWindowNote]
~~~

**呼び出し方 / Call** `read_core_note_window(source, start_tick, end_tick, max_input_bytes, max_checks, track_id, clip_id)`

**戻り値 / Returns** `list[CoreWindowNote]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1806) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-core-note-window) · [実際の呼び出し / Example](../../../examples/sdk/core-note-window/draw.py#L9)

## remove_core_subtitle

![remove_core_subtitle · function](../figures/python/api-remove_core_subtitle.svg)

Delete an existing original-language subtitle.

~~~python
remove_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `remove_core_subtitle(source, expected, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L281) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replace_candidate_core_title

![replace_candidate_core_title · function](../figures/python/api-replace_candidate_core_title.svg)

Produce a candidate Core revision with only the /song/title token changed.

~~~python
replace_candidate_core_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `replace_candidate_core_title(source, expected, title, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L196) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## replace_core_subtitle

![replace_core_subtitle · function](../figures/python/api-replace_core_subtitle.svg)

Replace an existing original-language subtitle in standalone Core.

~~~python
replace_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `replace_core_subtitle(source, expected, subtitle, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L267) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replace_core_title

![replace_core_title · function](../figures/python/api-replace_core_title.svg)

Produce a standalone Core revision with only the /song/title token changed.

~~~python
replace_core_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `replace_core_title(source, expected, title, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L189) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## set_candidate_core_subtitle

![set_candidate_core_subtitle · function](../figures/python/api-set_candidate_core_subtitle.svg)

Set the subtitle of a standalone candidate Core, or remove it with None.

~~~python
set_candidate_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str | None, max_byte_length: int) -> ByteSequence
~~~

**呼び出し方 / Call** `set_candidate_core_subtitle(source, expected, subtitle, max_byte_length)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_core.py#L203) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## validate_candidate_core_take_groups

![validate_candidate_core_take_groups · function](../figures/python/api-validate_candidate_core_take_groups.svg)

Validate inherited Take Group and Clip Choice semantics in a candidate Core Score.

**用途**　candidate core take groups — 対象範囲を検査し、診断を得る。

~~~python
validate_candidate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection
~~~

**呼び出し方 / Call** `validate_candidate_core_take_groups(source, max_byte_length, max_checks)`

**戻り値 / Returns** `CoreTakeGroupInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1584) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-midi-take-group-validation) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L399)

## validate_core_interchange

![validate_core_interchange · function](../figures/python/api-validate_core_interchange.svg)

Validate Interchange references and declared digests without opening source URIs.

**用途**　core interchange — 対象範囲を検査し、診断を得る。

~~~python
validate_core_interchange(source: bytes | bytearray, max_byte_length: int) -> CoreInterchangeInspection
~~~

**呼び出し方 / Call** `validate_core_interchange(source, max_byte_length)`

**戻り値 / Returns** `CoreInterchangeInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L23) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#interchange元資料の参照) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L574)

## validate_core_resource_structure

![validate_core_resource_structure · function](../figures/python/api-validate_core_resource_structure.svg)

Report structural findings for the pinned Core 5.4 resource rows.

**用途**　core resource structure — 対象範囲を検査し、診断を得る。

~~~python
validate_core_resource_structure(source: bytes | bytearray, max_byte_length: int) -> CoreResourceStructureInspection
~~~

**呼び出し方 / Call** `validate_core_resource_structure(source, max_byte_length)`

**戻り値 / Returns** `CoreResourceStructureInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L243) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-54-資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L466)

## validate_core_song_references

![validate_core_song_references · function](../figures/python/api-validate_core_song_references.svg)

Validate Core song-to-melody and song-to-lyric-document references.

**用途**　core song references — 対象範囲を検査し、診断を得る。

~~~python
validate_core_song_references(source: bytes | bytearray, max_byte_length: int) -> CoreSongReferenceInspection
~~~

**呼び出し方 / Call** `validate_core_song_references(source, max_byte_length)`

**戻り値 / Returns** `CoreSongReferenceInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L63) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.py#L22)

## validate_core_special_track_references

![validate_core_special_track_references · function](../figures/python/api-validate_core_special_track_references.svg)

Validate local Special Tracks targets in a baseline Core.

**用途**　core special track references — 対象範囲を検査し、診断を得る。

~~~python
validate_core_special_track_references(source: bytes | bytearray, max_byte_length: int) -> CoreSpecialTrackReferenceInspection
~~~

**呼び出し方 / Call** `validate_core_special_track_references(source, max_byte_length)`

**戻り値 / Returns** `CoreSpecialTrackReferenceInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L97) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2850)

## validate_core_take_groups

![validate_core_take_groups · function](../figures/python/api-validate_core_take_groups.svg)

Validate group IDs, owner references, local Comp IDs and saved selections in an OSTF 5.4 Score.

**用途**　core take groups — 対象範囲を検査し、診断を得る。

~~~python
validate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection
~~~

**呼び出し方 / Call** `validate_core_take_groups(source, max_byte_length, max_checks)`

**戻り値 / Returns** `CoreTakeGroupInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L1578) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validate_core_vocal_references

![validate_core_vocal_references · function](../figures/python/api-validate_core_vocal_references.svg)

Validate Core lyric and voice references independently of Special Tracks.

**用途**　core vocal references — 対象範囲を検査し、診断を得る。

~~~python
validate_core_vocal_references(source: bytes | bytearray, max_byte_length: int) -> CoreVocalReferenceInspection
~~~

**呼び出し方 / Call** `validate_core_vocal_references(source, max_byte_length)`

**戻り値 / Returns** `CoreVocalReferenceInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_validation.py#L79) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2827)

## validate_native_ostfp_history

![validate_native_ostfp_history · function](../figures/python/api-validate_native_ostfp_history.svg)

Validate history fields against bounded members and resolved active paths.

**用途**　native ostfp history — 対象範囲を検査し、診断を得る。

~~~python
validate_native_ostfp_history(manifest: object, members: Mapping[str, ByteSequence], active_paths: Sequence[str]) -> NativeHistoryValidation
~~~

**呼び出し方 / Call** `validate_native_ostfp_history(manifest, members, active_paths)`

**戻り値 / Returns** `NativeHistoryValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_history.py#L42) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)
