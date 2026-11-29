# 共同制作とAIを組み込む

[![English](../../images/nav/lang-en.svg)](../en/sessions.md) [![日本語](../../images/nav/lang-ja.svg)](sessions.md) [![Español](../../images/nav/lang-es.svg)](../es/sessions.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/sessions.md)

同じ曲を遠隔で演奏すること、別々の編集を確定すること、AIの結果を採用することには、それぞれ異なる状態と権限が要ります。以下はホストやサービスを設計するための例です。

[![楽譜・歌声](../../images/nav/score-ja.svg)](score.md) [![音声編集](../../images/nav/audio-ja.svg)](audio.md)

## 目的を選ぶ

- [離れた演奏者が同じ位置から再開する](#session)
- [編曲案を持ち寄り、共同制作する](#coedit)
- [クラウドDAWで必要な素材だけ開く](#cloud)
- [コード進行に合わせて自動アドリブを提案する](#adlib)
- [AIにサビのベースだけを頼む](#arrange)
- [曲のイメージから全曲案を作る](#compose)

SDK 0.1.0のnpmアーカイブまたはwheelを導入し、このリポジトリの作業コピーのルートで例を実行します。JavaScriptはNode.jsのESモジュールで実行します。 [SDKの導入](score.md#setup)

リンク先の草案例は、その例に明記された版で実行します。

<a name="session"></a>

## 離れた演奏者が同じ位置から再開する

回線が一度切れても、どの曲の、どの再生位置に合流すればよいかを伝えられます。

![AとBは権限を持つHの状態を共有し、同じ順序のイベントを再生する。](../../images/workflows/session.svg)

*AとBは権限を持つHの状態を共有し、同じ順序のイベントを再生する。*

**実装**　ホストはプロジェクトごとにセッションを分け、Scoreのハッシュ、参加者、権限者、クロックの基準点を保存します。6.0のDistributed Session 0.8は `open_project` で付随文書を読み原本を取り出せます。固定0.7の履歴検査には `verifyBaselineSessionStateHistory` を使えます。通信・時計同期・遅延補償はホストが実装します。再接続時は前回の確定点と順序を照合してから再生を再開します。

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

<a name="coedit"></a>

## 編曲案を持ち寄り、共同制作する

ベース担当と作曲者が同じ区間を編集しても、相手の確定済みのテイクを上書きせずに試聴・選択できます。

![同じS0を出発点とした2案のうち、一方を確定すると現行版はS1になる。](../../images/workflows/coedit.svg)

*同じS0を出発点とした2案のうち、一方を確定すると現行版はS1になる。*

**実装**　固定5.4の閉じた2スナップショットなら `makeEfficientProposal` で対象範囲付きの提案を作れます。ホストは不足素材を取得し、権限と現在のインベントリを再照合して、プロジェクト更新・Undo用の旧状態・受領記録を一緒に保存します。S0宛ての2件目は競合を表示し、再試行時は同一取引の受領記録を返します。

[efficient-inventory-request.md](../../../examples/sdk/efficient-inventory-request.md) · [SDK Contract](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

<a name="cloud"></a>

## クラウドDAWで必要な素材だけ開く

ブラウザーでは曲構成を先に開き、試聴したいテイクの素材だけを後から取得できます。

![8 KiBの素材のうち後半4096バイトを取得し、結合後に全体を照合する。](../../images/workflows/cloud.svg)

*8 KiBの素材のうち後半4096バイトを取得し、結合後に全体を照合する。*

**実装**　サービスは利用者の権限とプロジェクトを確認して固定インベントリを返します。`resolveEfficientFragment` で対応範囲の文書断片を選び、許可した不変blobに `makeEfficientBlobChunk` を使います。キャッシュに全断片がそろったらバイト長とSHA-256を照合します。ブラウザーUI、ログイン、ストレージ、ネットワーク配送はアプリ側に置き、Node.js SDKはサーバー側で使用できます。

[efficient-blob-cases.json](../../../sdk/fixtures/efficient-blob-cases.json) · [efficient-inventory-request.md](../../../examples/sdk/efficient-inventory-request.md)

<a name="adlib"></a>

## コード進行に合わせて自動アドリブを提案する

ライブ中は次の小節だけを読み、外部のルールエンジンやモデルが候補フレーズを演奏できます。

![第4小節のGに対して、ベースや歌詞を変えずに短いフィルを用意する。](../../images/workflows/adlib.svg)

*第4小節のGに対して、ベースや歌詞を変えずに短いフィルを用意する。*

**実装**　ホストはコード・キー・拍位置・音域・対象トラックをエンジンに渡します。返った音高と開始Tick・長さが対象窓に収まるかを検査し、一時バッファで試聴します。期限を過ぎたら元のフレーズを演奏します。録音を選んだ場合だけ、固定した元状態に対するノート候補を提案し確定します。

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json) · [draft-note-candidate-adoption.md](../../../examples/sdk/draft-note-candidate-adoption.md)

<a name="arrange"></a>

## AIにサビのベースだけを頼む

「サビの後半を弾む感じに」という指示を、曲の他のパートを保護した状態で渡せます。

![選択窓の中でベースが1音から2音へ変わる。窓の外のノートは同一。](../../images/workflows/arrange.svg)

*選択窓の中でベースが1音から2音へ変わる。窓の外のノートは同一。*

**実装**　対象トラックID、Tick範囲、保護するパート、元スナップショットを要求に結び付けます。外部モデルの候補を読み戻し、範囲外の差分と古い元状態を拒否し、試聴後に採用します。リンク先のSDK例は元状態への結合と1音の候補作成を再現します。モデルの呼び出しは利用アプリが担当します。

[generation_from_history.mjs](../../../examples/sdk/generation_from_history.mjs) · [draft-note-candidate-adoption.md](../../../examples/sdk/draft-note-candidate-adoption.md)

<a name="compose"></a>

## 曲のイメージから全曲案を作る

利用者は「夜明けの静かなピアノ曲」と伝えるだけで始められます。その体験を提供するアプリには、全曲生成に対応したエンジンが必要です。

![6/8・72 BPM・ピアノというイメージを、セクションと旋律のある候補曲へ渡す。](../../images/workflows/compose.svg)

*6/8・72 BPM・ピアノというイメージを、セクションと旋律のある候補曲へ渡す。*

**実装**　ホストは空のScoreを `packageScore`／`package_score` で包み、指示と全曲を対象にする依頼を準備します。対応するエンジンが構成・和声・メロディーを持つScore、または音声素材を返します。音声のみの場合は音声成果物として表示します。元コンテキストと出力を照合し、利用者が採用した候補を新規プロジェクトとして保存します。

[empty-score.ostf](../../../examples/sdk/empty-score.ostf) · [full_companions.py](../../../examples/sdk/full_companions.py)

## 関連資料

[![API 索引](../../images/nav/api-ja.svg)](../../../sdk/API_REFERENCE.md) [![ダウンロード](../../images/nav/download-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
