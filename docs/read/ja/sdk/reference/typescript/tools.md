<a id="typescript--discover-tools-and-propose-edits"></a>
# TypeScript · ツールを発見し、編集を提案する

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/tools.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/typescript/tools.md)



ツールを発見し、編集を提案する

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [checkDraftToolParameterProposal](#checkdrafttoolparameterproposal) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftClipVelocityEdit](#draftclipvelocityedit) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [DraftGlobalMixBatchPreview](#draftglobalmixbatchpreview) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [DraftGlobalMixInventory](#draftglobalmixinventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [DraftGlobalMixParameterQuery](#draftglobalmixparameterquery) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftGlobalMixParameterSelection](#draftglobalmixparameterselection) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftNoteSplit](#draftnotesplit) | 長い1音を複数の打点に変える提案を受け取りたい。 | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [DraftOstfpScaleHost](#draftostfpscalehost) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOwnedVelocityChange](#draftownedvelocitychange) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [DraftScaleAddition](#draftscaleaddition) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい。 | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [DraftScalePlacement](#draftscaleplacement) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい。 | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [DraftSplitNote](#draftsplitnote) | 長い1音を複数の打点に変える提案を受け取りたい。 | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [DraftToolParameter](#drafttoolparameter) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterBlock](#drafttoolparameterblock) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftToolParameterCatalog](#drafttoolparametercatalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterDecision](#drafttoolparameterdecision) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftToolTake](#drafttooltake) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。 | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [DraftVelocityChange](#draftvelocitychange) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [DraftVelocityCompRegion](#draftvelocitycompregion) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。 | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [DraftVelocityHost](#draftvelocityhost) | ホスト側で強弱変更のプレビュー、確定、取り消しを管理したい。 | プロジェクトと改訂に結び付いた編集案を保持し、選択からUndoまでを扱える。 |
| [DraftVelocityOwnerNotes](#draftvelocityownernotes) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい。 | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [DraftVelocityOwnerSpan](#draftvelocityownerspan) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい。 | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [DraftVelocityScopeNote](#draftvelocityscopenote) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。 | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [DraftVelocityWriteTarget](#draftvelocitywritetarget) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [draftVst3ToolDiscoveryId](#draftvst3tooldiscoveryid) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [encodeDraftScaleContext](#encodedraftscalecontext) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [encodeDraftToolProposalRequest](#encodedrafttoolproposalrequest) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [inspectDraftCoreCompNoteLinks](#inspectdraftcorecompnotelinks) | Compのどの出力ノートが元テイクのノートに由来するか追いたい。 | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [negotiateDraftTool](#negotiatedrafttool) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [parseDraftGlobalMixInventory](#parsedraftglobalmixinventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [parseDraftNoteSplits](#parsedraftnotesplits) | 長い1音を複数の打点に変える提案を受け取りたい。 | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [parseDraftScaleAdditions](#parsedraftscaleadditions) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい。 | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [parseDraftToolDescription](#parsedrafttooldescription) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。 | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [parseDraftToolParameterCatalog](#parsedrafttoolparametercatalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい。 | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [parseDraftToolProposalRequest](#parsedrafttoolproposalrequest) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [parseDraftVelocityChanges](#parsedraftvelocitychanges) | ツールの強弱案がどのノートを変えるか確認したい。 | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [planDraftVelocityClipEdits](#plandraftvelocityclipedits) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [previewDraftGlobalMixBatch](#previewdraftglobalmixbatch) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [ProjectSyncClient](#projectsyncclient) | Toolの裏側のビューを更新しながら遅延した応答を破棄したい | 最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。 |
| [ProjectSyncHost](#projectsynchost) | 同じ曲を開いている複数のToolへ確定済みの編集を知らせたい | 購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。 |
| [ProjectSyncSnapshot](#projectsyncsnapshot) | 表示範囲外の和声などを同じ改訂で読み直したい | 購読IDと改訂に結び付いた読み取り専用のビューを得る。 |
| [readDraftScaleContext](#readdraftscalecontext) | 選択した小節のコードとスケールをツールへ渡したい。 | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [resolveDraftCoreCompOutputNotes](#resolvedraftcorecompoutputnotes) | Compのどの出力ノートが元テイクのノートに由来するか追いたい。 | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [resolveDraftCoreVelocityCompSpans](#resolvedraftcorevelocitycompspans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。 | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolveDraftVelocityCompSpans](#resolvedraftvelocitycompspans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。 | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolveDraftVelocityOwnerNotes](#resolvedraftvelocityownernotes) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい。 | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolveDraftVelocityOwnerSpans](#resolvedraftvelocityownerspans) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい。 | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolveDraftVelocityScope](#resolvedraftvelocityscope) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。 | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [resolveDraftVelocityTargetRange](#resolvedraftvelocitytargetrange) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。 | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [selectDraftGlobalMixParameters](#selectdraftglobalmixparameters) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [stageDraftNoteSplits](#stagedraftnotesplits) | ノートの分割案にIDを割り当て、確定前に競合を確認したい。 | 元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。 |
| [stageDraftScaleAdditions](#stagedraftscaleadditions) | 既存スケールや別の編集と衝突しないことを確認してから追加したい。 | 改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。 |
| [ToolCapabilities](#toolcapabilities) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolOperation](#tooloperation) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい。 | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolProposalRequest](#toolproposalrequest) | 異なるツールへ同じ契約で編集案を依頼したい。 | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [writeDraftCoreCompOutputVelocities](#writedraftcorecompoutputvelocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい。 | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [writeDraftCoreNoteSplits](#writedraftcorenotesplits) | 単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい | 指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。 |
| [writeDraftCoreNoteVelocities](#writedraftcorenotevelocities) | 単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい | 指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。 |
| [writeDraftCoreScaleAdditions](#writedraftcorescaleadditions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。 | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [writeDraftCoreVelocityBatch](#writedraftcorevelocitybatch) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |

## checkDraftToolParameterProposal

[EN](../../../../en/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal) · [ES](../../../../es/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal)

**使う場面**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

即時またはブロック内の変更案を、ホストが現在許可しているカタログと照合する。

~~~typescript
checkDraftToolParameterProposal(catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block?: DraftToolParameterBlock): DraftToolParameterDecision
~~~

**呼び出し方** `checkDraftToolParameterProposal(catalog, request, block)`

**戻り値** `DraftToolParameterDecision`

[宣言](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L41) · [操作の契約](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## DraftClipVelocityEdit

[EN](../../../../en/sdk/reference/typescript/tools.md#draftclipvelocityedit) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftclipvelocityedit) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftclipvelocityedit)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
DraftClipVelocityEdit
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `selectedNoteIds: readonly string[]` | — |
| `changes: readonly DraftVelocityChange[]` | — |

**この型を使う操作** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) · [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) · [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch)

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L25)

## DraftGlobalMixBatchPreview

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview)

**使う場面**　複数機器に対する変更案を確定前に確かめたい。

**得られるもの**　改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

一括案と各対象に対する読み取り専用の検証結果。

~~~typescript
type DraftGlobalMixBatchPreview = { readonly status: "checked" | "unchanged" | "rejected"; readonly projectRevision: number; readonly targets: readonly TargetPreview[] } | { readonly status: "invalid-proposal" | "wrong-target" | "stale" }
~~~

**この型を使う操作** [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch)

[宣言](../../../../../../sdk/typescript/src/tool-global-batch.ts#L19)

## DraftGlobalMixInventory

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixinventory) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixinventory)

**使う場面**　ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい。

**得られるもの**　一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストが許可した単一のプロジェクト改訂のミックス一覧。

~~~typescript
DraftGlobalMixInventory
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: 1` | — |
| `projectId: string` | — |
| `projectRevision: number` | — |
| `tracks: readonly Track[]` | — |
| `routingGraph: { readonly connections: readonly Connection[]; readonly externalEndpoints?: readonly ExternalEndpoint[] }` | — |

**この型を使う操作** [parseDraftGlobalMixInventory](tools.md#parsedraftglobalmixinventory) · [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch) · [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[宣言](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L46) · [操作の契約](../../API_REFERENCE.md#read-a-global-mix-inventory)

## DraftGlobalMixParameterQuery

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixparameterquery) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixparameterquery) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixparameterquery)

**使う場面**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストが明示した情報と、許可済みのParameter Catalogに対する完全一致の条件。

~~~typescript
DraftGlobalMixParameterQuery
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `trackId?: string` | — |
| `trackType?: Track["trackType"]` | — |
| `roleId?: string` | — |
| `routesToTrackId?: string` | — |
| `instanceId?: string` | — |
| `format?: string` | — |
| `pluginId?: string` | — |
| `pluginKind?: Plugin["kind"]` | — |
| `manufacturer?: string` | — |
| `productName?: string` | — |
| `semanticId?: string` | — |
| `semanticSource?: "vendor" \| "adapter" \| "host"` | — |
| `parameterType?: "number" \| "boolean" \| "choice"` | — |
| `unit?: string` | — |
| `writableOnly?: boolean` | — |

**この型を使う操作** [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[宣言](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L211)

## DraftGlobalMixParameterSelection

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixparameterselection) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixparameterselection) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixparameterselection)

**使う場面**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

単一のプロジェクト改訂と各インスタンスのカタログ改訂にひも付く、選択済みのパラメーターID。

~~~typescript
DraftGlobalMixParameterSelection
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `projectId: string` | — |
| `projectRevision: number` | — |
| `targets: readonly { readonly trackId: string; readonly instanceId: string; readonly format: string; readonly pluginId: string; readonly catalogRevision: number; readonly parameterId: string; }[]` | — |

**この型を使う操作** [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[宣言](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L230)

## DraftNoteSplit

[EN](../../../../en/sdk/reference/typescript/tools.md#draftnotesplit) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftnotesplit) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftnotesplit)

**使う場面**　長い1音を複数の打点に変える提案を受け取りたい。

**得られるもの**　元ノートに対応する分割片の開始・終了と強さを読み取れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
DraftNoteSplit
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `noteId: string` | — |
| `strokes: readonly { readonly startTick: number; readonly endTick: number; readonly velocity: number }[]` | — |

**この型を使う操作** [parseDraftNoteSplits](tools.md#parsedraftnotesplits)

[宣言](../../../../../../sdk/typescript/src/tool-note-split.ts#L14)

## DraftOstfpScaleHost

[EN](../../../../en/sdk/reference/typescript/tools.md#draftostfpscalehost) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftostfpscalehost) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftostfpscalehost)

**使う場面**　選択範囲のスケール編集をホストの確定・Undoに結び付けたい。

**得られるもの**　選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

メモリホスト 1 OSTFP ドキュメントオーナーは持続可能な保管を所有しています。

~~~typescript
DraftOstfpScaleHost
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean } = {}): DraftOstfpScaleHost` | — |
| `snapshot(): { revision: number; archive: ByteSequence; }` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 |
| `select(startTick: number, endTick: number): Promise<ScaleSelection>` | 操作対象を選び、その時点の状態に結び付いた選択を取得する。 |
| `stage(selection: ScaleSelection, proposal: Uint8Array): Promise<object>` | 選択に対する提案を検査し、確定前の編集トランザクションを作る。 |
| `commit(transaction: object): { revision: number; archive: ByteSequence; }` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 |
| `discard(transaction: object): boolean` | 確定前の編集案を取り下げる。 |
| `undo(): { revision: number; archive: ByteSequence; }` | 確定した直前の編集を取り消して復元後の状態を得る。 |

[宣言](../../../../../../sdk/typescript/src/tool-scale-host.ts#L10) · [操作の契約](../../API_REFERENCE.md#note-split-editing)

## DraftOwnedVelocityChange

[EN](../../../../en/sdk/reference/typescript/tools.md#draftownedvelocitychange) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftownedvelocitychange) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftownedvelocitychange)

**使う場面**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
DraftOwnedVelocityChange
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `change: DraftVelocityChange` | — |

**この型を使う操作** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L204)

## DraftScaleAddition

[EN](../../../../en/sdk/reference/typescript/tools.md#draftscaleaddition) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftscaleaddition) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftscaleaddition)

**使う場面**　受け取ったスケール案が、選択小節のどこに配置されるか確認したい。

**得られるもの**　追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
DraftScaleAddition
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `tonic: { readonly step: string; readonly alter: number }` | — |
| `intervals: readonly number[]` | — |

**この型を使う操作** [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L7)

## DraftScalePlacement

[EN](../../../../en/sdk/reference/typescript/tools.md#draftscaleplacement) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftscaleplacement) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftscaleplacement)

**使う場面**　受け取ったスケール案が、選択小節のどこに配置されるか確認したい。

**得られるもの**　追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
DraftScalePlacement
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |

**この型を使う操作** [readDraftScaleContext](tools.md#readdraftscalecontext) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L15)

## DraftSplitNote

[EN](../../../../en/sdk/reference/typescript/tools.md#draftsplitnote) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftsplitnote) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftsplitnote)

**使う場面**　長い1音を複数の打点に変える提案を受け取りたい。

**得られるもの**　元ノートに対応する分割片の開始・終了と強さを読み取れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
DraftSplitNote
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `noteId: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |

**この型を使う操作** [parseDraftNoteSplits](tools.md#parsedraftnotesplits) · [stageDraftNoteSplits](tools.md#stagedraftnotesplits)

[宣言](../../../../../../sdk/typescript/src/tool-note-split.ts#L8)

## DraftToolParameter

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparameter) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparameter) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparameter)

**使う場面**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストが現在の読み取り権限で公開するパラメーター。

~~~typescript
type DraftToolParameter = ParameterFields & ( { readonly type: "number"; readonly value?: number; readonly minimum: number; readonly maximum: number; readonly unit: string; readonly conversion?: { readonly kind: "linear"; readonly nativeUnit: string; readonly nativeMinimum: number; readonly nativeMaximum: number } } | { readonly type: "boolean"; readonly value?: boolean } | { readonly type: "choice"; readonly value?: string; readonly choices: readonly { readonly id: string; readonly label: string }[] } )
~~~

[宣言](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L18)

## DraftToolParameterBlock

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparameterblock) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparameterblock) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparameterblock)

**使う場面**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストが発行するオートメーションブロック。フレーム数は正のuint32。

~~~typescript
DraftToolParameterBlock
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `frameCount: number` | — |
| `linearParameterIds?: readonly string[]` | — |

**この型を使う操作** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal)

[宣言](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L5) · [操作の契約](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolParameterCatalog

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparametercatalog) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparametercatalog)

**使う場面**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

開いているプロジェクト、プラグインインスタンス、カタログ改訂を一つずつ特定する型付きスナップショット。

~~~typescript
DraftToolParameterCatalog
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: 1` | — |
| `projectId: string` | — |
| `instanceId: string` | — |
| `projectRevision: number` | — |
| `catalogRevision: number` | — |
| `plugin: { readonly format: string; readonly pluginId: string }` | — |
| `parameters: readonly DraftToolParameter[]` | — |

**この型を使う操作** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) · [parseDraftToolParameterCatalog](tools.md#parsedrafttoolparametercatalog)

[宣言](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L28) · [操作の契約](../../API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## DraftToolParameterDecision

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparameterdecision) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparameterdecision) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparameterdecision)

**使う場面**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

型付き変更案を確認してネイティブ側へ渡す前の判定結果。

~~~typescript
type DraftToolParameterDecision = "checked" | "unchanged" | "invalid-proposal" | "wrong-target" | "denied" | "stale" | "catalog-changed" | "invalid-value" | "stale-block" | "invalid-point"
~~~

**この型を使う操作** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal)

[宣言](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L12) · [操作の契約](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolTake

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttooltake) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttooltake) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttooltake)

**使う場面**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
DraftToolTake
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `takeId: string` | — |
| `notes: readonly { readonly id: string; readonly velocity?: number; readonly velocityDeviation?: number; readonly [field: string]: unknown; }[]` | — |

**この型を使う操作** [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L7)

## DraftVelocityChange

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocitychange) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocitychange) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocitychange)

**使う場面**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
DraftVelocityChange
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `noteId: string` | — |
| `before: number \| null` | — |
| `after: number` | — |

**この型を使う操作** [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) · [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) · [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L19) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityCompRegion

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocitycompregion) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocitycompregion) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocitycompregion)

**使う場面**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
type DraftVelocityCompRegion = | { readonly kind: "source"; readonly startTick: number; readonly durationTicks: number; readonly takeId: string; readonly clipId: string } | { readonly kind: "silence"; readonly startTick: number; readonly durationTicks: number }
~~~

**この型を使う操作** [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans)

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L80)

