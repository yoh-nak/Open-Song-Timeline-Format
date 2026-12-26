<a id="open-song-timeline-format-sdk-for-typescript-and-javascript"></a>
# TypeScript・JavaScript版OSTF SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/typescript/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/typescript/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/typescript/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/typescript/README.md)



[保存されたMIDI操作を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [音素のタイミング](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[選んだ区間のノートと歌詞を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#lyric-window)

[イラストされた言語参照](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/sdk/reference/typescript/README.md)

Node.js SDK について **1.1.28** はGitHub Releases向けのnpmアーカイブに収録します。CoreスコアとOSTFPを読み取り、原本を保持し、対象を限定した編集、検証、変換を提供します。ホストは実行中のSDKにLite、Expression、Portable DSP、Reproducibilityの対応操作を問い合わせられます。 [SDKのリリース一覧](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases) · [スケジュールとSDK範囲](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11)

<a id="scale-additions"></a>
<a id="adding-scales--sdk-1x"></a>
## スケールの追加・SDK 1.x

パッケージのルートを使用して、選択を交差させる調和を読み、タイムされたスケールを加えます
既存のコードやスケールを変更することなく。

```text
readDraftScaleContext(source, maxByteLength, startTick, endTick) → { original, ppq, startTick, endTick, chords, scales }
encodeDraftScaleContext(context) → Uint8Array
parseDraftScaleAdditions(source, startTick, endTick) → readonly DraftScaleAddition[]
stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing) → readonly DraftScaleAddition[]
writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal) → Promise<{ original, output, inspection }>
writeOstfpScaleAdditions(source, expected, limits, startTick, endTick, proposal, options?) → Promise<ByteSequence>
```

スコアティックスのハーフオープンレンジをパスします。 ステージングは、既存のスケールの配置をすべて必要とします。
オリジナルのアーティファクトアイデンティティをライターに供給します。 ネイティブの候補モードを使用する
OSTFP. 原題名が有効のままであること. 作家が今拒絶する IDs 既に他の場所で使用
スコアおよび変形したコードのプレースメント。 新鮮な ID を割り当て、新しい stale を更新します。
再試行前の選択。 詳しくはこちら [修正1例とエラー](../../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="selected-split"></a>
<a id="splitting-selected-notes--sdk-1x"></a>
## 選択したノートの分割・SDK 1.x

パッケージのルートを使用して、持続的なノートを繰り返したアタックに変えます。 まずは、
ID は提案書の順序で、それに続くすべての打撃のための新しい ID を提供し。

```text
parseDraftNoteSplits(source, selectedNotes) → readonly DraftNoteSplit[]
stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds) → readonly groups
writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds) → Promise<{ original, output, inspection }>
writeOstfpNoteSplits(source, expected, limits, trackId, clipId, selectedIds, proposal, newNoteIds, options?) → Promise<ByteSequence>
```

パーサーは、選択したハーフオープンスコアティック間隔に対する提案をチェックします。
ステージングは、リビジョンと予約の確認 IDs. 作家はオリジナルの工芸品を必要とします
候補を返す前に提案全体を識別し、検証します。 候補の活用
ネイティブOSTFPのモード。 ID リストを渡すと、文字列を決して渡しません。 同じストロークを1本追加
オリジナルのノートバイトを保存します。 既存の名前と呼び出しのシグネチャは変更されません。
See [修正1、例とエラー](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison).

<a id="selected-velocity"></a>
<a id="selected-attack-velocity--sdk-1x"></a>
## 選択されたアタック速度・SDK 1.x

パッケージのルートを使用して、ピッチ、タイミング、リリース速度を変更することなく、1つのクリップで選択したノートを柔らかくします。

```text
parseDraftVelocityChanges(source) → readonly DraftVelocityChange[]
writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes) → { original, output, inspection }
writeOstfpNoteVelocities(source, expected, limits, target, selectedNoteIds, changes, options?) → Promise<ByteSequence>
```

Revision 1 は JSON 配列を受け付けます。 `{noteId, before, after}` 最大65,536 UTF-8バイト。
null は、非在の優先値のみに使用します。. 選択された供給の独特な IDs 少なくとも1つの変更。
直接コア 5.4.0 および 6.0.0 のノートのために、候補をから読んで下さい `output`. スコアだけOSTFPのため
オリジナルのアーカイブ ID を供給し、ネイティブ版の候補モードを使用します。
コミットする前に新鮮さをチェックしてください。 ドラフト名は有効です。 今すぐ選択を複製する
転送前に失敗し、変更されていない速度トークンは、その綴りを保持します。
See [契約、診断および例](../../examples/sdk/tools-editing/README.md#compare-score-edits).

<a id="tools-negotiation"></a>
<a id="stable-tools-negotiation--sdk-1x"></a>
## 安定したツールの交渉・SDK 1.x

`negotiateDraftTool(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>): Readonly<{ revision: number; operations: readonly string[] }> | null`

パッケージのルートと `ostf-sdk-development/tools` 同じ機能を輸出して下さい。 既存の発信者は、Draft のスペルを保持します。 本開発契約は、SDK 1.x 間でのインポート、シグネチャ、動作を以下に保持します。 過去のリリースは変更しません。

```js
import { negotiateDraftTool } from "ostf-sdk-development/tools";
const target = "track-range";
const row = { operation: "listen", target, requiredHostFeatures: [] };
const host = { revisions: [1, 2], operations: [row] };
const tool = { revisions: [2, 3], operations: [
  { ...row, requiredHostFeatures: ["start", "stop", "track-output"] }
] };
const available = new Set(["start", "stop", "track-output"]);
negotiateDraftTool(host, tool, target, available); // { revision: 2, operations: ["listen"] }
available.delete("stop");
negotiateDraftTool(host, tool, target, available); // null
```

非エンパティ識別子でデコードされた宣言を使用します。 運営の各リストは、その所有者が広告するすべてのリビジョンに適用されます。 ホスト行リストは、操作/ターゲットのペアをサポートしました。 機能セットは、現在のホスト機能を提供します。 各ツールの行には、リストされているすべての機能が必要です。 文字列は正確にマッチします。 最も高く共有された肯定的な安全な整数は勝ちます。 各業務の第1弾は、注文を決定します。 別の行は、独立して修飾することができます。 空の交差点はnullを返します。 入力は変更されず、結果とリストが凍結されます。

ツール要件のスペーサーまたは空の機能識別子は、もはやアクセスを許可できません。 機能を必要としない操作のために空の配列だけを使用して下さい。 交渉の前にワイヤデータを検証します。 選択またはホストの状態の変更時の機能を更新して下さい。 契約は、発見、編集の承認、実行、またはUndoの保証を提供しません。

パフォーマンスの順序で繰り返しバーを表示するには、電話 `readCoreVisitNoteWindow`」それぞれの結果は、そのソースノートを保持し、その通りにゲートが聞こえた。 [働いた例](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11/examples/sdk/visit-note-window) トラックは、一つのパスで明確に休むことができます。 [トラック例](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-package"></a>
## 地元パッケージをインストール・チェック

アプリの作業フォルダーで、ダウンロードしたアーカイブをインストールします。MusicXMLパーサーの依存関係がローカルキャッシュにない場合は、npmが取得します。

```sh
npm install ./ostf-sdk-development-1.1.28.tgz
```

開発ブランチから作ったパッケージを試す場合は、インストールコマンドに手元のファイル名を指定してください。導入したSDKの版と対応機能は下の例で確認できます。上のダウンロード先は公開版です。

この例をESモジュールとして実行します。SDK バージョンと、インストールされた結合によって宣言されたオファー ID を印刷します。

```js
import { SDK_VERSION, describeCapabilities } from "ostf-sdk-development";

const profile = JSON.parse(new TextDecoder().decode(describeCapabilities()));
console.log(SDK_VERSION, profile.offers.map(offer => offer.id));
```

独自のスコアを確認するには、走る `npx --no-install ostf-validate --auto-core song.ostf`」JSON レポートは、実行されたチェックを特定します。それぞれの編集または変換には、それぞれのサポートされた入力、予算、および診断が含まれています。TypeScript の声明はアーカイブに含まれています。 [API 参照](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="build-from-source"></a>
## 源から作られた

リポジトリのルートで、走る `python tools/bootstrap_baseline.py` 固定テスト入力の準備内 `sdk/typescript`走る `npm ci`, `npm run typecheck`, `npm run build` そして、 `npm test`」ロックファイルは TypeScript 5.9.3 をインストールします。パッケージはNode.js 22 またはそれ以降をターゲットにします。オプションのSQLiteストアには、実行時間が必要です。 `node:sqlite`」ブラウザの実行は無制限です。

SDKはMITライセンスの下にあります。見る `LICENSE` そして、 `UNICODE-LICENSE` 含まれる通知について。

[SDK 0.2.0 ノートウィンドウの例とピアノロール](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#note-window)

<a id="immediate-parameter-changes"></a>
## 即時パラメータの変更

`checkDraftToolParameterProposal(catalog, request)`

新規タイプのカタログを使用して、提案されたゲイン変更を確認します。 SDK は、ターゲット、リビジョン、読み取り、書き込み、付与、現在の値、ドメインを確認します。 ホストは確認とネイティブディスパッチを所有しています。 既存のSDKの署名は変更されません。

同期参照アダプタを適用するとUndoのために、正確な観察値を返す必要があります。 `applied`. 欠落、誤型、または異なる値が生成される `reopen-required`. 既に書き込まれている可能性があります。 再試行の前に装置を再開し、点検して下さい。 参照ホストは、成功レシートを発行したり、この場合のリビジョンを事前に発行しません。 Python セッションは、Project Sync と Revokes クライアントのハンドルを閉じます。

[参照チェックを実行する](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="block-automation-validation"></a>
## 自動化検証をブロックする

`checkDraftToolParameterProposal(catalog, request, block)`

SDK 1.xは1つのリビジョン1のステップまたは線形ランプの提案を承認されたカタログおよびホストissuedブロックから点検します。 フレームのオフセットは厳密に内で増加しなければなりません `[0, frameCount)`. Ramps は、明示的に有効な数値パラメータを必要とします。 期間は、ブロックの長さまで正の整数です。 ランプは、次のブロックで終了する場合があります。 ホストは、リクエスト全体で優れたイベントを追跡します。

A `checked` 結果は、さらなるレビューを許可します。 参照ホストは、ブール付与を要求し、別々に確認し、ハンドオフコールバック後にアクセス、ブロックIDおよびカタログを再確認します。 期限切れまたは交換されたオファーのリターン `stale-block`. 呼び出されたアクセスのリターン `denied`. オーディオをディスパッチします。 SDK のシグネチャや決定書の発行は変更されません。

[ペアのチェックを実行する](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="saved-device-automation-points"></a>
## デバイスの自動化ポイントを節約

`insertOstfpDeviceAutomationPoint`, `replaceOstfpDeviceAutomationPoint`, `removeOstfpDeviceAutomationPoint`

SDK 1.xは1つのプロダクションセッションコンパニオンでサポートされているOSTFPで1つの数値デバイスステップポイントをサポートしています。 ID で車線をアドレスし、非負の安全な整数ソース ティックを使用します。 空のダニだけをインサートします。 既存のポイントのみを交換または削除します。 値の範囲は 0 から 1 までです。 最後のポイントを取り除くことは拒否されます。 最初のポイントを外した後、次の点前のベースラインは未解決です。

作家は候補のバイトを返す。 ZIP ID のストールを拒絶し、変更されていない置換に元のバイトを保存します。 参照ホストは、正確なUndoの後に保存されたリビジョンをチェックします。 boolean のみ `true` 保存または付与許可を確認します。 与えられた文字列または数字を指定したホストは、明示的なブールを渡す必要があります。 SDK のシグネチャは変更されません。

[ペアされた例を実行します。](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="parameter-catalog-reads"></a>
## 変数 カタログは読みました

`parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog`

制御を表示するには、ホスト認証パラメータ1(最大65,536 UTF-8バイト)を1つ読みます。 パラメータ ID を使用して選択します。 名前および選択のラベルは繰り返すかもしれません。 読み込みアクセスのみで現在の値を表示します。 書き込み、自動化、モジュレーションは独立した助成金です。

SDK は構造とドメインを検証します。 値を表示する前に、返されたインスタンスと製品が検出とプロジェクトに対して確認し、現在のリクエストに対するリビジョンを行います。 否定された管の応答(`null`) は有効な空のパラメーターリストと異なる。 不一致の返信は破棄されなければなりません。 編集を行う前に再読み込みします。 SDK 1.xは、既存のシグネチャと診断を保持します。 移行は必要ありません。

[ペアされた例を実行します。](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

<a id="project-sync-notifications"></a>
## プロジェクト同期通知

SDK 1.xは、シリアル化されたインプロセスポーリングを保証します。 それぞれのオープンプロジェクトを一意の ID に与えます。 ポイル `notice` 最後から **募集職種** 送信者でもリビジョン。 逃した投票を繰り返します。 オンリーワン `notify`, 古いスナップショットを隠して使用 `read` そして、 `accept` リフレッシュする。 新しい通知は、最小限の許容リビジョンを上げます。 クライアントをクローズ解除します。

コミット後の完全承認されたビューを公開します。 キャプチャの発生時にコミットまたは閉鎖を補う `SDK.STALE_ARTIFACT`. スコープの変更セットが上昇する `SDK.INVALID_ARGUMENT`. ネザーの失敗は拒否されたビューを公開します. 署名の移行は必要ありません。. 持続性および外的な DAWs この保証の外にあります。

[ペアされた例を実行します。](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)
