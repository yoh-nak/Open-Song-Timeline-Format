# 聴いて組み込むOSTF制作実習

[![English](../../images/nav/lang-en.svg)](../en/workshop.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/workshop.md) [![Español](../../images/nav/lang-es.svg)](../es/workshop.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/workshop.md)

[![SDKを入れる](../../images/nav/install-ja.svg)](start.md) [![AIで開発](../../images/nav/build-ja.svg)](build.md)

「夜明けの静かなピアノ曲を」と頼まれたら、コード進行を渡す人、伴奏を変える人、試聴版を配る人で同じ曲を扱えます。このページでは、デモのCoreファイルを開き、実際の音を聴き、担当したい工程だけを手元で再現できます。

[曲と部分編曲](#song) · [遠隔で曲を開き直す](#exchange) · [和音・修復・伸縮](#sound) · [歌声の受け渡し](#voice)

WAVは保存して普段のプレーヤーで聴けます。試聴とCoreファイルの閲覧にはSDKの導入は不要です。

<a name="song"></a>

## 6小節の曲を持ち寄り、第4小節だけを弾き替える

元の曲はA・B・A′の3部、6/8拍子、四分音符＝72。「夜明け」の一言から外部の作曲エンジンが曲の構成とノートを返す場面を、人が書いた固定の曲例「Daybreak」でたどります。モデルを呼び出さず、同じ曲を何度でも比較できます。

![6小節のコードとピアノロール。AとBのベースは4小節目のGだけ異なる。](../../images/workshop/ja/daybreak.svg)

2つのWAVを7.5秒から聴いてください。AはGを伸ばし、Bではベースがソ・シ・レ・シと動きます。10秒から再び同じ演奏です。図の横軸は秒、横棒の長さは音価です。最上段にあるA・B・A′は曲のセクション名です。

[元の演奏 A（WAV）](../../../examples/sdk/workshop/song/base.wav) · [部分編曲 B（WAV）](../../../examples/sdk/workshop/song/variation.wav) · [OSTF Lite（.ostfl.json）](../../../examples/sdk/workshop/daybreak.ostfl.json) · [元のScore（OSTF）](../../../examples/sdk/workshop/song/base.ostf) · [編曲後のプロジェクト（OSTFP）](../../../examples/sdk/workshop/song/variation.ostfp)

1. **コード表だけ表示する**　Liteの `sections[].name` と `chords` を順番に並べると、Am・F｜C・G｜F・Amになります。鍵盤やギターのボイシングは受け手が選べます。正確な旋律を渡す場合は `notes` も読みます。
2. **1パートだけ編曲する**　`arrange.py` はSDKでLiteを展開・移行し、ホスト側でベースを加えます。別テイクで変更するのは `bass-bar-4` のクリップ内ノート、曲のTickで `[8640, 11520)` だけです。AIとの接続では同じ範囲で候補を比較し、演奏担当者が採用を決めます。試聴時だけ鳴らす手順は[自動アドリブ](sessions.md#adlib)にあります。
3. **別のアプリへ渡す**　`package_score` で選んだCoreファイルを梱包し、`open_project` で開き直すと、確定した音符がScoreに残ります。全曲の依頼、部分編曲、同時編集の競合処理にはそれぞれ[全曲案](sessions.md#compose)・[部分アレンジ](sessions.md#arrange)・[共同制作](sessions.md#coedit)の図があります。

Python SDK 0.6.0を導入し、リポジトリのルートで実行します。各例の出力先には新しいディレクトリ名を指定してください。 [導入手順](score.md#setup) · [arrange.py](../../../examples/sdk/workshop/arrange.py)

```sh
python examples/sdk/workshop/arrange.py my-daybreak
ostf-validate --auto-core my-daybreak/base.ostf
ostf-validate --auto my-daybreak/variation.ostfp
```

**和声だけ使うJavaScriptアプリ**　Node.jsで両方のファイルを読み、セクション名、開始・終了Tick、その区間で鳴るコードを出力できます。ベースを変えても両方の出力は次の3行です。 [read-chart.mjs](../../../examples/sdk/workshop/read-chart.mjs)

```sh
node examples/sdk/workshop/read-chart.mjs examples/sdk/workshop/song/base.ostf
node examples/sdk/workshop/read-chart.mjs examples/sdk/workshop/song/variation.ostfp
```

```text
A 0 5760 Am F
B 5760 11520 C G
A′ 11520 17280 F Am
```

<a name="exchange"></a>

## 遠隔セッションの再開とクラウドDAWの部分取得を試す

![切断後にホストのScoreと版を照合し、最後に確定した状態から合流する。](../../images/implementation/ja/session.svg)

**切断からの復帰**　ホストが既に受理したイベントが再送されたら、同じ編集を二度確定してはいけません。同梱のDistributed Session 0.7の固定スナップショットに同じトラック割当イベントを2回渡すと、SDKは受理済みイベント1件、状態リビジョン1を返します。再生位置や実際の時計同期を扱う場面は[分散セッションの設計図](sessions.md#session)に続きます。

![クラウドDAWが許可された素材の必要区間を要求し、全断片を照合する。](../../images/implementation/ja/cloud.svg)

**必要なバイトだけ受け取る**　次のコードはDaybreakのOSTFPだけを許可し、後半→前半の順に2回で要求します。`read_blob_range` が返した各応答を元の要求と照合し、`assemble_efficient_blob` で元の長さとSHA-256を確認してから開ける状態にします。オフラインで試せます。サービス化する際のログイン・権限・ストレージは[クラウドDAWの図](sessions.md#cloud)を参照してください。

```sh
python examples/sdk/workshop/exchange.py
```

出力の `prepared revision: 1 accepted events: 1` と、復元したパッケージのSHA-256を確認できます。 [exchange.py](../../../examples/sdk/workshop/exchange.py)

### JavaScriptとPythonで同じプロジェクトを受け渡す

![後半が先に届き、照合した2つの区間が元のファイル全体を覆う。](../../images/workshop/ja/exchange-ranges.svg)

受け手は最初に3558～7115バイト目、次に0～3557バイト目を要求します（先頭は0）。各応答を元の要求と照合すると、どちらの言語で受け取っても元と同じ7,116バイトのDaybreakプロジェクトに戻ります。同じ区間が再送されても結果は同じです。区間の欠落、別の要求に対する応答、1バイトの改変がある場合はエラーになり、途中のプロジェクトを返しません。

同じプロジェクトでnpmパッケージとPython wheelを導入します。npmプロジェクトの下にworkshopフォルダを置き、Python環境を有効にして、そのフォルダで次を実行してください。ここではローカルのパイプでメッセージを受け渡します。

```sh
python exchange-pair.py
```

[Python](../../../examples/sdk/workshop/exchange-pair.py) · [JavaScript](../../../examples/sdk/workshop/exchange-peer.mjs)

受信を再開するときは、選択したプロジェクトのSHA-256とバイト数を、保持している区間の識別情報と照合します。スコアの曲名をDaybreakからDaylightに変更した例では、どちらも7,116バイトです。位置と要求IDが同じでも、両SDKは旧版の区間を拒否します。新版の識別情報を指定して必要な区間を取り直すと復元できます。

<a name="sound"></a>

## 録音の一部を処理するなら、どこを聴き比べるか

単機能プラグインの開発者は、表の1行だけ試せます。最初の3例には中身がわかっている12 kHzの人工音を使い、最後の1例は48 kHzの持続音を使います。各行の目的名を開くと、実録音を扱う際の素材・解析・編集計画・外部エンジンのつなぎ方が図で読めます。

![左は和音の移調前後の周波数成分。右は480から520ミリ秒の欠損を補間する前後の波形。](../../images/workshop/ja/components.svg)

左の棒は試聴ファイルで測った振幅です。青緑のAではE4、橙のBではF4が強く、左右のC4・G4は残ります。右のAの中央には40ミリ秒の空白があり、Bでは左右とつながります。

| 試す機能 | 再生する素材 | 実装と聴きどころ |
| --- | --- | --- |
| [和音の1音を移調](audio.md#pitch) | [元の和音](../../../examples/sdk/workshop/sound/mix.wav) · [中央の音を半音上へ](../../../examples/sdk/workshop/sound/retuned.wav) | 候補周波数を照合して262・330・392 Hzを検出し、330 Hzだけを取り出して約349.6 Hzに置換します。両端の音を聴き比べます。 |
| [ミックスを分けて試聴](audio.md#stems) | [中央の音だけ](../../../examples/sdk/workshop/sound/middle.wav) · [残り2音だけ](../../../examples/sdk/workshop/sound/remainder.wav) | 同じミックスから推定した成分と差分を別々に聴けます。実楽器では倍音が重なるため、楽器別のステム推定器を用意し、他パートの漏れも試聴します。 |
| [前後から欠損を修復](audio.md#repair) | [欠損あり](../../../examples/sdk/workshop/sound/damaged.wav) · [修復後](../../../examples/sdk/workshop/sound/repaired.wav) | 連続したゼロの区間を検出。左右の無傷の波形から40フレームの周期を推定してつなぎます。この固定音では修復後のサンプルが欠損前と一致します。 |
| [音程とアタックを保つ時間伸縮](audio.md#warp) | [A](../../../examples/sdk/anchored-sustain/source.wav) · [B](../../../examples/sdk/anchored-sustain/extended.wav) | 440 Hzの単音を0.5秒から0.75秒に延長。アタックとリリースの各0.25秒を照合し、聴感上の違いを持続部で確認します。 |

`components.py` はPython標準ライブラリだけで実行できます。ここで測れるのは制御した人工音での選択性や復元誤差です。実録音での音質は外部エンジンと対象素材で評価します。 [components.py](../../../examples/sdk/workshop/components.py)

```sh
python examples/sdk/workshop/components.py my-components
```

<a name="voice"></a>

## 歌詞・音符をボーカルソフトに渡し、子音だけを弱くする

Coreの歌詞「さ・い・う」、IPA `/s a/ /i/ /u/`、ノートC4・E4・G4を対応付けました。受け手は `lyrics.alignments` のIDをたどり、クリップ位置を加えた曲中時刻に配置します。曲の2.500秒から始まる1.875秒分をWAVに切り出しました。

![歌い出しからの3音の振幅。AとBでは左端の/s/だけが異なる。](../../images/workshop/ja/syllables.svg)

AとBの最初の85ミリ秒、さ行の息が擦れる音を比べてください。Bは `/s/` のゲインを0.18倍にしています。続く母音、音程、ブレスのサンプルは同一です。

[歌詞・発音付きScore](../../../examples/sdk/workshop/syllables.ostf) · [発音 A](../../../examples/sdk/workshop/voice/base.wav) · [子音を弱めた B](../../../examples/sdk/workshop/voice/consonant.wav) · [歌声アダプター例](../../../examples/sdk/workshop/voice.py)

```sh
python examples/sdk/workshop/voice.py my-voice --control consonant
```

別の出力先を選び、`--control pitch`（音高）、`brightness`（倍音の傾き）、`formants`（共鳴の中心）、`breath`（語尾の息）に切り替えると、一度に1項目を比較できます。これらは教材の簡易シンセ側の設定です。自然な歌唱を目指す製品では歌唱エンジンに発音辞書・強弱・表情を対応付け、明瞭さとフレージングを試聴します。[独立制御の図](audio.md#timbre) · [歌声合成の図](audio.md#singing) · [ボーカルソフトへの受け渡し](score.md#handoff)