## DraftVelocityHost

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityhost) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityhost) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityhost)

**使う場面**　ホスト側で強弱変更のプレビュー、確定、取り消しを管理したい。

**得られるもの**　プロジェクトと改訂に結び付いた編集案を保持し、選択からUndoまでを扱える。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

In-memory host は 1 つのプロジェクト インスタンスと 1 つの編集可能な Take の参照です。

~~~typescript
DraftVelocityHost
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(take: DraftToolTake): DraftVelocityHost` | — |
| `snapshot(): { revision: number; take: DraftToolTake; }` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 |
| `select(noteIds: readonly string[]): Selection` | 操作対象を選び、その時点の状態に結び付いた選択を取得する。 |
| `stage(selection: Selection, changes: readonly DraftVelocityChange[]): object` | 選択に対する提案を検査し、確定前の編集トランザクションを作る。 |
| `commit(transaction: object): { revision: number; take: DraftToolTake; }` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 |
| `discard(transaction: object): boolean` | 確定前の編集案を取り下げる。 |
| `undo(): { revision: number; take: DraftToolTake; }` | 確定した直前の編集を取り消して復元後の状態を得る。 |

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L380) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityOwnerNotes

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityownernotes) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityownernotes) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityownernotes)

**使う場面**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
DraftVelocityOwnerNotes
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `notes: readonly DraftVelocityScopeNote[]` | — |
| `selectedNoteIds?: readonly string[]` | — |

**この型を使う操作** [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes)

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L194)

## DraftVelocityOwnerSpan

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityownerspan) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityownerspan) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityownerspan)

**使う場面**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
DraftVelocityOwnerSpan
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `startTick: number` | — |
| `endTick: number` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `takeId: string` | — |

**この型を使う操作** [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) · [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) · [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) · [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans)

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L72)

## DraftVelocityScopeNote

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityscopenote) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityscopenote) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityscopenote)

**使う場面**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
DraftVelocityScopeNote
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `velocity?: number \| null` | — |

**この型を使う操作** [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope)

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L66)

## DraftVelocityWriteTarget

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocitywritetarget) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocitywritetarget) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocitywritetarget)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
DraftVelocityWriteTarget
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `targetTrackId: string` | — |
| `targetClipId: string` | — |

**この型を使う操作** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L199)

## draftVst3ToolDiscoveryId

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
draftVst3ToolDiscoveryId: "20fda269-4a56-44e5-9749-5ef691965433"
~~~

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L4) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encodeDraftScaleContext

[EN](../../../../en/sdk/reference/typescript/tools.md#encodedraftscalecontext) · [ES](../../../../es/sdk/reference/typescript/tools.md#encodedraftscalecontext) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#encodedraftscalecontext)

**使う場面**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

IScaleProposal のための公開修正 1 リクエストフィールドのみを入力します。

~~~typescript
encodeDraftScaleContext(context: ReturnType<typeof readDraftScaleContext>): Uint8Array
~~~

**呼び出し方** `encodeDraftScaleContext(context)`

**戻り値** `Uint8Array`

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L54) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## encodeDraftToolProposalRequest

[EN](../../../../en/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest) · [ES](../../../../es/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

通話者のオリジナルの JSON 入力バイトで合意された操作を暗号化します。

~~~typescript
encodeDraftToolProposalRequest(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>, operation: string, input: Uint8Array): Uint8Array
~~~

**呼び出し方** `encodeDraftToolProposalRequest(host, tool, target, features, operation, input)`

**戻り値** `Uint8Array`

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L45) · [操作の契約](../../API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L30)

## inspectDraftCoreCompNoteLinks

[EN](../../../../en/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks) · [ES](../../../../es/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks)

**使う場面**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

選択した Comp の宣言されたソースから出力へのノートリンクを順序で読む。

~~~typescript
inspectDraftCoreCompNoteLinks(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string): Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>
~~~

**呼び出し方** `inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)`

**戻り値** `Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L95) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L501)

