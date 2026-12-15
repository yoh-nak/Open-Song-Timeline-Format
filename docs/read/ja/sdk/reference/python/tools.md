<a id="python--discover-tools-and-propose-edits"></a>
# Python · ツールを発見し、編集を提案する

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/tools.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/python/tools.md)



ツールを発見し、編集を提案する

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [check_draft_tool_parameter_proposal](#check_draft_tool_parameter_proposal) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DRAFT_VST3_TOOL_DISCOVERY_ID](#draft_vst3_tool_discovery_id) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [DraftClipVelocityEdit](#draftclipvelocityedit) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [DraftCoreNoteSplitOutput](#draftcorenotesplitoutput) | ノート分割を保存する前に、元の単体譜面と編集後の譜面を比較したい。 | 分割前の原本、分割後の出力、読み直した検査結果を参照できる。 |
| [DraftCoreVelocityOutput](#draftcorevelocityoutput) | 強弱を変えた単体譜面を保存する前に変更結果を確認したい。 | 原本と更新後のバイト、および更新後の譜面の検査結果を参照できる。 |
| [DraftGlobalMixBatchPreview](#draftglobalmixbatchpreview) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [DraftGlobalMixInventory](#draftglobalmixinventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [DraftGlobalMixParameterQuery](#draftglobalmixparameterquery) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftGlobalMixParameterSelection](#draftglobalmixparameterselection) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftOstfpScaleHost](#draftostfpscalehost) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpScaleSelection](#draftostfpscaleselection) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOstfpScaleSnapshot](#draftostfpscalesnapshot) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftScaleContext](#draftscalecontext) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [DraftToolParameter](#drafttoolparameter) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterBlock](#drafttoolparameterblock) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftToolParameterCatalog](#drafttoolparametercatalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterDecision](#drafttoolparameterdecision) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftVelocityChange](#draftvelocitychange) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [encode_draft_scale_context](#encode_draft_scale_context) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [encode_draft_tool_proposal_request](#encode_draft_tool_proposal_request) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [inspect_draft_core_comp_note_links](#inspect_draft_core_comp_note_links) | Compのどの出力ノートが元テイクのノートに由来するか追いたい。 | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [negotiate_draft_tool](#negotiate_draft_tool) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [parse_draft_global_mix_inventory](#parse_draft_global_mix_inventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [parse_draft_note_splits](#parse_draft_note_splits) | 長い1音を複数の打点に変える提案を受け取りたい。 | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [parse_draft_scale_additions](#parse_draft_scale_additions) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい。 | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [parse_draft_tool_description](#parse_draft_tool_description) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [parse_draft_tool_parameter_catalog](#parse_draft_tool_parameter_catalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [parse_draft_tool_proposal_request](#parse_draft_tool_proposal_request) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [parse_draft_velocity_changes](#parse_draft_velocity_changes) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [plan_draft_velocity_clip_edits](#plan_draft_velocity_clip_edits) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [preview_draft_global_mix_batch](#preview_draft_global_mix_batch) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [ProjectSyncClient](#projectsyncclient) | Toolの裏側のビューを更新しながら遅延した応答を破棄したい | 最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。 |
| [ProjectSyncHost](#projectsynchost) | 同じ曲を開いている複数のToolへ確定済みの編集を知らせたい | 購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。 |
| [ProjectSyncSnapshot](#projectsyncsnapshot) | 表示範囲外の和声などを同じ改訂で読み直したい | 購読IDと改訂に結び付いた読み取り専用のビューを得る。 |
| [read_draft_scale_context](#read_draft_scale_context) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [resolve_draft_core_comp_output_notes](#resolve_draft_core_comp_output_notes) | Compのどの出力ノートが元テイクのノートに由来するか追いたい。 | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [resolve_draft_core_velocity_comp_spans](#resolve_draft_core_velocity_comp_spans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。 | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolve_draft_velocity_comp_spans](#resolve_draft_velocity_comp_spans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。 | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolve_draft_velocity_owner_notes](#resolve_draft_velocity_owner_notes) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい。 | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolve_draft_velocity_owner_spans](#resolve_draft_velocity_owner_spans) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい。 | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolve_draft_velocity_scope](#resolve_draft_velocity_scope) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。 | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [resolve_draft_velocity_target_range](#resolve_draft_velocity_target_range) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。 | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [select_draft_global_mix_parameters](#select_draft_global_mix_parameters) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [stage_draft_note_splits](#stage_draft_note_splits) | ノートの分割案にIDを割り当て、確定前に競合を確認したい。 | 元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。 |
| [stage_draft_scale_additions](#stage_draft_scale_additions) | 既存スケールや別の編集と衝突しないことを確認してから追加したい。 | 改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。 |
| [ToolAgreement](#toolagreement) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolCapabilities](#toolcapabilities) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolOperation](#tooloperation) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolProposalRequest](#toolproposalrequest) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [write_draft_core_comp_output_velocities](#write_draft_core_comp_output_velocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい。 | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [write_draft_core_note_splits](#write_draft_core_note_splits) | 単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい | 指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。 |
| [write_draft_core_note_velocities](#write_draft_core_note_velocities) | 単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい | 指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。 |
| [write_draft_core_scale_additions](#write_draft_core_scale_additions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。 | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [write_draft_core_velocity_batch](#write_draft_core_velocity_batch) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |

## check_draft_tool_parameter_proposal

[EN](../../../../en/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal) · [ES](../../../../es/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal) · [ZH](../../../../zh/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal)

**使う場面**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

確認してネイティブ側へ渡す前に、即時またはブロック内の変更案を検査する。

~~~python
check_draft_tool_parameter_proposal(catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block: DraftToolParameterBlock | None=None) -> DraftToolParameterDecision
~~~

**呼び出し方** `check_draft_tool_parameter_proposal(catalog, request, block)`

**戻り値** `DraftToolParameterDecision`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L45) · [操作の契約](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/block_automation_host.py#L108)

## DRAFT_VST3_TOOL_DISCOVERY_ID

[EN](../../../../en/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id) · [ES](../../../../es/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id) · [ZH](../../../../zh/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~python
DRAFT_VST3_TOOL_DISCOVERY_ID = '20fda269-4a56-44e5-9749-5ef691965433'
~~~

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L10) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftClipVelocityEdit

[EN](../../../../en/sdk/reference/python/tools.md#draftclipvelocityedit) · [ES](../../../../es/sdk/reference/python/tools.md#draftclipvelocityedit) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftclipvelocityedit)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~python
DraftClipVelocityEdit
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `selected_note_ids: Sequence[str]` | — |
| `changes: Sequence[DraftVelocityChange]` | — |

**この型を使う操作** [plan_draft_velocity_clip_edits](tools.md#plan_draft_velocity_clip_edits) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch) · [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L22)

## DraftCoreNoteSplitOutput

[EN](../../../../en/sdk/reference/python/tools.md#draftcorenotesplitoutput) · [ES](../../../../es/sdk/reference/python/tools.md#draftcorenotesplitoutput) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftcorenotesplitoutput)

**使う場面**　ノート分割を保存する前に、元の単体譜面と編集後の譜面を比較したい。

**得られるもの**　分割前の原本、分割後の出力、読み直した検査結果を参照できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~python
DraftCoreNoteSplitOutput
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |

**この型を使う操作** [write_draft_core_note_splits](tools.md#write_draft_core_note_splits)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L14)

## DraftCoreVelocityOutput

[EN](../../../../en/sdk/reference/python/tools.md#draftcorevelocityoutput) · [ES](../../../../es/sdk/reference/python/tools.md#draftcorevelocityoutput) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftcorevelocityoutput)

**使う場面**　強弱を変えた単体譜面を保存する前に変更結果を確認したい。

**得られるもの**　原本と更新後のバイト、および更新後の譜面の検査結果を参照できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~python
DraftCoreVelocityOutput
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |

**この型を使う操作** [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L50)

## DraftGlobalMixBatchPreview

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixbatchpreview) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixbatchpreview) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixbatchpreview)

**使う場面**　複数機器に対する変更案を確定前に確かめたい。

**得られるもの**　改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

一括案と各対象に対する読み取り専用の検証結果。

~~~python
DraftGlobalMixBatchPreview
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `status: Literal['checked', 'unchanged', 'rejected', 'invalid-proposal', 'wrong-target', 'stale']` | — |
| `projectRevision: NotRequired[int]` | — |
| `targets: NotRequired[list[_TargetPreview]]` | — |

**この型を使う操作** [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L28)

## DraftGlobalMixInventory

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixinventory) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixinventory)

**使う場面**　ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい。

**得られるもの**　一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストが許可した単一のプロジェクト改訂のミックス一覧。

~~~python
DraftGlobalMixInventory
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: Literal[1]` | — |
| `projectId: str` | — |
| `projectRevision: int` | — |
| `tracks: list[_Track]` | — |
| `routingGraph: _RoutingGraph` | — |

**この型を使う操作** [parse_draft_global_mix_inventory](tools.md#parse_draft_global_mix_inventory) · [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch) · [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L86) · [操作の契約](../../API_REFERENCE.md#read-a-global-mix-inventory)

## DraftGlobalMixParameterQuery

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixparameterquery) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixparameterquery) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixparameterquery)

**使う場面**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストが明示した情報と、許可済みのParameter Catalogに対する完全一致の条件。

~~~python
DraftGlobalMixParameterQuery
~~~

**公開メンバー**

| 宣言 | 説明 |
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

**この型を使う操作** [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L261)

## DraftGlobalMixParameterSelection

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixparameterselection) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixparameterselection) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixparameterselection)

**使う場面**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

単一のプロジェクト改訂と各インスタンスのカタログ改訂にひも付く、選択済みのパラメーターID。

~~~python
DraftGlobalMixParameterSelection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `projectId: str` | — |
| `projectRevision: int` | — |
| `targets: list[_ParameterTarget]` | — |

**この型を使う操作** [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L290)

## DraftOstfpScaleHost

[EN](../../../../en/sdk/reference/python/tools.md#draftostfpscalehost) · [ES](../../../../es/sdk/reference/python/tools.md#draftostfpscalehost) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftostfpscalehost)

**使う場面**　選択範囲のスケール編集をホストの確定・Undoに結び付けたい。

**得られるもの**　選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

自分のプロジェクトの編集状態。オーナーは持続可能な保管を所有しています。

~~~python
DraftOstfpScaleHost
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, source: bytes, limits: OstfpLimits, *, candidate: bool=False)` | — |
| `snapshot(self) -> DraftOstfpScaleSnapshot` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 |
| `select(self, start_tick: int, end_tick: int) -> DraftOstfpScaleSelection` | 操作対象を選び、その時点の状態に結び付いた選択を取得する。 |
| `stage(self, selection: DraftOstfpScaleSelection, proposal: bytes) -> _Transaction` | 選択に対する提案を検査し、確定前の編集トランザクションを作る。 |
| `commit(self, transaction: object) -> DraftOstfpScaleSnapshot` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 |
| `discard(self, transaction: object) -> bool` | 確定前の編集案を取り下げる。 |
| `undo(self) -> DraftOstfpScaleSnapshot` | 確定した直前の編集を取り消して復元後の状態を得る。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L29) · [操作の契約](../../API_REFERENCE.md#note-split-editing)

## DraftOstfpScaleSelection

[EN](../../../../en/sdk/reference/python/tools.md#draftostfpscaleselection) · [ES](../../../../es/sdk/reference/python/tools.md#draftostfpscaleselection) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftostfpscaleselection)

**使う場面**　選択範囲のスケール編集をホストの確定・Undoに結び付けたい。

**得られるもの**　選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftOstfpScaleSelection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: int` | — |
| `context: DraftScaleContext` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L20)

## DraftOstfpScaleSnapshot

[EN](../../../../en/sdk/reference/python/tools.md#draftostfpscalesnapshot) · [ES](../../../../es/sdk/reference/python/tools.md#draftostfpscalesnapshot) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftostfpscalesnapshot)

**使う場面**　選択範囲のスケール編集をホストの確定・Undoに結び付けたい。

**得られるもの**　選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
DraftOstfpScaleSnapshot
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: int` | — |
| `archive: ByteSequence` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L14)

## DraftScaleContext

[EN](../../../../en/sdk/reference/python/tools.md#draftscalecontext) · [ES](../../../../es/sdk/reference/python/tools.md#draftscalecontext) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftscalecontext)

**使う場面**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~python
DraftScaleContext
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `ppq: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `chords: tuple[dict, ...]` | — |
| `scales: tuple[dict, ...]` | — |

**この型を使う操作** [encode_draft_scale_context](tools.md#encode_draft_scale_context) · [read_draft_scale_context](tools.md#read_draft_scale_context)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L20)

## DraftToolParameter

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparameter) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparameter) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparameter)

**使う場面**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストが現在の読み取り権限で公開するパラメーター。

~~~python
DraftToolParameter = _Number | _Boolean | _Choice
~~~

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L62)

## DraftToolParameterBlock

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparameterblock) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparameterblock) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparameterblock)

**使う場面**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストが発行するオートメーションブロック。フレーム数は正のuint32。

~~~python
DraftToolParameterBlock
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `frameCount: int` | — |
| `linearParameterIds: NotRequired[list[str]]` | — |

**この型を使う操作** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L11) · [操作の契約](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolParameterCatalog

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparametercatalog) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparametercatalog)

**使う場面**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

開いているプロジェクト、プラグインインスタンス、カタログ改訂を一つずつ特定する型付きスナップショット。

~~~python
DraftToolParameterCatalog
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: Literal[1]` | — |
| `projectId: str` | — |
| `instanceId: str` | — |
| `projectRevision: int` | — |
| `catalogRevision: int` | — |
| `plugin: _Plugin` | — |
| `parameters: list[DraftToolParameter]` | — |

**この型を使う操作** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) · [parse_draft_tool_parameter_catalog](tools.md#parse_draft_tool_parameter_catalog)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L70) · [操作の契約](../../API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## DraftToolParameterDecision

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparameterdecision) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparameterdecision) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparameterdecision)

**使う場面**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

型付き変更案を確認してネイティブ側へ渡す前の判定結果。

~~~python
DraftToolParameterDecision = Literal['checked', 'unchanged', 'invalid-proposal', 'wrong-target', 'denied', 'stale', 'catalog-changed', 'invalid-value', 'stale-block', 'invalid-point']
~~~

**この型を使う操作** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L19) · [操作の契約](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftVelocityChange

[EN](../../../../en/sdk/reference/python/tools.md#draftvelocitychange) · [ES](../../../../es/sdk/reference/python/tools.md#draftvelocitychange) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftvelocitychange)

**使う場面**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~python
DraftVelocityChange
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `note_id: str` | — |
| `before: int \| None` | — |
| `after: int` | — |

**この型を使う操作** [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) · [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) · [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L15) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encode_draft_scale_context

[EN](../../../../en/sdk/reference/python/tools.md#encode_draft_scale_context) · [ES](../../../../es/sdk/reference/python/tools.md#encode_draft_scale_context) · [ZH](../../../../zh/sdk/reference/python/tools.md#encode_draft_scale_context)

**使う場面**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

IScaleProposal のための公開修正 1 リクエストフィールドのみを入力します。

~~~python
encode_draft_scale_context(context: DraftScaleContext) -> bytes
~~~

**呼び出し方** `encode_draft_scale_context(context)`

**戻り値** `bytes`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L59) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L38)

## encode_draft_tool_proposal_request

[EN](../../../../en/sdk/reference/python/tools.md#encode_draft_tool_proposal_request) · [ES](../../../../es/sdk/reference/python/tools.md#encode_draft_tool_proposal_request) · [ZH](../../../../zh/sdk/reference/python/tools.md#encode_draft_tool_proposal_request)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

通話者のオリジナルの JSON 入力バイトで合意された操作を暗号化します。

~~~python
encode_draft_tool_proposal_request(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str], operation: str, input_json: bytes) -> bytes
~~~

**呼び出し方** `encode_draft_tool_proposal_request(host, tool, target, features, operation, input_json)`

**戻り値** `bytes`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L50) · [操作の契約](../../API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py#L347)

## inspect_draft_core_comp_note_links

[EN](../../../../en/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links) · [ES](../../../../es/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links) · [ZH](../../../../zh/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links)

**使う場面**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

選択した Comp の宣言されたソースから出力へのノートリンクを順序で読む。

~~~python
inspect_draft_core_comp_note_links(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str) -> dict
~~~

**呼び出し方** `inspect_draft_core_comp_note_links(source, max_byte_length, max_checks, group_id, comp_id)`

**戻り値** `dict`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L73) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L312)

## negotiate_draft_tool

[EN](../../../../en/sdk/reference/python/tools.md#negotiate_draft_tool) · [ES](../../../../es/sdk/reference/python/tools.md#negotiate_draft_tool) · [ZH](../../../../zh/sdk/reference/python/tools.md#negotiate_draft_tool)

**使う場面**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

申告の順序で最高の共有レビューと資格のある操作を選択します。

~~~python
negotiate_draft_tool(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str]) -> ToolAgreement | None
~~~

**呼び出し方** `negotiate_draft_tool(host, tool, target, features)`

**戻り値** `ToolAgreement | None`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L87) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_parameter_pipe.py#L72)

## parse_draft_global_mix_inventory

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_global_mix_inventory) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_global_mix_inventory) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_global_mix_inventory)

**使う場面**　ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい。

**得られるもの**　一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

トラックや機器を選ぶ前に、ローカルのパイプまたはMCPの一覧を検証します。

~~~python
parse_draft_global_mix_inventory(source: bytes) -> DraftGlobalMixInventory
~~~

**呼び出し方** `parse_draft_global_mix_inventory(source)`

**戻り値** `DraftGlobalMixInventory`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L247) · [操作の契約](../../API_REFERENCE.md#read-a-global-mix-inventory) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_parameter_mcp.py#L278)

## parse_draft_note_splits

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_note_splits) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_note_splits) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_note_splits)

