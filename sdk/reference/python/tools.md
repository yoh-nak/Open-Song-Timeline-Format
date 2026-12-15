# Python · Discover tools and propose edits

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/python/tools.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/python/tools.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/python/tools.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/python/tools.md)

ツールを発見し、編集を提案する。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [check_draft_tool_parameter_proposal](#check_draft_tool_parameter_proposal) | パラメーター変更案の権限、値、時刻を適用前に検査したい | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DRAFT_VST3_TOOL_DISCOVERY_ID](#draft_vst3_tool_discovery_id) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [DraftClipVelocityEdit](#draftclipvelocityedit) | 複数クリップにまたがる強弱の変更をまとめて適用したい | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [DraftCoreNoteSplitOutput](#draftcorenotesplitoutput) | ノート分割を保存する前に、元の単体譜面と編集後の譜面を比較したい | 分割前の原本、分割後の出力、読み直した検査結果を参照できる。 |
| [DraftCoreVelocityOutput](#draftcorevelocityoutput) | 強弱を変えた単体譜面を保存する前に変更結果を確認したい | 原本と更新後のバイト、および更新後の譜面の検査結果を参照できる。 |
| [DraftGlobalMixBatchPreview](#draftglobalmixbatchpreview) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [DraftGlobalMixInventory](#draftglobalmixinventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [DraftGlobalMixParameterQuery](#draftglobalmixparameterquery) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftGlobalMixParameterSelection](#draftglobalmixparameterselection) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftOstfpScaleHost](#draftostfpscalehost) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpScaleSelection](#draftostfpscaleselection) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpScaleSnapshot](#draftostfpscalesnapshot) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftScaleContext](#draftscalecontext) | 選択した小節のコードとスケールをツールへ渡したい | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [DraftToolParameter](#drafttoolparameter) | 許可されたプラグインの設定を、型や単位を確認して表示したい | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterBlock](#drafttoolparameterblock) | パラメーター変更案の権限、値、時刻を適用前に検査したい | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftToolParameterCatalog](#drafttoolparametercatalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterDecision](#drafttoolparameterdecision) | パラメーター変更案の権限、値、時刻を適用前に検査したい | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftVelocityChange](#draftvelocitychange) | ツールの強弱案がどのノートを変えるか確認したい | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [encode_draft_scale_context](#encode_draft_scale_context) | 選択した小節のコードとスケールをツールへ渡したい | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [encode_draft_tool_proposal_request](#encode_draft_tool_proposal_request) | 異なるツールへ同じ契約で編集案を依頼したい | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [inspect_draft_core_comp_note_links](#inspect_draft_core_comp_note_links) | Compのどの出力ノートが元テイクのノートに由来するか追いたい | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [negotiate_draft_tool](#negotiate_draft_tool) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [parse_draft_global_mix_inventory](#parse_draft_global_mix_inventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [parse_draft_note_splits](#parse_draft_note_splits) | 長い1音を複数の打点に変える提案を受け取りたい | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [parse_draft_scale_additions](#parse_draft_scale_additions) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [parse_draft_tool_description](#parse_draft_tool_description) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [parse_draft_tool_parameter_catalog](#parse_draft_tool_parameter_catalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [parse_draft_tool_proposal_request](#parse_draft_tool_proposal_request) | 異なるツールへ同じ契約で編集案を依頼したい | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [parse_draft_velocity_changes](#parse_draft_velocity_changes) | ツールの強弱案がどのノートを変えるか確認したい | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [plan_draft_velocity_clip_edits](#plan_draft_velocity_clip_edits) | 複数クリップにまたがる強弱の変更をまとめて適用したい | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [preview_draft_global_mix_batch](#preview_draft_global_mix_batch) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [ProjectSyncClient](#projectsyncclient) | Toolの裏側のビューを更新しながら遅延した応答を破棄したい | 最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。 |
| [ProjectSyncHost](#projectsynchost) | 同じ曲を開いている複数のToolへ確定済みの編集を知らせたい | 購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。 |
| [ProjectSyncSnapshot](#projectsyncsnapshot) | 表示範囲外の和声などを同じ改訂で読み直したい | 購読IDと改訂に結び付いた読み取り専用のビューを得る。 |
| [read_draft_scale_context](#read_draft_scale_context) | 選択した小節のコードとスケールをツールへ渡したい | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [resolve_draft_core_comp_output_notes](#resolve_draft_core_comp_output_notes) | Compのどの出力ノートが元テイクのノートに由来するか追いたい | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [resolve_draft_core_velocity_comp_spans](#resolve_draft_core_velocity_comp_spans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolve_draft_velocity_comp_spans](#resolve_draft_velocity_comp_spans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolve_draft_velocity_owner_notes](#resolve_draft_velocity_owner_notes) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolve_draft_velocity_owner_spans](#resolve_draft_velocity_owner_spans) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolve_draft_velocity_scope](#resolve_draft_velocity_scope) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [resolve_draft_velocity_target_range](#resolve_draft_velocity_target_range) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [select_draft_global_mix_parameters](#select_draft_global_mix_parameters) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [stage_draft_note_splits](#stage_draft_note_splits) | ノートの分割案にIDを割り当て、確定前に競合を確認したい | 元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。 |
| [stage_draft_scale_additions](#stage_draft_scale_additions) | 既存スケールや別の編集と衝突しないことを確認してから追加したい | 改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。 |
| [ToolAgreement](#toolagreement) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolCapabilities](#toolcapabilities) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolOperation](#tooloperation) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolProposalRequest](#toolproposalrequest) | 異なるツールへ同じ契約で編集案を依頼したい | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [write_draft_core_comp_output_velocities](#write_draft_core_comp_output_velocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [write_draft_core_note_splits](#write_draft_core_note_splits) | 単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい | 指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。 |
| [write_draft_core_note_velocities](#write_draft_core_note_velocities) | 単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい | 指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。 |
| [write_draft_core_scale_additions](#write_draft_core_scale_additions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [write_draft_core_velocity_batch](#write_draft_core_velocity_batch) | 複数クリップにまたがる強弱の変更をまとめて適用したい | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |

## check_draft_tool_parameter_proposal

**使う場面 / When to use**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの / Outcome**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Check an immediate or block-scoped proposal before confirmation and native dispatch.

~~~python
check_draft_tool_parameter_proposal(catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block: DraftToolParameterBlock | None=None) -> DraftToolParameterDecision
~~~

**呼び出し方 / Call** `check_draft_tool_parameter_proposal(catalog, request, block)`

**戻り値 / Returns** `DraftToolParameterDecision`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L45) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/block_automation_host.py#L108)

## DRAFT_VST3_TOOL_DISCOVERY_ID

**使う場面 / When to use**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの / Outcome**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~python
DRAFT_VST3_TOOL_DISCOVERY_ID = '20fda269-4a56-44e5-9749-5ef691965433'
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftClipVelocityEdit

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
DraftClipVelocityEdit
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `selected_note_ids: Sequence[str]` | — |
| `changes: Sequence[DraftVelocityChange]` | — |

**この型を使う操作 / Used by** [plan_draft_velocity_clip_edits](tools.md#plan_draft_velocity_clip_edits) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch) · [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L22)

## DraftCoreNoteSplitOutput

**使う場面 / When to use**　ノート分割を保存する前に、元の単体譜面と編集後の譜面を比較したい。

**得られるもの / Outcome**　分割前の原本、分割後の出力、読み直した検査結果を参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
DraftCoreNoteSplitOutput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |

**この型を使う操作 / Used by** [write_draft_core_note_splits](tools.md#write_draft_core_note_splits)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L14)

## DraftCoreVelocityOutput

**使う場面 / When to use**　強弱を変えた単体譜面を保存する前に変更結果を確認したい。

**得られるもの / Outcome**　原本と更新後のバイト、および更新後の譜面の検査結果を参照できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~python
DraftCoreVelocityOutput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |

**この型を使う操作 / Used by** [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L50)

## DraftGlobalMixBatchPreview

**使う場面 / When to use**　複数機器に対する変更案を確定前に確かめたい。

**得られるもの / Outcome**　改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Read-only decision for one mix batch plus the individual target results.

~~~python
DraftGlobalMixBatchPreview
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `status: Literal['checked', 'unchanged', 'rejected', 'invalid-proposal', 'wrong-target', 'stale']` | — |
| `projectRevision: NotRequired[int]` | — |
| `targets: NotRequired[list[_TargetPreview]]` | — |

**この型を使う操作 / Used by** [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L28)

## DraftGlobalMixInventory

**使う場面 / When to use**　ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい。

**得られるもの / Outcome**　一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

One host-authorized mix snapshot at a single project revision.

~~~python
DraftGlobalMixInventory
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: Literal[1]` | — |
| `projectId: str` | — |
| `projectRevision: int` | — |
| `tracks: list[_Track]` | — |
| `routingGraph: _RoutingGraph` | — |

**この型を使う操作 / Used by** [parse_draft_global_mix_inventory](tools.md#parse_draft_global_mix_inventory) · [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch) · [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L86) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-global-mix-inventory)

## DraftGlobalMixParameterQuery

**使う場面 / When to use**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの / Outcome**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Exact-match filters over host-declared facts and authorized Parameter Catalogs.

~~~python
DraftGlobalMixParameterQuery
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `trackId: str` | — |
| `trackType: _TrackType` | — |
| `roleId: str` | — |
| `routesToTrackId: str` | — |
| `instanceId: str` | — |
| `format: str` | — |
| `pluginId: str` | — |
| `pluginKind: Literal['effect', 'instrument', 'unknown']` | — |
| `manufacturer: str` | — |
| `productName: str` | — |
| `semanticId: str` | — |
| `semanticSource: Literal['vendor', 'adapter', 'host']` | — |
| `parameterType: Literal['number', 'boolean', 'choice']` | — |
| `unit: str` | — |
| `writableOnly: bool` | — |

**この型を使う操作 / Used by** [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L261)

## DraftGlobalMixParameterSelection

**使う場面 / When to use**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの / Outcome**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Selected parameter identities bound to one project revision and each instance's catalog revision.

~~~python
DraftGlobalMixParameterSelection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `projectId: str` | — |
| `projectRevision: int` | — |
| `targets: list[_ParameterTarget]` | — |

**この型を使う操作 / Used by** [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L290)

## DraftOstfpScaleHost

**使う場面 / When to use**　選択範囲のスケール編集をホストの確定・Undoに結び付けたい。

**得られるもの / Outcome**　選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools) · [OSTFP](../../../docs/OVERVIEW.md#project)

Own one project's edit state. The caller owns durable storage.

~~~python
DraftOstfpScaleHost
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, source: bytes, limits: OstfpLimits, *, candidate: bool=False)` | — |
| `snapshot(self) -> DraftOstfpScaleSnapshot` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 |
| `select(self, start_tick: int, end_tick: int) -> DraftOstfpScaleSelection` | 操作対象を選び、その時点の状態に結び付いた選択を取得する。 |
| `stage(self, selection: DraftOstfpScaleSelection, proposal: bytes) -> _Transaction` | 選択に対する提案を検査し、確定前の編集トランザクションを作る。 |
| `commit(self, transaction: object) -> DraftOstfpScaleSnapshot` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 |
| `discard(self, transaction: object) -> bool` | 確定前の編集案を取り下げる。 |
| `undo(self) -> DraftOstfpScaleSnapshot` | 確定した直前の編集を取り消して復元後の状態を得る。 |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L29) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing)

## DraftOstfpScaleSelection

**使う場面 / When to use**　選択範囲のスケール編集をホストの確定・Undoに結び付けたい。

**得られるもの / Outcome**　選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftOstfpScaleSelection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: int` | — |
| `context: DraftScaleContext` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L20)

## DraftOstfpScaleSnapshot

**使う場面 / When to use**　選択範囲のスケール編集をホストの確定・Undoに結び付けたい。

**得られるもの / Outcome**　選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
DraftOstfpScaleSnapshot
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: int` | — |
| `archive: ByteSequence` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L14)

## DraftScaleContext

**使う場面 / When to use**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの / Outcome**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~python
DraftScaleContext
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `ppq: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `chords: tuple[dict, ...]` | — |
| `scales: tuple[dict, ...]` | — |

**この型を使う操作 / Used by** [encode_draft_scale_context](tools.md#encode_draft_scale_context) · [read_draft_scale_context](tools.md#read_draft_scale_context)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L20)

## DraftToolParameter

**使う場面 / When to use**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの / Outcome**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

A parameter exposed by a host's current read grant.

~~~python
DraftToolParameter = _Number | _Boolean | _Choice
~~~

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L62)

## DraftToolParameterBlock

**使う場面 / When to use**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの / Outcome**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

An automation block issued by the host, with a positive uint32 frame count.

~~~python
DraftToolParameterBlock
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `frameCount: int` | — |
| `linearParameterIds: NotRequired[list[str]]` | — |

**この型を使う操作 / Used by** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L11) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolParameterCatalog

**使う場面 / When to use**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの / Outcome**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

A typed snapshot for one open project, plug-in instance and catalog revision.

~~~python
DraftToolParameterCatalog
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: Literal[1]` | — |
| `projectId: str` | — |
| `instanceId: str` | — |
| `projectRevision: int` | — |
| `catalogRevision: int` | — |
| `plugin: _Plugin` | — |
| `parameters: list[DraftToolParameter]` | — |

**この型を使う操作 / Used by** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) · [parse_draft_tool_parameter_catalog](tools.md#parse_draft_tool_parameter_catalog)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L70) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## DraftToolParameterDecision

**使う場面 / When to use**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの / Outcome**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

The decision for a typed proposal before confirmation and native dispatch.

~~~python
DraftToolParameterDecision = Literal['checked', 'unchanged', 'invalid-proposal', 'wrong-target', 'denied', 'stale', 'catalog-changed', 'invalid-value', 'stale-block', 'invalid-point']
~~~

**この型を使う操作 / Used by** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L19) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftVelocityChange

**使う場面 / When to use**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの / Outcome**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~python
DraftVelocityChange
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `note_id: str` | — |
| `before: int \| None` | — |
| `after: int` | — |

**この型を使う操作 / Used by** [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) · [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) · [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L15) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encode_draft_scale_context

**使う場面 / When to use**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの / Outcome**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Encode only the public revision 1 request fields for IScaleProposal.

~~~python
encode_draft_scale_context(context: DraftScaleContext) -> bytes
~~~

**呼び出し方 / Call** `encode_draft_scale_context(context)`

**戻り値 / Returns** `bytes`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L59) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L38)

## encode_draft_tool_proposal_request

**使う場面 / When to use**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの / Outcome**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Encode an agreed operation with the caller's original JSON input bytes.

~~~python
encode_draft_tool_proposal_request(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str], operation: str, input_json: bytes) -> bytes
~~~

**呼び出し方 / Call** `encode_draft_tool_proposal_request(host, tool, target, features, operation, input_json)`

**戻り値 / Returns** `bytes`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L50) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_au_parameter_tree.py#L347)

## inspect_draft_core_comp_note_links

**使う場面 / When to use**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの / Outcome**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Read the selected Comp's declared source-to-output Note links in order.

~~~python
inspect_draft_core_comp_note_links(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str) -> dict
~~~

**呼び出し方 / Call** `inspect_draft_core_comp_note_links(source, max_byte_length, max_checks, group_id, comp_id)`

**戻り値 / Returns** `dict`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L73) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L312)

## negotiate_draft_tool

**使う場面 / When to use**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの / Outcome**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Select the highest shared revision and eligible operations in declaration order.

~~~python
negotiate_draft_tool(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str]) -> ToolAgreement | None
~~~

