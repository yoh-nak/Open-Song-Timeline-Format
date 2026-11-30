# Python · Discover tools and propose edits

ツールを発見し、編集を提案する。

[言語別索引 / Index](README.md)

## DRAFT_VST3_TOOL_DISCOVERY_ID

![DRAFT_VST3_TOOL_DISCOVERY_ID · value](../figures/python/api-DRAFT_VST3_TOOL_DISCOVERY_ID.svg)

~~~python
DRAFT_VST3_TOOL_DISCOVERY_ID = '20fda269-4a56-44e5-9749-5ef691965433'
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftClipVelocityEdit

![DraftClipVelocityEdit · class](../figures/python/api-DraftClipVelocityEdit.svg)

~~~python
DraftClipVelocityEdit
~~~

**公開メンバー / Members**

- `track_id: str`
- `clip_id: str`
- `selected_note_ids: Sequence[str]`
- `changes: Sequence[DraftVelocityChange]`

**この型を使う操作 / Used by** [plan_draft_velocity_clip_edits](tools.md#plan_draft_velocity_clip_edits) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch) · [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L22)

## DraftCoreNoteSplitOutput

![DraftCoreNoteSplitOutput · class](../figures/python/api-DraftCoreNoteSplitOutput.svg)

~~~python
DraftCoreNoteSplitOutput
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `output: ByteSequence`
- `inspection: CoreInspection`

**この型を使う操作 / Used by** [write_draft_core_note_splits](tools.md#write_draft_core_note_splits)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L14)

## DraftCoreVelocityOutput

![DraftCoreVelocityOutput · class](../figures/python/api-DraftCoreVelocityOutput.svg)

~~~python
DraftCoreVelocityOutput
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `output: ByteSequence`
- `inspection: CoreInspection`

**この型を使う操作 / Used by** [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L50)

## DraftOstfpScaleHost

![DraftOstfpScaleHost · class](../figures/python/api-DraftOstfpScaleHost.svg)

Own one project's edit state. The caller owns durable storage.

~~~python
DraftOstfpScaleHost
~~~

**公開メンバー / Members**

- `__init__(self, source: bytes, limits: OstfpLimits, *, candidate: bool=False)`
- `snapshot(self) -> DraftOstfpScaleSnapshot`
- `select(self, start_tick: int, end_tick: int) -> DraftOstfpScaleSelection`
- `stage(self, selection: DraftOstfpScaleSelection, proposal: bytes) -> _Transaction`
- `commit(self, transaction: object) -> DraftOstfpScaleSnapshot`
- `discard(self, transaction: object) -> bool`
- `undo(self) -> DraftOstfpScaleSnapshot`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![DraftOstfpScaleHost.snapshot](../figures/python/api-DraftOstfpScaleHost.snapshot.svg)
![DraftOstfpScaleHost.select](../figures/python/api-DraftOstfpScaleHost.select.svg)
![DraftOstfpScaleHost.stage](../figures/python/api-DraftOstfpScaleHost.stage.svg)
![DraftOstfpScaleHost.commit](../figures/python/api-DraftOstfpScaleHost.commit.svg)
![DraftOstfpScaleHost.discard](../figures/python/api-DraftOstfpScaleHost.discard.svg)
![DraftOstfpScaleHost.undo](../figures/python/api-DraftOstfpScaleHost.undo.svg)

</details>

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L29) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing)

## DraftOstfpScaleSelection

![DraftOstfpScaleSelection · class](../figures/python/api-DraftOstfpScaleSelection.svg)

~~~python
DraftOstfpScaleSelection
~~~

**公開メンバー / Members**

- `revision: int`
- `context: DraftScaleContext`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L20)

## DraftOstfpScaleSnapshot

![DraftOstfpScaleSnapshot · class](../figures/python/api-DraftOstfpScaleSnapshot.svg)

~~~python
DraftOstfpScaleSnapshot
~~~

