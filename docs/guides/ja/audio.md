# 音声編集機能を一つだけ組み込む

[![English](../../images/nav/lang-en.svg)](../en/audio.md) [![日本語](../../images/nav/lang-ja.svg)](audio.md) [![Español](../../images/nav/lang-es.svg)](../es/audio.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/audio.md)

以下の6例は外部エンジンを組み合わせる実装設計です。図の波形は模式図です。SDK 0.1.0が担うのは原本・素材の読込、束縛・音声編集計画・保存済みRenderの限定検査です。処理結果の音質・分離精度は、使うエンジンで確認します。

[![楽譜・歌声](../../images/nav/score-ja.svg)](score.md) [![セッション・AI](../../images/nav/sessions-ja.svg)](sessions.md)

## 目的を選ぶ

- [和音の中の1音だけを移調する](#pitch)
- [不要音を選び、周囲を使って欠損を修復する](#repair)
- [ミックスから楽器別のステムを推定する](#stems)
- [音高・倍音・フォルマント・子音・ブレスを個別に扱う](#timbre)
- [音程とアタックを保って持続部を伸ばす](#warp)
- [歌詞・音高・発音・表情から歌声を合成する](#singing)

SDK 0.1.0のnpmアーカイブまたはwheelを導入し、このリポジトリの作業コピーのルートで例を実行します。JavaScriptはNode.jsのESモジュールで実行します。 [SDKの導入](score.md#setup)

第三者の単機能ツールでは、入力素材のID・ハッシュ・長さ・フレーム範囲を照合し、対応する操作だけをエンジンに渡します。未対応の要求や対象が未解決なら原本を保持し、理由を返します。出力は新しい素材として束縛し、試聴してから採用します。保存したプロジェクトは次のCLIで検査できます。

```sh
ostf-validate --audio-model --auto my-project.ostfp
```

[Audio Model · Validator](../../../examples/sdk/ostfp-audio-model.md)

次のJSONはAudio Model 1.0の断片です。組み込む際は、例のIDをプロジェクト内の実在するオブジェクト、解析、素材などに結び付けてください。

<a name="pitch"></a>

## 和音の中の1音だけを移調する

録音した和音のEだけをFに直す用途です。分離の精度や変換後の音質は、素材と処理エンジンに依存します。

![C4・E4・G4のうち、推定した中央の音だけを100セント上げる。](../../images/workflows/pitch.svg)

*C4・E4・G4のうち、推定した中央の音だけを100セント上げる。*

**実装**　外部の多音解析器で原音区間に対する音符候補・仮説・分離状態を作り、対象音の利用可能な波形やマスクを確認します。`targetObjectId` と `cents: 100` の `pitch-shift` を編集計画へ記録し、対応エンジンでレンダリングします。原音と比較試聴し、他音への漏れやアタックの劣化が大きければ採用を保留します。

`$defs/Operation`

```json
{
  "id": "retune-e",
  "kind": "pitch-shift",
  "targetObjectId": "estimated-e4",
  "coordinateSpace": "original-source-frames",
  "cents": 100
}
```

<a name="repair"></a>

## 不要音を選び、周囲を使って欠損を修復する

歌声の背後のクリックを消す場合、同じ時刻に鳴る歌まで消さないように範囲を絞ります。

![中央の欠損区間だけを左右の文脈から推定した波形でつなぐ。](../../images/workflows/repair.svg)

*中央の欠損区間だけを左右の文脈から推定した波形でつなぐ。*

**実装**　ノイズと保持する音を解析・試聴し、対象の元フレーム範囲または時間周波数マスクを選びます。修復器に前後の文脈を渡して補間音を生成し、その波形を別素材として束縛します。`replace` と `replacementRepresentationId` で差し替えを記録し、境界のクリックと残響を試聴します。

`$defs/Operation`

```json
{
  "id": "patch-click",
  "kind": "replace",
  "targetObjectId": "click",
  "coordinateSpace": "original-source-frames",
  "replacementRepresentationId": "patch-wave"
}
```

<a name="stems"></a>

## ミックスから楽器別のステムを推定する

ドラムだけを練習用に小さくするなど、楽器単位の編集候補を作れます。

![単一のミックスから打楽器と持続音の2つの推定波形を作る。](../../images/workflows/stems.svg)

*単一のミックスから打楽器と持続音の2つの推定波形を作る。*

**実装**　分離器へ原音を渡し、Audio Modelの解析タスク `source-separation` に対応付けます。各出力にオブジェクトID、`kind: stem`、推定の来歴と仮説、対応する波形素材を割り当てます。漏れを確認し、各ステムのフレーム位置をそろえて再合成を試聴します。別録りトラックとして扱うには、その根拠が別途必要です。

`$defs/Object`

```json
{
  "id": "drums",
  "kind": "stem",
  "sourceRange": {
    "sourceId": "mix",
    "startFrame": 0,
    "frameCount": 48000
  },
  "provenance": "estimated",
  "isolation": "estimated",
  "analysisId": "separate-1",
  "hypothesisId": "drums-h1"
}
```

<a name="timbre"></a>

## 音高・倍音・フォルマント・子音・ブレスを個別に扱う

母音の音色を明るくしながら、立ち上がりの子音と語尾の息を保つような編集を設計できます。

![/s/、有声音、ブレスの区間に対し、F0、共鳴、気息の制御を別々に適用する。](../../images/workflows/timbre.svg)

*/s/、有声音、ブレスの区間に対し、F0、共鳴、気息の制御を別々に適用する。*

**実装**　対応エンジンで有声・無声の区間、倍音や包絡、ブレスを推定します。音高は `pitch-curve`、フォルマントは `formant-shift` を使えます。個別の倍音操作やブレス制御はエンジンの機能ID・パラメーターと一緒に `engine-operation` として記録します。対応機能がない受け手には確定済み音声を渡します。

`$defs/Operation`

```json
{
  "id": "breath-level",
  "kind": "engine-operation",
  "targetObjectId": "breath",
  "coordinateSpace": "original-source-frames",
  "feature": "org.example.voice.breath-gain",
  "parametersAssetId": "breath-parameters",
  "engine": {
    "id": "org.example.voice",
    "version": "1.0.0"
  }
}
```

<a name="warp"></a>

## 音程とアタックを保って持続部を伸ばす

フレーズの最後だけを伸ばし、最初の打音は同じ位置に残す例です。

![打音の位置を固定し、末尾を24000から36000フレームへ移す。](../../images/workflows/warp.svg)

*打音の位置を固定し、末尾を24000から36000フレームへ移す。*

**実装**　元フレームと出力オフセットの単調なアンカーを置き、開始とアタックを固定して末尾だけを動かします。`time-warp` に `pitchPolicy: preserve` を記録し、対応するストレッチエンジンで処理します。長さ、音高、アタックの位置とにじみを検査し、原音を残して出力を採用します。

`$defs/Operation`

```json
{
  "id": "extend-tail",
  "kind": "time-warp",
  "targetObjectId": "sustain",
  "coordinateSpace": "original-source-frames",
  "anchors": [
    {
      "sourceFrame": 0,
      "outputOffsetFrame": 0
    },
    {
      "sourceFrame": 12000,
      "outputOffsetFrame": 12000
    },
    {
      "sourceFrame": 24000,
      "outputOffsetFrame": 36000
    }
  ],
  "pitchPolicy": "preserve"
}
```

<a name="singing"></a>

## 歌詞・音高・発音・表情から歌声を合成する

ボーカルソフトへのデータ受け渡しをさらに進めると、同じ旋律で異なる歌い方を試聴できます。

![揃えた3つの母音と音符を歌唱エンジンが時間軸上の歌声に変換する。](../../images/workflows/singing.svg)

*揃えた3つの母音と音符を歌唱エンジンが時間軸上の歌声に変換する。*

**実装**　声部、音符、歌詞の対応を解決し、テンポでTickを実時間へ変換します。音素体系とエンジンの辞書を突き合わせ、対応する発音・強弱・表情を音声モデルに渡します。生成された音声と使った声・設定・元Scoreを関連付け、言葉の明瞭さや息継ぎを試聴します。自然な歌声の生成は外部エンジンの役目です。

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf) · [ostfp-audio-model.md](../../../examples/sdk/ostfp-audio-model.md)

## SDKだけで実行できる比較例

SDKに実装済みの処理を試すには、48 kHzステレオの1フレームを2倍・極性反転・2フレーム遅延のグラフに渡します。

```python
import struct
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project, render_portable_dsp_serial

limits = OstfpLimits(max_archive_bytes=1_000_000, max_members=25,
                     max_expanded_bytes=1_000_000)
project = open_project(Path("examples/sdk/serial-delay.ostfp").read_bytes(), limits)
result = render_portable_dsp_serial(
    project, "delayed-inversion", struct.pack("<2d", 1.0, -0.5),
    dict(sampleRateHz=48000, channels=2, includeTail=True,
         maxFrames=3, maxNodeSamples=12, maxDelaySamples=4))
print(result["status"], struct.unpack("<6d", result["output"].copy_bytes()))
```

`complete (0.0, 0.0, 0.0, 0.0, -2.0, 1.0)`

[serial-delay.ostfp](../../../examples/sdk/serial-delay.ostfp) · [Graph JSON](../../../examples/sdk/serial-delay.dsp.json)

## 関連資料

[![API 索引](../../images/nav/api-ja.svg)](../../../sdk/API_REFERENCE.md) [![ダウンロード](../../images/nav/download-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