## negotiateDraftTool

[EN](../../../../en/sdk/reference/typescript/tools.md#negotiatedrafttool) · [ES](../../../../es/sdk/reference/typescript/tools.md#negotiatedrafttool) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#negotiatedrafttool)

**使う場面**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

現在のホストターゲットの共有契約と取引を選択します。

~~~typescript
negotiateDraftTool(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>): Readonly<{ revision: number; operations: readonly string[]; }> | null
~~~

**呼び出し方** `negotiateDraftTool(host, tool, target, features)`

**戻り値** `Readonly<{ revision: number; operations: readonly string[]; }> | null`

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L87) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L147)

## parseDraftGlobalMixInventory

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory)

**使う場面**　ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい。

**得られるもの**　一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

トラックや機器を選ぶ前に、ローカルのパイプまたはMCPの一覧を検証します。

~~~typescript
parseDraftGlobalMixInventory(source: Uint8Array): DraftGlobalMixInventory
~~~

**呼び出し方** `parseDraftGlobalMixInventory(source)`

**戻り値** `DraftGlobalMixInventory`

[宣言](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L157) · [操作の契約](../../API_REFERENCE.md#read-a-global-mix-inventory) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L15)

## parseDraftNoteSplits

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftnotesplits) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftnotesplits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftnotesplits)