**呼び出し方 / Call** `negotiate_draft_tool(host, tool, target, features)`

**戻り値 / Returns** `ToolAgreement | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L87) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_parameter_pipe.py#L72)

## parse_draft_global_mix_inventory

**使う場面 / When to use**　ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい。

**得られるもの / Outcome**　一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Validate an inventory payload from the local pipe or MCP before selecting tracks or devices.

~~~python
parse_draft_global_mix_inventory(source: bytes) -> DraftGlobalMixInventory
~~~

**呼び出し方 / Call** `parse_draft_global_mix_inventory(source)`

**戻り値 / Returns** `DraftGlobalMixInventory`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L247) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-global-mix-inventory) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_parameter_mcp.py#L278)

## parse_draft_note_splits

**使う場面 / When to use**　長い1音を複数の打点に変える提案を受け取りたい。

**得られるもの / Outcome**　元ノートに対応する分割片の開始・終了と強さを読み取れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Check proposed strokes against host-owned selected Note intervals.

~~~python
parse_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `parse_draft_note_splits(source, selected_notes)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L455) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.py#L125)

## parse_draft_scale_additions

**使う場面 / When to use**　受け取ったスケール案が、選択小節のどこに配置されるか確認したい。

**得られるもの / Outcome**　追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Validate a bounded add-only payload before host staging.

