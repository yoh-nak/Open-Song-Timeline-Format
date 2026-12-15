<a id="javascript--discover-tools-and-propose-edits"></a>
# JavaScript · ツールを発見し、編集を提案する

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/tools.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/javascript/tools.md)



ツールを発見し、編集を提案する

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [checkDraftToolParameterProposal](#checkdrafttoolparameterproposal) | パラメーター変更案の権限、値、時刻を適用前に検査したい。 | 現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。 |
| [DraftOstfpScaleHost](#draftostfpscalehost) | 選択範囲のスケール編集をホストの確定・Undoに結び付けたい。 | 選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。 |
| [DraftVelocityHost](#draftvelocityhost) | ホスト側で強弱変更のプレビュー、確定、取り消しを管理したい。 | プロジェクトと改訂に結び付いた編集案を保持し、選択からUndoまでを扱える。 |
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
| [writeDraftCoreCompOutputVelocities](#writedraftcorecompoutputvelocities) | テイク編集で採用したCompの出力ノートに強弱を付けたい。 | 対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。 |
| [writeDraftCoreNoteSplits](#writedraftcorenotesplits) | 単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい | 指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。 |
| [writeDraftCoreNoteVelocities](#writedraftcorenotevelocities) | 単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい | 指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。 |
| [writeDraftCoreScaleAdditions](#writedraftcorescaleadditions) | 合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。 | 選択した区間のスケールを追加した譜面または対応パッケージを得られる。 |
| [writeDraftCoreVelocityBatch](#writedraftcorevelocitybatch) | 複数クリップにまたがる強弱の変更をまとめて適用したい。 | 所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。 |

## checkDraftToolParameterProposal

[EN](../../../../en/sdk/reference/javascript/tools.md#checkdrafttoolparameterproposal) · [ES](../../../../es/sdk/reference/javascript/tools.md#checkdrafttoolparameterproposal) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#checkdrafttoolparameterproposal)

**使う場面**　パラメーター変更案の権限、値、時刻を適用前に検査したい。

**得られるもの**　現在の許可済みカタログに照らし、プレビューの可否や拒否理由を返す。自動化の点はホストが発行したブロックで検査する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

即時またはブロック内の変更案を、ホストが現在許可しているカタログと照合する。

~~~js
checkDraftToolParameterProposal(catalog, request, block)
~~~

**戻り値** `DraftToolParameterDecision`

[宣言](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L41) · [操作の契約](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## DraftOstfpScaleHost

[EN](../../../../en/sdk/reference/javascript/tools.md#draftostfpscalehost) · [ES](../../../../es/sdk/reference/javascript/tools.md#draftostfpscalehost) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#draftostfpscalehost)

**使う場面**　選択範囲のスケール編集をホストの確定・Undoに結び付けたい。

**得られるもの**　選択時の改訂とプロジェクトの状態を保持し、提案と保存済み編集を区別して扱える。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

メモリホスト 1 OSTFP ドキュメントオーナーは持続可能な保管を所有しています。

~~~js
DraftOstfpScaleHost
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `new DraftOstfpScaleHost(source, limits, options)` | — |
| `instance.snapshot()` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 |
| `instance.select(startTick, endTick)` | 操作対象を選び、その時点の状態に結び付いた選択を取得する。 |
| `instance.stage(selection, proposal)` | 選択に対する提案を検査し、確定前の編集トランザクションを作る。 |
| `instance.commit(transaction)` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 |
| `instance.discard(transaction)` | 確定前の編集案を取り下げる。 |
| `instance.undo()` | 確定した直前の編集を取り消して復元後の状態を得る。 |

[宣言](../../../../../../sdk/typescript/src/tool-scale-host.ts#L10) · [操作の契約](../../API_REFERENCE.md#note-split-editing)

## DraftVelocityHost

[EN](../../../../en/sdk/reference/javascript/tools.md#draftvelocityhost) · [ES](../../../../es/sdk/reference/javascript/tools.md#draftvelocityhost) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#draftvelocityhost)

**使う場面**　ホスト側で強弱変更のプレビュー、確定、取り消しを管理したい。

**得られるもの**　プロジェクトと改訂に結び付いた編集案を保持し、選択からUndoまでを扱える。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

In-memory host は 1 つのプロジェクト インスタンスと 1 つの編集可能な Take の参照です。

~~~js
DraftVelocityHost
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `new DraftVelocityHost(take)` | — |
| `instance.snapshot()` | 編集画面に、ホストが現在保持している状態と改訂を表示する。 |
| `instance.select(noteIds)` | 操作対象を選び、その時点の状態に結び付いた選択を取得する。 |
| `instance.stage(selection, changes)` | 選択に対する提案を検査し、確定前の編集トランザクションを作る。 |
| `instance.commit(transaction)` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 |
| `instance.discard(transaction)` | 確定前の編集案を取り下げる。 |
| `instance.undo()` | 確定した直前の編集を取り消して復元後の状態を得る。 |

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L380) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## draftVst3ToolDiscoveryId

[EN](../../../../en/sdk/reference/javascript/tools.md#draftvst3tooldiscoveryid) · [ES](../../../../es/sdk/reference/javascript/tools.md#draftvst3tooldiscoveryid) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#draftvst3tooldiscoveryid)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

~~~js
draftVst3ToolDiscoveryId: "20fda269-4a56-44e5-9749-5ef691965433"
~~~

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L4) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encodeDraftScaleContext

[EN](../../../../en/sdk/reference/javascript/tools.md#encodedraftscalecontext) · [ES](../../../../es/sdk/reference/javascript/tools.md#encodedraftscalecontext) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#encodedraftscalecontext)

**使う場面**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

IScaleProposal のための公開修正 1 リクエストフィールドのみを入力します。

~~~js
encodeDraftScaleContext(context)
~~~

**戻り値** `Uint8Array`

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L54) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## encodeDraftToolProposalRequest

[EN](../../../../en/sdk/reference/javascript/tools.md#encodedrafttoolproposalrequest) · [ES](../../../../es/sdk/reference/javascript/tools.md#encodedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#encodedrafttoolproposalrequest)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

通話者のオリジナルの JSON 入力バイトで合意された操作を暗号化します。

~~~js
encodeDraftToolProposalRequest(host, tool, target, features, operation, input)
~~~

**戻り値** `Uint8Array`

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L45) · [操作の契約](../../API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L30)

## inspectDraftCoreCompNoteLinks

[EN](../../../../en/sdk/reference/javascript/tools.md#inspectdraftcorecompnotelinks) · [ES](../../../../es/sdk/reference/javascript/tools.md#inspectdraftcorecompnotelinks) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#inspectdraftcorecompnotelinks)

**使う場面**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

選択した Comp の宣言されたソースから出力へのノートリンクを順序で読む。

~~~js
inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)
~~~

**戻り値** `Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L95) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L501)

## negotiateDraftTool

[EN](../../../../en/sdk/reference/javascript/tools.md#negotiatedrafttool) · [ES](../../../../es/sdk/reference/javascript/tools.md#negotiatedrafttool) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#negotiatedrafttool)

**使う場面**　自作ホストで、選択範囲の編集に対応するツールだけを提示したい。

**得られるもの**　ホストとツールで合意できる版・操作・対象を確認し、使える組み合わせを選べる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

現在のホストターゲットの共有契約と取引を選択します。

~~~js
negotiateDraftTool(host, tool, target, features)
~~~

**戻り値** `Readonly<{ revision: number; operations: readonly string[]; }> | null`

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L87) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L147)

## parseDraftGlobalMixInventory

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedraftglobalmixinventory) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedraftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftglobalmixinventory)

**使う場面**　ホストから受け取ったミックス一覧で、トラックと機器のつながりを確認したい。

**得られるもの**　一覧のID、経路、個別カタログが同じプロジェクト改訂で整合するか検証できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

トラックや機器を選ぶ前に、ローカルのパイプまたはMCPの一覧を検証します。

~~~js
parseDraftGlobalMixInventory(source)
~~~

**戻り値** `DraftGlobalMixInventory`

[宣言](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L157) · [操作の契約](../../API_REFERENCE.md#read-a-global-mix-inventory) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L15)

## parseDraftNoteSplits

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedraftnotesplits) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedraftnotesplits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftnotesplits)

**使う場面**　長い1音を複数の打点に変える提案を受け取りたい。

**得られるもの**　元ノートに対応する分割片の開始・終了と強さを読み取れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストの選択されたノートインターバルのスナップショットに対して提案された衝撃をチェックします。

~~~js
parseDraftNoteSplits(source, selectedNotes)
~~~

**戻り値** `readonly DraftNoteSplit[]`

[宣言](../../../../../../sdk/typescript/src/tool-note-split.ts#L445) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L333)

## parseDraftScaleAdditions

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedraftscaleadditions) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftscaleadditions)

**使う場面**　受け取ったスケール案が、選択小節のどこに配置されるか確認したい。

**得られるもの**　追加するスケールのID、開始位置・長さを扱い、既存の配置と比較できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホスト所有の半オープンスコアチック範囲のためのデコード追加。

~~~js
parseDraftScaleAdditions(source, startTick, endTick)
~~~

**戻り値** `readonly DraftScaleAddition[]`

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L136) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L146)

## parseDraftToolDescription

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedrafttooldescription) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedrafttooldescription) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedrafttooldescription)

**使う場面**　プラグイン名に頼らず、OSTFツールに対応しているかを発見したい。

**得られるもの**　公開IDで能力記述を取得・提供し、そのサイズと内容を検査する段階で使う。対応操作は取得した宣言で判断する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

交渉を試みる前に、 UTF-8 の制限された説明器を解読します。

~~~js
parseDraftToolDescription(source)
~~~

**戻り値** `ToolCapabilities`

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L65) · [操作の契約](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check-parameter-pipe-client.mjs#L52)

## parseDraftToolParameterCatalog

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedrafttoolparametercatalog) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedrafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedrafttoolparametercatalog)

**使う場面**　許可されたプラグインの設定を、型や単位を確認して表示したい。

**得られるもの**　値域、選択肢、変換、権限と現在値を検査し、編集候補を選ぶための情報を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

上限内のドラフト版パラメーターカタログを読み、値が宣言された範囲や選択肢に収まるか検証する。

~~~js
parseDraftToolParameterCatalog(source)
~~~

**戻り値** `DraftToolParameterCatalog`

[宣言](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L122) · [操作の契約](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L11)

## parseDraftToolProposalRequest

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedrafttoolproposalrequest) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedrafttoolproposalrequest)

**使う場面**　異なるツールへ同じ契約で編集案を依頼したい。

**得られるもの**　合意した操作と対象を要求にまとめ、対応するツールから提案を受け取れる。確定はホストの処理。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

一般的な要請のみを有効にします。操作アダプターは入力を有効にします。

~~~js
parseDraftToolProposalRequest(source)
~~~

**戻り値** `ToolProposalRequest`

[宣言](../../../../../../sdk/typescript/src/tool-negotiation.ts#L32) · [操作の契約](../../API_REFERENCE.md#共通のツール提案要求) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## parseDraftVelocityChanges

[EN](../../../../en/sdk/reference/javascript/tools.md#parsedraftvelocitychanges) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedraftvelocitychanges) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftvelocitychanges)

**使う場面**　ツールの強弱案がどのノートを変えるか確認したい。

**得られるもの**　対象ノートと変更する強さの対応を読み、選択範囲・所有者の確認に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

提案された変更のみを削除します。選択とプロジェクトアイデンティティはホストに属します。

~~~js
parseDraftVelocityChanges(source)
~~~

**戻り値** `readonly DraftVelocityChange[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L361) · [操作の契約](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L263)

## planDraftVelocityClipEdits

[EN](../../../../en/sdk/reference/javascript/tools.md#plandraftvelocityclipedits) · [ES](../../../../es/sdk/reference/javascript/tools.md#plandraftvelocityclipedits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#plandraftvelocityclipedits)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホスト所有の有効な候補者を明確に直接スコア目的地に結びつける。

~~~js
planDraftVelocityClipEdits(candidates, targets, proposals)
~~~

**戻り値** `readonly DraftClipVelocityEdit[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L209) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L272)

## previewDraftGlobalMixBatch

[EN](../../../../en/sdk/reference/javascript/tools.md#previewdraftglobalmixbatch) · [ES](../../../../es/sdk/reference/javascript/tools.md#previewdraftglobalmixbatch) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#previewdraftglobalmixbatch)

**使う場面**　複数機器に対する変更案を確定前に確かめたい。

**得られるもの**　改訂と値を照合し、各対象の可否と一括プレビューの結果を確認できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

一括案を確認する前に、指定したパラメーターを現在のカタログ値と権限に照らします。

~~~js
previewDraftGlobalMixBatch(inventory, request)
~~~

**戻り値** `DraftGlobalMixBatchPreview`

[宣言](../../../../../../sdk/typescript/src/tool-global-batch.ts#L65) · [操作の契約](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L37)

## ProjectSyncClient

[EN](../../../../en/sdk/reference/javascript/tools.md#projectsyncclient) · [ES](../../../../es/sdk/reference/javascript/tools.md#projectsyncclient) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#projectsyncclient)

**使う場面**　Toolの裏側のビューを更新しながら遅延した応答を破棄したい。

**得られるもの**　最新の通知と購読に一致した完全なビューだけを使い、切断時はビューを無効にできる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

1つのTool購読について、現在読み取れる最新ビューを管理します。再接続時は新しいクライアントを使います。

~~~js
ProjectSyncClient
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `new ProjectSyncClient(initial)` | — |
| `instance.snapshot` | 現在有効なビューです。更新待ちや切断後は取得できません。 |
| `instance.notify(notice)` | 新しい通知を反映して古いビューを隠します。重複や他の購読の通知は無視します。 |
| `instance.readRequest()` | ホストからビューを取得するための購読と最低改訂です。 |
| `instance.accept(snapshot)` | ホストが権限と編集範囲を確認した提案を受理する。 最新の取得要求を満たす完全な応答だけを採用します。 |
| `instance.disconnect()` | ビューを隠し、この接続への以後の応答を無視します。 |

[宣言](../../../../../../sdk/typescript/src/tool-project-sync.ts#L113) · [操作の契約](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[EN](../../../../en/sdk/reference/javascript/tools.md#projectsynchost) · [ES](../../../../es/sdk/reference/javascript/tools.md#projectsynchost) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#projectsynchost)

**使う場面**　同じ曲を開いている複数のToolへ確定済みの編集を知らせたい。

**得られるもの**　購読ごとに許可されたビューを提供し、最新の改訂を知らせる。編集やUndoが確定したときにホストから発行する。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

シリアル化、プロセス内のプロジェクト同期ホスト 1 つのユニークに特定されたオープンプロジェクト。

~~~js
ProjectSyncHost
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `new ProjectSyncHost(instanceId, views)` | — |
| `instance.projectRevision` | — |
| `instance.subscribe(scope)` | ホスト認定範囲を記録し、1 つの操作で最初のスナップショットを返します。 |
| `instance.replaceSubscription(subscriptionId, scope)` | 有効な購読を差し替え、現在の改訂から新たに許可された範囲のビューだけを返します。 |
| `instance.notice(subscriptionId, afterRevision)` | 消費せずに最新の通話通知を返す; 通話者はオーディオとUIの焦点の外で調査します。 |
| `instance.read(subscriptionId, minimumRevision)` | 指定の名前空間に保存されたチェックポイントを読み込む。 現在の修正案の完全な認定見解を参照してください。 |
| `instance.publishCommitted(expectedRevision, views)` | すべてのプロジェクションをコミットエディットまたは Undo に掲載します。No-op と rejected エディションはこれを呼ばないべきです。 |
| `instance.unsubscribe(subscriptionId)` | 1 サブスクリプションをキャンセル新しいアイデンティティを再登録する。 |
| `instance.close()` | 利用が終わったSQLite保存先との接続を閉じる。 すべてのサブスクリプションを終了し、その後の読書を拒否します。 |

[宣言](../../../../../../sdk/typescript/src/tool-project-sync.ts#L11) · [操作の契約](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## readDraftScaleContext

[EN](../../../../en/sdk/reference/javascript/tools.md#readdraftscalecontext) · [ES](../../../../es/sdk/reference/javascript/tools.md#readdraftscalecontext) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#readdraftscalecontext)

**使う場面**　選択した小節のコードとスケールをツールへ渡したい。

**得られるもの**　区間と交差する和声イベントを元の範囲・順序で読み、その文脈を提案要求用に符号化できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

彼らの著名な順序でコア・ハーモニーの交差点を読む。

~~~js
readDraftScaleContext(source, maxByteLength, startTick, endTick)
~~~

**戻り値** `{ original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }`

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L21) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## resolveDraftCoreCompOutputNotes

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftcorecompoutputnotes) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftcorecompoutputnotes) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftcorecompoutputnotes)

**使う場面**　Compのどの出力ノートが元テイクのノートに由来するか追いたい。

**得られるもの**　テイクと出力ノートの対応をたどり、編集すべき出力側の対象を特定できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

明示的に選択されたノートを、選択した Comp の著作出力クリップに置く。

~~~js
resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)
~~~

**戻り値** `readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L104) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L453)

## resolveDraftCoreVelocityCompSpans

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftcorevelocitycompspans) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftcorevelocitycompspans) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftcorevelocitycompspans)

**使う場面**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホストによって選択された Comp を見る前に Core Take Group を有効にします。

~~~js
resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)
~~~

**戻り値** `readonly DraftVelocityOwnerSpan[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L86) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L423)

## resolveDraftVelocityCompSpans

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftvelocitycompspans) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftvelocitycompspans) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocitycompspans)

**使う場面**　テイクが切り替わる選択範囲で、どの区間がどのテイクか知りたい。

**得られるもの**　Compの区間と所有テイクを対応付け、強弱の編集範囲を決められる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホストによって選択された Core Comp 地域リストを編集可能な所有権スペースにプロジェクトします。

~~~js
resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)
~~~

**戻り値** `readonly DraftVelocityOwnerSpan[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L171) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L409)

## resolveDraftVelocityOwnerNotes

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftvelocityownernotes) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftvelocityownernotes) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocityownernotes)

**使う場面**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

各採択された所有権の間隔にノート候補者を解決する。

~~~js
resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)
~~~

**戻り値** `readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L248) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L266)

## resolveDraftVelocityOwnerSpans

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftvelocityownerspans) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftvelocityownerspans) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocityownerspans)

**使う場面**　選択範囲をテイクやトラックの所有者ごとに分けて編集したい。

**得られるもの**　所有者別の対象ノートや時間区間を得て、別パートへの誤適用を避けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

編集範囲を分割するには、ホストの採用されたTake/Clip所有権を使用します。

~~~js
resolveDraftVelocityOwnerSpans(startTick, endTick, spans)
~~~

**戻り値** `readonly DraftVelocityOwnerSpan[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L263) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L260)

## resolveDraftVelocityScope

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftvelocityscope) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftvelocityscope) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocityscope)

