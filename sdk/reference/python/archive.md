# Python · Open packages and resolve resources

プロジェクトを開き、宣言・素材・参照をたどる。

[言語別索引 / Index](README.md)

## add_candidate_production_host_extension

![add_candidate_production_host_extension · function](../figures/python/api-add_candidate_production_host_extension.svg)

Append a new host extension to an existing candidate Production member.

~~~python
add_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, payload: bytes) -> ByteSequence
~~~

**呼び出し方 / Call** `add_candidate_production_host_extension(source, expected, limits, namespace, version, payload)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L6081) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L1697)

## add_ostfp_score_subtitle

![add_ostfp_score_subtitle · function](../figures/python/api-add_ostfp_score_subtitle.svg)

Add a missing Score subtitle and rebind supported OSTFP companions.

~~~python
add_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits) -> ByteSequence
~~~

**呼び出し方 / Call** `add_ostfp_score_subtitle(source, expected, subtitle, limits)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5632) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## append_candidate_history_snapshot_and_reissue_evidence

![append_candidate_history_snapshot_and_reissue_evidence · function](../figures/python/api-append_candidate_history_snapshot_and_reissue_evidence.svg)

Append a candidate checkpoint and explicitly reissue the affected evidence.

~~~python
append_candidate_history_snapshot_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str, new_ids: Mapping[str, str], max_document_bytes: int)
~~~

**呼び出し方 / Call** `append_candidate_history_snapshot_and_reissue_evidence(source, limits, history_id, path, new_ids, max_document_bytes)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3448) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-history-snapshot)

## attach_draft_package_evidence

![attach_draft_package_evidence · function](../figures/python/api-attach_draft_package_evidence.svg)

Append one active evidence document bound to the projected Manifest.

~~~python
attach_draft_package_evidence(source: bytes | bytearray, limits: OstfpLimits, role: Literal['generation', 'reproducibility'], identifier: str, path: str, max_document_bytes: int) -> ByteSequence
~~~

**呼び出し方 / Call** `attach_draft_package_evidence(source, limits, role, identifier, path, max_document_bytes)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3415) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## AudioModelPlaybackError

![AudioModelPlaybackError · class](../figures/python/api-AudioModelPlaybackError.svg)

~~~python
AudioModelPlaybackError
~~~

**公開メンバー / Members**

- `__init__(self, reason: Literal['selection-conflict', 'unresolved-plan', 'participant-mute-automation'], render_id: str, edit_plan_id: str, source_tick: int, interval: tuple[str, str, int, int] | None=None)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5430) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#saved-audio-model-selection-across-a-finite-visit)

## CandidateAudioCompRenderReference

![CandidateAudioCompRenderReference · class](../figures/python/api-CandidateAudioCompRenderReference.svg)

~~~python
CandidateAudioCompRenderReference
~~~

**公開メンバー / Members**

- `render_id: str`
- `region_id: str`
- `pointer: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5982)

## CandidateAudioCompSelectionInspection

![CandidateAudioCompSelectionInspection · class](../figures/python/api-CandidateAudioCompSelectionInspection.svg)

~~~python
CandidateAudioCompSelectionInspection
~~~

**公開メンバー / Members**

- `archive_identity: ArtifactIdentity`
- `document_path: str`
- `existing_comp_id: str | None`
- `requires_review: bool`
- `render_references: tuple[CandidateAudioCompRenderReference, ...]`

**この型を使う操作 / Used by** [inspect_candidate_audio_comp_selection](archive.md#inspect_candidate_audio_comp_selection) · [inspect_ostfp_audio_comp_selection](archive.md#inspect_ostfp_audio_comp_selection)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5989)

## DraftAudioModelDeferredRender

![DraftAudioModelDeferredRender · class](../figures/python/api-DraftAudioModelDeferredRender.svg)

~~~python
DraftAudioModelDeferredRender
~~~

**公開メンバー / Members**

- `render_id: str`
- `document_path: str`
- `pointer: str`
- `blocked_by: DraftAudioModelDiagnostic`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3353)

## DraftAudioModelDiagnostic

![DraftAudioModelDiagnostic · class](../figures/python/api-DraftAudioModelDiagnostic.svg)

~~~python
DraftAudioModelDiagnostic
~~~

**公開メンバー / Members**

- `code: str`
- `message: str`
- `document_path: str`
- `pointer: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3345)

## DraftAudioModelValidation

![DraftAudioModelValidation · class](../figures/python/api-DraftAudioModelValidation.svg)

~~~python
DraftAudioModelValidation
~~~

**公開メンバー / Members**

- `diagnostics: tuple[DraftAudioModelDiagnostic, ...]`
- `deferred_renders: tuple[DraftAudioModelDeferredRender, ...]`
- `scope: str`

**この型を使う操作 / Used by** [validate_candidate_audio_model](archive.md#validate_candidate_audio_model) · [validate_draft_audio_model](archive.md#validate_draft_audio_model) · [validate_ostfp_audio_model](archive.md#validate_ostfp_audio_model)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3361)

## extract_ostfp_interchange_original

![extract_ostfp_interchange_original · function](../figures/python/api-extract_ostfp_interchange_original.svg)

Extract one explicitly retained Interchange original without transforming its bytes.

~~~python
extract_ostfp_interchange_original(source: bytes | bytearray, limits: OstfpLimits, source_id: str) -> OstfpInterchangeOriginal
~~~

**呼び出し方 / Call** `extract_ostfp_interchange_original(source, limits, source_id)`

**戻り値 / Returns** `OstfpInterchangeOriginal`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3110) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-interchange原本の抽出) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L593)

## inspect_candidate_audio_comp_selection

![inspect_candidate_audio_comp_selection · function](../figures/python/api-inspect_candidate_audio_comp_selection.svg)

Inspect saved Render references before changing the default Audio Comp selection.

**用途**　candidate audio comp selection — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_candidate_audio_comp_selection(source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None) -> CandidateAudioCompSelectionInspection
~~~

**呼び出し方 / Call** `inspect_candidate_audio_comp_selection(source, limits, group_id, comp_id)`

**戻り値 / Returns** `CandidateAudioCompSelectionInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5997) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L1174)

## inspect_edition_ostfp

![inspect_edition_ostfp · function](../figures/python/api-inspect_edition_ostfp.svg)

Inspect OSTFP 2.0.0 with the supported full or compact edition profiles.

**用途**　edition ostfp — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_edition_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**呼び出し方 / Call** `inspect_edition_ostfp(source, limits)`

**戻り値 / Returns** `OstfpInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3684) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspect_native_ostfp_candidate

![inspect_native_ostfp_candidate · function](../figures/python/api-inspect_native_ostfp_candidate.svg)

Open the M5 candidate package within the scoped companion contract.

**用途**　native ostfp candidate — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_native_ostfp_candidate(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**呼び出し方 / Call** `inspect_native_ostfp_candidate(source, limits)`

**戻り値 / Returns** `OstfpInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3678) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L124)

## inspect_native_ostfp_draft

![inspect_native_ostfp_draft · function](../figures/python/api-inspect_native_ostfp_draft.svg)

Open a draft-1 package and retain exact outer and history member bytes.