~~~python
parse_draft_scale_additions(source: bytes, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `parse_draft_scale_additions(source, start_tick, end_tick)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L138) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L47)

## parse_draft_tool_description

**使う場面 / When to use**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの / Outcome**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Decode the bounded UTF-8 descriptor before attempting negotiation.

~~~python
parse_draft_tool_description(source: bytes) -> ToolCapabilities
~~~

**呼び出し方 / Call** `parse_draft_tool_description(source)`

**戻り値 / Returns** `ToolCapabilities`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_native_velocity_edit.py#L44)

## parse_draft_tool_parameter_catalog

**使う場面 / When to use**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの / Outcome**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Read a bounded draft parameter catalog and validate values against declared domains.

~~~python
parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog
~~~

**呼び出し方 / Call** `parse_draft_tool_parameter_catalog(source)`

**戻り値 / Returns** `DraftToolParameterCatalog`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L172) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_au_mixer.py#L171)

## parse_draft_tool_proposal_request

**使う場面 / When to use**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの / Outcome**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Validate the common request envelope. Operation adapters validate input.

~~~python
parse_draft_tool_proposal_request(source: bytes) -> ToolProposalRequest
~~~

**呼び出し方 / Call** `parse_draft_tool_proposal_request(source)`

**戻り値 / Returns** `ToolProposalRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L36) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/block_automation_host.py#L116)

