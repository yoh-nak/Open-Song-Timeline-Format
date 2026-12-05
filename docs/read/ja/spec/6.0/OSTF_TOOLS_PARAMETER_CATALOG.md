# OSTF Tools パラメーターカタログ

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

**開発草案 · 翻訳支援あり**

ホストが許可した、プロジェクト内のプラグイン1インスタンス分のパラメーターを照会します。

`revision` はカタログ契約の版（1）です。`projectId` と `instanceId` で対象を示し、`projectRevision` と `catalogRevision` でプロジェクトとカタログの現在の改訂を示します。`plugin.format` と `plugin.pluginId` は形式と製品を識別します。

`parameters[]` の各項目は `id`、`name`、任意の `description` を持ちます。任意の `semantic` は意味のIDとその出所（`vendor`、`adapter`、`host`）を示します。`access` の `read`、`write`、`automate`、`modulate` は独立した権限です。現在値 `value` は `read` が有効なときだけ入ります。

`number` は有限の `minimum` と `maximum`、`unit` を持ちます。任意の `conversion` は `kind: "linear"` と `nativeUnit`、`nativeMinimum`、`nativeMaximum` で、ネイティブ値の区間から公開値の区間への線形対応を説明します。`boolean` は真偽値です。`choice` は `choices` にある `id` を使い、`label` は表示用です。

SDKは最大65,536バイトのUTF-8 JSONを読み込み、重複キー・ID、未知の項目、型や権限と合わない値を拒否します。適用直前にホストが対象、改訂、権限を確認し、アダプターが実際の精度と範囲を検証します。

