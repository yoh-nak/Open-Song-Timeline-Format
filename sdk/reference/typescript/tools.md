# TypeScript · Discover tools and propose edits

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/tools.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/tools.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/tools.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/tools.md)

ツールを発見し、編集を提案する。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [checkDraftToolParameterProposal](#checkdrafttoolparameterproposal) | パラメーター変更案の権限、値、時刻を適用前に検査したい | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftClipVelocityEdit](#draftclipvelocityedit) | 複数クリップにまたがる強弱の変更をまとめて適用したい | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [DraftGlobalMixBatchPreview](#draftglobalmixbatchpreview) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [DraftGlobalMixInventory](#draftglobalmixinventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [DraftGlobalMixParameterQuery](#draftglobalmixparameterquery) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftGlobalMixParameterSelection](#draftglobalmixparameterselection) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [DraftNoteSplit](#draftnotesplit) | 長い1音を複数の打点に変える提案を受け取りたい | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [DraftOstfpScaleHost](#draftostfpscalehost) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftOwnedVelocityChange](#draftownedvelocitychange) | ツールの強弱案がどのノートを変えるか確認したい | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [DraftScaleAddition](#draftscaleaddition) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [DraftScalePlacement](#draftscaleplacement) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [DraftSplitNote](#draftsplitnote) | 長い1音を複数の打点に変える提案を受け取りたい | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [DraftToolParameter](#drafttoolparameter) | 許可されたプラグインの設定を、型や単位を確認して表示したい | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterBlock](#drafttoolparameterblock) | パラメーター変更案の権限、値、時刻を適用前に検査したい | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftToolParameterCatalog](#drafttoolparametercatalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [DraftToolParameterDecision](#drafttoolparameterdecision) | パラメーター変更案の権限、値、時刻を適用前に検査したい | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftToolTake](#drafttooltake) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [DraftVelocityChange](#draftvelocitychange) | ツールの強弱案がどのノートを変えるか確認したい | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [DraftVelocityCompRegion](#draftvelocitycompregion) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [DraftVelocityHost](#draftvelocityhost) | ホスト側で強弱変更のプレビュー、確定、取り消しを管理したい | プロジェクトと改訂に結び付いた編集案を保持し、選択からUndoまでを扱える。 |
| [DraftVelocityOwnerNotes](#draftvelocityownernotes) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [DraftVelocityOwnerSpan](#draftvelocityownerspan) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [DraftVelocityScopeNote](#draftvelocityscopenote) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [DraftVelocityWriteTarget](#draftvelocitywritetarget) | 複数クリップにまたがる強弱の変更をまとめて適用したい | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [draftVst3ToolDiscoveryId](#draftvst3tooldiscoveryid) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [encodeDraftScaleContext](#encodedraftscalecontext) | 選択した小節のコードとスケールをツールへ渡したい | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [encodeDraftToolProposalRequest](#encodedrafttoolproposalrequest) | 異なるツールへ同じ契約で編集案を依頼したい | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [inspectDraftCoreCompNoteLinks](#inspectdraftcorecompnotelinks) | Compのどの出力ノートが元テイクのノートに由来するか追いたい | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [negotiateDraftTool](#negotiatedrafttool) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [parseDraftGlobalMixInventory](#parsedraftglobalmixinventory) | ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい | 一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。 |
| [parseDraftNoteSplits](#parsedraftnotesplits) | 長い1音を複数の打点に変える提案を受け取りたい | 元ノートに対応する分割片の開始・終了と強さを読み取れる。 |
| [parseDraftScaleAdditions](#parsedraftscaleadditions) | 受け取ったスケール案が、選択小節のどこに配置されるか確認したい | 追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。 |
| [parseDraftToolDescription](#parsedrafttooldescription) | プラグイン名に頼らず、OSTFツールに対応しているかを発見したい | 公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。 |
| [parseDraftToolParameterCatalog](#parsedrafttoolparametercatalog) | 許可されたプラグインの設定を、型や単位を確認して表示したい | 値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。 |
| [parseDraftToolProposalRequest](#parsedrafttoolproposalrequest) | 異なるツールへ同じ契約で編集案を依頼したい | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [parseDraftVelocityChanges](#parsedraftvelocitychanges) | ツールの強弱案がどのノートを変えるか確認したい | 対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。 |
| [planDraftVelocityClipEdits](#plandraftvelocityclipedits) | 複数クリップにまたがる強弱の変更をまとめて適用したい | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |
| [previewDraftGlobalMixBatch](#previewdraftglobalmixbatch) | 複数機器に対する変更案を確定前に確かめたい | 改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。 |
| [ProjectSyncClient](#projectsyncclient) | Toolの裏側のビューを更新しながら遅延した応答を破棄したい | 最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。 |
| [ProjectSyncHost](#projectsynchost) | 同じ曲を開いている複数のToolへ確定済みの編集を知らせたい | 購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。 |
| [ProjectSyncSnapshot](#projectsyncsnapshot) | 表示範囲外の和声などを同じ改訂で読み直したい | 購読IDと改訂に結び付いた読み取り専用のビューを得る。 |
| [readDraftScaleContext](#readdraftscalecontext) | 選択した小節のコードとスケールをツールへ渡したい | 区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。 |
| [resolveDraftCoreCompOutputNotes](#resolvedraftcorecompoutputnotes) | Compのどの出力ノートが元テイクのノートに由来するか追いたい | テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。 |
| [resolveDraftCoreVelocityCompSpans](#resolvedraftcorevelocitycompspans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolveDraftVelocityCompSpans](#resolvedraftvelocitycompspans) | テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい | Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。 |
| [resolveDraftVelocityOwnerNotes](#resolvedraftvelocityownernotes) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolveDraftVelocityOwnerSpans](#resolvedraftvelocityownerspans) | 選択範囲をテイクやトラックの所有者ごとに分けて編集したい | 所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。 |
| [resolveDraftVelocityScope](#resolvedraftvelocityscope) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [resolveDraftVelocityTargetRange](#resolvedraftvelocitytargetrange) | トラック・テイク・選択範囲の指定から編集可能なノートを決めたい | 指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。 |
| [selectDraftGlobalMixParameters](#selectdraftglobalmixparameters) | ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい | 条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。 |
| [stageDraftNoteSplits](#stagedraftnotesplits) | ノートの分割案にIDを割り当て、確定前に競合を確認したい | 元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。 |
| [stageDraftScaleAdditions](#stagedraftscaleadditions) | 既存スケールや別の編集と衝突しないことを確認してから追加したい | 改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。 |
| [ToolCapabilities](#toolcapabilities) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolOperation](#tooloperation) | 自作ホストで、選択範囲の編集に対応するツールだけを提示したい | ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。 |
| [ToolProposalRequest](#toolproposalrequest) | 異なるツールへ同じ契約で編集案を依頼したい | 合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。 |
| [writeDraftCoreCompOutputVelocities](#writedraftcorecompoutputvelocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [writeDraftCoreNoteSplits](#writedraftcorenotesplits) | 単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい | 指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。 |
| [writeDraftCoreNoteVelocities](#writedraftcorenotevelocities) | 単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい | 指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。 |
| [writeDraftCoreScaleAdditions](#writedraftcorescaleadditions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [writeDraftCoreVelocityBatch](#writedraftcorevelocitybatch) | 複数クリップにまたがる強弱の変更をまとめて適用したい | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |

## checkDraftToolParameterProposal

**使う場面 / When to use**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの / Outcome**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Check an immediate or block-scoped proposal against the host's current authorized catalog.

~~~typescript
checkDraftToolParameterProposal(catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block?: DraftToolParameterBlock): DraftToolParameterDecision
~~~

**呼び出し方 / Call** `checkDraftToolParameterProposal(catalog, request, block)`

**戻り値 / Returns** `DraftToolParameterDecision`

[宣言 / Source](../../../sdk/typescript/src/tool-parameter-proposal.ts#L41) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## DraftClipVelocityEdit

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
DraftClipVelocityEdit
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `selectedNoteIds: readonly string[]` | — |
| `changes: readonly DraftVelocityChange[]` | — |

**この型を使う操作 / Used by** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) · [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) · [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L25)

## DraftGlobalMixBatchPreview

**使う場面 / When to use**　複数機器に対する変更案を確定前に確かめたい。

**得られるもの / Outcome**　改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Read-only decision for one mix batch plus the individual target results.

~~~typescript
type DraftGlobalMixBatchPreview = { readonly status: "checked" | "unchanged" | "rejected"; readonly projectRevision: number; readonly targets: readonly TargetPreview[] } | { readonly status: "invalid-proposal" | "wrong-target" | "stale" }
~~~

**この型を使う操作 / Used by** [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch)

[宣言 / Source](../../../sdk/typescript/src/tool-global-batch.ts#L19)

## DraftGlobalMixInventory

**使う場面 / When to use**　ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい。

**得られるもの / Outcome**　一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

One host-authorized mix snapshot at a single project revision.

~~~typescript
DraftGlobalMixInventory
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: 1` | — |
| `projectId: string` | — |
| `projectRevision: number` | — |
| `tracks: readonly Track[]` | — |
| `routingGraph: { readonly connections: readonly Connection[]; readonly externalEndpoints?: readonly ExternalEndpoint[] }` | — |

**この型を使う操作 / Used by** [parseDraftGlobalMixInventory](tools.md#parsedraftglobalmixinventory) · [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch) · [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[宣言 / Source](../../../sdk/typescript/src/tool-global-inventory.ts#L46) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-global-mix-inventory)

## DraftGlobalMixParameterQuery

**使う場面 / When to use**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの / Outcome**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Exact-match filters over host-declared facts and authorized Parameter Catalogs.

~~~typescript
DraftGlobalMixParameterQuery
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[宣言 / Source](../../../sdk/typescript/src/tool-global-inventory.ts#L211)

## DraftGlobalMixParameterSelection

**使う場面 / When to use**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの / Outcome**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Selected parameter identities bound to one project revision and each instance's catalog revision.

~~~typescript
DraftGlobalMixParameterSelection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `projectId: string` | — |
| `projectRevision: number` | — |
| `targets: readonly { readonly trackId: string; readonly instanceId: string; readonly format: string; readonly pluginId: string; readonly catalogRevision: number; readonly parameterId: string; }[]` | — |

**この型を使う操作 / Used by** [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[宣言 / Source](../../../sdk/typescript/src/tool-global-inventory.ts#L230)

## DraftNoteSplit

**使う場面 / When to use**　長い1音を複数の打点に変える提案を受け取りたい。

**得られるもの / Outcome**　元ノートに対応する分割片の開始・終了と強さを読み取れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
DraftNoteSplit
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `noteId: string` | — |
| `strokes: readonly { readonly startTick: number; readonly endTick: number; readonly velocity: number }[]` | — |

**この型を使う操作 / Used by** [parseDraftNoteSplits](tools.md#parsedraftnotesplits)

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L14)

## DraftOstfpScaleHost

**使う場面 / When to use**　選択範囲のスケール編集をホストの確定・Undoに結び付けたい。

**得られるもの / Outcome**　選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools) · [OSTFP](../../../docs/OVERVIEW.md#project)

In-memory host for one OSTFP document. The caller owns durable storage.

~~~typescript
DraftOstfpScaleHost
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean } = {}): DraftOstfpScaleHost` | — |
| `snapshot(): { revision: number; archive: ByteSequence; }` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 |
| `select(startTick: number, endTick: number): Promise<ScaleSelection>` | 操作対象を選び、その時点の状態に結び付いた選択を取得する。 |
| `stage(selection: ScaleSelection, proposal: Uint8Array): Promise<object>` | 選択に対する提案を検査し、確定前の編集トランザクションを作る。 |
| `commit(transaction: object): { revision: number; archive: ByteSequence; }` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 |
| `discard(transaction: object): boolean` | 確定前の編集案を取り下げる。 |
| `undo(): { revision: number; archive: ByteSequence; }` | 確定した直前の編集を取り消して復元後の状態を得る。 |

[宣言 / Source](../../../sdk/typescript/src/tool-scale-host.ts#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing)

## DraftOwnedVelocityChange

**使う場面 / When to use**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの / Outcome**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
DraftOwnedVelocityChange
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `change: DraftVelocityChange` | — |

**この型を使う操作 / Used by** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L204)

## DraftScaleAddition

**使う場面 / When to use**　受け取ったスケール案が、選択小節のどこに配置されるか確認したい。

**得られるもの / Outcome**　追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
DraftScaleAddition
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `tonic: { readonly step: string; readonly alter: number }` | — |
| `intervals: readonly number[]` | — |

**この型を使う操作 / Used by** [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L7)

## DraftScalePlacement

**使う場面 / When to use**　受け取ったスケール案が、選択小節のどこに配置されるか確認したい。

**得られるもの / Outcome**　追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
DraftScalePlacement
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |

**この型を使う操作 / Used by** [readDraftScaleContext](tools.md#readdraftscalecontext) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L15)

## DraftSplitNote

**使う場面 / When to use**　長い1音を複数の打点に変える提案を受け取りたい。

**得られるもの / Outcome**　元ノートに対応する分割片の開始・終了と強さを読み取れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
DraftSplitNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `noteId: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |

**この型を使う操作 / Used by** [parseDraftNoteSplits](tools.md#parsedraftnotesplits) · [stageDraftNoteSplits](tools.md#stagedraftnotesplits)

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L8)

## DraftToolParameter

**使う場面 / When to use**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの / Outcome**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

A parameter exposed by a host's current read grant.

~~~typescript
type DraftToolParameter = ParameterFields & ( { readonly type: "number"; readonly value?: number; readonly minimum: number; readonly maximum: number; readonly unit: string; readonly conversion?: { readonly kind: "linear"; readonly nativeUnit: string; readonly nativeMinimum: number; readonly nativeMaximum: number } } | { readonly type: "boolean"; readonly value?: boolean } | { readonly type: "choice"; readonly value?: string; readonly choices: readonly { readonly id: string; readonly label: string }[] } )
~~~

[宣言 / Source](../../../sdk/typescript/src/tool-parameter-catalog.ts#L18)

## DraftToolParameterBlock

**使う場面 / When to use**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの / Outcome**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

An automation block issued by the host, with a positive uint32 frame count.

~~~typescript
DraftToolParameterBlock
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `frameCount: number` | — |
| `linearParameterIds?: readonly string[]` | — |

**この型を使う操作 / Used by** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal)

[宣言 / Source](../../../sdk/typescript/src/tool-parameter-proposal.ts#L5) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolParameterCatalog

**使う場面 / When to use**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの / Outcome**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

A typed snapshot for one open project, plug-in instance and catalog revision.

~~~typescript
DraftToolParameterCatalog
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: 1` | — |
| `projectId: string` | — |
| `instanceId: string` | — |
| `projectRevision: number` | — |
| `catalogRevision: number` | — |
| `plugin: { readonly format: string; readonly pluginId: string }` | — |
| `parameters: readonly DraftToolParameter[]` | — |

**この型を使う操作 / Used by** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) · [parseDraftToolParameterCatalog](tools.md#parsedrafttoolparametercatalog)

[宣言 / Source](../../../sdk/typescript/src/tool-parameter-catalog.ts#L28) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## DraftToolParameterDecision

**使う場面 / When to use**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの / Outcome**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

The decision for a typed proposal before confirmation and native dispatch.

~~~typescript
type DraftToolParameterDecision = "checked" | "unchanged" | "invalid-proposal" | "wrong-target" | "denied" | "stale" | "catalog-changed" | "invalid-value" | "stale-block" | "invalid-point"
~~~

**この型を使う操作 / Used by** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal)

[宣言 / Source](../../../sdk/typescript/src/tool-parameter-proposal.ts#L12) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolTake

**使う場面 / When to use**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの / Outcome**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
DraftToolTake
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `takeId: string` | — |
| `notes: readonly { readonly id: string; readonly velocity?: number; readonly velocityDeviation?: number; readonly [field: string]: unknown; }[]` | — |

**この型を使う操作 / Used by** [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L7)

## DraftVelocityChange

**使う場面 / When to use**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの / Outcome**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
DraftVelocityChange
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `noteId: string` | — |
| `before: number \| null` | — |
| `after: number` | — |

**この型を使う操作 / Used by** [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) · [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) · [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L19) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityCompRegion

**使う場面 / When to use**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの / Outcome**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
type DraftVelocityCompRegion = | { readonly kind: "source"; readonly startTick: number; readonly durationTicks: number; readonly takeId: string; readonly clipId: string } | { readonly kind: "silence"; readonly startTick: number; readonly durationTicks: number }
~~~

**この型を使う操作 / Used by** [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L80)

## DraftVelocityHost

**使う場面 / When to use**　ホスト側で強弱変更のプレビュー、確定、取り消しを管理したい。

**得られるもの / Outcome**　プロジェクトと改訂に結び付いた編集案を保持し、選択からUndoまでを扱える。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

In-memory host reference for one project instance and one editable Take.

~~~typescript
DraftVelocityHost
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(take: DraftToolTake): DraftVelocityHost` | — |
| `snapshot(): { revision: number; take: DraftToolTake; }` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 |
| `select(noteIds: readonly string[]): Selection` | 操作対象を選び、その時点の状態に結び付いた選択を取得する。 |
| `stage(selection: Selection, changes: readonly DraftVelocityChange[]): object` | 選択に対する提案を検査し、確定前の編集トランザクションを作る。 |
| `commit(transaction: object): { revision: number; take: DraftToolTake; }` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 |
| `discard(transaction: object): boolean` | 確定前の編集案を取り下げる。 |
| `undo(): { revision: number; take: DraftToolTake; }` | 確定した直前の編集を取り消して復元後の状態を得る。 |

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L380) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityOwnerNotes

**使う場面 / When to use**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの / Outcome**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
DraftVelocityOwnerNotes
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `notes: readonly DraftVelocityScopeNote[]` | — |
| `selectedNoteIds?: readonly string[]` | — |

**この型を使う操作 / Used by** [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L194)

## DraftVelocityOwnerSpan

**使う場面 / When to use**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの / Outcome**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
DraftVelocityOwnerSpan
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `startTick: number` | — |
| `endTick: number` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `takeId: string` | — |

**この型を使う操作 / Used by** [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) · [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) · [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) · [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L72)

## DraftVelocityScopeNote

**使う場面 / When to use**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの / Outcome**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
DraftVelocityScopeNote
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `velocity?: number \| null` | — |

**この型を使う操作 / Used by** [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L66)

## DraftVelocityWriteTarget

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

~~~typescript
DraftVelocityWriteTarget
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `targetTrackId: string` | — |
| `targetClipId: string` | — |

**この型を使う操作 / Used by** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L199)

## draftVst3ToolDiscoveryId

**使う場面 / When to use**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの / Outcome**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
draftVst3ToolDiscoveryId: "20fda269-4a56-44e5-9749-5ef691965433"
~~~

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L4) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encodeDraftScaleContext

**使う場面 / When to use**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの / Outcome**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Encode only the public revision 1 request fields for IScaleProposal.

~~~typescript
encodeDraftScaleContext(context: ReturnType<typeof readDraftScaleContext>): Uint8Array
~~~

**呼び出し方 / Call** `encodeDraftScaleContext(context)`

**戻り値 / Returns** `Uint8Array`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L54) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L251)

## encodeDraftToolProposalRequest

**使う場面 / When to use**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの / Outcome**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Encode an agreed operation with the caller's original JSON input bytes.

~~~typescript
encodeDraftToolProposalRequest(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>, operation: string, input: Uint8Array): Uint8Array
~~~

**呼び出し方 / Call** `encodeDraftToolProposalRequest(host, tool, target, features, operation, input)`

**戻り値 / Returns** `Uint8Array`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L45) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L30)

## inspectDraftCoreCompNoteLinks

**使う場面 / When to use**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの / Outcome**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Read the selected Comp's declared source-to-output Note links in order.

~~~typescript
inspectDraftCoreCompNoteLinks(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string): Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>
~~~

**呼び出し方 / Call** `inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)`

**戻り値 / Returns** `Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L95) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L501)

## negotiateDraftTool

**使う場面 / When to use**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの / Outcome**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Select the shared contract and operations for the current host target.

~~~typescript
negotiateDraftTool(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>): Readonly<{ revision: number; operations: readonly string[]; }> | null
~~~

**呼び出し方 / Call** `negotiateDraftTool(host, tool, target, features)`

**戻り値 / Returns** `Readonly<{ revision: number; operations: readonly string[]; }> | null`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L87) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L147)

## parseDraftGlobalMixInventory

**使う場面 / When to use**　ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい。

**得られるもの / Outcome**　一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Validate an inventory payload from the local pipe or MCP before selecting tracks or devices.

~~~typescript
parseDraftGlobalMixInventory(source: Uint8Array): DraftGlobalMixInventory
~~~

**呼び出し方 / Call** `parseDraftGlobalMixInventory(source)`

**戻り値 / Returns** `DraftGlobalMixInventory`

[宣言 / Source](../../../sdk/typescript/src/tool-global-inventory.ts#L157) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-global-mix-inventory) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-global-batch.test.mjs#L15)

## parseDraftNoteSplits

**使う場面 / When to use**　長い1音を複数の打点に変える提案を受け取りたい。

**得られるもの / Outcome**　元ノートに対応する分割片の開始・終了と強さを読み取れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Check proposed strokes against the host's snapshot of selected Note intervals.

~~~typescript
parseDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[]): readonly DraftNoteSplit[]
~~~

**呼び出し方 / Call** `parseDraftNoteSplits(source, selectedNotes)`

**戻り値 / Returns** `readonly DraftNoteSplit[]`

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L445) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L333)

## parseDraftScaleAdditions

**使う場面 / When to use**　受け取ったスケール案が、選択小節のどこに配置されるか確認したい。

**得られるもの / Outcome**　追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Decode additions for a host-owned half-open score tick range.

~~~typescript
parseDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number): readonly DraftScaleAddition[]
~~~

**呼び出し方 / Call** `parseDraftScaleAdditions(source, startTick, endTick)`

**戻り値 / Returns** `readonly DraftScaleAddition[]`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L136) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L146)

## parseDraftToolDescription

**使う場面 / When to use**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの / Outcome**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Decode the bounded UTF-8 descriptor before attempting negotiation.

~~~typescript
parseDraftToolDescription(source: Uint8Array): ToolCapabilities
~~~

**呼び出し方 / Call** `parseDraftToolDescription(source)`

**戻り値 / Returns** `ToolCapabilities`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check-parameter-pipe-client.mjs#L52)

## parseDraftToolParameterCatalog

**使う場面 / When to use**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの / Outcome**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Read a bounded draft parameter catalog and validate values against the declared domains.

~~~typescript
parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog
~~~

**呼び出し方 / Call** `parseDraftToolParameterCatalog(source)`

**戻り値 / Returns** `DraftToolParameterCatalog`

[宣言 / Source](../../../sdk/typescript/src/tool-parameter-catalog.ts#L122) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L11)

## parseDraftToolProposalRequest

**使う場面 / When to use**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの / Outcome**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Validate only the common request envelope. Operation adapters validate input.

~~~typescript
parseDraftToolProposalRequest(source: Uint8Array): ToolProposalRequest
~~~

**呼び出し方 / Call** `parseDraftToolProposalRequest(source)`

**戻り値 / Returns** `ToolProposalRequest`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L32) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## parseDraftVelocityChanges

**使う場面 / When to use**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの / Outcome**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Decode only the proposed changes. Selection and project identity belong to the host.

~~~typescript
parseDraftVelocityChanges(source: Uint8Array): readonly DraftVelocityChange[]
~~~

**呼び出し方 / Call** `parseDraftVelocityChanges(source)`

**戻り値 / Returns** `readonly DraftVelocityChange[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L361) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L263)

## planDraftVelocityClipEdits

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Bind validated host-owned candidates to explicit direct Score destinations.

~~~typescript
planDraftVelocityClipEdits(candidates: ReturnType<typeof resolveDraftVelocityOwnerNotes>, targets: readonly DraftVelocityWriteTarget[], proposals: readonly DraftOwnedVelocityChange[]): readonly DraftClipVelocityEdit[]
~~~

**呼び出し方 / Call** `planDraftVelocityClipEdits(candidates, targets, proposals)`

**戻り値 / Returns** `readonly DraftClipVelocityEdit[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L209) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L272)

## previewDraftGlobalMixBatch

**使う場面 / When to use**　複数機器に対する変更案を確定前に確かめたい。

**得られるもの / Outcome**　改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Check all named parameters against current catalog values and grants before batch review.

~~~typescript
previewDraftGlobalMixBatch(inventory: DraftGlobalMixInventory, request: ToolProposalRequest): DraftGlobalMixBatchPreview
~~~

**呼び出し方 / Call** `previewDraftGlobalMixBatch(inventory, request)`

**戻り値 / Returns** `DraftGlobalMixBatchPreview`

[宣言 / Source](../../../sdk/typescript/src/tool-global-batch.ts#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#preview-global-mix-batch-changes) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-global-batch.test.mjs#L37)

## ProjectSyncClient

**使う場面 / When to use**　Toolの裏側のビューを更新しながら遅延した応答を破棄したい。

**得られるもの / Outcome**　最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Track the latest readable view for one Tool subscription. Create a new client on reconnect.

~~~typescript
ProjectSyncClient
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(initial: ProjectSyncSnapshot): ProjectSyncClient` | — |
| `get snapshot: ProjectSyncSnapshot \| undefined` | A fresh view, unavailable while a refresh is pending or after disconnect. |
| `notify(notice: Omit<ProjectSyncSnapshot, "view">): boolean` | Apply a newer notice and hide the stale view; ignore duplicates and other subscriptions. |
| `readRequest(): Omit<ProjectSyncSnapshot, "view"> \| undefined` | The subscription and minimum revision to pass to the host's snapshot reader. |
| `accept(snapshot: ProjectSyncSnapshot): boolean` | ホストが権限と編集範囲を確認した提案を受理する。 Accept a complete reply only if it satisfies the latest outstanding refresh. |
| `disconnect(): void` | Hide the view and ignore all late replies for this connection. |

[宣言 / Source](../../../sdk/typescript/src/tool-project-sync.ts#L113) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

**使う場面 / When to use**　同じ曲を開いている複数のToolへ確定済みの編集を知らせたい。

**得られるもの / Outcome**　購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Serialized, in-process Project Sync host for one uniquely identified open project.

~~~typescript
ProjectSyncHost
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(instanceId: string, views: ReadonlyMap<string, ByteSequence>): ProjectSyncHost` | — |
| `get projectRevision: number` | — |
| `subscribe(scope: string): ProjectSyncSnapshot` | Register a host-authorized scope and return its initial snapshot in one operation. |
| `replaceSubscription(subscriptionId: string, scope: string): ProjectSyncSnapshot` | Replace an active subscription and return only the newly authorized view at the current revision. |
| `notice(subscriptionId: string, afterRevision: number): Omit<ProjectSyncSnapshot, "view"> \| undefined` | Return the latest coalesced notice without consuming it; callers poll outside audio and UI focus. |
| `read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot` | 指定の名前空間に保存されたチェックポイントを読み込む。 Read the complete authorized view at the current revision. |
| `publishCommitted(expectedRevision: number, views: ReadonlyMap<string, ByteSequence>): number` | Publish all projections of a committed edit or Undo. No-op and rejected edits must not call this. |
| `unsubscribe(subscriptionId: string): void` | Revoke one subscription. Resubscribing issues a fresh identifier. |
| `close(): void` | 利用が終わったSQLite保存先との接続を閉じる。 End all subscriptions and reject subsequent reads. |

[宣言 / Source](../../../sdk/typescript/src/tool-project-sync.ts#L11) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#replace-a-project-sync-subscription)

## ProjectSyncSnapshot

**使う場面 / When to use**　表示範囲外の和声などを同じ改訂で読み直したい。

**得られるもの / Outcome**　購読IDと改訂に結び付いた読み取り専用のビューを得る。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
ProjectSyncSnapshot
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `subscriptionId: string` | — |
| `projectRevision: number` | — |
| `view: ByteSequence` | — |

[宣言 / Source](../../../sdk/typescript/src/tool-project-sync.ts#L4) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-after-a-project-sync-notice)

## readDraftScaleContext

**使う場面 / When to use**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの / Outcome**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Read intersecting Core harmony placements in their authored order.

~~~typescript
readDraftScaleContext(source: Uint8Array, maxByteLength: number, startTick: number, endTick: number): { original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }
~~~

**呼び出し方 / Call** `readDraftScaleContext(source, maxByteLength, startTick, endTick)`

**戻り値 / Returns** `{ original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L21) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L251)

## resolveDraftCoreCompOutputNotes

**使う場面 / When to use**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの / Outcome**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Locate explicitly selected Notes in the chosen Comp's authored output Clips.

~~~typescript
resolveDraftCoreCompOutputNotes(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, noteIds: readonly string[]): readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]
~~~

**呼び出し方 / Call** `resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)`

**戻り値 / Returns** `readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L104) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L453)

## resolveDraftCoreVelocityCompSpans

**使う場面 / When to use**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの / Outcome**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Core Take Groups before looking up a host-selected Comp.

~~~typescript
resolveDraftCoreVelocityCompSpans(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**呼び出し方 / Call** `resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)`

**戻り値 / Returns** `readonly DraftVelocityOwnerSpan[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L86) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L423)

## resolveDraftVelocityCompSpans

**使う場面 / When to use**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの / Outcome**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Project the host-selected Core Comp region list to editable ownership spans.

~~~typescript
resolveDraftVelocityCompSpans(trackId: string, regions: readonly DraftVelocityCompRegion[], startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**呼び出し方 / Call** `resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)`

**戻り値 / Returns** `readonly DraftVelocityOwnerSpan[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L171) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L409)

## resolveDraftVelocityOwnerNotes

**使う場面 / When to use**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの / Outcome**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Resolve Note candidates for each adopted ownership interval.

~~~typescript
resolveDraftVelocityOwnerNotes(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[], owners: readonly DraftVelocityOwnerNotes[], defaultVelocity: number): readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]
~~~

**呼び出し方 / Call** `resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)`

**戻り値 / Returns** `readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L248) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L266)

## resolveDraftVelocityOwnerSpans

**使う場面 / When to use**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの / Outcome**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Partition an edit range using the host's adopted Take/Clip ownership.

~~~typescript
resolveDraftVelocityOwnerSpans(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[]): readonly DraftVelocityOwnerSpan[]
~~~

**呼び出し方 / Call** `resolveDraftVelocityOwnerSpans(startTick, endTick, spans)`

**戻り値 / Returns** `readonly DraftVelocityOwnerSpan[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L263) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L260)

## resolveDraftVelocityScope

**使う場面 / When to use**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの / Outcome**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Resolve a host-supplied range in the active Take without materializing missing velocities.

~~~typescript
resolveDraftVelocityScope(notes: readonly DraftVelocityScopeNote[], startTick: number, endTick: number, defaultVelocity: number, selectedNoteIds?: readonly string[]): readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]
~~~

**呼び出し方 / Call** `resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds)`

**戻り値 / Returns** `readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L324) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L228)

## resolveDraftVelocityTargetRange

**使う場面 / When to use**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの / Outcome**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Resolve a Core Chord or Section by ID in Score ticks.

~~~typescript
resolveDraftVelocityTargetRange(source: Uint8Array, maxByteLength: number, kind: "chord" | "section", id: string, bounds?: { readonly startTick: number; readonly endTick: number }): Readonly<{ startTick: number; endTick: number; }> | null
~~~

**呼び出し方 / Call** `resolveDraftVelocityTargetRange(source, maxByteLength, kind, id, bounds)`

**戻り値 / Returns** `Readonly<{ startTick: number; endTick: number; }> | null`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L291) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L243)

## selectDraftGlobalMixParameters

**使う場面 / When to use**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの / Outcome**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Select existing parameter targets from a validated snapshot without editing the project.

~~~typescript
selectDraftGlobalMixParameters(inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery = {}): DraftGlobalMixParameterSelection
~~~

**呼び出し方 / Call** `selectDraftGlobalMixParameters(inventory, query)`

**戻り値 / Returns** `DraftGlobalMixParameterSelection`

[宣言 / Source](../../../sdk/typescript/src/tool-global-inventory.ts#L261) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#select-global-mix-parameter-targets) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-global-batch.test.mjs#L18)

## stageDraftNoteSplits

**使う場面 / When to use**　ノートの分割案にIDを割り当て、確定前に競合を確認したい。

**得られるもの / Outcome**　元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Assign host-provided IDs to a proposal at the same project revision.

~~~typescript
stageDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[], expectedRevision: number, currentRevision: number, reservedIds: readonly string[], newNoteIds: readonly string[]): readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]
~~~

**呼び出し方 / Call** `stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)`

**戻り値 / Returns** `readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L414) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L122)

## stageDraftScaleAdditions

**使う場面 / When to use**　既存スケールや別の編集と衝突しないことを確認してから追加したい。

**得られるもの / Outcome**　改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Stage additions against the host's current revision and existing Scale placements.

~~~typescript
stageDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number, expectedRevision: number, currentRevision: number, existing: readonly DraftScalePlacement[]): readonly DraftScaleAddition[]
~~~

**呼び出し方 / Call** `stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing)`

**戻り値 / Returns** `readonly DraftScaleAddition[]`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L90) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L151)

## ToolCapabilities

**使う場面 / When to use**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの / Outcome**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
ToolCapabilities
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revisions: readonly number[]` | — |
| `operations: readonly ToolOperation[]` | — |

**この型を使う操作 / Used by** [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) · [negotiateDraftTool](tools.md#negotiatedrafttool) · [parseDraftToolDescription](tools.md#parsedrafttooldescription)

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L19)

## ToolOperation

**使う場面 / When to use**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの / Outcome**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
ToolOperation
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `operation: string` | — |
| `target: string` | — |
| `requiredHostFeatures: readonly string[]` | — |

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L13)

## ToolProposalRequest

**使う場面 / When to use**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの / Outcome**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~typescript
ToolProposalRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: number` | — |
| `operation: string` | — |
| `target: string` | — |
| `input: unknown` | — |

**この型を使う操作 / Used by** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) · [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) · [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch)

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L24)

## writeDraftCoreCompOutputVelocities

**使う場面 / When to use**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの / Outcome**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Prepare a velocity-only edit to the explicitly selected Comp's authored outputs.

~~~typescript
writeDraftCoreCompOutputVelocities(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方 / Call** `await writeDraftCoreCompOutputVelocities(source, expected, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L126) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L440)

## writeDraftCoreNoteSplits

**使う場面 / When to use**　単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい。

**得られるもの / Outcome**　指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../music/note-split.svg)

800〜1040 tickの1音が、800〜900と920〜1040の2音になります。間の20 tickは休符です。図は単体Coreへの書き込み例です。 One held note becomes two notes at the same pitch with a 20-tick rest.

Prepare an edit to direct Notes in a basic standalone Core 5.4 Score.

~~~typescript
writeDraftCoreNoteSplits(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方 / Call** `await writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L336)

## writeDraftCoreNoteVelocities

**使う場面 / When to use**　単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい。

**得られるもの / Outcome**　指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../music/velocity.svg)

1音目は60から70へ、強さが未指定の2音目には50を設定。選択外の音は55のままです。図は単体Coreへの書き込み例です。 Only the selected velocities change, including one previously unset value.

Prepare a standalone Core edit for explicitly selected direct Clip notes.

~~~typescript
writeDraftCoreNoteVelocities(source: Uint8Array, maxByteLength: number, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>
~~~

**呼び出し方 / Call** `writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L458) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L16)

## writeDraftCoreScaleAdditions

**使う場面 / When to use**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの / Outcome**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Build a standalone Score with only the selected Scale array extended.

~~~typescript
writeDraftCoreScaleAdditions(source: Uint8Array, expectedIdentity: ArtifactIdentity, maxByteLength: number, startTick: number, endTick: number, proposal: Uint8Array): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方 / Call** `await writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L62) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L340)

## writeDraftCoreVelocityBatch

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Prepare one candidate for distinct direct Clip owners on a pinned Score.

~~~typescript
writeDraftCoreVelocityBatch(source: Uint8Array, expected: ArtifactIdentity, maxByteLength: number, edits: readonly DraftClipVelocityEdit[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方 / Call** `await writeDraftCoreVelocityBatch(source, expected, maxByteLength, edits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L43) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L524)