## parse_draft_velocity_changes

**使う場面 / When to use**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの / Outcome**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Decode only the proposed changes. Selection and project identity belong to the host.

~~~python
parse_draft_velocity_changes(source: bytes) -> tuple[DraftVelocityChange, ...]
~~~

**呼び出し方 / Call** `parse_draft_velocity_changes(source)`

**戻り値 / Returns** `tuple[DraftVelocityChange, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L317) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_native_apply_interleave.py#L58)

## plan_draft_velocity_clip_edits

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Bind validated host-owned candidates to explicit direct Score destinations.

~~~python
plan_draft_velocity_clip_edits(candidates: Sequence[Mapping[str, object]], targets: Sequence[Mapping[str, object]], proposals: Sequence[Mapping[str, object]]) -> tuple[DraftClipVelocityEdit, ...]
~~~

**呼び出し方 / Call** `plan_draft_velocity_clip_edits(candidates, targets, proposals)`

**戻り値 / Returns** `tuple[DraftClipVelocityEdit, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L207) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L162)

## preview_draft_global_mix_batch

**使う場面 / When to use**　複数機器に対する変更案を確定前に確かめたい。

**得られるもの / Outcome**　改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Check all named parameters against current catalog values and grants before batch review.

~~~python
preview_draft_global_mix_batch(inventory: DraftGlobalMixInventory, request: ToolProposalRequest) -> DraftGlobalMixBatchPreview
~~~