**使う場面**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

ホストで供給される範囲をアクティブタックで解決し、欠けているスピードを現実化しない。

~~~js
resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds)
~~~

**戻り値** `readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L324) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L228)

## resolveDraftVelocityTargetRange

[EN](../../../../en/sdk/reference/javascript/tools.md#resolvedraftvelocitytargetrange) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftvelocitytargetrange) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocitytargetrange)

**使う場面**　トラック・テイク・選択範囲の指定から編集可能なノートを決めたい。

**得られるもの**　指定対象のtick範囲やノートを特定し、強弱変更の提案対象を絞れる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スコア ティックで ID によって Core Chord または Section を解決します。

~~~js
resolveDraftVelocityTargetRange(source, maxByteLength, kind, id, bounds)
~~~

**戻り値** `Readonly<{ startTick: number; endTick: number; }> | null`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L291) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L243)

## selectDraftGlobalMixParameters

[EN](../../../../en/sdk/reference/javascript/tools.md#selectdraftglobalmixparameters) · [ES](../../../../es/sdk/reference/javascript/tools.md#selectdraftglobalmixparameters) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#selectdraftglobalmixparameters)

**使う場面**　ミックス一覧からトラックやパラメーターの条件で編集候補を絞り込みたい。

**得られるもの**　条件に一致する対象のIDとプロジェクト・カタログの改訂を取得できる。

**関連する仕様分野**　[OSTFツール](../../../../../OVERVIEW.ja.md#tools)

検証済みの一覧から対象パラメーターを選びます。プロジェクトの内容は変わりません。

~~~js
selectDraftGlobalMixParameters(inventory, query)
~~~

**戻り値** `DraftGlobalMixParameterSelection`

[宣言](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L261) · [操作の契約](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L18)

## stageDraftNoteSplits

[EN](../../../../en/sdk/reference/javascript/tools.md#stagedraftnotesplits) · [ES](../../../../es/sdk/reference/javascript/tools.md#stagedraftnotesplits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#stagedraftnotesplits)

**使う場面**　ノートの分割案にIDを割り当て、確定前に競合を確認したい。

**得られるもの**　元のIDを最初の音に残し、追加の音に新しいIDを持たせた編集計画を得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

同じプロジェクトレビューで提案にホストが提供するIDを割り当てる。

~~~js
stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)
~~~

**戻り値** `readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]`

[宣言](../../../../../../sdk/typescript/src/tool-note-split.ts#L414) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L122)

## stageDraftScaleAdditions

[EN](../../../../en/sdk/reference/javascript/tools.md#stagedraftscaleadditions) · [ES](../../../../es/sdk/reference/javascript/tools.md#stagedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#stagedraftscaleadditions)

**使う場面**　既存スケールや別の編集と衝突しないことを確認してから追加したい。

**得られるもの**　改訂、ID、区間の重なりを確認した追加案をホストの確定処理に渡せる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core) · [OSTFツール](../../../../../OVERVIEW.ja.md#tools)

ホストの現在の修正と既存のスケールの配置に対するステージ追加。

~~~js
stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing)
~~~

**戻り値** `readonly DraftScaleAddition[]`

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L90) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L151)

## writeDraftCoreCompOutputVelocities

[EN](../../../../en/sdk/reference/javascript/tools.md#writedraftcorecompoutputvelocities) · [ES](../../../../es/sdk/reference/javascript/tools.md#writedraftcorecompoutputvelocities) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorecompoutputvelocities)

**使う場面**　テイク編集で採用したCompの出力ノートに強弱を付けたい。

**得られるもの**　対応する出力ノートのベロシティを変更した譜面・パッケージを得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

スピード編集のみを、明示的に選択された Comp の著作出力に準備します。

~~~js
await writeDraftCoreCompOutputVelocities(source, expected, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L126) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L440)

## writeDraftCoreNoteSplits

[EN](../../../../en/sdk/reference/javascript/tools.md#writedraftcorenotesplits) · [ES](../../../../es/sdk/reference/javascript/tools.md#writedraftcorenotesplits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorenotesplits)

**使う場面**　単体の.ostf譜面で、長い1音を刻んで途中に休符を入れたい。

**得られるもの**　指定したクリップ内のノートを分割したCoreを取得できる。打点ごとに開始・終了・強さを指定する。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![音高60の持続音を同じ高さの2音に分割したピアノロール](../../../../../images/api/ja/note-split.svg)

単体Coreで800～1040 tickの音を、同じ高さの800～900 tickと920～1040 tickの2音に分けます。間の20 tickは休符です。

編集を準備して、基本的な単一のコア 5.4 スコアでノートをリダイレクトします。

~~~js
await writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言](../../../../../../sdk/typescript/src/tool-note-split.ts#L20) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L336)

## writeDraftCoreNoteVelocities

[EN](../../../../en/sdk/reference/javascript/tools.md#writedraftcorenotevelocities) · [ES](../../../../es/sdk/reference/javascript/tools.md#writedraftcorenotevelocities) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorenotevelocities)

**使う場面**　単体の.ostf譜面で、選択した音だけアクセントを強めたり弱めたりしたい。

**得られるもの**　指定クリップに直接属するノートのベロシティを変更したCoreを得る。音高、開始位置、長さを保って強弱を編集できる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

![3音のベロシティの比較。選択した2音だけが変わる](../../../../../images/api/ja/velocity.svg)

単体Coreで1音目のベロシティを60から70に変え、未指定だった2音目には50を設定します。選択外の音は55のままです。

明示的に選択された直接クリップノートのための独立したコア編集を準備します。

~~~js
writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes)
~~~

**戻り値** `Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L458) · [操作の契約](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L16)