**使う場面**　長い1音を複数の打点に変える提案を受け取りたい。

**得られるもの**　元ノートに対応する分割片の開始・終了と強さを読み取れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストが所有する選択されたノートの間隔に対して提案された衝撃をチェックします。

~~~python
parse_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**呼び出し方** `parse_draft_note_splits(source, selected_notes)`

**戻り値** `tuple[dict, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L455) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.py#L120)

## parse_draft_scale_additions

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_scale_additions) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_scale_additions) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_scale_additions)

**使う場面**　受け取ったスケール案が、選択小節のどこに配置されるか確認したい。

**得られるもの**　追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストスタジアムの前に限られた追加料金の負担を確認します。

~~~python
parse_draft_scale_additions(source: bytes, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**呼び出し方** `parse_draft_scale_additions(source, start_tick, end_tick)`

**戻り値** `tuple[dict, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L138) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L47)

## parse_draft_tool_description

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_tool_description) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_tool_description) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_tool_description)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

交渉を試みる前に、 UTF-8 の制限された説明器を解読します。

~~~python
parse_draft_tool_description(source: bytes) -> ToolCapabilities
~~~

**呼び出し方** `parse_draft_tool_description(source)`

**戻り値** `ToolCapabilities`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L65) · [操作の契約](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_native_velocity_edit.py#L44)

## parse_draft_tool_parameter_catalog

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog)