**呼び出し方 / Call** `preview_draft_global_mix_batch(inventory, request)`

**戻り値 / Returns** `DraftGlobalMixBatchPreview`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L51) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#preview-global-mix-batch-changes) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/plugin_parameter_host.py#L1305)

## ProjectSyncClient

**使う場面 / When to use**　Toolの裏側のビューを更新しながら遅延した応答を破棄したい。

**得られるもの / Outcome**　最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Track the latest readable view of one Tool subscription.

~~~python
ProjectSyncClient
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, initial: ProjectSyncSnapshot)` | — |
| `snapshot: ProjectSyncSnapshot \| None (property)` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 Return a fresh view, or None during refresh and after disconnect. |
| `notify(self, notice: Mapping[str, object]) -> bool` | Invalidate the view on a newer notice for this subscription. |
| `read_request(self) -> dict[str, str \| int] \| None` | Return the subscription and minimum revision for the host snapshot reader. |
| `accept(self, snapshot: ProjectSyncSnapshot) -> bool` | ホストが権限と編集範囲を確認した提案を受理する。 Accept only a complete reply satisfying the latest outstanding refresh. |
| `disconnect(self) -> None` | Hide the view and ignore all late replies; reconnect with a new client. |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L114) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

**使う場面 / When to use**　同じ曲を開いている複数のToolへ確定済みの編集を知らせたい。

**得られるもの / Outcome**　購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Serve immutable, host-authorized views of one uniquely identified open project.

~~~python
ProjectSyncHost
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, instance_id: str, views: Mapping[str, ByteSequence])` | — |
| `project_revision: int (property)` | — |
| `subscribe(self, scope: str) -> ProjectSyncSnapshot` | Register a host-authorized scope and capture its initial view. |
| `replace_subscription(self, subscription_id: str, scope: str) -> ProjectSyncSnapshot` | Replace an active subscription and return only the newly authorized view at the current revision. |
| `notice(self, subscription_id: str, after_revision: int) -> dict[str, str \| int] \| None` | Return the latest coalesced wire notice without consuming it. |
| `read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot` | 指定の名前空間に保存されたチェックポイントを読み込む。 Read the complete authorized view at the current revision. |
| `publish_committed(self, expected_revision: int, views: Mapping[str, ByteSequence]) -> int` | Publish all projections of an already committed edit or Undo. |
| `unsubscribe(self, subscription_id: str) -> None` | Revoke a subscription and discard its pending notice. |
| `close(self) -> None` | 利用が終わったSQLite保存先との接続を閉じる。 End all subscriptions and reject subsequent reads. |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L16) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#replace-a-project-sync-subscription)