**用途**　native ostfp draft — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_native_ostfp_draft(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**呼び出し方 / Call** `inspect_native_ostfp_draft(source, limits)`

**戻り値 / Returns** `OstfpInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3338) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L1203)

## inspect_ostfp

![inspect_ostfp · function](../figures/python/api-inspect_ostfp.svg)

Inspect a bounded Manifest 1.4.0 / Score 5.4.0 package without filesystem access.

**用途**　ostfp — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpInspection
~~~

**呼び出し方 / Call** `inspect_ostfp(source, limits)`

**戻り値 / Returns** `OstfpInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3044) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-retained-dsp-alternative) · [実際の呼び出し / Example](../../../examples/sdk/inspect_ostfp.py#L20)

## inspect_ostfp_audio_comp_selection

![inspect_ostfp_audio_comp_selection · function](../figures/python/api-inspect_ostfp_audio_comp_selection.svg)

Inspect a fixed OSTFP 1.4.0 Audio Comp selection before saving it.

**用途**　ostfp audio comp selection — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_ostfp_audio_comp_selection(source: bytes | bytearray, limits: OstfpLimits, group_id: str, comp_id: str | None) -> CandidateAudioCompSelectionInspection
~~~

**呼び出し方 / Call** `inspect_ostfp_audio_comp_selection(source, limits, group_id, comp_id)`

**戻り値 / Returns** `CandidateAudioCompSelectionInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L6006) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L996)

## inspect_ostfp_host_inventory

![inspect_ostfp_host_inventory · function](../figures/python/api-inspect_ostfp_host_inventory.svg)

Return a host inventory without downloading or rewriting project content.

**用途**　ostfp host inventory — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_ostfp_host_inventory(project: OstfpInspection) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_ostfp_host_inventory(project)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L8) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L885)

## inspect_ostfp_migration_source

![inspect_ostfp_migration_source · function](../figures/python/api-inspect_ostfp_migration_source.svg)

Inspect migration input without changing any original package bytes or version.

**用途**　ostfp migration source — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_ostfp_migration_source(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationSource
~~~

**呼び出し方 / Call** `inspect_ostfp_migration_source(source, limits)`

**戻り値 / Returns** `OstfpMigrationSource`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4400) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L440)

## inspect_ostfp_prefix

![inspect_ostfp_prefix · function](../figures/python/api-inspect_ostfp_prefix.svg)

Recognize the first two local records and retain the supplied bytes.

**用途**　ostfp prefix — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_ostfp_prefix(source: bytes | bytearray, max_byte_length: int) -> OstfpPrefixInspection
~~~

**呼び出し方 / Call** `inspect_ostfp_prefix(source, max_byte_length)`

**戻り値 / Returns** `OstfpPrefixInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_ostfp.py#L18) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## inspect_ostfp_production_host_extension

![inspect_ostfp_production_host_extension · function](../figures/python/api-inspect_ostfp_production_host_extension.svg)

Read one opaque Production host extension and retain the source bytes.

**用途**　ostfp production host extension — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_ostfp_production_host_extension(source: bytes | bytearray, limits: OstfpLimits, namespace: str, version: str, *, candidate: bool=False) -> OstfpProductionHostExtension | None
~~~

**呼び出し方 / Call** `inspect_ostfp_production_host_extension(source, limits, namespace, version, candidate=candidate)`

**戻り値 / Returns** `OstfpProductionHostExtension | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5819) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L1635)

## inspect_ostfp_velocity_edit_scope

![inspect_ostfp_velocity_edit_scope · function](../figures/python/api-inspect_ostfp_velocity_edit_scope.svg)

Inspect package and companion review requirements before proposing a velocity edit.

**用途**　ostfp velocity edit scope — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_ostfp_velocity_edit_scope(source: bytes | bytearray, limits: OstfpLimits, *, candidate: bool=False) -> OstfpVelocityEditScope
~~~

**呼び出し方 / Call** `inspect_ostfp_velocity_edit_scope(source, limits, candidate=candidate)`

**戻り値 / Returns** `OstfpVelocityEditScope`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5797) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L1428)

## inspect_supplied_ostfp_external_asset

![inspect_supplied_ostfp_external_asset · function](../figures/python/api-inspect_supplied_ostfp_external_asset.svg)

Check bytes supplied by a host after authorization, without fetching the URI.

**用途**　supplied ostfp external asset — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_supplied_ostfp_external_asset(project: OstfpInspection, asset_id: str, source: bytes | bytearray, max_byte_length: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_supplied_ostfp_external_asset(project, asset_id, source, max_byte_length)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L46) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-host-inventory)

## open_project

![open_project · function](../figures/python/api-open_project.svg)

Open a standalone Score or an OSTFP by its bytes and declared edition.

**用途**　project — 入力を開いて読み取り用の結果を得る。

~~~python
open_project(source: bytes | bytearray, limits: OstfpLimits) -> CoreInspection | OstfpInspection
~~~

**呼び出し方 / Call** `open_project(source, limits)`

**戻り値 / Returns** `CoreInspection | OstfpInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3075) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#edition-companion-resources) · [実際の呼び出し / Example](../../../examples/sdk/workshop/arrange.py#L77)

## OstfpAudioCropCheck

![OstfpAudioCropCheck · class](../figures/python/api-OstfpAudioCropCheck.svg)

~~~python
OstfpAudioCropCheck
~~~

**公開メンバー / Members**

- `group_id: str`
- `comp_id: str`
- `output_region_id: str`
- `candidate_region_id: str | None`
- `status: Literal['exact', 'differs', 'unresolved']`
- `gain_status: Literal['exact', 'differs', 'unresolved']`
- `ideal_frame_range: tuple[OstfpFrameFraction, OstfpFrameFraction] | None`
- `fade_status: Literal['exact', 'differs', 'unrepresentable', 'unresolved']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L305)

## OstfpAudioSelectionDiagnostic

![OstfpAudioSelectionDiagnostic · class](../figures/python/api-OstfpAudioSelectionDiagnostic.svg)

~~~python
OstfpAudioSelectionDiagnostic
~~~

**公開メンバー / Members**

- `code: Literal['missing-region', 'conflicting-region', 'invalid-take-group-channel', 'missing-active-comp', 'managed-region-automation', 'duplicate-visit-override', 'unresolved-finite-visit', 'invalid-visit-source', 'visit-override-outside-group', 'unresolved-visit-comp'] | TakeSelectionDiagnosticCode | TakeGroupReferenceCode | TakeIntervalCode | _AudioTransitionCode | _AudioMemberCode | _AudioCropDiagnosticCode`
- `document_path: str`
- `pointer: str`
- `subject_id: str`
- `crop_check: 'OstfpAudioCropCheck | None'`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L197)

## OstfpAudioTakeGroupValidation

![OstfpAudioTakeGroupValidation · class](../figures/python/api-OstfpAudioTakeGroupValidation.svg)

~~~python
OstfpAudioTakeGroupValidation
~~~

**公開メンバー / Members**

- `production_present: bool`
- `diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]`
- `scope: Literal['ostfp-audio-take-group-selection']`

**この型を使う操作 / Used by** [validate_candidate_audio_take_groups](archive.md#validate_candidate_audio_take_groups) · [validate_ostfp_audio_take_groups](archive.md#validate_ostfp_audio_take_groups)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4301)

## OstfpAudioVisitGroup

![OstfpAudioVisitGroup · class](../figures/python/api-OstfpAudioVisitGroup.svg)

~~~python
OstfpAudioVisitGroup
~~~

**公開メンバー / Members**

- `group_id: str`
- `comp_id: str | None`
- `source: Literal['saved', 'visit']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L249)

## OstfpAudioVisitInspection

![OstfpAudioVisitInspection · class](../figures/python/api-OstfpAudioVisitInspection.svg)

~~~python
OstfpAudioVisitInspection
~~~

**公開メンバー / Members**

- `groups: tuple[OstfpAudioVisitGroup, ...]`
- `segments: tuple[OstfpAudioVisitSegment, ...]`
- `slices: tuple[OstfpAudioVisitSlice, ...]`
- `crop_checks: tuple[OstfpAudioCropCheck, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L317)

## OstfpAudioVisitSegment

![OstfpAudioVisitSegment · class](../figures/python/api-OstfpAudioVisitSegment.svg)

~~~python
OstfpAudioVisitSegment
~~~

**公開メンバー / Members**

- `source_start_tick: int`
- `source_end_tick: int`
- `visit_start_tick: int`
- `visit_end_tick: int`
- `entry: Literal['visit-entry', 'continuous', 'hard-cut']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L256)

## OstfpAudioVisitSlice

![OstfpAudioVisitSlice · class](../figures/python/api-OstfpAudioVisitSlice.svg)

~~~python
OstfpAudioVisitSlice
~~~

**公開メンバー / Members**

- `region_id: str`
- `asset_id: str`
- `segment_index: int`
- `start_tick: int`
- `end_tick: int`
- `visit_start_tick: int`
- `visit_end_tick: int`
- `region_start_offset_ticks: int`
- `region_end_offset_ticks: int`
- `region_duration_ticks: int`
- `phase: OstfpNativePhase | OstfpFitPhase`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L290)

## OstfpAutomationValue

![OstfpAutomationValue · class](../figures/python/api-OstfpAutomationValue.svg)