**使う場面**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

上限内のドラフト版パラメーターカタログを読み、値が宣言された範囲や選択肢に収まるか検証する。

~~~python
parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog
~~~

**呼び出し方** `parse_draft_tool_parameter_catalog(source)`

**戻り値** `DraftToolParameterCatalog`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L172) · [操作の契約](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_au_mixer.py#L171)

## parse_draft_tool_proposal_request

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_tool_proposal_request) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_tool_proposal_request) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_tool_proposal_request)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

共通の要請を確認します。操作アダプターは入力を有効にします。

~~~python
parse_draft_tool_proposal_request(source: bytes) -> ToolProposalRequest
~~~

**呼び出し方** `parse_draft_tool_proposal_request(source)`

**戻り値** `ToolProposalRequest`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L36) · [操作の契約](../../API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/block_automation_host.py#L116)

## parse_draft_velocity_changes

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_velocity_changes) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_velocity_changes) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_velocity_changes)

**使う場面**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

提案された変更のみを削除します。選択とプロジェクトアイデンティティはホストに属します。

~~~python
parse_draft_velocity_changes(source: bytes) -> tuple[DraftVelocityChange, ...]
~~~

**呼び出し方** `parse_draft_velocity_changes(source)`

**戻り値** `tuple[DraftVelocityChange, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L317) · [操作の契約](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_native_apply_interleave.py#L58)

## plan_draft_velocity_clip_edits

[EN](../../../../en/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits) · [ES](../../../../es/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits) · [ZH](../../../../zh/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホスト所有の有効な候補者を明確に直接スコア目的地に結びつける。

~~~python
plan_draft_velocity_clip_edits(candidates: Sequence[Mapping[str, object]], targets: Sequence[Mapping[str, object]], proposals: Sequence[Mapping[str, object]]) -> tuple[DraftClipVelocityEdit, ...]
~~~

**呼び出し方** `plan_draft_velocity_clip_edits(candidates, targets, proposals)`

**戻り値** `tuple[DraftClipVelocityEdit, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L207) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L162)