## ProjectSyncSnapshot

**使う場面 / When to use**　表示範囲外の和声などを同じ改訂で読み直したい。

**得られるもの / Outcome**　購読IDと改訂に結び付いた読み取り専用のビューを得る。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~python
ProjectSyncSnapshot
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `subscription_id: str` | — |
| `project_revision: int` | — |
| `view: ByteSequence` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-after-a-project-sync-notice)

## read_draft_scale_context

**使う場面 / When to use**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの / Outcome**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Read intersecting Core harmony placements in their authored order.

~~~python
read_draft_scale_context(source: bytes, max_byte_length: int, start_tick: int, end_tick: int) -> DraftScaleContext
~~~

**呼び出し方 / Call** `read_draft_scale_context(source, max_byte_length, start_tick, end_tick)`

**戻り値 / Returns** `DraftScaleContext`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L29) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L36)

## resolve_draft_core_comp_output_notes

**使う場面 / When to use**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの / Outcome**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Locate explicitly selected Notes in the chosen Comp's authored output Clips.

~~~python
resolve_draft_core_comp_output_notes(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_core_comp_output_notes(source, max_byte_length, max_checks, group_id, comp_id, note_ids)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L83) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L262)

## resolve_draft_core_velocity_comp_spans

**使う場面 / When to use**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの / Outcome**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Core Take Groups before looking up a host-selected Comp.

~~~python
resolve_draft_core_velocity_comp_spans(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_core_velocity_comp_spans(source, max_byte_length, max_checks, group_id, comp_id, start_tick, end_tick)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L64) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L229)

## resolve_draft_velocity_comp_spans