**公開メンバー / Members**

- `revision: int`
- `archive: ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L14)

## DraftScaleContext

![DraftScaleContext · class](../figures/python/api-DraftScaleContext.svg)

~~~python
DraftScaleContext
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `ppq: int`
- `start_tick: int`
- `end_tick: int`
- `chords: tuple[dict, ...]`
- `scales: tuple[dict, ...]`

**この型を使う操作 / Used by** [encode_draft_scale_context](tools.md#encode_draft_scale_context) · [read_draft_scale_context](tools.md#read_draft_scale_context)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L20)

## DraftVelocityChange

![DraftVelocityChange · class](../figures/python/api-DraftVelocityChange.svg)

~~~python
DraftVelocityChange
~~~

**公開メンバー / Members**

- `note_id: str`
- `before: int | None`
- `after: int`

**この型を使う操作 / Used by** [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) · [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) · [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L15) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encode_draft_scale_context

![encode_draft_scale_context · function](../figures/python/api-encode_draft_scale_context.svg)

Encode only the public revision 1 request fields for IScaleProposal.

~~~python
encode_draft_scale_context(context: DraftScaleContext) -> bytes
~~~

**呼び出し方 / Call** `encode_draft_scale_context(context)`

**戻り値 / Returns** `bytes`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L59) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L470)

## encode_draft_tool_proposal_request

![encode_draft_tool_proposal_request · function](../figures/python/api-encode_draft_tool_proposal_request.svg)

Encode an agreed operation with the caller's original JSON input bytes.

~~~python
encode_draft_tool_proposal_request(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str], operation: str, input_json: bytes) -> bytes
~~~

**呼び出し方 / Call** `encode_draft_tool_proposal_request(host, tool, target, features, operation, input_json)`

**戻り値 / Returns** `bytes`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L50) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L51)

## inspect_draft_core_comp_note_links

![inspect_draft_core_comp_note_links · function](../figures/python/api-inspect_draft_core_comp_note_links.svg)

Read the selected Comp's declared source-to-output Note links in order.

**用途**　draft core comp note links — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_draft_core_comp_note_links(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str) -> dict
~~~

**呼び出し方 / Call** `inspect_draft_core_comp_note_links(source, max_byte_length, max_checks, group_id, comp_id)`

**戻り値 / Returns** `dict`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L73) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L312)

## negotiate_draft_tool

![negotiate_draft_tool · function](../figures/python/api-negotiate_draft_tool.svg)

Select the highest shared revision and eligible operations in declaration order.

~~~python
negotiate_draft_tool(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str]) -> ToolAgreement | None
~~~

**呼び出し方 / Call** `negotiate_draft_tool(host, tool, target, features)`

**戻り値 / Returns** `ToolAgreement | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L87) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L499)

## parse_draft_note_splits

![parse_draft_note_splits · function](../figures/python/api-parse_draft_note_splits.svg)

Check proposed strokes against host-owned selected Note intervals.

~~~python
parse_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `parse_draft_note_splits(source, selected_notes)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L455) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L124)

## parse_draft_scale_additions

![parse_draft_scale_additions · function](../figures/python/api-parse_draft_scale_additions.svg)

Validate a bounded add-only payload before host staging.

~~~python
parse_draft_scale_additions(source: bytes, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `parse_draft_scale_additions(source, start_tick, end_tick)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L138) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L440)

## parse_draft_tool_description

![parse_draft_tool_description · function](../figures/python/api-parse_draft_tool_description.svg)

Decode the bounded UTF-8 descriptor before attempting negotiation.

~~~python
parse_draft_tool_description(source: bytes) -> ToolCapabilities
~~~

**呼び出し方 / Call** `parse_draft_tool_description(source)`

**戻り値 / Returns** `ToolCapabilities`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L494)

## parse_draft_tool_proposal_request

![parse_draft_tool_proposal_request · function](../figures/python/api-parse_draft_tool_proposal_request.svg)