**使う場面**　長い1音を複数の打点に変える提案を受け取りたい。

**得られるもの**　元ノートに対応する分割片の開始・終了と強さを読み取れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストの選択されたノートインターバルのスナップショットに対して提案された衝撃をチェックします。

~~~typescript
parseDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[]): readonly DraftNoteSplit[]
~~~

**呼び出し方** `parseDraftNoteSplits(source, selectedNotes)`

**戻り値** `readonly DraftNoteSplit[]`

[宣言](../../../../../../sdk/typescript/src/tool-note-split.ts#L445) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L333)

## parseDraftScaleAdditions

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftscaleadditions) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftscaleadditions)

**使う場面**　受け取ったスケール案が、選択小節のどこに配置されるか確認したい。

**得られるもの**　追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホスト所有の半オープンスコアチック範囲のためのデコード追加。

~~~typescript
parseDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number): readonly DraftScaleAddition[]
~~~

**呼び出し方** `parseDraftScaleAdditions(source, startTick, endTick)`

**戻り値** `readonly DraftScaleAddition[]`

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L136) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L146)

## parseDraftToolDescription

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedrafttooldescription) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedrafttooldescription) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedrafttooldescription)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

交渉を試みる前に、 UTF-8 の制限された説明器を解読します。

