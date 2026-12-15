# JavaScript · Discover tools and propose edits

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/javascript/tools.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/javascript/tools.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/javascript/tools.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/javascript/tools.md)

ツールを発見し、編集を提案する。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [checkDraftToolParameterProposal](#checkdrafttoolparameterproposal) | パラメーター変更案の権限、値、時刻を適用前に検査したい | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftOstfpScaleHost](#draftostfpscalehost) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftVelocityHost](#draftvelocityhost) | ホスト側で強弱変更のプレビュー、確定、取り消しを管理したい | プロジェクトと改訂に結び付いた編集案を保持し、選択からUndoまでを扱える。 |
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

~~~js
checkDraftToolParameterProposal(catalog, request, block)
~~~

**戻り値 / Returns** `DraftToolParameterDecision`

[宣言 / Source](../../../sdk/typescript/src/tool-parameter-proposal.ts#L41) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## DraftOstfpScaleHost

**使う場面 / When to use**　選択範囲のスケール編集をホストの確定・Undoに結び付けたい。

**得られるもの / Outcome**　選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools) · [OSTFP](../../../docs/OVERVIEW.md#project)

In-memory host for one OSTFP document. The caller owns durable storage.

~~~js
DraftOstfpScaleHost
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `new DraftOstfpScaleHost(source, limits, options)` | — |
| `instance.snapshot()` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 |
| `instance.select(startTick, endTick)` | 操作対象を選び、その時点の状態に結び付いた選択を取得する。 |
| `instance.stage(selection, proposal)` | 選択に対する提案を検査し、確定前の編集トランザクションを作る。 |
| `instance.commit(transaction)` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 |
| `instance.discard(transaction)` | 確定前の編集案を取り下げる。 |
| `instance.undo()` | 確定した直前の編集を取り消して復元後の状態を得る。 |

[宣言 / Source](../../../sdk/typescript/src/tool-scale-host.ts#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing)

## DraftVelocityHost

**使う場面 / When to use**　ホスト側で強弱変更のプレビュー、確定、取り消しを管理したい。

**得られるもの / Outcome**　プロジェクトと改訂に結び付いた編集案を保持し、選択からUndoまでを扱える。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

In-memory host reference for one project instance and one editable Take.

~~~js
DraftVelocityHost
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `new DraftVelocityHost(take)` | — |
| `instance.snapshot()` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 |
| `instance.select(noteIds)` | 操作対象を選び、その時点の状態に結び付いた選択を取得する。 |
| `instance.stage(selection, changes)` | 選択に対する提案を検査し、確定前の編集トランザクションを作る。 |
| `instance.commit(transaction)` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 |
| `instance.discard(transaction)` | 確定前の編集案を取り下げる。 |
| `instance.undo()` | 確定した直前の編集を取り消して復元後の状態を得る。 |

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L380) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## draftVst3ToolDiscoveryId

**使う場面 / When to use**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの / Outcome**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

~~~js
draftVst3ToolDiscoveryId: "20fda269-4a56-44e5-9749-5ef691965433"
~~~

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L4) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encodeDraftScaleContext

**使う場面 / When to use**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの / Outcome**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Encode only the public revision 1 request fields for IScaleProposal.

~~~js
encodeDraftScaleContext(context)
~~~

**戻り値 / Returns** `Uint8Array`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L54) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L251)

## encodeDraftToolProposalRequest

**使う場面 / When to use**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの / Outcome**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Encode an agreed operation with the caller's original JSON input bytes.

~~~js
encodeDraftToolProposalRequest(host, tool, target, features, operation, input)
~~~

**戻り値 / Returns** `Uint8Array`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L45) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L30)

## inspectDraftCoreCompNoteLinks

**使う場面 / When to use**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの / Outcome**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Read the selected Comp's declared source-to-output Note links in order.

~~~js
inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)
~~~