**使う場面 / When to use**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの / Outcome**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Project the host-selected Core Comp region list to editable ownership spans.

~~~python
resolve_draft_velocity_comp_spans(track_id: str, regions: Sequence[Mapping[str, object]], start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_velocity_comp_spans(track_id, regions, start_tick, end_tick)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L150) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L215)

## resolve_draft_velocity_owner_notes

**使う場面 / When to use**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの / Outcome**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Resolve Note candidates for each adopted ownership interval.

~~~python
resolve_draft_velocity_owner_notes(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]], owners: Sequence[Mapping[str, object]], default_velocity: int) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_velocity_owner_notes(start_tick, end_tick, spans, owners, default_velocity)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L240) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L155)

## resolve_draft_velocity_owner_spans

**使う場面 / When to use**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの / Outcome**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Partition an edit range using the host's adopted Take/Clip ownership.

~~~python
resolve_draft_velocity_owner_spans(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_velocity_owner_spans(start_tick, end_tick, spans)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L173) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L148)

## resolve_draft_velocity_scope

**使う場面 / When to use**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの / Outcome**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Resolve a host-supplied range in the active Take while preserving missing velocities.

~~~python
resolve_draft_velocity_scope(notes: Sequence[Mapping[str, object]], start_tick: int, end_tick: int, default_velocity: int, selected_note_ids: Sequence[str] | None=None) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `resolve_draft_velocity_scope(notes, start_tick, end_tick, default_velocity, selected_note_ids)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L291) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L151)

## resolve_draft_velocity_target_range

**使う場面 / When to use**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの / Outcome**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Resolve a Core Chord or Section by ID in Score ticks.

~~~python
resolve_draft_velocity_target_range(source: bytes, max_byte_length: int, kind: str, identifier: str, bounds: tuple[int, int] | None=None) -> dict[str, int] | None
~~~

**呼び出し方 / Call** `resolve_draft_velocity_target_range(source, max_byte_length, kind, identifier, bounds)`

**戻り値 / Returns** `dict[str, int] | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L260) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L184)

## select_draft_global_mix_parameters

**使う場面 / When to use**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの / Outcome**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Select existing parameter targets from a validated snapshot without editing the project.

~~~python
select_draft_global_mix_parameters(inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery | None=None) -> DraftGlobalMixParameterSelection
~~~

**呼び出し方 / Call** `select_draft_global_mix_parameters(inventory, query)`

**戻り値 / Returns** `DraftGlobalMixParameterSelection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L316) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#select-global-mix-parameter-targets) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_global_batch.py#L19)

## stage_draft_note_splits

**使う場面 / When to use**　ノートの分割案にIDを割り当て、確定前に競合を確認したい。

**得られるもの / Outcome**　元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Assign host-provided IDs to a proposal at the same project revision.

~~~python
stage_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]], expected_revision: int, current_revision: int, reserved_ids: Sequence[str], new_note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `stage_draft_note_splits(source, selected_notes, expected_revision, current_revision, reserved_ids, new_note_ids)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L426) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L125)

## stage_draft_scale_additions

**使う場面 / When to use**　既存スケールや別の編集と衝突しないことを確認してから追加したい。

**得られるもの / Outcome**　改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Stage additions against the host's current revision and existing Scale placements.