## preview_draft_global_mix_batch

[EN](../../../../en/sdk/reference/python/tools.md#preview_draft_global_mix_batch) · [ES](../../../../es/sdk/reference/python/tools.md#preview_draft_global_mix_batch) · [ZH](../../../../zh/sdk/reference/python/tools.md#preview_draft_global_mix_batch)

**使う場面**　複数機器に対する変更案を確定前に確かめたい。

**得られるもの**　改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

一括案を確認する前に、指定したパラメーターを現在のカタログ値と権限に照らします。

~~~python
preview_draft_global_mix_batch(inventory: DraftGlobalMixInventory, request: ToolProposalRequest) -> DraftGlobalMixBatchPreview
~~~

**呼び出し方** `preview_draft_global_mix_batch(inventory, request)`

**戻り値** `DraftGlobalMixBatchPreview`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L51) · [操作の契約](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/plugin_parameter_host.py#L1305)

## ProjectSyncClient

[EN](../../../../en/sdk/reference/python/tools.md#projectsyncclient) · [ES](../../../../es/sdk/reference/python/tools.md#projectsyncclient) · [ZH](../../../../zh/sdk/reference/python/tools.md#projectsyncclient)

**使う場面**　Toolの裏側のビューを更新しながら遅延した応答を破棄したい。

**得られるもの**　最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

1つのTool購読について、現在読み取れる最新ビューを管理します。

~~~python
ProjectSyncClient
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, initial: ProjectSyncSnapshot)` | — |
| `snapshot: ProjectSyncSnapshot \| None (property)` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 現在有効なビューを返します。更新待ちや切断後はNoneを返します。 |
| `notify(self, notice: Mapping[str, object]) -> bool` | この購読に新しい通知が届いたらビューを無効にします。 |
| `read_request(self) -> dict[str, str \| int] \| None` | ホストからビューを取得するための購読と最低改訂を返します。 |
| `accept(self, snapshot: ProjectSyncSnapshot) -> bool` | ホストが権限と編集範囲を確認した提案を受理する。 最新の取得要求を満たす完全な応答だけを採用します。 |
| `disconnect(self) -> None` | ビューを隠し、遅れて届いた応答を無視します。再接続には新しいクライアントを使います。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L114) · [操作の契約](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[EN](../../../../en/sdk/reference/python/tools.md#projectsynchost) · [ES](../../../../es/sdk/reference/python/tools.md#projectsynchost) · [ZH](../../../../zh/sdk/reference/python/tools.md#projectsynchost)

**使う場面**　同じ曲を開いている複数のToolへ確定済みの編集を知らせたい。

**得られるもの**　購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ユニークに特定されたオープンプロジェクトの無変でホスト認定ビューを提供します。

~~~python
ProjectSyncHost
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, instance_id: str, views: Mapping[str, ByteSequence])` | — |
| `project_revision: int (property)` | — |
| `subscribe(self, scope: str) -> ProjectSyncSnapshot` | ホスト認定範囲を記録し、最初の視点を捕獲します。 |
| `replace_subscription(self, subscription_id: str, scope: str) -> ProjectSyncSnapshot` | 有効な購読を差し替え、現在の改訂から新たに許可された範囲のビューだけを返します。 |
| `notice(self, subscription_id: str, after_revision: int) -> dict[str, str \| int] \| None` | 消費せずに最新の炭化電線通知を返す。 |
| `read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot` | 指定の名前空間に保存されたチェックポイントを読み込む。 現在の修正案の完全な認定見解を参照してください。 |
| `publish_committed(self, expected_revision: int, views: Mapping[str, ByteSequence]) -> int` | すべてのプロジェクションをすでに取り組んだ編集または Undo に掲載します。 |
| `unsubscribe(self, subscription_id: str) -> None` | サブスクリプションをキャンセルし、現在の通知をキャンセルします。 |
| `close(self) -> None` | 利用が終わったSQLite保存先との接続を閉じる。 すべてのサブスクリプションを終了し、その後の読書を拒否します。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L16) · [操作の契約](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## ProjectSyncSnapshot

[EN](../../../../en/sdk/reference/python/tools.md#projectsyncsnapshot) · [ES](../../../../es/sdk/reference/python/tools.md#projectsyncsnapshot) · [ZH](../../../../zh/sdk/reference/python/tools.md#projectsyncsnapshot)

**使う場面**　表示範囲外の和声などを同じ改訂で読み直したい。

**得られるもの**　購読IDと改訂に結び付いた読み取り専用のビューを得る。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~python
ProjectSyncSnapshot
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `subscription_id: str` | — |
| `project_revision: int` | — |
| `view: ByteSequence` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L10) · [操作の契約](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## read_draft_scale_context

[EN](../../../../en/sdk/reference/python/tools.md#read_draft_scale_context) · [ES](../../../../es/sdk/reference/python/tools.md#read_draft_scale_context) · [ZH](../../../../zh/sdk/reference/python/tools.md#read_draft_scale_context)

**使う場面**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

彼らの著名な順序でコア・ハーモニーの交差点を読む。

~~~python
read_draft_scale_context(source: bytes, max_byte_length: int, start_tick: int, end_tick: int) -> DraftScaleContext
~~~

**呼び出し方** `read_draft_scale_context(source, max_byte_length, start_tick, end_tick)`

**戻り値** `DraftScaleContext`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L29) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L36)

## resolve_draft_core_comp_output_notes

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes)

