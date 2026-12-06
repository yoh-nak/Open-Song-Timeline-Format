# 音声編集機能を一つだけ組み込む

[![English](../../images/nav/lang-en.svg)](../en/audio.md) [![日本語](../../images/nav/lang-ja.svg)](audio.md) [![Español](../../images/nav/lang-es.svg)](../es/audio.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/audio.md)

[![SDKを入れる](../../images/nav/install-ja.svg)](start.md) [![AIで開発](../../images/nav/build-ja.svg)](build.md)

以下の6例は外部エンジンを組み合わせる実装設計です。図の波形は模式図です。SDK 0.6.0が担うのは原本・素材の読込、束縛・音声編集計画・保存済みRenderの限定検査です。処理結果の音質・分離精度は、使うエンジンで確認します。

たとえばドラムだけを小さくできる練習アプリなら、「ステムを推定する」の入力・解析・試聴を実装すれば始められます。歌声合成やピッチ編集を一緒に搭載する必要はありません。各図の後には、その機能を組み込む開発者向けの処理図があります。

[![ノート・歌声](../../images/nav/score-ja.svg)](score.md) [![セッション・AI](../../images/nav/sessions-ja.svg)](sessions.md) [![音で試す](../../images/nav/lab-ja.svg)](workshop.md#sound)

## 目的を選ぶ

- [和音の中の1音だけを移調する](#pitch)
- [不要音を選び、周囲を使って欠損を修復する](#repair)
- [ミックスから楽器別のステムを推定する](#stems)
- [音高・倍音・フォルマント・子音・ブレスを個別に扱う](#timbre)
- [音程とアタックを保って持続部を伸ばす](#warp)
- [歌詞・音高・発音・表情から歌声を合成する](#singing)

素材を読み取る例は公開版のSDK 0.6.0で試せます。ソフトサチュレーションには0.10.0候補版のserial-dsp-tanh、16・24ビットの比較には0.11.0開発版のwave-pcm-comparisonを使います。JavaScriptの例はNode.jsのESモジュールとして実行してください。 [SDKの導入](score.md#setup)

第三者の単機能ツールでは、入力素材のID・ハッシュ・長さ・フレーム範囲を照合し、対応する操作だけをエンジンに渡します。未対応の要求や対象が未解決なら原本を保持し、理由を返します。出力は新しい素材として束縛し、試聴してから採用します。保存したプロジェクトは次のCLIで検査できます。

```sh
ostf-validate --audio-model --auto my-project.ostfp
```

[Audio Model · Validator](../../read/ja/examples/sdk/ostfp-audio-model.md)

次のJSONはAudio Model 1.0の断片です。組み込む際は、例のIDをプロジェクト内の実在するオブジェクト、解析、素材などに結び付けてください。

<a name="hard-clip"></a>

## ステレオのサンプルでハードクリップを試験する

![入力振幅、クリップ後の信号、原音と混ぜた出力](../../images/workshop/hard-clip.svg)

横軸は片方のチャンネルの入力振幅です。破線はエフェクトだけを通した信号を示します。入力が0.75なら2倍で1.5になり、上限の0.5で頭打ちになります。これに元の0.75を半分ずつ混ぜた結果が、実線の0.625です。もう一方のチャンネルにも同じ計算を独立して行います。

開発版SDKで図の特性どおりの出力を確認しました。このグラフを使うホストは、先にハードクリップの対応宣言を確認します。SDK 0.8.0でレンダリングを要求すると未対応エラーを返します。

対応宣言 · `serial-dsp-hard-clip`

[プロジェクト](../../../examples/sdk/serial-hard-clip.ostfp) · [処理グラフ](../../../examples/sdk/serial-hard-clip.dsp.json) · [試験値](../../../sdk/fixtures/serial-hard-clip.json) · [JavaScript](../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../examples/sdk/render-hard-clip.py)

<a name="pcm-depth"></a>

## 24ビットのテイクと基準音の差を調べる

![最後の右チャンネルだけが量子化の1段階ずれている](../../images/workshop/ja/pcm-depth.svg)

図の各列は、ステレオの各フレームの左右チャンネルです。2つの録音を24ビットの目盛りにそろえると、フレーム1の左はどちらも256です。右は16ビットの基準音に保存された−1がこの目盛りで−256になり、テイクは−255です。最大差は24ビットの1段階で、正規化した振幅では1/8,388,608になります。

開発版SDKで下のサンプルを実行すると、リソースIDに対応する2つのWAVを読み、ハッシュを確認してから比較します。表示される「unmet 2 1」は、許容誤差ゼロという条件を超えたこと、比較したのが2フレームであること、最大差が24ビットの1段階であることを順に示します。全フレーム・全チャンネルの差の二乗平均平方根を知りたい場合はRMSを選びます。

[JavaScript](../../../examples/sdk/pcm-depth/compare.mjs) · [Python](../../../examples/sdk/pcm-depth/compare.py) · [report.json](../../../examples/sdk/pcm-depth/report.json)

基準音をプロジェクトに収録する場合は、reference-project.ostfp を開きます。Manifest は基準音を audio/reference-16.wav に結び付けています。ホストからは録音したテイクだけをリソースID subject で渡します。どちらのサンプルも「subject unmet 2 1」と表示します。先頭の subject がホストから渡した録音を示し、図の右チャンネルで測った差は同じです。

[reference-project.ostfp](../../../examples/sdk/pcm-depth/reference-project.ostfp) · [JavaScript](../../../examples/sdk/pcm-depth/compare-project.mjs) · [Python](../../../examples/sdk/pcm-depth/compare-project.py)

![同じ時点でステレオに2つ、モノラルに1つの値がある](../../images/workshop/ja/pcm-channel-mismatch.svg)

テイクがステレオで、基準音がモノラルの場合はどうでしょうか。図の2つの音声は同じクロックで、数値は各ビット深度での保存値です。モノラルの1つの値から左右それぞれの値は決まりません。SDKはチャンネル数の違いを返し、ピーク差の計算前に終了します。共同制作者が同じプロジェクト・レポート・録音を照合できるように、比較できなかった理由を監査記録に保存できます。

ピーク差は最も大きなサンプル差を示し、RMSには大音量の後に続く小さな差も反映されます。両方の入力を符号付き24ビットの共通目盛りに変換し、差の二乗を整数で正確に合計します。RMSは合計をbinary64に変換し、サンプル数で割った値の平方根を8,388,608で割って求めます。同じサンプル対の順序を変えても結果は一致します。

<a name="soft-saturation"></a>

## ソフトサチュレーションでピークが丸くなる仕組み

![入力振幅と出力振幅の関係を示すソフトサチュレーションとハードクリップの比較](../../images/workshop/tanh.svg)

横軸の入力1から緑の曲線をたどると、出力は約0.761594です。破線のハードクリップは入力1で上限に達します。ソフトサチュレーションはそれより手前から緩やかに曲がり、少しずつ上限に近づきます。ステレオの左右に+1と−1を入れると、同じ曲線に沿って符号が逆の出力になります。

この例ではdrive・ceiling・mixをすべて1にします。softグラフに48 kHzのデコード済みサンプルを渡すと、どちらのサンプルプログラムも左右の出力振幅を小数点以下6桁で表示します。レンダリングの前に開発版SDKの対応宣言serial-dsp-tanhを確認してください。

```text
0.761594 -0.761594
```

[OSTFP](../../../examples/sdk/serial-tanh.ostfp) · [JSON](../../../examples/sdk/serial-tanh.dsp.json) · [JavaScript](../../../examples/sdk/render-tanh.mjs) · [Python](../../../examples/sdk/render-tanh.py)

ほかの環境で同じ効果を確認するには、左の入力を−8から+8まで1/128ずつ増やし、右にその逆符号を入れます。各出力を入力のtanhと比較します。Windowsで4,098サンプルを測ると、最大誤差はJavaScriptで約1.39 × 10⁻¹⁶、Pythonで約7.04 × 10⁻¹⁷でした。PCMのハッシュが異なっていても、どちらも許容誤差2⁻⁴⁸以内で同じ曲線を再現しました。

<a name="biquad"></a>

## インパルスで2次フィルターを確認する

![入力2フレームとテール4フレームに対する2次フィルターの応答。](../../images/workshop/biquad-impulse.svg)

48 kHzのモノラルグラフに `1` と `0` の2フレームを渡します。`includeTail` を有効にすると、入力ゼロの4フレームも処理します。両方の例は `[0.25, 0.625, 0.5, 0.09375, -0.078125, -0.0625]` を表示します。各チャンネルは独立したゼロ履歴から始まります。

開発版SDKは `serial-dsp-biquad` を提供します。グラフには有限な正規化係数5つと、安定な分母が必要です。利用者が指定したグラフを処理する前に、係数と失敗時の扱いを確認してください。

[OSTFP](../../../examples/sdk/serial-biquad.ostfp) · [グラフJSON](../../../examples/sdk/serial-biquad.dsp.json) · [JavaScript](../../../examples/sdk/render-biquad.mjs) · [Python](../../../examples/sdk/render-biquad.py)

ゲイン `0.5` → 2次フィルター → 1フレームのディレイとつなぐと、応答の始まりが1フレーム後ろにずれます。検証データはディレイ分を含めてテールを5フレームにしています。モノラル7フレームの処理には、フレーム上限 `7`、ノードのサンプル数上限 `21`、ディレイのサンプル数上限 `1` が必要です。 [JSON](../../../sdk/fixtures/serial-biquad.json)

<a name="inline-fir"></a>

## 3タップのインパルス応答を確かめる

![1フレームのインパルスと2フレームのゼロ入力に対し、3つの係数が順番に出力されます。](../../images/workshop/inline-fir-impulse.svg)

`fir` グラフに48 kHzのモノラルで振幅 `1` のサンプルを1つ送ります。グラフの `kernel.coefficients` に `[0.5, 0.25, -0.125]` が入っています。`includeTail` でゼロ入力の2フレームを処理すると、3つの係数が出力に現れます。例では処理量の上限を `9`、履歴の上限を `3` にしています。

[OSTFP](../../../examples/sdk/serial-inline-fir.ostfp) · [グラフJSON](../../../examples/sdk/serial-inline-fir.dsp.json) · [JavaScript](../../../examples/sdk/render-inline-fir.mjs) · [Python](../../../examples/sdk/render-inline-fir.py)

<a name="resource-fir"></a>

## バイナリ係数の参照先をたどる

![カーネルが係数リソースを指定し、Manifestの束縛と素材宣言からバイナリファイルを解決します。](../../images/workshop/resource-fir-binding.svg)

同じ3つの係数をパッケージ内のファイルに置けます。この例の `kernel.resourceId` は `response` です。Manifestは `response-binary64` に結び付け、`dsp/response.f64le` のパスとダイジェストを記録します。binary64の係数3つで24バイトです。FIRの実行例に `examples/sdk/serial-resource-fir.ostfp` を引数として渡すと同じインパルス応答が得られます。

[OSTFP](../../../examples/sdk/serial-resource-fir.ostfp) · [係数リソースのグラフJSON](../../../examples/sdk/serial-resource-fir.dsp.json)

<a name="wav-fir"></a>

## WAVの一部分をFIR係数に使う

![束縛されたPCM16 WAVのフレーム1と2をFIR係数として使います。](../../images/workshop/wav-fir-window.svg)

どちらのグラフもフレーム `1` から2フレームを選びます。`mono-shared` は左右に同じ応答を使い、`parallel` は素材の左右それぞれから応答を取り出します。デコーダーは符号付きPCM16の値を32768で割り、選んだサンプルの振幅関係を保ちます。

[OSTFP](../../../examples/sdk/serial-wav-fir.ostfp) · [グラフJSON](../../../examples/sdk/serial-wav-fir.dsp.json) · [JavaScript](../../../examples/sdk/render-wav-fir.mjs) · [Python](../../../examples/sdk/render-wav-fir.py)

<a name="wav-fir-projection"></a>

### 候補版と5.4互換出力の音声を照合する

SDKをインストールした環境で、リポジトリのルートから実行します。WAVをFIR係数に使うサンプルを候補版に移行し、5.4互換のコピーを書き出します。出力時に省略された履歴は、候補OSTFPを残して参照します。

```sh
ostf-convert migrate-draft examples/sdk/serial-wav-fir.ostfp fir-draft.ostfp
ostf-convert migrate-candidate fir-draft.ostfp fir-candidate.ostfp
ostf-convert project-candidate fir-candidate.ostfp fir-compatible.ostfp
node examples/sdk/render-wav-fir.mjs --candidate fir-candidate.ostfp
python examples/sdk/render-wav-fir.py --candidate fir-candidate.ostfp
```

元の `examples/sdk/serial-wav-fir.ostfp` と `fir-compatible.ostfp` は、`--candidate` を省いて同じ例で実行します。各グラフでテールを含む4個のFloat64サンプルが、両SDKで一致します。この例で実行するのは直列FIRグラフです。プロジェクトには、別のレンダラーが必要なグラフも保存できます。

<a name="wav24-fir"></a>

## PCM16とPCM24のFIR応答を比べる

PCM16の `16384` とPCM24の `4194304` は、どちらも振幅 `0.5` です。このOSTFPにはPCM16の `parallel` と、同じ振幅のPCM24を使う `parallel-pcm24` が入っています。同じインパルスを両方に渡すと出力を比較できます。

`extrema-pcm24` では全ビットが有効な拡張WAVを使います。最大の正の値は `8388607 / 8388608`、最小の負の値は `-1` です。各チャンネルの最後のタップはゼロから正負に1ステップ離れています。この例で3バイトの符号付き読み込みを確認できます。

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav24-fir.ostfp parallel parallel-pcm24 extrema-pcm24
```

[OSTFP](../../../examples/sdk/serial-wav24-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav24-fir.dsp.json)

<a name="wav32-fir"></a>

## 符号付きPCM32をFIR係数として読む

`parallel`、`parallel-pcm24`、`parallel-pcm32` は異なる整数ビット幅で同じ振幅を持ちます。`extrema-pcm32` の区間には符号付きの両端値とゼロから1ステップのサンプルが入っています。デコーダーはPCM32の整数値を `2147483648` で割ります。32ビットのうち24ビットが有効なWAVは未対応です。

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav32-fir.ostfp parallel parallel-pcm24 parallel-pcm32 extrema-pcm32
```

[OSTFP](../../../examples/sdk/serial-wav32-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav32-fir.dsp.json)

<a name="float32-fir"></a>

## Float32 WAVのインパルス応答を使う

Float32のグラフは選んだサンプル値をそのまま係数として読みます。通常のIEEE Float32と拡張WAVの浮動小数点サブタイプに対応します。通常形式の例では左の最初の係数が `1.5` なので、入力 `1` に対する左の最初の出力も `1.5` です。選択範囲内に非有限値があれば、畳み込みの前にエラーを返します。

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav-float-fir.ostfp parallel-f32 extensible-f32
```

[OSTFP](../../../examples/sdk/serial-wav-float-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav-float-fir.dsp.json)

<a name="pcm8-fir"></a>

## 符号なしPCM8 WAVをFIRに使う

この例ではモノラルWAVから `0`、`128`、`255` のバイトを選び、係数 `-1`、`0`、`127 / 128` を左右に適用します。5バイトのデータチャンクに続くRIFFのパディングは係数に含まれません。

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav8-fir.ostfp pcm8-shared
```

[OSTFP](../../../examples/sdk/serial-wav8-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav8-fir.dsp.json)

<a name="sample-peak-limiter"></a>

## 左右に同じゲインを適用してピークを抑える

上限を0 dBFS、先読みを0、リリースを1フレームに設定します。最初は左のサンプルで減衰がかかり、次のフレームで共通ゲインが1に近づきます。最後は右のサンプルでさらに強く減衰します。図の数値は丸めています。

![3フレームのステレオ入出力。各フレームで左右に同じゲインを適用する。](../../images/workshop/linked-sample-peak.svg)

```sh
node examples/sdk/render-limiter.mjs
python examples/sdk/render-limiter.py
```

[OSTFP](../../../examples/sdk/serial-limiter.ostfp) · [JSON](../../../examples/sdk/serial-limiter.dsp.json)

### 先読みリミッターの出力位置をたどる

先読みを2フレームにすると、入力フレーム0は生の出力フレーム2に出ます。入力フレーム1の右に振幅4のピークがあるため、フレーム0の左右にも0.25倍のゲインがかかります。最初の出力2フレームは無音です。includeTailを有効にすると、指定された末尾2フレームをゼロ入力で処理して、遅延した最後の2組も出力します。曲中の配置は生の出力フレーム番号からcompensationFramesを引いて求めます。

![入力フレーム1のピークがフレーム0の左右を減衰させ、生の出力フレーム2に現れる。最後の2組は末尾で出力する。](../../images/workshop/limiter-lookahead.svg)

```sh
node examples/sdk/render-limiter.mjs --lookahead
python examples/sdk/render-limiter.py --lookahead
```

<a name="linked-compressor"></a>

## コンプレッサーで左右の音量バランスを保つ

しきい値を0 dBFS、レシオを2:1に設定します。左のサンプルが振幅4のとき、左右に0.5倍のゲインがかかります。次のフレームでは右のサンプルでゲインが決まります。左右に同じゲインを掛けるので、それぞれのフレームで左右の音量比が保たれます。この例のアタック、リリース、ニー、メイクアップはすべて0です。ソフトニーを使うとしきい値の前後で徐々に圧縮がかかり、アタックやリリースを伸ばすと検出レベルの時間変化が滑らかになります。

![左右のうち振幅が大きい方で共通ゲインを決める。入力が (4, −2) のフレームは (2, −1) になる。](../../../sdk/portable-dsp/examples/standalone/linked-compressor.svg)

```sh
node examples/sdk/render-compressor.mjs
python examples/sdk/render-compressor.py
```

[OSTFP](../../../examples/sdk/serial-compressor.ostfp) · [JSON](../../../examples/sdk/serial-compressor.dsp.json)

<a name="pitch"></a>

## 和音の中の1音だけを移調する

録音した和音のEだけをFに直す用途です。分離の精度や変換後の音質は、素材と処理エンジンに依存します。

![C4・E4・G4のうち、推定した中央の音だけを100セント上げる。](../../images/workflows/ja/pitch.svg)

*C4・E4・G4のうち、推定した中央の音だけを100セント上げる。*

**実装**　外部の多音解析器で原音区間に対する音符候補・仮説・分離状態を作り、対象音の利用可能な波形やマスクを確認します。`targetObjectId` と `cents: 100` の `pitch-shift` を編集計画へ記録し、対応エンジンでレンダリングします。原音と比較試聴し、他音への漏れやアタックの劣化が大きければ採用を保留します。

![多音解析で和音からE4の候補を選ぶ → 分離波形またはマスクに100セントの移調 → 等音量で隣のC4・G4とアタックを聴き比べる / 分離できない場合は原音を保持](../../images/implementation/ja/pitch.svg)

[和音の移調前後を聴く](workshop.md#sound)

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

![中央の欠損区間だけを左右の文脈から推定した波形でつなぐ。](../../images/workflows/ja/repair.svg)

*中央の欠損区間だけを左右の文脈から推定した波形でつなぐ。*

**実装**　ノイズと保持する音を解析・試聴し、対象の元フレーム範囲または時間周波数マスクを選びます。修復器に前後の文脈を渡して補間音を生成し、その波形を別素材として束縛します。`replace` と `replacementRepresentationId` で差し替えを記録し、境界のクリックと残響を試聴します。

![消したいクリックの範囲を選ぶ + 残す子音と前後の残響を聴く → 修復器が選択区間の波形を推定 → 別素材で差し替え、境界と歌声を試聴](../../images/implementation/ja/repair.svg)

[欠損と修復結果を聴く](workshop.md#sound)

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

![単一のミックスから打楽器と持続音の2つの推定波形を作る。](../../images/workflows/ja/stems.svg)

*単一のミックスから打楽器と持続音の2つの推定波形を作る。*

**実装**　分離器へ原音を渡し、Audio Modelの解析タスク `source-separation` に対応付けます。各出力にオブジェクトID、`kind: stem`、推定の来歴と仮説、対応する波形素材を割り当てます。漏れを確認し、各ステムのフレーム位置をそろえて再合成を試聴します。別録りトラックとして扱うには、その根拠が別途必要です。

![原音のミックスと開始フレーム → 分離器が同じ長さの候補を返す → ドラムの推定ステムを単独で試聴 / 他のステムと同位置で重ねて漏れを確認](../../images/implementation/ja/stems.svg)

[推定した中央音と残りの音を個別に聴く](workshop.md#sound)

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

![/s/、有声音、ブレスの区間に対し、F0、共鳴、気息の制御を別々に適用する。](../../images/workflows/ja/timbre.svg)

*/s/、有声音、ブレスの区間に対し、F0、共鳴、気息の制御を別々に適用する。*

**実装**　対応エンジンで有声・無声の区間、倍音や包絡、ブレスを推定します。音高は `pitch-curve`、フォルマントは `formant-shift` を使えます。個別の倍音操作やブレス制御はエンジンの機能ID・パラメーターと一緒に `engine-operation` として記録します。対応機能がない受け手には確定済み音声を渡します。

![子音・母音・ブレスの区間と声の解析 → 対応エンジンで区間ごとの制御を選ぶ → 母音のF0・倍音・フォルマントを調整 / 子音・息の量を調整して元の発音と比較](../../images/implementation/ja/timbre.svg)

[5つの制御から1つ選んで試す](workshop.md#voice)

| 制御したい要素 | エンジンに渡す対象 | 一つだけ動かしたときに聴く箇所 |
|---|---|---|
| 音程 | 有声音の基音（F0）の軌跡 | 母音の明るさと子音の位置が保たれるか |
| 倍音 | 有声区間に含まれる倍音ごとの強さ | 基音を固定したまま音色が変わるか |
| フォルマント | 母音の共鳴ピークと移動量 | 同じ音高で母音を聴き分けられるか |
| 子音 | 子音の時間区間とその成分のゲイン | /s/ の輪郭と直後の母音の開始位置 |
| ブレス | 推定した息の成分とゲイン | 語尾の母音や部屋の残響まで消えていないか |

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

![打音の位置を固定し、末尾を24000から36000フレームへ移す。](../../images/workflows/ja/warp.svg)

*打音の位置を固定し、末尾を24000から36000フレームへ移す。*

**実装**　元フレームと出力オフセットの単調なアンカーを置き、開始とアタックを固定して末尾だけを動かします。`time-warp` に `pitchPolicy: preserve` を記録し、対応するストレッチエンジンで処理します。長さ、音高、アタックの位置とにじみを検査し、原音を残して出力を採用します。

![元の開始位置とアタックを固定 + 末尾だけ24000から36000フレームへ → ストレッチエンジンにアンカーと音高保持を渡す → 長さ・音高・立ち上がりを原音と比較](../../images/implementation/ja/warp.svg)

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

### 同じ音の長さだけを変えて聴く

ヘッドホンなどで2つのWAVを続けて聴いてください。440 Hzの同じ「ラ」で、アタックとリリースの間が0.25秒長くなります。下図は配布WAVの音量を5 msごとに実測したものです。

[元の音（0.50秒）](../../../examples/sdk/anchored-sustain/source.wav) · [伸ばした音（0.75秒）](../../../examples/sdk/anchored-sustain/extended.wav) · [WAVを再生成するPython例](../../../examples/sdk/anchored_sustain.py)

![同じ尺度で測った音量。立ち上がりは一致し、末尾の減衰が500 ms付近から750 ms付近へ移る。](../../images/workflows/ja/sustain-envelope.svg)

この単音例では位相が一致する55周期の区間を2回挿入しました。最初の12000フレームと最後の12000フレームは元のPCMと一致します。声や和音で同じことをするには、素材に合った伸縮エンジンで処理し、ピッチとアタックを改めて確認します。

<a name="singing"></a>

## 歌詞・音高・発音・表情から歌声を合成する

ボーカルソフトへのデータ受け渡しをさらに進めると、同じ旋律で異なる歌い方を試聴できます。

![揃えた3つの母音と音符を歌唱エンジンが時間軸上の歌声に変換する。](../../images/workflows/ja/singing.svg)

*揃えた3つの母音と音符を歌唱エンジンが時間軸上の歌声に変換する。*

**実装**　声部、音符、歌詞の対応を解決し、テンポでTickを実時間へ変換します。音素体系とエンジンの辞書を突き合わせ、対応する発音・強弱・表情を音声モデルに渡します。生成された音声と使った声・設定・元Scoreを関連付け、言葉の明瞭さや息継ぎを試聴します。自然な歌声の生成は外部エンジンの役目です。

![歌詞・音素・ノートの対応 + テンポと対応する強弱・歌唱表現 → 歌唱エンジンで辞書を照合して合成 → 歌声を元Scoreと結び、発音と息継ぎを試聴](../../images/implementation/ja/singing.svg)

[歌詞・音符付きScoreから合成した3音を聴く](workshop.md#voice)

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf) · [ostfp-audio-model.md](../../read/ja/examples/sdk/ostfp-audio-model.md)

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

[![API 索引](../../images/nav/api-ja.svg)](../../read/ja/sdk/API_REFERENCE.md) [![ダウンロード](../../images/nav/download-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/ja/spec/6.0/SPECIFICATION.md) · [このブランチのSDK対応範囲](../../../sdk/SCOPE.json)