~~~python
stage_draft_scale_additions(source: bytes, start_tick: int, end_tick: int, expected_revision: int, current_revision: int, existing: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**呼び出し方 / Call** `stage_draft_scale_additions(source, start_tick, end_tick, expected_revision, current_revision, existing)`

**戻り値 / Returns** `tuple[dict, ...]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L97) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L447)

## ToolAgreement

**使う場面 / When to use**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの / Outcome**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~python
ToolAgreement
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: int` | — |
| `operations: list[str]` | — |

**この型を使う操作 / Used by** [negotiate_draft_tool](tools.md#negotiate_draft_tool)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L24)

## ToolCapabilities

**使う場面 / When to use**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの / Outcome**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~python
ToolCapabilities
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revisions: Sequence[int]` | — |
| `operations: Sequence[ToolOperation]` | — |

**この型を使う操作 / Used by** [encode_draft_tool_proposal_request](tools.md#encode_draft_tool_proposal_request) · [negotiate_draft_tool](tools.md#negotiate_draft_tool) · [parse_draft_tool_description](tools.md#parse_draft_tool_description)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L19)

## ToolOperation

**使う場面 / When to use**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの / Outcome**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~python
ToolOperation
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `operation: str` | — |
| `target: str` | — |
| `requiredHostFeatures: Sequence[str]` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L13)

## ToolProposalRequest

**使う場面 / When to use**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの / Outcome**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~python
ToolProposalRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: int` | — |
| `operation: str` | — |
| `target: str` | — |
| `input: object` | — |

**この型を使う操作 / Used by** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) · [parse_draft_tool_proposal_request](tools.md#parse_draft_tool_proposal_request) · [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L29)

## write_draft_core_comp_output_velocities

**使う場面 / When to use**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの / Outcome**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Prepare a velocity-only edit to the explicitly selected Comp's authored outputs.

~~~python
write_draft_core_comp_output_velocities(source: bytes, expected: ArtifactIdentity, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**呼び出し方 / Call** `write_draft_core_comp_output_velocities(source, expected, max_byte_length, max_checks, group_id, comp_id, selected_note_ids, changes)`

**戻り値 / Returns** `DraftCoreVelocityOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L110) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L240)

## write_draft_core_note_splits

**使う場面 / When to use**　単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい。

**得られるもの / Outcome**　指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../music/note-split.svg)

800〜1040 tickの1音が、800〜900と920〜1040の2音になります。間の20 tickは休符です。図は単体Coreへの書き込み例です。 One held note becomes two notes at the same pitch with a 20-tick rest.

Prepare an edit to direct Notes in a baseline or native Core Score.

~~~python
write_draft_core_note_splits(source: bytes, expected: ArtifactIdentity, max_byte_length: int, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str]) -> DraftCoreNoteSplitOutput
~~~

**呼び出し方 / Call** `write_draft_core_note_splits(source, expected, max_byte_length, track_id, clip_id, selected_ids, proposal, new_note_ids)`

**戻り値 / Returns** `DraftCoreNoteSplitOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.py#L70)

## write_draft_core_note_velocities

**使う場面 / When to use**　単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい。

**得られるもの / Outcome**　指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../music/velocity.svg)

1音目は60から70へ、強さが未指定の2音目には50を設定。選択外の音は55のままです。図は単体Coreへの書き込み例です。 Only the selected velocities change, including one previously unset value.

Prepare standalone Core output for selected notes directly owned by a Clip.

~~~python
write_draft_core_note_velocities(source: bytes | bytearray, max_byte_length: int, *, track_id: str, clip_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**呼び出し方 / Call** `write_draft_core_note_velocities(source, max_byte_length, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes)`

**戻り値 / Returns** `DraftCoreVelocityOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L336) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.py#L120)

## write_draft_core_scale_additions

**使う場面 / When to use**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの / Outcome**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Build a standalone Score with only the selected Scale array extended.

~~~python
write_draft_core_scale_additions(source: bytes, expected_identity: ArtifactIdentity, max_byte_length: int, start_tick: int, end_tick: int, proposal: bytes) -> DraftCoreScaleOutput
~~~

**呼び出し方 / Call** `write_draft_core_scale_additions(source, expected_identity, max_byte_length, start_tick, end_tick, proposal)`

**戻り値 / Returns** `DraftCoreScaleOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_scale.py#L70) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L61)

## write_draft_core_velocity_batch

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Prepare one candidate for distinct direct Clip owners on a pinned Score.

~~~python
write_draft_core_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int, edits: Sequence[DraftClipVelocityEdit]) -> DraftCoreVelocityOutput
~~~

**呼び出し方 / Call** `write_draft_core_velocity_batch(source, expected, max_byte_length, edits)`

**戻り値 / Returns** `DraftCoreVelocityOutput`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L29) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/python/tests/test_tool_negotiation.py#L345)
