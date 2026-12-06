# 共同制作とAIを組み込む

[![English](../../images/nav/lang-en.svg)](../en/sessions.md) [![日本語](../../images/nav/lang-ja.svg)](sessions.md) [![Español](../../images/nav/lang-es.svg)](../es/sessions.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/sessions.md)

[![SDKを入れる](../../images/nav/install-ja.svg)](start.md) [![AIで開発](../../images/nav/build-ja.svg)](build.md)

同じ曲を遠隔で演奏すること、別々の編集を確定すること、AIの結果を採用することには、それぞれ異なる状態と権限が要ります。以下はホストやサービスを設計するための例です。

曲の原案があるときは、演奏者の位置をそろえ、同じサビを編集した人にどのテイクを採用するか返します。原案がまだないときは、作曲エンジンへ曲のイメージを渡して候補を受け取れます。下から担当する仕事を一つ選んでください。

[![ノート・歌声](../../images/nav/score-ja.svg)](score.md) [![音声編集](../../images/nav/audio-ja.svg)](audio.md) [![音で試す](../../images/nav/lab-ja.svg)](workshop.md#exchange)

## 目的を選ぶ

- [離れた演奏者が同じ位置から再開する](#session)
- [編曲案を持ち寄り、共同制作する](#coedit)
- [クラウドDAWで必要な素材だけ開く](#cloud)
- [コード進行に合わせて自動アドリブを提案する](#adlib)
- [AIにサビのベースだけを頼む](#arrange)
- [曲のイメージから全曲案を作る](#compose)

SDK 0.6.0のnpmアーカイブまたはwheelを導入し、このリポジトリの作業コピーのルートで例を実行します。JavaScriptはNode.jsのESモジュールで実行します。 [SDKの導入](score.md#setup)

リンク先の草案例は、その例に明記された版で実行します。

<a name="session"></a>

## 離れた演奏者が同じ位置から再開する

回線が一度切れても、どの曲の、どの再生位置に合流すればよいかを伝えられます。

![AとBは権限を持つHの状態を共有し、同じ順序のイベントを再生する。](../../images/workflows/ja/session.svg)

*AとBは権限を持つHの状態を共有し、同じ順序のイベントを再生する。*

**実装**　ホストはプロジェクトごとにセッションを分け、Scoreのハッシュ、参加者、権限者、クロックの基準点を保存します。6.0のDistributed Session 0.8は `open_project` で付随文書を読み原本を取り出せます。固定0.7の履歴検査には `verifyBaselineSessionStateHistory` を使えます。通信・時計同期・遅延補償はホストが実装します。再接続時は前回の確定点と順序を照合してから再生を再開します。

![ホストが現在のScoreと権限者を通知 + 再接続側が最後の確定イベントを提示 → 同じ曲・同じ版で後続イベントを再生 → ホストの時計に合わせて次の拍で合流](../../images/implementation/ja/session.svg)

[イベントの再送をローカルで試す](workshop.md#exchange)

### 試す · Python

次のコマンドで、未使用のファイル名に独立したテストプロジェクトを作ります。この例で宣言したメンバーパスを読み、参加者の権限を確認できます。

```sh
python examples/sdk/full_companions.py session-demo.ostfp
ostf-validate --auto session-demo.ostfp
```

```python
import json
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

limits = OstfpLimits(max_archive_bytes=2_000_000, max_members=100,
                     max_expanded_bytes=4_000_000)
project = open_project(Path("session-demo.ostfp").read_bytes(), limits)
state = json.loads(project.read_member("distributedSession.json").copy_bytes())
print(state["sessionId"], state["sessionStatus"], state["authorityParticipantId"])
```

`ensemble prepared lead`

[full_companions.py](../../../examples/sdk/full_companions.py) · [baseline-session-checkpoint.json](../../../sdk/fixtures/baseline-session-checkpoint.json)

<a name="session-save-recovery"></a>

### 保存の応答が途切れたときに復旧する

固定Distributed Session 0.7の例では、SQLiteに確定した履歴を保存します。再接続後は保存済みの履歴を読み、同じイベントIDとJSON内容で再試行します。空白だけが違うJSONは同じイベントとして扱います。同じIDでトラックの割り当てを変えると `SDK.IDEMPOTENCY_CONFLICT` が返り、保存済みのバイト列と改訂が維持されます。2つの書き込みが同じ改訂に異なる候補を送ったときは一方が確定します。もう一方は保存済みの状態を読み直してから編集を続けます。

[配布SDKを使う保存と復旧の試験例](../../../tools/check_installed_session_checkpoint.mjs)

<a name="coedit"></a>

## 編曲案を持ち寄り、共同制作する

ベース担当と作曲者が同じ区間を編集しても、相手の確定済みのテイクを上書きせずに試聴・選択できます。

![同じS0を出発点とした2案のうち、一方を確定すると現行版はS1になる。](../../images/workflows/ja/coedit.svg)

*同じS0を出発点とした2案のうち、一方を確定すると現行版はS1になる。*

**実装**　固定5.4の閉じた2スナップショットなら `makeEfficientProposal` で対象範囲付きの提案を作れます。ホストは不足素材を取得し、権限と現在のインベントリを再照合して、プロジェクト更新・Undo用の旧状態・受領記録を一緒に保存します。S0宛ての2件目は競合を表示し、再試行時は同一取引の受領記録を返します。

![2人がS0から編集案を作る → ホストが対象範囲と現行版を照合 → 一致なら確定・Undo・受領記録を保存 / 版が進んでいれば再比較して選び直す](../../images/implementation/ja/coedit.svg)

[元のテイクと共同制作用の別テイクを聴く](workshop.md#song)

[efficient-inventory-request.md](../../read/ja/examples/sdk/efficient-inventory-request.md) · [SDK Contract](../../read/ja/sdk/API_REFERENCE.md#sdk-contract-coverage)

<a name="cloud"></a>

## クラウドDAWで必要な素材だけ開く

ブラウザーでは曲構成を先に開き、試聴したいテイクの素材だけを後から取得できます。

![8 KiBの素材のうち後半4096バイトを取得し、結合後に全体を照合する。](../../images/workflows/ja/cloud.svg)

*8 KiBの素材のうち後半4096バイトを取得し、結合後に全体を照合する。*

**実装**　サービスは利用者の権限とプロジェクトを確認して固定インベントリを返します。`resolveEfficientFragment` で対応範囲の文書断片を選び、許可した不変blobに `makeEfficientBlobChunk` を使います。キャッシュに全断片がそろったらバイト長とSHA-256を照合します。ブラウザーUI、ログイン、ストレージ、ネットワーク配送はアプリ側に置き、Node.js SDKはサーバー側で使用できます。

![ブラウザーでテイクを選ぶ → サーバーで権限と素材IDを確認 → 不足するバイト範囲だけ取得 → 全長とSHA-256を照合して試聴](../../images/implementation/ja/cloud.svg)

[選んだプロジェクトを2分割で取得する](workshop.md#exchange)

[efficient-blob-cases.json](../../../sdk/fixtures/efficient-blob-cases.json) · [efficient-inventory-request.md](../../read/ja/examples/sdk/efficient-inventory-request.md)

<a name="adlib"></a>

## コード進行に合わせて自動アドリブを提案する

ライブ中は次の小節だけを読み、外部のルールエンジンやモデルが候補フレーズを演奏できます。

![第4小節のGに対して、ベースや歌詞を変えずに短いフィルを用意する。](../../images/workflows/ja/adlib.svg)

*第4小節のGに対して、ベースや歌詞を変えずに短いフィルを用意する。*

**実装**　ホストはコード・キー・拍位置・音域・対象トラックをエンジンに渡します。返った音高と開始Tick・長さが対象窓に収まるかを検査し、一時バッファで試聴します。期限を過ぎたら元のフレーズを演奏します。録音を選んだ場合だけ、固定した元状態に対するノート候補を提案し確定します。

![SDKで第4小節のGと残り拍数を読む → 生成器が指定範囲に5音を提案 → 間に合えば一時バッファで演奏 / 締切を過ぎれば元の伴奏を演奏](../../images/implementation/ja/adlib.svg)

[ベースのフィルを前後の小節と一緒に聴く](workshop.md#song)

### 4小節目でフィルを試す

下の小さな生成器は、LiteをSDKで読み、第4小節がG・4拍のときだけ、コードトーンのソ・シ・レ・シ・ソを返します。出力は試聴用の「曲頭からのTick、長さ、MIDI音高」です。元のノートはそのまま使えます。

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

source = Path("examples/sdk/four-bars.ostfl").read_bytes()
score = expand_lite_bytes(source, 65536, 128).core
beat = score["ppq"]
bar_start = 12 * beat  # fourth bar of the example in 4/4
chord = next((c for c in score["harmony"]["chords"] if c["start"] == bar_start), None)
preview = []
if chord and chord["label"] == "G" and chord["duration"] == 4 * beat:
    offset = bar_start
    for pitch, duration in [(67, beat), (71, beat), (74, beat // 2),
                            (71, beat // 2), (67, beat)]:
        preview.append((offset, duration, pitch))
        offset += duration
print(preview)
```

```text
[(11520, 960, 67), (12480, 960, 71), (13440, 480, 74), (13920, 480, 71), (14400, 960, 67)]
```

最後の音は15360 Tickで終わり、次の小節へはみ出しません。サンプルのコピーで最後のコードをGからFへ変えると、このG専用の例は空の候補を返します。

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl) · [draft-note-candidate-adoption.md](../../read/ja/examples/sdk/draft-note-candidate-adoption.md)

<a name="arrange"></a>

## AIにサビのベースだけを頼む

「サビの後半を弾む感じに」という指示を、曲の他のパートを保護した状態で渡せます。

![選択窓の中でベースが1音から2音へ変わる。窓の外のノートは同一。](../../images/workflows/ja/arrange.svg)

*選択窓の中でベースが1音から2音へ変わる。窓の外のノートは同一。*

**実装**　対象トラックID、Tick範囲、保護するパート、元スナップショットを要求に結び付けます。外部モデルの候補を読み戻し、範囲外の差分と古い元状態を拒否し、試聴後に採用します。リンク先のSDK例は元状態への結合と1音の候補作成を再現します。モデルの呼び出しは利用アプリが担当します。

![固定したサビのベースと指示 + 保護する歌・他トラック・範囲外のノート → 外部AIの候補と元のScoreを比較 → 範囲内の変更だけ試聴し、選んだ案を確定](../../images/implementation/ja/arrange.svg)

[第4小節だけ変えたベースを聴き比べる](workshop.md#song)

[generation_from_history.mjs](../../../examples/sdk/generation_from_history.mjs) · [draft-note-candidate-adoption.md](../../read/ja/examples/sdk/draft-note-candidate-adoption.md)

<a name="compose"></a>

## 曲のイメージから全曲案を作る

利用者は「夜明けの静かなピアノ曲」と伝えるだけで始められます。その体験を提供するアプリには、全曲生成に対応したエンジンが必要です。

![6/8・72 BPM・ピアノというイメージを、セクションと旋律のある候補曲へ渡す。](../../images/workflows/ja/compose.svg)

*6/8・72 BPM・ピアノというイメージを、セクションと旋律のある候補曲へ渡す。*

**実装**　ホストは空のScoreを `packageScore`／`package_score` で包み、指示と全曲を対象にする依頼を準備します。対応するエンジンが構成・和声・メロディーを持つScore、または音声素材を返します。音声のみの場合は音声成果物として表示します。元コンテキストと出力を照合し、利用者が採用した候補を新規プロジェクトとして保存します。

![利用者の一言と空のScore → ホストが依頼し外部作曲エンジンが生成 → Scoreなら構成・和声・旋律を編集 / 音声なら素材として試聴・採用](../../images/implementation/ja/compose.svg)

[「夜明け」の依頼に対応する全曲案を開く](workshop.md#song)

[empty-score.ostf](../../../examples/sdk/empty-score.ostf) · [full_companions.py](../../../examples/sdk/full_companions.py)

## 関連資料

[![API 索引](../../images/nav/api-ja.svg)](../../read/ja/sdk/API_REFERENCE.md) [![ダウンロード](../../images/nav/download-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/ja/spec/6.0/SPECIFICATION.md) · [このブランチのSDK対応範囲](../../../sdk/SCOPE.json)