~~~typescript
parseDraftToolDescription(source: Uint8Array): ToolCapabilities
~~~

**呼び出し方** `parseDraftToolDescription(source)`

**戻り値** `ToolCapabilities`

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L65) · [操作の契約](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check-parameter-pipe-client.mjs#L52)

## parseDraftToolParameterCatalog

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog)

**使う場面**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

上限内のドラフト版パラメーターカタログを読み、値が宣言された範囲や選択肢に収まるか検証する。

~~~typescript
parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog
~~~

**呼び出し方** `parseDraftToolParameterCatalog(source)`

**戻り値** `DraftToolParameterCatalog`

[宣言](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L122) · [操作の契約](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L11)

## parseDraftToolProposalRequest

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

一般的な要請のみを有効にします。操作アダプターは入力を有効にします。

~~~typescript
parseDraftToolProposalRequest(source: Uint8Array): ToolProposalRequest
~~~

**呼び出し方** `parseDraftToolProposalRequest(source)`

**戻り値** `ToolProposalRequest`

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L32) · [操作の契約](../../API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## parseDraftVelocityChanges

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftvelocitychanges) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftvelocitychanges) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftvelocitychanges)

**使う場面**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

提案された変更のみを削除します。選択とプロジェクトアイデンティティはホストに属します。

~~~typescript
parseDraftVelocityChanges(source: Uint8Array): readonly DraftVelocityChange[]
~~~

**呼び出し方** `parseDraftVelocityChanges(source)`