~~~python
OstfpAutomationValue
~~~

**公開メンバー / Members**

- `lane_id: str`
- `target_kind: str`
- `target_id: str`
- `parameter: str`
- `source: _AutomationSource`
- `value: float | bool | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L341)

## OstfpCoreResourceStructureDiagnostic

![OstfpCoreResourceStructureDiagnostic · class](../figures/python/api-OstfpCoreResourceStructureDiagnostic.svg)

~~~python
OstfpCoreResourceStructureDiagnostic
~~~

**公開メンバー / Members**

- `member_path: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3131)

## OstfpCoreResourceStructureInspection

![OstfpCoreResourceStructureInspection · class](../figures/python/api-OstfpCoreResourceStructureInspection.svg)

~~~python
OstfpCoreResourceStructureInspection
~~~

**公開メンバー / Members**

- `project: OstfpInspection`
- `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]`
- `scope: str`

**この型を使う操作 / Used by** [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3186)

## OstfpDocumentBytes

![OstfpDocumentBytes · class](../figures/python/api-OstfpDocumentBytes.svg)

~~~python
OstfpDocumentBytes
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `package_version: str`
- `score_version: str`
- `declaration: MigrationProfileDeclaration`
- `member: ByteSequence`
- `scope: str`

**この型を使う操作 / Used by** [read_ostfp_document_bytes](archive.md#read_ostfp_document_bytes)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4365)

## OstfpFitPhase

![OstfpFitPhase · class](../figures/python/api-OstfpFitPhase.svg)

~~~python
OstfpFitPhase
~~~

**公開メンバー / Members**

- `denominator: str`
- `start_numerator: str`
- `end_numerator: str`
- `mode: Literal['fit']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L282)

## OstfpFixedVisitEvents

![OstfpFixedVisitEvents · class](../figures/python/api-OstfpFixedVisitEvents.svg)

~~~python
OstfpFixedVisitEvents
~~~

**公開メンバー / Members**

- `gates: tuple[OstfpFixedVisitGate, ...]`
- `midi_events: tuple[OstfpFixedVisitMidiEvent, ...]`
- `unsupported_track_ids: tuple[str, ...]`
- `midi_entry_warnings: tuple[OstfpMidiEntryWarning, ...]`
- `midi_entry_order: tuple[OstfpMidiEntryOrder, ...]`
- `midi_entry_state: tuple[OstfpMidiEntryState, ...]`
- `midi_entry_programs: tuple[OstfpMidiEntryProgram, ...]`
- `clip_choice_dependency_diagnostics: tuple[CoreTakeGroupDiagnostic, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L496)

## OstfpFixedVisitGate

![OstfpFixedVisitGate · class](../figures/python/api-OstfpFixedVisitGate.svg)

~~~python
OstfpFixedVisitGate
~~~

**公開メンバー / Members**

- `track_id: str`
- `clip_id: str`
- `note_id: str`
- `source_attack_tick: int`
- `source_release_tick: int`
- `onset: bool`
- `cut: bool`
- `conditional: bool`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L433)

## OstfpFixedVisitMidiEvent

![OstfpFixedVisitMidiEvent · class](../figures/python/api-OstfpFixedVisitMidiEvent.svg)

~~~python
OstfpFixedVisitMidiEvent
~~~

**公開メンバー / Members**

- `track_id: str`
- `clip_id: str`
- `event_id: str`
- `target_note_id: str | None`
- `status: Literal['untargeted', 'target-not-active', 'conditional-target', 'target-active']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L445)

## OstfpFrameFraction

![OstfpFrameFraction · class](../figures/python/api-OstfpFrameFraction.svg)

~~~python
OstfpFrameFraction
~~~

**公開メンバー / Members**

- `numerator: str`
- `denominator: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L265)

## OstfpInspection

![OstfpInspection · class](../figures/python/api-OstfpInspection.svg)

~~~python
OstfpInspection
~~~

**公開メンバー / Members**

- `stored_renderers: OstfpStoredRenderersInspection | None`
- `playback: OstfpPlaybackInspection | None`
- `production_routing: OstfpProductionRoutingInspection | None`
- `portable_device_dependencies: tuple[OstfpPortableDeviceInspection, ...]`
- `original: ByteSequence`
- `score: CoreInspection`
- `score_path: str`
- `member_paths: tuple[str, ...]`
- `opaque_document_paths: tuple[str, ...]`
- `required_opaque_document_paths: tuple[str, ...]`
- `unresolved_external_asset_ids: tuple[str, ...]`
- `unbound_resources: tuple[UnboundOstfpResource, ...]`
- `resource_uses: tuple[OstfpResourceUseInspection, ...]`
- `dsp_graph_ids: tuple[str, ...]`
- `scope: str`
- `history: NativeHistoryValidation | None`
- `inspect_prepared_session_route(self) -> dict[str, object] | None` — Return the verified snapshot anchor and finite Score route, if present.
- `inspect_performance_plan_route(self, plan_id: str) -> dict[str, object]` — Inspect the finite route of the verified Score member.
- `inspect_production_device_chain(self, channel_id: str) -> tuple[OstfpProductionDeviceSlot, ...]` — Read saved slots and opaque local state in channel order.
- `inspect_audio_visit_override_diagnostics(self, max_checks: int, include_saved_selection: bool=False) -> tuple[OstfpAudioSelectionDiagnostic, ...]`
- `validate_visit_audio_model(self, plan_id: str, visit_id: str, max_checks: int, max_intervals: int) -> tuple[int, int]` — Return the checked interval count and exclusive Visit end Tick.
- `inspect_visit_playback(self, plan_id: str, visit_id: str, visit_tick: int, max_checks: int) -> OstfpVisitPlaybackInspection` — Combine a finite Visit decision with Production state at one Visit-relative Tick.
- `inspect_playback_at(self, source_tick: int) -> OstfpPlaybackAtInspection` — Report bounded playback prerequisites at one original source Tick.
- `inspect_production_automation(self, source_tick: int) -> tuple[OstfpAutomationValue, ...]` — Evaluate the authored automation lanes at one original source Tick.
- `inspect_live_audio_comp(self, group_id: str, *, manual_comp_id: object=_ABSENT, launch_index: object=_ABSENT, unit_draw: object=_ABSENT) -> OstfpLiveAudioInspection` — Inspect a free launch without updating transport or saved selection.
- `inspect_audio_visit(self, plan_id: str, visit_id: str, max_checks: int) -> OstfpAudioVisitInspection` — Inspect finite-Visit source slices without mutating saved selection.
- `read_member(self, path: str) -> ByteSequence`
- `resolve_resource(self, document_path: str, resource_kind: str, resource_id: str) -> ByteSequence`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![OstfpInspection.inspect_prepared_session_route](../figures/python/api-OstfpInspection.inspect_prepared_session_route.svg)
![OstfpInspection.inspect_performance_plan_route](../figures/python/api-OstfpInspection.inspect_performance_plan_route.svg)
![OstfpInspection.inspect_production_device_chain](../figures/python/api-OstfpInspection.inspect_production_device_chain.svg)
![OstfpInspection.inspect_audio_visit_override_diagnostics](../figures/python/api-OstfpInspection.inspect_audio_visit_override_diagnostics.svg)
![OstfpInspection.validate_visit_audio_model](../figures/python/api-OstfpInspection.validate_visit_audio_model.svg)
![OstfpInspection.inspect_visit_playback](../figures/python/api-OstfpInspection.inspect_visit_playback.svg)
![OstfpInspection.inspect_playback_at](../figures/python/api-OstfpInspection.inspect_playback_at.svg)
![OstfpInspection.inspect_production_automation](../figures/python/api-OstfpInspection.inspect_production_automation.svg)
![OstfpInspection.inspect_live_audio_comp](../figures/python/api-OstfpInspection.inspect_live_audio_comp.svg)
![OstfpInspection.inspect_audio_visit](../figures/python/api-OstfpInspection.inspect_audio_visit.svg)
![OstfpInspection.read_member](../figures/python/api-OstfpInspection.read_member.svg)
![OstfpInspection.resolve_resource](../figures/python/api-OstfpInspection.resolve_resource.svg)

</details>