Validate the common request envelope. Operation adapters validate input.

~~~python
parse_draft_tool_proposal_request(source: bytes) -> ToolProposalRequest
~~~

**呼び出し方 / Call** `parse_draft_tool_proposal_request(source)`

**戻り値 / Returns** `ToolProposalRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L36) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L54)

## parse_draft_velocity_changes

![parse_draft_velocity_changes · function](../figures/python/api-parse_draft_velocity_changes.svg)

Decode only the proposed changes. Selection and project identity belong to the host.

~~~python
parse_draft_velocity_changes(source: bytes) -> tuple[DraftVelocityChange, ...]
~~~

**呼び出し方 / Call** `parse_draft_velocity_changes(source)`

**戻り値 / Returns** `tuple[DraftVelocityChange, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L317) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L518)

## plan_draft_velocity_clip_edits

![plan_draft_velocity_clip_edits · function](../figures/python/api-plan_draft_velocity_clip_edits.svg)

Bind validated host-owned candidates to explicit direct Score destinations.

~~~python
plan_draft_velocity_clip_edits(candidates: Sequence[Mapping[str, object]], targets: Sequence[Mapping[str, object]], proposals: Sequence[Mapping[str, object]]) -> tuple[DraftClipVelocityEdit, ...]
~~~

**呼び出し方 / Call** `plan_draft_velocity_clip_edits(candidates, targets, proposals)`

**戻り値 / Returns** `tuple[DraftClipVelocityEdit, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L207) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L162)

## read_draft_scale_context

![read_draft_scale_context · function](../figures/python/api-read_draft_scale_context.svg)

Read intersecting Core harmony placements in their authored order.

**用途**　draft scale context — 指定した入力から保存済みの情報を読み取る。

~~~python
read_draft_scale_context(source: bytes, max_byte_length: int, start_tick: int, end_tick: int) -> DraftScaleContext
~~~

**呼び出し方 / Call** `read_draft_scale_context(source, max_byte_length, start_tick, end_tick)`

**戻り値 / Returns** `DraftScaleContext`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L29) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L468)

## resolve_draft_core_comp_output_notes

![resolve_draft_core_comp_output_notes · function](../figures/python/api-resolve_draft_core_comp_output_notes.svg)

Locate explicitly selected Notes in the chosen Comp's authored output Clips.

**用途**　draft core comp output notes — 参照先を特定する。

~~~python
resolve_draft_core_comp_output_notes(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_core_comp_output_notes(source, max_byte_length, max_checks, group_id, comp_id, note_ids)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L83) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L262)

## resolve_draft_core_velocity_comp_spans

![resolve_draft_core_velocity_comp_spans · function](../figures/python/api-resolve_draft_core_velocity_comp_spans.svg)

Validate Core Take Groups before looking up a host-selected Comp.

**用途**　draft core velocity comp spans — 参照先を特定する。

~~~python
resolve_draft_core_velocity_comp_spans(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_core_velocity_comp_spans(source, max_byte_length, max_checks, group_id, comp_id, start_tick, end_tick)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L64) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L229)

## resolve_draft_velocity_comp_spans

![resolve_draft_velocity_comp_spans · function](../figures/python/api-resolve_draft_velocity_comp_spans.svg)

Project the host-selected Core Comp region list to editable ownership spans.

**用途**　draft velocity comp spans — 参照先を特定する。

~~~python
resolve_draft_velocity_comp_spans(track_id: str, regions: Sequence[Mapping[str, object]], start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_velocity_comp_spans(track_id, regions, start_tick, end_tick)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L150) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L215)

## resolve_draft_velocity_owner_notes

![resolve_draft_velocity_owner_notes · function](../figures/python/api-resolve_draft_velocity_owner_notes.svg)

Resolve Note candidates for each adopted ownership interval.

**用途**　draft velocity owner notes — 参照先を特定する。

~~~python
resolve_draft_velocity_owner_notes(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]], owners: Sequence[Mapping[str, object]], default_velocity: int) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_velocity_owner_notes(start_tick, end_tick, spans, owners, default_velocity)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L240) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L155)

## resolve_draft_velocity_owner_spans

![resolve_draft_velocity_owner_spans · function](../figures/python/api-resolve_draft_velocity_owner_spans.svg)

Partition an edit range using the host's adopted Take/Clip ownership.

**用途**　draft velocity owner spans — 参照先を特定する。

~~~python
resolve_draft_velocity_owner_spans(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_velocity_owner_spans(start_tick, end_tick, spans)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L173) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L148)

## resolve_draft_velocity_scope

![resolve_draft_velocity_scope · function](../figures/python/api-resolve_draft_velocity_scope.svg)

Resolve a host-supplied range in the active Take while preserving missing velocities.

**用途**　draft velocity scope — 参照先を特定する。

~~~python
resolve_draft_velocity_scope(notes: Sequence[Mapping[str, object]], start_tick: int, end_tick: int, default_velocity: int, selected_note_ids: Sequence[str] | None=None) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_velocity_scope(notes, start_tick, end_tick, default_velocity, selected_note_ids)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L291) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L151)

## resolve_draft_velocity_target_range

![resolve_draft_velocity_target_range · function](../figures/python/api-resolve_draft_velocity_target_range.svg)

Resolve a Core Chord or Section by ID in Score ticks.

**用途**　draft velocity target range — 参照先を特定する。

~~~python
resolve_draft_velocity_target_range(source: bytes, max_byte_length: int, kind: str, identifier: str, bounds: tuple[int, int] | None=None) -> dict[str, int] | None
~~~

**呼び出し方 / Call** `resolve_draft_velocity_target_range(source, max_byte_length, kind, identifier, bounds)`

**戻り値 / Returns** `dict[str, int] | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L260) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L184)