**戻り値** `readonly DraftVelocityChange[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L361) · [操作の契約](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L263)

## planDraftVelocityClipEdits

[EN](../../../../en/sdk/reference/typescript/tools.md#plandraftvelocityclipedits) · [ES](../../../../es/sdk/reference/typescript/tools.md#plandraftvelocityclipedits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#plandraftvelocityclipedits)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホスト所有の有効な候補者を明確に直接スコア目的地に結びつける。

~~~typescript
planDraftVelocityClipEdits(candidates: ReturnType<typeof resolveDraftVelocityOwnerNotes>, targets: readonly DraftVelocityWriteTarget[], proposals: readonly DraftOwnedVelocityChange[]): readonly DraftClipVelocityEdit[]
~~~

**呼び出し方** `planDraftVelocityClipEdits(candidates, targets, proposals)`

**戻り値** `readonly DraftClipVelocityEdit[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L209) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L272)

## previewDraftGlobalMixBatch

[EN](../../../../en/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch) · [ES](../../../../es/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch)

**使う場面**　複数機器に対する変更案を確定前に確かめたい。

**得られるもの**　改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

一括案を確認する前に、指定したパラメーターを現在のカタログ値と権限に照らします。

~~~typescript
previewDraftGlobalMixBatch(inventory: DraftGlobalMixInventory, request: ToolProposalRequest): DraftGlobalMixBatchPreview
~~~

**呼び出し方** `previewDraftGlobalMixBatch(inventory, request)`

**戻り値** `DraftGlobalMixBatchPreview`

[宣言](../../../../../../sdk/typescript/src/tool-global-batch.ts#L65) · [操作の契約](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L37)

## ProjectSyncClient

[EN](../../../../en/sdk/reference/typescript/tools.md#projectsyncclient) · [ES](../../../../es/sdk/reference/typescript/tools.md#projectsyncclient) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#projectsyncclient)

**使う場面**　Toolの裏側のビューを更新しながら遅延した応答を破棄したい。

**得られるもの**　最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

1つのTool購読について、現在読み取れる最新ビューを管理します。再接続時は新しいクライアントを使います。

~~~typescript
ProjectSyncClient
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(initial: ProjectSyncSnapshot): ProjectSyncClient` | — |
| `get snapshot: ProjectSyncSnapshot \| undefined` | 現在有効なビューです。更新待ちや切断後は取得できません。 |
| `notify(notice: Omit<ProjectSyncSnapshot, "view">): boolean` | 新しい通知を反映して古いビューを隠します。重複や他の購読の通知は無視します。 |
| `readRequest(): Omit<ProjectSyncSnapshot, "view"> \| undefined` | ホストからビューを取得するための購読と最低改訂です。 |
| `accept(snapshot: ProjectSyncSnapshot): boolean` | ホストが権限と編集範囲を確認した提案を受理する。 最新の取得要求を満たす完全な応答だけを採用します。 |
| `disconnect(): void` | ビューを隠し、この接続への以後の応答を無視します。 |

[宣言](../../../../../../sdk/typescript/src/tool-project-sync.ts#L113) · [操作の契約](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[EN](../../../../en/sdk/reference/typescript/tools.md#projectsynchost) · [ES](../../../../es/sdk/reference/typescript/tools.md#projectsynchost) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#projectsynchost)

**使う場面**　同じ曲を開いている複数のToolへ確定済みの編集を知らせたい。

**得られるもの**　購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

シリアル化、プロセス内のプロジェクト同期ホスト 1 つのユニークに特定されたオープンプロジェクト。

~~~typescript
ProjectSyncHost
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(instanceId: string, views: ReadonlyMap<string, ByteSequence>): ProjectSyncHost` | — |
| `get projectRevision: number` | — |
| `subscribe(scope: string): ProjectSyncSnapshot` | ホスト認定範囲を記録し、1 つの操作で最初のスナップショットを返します。 |
| `replaceSubscription(subscriptionId: string, scope: string): ProjectSyncSnapshot` | 有効な購読を差し替え、現在の改訂から新たに許可された範囲のビューだけを返します。 |
| `notice(subscriptionId: string, afterRevision: number): Omit<ProjectSyncSnapshot, "view"> \| undefined` | 消費せずに最新の通話通知を返す; 通話者はオーディオとUIの焦点の外で調査します。 |
| `read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot` | 指定の名前空間に保存されたチェックポイントを読み込む。 現在の修正案の完全な認定見解を参照してください。 |
| `publishCommitted(expectedRevision: number, views: ReadonlyMap<string, ByteSequence>): number` | すべてのプロジェクションをコミットエディットまたは Undo に掲載します。No-op と rejected エディションはこれを呼ばないべきです。 |
| `unsubscribe(subscriptionId: string): void` | 1 サブスクリプションをキャンセル新しいアイデンティティを再登録する。 |
| `close(): void` | 利用が終わったSQLite保存先との接続を閉じる。 すべてのサブスクリプションを終了し、その後の読書を拒否します。 |

[宣言](../../../../../../sdk/typescript/src/tool-project-sync.ts#L11) · [操作の契約](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## ProjectSyncSnapshot

[EN](../../../../en/sdk/reference/typescript/tools.md#projectsyncsnapshot) · [ES](../../../../es/sdk/reference/typescript/tools.md#projectsyncsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#projectsyncsnapshot)

**使う場面**　表示範囲外の和声などを同じ改訂で読み直したい。

**得られるもの**　購読IDと改訂に結び付いた読み取り専用のビューを得る。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
ProjectSyncSnapshot
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `subscriptionId: string` | — |
| `projectRevision: number` | — |
| `view: ByteSequence` | — |

[宣言](../../../../../../sdk/typescript/src/tool-project-sync.ts#L4) · [操作の契約](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## readDraftScaleContext

[EN](../../../../en/sdk/reference/typescript/tools.md#readdraftscalecontext) · [ES](../../../../es/sdk/reference/typescript/tools.md#readdraftscalecontext) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#readdraftscalecontext)

**使う場面**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

彼らの著名な順序でコア・ハーモニーの交差点を読む。

~~~typescript
readDraftScaleContext(source: Uint8Array, maxByteLength: number, startTick: number, endTick: number): { original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }
~~~

**呼び出し方** `readDraftScaleContext(source, maxByteLength, startTick, endTick)`

**戻り値** `{ original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }`

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L21) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## resolveDraftCoreCompOutputNotes

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes)

**使う場面**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

明示的に選択されたノートを、選択した Comp の著作出力クリップに置く。

~~~typescript
resolveDraftCoreCompOutputNotes(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, noteIds: readonly string[]): readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]
~~~

**呼び出し方** `resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)`

**戻り値** `readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L104) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L453)

## resolveDraftCoreVelocityCompSpans

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans)

**使う場面**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホストによって選択された Comp を見る前に Core Take Group を有効にします。

~~~typescript
resolveDraftCoreVelocityCompSpans(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**呼び出し方** `resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)`

**戻り値** `readonly DraftVelocityOwnerSpan[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L86) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L423)

## resolveDraftVelocityCompSpans

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans)