**この型を使う操作 / Used by** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) · [inspect_draft_history_project](migrate.md#inspect_draft_history_project) · [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot) · [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) · [inspect_edition_ostfp](archive.md#inspect_edition_ostfp)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L530) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#open-a-score-or-project)

## OstfpInterchangeOriginal

![OstfpInterchangeOriginal · class](../figures/python/api-OstfpInterchangeOriginal.svg)

~~~python
OstfpInterchangeOriginal
~~~

**公開メンバー / Members**

- `source_id: str`
- `resource_id: str`
- `media_type: str`
- `output: ByteSequence`
- `identity: ArtifactIdentity`

**この型を使う操作 / Used by** [extract_ostfp_interchange_original](archive.md#extract_ostfp_interchange_original)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3102)

## OstfpLimits

![OstfpLimits · class](../figures/python/api-OstfpLimits.svg)

~~~python
OstfpLimits
~~~

**公開メンバー / Members**

- `max_archive_bytes: int`
- `max_members: int`
- `max_expanded_bytes: int`

**この型を使う操作 / Used by** [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) · [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) · [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_zip.py#L12) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## OstfpLiveAudioInspection

![OstfpLiveAudioInspection · class](../figures/python/api-OstfpLiveAudioInspection.svg)

~~~python
OstfpLiveAudioInspection
~~~

**公開メンバー / Members**

- `group_id: str`
- `comp_id: str | None`
- `source: _LiveAudioSource`
- `fallback_reason: _LiveAudioFallback | None`
- `region_ids: tuple[str, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L329)

## OstfpManifestAssetStructureInspection

![OstfpManifestAssetStructureInspection · class](../figures/python/api-OstfpManifestAssetStructureInspection.svg)

~~~python
OstfpManifestAssetStructureInspection
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `manifest: ByteSequence`
- `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]`
- `scope: str`

**この型を使う操作 / Used by** [validate_ostfp_manifest_asset_structure](archive.md#validate_ostfp_manifest_asset_structure)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3136)

## OstfpManifestStructureInspection

![OstfpManifestStructureInspection · class](../figures/python/api-OstfpManifestStructureInspection.svg)

~~~python
OstfpManifestStructureInspection
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `manifest: ByteSequence`
- `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]`
- `scope: str`

**この型を使う操作 / Used by** [validate_ostfp_manifest_structure](archive.md#validate_ostfp_manifest_structure)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3154)

## OstfpMidiEntryOrder

![OstfpMidiEntryOrder · class](../figures/python/api-OstfpMidiEntryOrder.svg)

~~~python
OstfpMidiEntryOrder
~~~

**公開メンバー / Members**

- `event: OstfpMidiEntryWarning`
- `controller: int | None`
- `order: int`
- `order_status: Literal['unique-key', 'tied-key', 'unresolved-route']`
- `value: int | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L468)

## OstfpMidiEntryProgram

![OstfpMidiEntryProgram · class](../figures/python/api-OstfpMidiEntryProgram.svg)

~~~python
OstfpMidiEntryProgram
~~~

**公開メンバー / Members**

- `program: OstfpMidiEntryOrder`
- `bank_msb: int | None`
- `bank_lsb: int | None`
- `status: Literal['explicit', 'missing-bank', 'ambiguous-order']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L488)

## OstfpMidiEntryState

![OstfpMidiEntryState · class](../figures/python/api-OstfpMidiEntryState.svg)

~~~python
OstfpMidiEntryState
~~~

**公開メンバー / Members**

- `bus_id: str`
- `channel: int`
- `event_type: Literal['controlChange', 'programChange', 'pitchBend']`
- `controller: int | None`
- `source_entry_tick: int`
- `value: int | None`
- `status: Literal['explicit', 'tied-key']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L477)

## OstfpMidiEntryWarning

![OstfpMidiEntryWarning · class](../figures/python/api-OstfpMidiEntryWarning.svg)

~~~python
OstfpMidiEntryWarning
~~~

**公開メンバー / Members**

- `track_id: str`
- `clip_id: str`
- `event_id: str`
- `event_type: Literal['controlChange', 'programChange', 'pitchBend']`
- `channel: int | None`
- `source_event_tick: int`
- `source_entry_tick: int`
- `bus_id: str | None`
- `bus_status: Literal['resolved', 'undeclared', 'missing', 'ambiguous']`
- `effective_channel: int | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L454)

## OstfpMigrationSource

![OstfpMigrationSource · class](../figures/python/api-OstfpMigrationSource.svg)

~~~python
OstfpMigrationSource
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `archive_identity: ArtifactIdentity`
- `package_version: str`
- `score_version: str`
- `member_paths: tuple[str, ...]`
- `profiles: tuple[MigrationProfileDeclaration, ...]`
- `assets: tuple[MigrationAssetDeclaration, ...]`
- `inventory_status: str`
- `package_diagnostic: Diagnostic | None`
- `inspection: OstfpInspection | None`
- `blockers: tuple[MigrationBlocker, ...]`
- `special_track_diagnostic: Diagnostic | None`

**この型を使う操作 / Used by** [inspect_ostfp_migration_source](archive.md#inspect_ostfp_migration_source) · [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4333)

## OstfpNativePhase

![OstfpNativePhase · class](../figures/python/api-OstfpNativePhase.svg)

~~~python
OstfpNativePhase
~~~

**公開メンバー / Members**

- `source_start_frame: int`
- `source_frame_count: int`
- `status: Literal['integrated', 'missing-sample-rate', 'invalid-tempo-map', 'missing-tempo', 'precision-limit']`
- `start: OstfpFrameFraction | None`
- `end: OstfpFrameFraction | None`
- `exhaustion: Literal['exhausted-at-entry', 'reaches-window-end', 'within-window'] | None`
- `mode: Literal['native']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L271)

## OstfpNativeStateInspection

![OstfpNativeStateInspection · class](../figures/python/api-OstfpNativeStateInspection.svg)

~~~python
OstfpNativeStateInspection
~~~

**公開メンバー / Members**

- `device_id: str`
- `asset_id: str`
- `required_by_saved_selection: bool`
- `status: _StoredAssetStatus | Literal['missing-plugin']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L221)

## OstfpPlaybackAtInspection

![OstfpPlaybackAtInspection · class](../figures/python/api-OstfpPlaybackAtInspection.svg)

~~~python
OstfpPlaybackAtInspection
~~~

**公開メンバー / Members**

- `routing: OstfpPlaybackRoutingAt`
- `source_tick: int`
- `regions: tuple[OstfpPlaybackAtRegion, ...]`
- `device_states: tuple[OstfpPlaybackDeviceState, ...]`
- `portable_devices: tuple[OstfpPortableDeviceInspection, ...]`
- `native_state_requirements: tuple[OstfpPlaybackNativeState, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L405)

## OstfpPlaybackAtRegion

![OstfpPlaybackAtRegion · class](../figures/python/api-OstfpPlaybackAtRegion.svg)

~~~python
OstfpPlaybackAtRegion
~~~

**公開メンバー / Members**

- `id: str`
- `channel_id: str`
- `asset_id: str`
- `selection: _AudioRegionSelection`
- `region_muted: bool`
- `channel_muted: bool | None`
- `status: _AudioRegionStatus`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L351)

## OstfpPlaybackDeviceState

![OstfpPlaybackDeviceState · class](../figures/python/api-OstfpPlaybackDeviceState.svg)

~~~python
OstfpPlaybackDeviceState
~~~

**公開メンバー / Members**

- `device_id: str`
- `enabled: bool`
- `bypass: bool`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L362)

## OstfpPlaybackInspection

![OstfpPlaybackInspection · class](../figures/python/api-OstfpPlaybackInspection.svg)

~~~python
OstfpPlaybackInspection
~~~

**公開メンバー / Members**

- `regions: tuple[OstfpPlaybackRegionInspection, ...]`
- `selection_issues: tuple[str, ...]`
- `selection_diagnostics: tuple[OstfpAudioSelectionDiagnostic, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L211)

## OstfpPlaybackNativeState

![OstfpPlaybackNativeState · class](../figures/python/api-OstfpPlaybackNativeState.svg)

~~~python
OstfpPlaybackNativeState
~~~

**公開メンバー / Members**

- `device_id: str`
- `asset_id: str`
- `status: _StoredAssetStatus | Literal['missing-plugin']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L369)