## stage_draft_note_splits

![stage_draft_note_splits · function](../figures/python/api-stage_draft_note_splits.svg)

Assign host-provided IDs to a proposal at the same project revision.

**用途**　draft note splits — 編集候補を準備する。

~~~python
stage_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]], expected_revision: int, current_revision: int, reserved_ids: Sequence[str], new_note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `stage_draft_note_splits(source, selected_notes, expected_revision, current_revision, reserved_ids, new_note_ids)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L426) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L125)

## stage_draft_scale_additions

![stage_draft_scale_additions · function](../figures/python/api-stage_draft_scale_additions.svg)

Stage additions against the host's current revision and existing Scale placements.

**用途**　draft scale additions — 編集候補を準備する。

~~~python
stage_draft_scale_additions(source: bytes, start_tick: int, end_tick: int, expected_revision: int, current_revision: int, existing: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `stage_draft_scale_additions(source, start_tick, end_tick, expected_revision, current_revision, existing)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L97) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L447)

## ToolAgreement

![ToolAgreement · class](../figures/python/api-ToolAgreement.svg)

~~~python
ToolAgreement
~~~

**公開メンバー / Members**

- `revision: int`
- `operations: list[str]`

**この型を使う操作 / Used by** [negotiate_draft_tool](tools.md#negotiate_draft_tool)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L24)

## ToolCapabilities

![ToolCapabilities · class](../figures/python/api-ToolCapabilities.svg)

~~~python
ToolCapabilities
~~~

**公開メンバー / Members**

- `revisions: Sequence[int]`
- `operations: Sequence[ToolOperation]`

**この型を使う操作 / Used by** [encode_draft_tool_proposal_request](tools.md#encode_draft_tool_proposal_request) · [negotiate_draft_tool](tools.md#negotiate_draft_tool) · [parse_draft_tool_description](tools.md#parse_draft_tool_description)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L19)

## ToolOperation

![ToolOperation · class](../figures/python/api-ToolOperation.svg)

~~~python
ToolOperation
~~~

**公開メンバー / Members**

- `operation: str`
- `target: str`
- `requiredHostFeatures: Sequence[str]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L13)

## ToolProposalRequest

![ToolProposalRequest · class](../figures/python/api-ToolProposalRequest.svg)

~~~python
ToolProposalRequest
~~~

**公開メンバー / Members**

- `revision: int`
- `operation: str`
- `target: str`
- `input: object`

**この型を使う操作 / Used by** [parse_draft_tool_proposal_request](tools.md#parse_draft_tool_proposal_request)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L29)

## write_draft_core_comp_output_velocities

![write_draft_core_comp_output_velocities · function](../figures/python/api-write_draft_core_comp_output_velocities.svg)

Prepare a velocity-only edit to the explicitly selected Comp's authored outputs.

**用途**　draft core comp output velocities — 指定範囲の編集結果を書き出す。

~~~python
write_draft_core_comp_output_velocities(source: bytes, expected: ArtifactIdentity, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**呼び出し方 / Call** `write_draft_core_comp_output_velocities(source, expected, max_byte_length, max_checks, group_id, comp_id, selected_note_ids, changes)`

**戻り値 / Returns** `DraftCoreVelocityOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L110) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L240)