**使う場面**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

明示的に選択されたノートを、選択した Comp の著作出力クリップに置く。

~~~python
resolve_draft_core_comp_output_notes(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**呼び出し方** `resolve_draft_core_comp_output_notes(source, max_byte_length, max_checks, group_id, comp_id, note_ids)`

**戻り値** `tuple[dict, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L83) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L262)

## resolve_draft_core_velocity_comp_spans

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans)

**使う場面**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホストによって選択された Comp を見る前に Core Take Group を有効にします。

~~~python
resolve_draft_core_velocity_comp_spans(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**呼び出し方** `resolve_draft_core_velocity_comp_spans(source, max_byte_length, max_checks, group_id, comp_id, start_tick, end_tick)`

**戻り値** `tuple[dict, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L64) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L229)

## resolve_draft_velocity_comp_spans

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans)

**使う場面**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホストによって選択された Core Comp 地域リストを編集可能な所有権スペースにプロジェクトします。

~~~python
resolve_draft_velocity_comp_spans(track_id: str, regions: Sequence[Mapping[str, object]], start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**呼び出し方** `resolve_draft_velocity_comp_spans(track_id, regions, start_tick, end_tick)`

**戻り値** `tuple[dict, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L150) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L215)

## resolve_draft_velocity_owner_notes

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes)

**使う場面**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

各採択された所有権の間隔にノート候補者を解決する。

~~~python
resolve_draft_velocity_owner_notes(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]], owners: Sequence[Mapping[str, object]], default_velocity: int) -> tuple[dict, ...]
~~~

**呼び出し方** `resolve_draft_velocity_owner_notes(start_tick, end_tick, spans, owners, default_velocity)`

**戻り値** `tuple[dict, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L240) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L155)