## OstfpPlaybackRegionInspection

![OstfpPlaybackRegionInspection · class](../figures/python/api-OstfpPlaybackRegionInspection.svg)

~~~python
OstfpPlaybackRegionInspection
~~~

**公開メンバー / Members**

- `id: str`
- `channel_id: str`
- `source_asset_id: str`
- `selection: _AudioRegionSelection`
- `status: _AudioRegionStatus`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L170)

## OstfpPlaybackRouteAt

![OstfpPlaybackRouteAt · class](../figures/python/api-OstfpPlaybackRouteAt.svg)

~~~python
OstfpPlaybackRouteAt
~~~

**公開メンバー / Members**

- `kind: Literal['output', 'send', 'sidechain']`
- `source_channel_id: str`
- `target_channel_id: str`
- `enabled: bool`
- `id: str | None`
- `gate: _PlaybackRouteGate`
- `tap_point: Literal['preFader', 'postFader'] | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L379)

## OstfpPlaybackRoutingAt

![OstfpPlaybackRoutingAt · class](../figures/python/api-OstfpPlaybackRoutingAt.svg)

~~~python
OstfpPlaybackRoutingAt
~~~

**公開メンバー / Members**

- `edges: tuple[OstfpPlaybackRouteAt, ...]`
- `master_path_channel_ids: tuple[str, ...] | None`
- `solo: OstfpSoloInspection | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L398)

## OstfpPortableDeviceInspection

![OstfpPortableDeviceInspection · class](../figures/python/api-OstfpPortableDeviceInspection.svg)

~~~python
OstfpPortableDeviceInspection
~~~

**公開メンバー / Members**

- `routing: OstfpPortableRoutingInspection | None`
- `device_id: str`
- `enabled: bool`
- `bypass: bool`
- `graph_id: str | None`
- `status: Literal['disabled', 'missing-graph', 'role-mismatch', 'missing-production-pin', 'invalid-connections', 'instantaneous-cycle', 'mapped']`
- `output_node_ids: tuple[str, ...]`
- `resource_uses: tuple[OstfpResourceUseInspection, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L129)

## OstfpPortableRoutingInspection

![OstfpPortableRoutingInspection · class](../figures/python/api-OstfpPortableRoutingInspection.svg)

~~~python
OstfpPortableRoutingInspection
~~~

**公開メンバー / Members**

- `channel_id: str | None`
- `slot_status: Literal['missing-slot', 'ambiguous-slot', 'slot-width-mismatch', 'mapped']`
- `sidechains: tuple[OstfpSidechainInspection, ...]`
- `missing_required_sidechain_port_ids: tuple[str, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L121)

## OstfpPrefixInspection

![OstfpPrefixInspection · class](../figures/python/api-OstfpPrefixInspection.svg)

~~~python
OstfpPrefixInspection
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `scope: str`

**この型を使う操作 / Used by** [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_ostfp.py#L13)

## OstfpProductionDeviceSlot

![OstfpProductionDeviceSlot · class](../figures/python/api-OstfpProductionDeviceSlot.svg)

~~~python
OstfpProductionDeviceSlot
~~~

**公開メンバー / Members**

- `device_id: str`
- `role: str`
- `enabled: bool`
- `bypass: bool`
- `on_unavailable: Literal['reportAndPreserve', 'preserveAndBypass', 'preserveAndSilence'] | None`
- `plugin: Mapping[str, object] | None`
- `state: OstfpNativeStateInspection | None`
- `state_bytes: ByteSequence | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L518)

## OstfpProductionHostExtension

![OstfpProductionHostExtension · class](../figures/python/api-OstfpProductionHostExtension.svg)

~~~python
OstfpProductionHostExtension
~~~

**公開メンバー / Members**

- `document_path: str`
- `production: ByteSequence`
- `original: ByteSequence`
- `data: object`
- `inspection_scope: str`

**この型を使う操作 / Used by** [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5811)

## OstfpProductionRoute

![OstfpProductionRoute · class](../figures/python/api-OstfpProductionRoute.svg)

~~~python
OstfpProductionRoute
~~~

**公開メンバー / Members**

- `kind: Literal['output', 'send', 'sidechain']`
- `source_channel_id: str`
- `target_channel_id: str`
- `enabled: bool`
- `id: str | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L141)

## OstfpProductionRoutingInspection

![OstfpProductionRoutingInspection · class](../figures/python/api-OstfpProductionRoutingInspection.svg)

~~~python
OstfpProductionRoutingInspection
~~~

**公開メンバー / Members**

- `edges: tuple[OstfpProductionRoute, ...]`
- `issues: tuple[OstfpProductionRoutingIssue, ...]`
- `cycle_status: Literal['detected', 'indeterminate', 'not-detected']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L156)

## OstfpProductionRoutingIssue

![OstfpProductionRoutingIssue · class](../figures/python/api-OstfpProductionRoutingIssue.svg)

~~~python
OstfpProductionRoutingIssue
~~~

**公開メンバー / Members**

- `path: str`
- `code: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L150)

## OstfpRenderAlternativeInspection

![OstfpRenderAlternativeInspection · class](../figures/python/api-OstfpRenderAlternativeInspection.svg)

~~~python
OstfpRenderAlternativeInspection
~~~

**公開メンバー / Members**

- `id: str`
- `device_id: str`
- `graph_id: str`
- `asset_id: str`
- `asset_status: _StoredAssetStatus`
- `region_ids: tuple[str, ...]`
- `saved_region_ids: tuple[str, ...]`
- `issues: tuple[str, ...]`
- `relationship: Literal['unassessed', 'approximation'] | None`
- `basis: Literal['author-declaration', 'authored-fixture'] | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L229)

## OstfpResourceMetadataIssue

![OstfpResourceMetadataIssue · value](../figures/python/api-OstfpResourceMetadataIssue.svg)

~~~python
OstfpResourceMetadataIssue = Literal['coefficient-byte-length', 'sample-rate', 'audio-channels', 'source-frame-range', 'sample-loop-range']
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L90)

## OstfpResourceStructureInspection

![OstfpResourceStructureInspection · class](../figures/python/api-OstfpResourceStructureInspection.svg)

~~~python
OstfpResourceStructureInspection
~~~

**公開メンバー / Members**

- `project: OstfpInspection`
- `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]`
- `scope: str`

**この型を使う操作 / Used by** [validate_ostfp_resource_structure](archive.md#validate_ostfp_resource_structure)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3204)

## OstfpResourceUseInspection

![OstfpResourceUseInspection · class](../figures/python/api-OstfpResourceUseInspection.svg)

~~~python
OstfpResourceUseInspection
~~~

**公開メンバー / Members**

- `dsp_graph_id: str | None`
- `metadata_issues: tuple[OstfpResourceMetadataIssue, ...]`
- `document_path: str`
- `source_pointer: str`
- `target_document_path: str | None`
- `resource_kind: str`
- `resource_id: str`
- `status: Literal['bound', 'unbound', 'undeclared', 'wrong-kind', 'missing-production', 'missing-production-pin']`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L94)

## OstfpScoreSubtitleEditPreview

![OstfpScoreSubtitleEditPreview · class](../figures/python/api-OstfpScoreSubtitleEditPreview.svg)

Preview for a Score subtitle replacement.

~~~python
OstfpScoreSubtitleEditPreview
~~~

**この型を使う操作 / Used by** [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4499)

## OstfpScoreSubtitlePresenceEditPreview

![OstfpScoreSubtitlePresenceEditPreview · class](../figures/python/api-OstfpScoreSubtitlePresenceEditPreview.svg)

Preview for adding or removing the Score subtitle.

~~~python
OstfpScoreSubtitlePresenceEditPreview
~~~

**この型を使う操作 / Used by** [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) · [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4504)

## OstfpScoreTitleEditPreview

![OstfpScoreTitleEditPreview · class](../figures/python/api-OstfpScoreTitleEditPreview.svg)

Preview for a Score title replacement.

~~~python
OstfpScoreTitleEditPreview
~~~

**この型を使う操作 / Used by** [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4494)

## OstfpScoreTitleImpact

![OstfpScoreTitleImpact · class](../figures/python/api-OstfpScoreTitleImpact.svg)

~~~python
OstfpScoreTitleImpact
~~~

**公開メンバー / Members**

- `document_path: str`
- `pointer: str`
- `target_path: str`
- `kind: Literal['score-digest', 'companion-digest', 'production-digest']`
- `current_sha256: str`
- `resulting_sha256: str | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4470)