**戻り値 / Returns** `Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L95) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L501)

## negotiateDraftTool

**使う場面 / When to use**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの / Outcome**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Select the shared contract and operations for the current host target.

~~~js
negotiateDraftTool(host, tool, target, features)
~~~

**戻り値 / Returns** `Readonly<{ revision: number; operations: readonly string[]; }> | null`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L87) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L147)

## parseDraftGlobalMixInventory

**使う場面 / When to use**　ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい。

**得られるもの / Outcome**　一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Validate an inventory payload from the local pipe or MCP before selecting tracks or devices.

~~~js
parseDraftGlobalMixInventory(source)
~~~

**戻り値 / Returns** `DraftGlobalMixInventory`

[宣言 / Source](../../../sdk/typescript/src/tool-global-inventory.ts#L157) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-a-global-mix-inventory) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-global-batch.test.mjs#L15)

## parseDraftNoteSplits

**使う場面 / When to use**　長い1音を複数の打点に変える提案を受け取りたい。

**得られるもの / Outcome**　元ノートに対応する分割片の開始・終了と強さを読み取れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Check proposed strokes against the host's snapshot of selected Note intervals.

~~~js
parseDraftNoteSplits(source, selectedNotes)
~~~

**戻り値 / Returns** `readonly DraftNoteSplit[]`

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L445) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L333)

## parseDraftScaleAdditions

**使う場面 / When to use**　受け取ったスケール案が、選択小節のどこに配置されるか確認したい。

**得られるもの / Outcome**　追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Decode additions for a host-owned half-open score tick range.

~~~js
parseDraftScaleAdditions(source, startTick, endTick)
~~~

**戻り値 / Returns** `readonly DraftScaleAddition[]`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L136) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L146)

## parseDraftToolDescription

**使う場面 / When to use**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの / Outcome**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Decode the bounded UTF-8 descriptor before attempting negotiation.

~~~js
parseDraftToolDescription(source)
~~~

**戻り値 / Returns** `ToolCapabilities`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check-parameter-pipe-client.mjs#L52)

## parseDraftToolParameterCatalog

**使う場面 / When to use**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの / Outcome**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Read a bounded draft parameter catalog and validate values against the declared domains.

~~~js
parseDraftToolParameterCatalog(source)
~~~

**戻り値 / Returns** `DraftToolParameterCatalog`

[宣言 / Source](../../../sdk/typescript/src/tool-parameter-catalog.ts#L122) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L11)

## parseDraftToolProposalRequest

**使う場面 / When to use**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの / Outcome**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Validate only the common request envelope. Operation adapters validate input.

~~~js
parseDraftToolProposalRequest(source)
~~~

**戻り値 / Returns** `ToolProposalRequest`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L32) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## parseDraftVelocityChanges

**使う場面 / When to use**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの / Outcome**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Decode only the proposed changes. Selection and project identity belong to the host.

~~~js
parseDraftVelocityChanges(source)
~~~

**戻り値 / Returns** `readonly DraftVelocityChange[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L361) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L263)

## planDraftVelocityClipEdits

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Bind validated host-owned candidates to explicit direct Score destinations.

~~~js
planDraftVelocityClipEdits(candidates, targets, proposals)
~~~