**使う場面**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホストによって選択された Core Comp 地域リストを編集可能な所有権スペースにプロジェクトします。

~~~typescript
resolveDraftVelocityCompSpans(trackId: string, regions: readonly DraftVelocityCompRegion[], startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**呼び出し方** `resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)`

**戻り値** `readonly DraftVelocityOwnerSpan[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L171) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L409)

## resolveDraftVelocityOwnerNotes

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes)

**使う場面**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

各採択された所有権の間隔にノート候補者を解決する。

~~~typescript
resolveDraftVelocityOwnerNotes(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[], owners: readonly DraftVelocityOwnerNotes[], defaultVelocity: number): readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]
~~~

**呼び出し方** `resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)`

**戻り値** `readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L248) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L266)

## resolveDraftVelocityOwnerSpans

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans)

**使う場面**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

編集範囲を分割するには、ホストの採用されたTake/Clip所有権を使用します。

~~~typescript
resolveDraftVelocityOwnerSpans(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[]): readonly DraftVelocityOwnerSpan[]
~~~

**呼び出し方** `resolveDraftVelocityOwnerSpans(startTick, endTick, spans)`

**戻り値** `readonly DraftVelocityOwnerSpan[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L263) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L260)

## resolveDraftVelocityScope

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocityscope) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocityscope) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocityscope)

**使う場面**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホストで供給される範囲をアクティブタックで解決し、欠けているスピードを現実化しない。

~~~typescript
resolveDraftVelocityScope(notes: readonly DraftVelocityScopeNote[], startTick: number, endTick: number, defaultVelocity: number, selectedNoteIds?: readonly string[]): readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]
~~~

**呼び出し方** `resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds)`

**戻り値** `readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L324) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L228)

## resolveDraftVelocityTargetRange

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange)

**使う場面**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スコア ティックで ID によって Core Chord または Section を解決します。

~~~typescript
resolveDraftVelocityTargetRange(source: Uint8Array, maxByteLength: number, kind: "chord" | "section", id: string, bounds?: { readonly startTick: number; readonly endTick: number }): Readonly<{ startTick: number; endTick: number; }> | null
~~~

**呼び出し方** `resolveDraftVelocityTargetRange(source, maxByteLength, kind, id, bounds)`

**戻り値** `Readonly<{ startTick: number; endTick: number; }> | null`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L291) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L243)

## selectDraftGlobalMixParameters

[EN](../../../../en/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters) · [ES](../../../../es/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters)

**使う場面**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

検証済みの一覧から対象パラメーターを選びます。プロジェクトの内容は変わりません。

~~~typescript
selectDraftGlobalMixParameters(inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery = {}): DraftGlobalMixParameterSelection
~~~

**呼び出し方** `selectDraftGlobalMixParameters(inventory, query)`

**戻り値** `DraftGlobalMixParameterSelection`

[宣言](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L261) · [操作の契約](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L18)

## stageDraftNoteSplits