## OstfpSidechainInspection

![OstfpSidechainInspection · class](../figures/python/api-OstfpSidechainInspection.svg)

~~~python
OstfpSidechainInspection
~~~

**公開メンバー / Members**

- `id: str`
- `source_channel_id: str`
- `target_port_id: str`
- `enabled: bool`
- `status: _SidechainStatus`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L112)

## OstfpSoloInspection

![OstfpSoloInspection · class](../figures/python/api-OstfpSoloInspection.svg)

~~~python
OstfpSoloInspection
~~~

**公開メンバー / Members**

- `active: bool`
- `selected_source_channel_ids: tuple[str, ...]`
- `source_channel_ids_with_master_path: tuple[str, ...]`
- `eligible_sidechain_ids: tuple[str, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L390)

## OstfpStoredRenderersInspection

![OstfpStoredRenderersInspection · class](../figures/python/api-OstfpStoredRenderersInspection.svg)

~~~python
OstfpStoredRenderersInspection
~~~

**公開メンバー / Members**

- `native_states: tuple[OstfpNativeStateInspection, ...]`
- `alternatives: tuple[OstfpRenderAlternativeInspection, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L243)

## OstfpValidationReport

![OstfpValidationReport · class](../figures/python/api-OstfpValidationReport.svg)

~~~python
OstfpValidationReport
~~~

**公開メンバー / Members**

- `stage: Literal['zip', 'manifest', 'members', 'resources', 'reproducibility-graph', 'take-groups', 'special-tracks', 'core-vocal-references', 'interchange', 'generation-context']`
- `original: ByteSequence`
- `manifest: ByteSequence | None`
- `project: OstfpInspection | None`
- `diagnostics: tuple[OstfpCoreResourceStructureDiagnostic, ...]`
- `error: Diagnostic | None`
- `unbound_evidence: tuple[UnboundOstfpResource, ...]`
- `unbound_evidence_truncated: bool`

**この型を使う操作 / Used by** [validate_ostfp](archive.md#validate_ostfp)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3233)

## OstfpVelocityEditReview

![OstfpVelocityEditReview · class](../figures/python/api-OstfpVelocityEditReview.svg)

~~~python
OstfpVelocityEditReview
~~~

**公開メンバー / Members**

- `document_path: str`
- `role: str`
- `reasons: tuple[str, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5778)

## OstfpVelocityEditReviewError

![OstfpVelocityEditReviewError · class](../figures/python/api-OstfpVelocityEditReviewError.svg)

~~~python
OstfpVelocityEditReviewError
~~~

**公開メンバー / Members**

- `__init__(self, reviews: tuple[OstfpVelocityEditReview, ...])`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5784) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## OstfpVelocityEditScope

![OstfpVelocityEditScope · class](../figures/python/api-OstfpVelocityEditScope.svg)

~~~python
OstfpVelocityEditScope
~~~

**公開メンバー / Members**

- `archive_identity: ArtifactIdentity`
- `package_review_required: bool`
- `reviews: tuple[OstfpVelocityEditReview, ...]`

**この型を使う操作 / Used by** [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5791)

## OstfpVisitPlaybackInspection

![OstfpVisitPlaybackInspection · class](../figures/python/api-OstfpVisitPlaybackInspection.svg)

~~~python
OstfpVisitPlaybackInspection
~~~

**公開メンバー / Members**

- `fixed_events: OstfpFixedVisitEvents`
- `score_tracks: tuple[OstfpVisitScoreTrackInspection, ...]`
- `visit_tick: int`
- `segment_index: int`
- `visit: OstfpAudioVisitInspection`
- `playback: OstfpPlaybackAtInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L508)

## OstfpVisitScoreTrackInspection

![OstfpVisitScoreTrackInspection · class](../figures/python/api-OstfpVisitScoreTrackInspection.svg)

~~~python
OstfpVisitScoreTrackInspection
~~~

**公開メンバー / Members**

- `track_id: str`
- `channel_id: str | None`
- `enabled: bool`
- `realization: _VisitRealization`
- `realization_source: Literal['part', 'plan-default']`
- `status: _VisitTrackStatus`
- `solo_selected: bool | None`
- `master_path: bool | None`
- `playing_role: str | None`
- `playing_role_source: Literal['visit-part', 'direction', 'track'] | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L419)

## package_score

![package_score · function](../figures/python/api-package_score.svg)

Create and reopen a score-only OSTFP without reserializing its Score.

~~~python
package_score(source: bytes | bytearray, limits: OstfpLimits, project_id: str, title: str) -> OstfpInspection
~~~

**呼び出し方 / Call** `package_score(source, limits, project_id, title)`

**戻り値 / Returns** `OstfpInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3051) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#open-a-score-or-project) · [実際の呼び出し / Example](../../../examples/sdk/workshop/arrange.py#L78)

## preview_ostfp_score_subtitle_addition

![preview_ostfp_score_subtitle_addition · function](../figures/python/api-preview_ostfp_score_subtitle_addition.svg)

Preview the package impact of inserting a missing Score subtitle.

~~~python
preview_ostfp_score_subtitle_addition(source: bytes | bytearray, subtitle: str, limits: OstfpLimits) -> OstfpScoreSubtitlePresenceEditPreview
~~~

**呼び出し方 / Call** `preview_ostfp_score_subtitle_addition(source, subtitle, limits)`

**戻り値 / Returns** `OstfpScoreSubtitlePresenceEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5538) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_subtitle_edit

![preview_ostfp_score_subtitle_edit · function](../figures/python/api-preview_ostfp_score_subtitle_edit.svg)

Inventory digest bindings affected by replacement of an existing Score subtitle.

~~~python
preview_ostfp_score_subtitle_edit(source: bytes | bytearray, subtitle: str, limits: OstfpLimits) -> OstfpScoreSubtitleEditPreview
~~~

**呼び出し方 / Call** `preview_ostfp_score_subtitle_edit(source, subtitle, limits)`

**戻り値 / Returns** `OstfpScoreSubtitleEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5527) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_subtitle_removal

![preview_ostfp_score_subtitle_removal · function](../figures/python/api-preview_ostfp_score_subtitle_removal.svg)

Preview the package impact of deleting an existing Score subtitle.

~~~python
preview_ostfp_score_subtitle_removal(source: bytes | bytearray, limits: OstfpLimits) -> OstfpScoreSubtitlePresenceEditPreview
~~~

**呼び出し方 / Call** `preview_ostfp_score_subtitle_removal(source, limits)`

**戻り値 / Returns** `OstfpScoreSubtitlePresenceEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5549) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## preview_ostfp_score_title_edit

![preview_ostfp_score_title_edit · function](../figures/python/api-preview_ostfp_score_title_edit.svg)

Inventory the verified native digest bindings affected by a Score title edit.

~~~python
preview_ostfp_score_title_edit(source: bytes | bytearray, title: str, limits: OstfpLimits) -> OstfpScoreTitleEditPreview
~~~

**呼び出し方 / Call** `preview_ostfp_score_title_edit(source, title, limits)`

**戻り値 / Returns** `OstfpScoreTitleEditPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5516) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L727)

## read_ostfp_document_bytes

![read_ostfp_document_bytes · function](../figures/python/api-read_ostfp_document_bytes.svg)

Read one uniquely declared Score or companion by its exact stored path and digest.

**用途**　ostfp document bytes — 指定した入力から保存済みの情報を読み取る。

~~~python
read_ostfp_document_bytes(source: bytes | bytearray, limits: OstfpLimits, path: str) -> OstfpDocumentBytes
~~~

**呼び出し方 / Call** `read_ostfp_document_bytes(source, limits, path)`

**戻り値 / Returns** `OstfpDocumentBytes`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4374) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-declared-ostfp-document)

## remove_candidate_production_host_extension

![remove_candidate_production_host_extension · function](../figures/python/api-remove_candidate_production_host_extension.svg)

Remove a uniquely identified host extension from candidate Production.

~~~python
remove_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str) -> ByteSequence
~~~