**戻り値 / Returns** `readonly DraftClipVelocityEdit[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L209) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L272)

## previewDraftGlobalMixBatch

**使う場面 / When to use**　複数機器に対する変更案を確定前に確かめたい。

**得られるもの / Outcome**　改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Check all named parameters against current catalog values and grants before batch review.

~~~js
previewDraftGlobalMixBatch(inventory, request)
~~~

**戻り値 / Returns** `DraftGlobalMixBatchPreview`

[宣言 / Source](../../../sdk/typescript/src/tool-global-batch.ts#L65) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#preview-global-mix-batch-changes) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-global-batch.test.mjs#L37)

## ProjectSyncClient

**使う場面 / When to use**　Toolの裏側のビューを更新しながら遅延した応答を破棄したい。

**得られるもの / Outcome**　最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Track the latest readable view for one Tool subscription. Create a new client on reconnect.

~~~js
ProjectSyncClient
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `new ProjectSyncClient(initial)` | — |
| `instance.snapshot` | A fresh view, unavailable while a refresh is pending or after disconnect. |
| `instance.notify(notice)` | Apply a newer notice and hide the stale view; ignore duplicates and other subscriptions. |
| `instance.readRequest()` | The subscription and minimum revision to pass to the host's snapshot reader. |
| `instance.accept(snapshot)` | ホストが権限と編集範囲を確認した提案を受理する。 Accept a complete reply only if it satisfies the latest outstanding refresh. |
| `instance.disconnect()` | Hide the view and ignore all late replies for this connection. |

[宣言 / Source](../../../sdk/typescript/src/tool-project-sync.ts#L113) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

**使う場面 / When to use**　同じ曲を開いている複数のToolへ確定済みの編集を知らせたい。

**得られるもの / Outcome**　購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Serialized, in-process Project Sync host for one uniquely identified open project.

~~~js
ProjectSyncHost
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `new ProjectSyncHost(instanceId, views)` | — |
| `instance.projectRevision` | — |
| `instance.subscribe(scope)` | Register a host-authorized scope and return its initial snapshot in one operation. |
| `instance.replaceSubscription(subscriptionId, scope)` | Replace an active subscription and return only the newly authorized view at the current revision. |
| `instance.notice(subscriptionId, afterRevision)` | Return the latest coalesced notice without consuming it; callers poll outside audio and UI focus. |
| `instance.read(subscriptionId, minimumRevision)` | 指定の名前空間に保存されたチェックポイントを読み込む。 Read the complete authorized view at the current revision. |
| `instance.publishCommitted(expectedRevision, views)` | Publish all projections of a committed edit or Undo. No-op and rejected edits must not call this. |
| `instance.unsubscribe(subscriptionId)` | Revoke one subscription. Resubscribing issues a fresh identifier. |
| `instance.close()` | 利用が終わったSQLite保存先との接続を閉じる。 End all subscriptions and reject subsequent reads. |

[宣言 / Source](../../../sdk/typescript/src/tool-project-sync.ts#L11) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#replace-a-project-sync-subscription)

## readDraftScaleContext

**使う場面 / When to use**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの / Outcome**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Read intersecting Core harmony placements in their authored order.

~~~js
readDraftScaleContext(source, maxByteLength, startTick, endTick)
~~~

**戻り値 / Returns** `{ original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L21) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L251)

## resolveDraftCoreCompOutputNotes

**使う場面 / When to use**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの / Outcome**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Locate explicitly selected Notes in the chosen Comp's authored output Clips.

~~~js
resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)
~~~

**戻り値 / Returns** `readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L104) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L453)

## resolveDraftCoreVelocityCompSpans

**使う場面 / When to use**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの / Outcome**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Validate Core Take Groups before looking up a host-selected Comp.

~~~js
resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)
~~~

**戻り値 / Returns** `readonly DraftVelocityOwnerSpan[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L86) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L423)

## resolveDraftVelocityCompSpans

**使う場面 / When to use**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの / Outcome**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Project the host-selected Core Comp region list to editable ownership spans.

~~~js
resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)
~~~

**戻り値 / Returns** `readonly DraftVelocityOwnerSpan[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L171) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L409)

## resolveDraftVelocityOwnerNotes

**使う場面 / When to use**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの / Outcome**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Resolve Note candidates for each adopted ownership interval.

~~~js
resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)
~~~

**戻り値 / Returns** `readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L248) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L266)

## resolveDraftVelocityOwnerSpans

**使う場面 / When to use**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの / Outcome**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Partition an edit range using the host's adopted Take/Clip ownership.