## writeDraftCoreScaleAdditions

[EN](../../../../en/sdk/reference/javascript/tools.md#writedraftcorescaleadditions) · [ES](../../../../es/sdk/reference/javascript/tools.md#writedraftcorescaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorescaleadditions)

**使う場面**　合意したスケールを楽曲に保存し、ツールがない環境でも読みたい。

**得られるもの**　選択した区間のスケールを追加した譜面または対応パッケージを得られる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

単独スコアを構築し、選択したスケール範囲のみが拡張されます。

~~~js
await writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言](../../../../../../sdk/typescript/src/tool-scale.ts#L62) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../examples/sdk/tools-editing/host.mjs#L340)

## writeDraftCoreVelocityBatch

[EN](../../../../en/sdk/reference/javascript/tools.md#writedraftcorevelocitybatch) · [ES](../../../../es/sdk/reference/javascript/tools.md#writedraftcorevelocitybatch) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorevelocitybatch)

**使う場面**　複数クリップにまたがる強弱の変更をまとめて適用したい。

**得られるもの**　所有者と対象クリップ・ノートの対応を確認し、クリップ単位の編集を一括書込に使える。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

1 つの候補者を特定の直接のクリップ所有者にピンクされたスコアで準備します。

~~~js
await writeDraftCoreVelocityBatch(source, expected, maxByteLength, edits)
~~~

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L43) · [操作の契約](../../API_REFERENCE.md#note-split-editing) · [実際の呼び出し](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L524)