## resolve_draft_velocity_owner_spans

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans)

**使う場面**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

編集範囲を分割するには、ホストの採用されたTake/Clip所有権を使用します。

~~~python
resolve_draft_velocity_owner_spans(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**呼び出し方** `resolve_draft_velocity_owner_spans(start_tick, end_tick, spans)`

**戻り値** `tuple[dict, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L173) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L148)

## resolve_draft_velocity_scope

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_scope) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_scope) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_scope)

**使う場面**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホストが提供する範囲をアクティブタックで解決し、欠けているスピードを維持します。

~~~python
resolve_draft_velocity_scope(notes: Sequence[Mapping[str, object]], start_tick: int, end_tick: int, default_velocity: int, selected_note_ids: Sequence[str] | None=None) -> tuple[dict, ...]
~~~

**呼び出し方** `resolve_draft_velocity_scope(notes, start_tick, end_tick, default_velocity, selected_note_ids)`

**戻り値** `tuple[dict, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L291) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L151)

## resolve_draft_velocity_target_range

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_target_range) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_target_range) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_target_range)

**使う場面**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スコア ティックで ID によって Core Chord または Section を解決します。

~~~python
resolve_draft_velocity_target_range(source: bytes, max_byte_length: int, kind: str, identifier: str, bounds: tuple[int, int] | None=None) -> dict[str, int] | None
~~~