**呼び出し方 / Call** `remove_candidate_production_host_extension(source, expected, limits, namespace, version)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L6107) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L1706)

## remove_ostfp_score_subtitle

![remove_ostfp_score_subtitle · function](../figures/python/api-remove_ostfp_score_subtitle.svg)

Remove an existing Score subtitle and rebind supported OSTFP companions.

~~~python
remove_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits) -> ByteSequence
~~~

**呼び出し方 / Call** `remove_ostfp_score_subtitle(source, expected, limits)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5640) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replace_candidate_package_title_and_reissue_evidence

![replace_candidate_package_title_and_reissue_evidence · function](../figures/python/api-replace_candidate_package_title_and_reissue_evidence.svg)

Edit the candidate Manifest title and explicitly reissue embedded evidence.

~~~python
replace_candidate_package_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int)
~~~

**呼び出し方 / Call** `replace_candidate_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3460) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#candidate-ostfp-manifest-title-and-evidence)

## replace_candidate_production_host_extension

![replace_candidate_production_host_extension · function](../figures/python/api-replace_candidate_production_host_extension.svg)

Replace one existing opaque payload in candidate OSTFP without rebinding Score.

~~~python
replace_candidate_production_host_extension(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, payload: bytes) -> ByteSequence
~~~

**呼び出し方 / Call** `replace_candidate_production_host_extension(source, expected, limits, namespace, version, payload)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L6073) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L1711)

## replace_candidate_score_title

![replace_candidate_score_title · function](../figures/python/api-replace_candidate_score_title.svg)

Edit the Score title in a candidate OSTFP within the scoped metadata rewrite contract.

~~~python
replace_candidate_score_title(source: bytes | bytearray, limits: OstfpLimits, title: str)
~~~

**呼び出し方 / Call** `replace_candidate_score_title(source, limits, title)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3531) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2943)

## replace_draft_package_title_and_reissue_evidence

![replace_draft_package_title_and_reissue_evidence · function](../figures/python/api-replace_draft_package_title_and_reissue_evidence.svg)

Edit the Manifest title and explicitly reissue every embedded evidence binding.

~~~python
replace_draft_package_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int) -> dict[str, object]
~~~

**呼び出し方 / Call** `replace_draft_package_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3441) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## replace_draft_score_title_and_reissue_evidence

![replace_draft_score_title_and_reissue_evidence · function](../figures/python/api-replace_draft_score_title_and_reissue_evidence.svg)

Edit the Score title, rebind allowed companions and reissue evidence.

~~~python
replace_draft_score_title_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, title: str, new_ids: Mapping[str, str], max_document_bytes: int, *, reissue_audio_renders: bool=False) -> dict[str, object]
~~~

**呼び出し方 / Call** `replace_draft_score_title_and_reissue_evidence(source, limits, title, new_ids, max_document_bytes, reissue_audio_renders=reissue_audio_renders)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3470) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## replace_minimal_ostfp_score_title

![replace_minimal_ostfp_score_title · function](../figures/python/api-replace_minimal_ostfp_score_title.svg)

Produce a new minimal OSTFP with a changed Score title and matching Manifest digest.

~~~python
replace_minimal_ostfp_score_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits) -> ByteSequence
~~~

**呼び出し方 / Call** `replace_minimal_ostfp_score_title(source, expected, title, limits)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5610) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replace_ostfp_score_subtitle

![replace_ostfp_score_subtitle · function](../figures/python/api-replace_ostfp_score_subtitle.svg)

Replace an existing Score subtitle and rebind supported OSTFP companions.

~~~python
replace_ostfp_score_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, limits: OstfpLimits) -> ByteSequence
~~~

**呼び出し方 / Call** `replace_ostfp_score_subtitle(source, expected, subtitle, limits)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5624) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection)

## replace_ostfp_score_title

![replace_ostfp_score_title · function](../figures/python/api-replace_ostfp_score_title.svg)

Replace a Score title in OSTFP while retaining all declared local assets and bindings.

~~~python
replace_ostfp_score_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, limits: OstfpLimits) -> ByteSequence
~~~

**呼び出し方 / Call** `replace_ostfp_score_title(source, expected, title, limits)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5617) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#core-and-ostfp-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L739)

## set_candidate_score_subtitle

![set_candidate_score_subtitle · function](../figures/python/api-set_candidate_score_subtitle.svg)

Set a candidate Score subtitle, or remove it by supplying None.

~~~python
set_candidate_score_subtitle(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None)
~~~

**呼び出し方 / Call** `set_candidate_score_subtitle(source, limits, subtitle)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3537) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## set_draft_score_subtitle_and_reissue_evidence

![set_draft_score_subtitle_and_reissue_evidence · function](../figures/python/api-set_draft_score_subtitle_and_reissue_evidence.svg)

Set a draft Score subtitle, or remove it by supplying None.

~~~python
set_draft_score_subtitle_and_reissue_evidence(source: bytes | bytearray, limits: OstfpLimits, subtitle: str | None, new_ids: Mapping[str, str], max_document_bytes: int, *, reissue_audio_renders: bool=False) -> dict[str, object]
~~~

**呼び出し方 / Call** `set_draft_score_subtitle_and_reissue_evidence(source, limits, subtitle, new_ids, max_document_bytes, reissue_audio_renders=reissue_audio_renders)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3479) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## transfer_reviewed_production_host_extension

![transfer_reviewed_production_host_extension · function](../figures/python/api-transfer_reviewed_production_host_extension.svg)

Apply a host-reviewed payload from a fixed OSTFP 1.4 source to a candidate.

~~~python
transfer_reviewed_production_host_extension(source: bytes | bytearray, expected_source: ArtifactIdentity, target: bytes | bytearray, expected_target: ArtifactIdentity, limits: OstfpLimits, namespace: str, version: str, reviewed_payload: bytes) -> ByteSequence
~~~

**呼び出し方 / Call** `transfer_reviewed_production_host_extension(source, expected_source, target, expected_target, limits, namespace, version, reviewed_payload)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L6089) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L1685)

## UnboundOstfpResource

![UnboundOstfpResource · class](../figures/python/api-UnboundOstfpResource.svg)

~~~python
UnboundOstfpResource
~~~

**公開メンバー / Members**

- `document_path: str`
- `resource_kind: str`
- `resource_id: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L82)

## validate_candidate_audio_model

![validate_candidate_audio_model · function](../figures/python/api-validate_candidate_audio_model.svg)

Report Audio Model findings in a candidate OSTFP package.

**用途**　candidate audio model — 対象範囲を検査し、診断を得る。

~~~python
validate_candidate_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**呼び出し方 / Call** `validate_candidate_audio_model(source, limits)`

**戻り値 / Returns** `DraftAudioModelValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3384) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_candidate_audio_take_groups

![validate_candidate_audio_take_groups · function](../figures/python/api-validate_candidate_audio_take_groups.svg)

Report saved Production Audio Take Group selection diagnostics for a candidate OSTFP package.

**用途**　candidate audio take groups — 対象範囲を検査し、診断を得る。

~~~python
validate_candidate_audio_take_groups(source: bytes | bytearray, limits: OstfpLimits, max_checks: int=100000) -> OstfpAudioTakeGroupValidation
~~~

**呼び出し方 / Call** `validate_candidate_audio_take_groups(source, limits, max_checks)`

**戻り値 / Returns** `OstfpAudioTakeGroupValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4455) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L1047)

## validate_draft_audio_model

![validate_draft_audio_model · function](../figures/python/api-validate_draft_audio_model.svg)

Report Audio Model findings from the native package reader.

**用途**　draft audio model — 対象範囲を検査し、診断を得る。

~~~python
validate_draft_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**呼び出し方 / Call** `validate_draft_audio_model(source, limits)`

