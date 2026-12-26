<a id="songs-and-example-files--デモ曲とサンプルファイル"></a>
# デモ曲とサンプルファイル

[![English](../../../images/nav/lang-en.svg)](../../en/examples/README.md) [![日本語](../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../images/nav/lang-es.svg)](../../es/examples/README.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/examples/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../examples/README.md)


[PDF楽譜の確認・修正とCore候補の出力](sdk/score-recognition/README.md)


[ノートより先に始まる子音を読む](../../../guides/ja/score.md#phoneme-window) · [選んだ区間のノートと歌詞を読む](../../../guides/ja/score.md#lyric-window)

[歌唱音源とエフェクトのビューを個別に同期](../../../../examples/sdk/daw-extensions/README.md)

[OSTF非対応DAWでの共有セッションと条件付き保存](../../../../examples/sdk/daw-extensions/README.md#manage-an-external-session)

[2回目だけ伴奏を休ませるCoreファイル](../../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [演奏図と実行方法](../../../guides/ja/score.md#visit-parts)

**演奏順と別テイク** — 同じ譜面位置を別のテイクで再訪する例。 [単体Core](../../../../examples/sdk/visit-note-window/repeat.ostf) · [図解](../../../guides/ja/score.md#visit-note-window) · [Python](../../../../examples/sdk/visit-note-window/read.py) · [JavaScript](../../../../examples/sdk/visit-note-window/read.mjs)

ノートやコード進行はOSTF Core（.ostf）、関連ファイルをまとめたプロジェクトはOSTFP（.ostfp）で開けます。保存するときはGitHubの「Download raw file」を選んでください。WAVは普段のオーディオプレーヤーで試聴できます。 [OSTF 6.0.0規格本文](../spec/6.0/SPECIFICATION.md)

[PCM 16/24](../../../guides/ja/audio.md#pcm-depth) · [JavaScript](../../../../examples/sdk/pcm-depth/compare.mjs) · [Python](../../../../examples/sdk/pcm-depth/compare.py)

<a id="send-two-channels-to-one-bus"></a>
## 2つのチャンネルから同じバスへ送る

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp) · [JavaScript](../../../../examples/sdk/mixer-sends/read.mjs) · [Python](../../../../examples/sdk/mixer-sends/read.py)

<a id="ostf-600--ostfp-manifest-200"></a>
## OSTF 6.0.0 · OSTFP マニフェスト 2.0.0

| Song / 曲 | Score | プロジェクト | What to try / 見どころ |
|---|---|---|---|
| **A path into the chorus** | [OSTF](../../../../examples/6.0/a-path-into-the-chorus.ostf) | [OSTFP](../../../../examples/6.0/a-path-into-the-chorus.ostfp) | VerseとChorus各8小節のコード進行・旋律・日本語歌詞。単体のCoreファイルとプロジェクト内のCoreファイルは同じバイト列です。Compare either form with the [5.4 スコア](../../../../examples/5.4/02-expanded-song.ostf). |
| **Daybreak** | [元の演奏 A · OSTF](../../../../examples/sdk/workshop/song/base.ostf) | [ベースを変えた演奏 B · OSTFP](../../../../examples/sdk/workshop/song/variation.ostfp) | 6/8拍子、6小節。第4小節でベースが変わります。Compare [A · WAV](../../../../examples/sdk/workshop/song/base.wav) そして、 [B · WAV](../../../../examples/sdk/workshop/song/variation.wav) 7.5 秒間 |

Daybreakの[コード進行とメロディー（OSTF Lite 1.0.0）](../../../../examples/sdk/workshop/daybreak.ostfl)も開けます。曲のデータと音声を再現する手順と図はこちらです。 [制作手順を見る](../../../guides/ja/workshop.md#song)

## OSTF 5.4.0 · Original examples / 旧版の実例

下の13ファイルは、バイトとファイル名を保存します。 [5.4.0 の配布物](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip)」プロジェクトはマニフェスト 1.4.0 を使用しています。カタログには作られたシナリオが含まれています。 [オリジナル例ガイド](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/EXAMPLES_GUIDE.md) · [オリジナルライセンスポリシー](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/LICENSE-POLICY.md) · [権利表記](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/NOTICE.md)

|関心のある項目| ファイル |
|---|---|
|コード・旋律・歌詞| [01 小さな](../../../../examples/5.4/01-song.ostfl.json) · [02 コア・スコア](../../../../examples/5.4/02-expanded-song.ostf) |
|演奏表現| [03 表現プロジェクト](../../../../examples/5.4/03-musical-expression.ostfp) |
|音響処理と代替音源| [04 · ポータブル DSP](../../../../examples/5.4/04-portable-dsp.ostfp) · [05 · Retained-audio 代替品](../../../../examples/5.4/05-dsp-fallback.ostfp) |
|変換損失・能力宣言・交換| [06 小さな損失報告](../../../../examples/5.4/06-lite-loss-report.json) · [07 実施プロフィール](../../../../examples/5.4/07-implementation-profile.json) · [08 効率的な交換](../../../../examples/5.4/08-efficient-exchange.json) |
|再現性| [09 生殖能力プロジェクト](../../../../examples/5.4/09-reproducibility.ostfp) |
|生成要求と候補の受け渡し| [10 携帯プロジェクト](../../../../examples/5.4/10-generative-portable-project.ostfp) · [11 提出](../../../../examples/5.4/11-generation-submit.json) · [12 候補者プロジェクト](../../../../examples/5.4/12-generation-candidate.ostfp) · [●13世代交換](../../../../examples/5.4/13-generation-exchange.json) |

[Resume a keyboard after an output gap / 供給停止後の鍵盤音源の再開](sdk/keys-recovery/README.md)