**呼び出し方** `resolve_draft_velocity_target_range(source, max_byte_length, kind, identifier, bounds)`

**戻り値** `dict[str, int] | None`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L260) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L184)

## select_draft_global_mix_parameters

[EN](../../../../en/sdk/reference/python/tools.md#select_draft_global_mix_parameters) · [ES](../../../../es/sdk/reference/python/tools.md#select_draft_global_mix_parameters) · [ZH](../../../../zh/sdk/reference/python/tools.md#select_draft_global_mix_parameters)

**使う場面**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

検証済みの一覧から対象パラメーターを選びます。プロジェクトの内容は変わりません。

~~~python
select_draft_global_mix_parameters(inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery | None=None) -> DraftGlobalMixParameterSelection
~~~

**呼び出し方** `select_draft_global_mix_parameters(inventory, query)`

**戻り値** `DraftGlobalMixParameterSelection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L316) · [操作の契約](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_global_batch.py#L19)

## stage_draft_note_splits

[EN](../../../../en/sdk/reference/python/tools.md#stage_draft_note_splits) · [ES](../../../../es/sdk/reference/python/tools.md#stage_draft_note_splits) · [ZH](../../../../zh/sdk/reference/python/tools.md#stage_draft_note_splits)

**使う場面**　ノートの分割案にIDを割り当て、確定前に競合を確認したい。

**得られるもの**　元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

同じプロジェクトレビューで提案にホストが提供するIDを割り当てる。

~~~python
stage_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]], expected_revision: int, current_revision: int, reserved_ids: Sequence[str], new_note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**呼び出し方** `stage_draft_note_splits(source, selected_notes, expected_revision, current_revision, reserved_ids, new_note_ids)`

**戻り値** `tuple[dict, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L426) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L125)

## stage_draft_scale_additions