Windowsの参照例では、VST3の正規化値とCLAPのゲイン比を公開値のパーセントにそろえ、適用前・適用後・Undo後の現在値を両SDKで照合します。真偽値と選択式は共通JSONで検証します。 [実行例](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

[原文](../../../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

<a id="typed-edit-proposal-reference"></a>

解析済みの提案と現在の許可済みカタログを渡すと、TypeScript・PythonのSDKで適用前の判定を実行できます。 [SDK API](../../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## 型付き提案を適用前に照合する

`set-typed-plugin-parameter` · `plugin-parameter`

`projectId`, `instanceId`, `projectRevision`, `catalogRevision`, `parameterId`, `before`, `after`.

数値には公開単位を指定します。照合に通った提案を適用する際は、承認後にアダプターがネイティブ値を再確認します。既存の数値編集の形式も引き続き利用できます。 [`set-plugin-parameter`](../../../../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md#typed-edit-proposal-reference)

CLAPの検証用スイッチでは、意味が分かっているネイティブ値0と1をJSONの真偽値に対応付けます。値が2つあるだけでは、そのパラメーターの意味は決まりません。 [真偽値の再現手順](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

提案IDは表示名や表示順から独立しています。アダプターはIDをネイティブ値に対応付けます。 [選択式の再現手順](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="routing-edits-to-multiple-instances"></a>
### 複数のインスタンスに編集を届ける

参照ホストは許可されたインスタンスを列挙し、選択したIDと提案の対象を照合します。両形式でプロジェクトの改訂を共有します。Undoでも現在の読み取り・書き込み権限を確認します。 [VST3 / CLAP](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

インスタンスの列挙と確定結果の再取得には、クライアントごとの許可を適用します。クライアントは自分の直近の取り消し可能な編集をUndoできます。接続を閉じるとそのクライアントのアクセスが失効し、ほかのクライアントは同じプロジェクトと改訂を引き続き使えます。

ホストはProject Syncで見える範囲とデバイスの操作権限を合わせて指定します。購読を置き換えたり終了したりすると旧接続は失効し、新しい接続では確定結果の再取得範囲も新しくなります。

新しい適用またはUndoごとに改訂を一度だけ発行します。再送や拒否では発行しません。ビューの取得失敗時は同期が保留になり、後続の編集を確定する前にホストが発行を再試行します。

共通のチェックポイントに対象デバイスの状態を保存します。直近の編集をUndoすると、もう片方の保存結果を含む直前のZIPが復元されます。 [OSTFP](../../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

保存先はチャンネルIDとデバイスIDで特定します。フォーマットと製品IDは、取得した状態を読み込める製品かどうかの照合に使います。

別プロセスの保存を読み込むときは、すべてのデバイスの参照と状態を照合してから改訂を発行します。復元に失敗した場合は実機を元に戻し、以前のビューを保持します。 [OSTFP](../../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

復元中にさらに新しい保存が確定した場合、途中で復元した状態を戻し、古いチェックポイントは通知しません。複数の保存改訂をまたいだ場合は最新のチェックポイントを開き直します。

元の状態にも戻せない場合は、購読していないローカル接続を含め、旧セッションの操作と確定結果の再取得を失効させます。次のセッションは保存済みのチェックポイントから開きます。

<a id="block-scoped-automation-proposal-reference"></a>

## ブロック単位のオートメーション提案

`automate-typed-plugin-parameter` · `plugin-parameter` · `blockId` · `points[{frameOffset, value}]`

ホストはブロックIDを特定のレンダーブロックと時刻基準・範囲に結び付けます。サンプルフレーム位置は0から始まる整数で重複なく昇順に並べ、ブロック長未満にします。値は次のポイントまたはブロック末尾まで有効です。ホストは読取・オートメーション権限、現在値、改訂とブロックIDを照合し、承認後の適用直前に再確認します。 [共通の再現手順](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

## 保存したデバイスオートメーションの1点を置き換える

元のZIPの識別情報、レーンID、既存の整数Source Tick、0〜1の正規化値を渡します。更新するのは数値ステップの1点とProductionのハッシュです。他のProductionの値、Score、ネイティブ状態、素材のバイト列を維持します。 [再現手順](../../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

同じ種類のレーンで、空いているSource Tickに正規化値を1点挿入するSDK操作もあります。すでに点がある位置は拒否し、ホストはUndoのために元のZIPを保持します。 [SDK API](../../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

削除は既存の点1つを対象とし、レーンを保持します。レーンには1点以上が必要です。デバイスレーンの新しい先頭点より前では、保存上の基準値は未解決です。 [SDK API](../../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="negotiating-a-persisted-edit"></a>

### 保存編集をネゴシエートする

`edit-saved-device-automation-point` · `saved-device-automation-point` · `edit-transaction` · `saved-automation-edit`

`projectId`, `baseRevision`, `baseSha256`, `laneId`, `atTick`, `before`, `after`

両SDKが同じ保存編集提案をエンコードします。ホストは許可されたレーンとTick、改訂、ZIPのハッシュ、変更前の値を照合します。確定直前に権限を再確認し、改訂が一致するときだけ保存します。先に別の保存が行われた場合は競合で拒否し、拒否された提案にUndoは発行しません。

挿入では同じ対象IDに対し、`insert-saved-device-automation-point` と機能 `edit-transaction`・`saved-automation-insert` を使います。`before` は空き位置を示すJSONの `null` です。確認したZIPを照合し、先に保存された変更や既存の点を上書きしません。 [再現手順](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

Windowsの実VST3 Toolも、ネイティブの提案インターフェースから挿入案を返します。保存直前に空き位置を照合するのはホストです。

削除には `remove-saved-device-automation-point` と `saved-automation-remove` を使います。提案は照合済みの数値を `before`、JSONの `null` を `after` に入れます。ホストは保存前に改訂と既存点を確認します。 [再現手順](../../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="refreshing-saved-point-views-after-commit"></a>

### 保存確定後にポイントの表示を更新する

両SDKのホストがSQLiteの確定済み改訂から閲覧範囲に応じたポイントを読み出します。編集とUndoは改訂2と3を通知します。プレビュー、拒否、古い提案では通知しません。保存競合では確定した側の改訂だけを通知します。閲覧範囲を曲名に狭めた後は以前の応答を拒否します。 [保存したオートメーションを確定後に同期する](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

Windowsでは保存編集コマンドに同期プローブとフィクスチャーのパスを追加します。各SDKの7工程を2つのVST3 Toolインスタンスで再生し、閲覧データのバイト列、遅延応答、解除済み購読を照合します。

<a id="vst3-proposal-round-trip"></a>

#### VST3の提案の往復

ホストは対象を示す6項目を提案ABIで渡します。VST3フィクスチャーは変更後の値を加えて返し、その提案は両SDKの提案とバイト単位で一致します。ホストが対象の一致と権限を照合し、承認済みの編集だけを保存します。 [VST3のToolから保存編集の提案を受け取る](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

CLAP側の保存が先に確定すると改訂が進みます。その改訂でVST3 Toolから取得し直した提案は、CLAP側の保存を維持します。UndoでCLAP保存時と完全に同じZIPが戻っても、改訂は進むため古い提案は拒否されます。

Windowsの実VST3 Tool2個でも競合側の7工程を再生します。改訂2から5までを再読込し、競合で負けた提案とUndo後の古い再送ではスナップショットを読み取りません。

挿入時の同期ビューでは、指定したTickに保存点がなければ `normalizedValue: null` を返します。挿入とUndo、競合に勝った保存はそれぞれ確定後に値を通知します。 [再現手順](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)