[EN](../../../../en/sdk/reference/typescript/tools.md#stagedraftnotesplits) · [ES](../../../../es/sdk/reference/typescript/tools.md#stagedraftnotesplits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#stagedraftnotesplits)

**使う場面**　ノートの分割案にIDを割り当て、確定前に競合を確認したい。

**得られるもの**　元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

同じプロジェクトレビューで提案にホストが提供するIDを割り当てる。

~~~typescript
stageDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[], expectedRevision: number, currentRevision: number, reservedIds: readonly string[], newNoteIds: readonly string[]): readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]
~~~

**呼び出し方** `stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)`

**戻り値** `readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]`

[宣言](../../../../../../sdk/typescript/src/tool-note-split.ts#L414) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L122)

## stageDraftScaleAdditions

[EN](../../../../en/sdk/reference/typescript/tools.md#stagedraftscaleadditions) · [ES](../../../../es/sdk/reference/typescript/tools.md#stagedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#stagedraftscaleadditions)

**使う場面**　既存スケールや別の編集と衝突しないことを確認してから追加したい。

**得られるもの**　改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストの現在の修正と既存のスケールの配置に対するステージ追加。

~~~typescript
stageDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number, expectedRevision: number, currentRevision: number, existing: readonly DraftScalePlacement[]): readonly DraftScaleAddition[]
~~~

**呼び出し方** `stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing)`

**戻り値** `readonly DraftScaleAddition[]`

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L90) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L151)

## ToolCapabilities

[EN](../../../../en/sdk/reference/typescript/tools.md#toolcapabilities) · [ES](../../../../es/sdk/reference/typescript/tools.md#toolcapabilities) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#toolcapabilities)

**使う場面**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
ToolCapabilities
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revisions: readonly number[]` | — |
| `operations: readonly ToolOperation[]` | — |

**この型を使う操作** [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) · [negotiateDraftTool](tools.md#negotiatedrafttool) · [parseDraftToolDescription](tools.md#parsedrafttooldescription)

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L19)

## ToolOperation

[EN](../../../../en/sdk/reference/typescript/tools.md#tooloperation) · [ES](../../../../es/sdk/reference/typescript/tools.md#tooloperation) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#tooloperation)

**使う場面**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
ToolOperation
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `operation: string` | — |
| `target: string` | — |
| `requiredHostFeatures: readonly string[]` | — |

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L13)

## ToolProposalRequest

[EN](../../../../en/sdk/reference/typescript/tools.md#toolproposalrequest) · [ES](../../../../es/sdk/reference/typescript/tools.md#toolproposalrequest) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#toolproposalrequest)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~typescript
ToolProposalRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: number` | — |
| `operation: string` | — |
| `target: string` | — |
| `input: unknown` | — |

**この型を使う操作** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) · [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) · [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch)

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L24)

## writeDraftCoreCompOutputVelocities

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities)

**使う場面**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スピード編集のみを、明示的に選択された Comp の著作出力に準備します。

~~~typescript
writeDraftCoreCompOutputVelocities(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方** `await writeDraftCoreCompOutputVelocities(source, expected, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L126) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L440)

## writeDraftCoreNoteSplits

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorenotesplits) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorenotesplits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorenotesplits)

**使う場面**　単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい。

**得られるもの**　指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../../../../../images/api/ja/note-split.svg)

単体Coreで800～1040 tickの音を、同じ高さの800～900 tickと920～1040 tickの2音に分けます。間の20 tickは休符です。

編集を準備して、基本的な単一のコア 5.4 スコアでノートをリダイレクトします。

~~~typescript
writeDraftCoreNoteSplits(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方** `await writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言](../../../../../../sdk/typescript/src/tool-note-split.ts#L20) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L336)

## writeDraftCoreNoteVelocities

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorenotevelocities) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorenotevelocities) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorenotevelocities)

**使う場面**　単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい。

**得られるもの**　指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../../../../../images/api/ja/velocity.svg)

単体Coreで1音目のベロシティを60から70に変え、未指定だった2音目には50を設定します。選択外の音は55のままです。

明示的に選択された直接クリップノートのための独立したコア編集を準備します。

~~~typescript
writeDraftCoreNoteVelocities(source: Uint8Array, maxByteLength: number, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>
~~~

**呼び出し方** `writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes)`

**戻り値** `Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L458) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L16)

## writeDraftCoreScaleAdditions

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorescaleadditions) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorescaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorescaleadditions)

**使う場面**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

単独スコアを構築し、選択したスケール範囲のみが拡張されます。

~~~typescript
writeDraftCoreScaleAdditions(source: Uint8Array, expectedIdentity: ArtifactIdentity, maxByteLength: number, startTick: number, endTick: number, proposal: Uint8Array): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方** `await writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L62) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L340)

## writeDraftCoreVelocityBatch

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

1 つの候補者を特定の直接のクリップ所有者にピンクされたスコアで準備します。

~~~typescript
writeDraftCoreVelocityBatch(source: Uint8Array, expected: ArtifactIdentity, maxByteLength: number, edits: readonly DraftClipVelocityEdit[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方** `await writeDraftCoreVelocityBatch(source, expected, maxByteLength, edits)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L43) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L524)
