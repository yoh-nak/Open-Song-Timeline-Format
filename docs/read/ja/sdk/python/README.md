<a id="open-song-timeline-format-sdk-for-python"></a>
# Python版OSTF SDK

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/python/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/python/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/python/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../sdk/python/README.md)



[保存されたMIDI操作を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [音素のタイミング](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[選んだ区間のノートと歌詞を読む](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#lyric-window)

[イラストされた言語参照](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/sdk/reference/python/README.md)

Python SDK について **1.1.29** はGitHub Releases向けのwheelに収録します。CoreスコアとOSTFPを読み取り、原本を保持し、対象を限定した編集、検証、変換を提供します。実行時はPython標準ライブラリを使用します。 [SDKのリリース一覧](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases) · [スケジュールとSDK範囲](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11)

パフォーマンスの順序で繰り返しバーを表示するには、電話 `read_core_visit_note_window`」それぞれの結果は、そのソースノートを保持し、その通りにゲートが聞こえた。 [働いた例](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v1.1.11/examples/sdk/visit-note-window) トラックは、一つのパスで明確に休むことができます。 [トラック例](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-wheel"></a>
## ローカル車輪の設置と検査

Python 3.11 またはそれ以降のプロジェクト仮想環境を使用します。ダウンロードされた車輪をインストールします。

```sh
python -m pip install --no-index ./ostf_sdk_development-1.1.29-py3-none-any.whl
```

開発ブランチから作ったパッケージを試す場合は、インストールコマンドに手元のファイル名を指定してください。導入したSDKの版と対応機能は下の例で確認できます。上のダウンロード先は公開版です。

下記の例では、インストールされた結合によって宣言されたオファーをリストします。

```python
import json
from ostf_sdk import SDK_VERSION, describe_capabilities

profile = json.loads(describe_capabilities())
print(SDK_VERSION, [offer["id"] for offer in profile["offers"]])
```

任意を使って `pdf` 追加, 実行 `ostf-convert export-pdf melody.ostf melody.pdf` プリントする [単一のtrebleのメロディー](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/score-pdf/README.md#en). 文書化された開発プロファイルの安定化。

Try `ostf-convert import-musicxml score.musicxml new.ostf` スタンドアローンコアスコアを作成する。 ザ・オブ・ザ・ザ・ [安定した開発の輸出契約](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/musicxml-playback/export.md#en) カバー `ostf-convert export-musicxml melody.ostf melody.musicxml` 1～8 は、SDK 部品を揃えました。 CLI は、新しいファイルを作成する前に、候補を再オープンし、比較します。 利用条件 `ostf-convert export-mxl melody.ostf melody.mxl` 単一の圧縮されたスコアのため。 同じ import コマンドは、文書化されたプロファイル内で MXL を受け付けます。 [事例と限界](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/musicxml-playback/roundtrip.md)

用途 `ostf-validate --auto-core song.ostf` スタンダードポイントを確認する。JSON レポートは、実行されたチェックを特定します。SDKも提供しています。 `ostf-convert` そして、 `ostf-lite`」それぞれの手術には、サポートされた入力、予算、診断が独自です。 [API 参照](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

### Lite変換

```text
ostf-lite expand song.lite.json song.ostf --report expand-report.json
ostf-lite collapse song.ostf recovered.lite.json --report collapse-report.json
```

変換先とレポートには新規ファイル名を指定します。厳密な縮約を実行できない場合は、拒否した項目をレポートで確認できます。利用先が渡す上限は `--max-input-bytes`、`--max-output-bytes`、`--max-events` です。

<a id="develop-from-source"></a>
## 源から発展

レポジトリのルートラン `python tools/bootstrap_baseline.py`その後、 `python -m unittest discover -s sdk/python/tests`」仮想環境でソースを結びつけるために、実行 `python -m pip install -e sdk/python`」構築バックエンドはセットアップツール77.0.3に貼り付けられています。

SDKはMITライセンスの下にあります。見る `LICENSE` そして、 `UNICODE-LICENSE` 含まれる通知について。

[SDK 0.2.0 ノートウィンドウの例とピアノロール](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v1.1.6/docs/guides/en/score.md#note-window)

<a id="scale-additions"></a>
<a id="adding-scales--sdk-1x"></a>
## スケールの追加・SDK 1.x

パッケージのルートを使用して、選択を交差させる調和を読み、タイムされたスケールを加えます
既存のコードやスケールを変更することなく。

```text
read_draft_scale_context(source, max_byte_length, start_tick, end_tick) -> DraftScaleContext
encode_draft_scale_context(context) -> bytes
parse_draft_scale_additions(source, start_tick, end_tick) -> tuple[dict, ...]
stage_draft_scale_additions(source, start_tick, end_tick, expected_revision, current_revision, existing) -> tuple[dict, ...]
write_draft_core_scale_additions(source, expected_identity, max_byte_length, start_tick, end_tick, proposal) -> DraftCoreScaleOutput
write_ostfp_scale_additions(source, expected, limits, start_tick, end_tick, proposal, *, candidate=False) -> ByteSequence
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
parse_draft_note_splits(source, selected_notes) -> tuple[dict, ...]
stage_draft_note_splits(source, selected_notes, expected_revision, current_revision, reserved_ids, new_note_ids) -> tuple[dict, ...]
write_draft_core_note_splits(source, expected, max_byte_length, track_id, clip_id, selected_ids, proposal, new_note_ids) -> DraftCoreNoteSplitOutput
write_ostfp_note_splits(source, expected, limits, track_id, clip_id, selected_ids, proposal, new_note_ids, *, candidate=False) -> ByteSequence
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
parse_draft_velocity_changes(source) -> tuple[DraftVelocityChange, ...]
write_draft_core_note_velocities(source, max_byte_length, *, track_id, clip_id, selected_note_ids, changes) -> DraftCoreVelocityOutput
write_ostfp_note_velocities(source, expected, limits, *, track_id, clip_id, selected_note_ids, changes, candidate=False, external_assets=None, reviewed_score=None) -> ByteSequence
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

`negotiate_draft_tool(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str]) -> ToolAgreement | None`

同じ機能はから利用できます `ostf_sdk` そして、 `ostf_sdk.tools`. インポート、キーワード名、および選択セマティクスの両方がSDK 1.x Python契約で覆われています。 既存の発信者は、ドラフト名を保持します。

```python
from ostf_sdk.tools import negotiate_draft_tool

target = "track-range"
row = dict(operation="listen", target=target, requiredHostFeatures=[])
host = dict(revisions=[1, 2], operations=[row])
tool = dict(revisions=[2, 3], operations=[dict(row, requiredHostFeatures=["start", "stop", "track-output"])])
features = {"start", "stop", "track-output"}
assert negotiate_draft_tool(host, tool, target, features) == {"revision": 2, "operations": ["listen"]}
features.remove("stop")
assert negotiate_draft_tool(host, tool, target, features) is None
```

非エンプティ名でデコードされた宣言を渡します。 最大2つまでの最高の共有正整数を使用する**53 - 1. ボオリアンは修飾しません。 すべての行は、すべての広告されたリビジョンに適用されます。 ホスト行は、サポートされている操作とターゲットのペアを特定します。 正確なターゲットでは、各ツールの行にリストされているすべての機能が必要です。 独立した列は独立して修飾します。 各操作は、最初の対象のツールオーダーで一度表示されます。 共通の修正か、または修飾された操作のリターン無し `None`. 結果は、独立したミュータブルリストで新鮮な辞書です。

単一の利用可能な機能パスの場合 `{"stop"}` あるいは `["stop"]`. bare 文字列またはバイトが返されます `None` サブストリングのマッチを防ぐため。 変形した要件リストは、操作を付与できません。 要件なしの空のリストを使用してください。 交渉する前にワイヤ宣言を検証します。 ホストまたは選択の変更後に再確認します。 ディスカバリー、提案の輸送、承認、実行、Undo は別々の契約を持っています。

<a id="immediate-parameter-changes"></a>
## 即時パラメータの変更

`check_draft_tool_parameter_proposal(catalog, request)`

新規タイプのカタログを使用して、提案されたゲイン変更を確認します。 SDK は、ターゲット、リビジョン、読み取り、書き込み、付与、現在の値、ドメインを確認します。 ホストは確認とネイティブディスパッチを所有しています。 既存のSDKの署名は変更されません。

同期参照アダプタを適用するとUndoのために、正確な観察値を返す必要があります。 `applied`. 欠落、誤型、または異なる値が生成される `reopen-required`. 既に書き込まれている可能性があります。 再試行の前に装置を再開し、点検して下さい。 参照ホストは、成功レシートを発行したり、この場合のリビジョンを事前に発行しません。 Python セッションは、Project Sync と Revokes クライアントのハンドルを閉じます。

[参照チェックを実行する](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="block-automation-validation"></a>
## 自動化検証をブロックする

`check_draft_tool_parameter_proposal(catalog, request, block)`

SDK 1.xは1つのリビジョン1のステップまたは線形ランプの提案を承認されたカタログおよびホストissuedブロックから点検します。 フレームのオフセットは厳密に内で増加しなければなりません `[0, frameCount)`. Ramps は、明示的に有効な数値パラメータを必要とします。 期間は、ブロックの長さまで正の整数です。 ランプは、次のブロックで終了する場合があります。 ホストは、リクエスト全体で優れたイベントを追跡します。

A `checked` 結果は、さらなるレビューを許可します。 参照ホストは、ブール付与を要求し、別々に確認し、ハンドオフコールバック後にアクセス、ブロックIDおよびカタログを再確認します。 期限切れまたは交換されたオファーのリターン `stale-block`. 呼び出されたアクセスのリターン `denied`. オーディオをディスパッチします。 SDK のシグネチャや決定書の発行は変更されません。

[ペアのチェックを実行する](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="saved-device-automation-points"></a>
## デバイスの自動化ポイントを節約

`insert_ostfp_device_automation_point`, `replace_ostfp_device_automation_point`, `remove_ostfp_device_automation_point`

SDK 1.xは1つのプロダクションセッションコンパニオンでサポートされているOSTFPで1つの数値デバイスステップポイントをサポートしています。 ID で車線をアドレスし、非負の安全な整数ソース ティックを使用します。 空のダニだけをインサートします。 既存のポイントのみを交換または削除します。 値の範囲は 0 から 1 までです。 最後のポイントを取り除くことは拒否されます。 最初のポイントを外した後、次の点前のベースラインは未解決です。

作家は候補のバイトを返す。 ZIP ID のストールを拒絶し、変更されていない置換に元のバイトを保存します。 参照ホストは、正確なUndoの後に保存されたリビジョンをチェックします。 boolean のみ `true` 保存または付与許可を確認します。 与えられた文字列または数字を指定したホストは、明示的なブールを渡す必要があります。 SDK のシグネチャは変更されません。

[ペアされた例を実行します。](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="parameter-catalog-reads"></a>
## 変数 カタログは読みました

`parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog`

制御を表示するには、ホスト認証パラメータ1(最大65,536 UTF-8バイト)を1つ読みます。 パラメータ ID を使用して選択します。 名前および選択のラベルは繰り返すかもしれません。 読み込みアクセスのみで現在の値を表示します。 書き込み、自動化、モジュレーションは独立した助成金です。

SDK は構造とドメインを検証します。 値を表示する前に、返されたインスタンスと製品が検出とプロジェクトに対して確認し、現在のリクエストに対するリビジョンを行います。 否定された管の応答(`null`) は有効な空のパラメーターリストと異なる。 不一致の返信は破棄されなければなりません。 編集を行う前に再読み込みします。 SDK 1.xは、既存のシグネチャと診断を保持します。 移行は必要ありません。

[ペアされた例を実行します。](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

<a id="project-sync-notifications"></a>
## プロジェクト同期通知

SDK 1.xは、シリアル化されたインプロセスポーリングを保証します。 それぞれのオープンプロジェクトを一意の ID に与えます。 ポイル `notice` 最後から **募集職種** 送信者でもリビジョン。 逃した投票を繰り返します。 オンリーワン `notify`, 古いスナップショットを隠して使用 `read` そして、 `accept` リフレッシュする。 新しい通知は、最小限の許容リビジョンを上げます。 クライアントをクローズ解除します。

コミット後の完全承認されたビューを公開します。 キャプチャの発生時にコミットまたは閉鎖を補う `SDK.STALE_ARTIFACT`. スコープの変更セットが上昇する `SDK.INVALID_ARGUMENT`. ネザーの失敗は拒否されたビューを公開します. 署名の移行は必要ありません。. 持続性および外的な DAWs この保証の外にあります。

[ペアされた例を実行します。](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="midi-session-preview"></a>
## MIDIセッションプレビュー

開発の Python の車輪を使用して、選択されたメロディのトラックの提案をオーディションし、採用の前に新しいテイクを見直して下さい. オプションモジュールを直接インポート. 出版論文 1.1.27 車輪はそれを準備します. 既存のリビジョン 1 ツール IDs 輸送は変更されません。

```python
from ostf_sdk.midi_session import EDIT, LISTEN, Selection, Session, Snapshot

def audition(host, tool):
    session = Session(host, tool)
    scope = host.selection()  # Selection("melody", 0, 960)
    if LISTEN in session.available(scope):
        session.apply(session.prepare(LISTEN, scope))
    return session  # Call session.stop() when the listener finishes.

def adopt(host, tool, approve):
    session = Session(host, tool)
    group = host.selection()  # Selection("melody", 0, 960, "melody-takes")
    plan = session.prepare(EDIT, group)
    if approve(session.validate(plan)):
        return session.apply(plan)  # Retain this Snapshot for session.undo(receipt).
```

| Python 呼び出し | 結果と責任 |
|---|---|
| `Snapshot(project, revision, score)` | ImmutableプロジェクトID、非負の安全な整数リビジョンと元のコア6.0.0.0バイト、ほとんどの262,144バイトで。 |
| `Selection(track, start, end, group=None)` | ハーフオープン ソース ティック レンジ. 監査のためにグループを省略します。 編集は、テイクグループが保有する1つの全体にスパンする必要があります。 |
| `Session(host, tool).discover()` | ディスクリプター `tool.describe() -> bytes`. ディスカバリーだけでは実行を承認できません。 |
| `available(scope)` | 業務のタプル 必須条件 `tool.propose(wire) -> bytes`, `host.snapshot()`, `host.selection()`, 明示的 `host.supports(feature, scope) is True` 呼び出し可能なルーティング方法。 |
| `prepare(op, scope)` | プロジェクト、リビジョン、スコアダイジェスト、セレクション、ツールの応答に拘束されるImmutableプラン。 この不透明でローカルに保管してください。 |
| `validate(plan)` | Selection-relative ノート辞書 のための LISTEN または候補のコアバイト EDIT. コミットなし。 |
| `apply(plan)` | 確認後の無効化. LISTEN コールコール `host.start(base, scope) -> token`その後、 `host.output(token, track, notes)` None を返します。 EDITコール `host.commit(base, scope, score) -> Snapshot`. |
| `stop()`, `disconnect()` | 呼び出し `host.stop(token)` アクティブオーディションで1回。 ツールを解除します。 失敗した停止は、再試行のために利用可能なハンドルを残します。 |
| `undo(receipt)` | 現在の領収書およびUndoの助成金を要求して下さい、それから呼ばれて下さい `host.undo(receipt) -> Snapshot`. |

シリアル化されたホスト制御スレッドで実行します。 ホストは、選択と正確なベースを比較し、新しいスコアを保存し、Undoの元のバイトを記録する必要があります。 独自のトランザクション内でのストールのUndoを拒否する必要があります。 SDK は、永続性、オーディオデバイス、トランスポートを所有していません。 ツールの応答は65,536バイトと1〜128整数ノートに限られます。 動的選択、クリップ選択、拡張機能、または編集用の生成データはありません。 ハンドル `ValueError` 階段または無効な計画のため `SdkError` SDKの診断のため。 ホストとツールのエラーが伝搬します。

[独立した利用側を実行](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tool-session/README.md#installed-midi-session)

<a id="score-workspace--python-cli-preview"></a>
## スコアワークスペース・Python CLIプレビュー

開発車輪は取付けます `ostf-score-edit`. 公開された 1.1.27 ホイールは、このコマンドを優先します。 開発ビルドを別の環境に保ちます。 このCLIは変更する場合があります。

| Command | Effect |
|---|---|
| `ostf-score-edit init DB INPUT` | コア6.0.0のスコアまたはスコアのみのOSTFPを新しいローカルSQLiteワークスペースにコピーします。 最初に返す `base`. |
| `ostf-score-edit status DB` | 現在のベース、リビジョン、SHA-256、Undoの空き状況をお読みください。 |
| `ostf-score-edit preview DB OP PROPOSAL --base BASE SELECTION` | 選択したスコープを確認し、提案された値、候補の消化および承認トークンをコミットせずに表示します。 |
| `ostf-score-edit apply DB OP PROPOSAL --base BASE SELECTION --approve TOKEN` | 書き込みトランザクション内のプレビューを出力します。 新しいバイトとUndoのスナップショットを一緒にコミットします。 |
| `ostf-score-edit undo DB --base BASE` | 前のバイトを復元し、Undo のスナップショットを消費し、リビジョンを進めます。 |
| `ostf-score-edit export DB OUTPUT --base BASE` | 新規ファイルを作成する 既存のパスは拒否されます。 |

`OP` は、 `edit-note-velocity` あるいは `split-notes` とのこと `--track ID --clip ID --note ID` (リピート) `--note` 複数のメモの場合。 割れ目のために、供給1 `--new-id ID` 提案順序の余分ノートごとの。 のために `edit-scale`、使用して下さい `--ticks START END` 専用エンドで。 対応するリビジョン1 UTF-8 JSON提案配列をファイルとして、最大65,536バイトまで渡します。 入力とパッケージの上限は4つのMiBです。 直接サポートされたメモとスコアのみのプロジェクトのみがスコープ内にあります。

トークンを供給する前にプレビューを確認します。 トークンは、ワークスペース、リビジョン、入力、選択、提案バイト、出力をバインドします。 ユーザを認証しません。 no-op のリターン `unchanged` Undoを交換することなく。 階段基盤か別の承認された編集のリターン `SDK.STALE_ARTIFACT`. 拒絶反応を読み込む `status` 新鮮な提案を見直してみる。 コマンドは JSON を出力し、 0 を成功または 1 を reject で終了します。 引数のエラーは2を終了します。

データベースは作業コピーです。 インポートしたファイルへの後で編集は独立しています。 CLI は、そのファイルに戻り、DAW を制御することは決してありません。 各々の成功した編集は、単一のUndoスナップショットを置き換えます。 既存の参照ホストを外部ツールの検出と輸送に保ちます。

[事例・検証](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#compare-score-edits)

<a id="dawproject-note-exchange--develop-preview"></a>
## DAWproject ノート交換・プレビュー開発

Run `ostf-convert export-dawproject score.ostf --preview` あるいは `ostf-convert import-dawproject notes.dawproject --preview`. 損失を確認し、返された承認を新しいファイルとして使用してください。 [両方の方向および限界](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/dawproject-cli.md#en).

<a id="vocal-files--develop-preview"></a>
## ボーカルファイル・開発プレビュー

とりあえず [任意ロックされた環境](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/vocal-cli.md#guide)走る `ostf-convert convert-vocal source.svp target.ustx --preview` 信頼できるファイル。 保存前にレポートを見直します。 コア、SVP、VSQX、VPR、USTX、VSq、UST は同じコマンドを使用します。

<a id="piano-roll-tools-preview"></a>
### ピアノロールツールプレビュー

用途 `ostf-score-edit tool-describe` 4つのオプションの操作を発見し、 `tool-request` 選択したスコアビューをツールに送信します。 同じ記述子および選択を使って、使用して下さい `preview` そして、 `apply` メモの配置、メモゲートの変更、または MIDI 値を保存します。 このプレビューのツール操作はスタンドアローンコア6.0.0.0を受け入れます。 詳細はこちら [ワイヤー形状、コマンド引数、再生](../../examples/sdk/tools-editing/README.md#piano-roll-tools).

<a id="managed-project-sync-preview"></a>
## マネージド プロジェクト 同期プレビュー

開発車輪だけ。 輸入から `ostf_sdk.project_sync`. エクイスト
`ostf_sdk.tools.ProjectSyncHost` そして、 `ProjectSyncClient` 発信者はマイグレーションを必要としません。

```python
from ostf_sdk.project_sync import ProjectSession, ProjectView

def update(original, edited, note_id):
    def views(data):
        # This harmony-only edit retains the same note.
        return {"score": ProjectView(data, frozenset({note_id}))}

    host = ProjectSession("open-42", original, views)
    try:
        editor = host.subscribe("score")
        watcher = host.subscribe("score", (note_id,))
        reviewed = editor.snapshot
        host.commit(editor, reviewed, edited)
        assert watcher.selection == (note_id,)
        host.undo(editor, editor.snapshot)
        assert watcher.snapshot.view == original
    finally:
        host.close()
```

- `ProjectSession(instance_id: str, project: ByteSequence, project_views: Callable[[ByteSequence], Mapping[str, ProjectView]])` シリアル化された制御スレッドに1つのオープンプロジェクトを所有しています。 開口部ごとに一意のIDを使用します。 純粋なコールバックは、すべての認可されたスコープをそのまま返します。 `ProjectView(data: ByteSequence, visible_ids: frozenset[str] = frozenset())` 各変更について スコープ名は固定されます。 出版物の前にその例外は伝搬します。
- `subscribe(scope: str, selection: tuple[str, ...] = ()) -> Subscription` 目に見える明確な保持 IDs 注文. おすすめ記事 `Subscription.snapshot: ProjectSyncSnapshot | None` そして、 `selection: tuple[str, ...]` 変更後再び. ドロップ IDs 選択されていない滞在。 `replace_grant(sub, scope) -> Subscription` 成功の元を退職。 交換が無効な場合は、元の滞在が有効になります。 利用条件 `revoke(sub) -> None` すぐにアクセスを撤退する。 `close() -> None` すべての読者を退職します。 以前にコピーしたデータを退職時に破棄します。
- `commit(sub, base, project: ByteSequence) -> int`, `undo(sub, base) -> int` そして、 `redo(sub, base) -> int` このサブスクリプションの呼び出し元によってレビューされた正確なスナップショットが必要です。 変更は1で始まるリビジョンを増加させます。 平等バイトは歴史とリビジョンを維持します。 1つのUndoとRedoがご利用いただけます。 新しく編集すると、redo ブランチが置換されます。 `notice(sub, after_revision: int) -> dict[str, str | int] | None` 配送を認めずに更新を石炭化します。
- `SDK.STALE_ARTIFACT` 新鮮なレビューやサブスクリプションが必要です。 `SDK.INVALID_ARGUMENT` 誤ったビュー、未知のスコープ、無効な選択、および利用不能な履歴をカバーします。 保存する `host.project: ByteSequence`、信頼できるホストの承認、検証および確認を書いて下さい。 認定されたビューをツールにのみ送信してください。 このインメモリーヘルパーは、輸送または強制プロセスの分離を保存、実行しません。

[導入先から利用するプログラム](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#managed-project-sync)

<a id="stored-project-sync-preview"></a>
## ストアド プロジェクト 同期プレビュー

用途 `ostf_sdk.project_sync.StoredProjectSession` 2つのホストウィンドウが編集できるとき
同じ保存されたプロジェクト。 既存の記憶 `ProjectSession` ユーザはマイグレーションを必要としません。
シリアライズされたホストスレッドで、コールア所有のものを開きます。 `SqliteEfficientCheckpointStorage`
プロジェクトごとに1つの名前空間を予約します。 一度に新しい名前空間を初期化
`storage.replace(namespace, None, original, "create-id")` 状態をチェックする
`saved`. 別のプロジェクトの名前空間を再利用しないでください。

```python
from ostf_sdk.project_sync import StoredProjectSession

def prepare_edit(storage, views, edited):
    session = StoredProjectSession("window-42", storage, "song", views)
    editor = session.subscribe("score")
    session.commit(editor, editor.snapshot, edited)
    # Keep the session open in the host until the conflict is resolved.
    return session, editor

# session, editor = prepare_edit(storage, views, edited)
# revision = session.save(editor, editor.snapshot, "save-42")
```

- `StoredProjectSession(instance_id, storage, namespace: str, project_views)` 既存のバイトを読み込みます。 同じ投影契約を同じように使う [ProjectSession](#managed-project-sync-preview). アーチファクトを検証し、ホスト内の書き込みを承認します。 サブスクリプションは、許可書ではなく、鮮度チェックです。
- `save(sub, base: ProjectSyncSnapshot, operation_id: str) -> str` 新規を返す `storage_revision`. 審査されたスナップショットは現在のものでなければなりません。 葉を保存 ツール通知とプロジェクト履歴が変更されていない。 `saved_revision: int` 採用されたトラック **セッション** 修正。 書き込み前に名前空間、保存前のストレージのリビジョン、正確なバイトのアイデンティティとユニークな操作 ID を保持します。
- 紛失した応答では、変更されていない保留保存を同一のIDで再試行するか、または呼び出します `storage.read_save_receipt(namespace, prior_revision, identity, operation_id)` 再オープン後。 領収書は、コミットされた書き込みを証明します。 ヘッドを別々にチェックします。 欠落したレシートは、無条件のオーバーライトを承認しません。 新規の操作 ID を使用して、新しい保存を行います。 SQLite 例外は propagate です。
- `reload(sub, base, reviewed: EfficientCheckpointRecord, *, discard_unsaved=False) -> int` 記録をから取って下さい `storage.read(namespace)`. 必要に応じてローカルバイトを予約/エクスポートする。 フラグを True にセットします。 明示的な確認の後にのみ、レビューされたバージョンの両方で確認します。 採用は、現在のビューをリフレッシュし、Undo/Redoをクリアします。 同じチェックポイントのクリーンリロードは、no-opです。 他の作家は、最終読み直後に進める場合があります。 次回の保存は、採用されたリビジョンをチェックします。
- `SDK.STALE_ARTIFACT` チェックポイントの欠落、ハンドル、競合、または未確認の廃棄については、新鮮なレビューが必要です。 `SDK.IDEMPOTENCY_CONFLICT` 再使用されることを示します ID 別の基盤か内容を使って. 空室状況 IDs 収穫量 `SDK.INVALID_ARGUMENT`. ストレージバイトは、歩留まりを制限します `SDK.RESOURCE_LIMIT`. セッションとストレージを別々に閉じます。

[実行可能な衝突と回復テスト](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/examples/sdk/tools-editing/README.md#stored-project-sync)

<a id="conversion-worker-v1--branch-preview"></a>
## 変換ワーカーv1・ブランチプレビュー

Run `python -m ostf_sdk.conversion_worker` バイナリパイプでDAWprojectノートを交換したり、選択したボーカルトラックをエクスポートしたりできます。 インストールされたパッケージには、 `conversion_example.cpp` そして、 `python -m ostf_sdk.conversion_demo CLIENT`. [プロトコル、前提条件、再生](../../examples/sdk/conversion-host/README.md#wire). このインターフェイスは、公開された1.1.28パッケージから非公開です。
