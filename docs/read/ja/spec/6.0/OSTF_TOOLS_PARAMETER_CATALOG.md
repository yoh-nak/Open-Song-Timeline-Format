# OSTF Tools パラメーターカタログ

[![English](../../../../images/nav/lang-en.svg)](../../../en/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

**開発草案 · 翻訳支援あり**

**開発草案。** カタログrevision 1は、ホストが許可した、読み込み済みプラグイン1インスタンス分のビューを定義します。[Editing Profile](OSTF_TOOLS_EDITING_PROFILE.md)と[Project Sync](OSTF_TOOLS_PROJECT_SYNC.md)と併用できる任意の実行時通信です。改訂はCoreとOSTFPのバージョンから独立しています。既存Toolの発見と編集要求は従来の契約に従います。

<a id="identity-and-capabilities"></a>
## 識別情報と対応機能

| フィールド | 意味 |
|---|---|
| `revision` | カタログ契約の改訂。この草案は1を受け付けます。 |
| `projectId`、`instanceId` | 現在開いているプロジェクトと、読み込み済みのプラグインインスタンス。スコープはホストが管理します。 |
| `projectRevision`、`catalogRevision` | 正の安全な整数。確定した編集でプロジェクトの改訂が進み、記述や機能の割り当てが変わるとカタログの改訂が進みます。書き込みを提案する前に、クライアントは再読込し、現在の権限と照合します。 |
| `plugin.format`、`plugin.pluginId` | 形式と製品を示す不透明な識別子。パラメーターIDは、このカタログ内で一意の不透明な文字列です。 |
| `parameters[].id`、`name`、`description` | カタログ内で安定したパラメーターID、表示名、任意の説明。人向けの表示名や説明はIDと独立して変更できます。 |
| `parameters[].semantic` | 任意の `id` と `source`。出所は `vendor`、`adapter`、`host` のいずれかで、意味の主張の出所を示します。省略は意味が不明であることを示します。意味IDが同じという情報だけでは、音が等価だと判断したり置換を許可したりできません。 |
| `parameters[].access` | このビューの独立した4つの真偽値 `read`、`write`、`automate`、`modulate`。読み取りが許可されているときは現在値が必須で、権限がなければ値を省きます。ホストが現在の権限と実装済みの操作から有効なアクセスを求めます。 |

<a id="values-and-conversion"></a>
## 値と変換

| パラメーター型 | 値と範囲 |
|---|---|
| `number` | 有限な数値です。有限で両端を含む `minimum` と `maximum`、空でない `unit` を持ちます。区間幅も有限である必要があります。固定値では最小値と最大値が同じでも構いません。 |
| `boolean` | JSONの `true` または `false`。 |
| `choice` | `choices` に宣言した文字列IDのいずれか。各選択肢は `id` と表示用の `label` を持ちます。ラベルの重複は許可し、IDの重複は拒否します。 |

数値パラメーターは、`kind: "linear"`、`nativeUnit`、`nativeMinimum`、`nativeMaximum` を持つ `conversion` を宣言できます。ネイティブの下限は上限より小さく、幅は有限です。両端は昇順の公開区間 `[minimum, maximum]` に対応します。ネイティブ値の区間内での比率を使い、公開区間の同じ比率にある値を求めます。省略時に公開されるのは表に出す値域のみです。アダプターはネイティブ範囲の明示的な部分区間を公開でき、編集の適用時に実際の変換を行い、ネイティブ側の精度、範囲、現在の状態を確認します。

パーサーはUTF-8で最大65,536バイトを受け付けます。JSONキーやIDの重複、未知のフィールド、不正な改訂、宣言された型や権限と合わない値は拒否します。パラメーターの空配列は有効です。カタログは利用できる操作を記述し、ホストが適用時の権限と情報の鮮度を確認して、ネイティブ操作の結果を返します。

TypeScriptとPythonのSDKは数値、真偽値、選択式の記述子を読み取ります。Windowsの参照試験では、実VST3と実CLAPのゲインのカタログを比較し、共通の値域では両方をパーセントで表します。アダプター内部ではVST3は正規化値、CLAPは線形ゲイン比率を使います。この参照試験で適用するのは即時の数値書き込みです。 [実ゲインのカタログを照合する](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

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

<a id="linear-ramps-in-an-issued-block"></a>
## 発行されたブロックの線形ランプ

任意のrevision 1操作 `ramp-typed-plugin-parameter` は、対象 `plugin-parameter` とホスト機能 `offline-linear-render` を使います。対象インスタンスで保証できる補間をホストが公開できるよう、ステップと個別にネゴシエートします。ホストはブロックを発行し、対象にできる数値パラメーターIDを `linearParameterIds` に列挙します。対象には `read` と `automate` の両権限が必要です。権限がなければ `denied` が返ります。

入力のID、改訂、`before`、`unit`、`blockId` はステップ提案と共通です。各点は `frameOffset`、`value`、`durationFrames` を持ちます。ランプは `frameOffset` で保持していた値から始まり、`frameOffset + durationFrames` で `value` に達します。オフセットは発行したブロック内で、長さは1から `frameCount` までの整数サンプルフレームです。1つの要求内のランプは時刻順で、終端と次の始端は接しても構いません。不正な点、長さ、重複は `invalid-point` になります。ランプを次のブロックへ引き継げるアダプターでのみ、境界をまたぐランプを提供できます。

たとえば512フレームのブロックで、フレーム508から8フレームかけて25%に達するランプを開始できます。目標値には次のブロックで達します。AUv3試験では承認後に権限を再確認し、処理へ渡す際にブロックを消費します。オフラインレンダーは保存済みオートメーションとUndo履歴を変更しません。既存ステップ点は2フィールドのままです。この草案は実行時操作を追加し、公開済みファイル形式への変更を伴いません。 [参照試験](../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py)

ランプが次のブロックへ続く場合、AUv3の参照アダプターは終了位置まで区間を予約します。別の要求から来た場合も含め、同じパラメーターの終了前に始まる新しいステップやランプを拒否します。終了と同じ位置から始まるイベントは受け付けられます。ネイティブ処理の予約前にバッチ全体を検証します。SDKの単一要求の検証では、アダプターのレンダー位置や予約済みイベントを追跡しません。

<a id="reference-timed-offer-discovery"></a>
### 時間指定オファーの照会

ローカルホストは接続に `read-timed-offer`（MCPでは `ostf_read_timed_offer`）を許可できます。引数は `instanceId` です。応答の `offer` には操作、対象、提案の改訂、必要なホスト機能、プロジェクトとインスタンスのID、現在のプロジェクトとカタログの改訂、許可されたパラメーターID、点数上限が入ります。`block` は不透明なID、フレーム数、サンプルレートを持ちます。ホストはブロックを発行し、レンダー範囲が変わると取り消します。たとえば、48000 Hzの512フレームのブロックでリードのゲインに2つの線形ランプ点を使えることを照会できます。参照実装では取得したオファーを1接続に結び付け、失効や処理への引き渡し後など利用できるブロックがなければ `{"offer":null}` を返します。照会はネイティブ処理や保存済みプロジェクトを変更しません。

同じ接続から `instanceId` と提案のJSON文字列を `preview-timed-render` と `render-timed`（MCPでは `ostf_preview_timed_render` と `ostf_render_timed`）に渡せます。ホストは承認後にオファーの識別情報、クライアントとパラメーターの権限、提案を再確認します。承認済みレンダーは処理へ渡す直前にオファーを消費し、参照プロセッサーから上限付きのPCMを返します。別の接続から送った同じ提案は拒否され、消費済みオファーの再送は `stale-block` を返します。処理前にキャンセルを検知した場合、元の範囲が有効な間はオファーが残ります。即時編集とUndoの挙動・互換性は維持されます。

オファーとレンダーの成功応答には `audioFormat` があり、Hz単位の `sampleRate`、`frameCount`、`channelCount`、`layout` を含みます。平坦な `samples` 配列には有限値のPCMが入ります。`planar` の添字は `channel * frameCount + frame`、`interleaved` は `frame * channelCount + channel` です。添字は0始まりです。ステレオCLAP試験のplanarでは、チャンネル0の4サンプルのあとにチャンネル1の4サンプルが並びます。成功時はアダプターのサンプル順を保ちます。サンプル数が不正、または数値でないか有限でない要素があれば `invalid-render-result` を返し、PCMを公開しません。処理へ渡したオファーは消費済みのままです。

時間指定の操作については、参照パイプの `describe` とMCPの `tools/list` が同じ `outputSchema` を公開します。クライアントはオファー、判定、PCM応答の構造を検証できます。サンプル数、権限の有効性、1回限りの処理など、実行時の状態や複数フィールドに依存する条件もホストが検査します。

<a id="pcm-that-exceeds-the-inline-limit"></a>
### インライン上限を超えるPCM

時間指定の結果がインライン上限を超えると、`render-timed` はPCMを保持し、`samples` の代わりに `audioArtifact` を返します。サンプル順は引き続き `audioFormat` が示します。記述子には不透明ID、`encoding: "f64le"`、バイト長、SHA-256、1回に取得できる最大サイズ、有効期間（秒）が入ります。実データはコンテナヘッダーのないリトルエンディアンのIEEE 754 binary64です。たとえば48000フレームのステレオなら768000バイトです。

同じ接続から `read-timed-audio` または `ostf_read_timed_audio` に `instanceId`、`artifactId`、`byteOffset`、`byteLength` を渡せます。取得に成功すると、範囲のバイト列が `dataBase64` で返り、オフセットと長さも付きます。クライアントは同じ範囲を再取得し、結合したデータをSHA-256で照合できます。参照実装は1接続につき1件、最大4 MiB、有効期間60秒、1回の取得は最大16 KiBです。新規保存で前の音声が置き換わります。接続終了、期限切れ、パラメーター権限の失効では `not-found` になります。取得でレンダーを再実行することはありません。参照実装のPCM容量を超えるオファーは承認前に拒否されます。

完了したレンダーの応答を受け取れなかった場合、同じ接続から元の `instanceId` と `blockId` を `read-timed-audio-result` または `ostf_read_timed_audio_result` に渡せます。ホストは接続内で異なるブロックIDを使います。保存していたレンダーの記述子を返し、利用できなければ `not-found` を返します。記述子の再取得とバイト読み取りには同じ権限と期限が適用されます。音声保持後にキャンセルされると元の応答を送らず記述子を残す場合があります。ネイティブ処理に渡す前のキャンセルでは音声を保持しません。

<a id="editing-a-persisted-device-step-point"></a>
## 保存済みデバイスのステップ点を編集する

パッケージのステージングAPIは、アーカイブの正確な識別情報、レーンID、既存のSource Tickで保存済みの1点を特定します。値はProductionのデバイス領域 [0, 1] に正規化されます。点の値とManifest内のProductionのダイジェストを更新し、Score、ネイティブ状態、他のレーンと残りのProductionのトークンを保持します。ホストは編集の確定時に候補アーカイブを保存し、Undo用に元のZIPを保持できます。ブロックの提案はレンダーブロックに限って適用されます。 [保存とUndoの再現手順](../../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

SDKは同じ種類のレーンで、保存点のないSource Tickに正規化数値の点を1つ挿入する準備も行えます。既存点を保持し、Tick順に挿入します。既存点がある場合は `SDK.INVALID_ARGUMENT` を返します。条件付き保存と元のアーカイブを正確に復元するUndoには、同じホストトランザクションを使います。 [挿入例](../../examples/sdk/tools-editing/README.md#insert-a-saved-device-automation-point)

削除の準備には同じアーカイブ識別情報、レーン、既存のSource Tickを渡します。隣の点とレーンは保持し、レーンには少なくとも1点が必要です。前に点がある場合、削除後の空きTickではその保持値を返します。デバイスレーンの新しい先頭点より前では、基準値は未解決です。Undoではホストが保持済みアーカイブを復元できます。 [削除例](../../examples/sdk/tools-editing/README.md#remove-a-saved-device-automation-point)

<a id="negotiating-a-persisted-edit"></a>
### 保存点の置き換えをネゴシエートする

任意の参照操作 `edit-saved-device-automation-point` はエンベロープrevision 1、対象 `saved-device-automation-point`、ホスト機能 `edit-transaction` と `saved-automation-edit` を使います。入力は7項目です。

| フィールド | 意味 |
|---|---|
| `projectId` | ホストがこのプロジェクトに付けた不透明ID。 |
| `baseRevision` | 参照ホストが発行した正の10進数の改訂文字列。 |
| `baseSha256` | 基準アーカイブのバイト列をハッシュ化した小文字のSHA-256。 |
| `laneId`、`atTick` | 保存済みのレーンと既存の整数Source Tick。 |
| `before`、`after` | 現在値と提案値。いずれも [0, 1] の正規化値。 |

ホストはレーンとTickの保存編集権限、現在の改訂、アーカイブの識別情報と点の値を照合し、そのバイト列を基準に変更を準備します。確定時に権限を再確認し、改訂がまだ一致する場合だけ候補を保存します。プレビュー、値が同じ提案、権限による拒否、古い提案では現在のチェックポイントは変化しません。Undoには保存確定の操作結果が必要で、その保存改訂が有効な間だけ元のアーカイブを復元できます。参照実装はこの条件付き保存にSQLiteを使います。

<a id="vst3-proposal-round-trip"></a>
#### VST3の提案の往復

Windowsの参照フィクスチャーは、発見時に返す記述子で保存点の編集を宣言します。ホストは既存のTool提案ABIを使い、`after` を除く6つの項目を送ります。Toolは提案エンベロープと7項目すべてを返します。ホストは応答のエンベロープと文脈項目を要求と照合したうえで、現在の権限、改訂、アーカイブの識別情報を調べます。Toolは選択を断ることができます。試験用Toolは選択した試験点の値を半分にする提案を返し、結果の確定は行いません。 [ネイティブ提案の再現手順](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

保存競合やUndoの後に提案を取り直すには、ホストは現在の改訂、アーカイブ識別情報、点の値を使います。同じアーカイブのバイト列を復元しても、アーカイブ識別情報が同じままホストの改訂は進みます。以前の改訂に対する提案は引き続き無効です。参照実装はCLAPの点変更が確定した版にVST3編集を適用し直し、VST3の適用・UndoのどちらでもCLAP側のレーンを保持します。

Windowsの実VST3 Tool2個でも競合側の7工程を再生します。改訂2から5までを再読込し、競合で負けた提案とUndo後の古い再送ではスナップショットを読み取りません。

<a id="negotiating-a-persisted-insertion"></a>
### 保存点の挿入をネゴシエートする

任意の参照操作 `insert-saved-device-automation-point` は、置換と同じエンベロープrevision 1と対象 `saved-device-automation-point` を使います。必要なホスト機能は `edit-transaction` と `saved-automation-insert` です。入力は置換と同じ7項目です。挿入時の `before` はJSONの `null` で、指定のSource Tickに保存点がないことを示します。`after` は [0, 1] の正規化数値です。別のTickから値が保持されていても、指定Tickは占有されません。

ホストは返された提案を、発行時の挿入操作、レーン、Tick、基準改訂、ZIPのハッシュ、対象が空いているという条件に結び付けます。確定時にはそのレーンとTickの権限を再確認し、現在の改訂と基準の正確なバイト列が一致する場合だけ保存します。現在の改訂で点がある場合は `occupied-point` です。新しいチェックポイントがあれば最初の検証で `stale`、条件付き保存で先に確定されれば `conflict` になります。拒否や競合では、挿入によって現在のチェックポイントやUndo履歴は変わりません。

参照ホストでは、TypeScriptとPythonでエンコードした要求と、ネイティブVST3の提案ABIで挿入を照合します。Windowsの試験用Toolは挿入に対応することを示し、`before: null` を受け取ると、許可されたレーンとTickに1件の提案を返します。別のレーンや数値を置き換える要求は断ります。ステージングや保存の前に点の有無を確認するのはホストです。 [挿入提案の再現手順](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="negotiating-a-persisted-removal"></a>
### 保存点の削除をネゴシエートする

任意の `remove-saved-device-automation-point` は同じエンベロープrevision 1と対象 `saved-device-automation-point` を使います。必要な機能は `edit-transaction` と `saved-automation-remove` です。7項目のうち、`before` は確認済みの正規化値、`after` はJSONの `null` です。Toolへの要求では `after` を省き、返される提案に含めます。

ホストは提案を発行済みの条件に結び付け、権限、改訂、ZIPのハッシュ、点の値の完全な一致を再確認します。点がなければ `missing-point`、レーンの最後の1点なら `last-point` です。ステージング中に別の書き込みが確定すると条件付き保存は `conflict` を返し、先に確定した点を保持します。新しい提案には確定済みの改訂、ZIP、確認した点の値が必要です。確定した削除のUndoでは元のアーカイブを復元します。 [ネイティブ削除の再現手順](../../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="refreshing-saved-point-views-after-commit"></a>

### 保存確定後にポイントの表示を更新する

両SDKのホストがSQLiteの確定済み改訂から閲覧範囲に応じたポイントを読み出します。編集とUndoは改訂2と3を通知します。プレビュー、拒否、古い提案では通知しません。保存競合では確定した側の改訂だけを通知します。閲覧範囲を曲名に狭めた後は以前の応答を拒否します。 [保存したオートメーションを確定後に同期する](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

Windowsでは保存編集コマンドに同期プローブとフィクスチャーのパスを追加します。各SDKの7工程を2つのVST3 Toolインスタンスで再生し、閲覧データのバイト列、遅延応答、解除済み購読を照合します。

挿入の参照ビューでは、指定Tickに保存点がなければ `normalizedValue: null` を返します。前のTickから値が保持されていても、これは点の有無を示します。挿入の再現試験では保存後に新しい点、Undo後に `null`、同じTickで競合した場合は先に確定した点を公開します。新たにスナップショットを読むのは確定済み改訂が通知されたときだけです。 [挿入後の同期試験](../../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

削除も点の有無を表す同じビューを使います。削除が確定すると行は `null` になり、Undoすると点の値が戻ります。拒否された削除はビューを最後の確定改訂のままにします。競合で先に保存された値も保持されます。 [削除後の同期試験](../../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)