[EN](../../../../en/sdk/reference/python/tools.md#stage_draft_scale_additions) · [ES](../../../../es/sdk/reference/python/tools.md#stage_draft_scale_additions) · [ZH](../../../../zh/sdk/reference/python/tools.md#stage_draft_scale_additions)

**使う場面**　既存スケールや別の編集と衝突しないことを確認してから追加したい。

**得られるもの**　改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストの現在の修正と既存のスケールの配置に対するステージ追加。

~~~python
stage_draft_scale_additions(source: bytes, start_tick: int, end_tick: int, expected_revision: int, current_revision: int, existing: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**呼び出し方** `stage_draft_scale_additions(source, start_tick, end_tick, expected_revision, current_revision, existing)`

**戻り値** `tuple[dict, ...]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L97) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L447)

## ToolAgreement

[EN](../../../../en/sdk/reference/python/tools.md#toolagreement) · [ES](../../../../es/sdk/reference/python/tools.md#toolagreement) · [ZH](../../../../zh/sdk/reference/python/tools.md#toolagreement)

**使う場面**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~python
ToolAgreement
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: int` | — |
| `operations: list[str]` | — |

**この型を使う操作** [negotiate_draft_tool](tools.md#negotiate_draft_tool)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L24)

## ToolCapabilities

[EN](../../../../en/sdk/reference/python/tools.md#toolcapabilities) · [ES](../../../../es/sdk/reference/python/tools.md#toolcapabilities) · [ZH](../../../../zh/sdk/reference/python/tools.md#toolcapabilities)

**使う場面**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~python
ToolCapabilities
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revisions: Sequence[int]` | — |
| `operations: Sequence[ToolOperation]` | — |

**この型を使う操作** [encode_draft_tool_proposal_request](tools.md#encode_draft_tool_proposal_request) · [negotiate_draft_tool](tools.md#negotiate_draft_tool) · [parse_draft_tool_description](tools.md#parse_draft_tool_description)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L19)

## ToolOperation

[EN](../../../../en/sdk/reference/python/tools.md#tooloperation) · [ES](../../../../es/sdk/reference/python/tools.md#tooloperation) · [ZH](../../../../zh/sdk/reference/python/tools.md#tooloperation)

**使う場面**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~python
ToolOperation
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `operation: str` | — |
| `target: str` | — |
| `requiredHostFeatures: Sequence[str]` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L13)

## ToolProposalRequest

[EN](../../../../en/sdk/reference/python/tools.md#toolproposalrequest) · [ES](../../../../es/sdk/reference/python/tools.md#toolproposalrequest) · [ZH](../../../../zh/sdk/reference/python/tools.md#toolproposalrequest)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~python
ToolProposalRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: int` | — |
| `operation: str` | — |
| `target: str` | — |
| `input: object` | — |

**この型を使う操作** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) · [parse_draft_tool_proposal_request](tools.md#parse_draft_tool_proposal_request) · [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L29)

## write_draft_core_comp_output_velocities

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities)

**使う場面**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スピード編集のみを、明示的に選択された Comp の著作出力に準備します。

~~~python
write_draft_core_comp_output_velocities(source: bytes, expected: ArtifactIdentity, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**呼び出し方** `write_draft_core_comp_output_velocities(source, expected, max_byte_length, max_checks, group_id, comp_id, selected_note_ids, changes)`

**戻り値** `DraftCoreVelocityOutput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L110) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L240)

## write_draft_core_note_splits

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_note_splits) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_note_splits) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_note_splits)

**使う場面**　単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい。

**得られるもの**　指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../../../../../images/api/ja/note-split.svg)

単体Coreで800～1040 tickの音を、同じ高さの800～900 tickと920～1040 tickの2音に分けます。間の20 tickは休符です。

エディットを準備して、ベースラインまたは先住民のコアスコアでノートをリダイレクトします。

~~~python
write_draft_core_note_splits(source: bytes, expected: ArtifactIdentity, max_byte_length: int, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str]) -> DraftCoreNoteSplitOutput
~~~

**呼び出し方** `write_draft_core_note_splits(source, expected, max_byte_length, track_id, clip_id, selected_ids, proposal, new_note_ids)`

**戻り値** `DraftCoreNoteSplitOutput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L20) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.py#L67)

## write_draft_core_note_velocities

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_note_velocities) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_note_velocities) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_note_velocities)

**使う場面**　単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい。

**得られるもの**　指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../../../../../images/api/ja/velocity.svg)

単体Coreで1音目のベロシティを60から70に変え、未指定だった2音目には50を設定します。選択外の音は55のままです。

クリップが直接所有する選択されたノートのための独立したコア出力を準備します。

~~~python
write_draft_core_note_velocities(source: bytes | bytearray, max_byte_length: int, *, track_id: str, clip_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**呼び出し方** `write_draft_core_note_velocities(source, max_byte_length, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes)`

**戻り値** `DraftCoreVelocityOutput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L336) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.py#L115)

## write_draft_core_scale_additions

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_scale_additions) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_scale_additions) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_scale_additions)

**使う場面**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

単独スコアを構築し、選択したスケール範囲のみが拡張されます。

~~~python
write_draft_core_scale_additions(source: bytes, expected_identity: ArtifactIdentity, max_byte_length: int, start_tick: int, end_tick: int, proposal: bytes) -> DraftCoreScaleOutput
~~~

**呼び出し方** `write_draft_core_scale_additions(source, expected_identity, max_byte_length, start_tick, end_tick, proposal)`

**戻り値** `DraftCoreScaleOutput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L70) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L61)

## write_draft_core_velocity_batch

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_velocity_batch) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_velocity_batch) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_velocity_batch)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

1 つの候補者を特定の直接のクリップ所有者にピンクされたスコアで準備します。

~~~python
write_draft_core_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int, edits: Sequence[DraftClipVelocityEdit]) -> DraftCoreVelocityOutput
~~~

**呼び出し方** `write_draft_core_velocity_batch(source, expected, max_byte_length, edits)`

**戻り値** `DraftCoreVelocityOutput`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L29) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/python/tests/test_tool_negotiation.py#L345)