~~~js
resolveDraftVelocityOwnerSpans(startTick, endTick, spans)
~~~

**戻り値 / Returns** `readonly DraftVelocityOwnerSpan[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L263) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L260)

## resolveDraftVelocityScope

**使う場面 / When to use**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの / Outcome**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Resolve a host-supplied range in the active Take without materializing missing velocities.

~~~js
resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds)
~~~

**戻り値 / Returns** `readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L324) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L228)

## resolveDraftVelocityTargetRange

**使う場面 / When to use**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの / Outcome**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Resolve a Core Chord or Section by ID in Score ticks.

~~~js
resolveDraftVelocityTargetRange(source, maxByteLength, kind, id, bounds)
~~~

**戻り値 / Returns** `Readonly<{ startTick: number; endTick: number; }> | null`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L291) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L243)

## selectDraftGlobalMixParameters

**使う場面 / When to use**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの / Outcome**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**仕様分野 / Area**　[OSTF Tools](../../../docs/OVERVIEW.md#tools)

Select existing parameter targets from a validated snapshot without editing the project.

~~~js
selectDraftGlobalMixParameters(inventory, query)
~~~

**戻り値 / Returns** `DraftGlobalMixParameterSelection`

[宣言 / Source](../../../sdk/typescript/src/tool-global-inventory.ts#L261) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#select-global-mix-parameter-targets) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-global-batch.test.mjs#L18)

## stageDraftNoteSplits

**使う場面 / When to use**　ノートの分割案にIDを割り当て、確定前に競合を確認したい。

**得られるもの / Outcome**　元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Assign host-provided IDs to a proposal at the same project revision.

~~~js
stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)
~~~

**戻り値 / Returns** `readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L414) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L122)

## stageDraftScaleAdditions

**使う場面 / When to use**　既存スケールや別の編集と衝突しないことを確認してから追加したい。

**得られるもの / Outcome**　改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core) · [OSTF Tools](../../../docs/OVERVIEW.md#tools)

Stage additions against the host's current revision and existing Scale placements.

~~~js
stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing)
~~~

**戻り値 / Returns** `readonly DraftScaleAddition[]`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L90) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L151)

## writeDraftCoreCompOutputVelocities

**使う場面 / When to use**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの / Outcome**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Prepare a velocity-only edit to the explicitly selected Comp's authored outputs.

~~~js
await writeDraftCoreCompOutputVelocities(source, expected, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L126) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L440)

## writeDraftCoreNoteSplits

**使う場面 / When to use**　単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい。

**得られるもの / Outcome**　指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../music/note-split.svg)

800〜1040 tickの1音が、800〜900と920〜1040の2音になります。間の20 tickは休符です。図は単体Coreへの書き込み例です。 One held note becomes two notes at the same pitch with a 20-tick rest.

Prepare an edit to direct Notes in a basic standalone Core 5.4 Score.

~~~js
await writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L336)

## writeDraftCoreNoteVelocities

**使う場面 / When to use**　単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい。

**得られるもの / Outcome**　指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../music/velocity.svg)

1音目は60から70へ、強さが未指定の2音目には50を設定。選択外の音は55のままです。図は単体Coreへの書き込み例です。 Only the selected velocities change, including one previously unset value.

Prepare a standalone Core edit for explicitly selected direct Clip notes.

~~~js
writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes)
~~~

**戻り値 / Returns** `Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L458) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L16)

## writeDraftCoreScaleAdditions

**使う場面 / When to use**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの / Outcome**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Build a standalone Score with only the selected Scale array extended.

~~~js
await writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L62) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../examples/sdk/tools-editing/host.mjs#L340)

## writeDraftCoreVelocityBatch

**使う場面 / When to use**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの / Outcome**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Prepare one candidate for distinct direct Clip owners on a pinned Score.

~~~js
await writeDraftCoreVelocityBatch(source, expected, maxByteLength, edits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L43) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L524)