## write_draft_core_note_splits

![write_draft_core_note_splits · function](../figures/python/api-write_draft_core_note_splits.svg)

Prepare an edit to direct Notes in a baseline or native Core Score.

**用途**　draft core note splits — 指定範囲の編集結果を書き出す。

~~~python
write_draft_core_note_splits(source: bytes, expected: ArtifactIdentity, max_byte_length: int, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str]) -> DraftCoreNoteSplitOutput
~~~

**呼び出し方 / Call** `write_draft_core_note_splits(source, expected, max_byte_length, track_id, clip_id, selected_ids, proposal, new_note_ids)`

**戻り値 / Returns** `DraftCoreNoteSplitOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L77)

## write_draft_core_note_velocities

![write_draft_core_note_velocities · function](../figures/python/api-write_draft_core_note_velocities.svg)

Prepare standalone Core output for selected notes directly owned by a Clip.

**用途**　draft core note velocities — 指定範囲の編集結果を書き出す。

~~~python
write_draft_core_note_velocities(source: bytes | bytearray, max_byte_length: int, *, track_id: str, clip_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**呼び出し方 / Call** `write_draft_core_note_velocities(source, max_byte_length, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes)`

**戻り値 / Returns** `DraftCoreVelocityOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L336) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L528)

## write_draft_core_scale_additions

![write_draft_core_scale_additions · function](../figures/python/api-write_draft_core_scale_additions.svg)

Build a standalone Score with only the selected Scale array extended.

**用途**　draft core scale additions — 指定範囲の編集結果を書き出す。

~~~python
write_draft_core_scale_additions(source: bytes, expected_identity: ArtifactIdentity, max_byte_length: int, start_tick: int, end_tick: int, proposal: bytes) -> DraftCoreScaleOutput
~~~

**呼び出し方 / Call** `write_draft_core_scale_additions(source, expected_identity, max_byte_length, start_tick, end_tick, proposal)`

**戻り値 / Returns** `DraftCoreScaleOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L70) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L482)

## write_draft_core_velocity_batch

![write_draft_core_velocity_batch · function](../figures/python/api-write_draft_core_velocity_batch.svg)

Prepare one candidate for distinct direct Clip owners on a pinned Score.

**用途**　draft core velocity batch — 指定範囲の編集結果を書き出す。

~~~python
write_draft_core_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int, edits: Sequence[DraftClipVelocityEdit]) -> DraftCoreVelocityOutput
~~~

**呼び出し方 / Call** `write_draft_core_velocity_batch(source, expected, max_byte_length, edits)`

**戻り値 / Returns** `DraftCoreVelocityOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L29) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L345)