**戻り値 / Returns** `DraftAudioModelValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3379) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_ostfp

![validate_ostfp · function](../figures/python/api-validate_ostfp.svg)

Run bounded baseline package checks, retaining captured bytes when a stage fails.

**用途**　ostfp — 対象範囲を検査し、診断を得る。

~~~python
validate_ostfp(source: bytes | bytearray, limits: OstfpLimits) -> OstfpValidationReport
~~~

**呼び出し方 / Call** `validate_ostfp(source, limits)`

**戻り値 / Returns** `OstfpValidationReport`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3244) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpの段階別validator) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L535)

## validate_ostfp_audio_model

![validate_ostfp_audio_model · function](../figures/python/api-validate_ostfp_audio_model.svg)

Report supported Audio Model findings for OSTFP 5.4.

**用途**　ostfp audio model — 対象範囲を検査し、診断を得る。

~~~python
validate_ostfp_audio_model(source: bytes | bytearray, limits: OstfpLimits) -> DraftAudioModelValidation
~~~

**呼び出し方 / Call** `validate_ostfp_audio_model(source, limits)`

**戻り値 / Returns** `DraftAudioModelValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3389) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L995)

## validate_ostfp_audio_take_groups

![validate_ostfp_audio_take_groups · function](../figures/python/api-validate_ostfp_audio_take_groups.svg)

Report saved Production Audio Take Group selection diagnostics for an OSTFP package.

**用途**　ostfp audio take groups — 対象範囲を検査し、診断を得る。

~~~python
validate_ostfp_audio_take_groups(source: bytes | bytearray, limits: OstfpLimits, max_checks: int=100000) -> OstfpAudioTakeGroupValidation
~~~

**呼び出し方 / Call** `validate_ostfp_audio_take_groups(source, limits, max_checks)`

**戻り値 / Returns** `OstfpAudioTakeGroupValidation`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L4448) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L936)

## validate_ostfp_core_resource_structure

![validate_ostfp_core_resource_structure · function](../figures/python/api-validate_ostfp_core_resource_structure.svg)

Report resource structure findings at the actual Manifest Score member path.

**用途**　ostfp core resource structure — 対象範囲を検査し、診断を得る。

~~~python
validate_ostfp_core_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpCoreResourceStructureInspection
~~~

**呼び出し方 / Call** `validate_ostfp_core_resource_structure(source, limits)`

**戻り値 / Returns** `OstfpCoreResourceStructureInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3192) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpのscore資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L493)

## validate_ostfp_manifest_asset_structure

![validate_ostfp_manifest_asset_structure · function](../figures/python/api-validate_ostfp_manifest_asset_structure.svg)

Report Manifest asset and binding structure without resolving the declarations.

**用途**　ostfp manifest asset structure — 対象範囲を検査し、診断を得る。

~~~python
validate_ostfp_manifest_asset_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestAssetStructureInspection
~~~

**呼び出し方 / Call** `validate_ostfp_manifest_asset_structure(source, limits)`

**戻り値 / Returns** `OstfpManifestAssetStructureInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3143) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-manifest-140-素材束縛の構造診断) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L498)

## validate_ostfp_manifest_structure

![validate_ostfp_manifest_structure · function](../figures/python/api-validate_ostfp_manifest_structure.svg)

Report bounded Manifest 1.4.0 structure before member or resource resolution.

**用途**　ostfp manifest structure — 対象範囲を検査し、診断を得る。

~~~python
validate_ostfp_manifest_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpManifestStructureInspection
~~~

**呼び出し方 / Call** `validate_ostfp_manifest_structure(source, limits)`

**戻り値 / Returns** `OstfpManifestStructureInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3161) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfp-manifest-140の構造診断) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L499)

## validate_ostfp_resource_structure

![validate_ostfp_resource_structure · function](../figures/python/api-validate_ostfp_resource_structure.svg)

Report baseline Score and supported companion resource structure findings.

**用途**　ostfp resource structure — 対象範囲を検査し、診断を得る。

~~~python
validate_ostfp_resource_structure(source: bytes | bytearray, limits: OstfpLimits) -> OstfpResourceStructureInspection
~~~

**呼び出し方 / Call** `validate_ostfp_resource_structure(source, limits)`

**戻り値 / Returns** `OstfpResourceStructureInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L3210) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#ostfpのcoreとportable-dsp資源行の構造診断) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L769)

## write_candidate_audio_comp_selection

![write_candidate_audio_comp_selection · function](../figures/python/api-write_candidate_audio_comp_selection.svg)

Change the saved selection among existing Audio Comps in a candidate OSTFP.

**用途**　candidate audio comp selection — 指定範囲の編集結果を書き出す。

~~~python
write_candidate_audio_comp_selection(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None, *, retire_render_ids: tuple[str, ...]=(), retirement_history_id: str | None=None) -> ByteSequence
~~~

**呼び出し方 / Call** `write_candidate_audio_comp_selection(source, expected, limits, group_id, comp_id, retire_render_ids=retire_render_ids, retirement_history_id=retirement_history_id)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5865) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L1087)

## write_ostfp_audio_comp_selection

![write_ostfp_audio_comp_selection · function](../figures/python/api-write_ostfp_audio_comp_selection.svg)

Change the saved selection while retaining OSTFP 1.4.0 and Core 5.4.0.

**用途**　ostfp audio comp selection — 指定範囲の編集結果を書き出す。

~~~python
write_ostfp_audio_comp_selection(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, group_id: str, comp_id: str | None) -> ByteSequence
~~~

**呼び出し方 / Call** `write_ostfp_audio_comp_selection(source, expected, limits, group_id, comp_id)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5874) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#保存済みaudio-compの選択) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L944)

## write_ostfp_comp_output_velocities

![write_ostfp_comp_output_velocities · function](../figures/python/api-write_ostfp_comp_output_velocities.svg)

Prepare an OSTFP velocity edit restricted to the named Comp's output Notes.

**用途**　ostfp comp output velocities — 指定範囲の編集結果を書き出す。

~~~python
write_ostfp_comp_output_velocities(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange], *, candidate: bool=False) -> ByteSequence
~~~

**呼び出し方 / Call** `write_ostfp_comp_output_velocities(source, expected, limits, max_checks, group_id, comp_id, selected_note_ids, changes, candidate=candidate)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5684) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L285)

## write_ostfp_note_splits

![write_ostfp_note_splits · function](../figures/python/api-write_ostfp_note_splits.svg)

Prepare a Note split in an OSTFP 1.4 package with optional routing-only Production.

**用途**　ostfp note splits — 指定範囲の編集結果を書き出す。

~~~python
write_ostfp_note_splits(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str], *, candidate: bool=False) -> ByteSequence
~~~

**呼び出し方 / Call** `write_ostfp_note_splits(source, expected, limits, track_id, clip_id, selected_ids, proposal, new_note_ids, candidate=candidate)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5717) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L607)

## write_ostfp_note_velocities

![write_ostfp_note_velocities · function](../figures/python/api-write_ostfp_note_velocities.svg)

Write direct Score Note velocity changes with optional routing-only Production.

**用途**　ostfp note velocities — 指定範囲の編集結果を書き出す。

~~~python
write_ostfp_note_velocities(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, *, track_id: str, clip_id: str, selected_note_ids: list[str], changes: list[DraftVelocityChange], candidate: bool=False) -> ByteSequence
~~~

**呼び出し方 / Call** `write_ostfp_note_velocities(source, expected, limits, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes, candidate=candidate)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5653) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L668)

## write_ostfp_scale_additions

![write_ostfp_scale_additions · function](../figures/python/api-write_ostfp_scale_additions.svg)

Add Scales to an OSTFP 1.4 Score with optional routing-only Production.

**用途**　ostfp scale additions — 指定範囲の編集結果を書き出す。

~~~python
write_ostfp_scale_additions(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, start_tick: int, end_tick: int, proposal: bytes, *, candidate: bool=False) -> ByteSequence
~~~

**呼び出し方 / Call** `write_ostfp_scale_additions(source, expected, limits, start_tick, end_tick, proposal, candidate=candidate)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5702) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L657)

## write_ostfp_velocity_batch

![write_ostfp_velocity_batch · function](../figures/python/api-write_ostfp_velocity_batch.svg)

Prepare one baseline or candidate OSTFP output for multiple direct Clip edits.

**用途**　ostfp velocity batch — 指定範囲の編集結果を書き出す。

~~~python
write_ostfp_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, limits: OstfpLimits, edits: Sequence[DraftClipVelocityEdit], *, candidate: bool=False) -> ByteSequence
~~~

**呼び出し方 / Call** `write_ostfp_velocity_batch(source, expected, limits, edits, candidate=candidate)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_package.py#L5669) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L368)
