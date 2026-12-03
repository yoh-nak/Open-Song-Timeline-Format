# コード進行と歌声データを渡す

[![English](../../images/nav/lang-en.svg)](../en/score.md) [![日本語](../../images/nav/lang-ja.svg)](score.md) [![Español](../../images/nav/lang-es.svg)](../es/score.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/score.md)

[![SDKを入れる](../../images/nav/install-ja.svg)](start.md) [![AIで開発](../../images/nav/build-ja.svg)](build.md)

OSTF Lite（`.ostfl`）には、セクション名や小節数、コード進行、メロディーを記録できます。この実習では鍵盤アプリに4小節のコード進行を渡します。歌声エディターには音素とノートを結んだOSTF Coreファイルを渡します。用途に応じて、下の例を一つ選んでください。

コード進行の表示ならLiteのコード名まで、発音エディターなら歌詞とノートの対応までで始められます。この2つの用途に録音素材を用意する必要はありません。

[![セッション・AI](../../images/nav/sessions-ja.svg)](sessions.md) [![音声編集](../../images/nav/audio-ja.svg)](audio.md) [![音で試す](../../images/nav/lab-ja.svg)](workshop.md#song)

## 目的を選ぶ

- [コード進行だけを共有する](#lite)
- [同じ進行を鍵盤とギターで共有する](#harmony)
- [歌詞とノートをボーカルソフトに渡す](#handoff)
- [選んだ区間のノートと歌詞を読む](#lyric-window)
- [ノートより先に始まる子音を読む](#phoneme-window)
- [D4を伸ばしている間のMIDI操作を読む](#midi-messages)

<a name="setup"></a>

### サンプルを動かす準備

初めてインストールする方は、配布物の選択、仮想環境、成功時の出力を図で確認できます。独立した `ostf-lab` で試す場合はそちらを、この章の `examples/sdk/` を使う場合は以下の作業コピーの手順を使います。 [画像付きインストール](start.md#download)

使用する言語の配布ファイルを作業コピーのルートにダウンロードし、対応するコマンドを実行します。Node.jsは22以降、Pythonは3.11以降の仮想環境を使用します。 [配布ファイル](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

**JavaScript / TypeScript**

```sh
npm install --offline ./ostf-sdk-development-0.6.0.tgz
```

**Python**

```sh
python -m pip install --no-index ./ostf_sdk_development-0.6.0-py3-none-any.whl
```

例は作業コピーのルートで実行します。JavaScriptの例は `.mjs` として保存します。各章の `ostf-validate` コマンドはPython版の導入後に使用できます。

<a name="note-window"></a>

### ピアノロールの選択範囲に重なるノートを読む

2小節の旋律から、小節線をまたぐ範囲を選びます。下図の緑はMIDIピッチ60、67、64です。55は選択開始と同時に終わり、72は選択終了と同時に始まるため、どちらも範囲外です。リポジトリのルートで次の例を実行すると、両言語ともこの3音を入力順に返します。音の開始・終了は曲頭からのTickで、選択前に始まった音も元の長さで取得できます。

![選択範囲3600〜4320 Tickに重なる3音を緑で表示。端に接するだけの2音は灰色。](../../images/api/ja/lite-note-window.svg)

```js
import { readFileSync } from 'node:fs';
import { readLiteNoteWindow } from 'ostf-sdk-development';
const data = readFileSync('examples/sdk/note-window/phrase.ostfl');
const notes = readLiteNoteWindow(data, 3600, 4320, 65536, 128);
console.log(notes.map(n => n.pitch));
```

```python
from pathlib import Path
from ostf_sdk import read_lite_note_window
data = Path('examples/sdk/note-window/phrase.ostfl').read_bytes()
notes = read_lite_note_window(data, 3600, 4320, 65536, 128)
print([n.pitch for n in notes])
```

[Lite JSON](../../../examples/sdk/note-window/phrase.ostfl) · [SVG / Python](../../../examples/sdk/note-window/draw.py) · [API](../../read/ja/sdk/API_REFERENCE.md#read-a-lite-note-window)

<a name="first-chart"></a>

### 任意の実習：4小節のコード進行を読む

SDKの導入後に、Node.jsまたはPythonでコード進行を読み取る例です。`ostf-lab` に、下のリンクから4小節のLiteファイルと使う言語のサンプルプログラムを保存します。GitHubでは各ファイルの **Download raw file** を選んでください。

[OSTF Lite（.ostfl）· 4小節のコード進行](../../../examples/sdk/four-bars.ostfl) · [JavaScriptの見本](../../../examples/sdk/first-chart/chart.mjs) · [Pythonの見本](../../../examples/sdk/first-chart/chart.py)

**Node.js**

```sh
node chart.mjs four-bars.ostfl
```

**Python · Windows**

```powershell
.\.venv\Scripts\python.exe chart.py four-bars.ostfl
```

**Python · macOS / Linux**

```sh
.venv/bin/python chart.py four-bars.ostfl
```

実行すると、最後の行に `11520 G` と表示されます。Liteファイルを別の場所に置いた場合は、コマンドの `four-bars.ostfl` をそのファイルへのパスに置き換えてください。

<a name="lite"></a>

## コード進行とメロディー（OSTF Lite）

リハーサル前に4小節だけ送りたいときは、曲名、拍子、小節数、コードをLiteに書けば、相手は小節ごとのコードを表示できます。

![4小節のAm・F・C・Gが、Coreの0、3840、7680、11520 Tickに並ぶ。](../../images/workflows/ja/lite.svg)

*4小節のAm・F・C・Gが、Coreの0、3840、7680、11520 Tickに並ぶ。*

**実装**　例の `sections[0].chords` を読みます。時刻付きのデータが要るときは `expandLite`／`expand_lite` に展開上限を渡します。Lite 1.0.0の展開先はCore 5.4.0です。6.0への変換は別の明示的な移行操作です。逆変換で表現しきれない内容は損失報告で確認します。

![4小節のLiteファイル → sections\[\].chords → コード進行ビューアでそのまま表示 / SDKで時刻付きCoreへ展開](../../images/implementation/ja/lite.svg)

[6小節のLiteと変換後のCoreファイルを開く](workshop.md#song)

### 試す · JavaScript / Python

```js
import { readFile } from "node:fs/promises";
import { expandLiteBytes } from "ostf-sdk-development";

const bytes = await readFile("examples/sdk/four-bars.ostfl");
const { core } = expandLiteBytes(bytes, 65536, 128);
console.log(core.harmony.chords.map(({ start, label }) => [start, label]));
```

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

data = Path("examples/sdk/four-bars.ostfl").read_bytes()
core = expand_lite_bytes(data, 65536, 128).core
print([(c["start"], c["label"]) for c in core["harmony"]["chords"]])
```

両言語とも4行に相当する同じ結果を返します。

```text
0  Am
3840  F
7680  C
11520  G
```

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl) · [lite-expansion.md](../../read/ja/examples/sdk/lite-expansion.md)

### Lite変換だけを組み込む

コード進行をそのまま表示するアプリは `sections[].chords` を読めます。時刻付きのノートやコードが必要なアプリは、SDKが宣言するLite変換の対応範囲を次のように確認できます。

```python
import json
from ostf_sdk import describe_capabilities

profile = json.loads(describe_capabilities())
offer = next(o for o in profile["offers"] if o["id"] == "standalone-lite")
for claim in profile["claims"]:
    if claim["id"] in offer["claimIds"]:
        print(claim["module"], claim["moduleVersion"], claim["featureIds"])
```

SDK 0.6.0では `lite 1.0.0 ['lite.expand', 'lite.collapse']` と表示します。この宣言の対象は単体のLiteとCoreです。OSTFPの素材や歌唱エンジンは読み込みません。

[3拍子の2小節を試す](../../read/ja/examples/sdk/lite-expansion.md) · [practice.ostfl](../../../examples/sdk/practice.ostfl)

<a name="lite-projection"></a>

### Liteに書き出せないときに元の曲を残す

Am・F・C・Gの4つのコードはLiteで表せます。このリハーサル用Coreには曲の副題と言語一覧も入っています。副題だけを省略してよい場合、SDKは /song/languages で書き出しを止めます。レポートには元のCoreのURI・バイト長・SHA-256、省略方針 allow-loss、判定 rejected が残り、出力ファイルの記録はありません。どの情報を省略するかを演奏者が決めるまでは、元のCoreを使い続けられます。

[rehearsal.ostf](../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../examples/sdk/lite-projection/inspect.py)

### スコアだけのプロジェクトから4つのコードを渡す

バンドに渡したいのはプロジェクト内の4つのコードです。下の例では曲の副題と言語一覧の省略を許可します。返ってくるのはコード進行を含むLiteと、省いた2項目の保存場所を示すレポートです。元データのSHA-256はプロジェクト全体を指します。録音素材や制作文書も含む場合は、元のプロジェクトを保持して拒否レポートを確認します。

![元のプロジェクトにはリハーサルの副題と言語一覧が残り、4つのコードは両方のファイルに入ります。](../../images/workflows/ja/lite-projection.svg)

[rehearsal.ostfp](../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../examples/sdk/lite-projection/list-omissions.mts) · [JavaScript](../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../examples/sdk/lite-projection/project.py)

書き出し操作を表示する前に、導入済みSDKの対応宣言を読みます。単体スコアを開いたときはCore用、プロジェクトを開いたときはOSTFP用の宣言を選びます。どちらも入力条件があります。実際のファイルを変換して、レポートを確認してからコード進行を共有できます。

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

JavaScriptのエディターで書き出し中に別の曲を開いても、レポートには書き出し開始時の入出力URIが残ります。ホストがgetterでURIを返す場合も同じです。返ってきたコード進行がどの曲のものかは、レポートの元ファイルのSHA-256で確認できます。

### Rustエディターで選択区間の秒数を表示する

この例は4分音符あたり960 tickです。最初の1拍は62.5 BPMで0.96秒、次の1拍は125 BPMで0.48秒です。Rustプレビューで2拍を選択すると1.44秒と表示できます。この計算で使う位置は元のスコアのtickです。演奏プランで同じ小節を繰り返した場合、各回の再生位置は別に扱います。

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1920
```

```text
1.440000 s
```

![どちらも長さは960 tickです。62.5 BPMの最初の1拍は125 BPMの次の1拍の2倍の時間がかかります。](../../images/workflows/ja/selection-time.svg)

[selection_time.rs](../../../sdk/rust/examples/selection_time.rs) · [Core](../../../examples/sdk/decimal-clocks.candidate.ostf)

#### 選択区間の長さをオーディオのフレーム数で読む

この曲を44,100 Hzで扱うと、最初の1拍は42,336フレーム、次の1拍は21,168フレーム、合わせて63,504フレームです。最初の1 tickだけなら441/10フレーム（44.1）です。波形上の位置やバッファーの長さを整数で決める時点まで、ホストは端数を保持できます。

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

```text
441/10 frames
```

波形を保存済みのスコアに合わせるときは、Coreの元のバイト列を ostfElapsedSourceSampleFrames に渡します。四分音符が480 tick、120.1 BPM、44,100 Hzなら、最初の1 tickは正確に55125/1201フレームです。Rustの elapsed_sample_frames でも同じ分数になります。C++エディターでテンポを編集中なら、編集後の概要を ostfElapsedSampleFrames に渡すと、画面上のテンポで計算できます。

```sh
selection_frames examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

[selection_frames.cpp](../../../examples/sdk/selection_frames.cpp)


<a name="harmony"></a>

## 同じ進行を鍵盤とギターで共有する

同じAmでも、ギターと鍵盤では自然な押さえ方が違います。コードの意味・小節位置を渡すと、各アプリが自分の楽器向けの演奏を組み立てられます。

![左のコード列を共有し、右の音の積み方は演奏側が選ぶ。](../../images/workflows/ja/harmony.svg)

*左のコード列を共有し、右の音の積み方は演奏側が選ぶ。*

**実装**　Coreの `harmony.chords` の `id`、`start`、`duration`、`label` と `ppq`、テンポ・拍子を読みます。セクション境界や明示されたキー・スケールは別に保持します。正確な転回形やリズムも共有したいときは、実音のノートをトラックへ書きます。コード名から特定のボイシングを推定して固定しません。

![Coreの和声とセクション → 小節位置とコードIDを読む → ギターは独自の押さえ方を選ぶ / 指定した転回形は実音のノートで渡す](../../images/implementation/ja/harmony.svg)

[同じ進行をピアノとベースで聴く](workshop.md#song)

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl)

<a name="handoff"></a>

## 歌詞とノートをボーカルソフトに渡す

サンプルでは2小節目から「あ・い・う」を歌います。発音エディターは、各母音に対応する音符とIPAの音素を読み込めます。

![歌詞単位u1と音符n1をIDで結ぶ。音符の時刻はクリップ開始位置からの相対値。](../../images/workflows/ja/handoff.svg)

*歌詞単位u1と音符n1をIDで結ぶ。音符の時刻はクリップ開始位置からの相対値。*

**実装**　`openProject`／`open_project` でScoreを開き、`lyrics.alignments` の `unitIds` と `noteIds` をそれぞれ解決します。`voiceId` がある場合は声部のトラックと歌詞文書も照合します。入力先には歌詞・音素体系・MIDI音高・長さ・曲頭からの時刻を渡します。複数音にまたがる歌詞を配列の添字で1対1に変換するとメリスマが失われます。

![歌詞単位 u1 と IPA の a + ノート n1 とクリップ開始Tick → alignment1 が両方のIDを結ぶ → 歌声エディターへ音素・音高・発音時刻を渡す](../../images/implementation/ja/handoff.svg)

[「さ・い・う」のScoreと試聴音を比べる](workshop.md#voice)

### 試す · Python

```python
import json
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

source = Path("examples/sdk/three-vowels.ostf").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_members=10, max_expanded_bytes=65536)
score = json.loads(open_project(source, limits).original.copy_bytes())
tempo = score["timeline"]["tempoChanges"]
if len(tempo) != 1 or tempo[0]["at"] != 0:
    raise ValueError("This example requires a constant tempo from tick zero.")
ms_per_tick = 60000 / (tempo[0]["bpm"] * score["ppq"])

lyrics = score["lyrics"]
voice = next(v for v in lyrics["voices"] if v["id"] == "voice1")
track = next(t for t in score["tracks"] if t["id"] == voice["trackId"])
phrases = {p["id"] for p in lyrics["phrases"] if p["documentId"] == voice["documentId"]}
units = {u["id"]: u for u in lyrics["units"] if u["phraseId"] in phrases}
notes = {n["id"]: (clip["start"] + n["start"], n["duration"], n["pitch"])
         for clip in track["clips"] for n in clip["notes"]}
for link in lyrics["alignments"]:
    if link.get("voiceId") == voice["id"]:
        words = [(units[u]["text"], units[u]["phonetics"]) for u in link["unitIds"]]
        events = [(pitch, round(start * ms_per_tick), round(length * ms_per_tick))
                  for start, length, pitch in (notes[n] for n in link["noteIds"])]
        print(words, events)
```

このサンプルは一定テンポです。最初の行は「あ」、IPAの `a`、MIDI 60、開始2500 ms、長さ625 ms。歌詞単位とノートは配列のまま渡すので、1つの歌詞が複数音にまたがる場合も元の対応が残ります。テンポが変わる曲では各区間の長さをその区間のテンポで換算します。

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf)

## 関連資料

[![API 索引](../../images/nav/api-ja.svg)](../../read/ja/sdk/API_REFERENCE.md) [![ダウンロード](../../images/nav/download-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/ja/spec/6.0/SPECIFICATION.md) · [SDK](../../../sdk/SCOPE.json)

## Coreの選択範囲を読む

Core 6.0.0の2トラックから360以上600未満の区間を選ぶ。採用中のCompのノートは240から720まで続き、ドラムの2音も返る。

![元のノートの長さと選択範囲](../../images/api/ja/core-note-window.svg)

[JavaScript](../../../examples/sdk/core-note-window/read.mjs) · [Python](../../../examples/sdk/core-note-window/read.py) · [API](../../../sdk/reference/README.ja.md)

<a id="visit-note-window"></a>

## リピートの2回目に選んだテイクを表示する

元譜の240 tickから始まるメロディーを2回弾きます。1回目は保存済みCompのMIDI 67を240〜720 tickで発音します。480 tickで隣のSectionに入っても音は続きます。2回目はVisitで指定した別CompのMIDI 60。演奏位置960 tickで始まり、Visit末尾の1200 tickで切れます。

![2回のVisitで採用する音高と演奏区間](../../images/api/ja/visit-notes.svg)

[JavaScript](../../../examples/sdk/visit-note-window/read.mjs) · [Python](../../../examples/sdk/visit-note-window/read.py) · [Core](../../../examples/sdk/visit-note-window/repeat.ostf) · [API](../../read/ja/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

<a id="visit-parts"></a>

## 繰り返しの2回目だけ伴奏を休ませる

1回目はメロディー1音とリズム2音が候補です。2回目のVisitに `{"trackId":"rhythm","realization":"silent"}` を置くと、伴奏が休み、別テイクのメロディーだけが960〜1200 tickに残ります。薄い色の打音は確率0.5の候補です。

![2回目にリズムの音がなく、メロディーの位置が保たれる演奏順の図](../../images/api/ja/visit-parts.svg)

~~~sh
node examples/sdk/visit-note-window/read.mjs examples/sdk/visit-note-window/rest-on-repeat.ostf
python examples/sdk/visit-note-window/read.py examples/sdk/visit-note-window/rest-on-repeat.ostf
~~~

[Score](../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [API](../../read/ja/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

<a id="format-exchange"></a>

## MIDI 2.0・DAWproject・MusicXMLとの受け渡し

<a id="exchange-midi2"></a>

### MIDI 2.0とOSTFの相互変換

![MIDI 2.0とOSTFの相互変換](../../images/structure/ja/exchange-midi2.svg)

OSTF 6.0のCoreは、クリップ・ノート・演奏順を持つ曲のJSONです。MIDI 2.0のChannel Voiceメッセージは、音を鳴らす操作をUMPで伝えます。MIDI Clip FileはUMPに時刻情報を付けて保存する経路です。ここで示すのは変換器の設計案です。

| OSTFから出す | MIDI 2.0から取り込む |
|---|---|
| クリップ開始＋ノートの相対位置でNote On、さらに長さを足してNote Off。反復を演奏として出す場合は有限のVisit順で展開。 | Group・Channel・ピッチとイベント順で開始と終了を組にし、選んだPPQへ換算。重なる同音や終端のない音は黙って割り当てず診断する。クリップの区切りやIDは取り込み方針で作る。 |
| OSTFのバスをホスト設定でGroup／Channelへ割り当てる。7ビットのベロシティをMIDI Associationの変換規則で16ビットに換算。 | 16ビットのベロシティをCoreの範囲に縮約し、元の精度や再構成できない情報を報告。必要なら入力UMPも別素材として保持。 |
| CC・チャンネル圧・ピッチベンド等は対象メッセージと分解能を対応付ける。ライブの受け側が使えるプロトコル・機能を確認する。 | Coreで表せないノート属性、32ビット値、対応付けのないノート単位制御を記録。元の曲のセクション、歌詞とノートのID関係、DAWのミックス設定はメッセージだけから復元できない。 |

[MIDI Association · UMP / MIDI 2.0](https://midi.org/midi-2-0-protocol) · [Bit scaling](https://midi.org/midi-2-0-bit-scaling-and-resolution) · [MIDI Clip File / Profiles](https://midi.org/the-state-of-midi-2-0-high-resolution-performance-and-the-rise-of-profiles-update-feb-2026)

<a id="exchange-expression"></a>

### 演奏指示・歌唱表現をMIDIや音声に反映する

![演奏指示・歌唱表現をMIDIや音声に反映する](../../images/structure/ja/exchange-expression.svg)

変換器は先に演奏順、声部、対象ノートを確定します。たとえば「弱く入る」はノート開始時のベロシティに、ノートを鳴らしたまま強める意図は、受け側がその用途で解釈するCCやノート単位のコントローラーに割り当てる案です。元データに明示値があればその値を保存し、記号から生成した値を別の変換結果として記録します。

歌唱ピッチ曲線の −50 セントをノート単位のピッチへ変換する場合、音源の対応・レンジ・時刻・補間を確認します。発音、息継ぎ、声質や歌唱技法は、対象音源に共通の解釈が確認できる項目だけを割り当てます。音素と表現を受け取れる歌唱エンジンに渡してWAVを生成する経路もあります。似た名前のCCやパラメーターへの自動読み替えは変換として認めず、未対応項目を元ID付きで報告する設計です。

<a id="exchange-dawproject"></a>

### OSTFPからDAWprojectへ

![OSTFPからDAWprojectへ](../../images/structure/ja/exchange-dawproject.svg)

変換器はManifestを開き、CoreとProduction Sessionを結びます。CoreのトラックID、制作チャンネルのID、デバイスのIDを対応表にして参照を書き換えます。曲上の配置はtick ÷ PPQで四分音符単位に換算し、録音の切り出しは元のサンプルレートでframeから時間に換算します。DAWprojectの時間単位とクリップ内の時刻原点を項目ごとに確認します。

| OSTFPの元データ | DAWprojectへの配置案 |
|---|---|
| `tracks[]`、`clips[]`、`notes[]` | TrackとArrangement上のClip／Notes |
| `audioRegions[]` とWAV | オーディオClip、Audio、素材参照。クリップ位置と原音オフセットを個別に変換 |
| `channels[]`、センド、`automation[]` | Channel、ルーティング、送信先、制御点。受け側で解釈できる範囲を報告 |
| デバイスIDと状態素材 | 対応する形式と状態の正確な対応が確認できた場合にデバイスとStateへ配置 |

ZIP内の `project.xml` を公開XSDで検査し、受け側DAWで開き直してノート位置、原音の切り出し、センド、音源状態を照合します。OSTF独自の声部への発音指定やVisit等、変換先に対応がない情報は原本に保持します。SDKの変換器・DAWでの再オープンは未検証です。

[DAWproject format](https://github.com/bitwig/dawproject) · [Project.xsd](https://github.com/bitwig/dawproject/blob/main/Project.xsd)

<a id="exchange-musicxml"></a>

### OSTFからMusicXMLへ

![OSTFからMusicXMLへ](../../images/structure/ja/exchange-musicxml.svg)

OSTF Notationには楽譜のパート・段・声部・小節や、音符・休符、実音と記譜音の区別があります。MusicXMLへの出力では `parts`・`measures`・`events` を `part`・`measure`・`note` に対応付け、小節内の有理数の時価から `divisions` と `duration` を選びます。たとえば四分音符の1/3を `divisions=3` なら `duration=1` で表せます。タイ、連符、歌詞の継続は関連付けをたどって出力します。Coreのみから作る場合は、異名同音の綴り・声部・タイや連符の推定方針を指定します。

取り込み時はMusicXMLの原本を保持し、変換できた意図と元のまま保持した項目をInterchangeで区別します。未解決の反復や未対応のレイアウトを報告し、変換後に編集した場合は元ファイルへの完全な復元を前提としません。既存の対応規則に基づく説明であり、SDKの変換器は未検証です。

[MusicXML 4.0 · Notation basics](https://www.w3.org/2021/06/musicxml40/tutorial/notation-basics/)

<a id="exchange-notation-control"></a>

### 強弱・テンポ・反復記号はグローバルトラックに置く？

![強弱・テンポ・反復記号はグローバルトラックに置く？](../../images/structure/ja/exchange-notation-control.svg)

テンポと全体の演奏順はDAWのグローバルレーンに表示できます。強弱は曲全体だけでなく、パート・段・声部・ノートに局所的に付けられます。現行形式にはNotationの `marks`、`spans`、`navigation` と、再生側のCore `timeline`、`performancePlans` があり、新しいグローバルトラックを追加する必要はありません。

| 原本の記号 | 保持する記譜 | 再生用に確定する例 |
|---|---|---|
| p、f、クレッシェンド | `marks[].kind: dynamic` と `spans[].kind: hairpin`。MusicXMLの `dynamics`・`wedge` に対応 | 対象パートの強弱曲線。個別値がなければ変換方針とともに決める |
| 付点四分音符＝90 | `marks[].tempo` に拍単位と付点、音符あたりの回数。MusicXMLの `metronome` に対応 | 四分音符換算で135 BPM。明示された再生テンポはそちらを使用 |
| 反復線、1・2番括弧 | `navigation[]` の `repeat-start`、`repeat-end`、`ending`。MusicXMLの `repeat`・`ending` に対応 | 対応が解決できたら有限のVisit列へ。未解決の移動は診断 |

**改善案。** 現行の保存形式を使い、まず上の3種類で「印刷する記号」「明示済みの再生値」「アダプターが補った再生値」を突き合わせる相互変換プロファイルを作ります。既存ファイル・スキーマはそのままで、公開SDKへの変換器追加は別工程です。初期の合格条件は、パート限定のクレッシェンドを他声部へ適用しないこと、付点四分音符＝90の表示と135 BPMの再生値を併存できること、反復の各回が有限のVisit列と一致することです。対応が不明な記号は原本に残し、再生への反映を未解決として報告します。

3小節の例で、フルートだけのクレッシェンド、1・2番括弧、記譜と再生テンポの対応を確認できます。再生値に108 BPMを明示した場合も、楽譜上は付点四分音符＝90を表示します。 [MusicXMLサンプルと再生の図解](../../../examples/sdk/musicxml-playback/README.md)

参照ツールで、冒頭の再生テンポにどの指示を採用したかを確認できます。 [冒頭テンポの読み取り手順と診断一覧](../../../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

適用プレビューで、既存のCoreに再利用できる値、追加できる項目、競合する値を確認できます。 [テンポ取り込みの適用プレビュー](../../../examples/sdk/musicxml-playback/README.md#tempo-import-preview)

プレビュー後に2つの元ファイルが変わっていないことを確認して、単体Coreの候補を生成できます。 [Core候補の生成と再読込](../../../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

参照ホストの例では、別の編集者が保存した曲名を保持しながらテンポを取り込み、Undo・Redoで保存状態を復元します。 [条件付き保存とUndoの図解](../../../examples/sdk/musicxml-playback/README.md#tempo-import-save)

ローカル素材と静的ルーティングを含むOSTFPでは、テンポの取り込みでどのファイルの参照が変わるかを事前に確認できます。 [OSTFP候補と参照更新の図解](../../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

OSTFPの参照例では、Manifestの編集との保存競合を検出し、Undo・Redoの後も同じWAVとルーティングを読み込めます。 [OSTFPの保存と復元の図解](../../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

録音リージョンは、テンポを遅くすると秒で見た開始位置が後ろに移ります。同じWAVの同じフレームを参照する例で、その違いを確認できます。 [録音リージョンとテンポの図解](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo)

テンポを適用する前に、録音の秒位置、読み出しの終端、末尾の無音時間をレポートで比較できます。 [録音を含むテンポ変更の事前確認](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

複数の録音をまとめて確認し、再生位置と参照先のWAVを全件分記録できます。 [複数録音の確認と再検証](../../../examples/sdk/musicxml-playback/README.md#multiple-recordings-acceptance)

テンポの保存とUndoで、DAWが保存したOSTFPとチャンネル別の出音を検証できます。 [DAWの保存と出音の検証](../../../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

録音のタイミングを確認した記録から、元のtickとフレーム範囲を保持したOSTFP候補を生成できます。 [確認済みテンポの候補生成](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate) · [保存とUndoを両ホストで照合](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

[MusicXML · Wedge](https://www.w3.org/2021/06/musicxml40/musicxml-reference/examples/wedge-element/) · [MusicXML · Sound](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/sound/)

<a id="exchange-plugin-state"></a>

### サードパーティ製プラグインの状態を再現する

![サードパーティ製プラグインの状態を再現する](../../images/structure/ja/exchange-plugin-state.svg)

Production Sessionのチャンネルは `deviceIds[]` に処理順を保存します。デバイスは `plugin.format`、`plugin.pluginId` と任意の版情報で音源・エフェクトを識別します。`stateAssetId` はProductionの状態素材を指し、Manifestの `productionAsset` 束縛からOSTFP内の実バイトにたどれます。設定のバイト列に加え、デバイスID・パラメーターIDを参照するオートメーション、バイパス、ルーティングも保存します。

開き直すときは状態ファイルの同一性を照合し、対応するプラグイン・版・依存素材を確認して、状態をプラグインの対応する方法で渡します。使えない場合は `onUnavailable` を確認して元の状態を保持します。明示的に選択したPortable DSPや保存済みレンダーが利用可能な場合は、それぞれの適用条件に従います。同じ状態ファイルを保持したことと、同じ音を得られたことの確認には、それぞれバイト照合とレンダリング検証が必要です。

<a id="vocal-arrangement"></a>

## メロディー・コーラス・歌詞・歌唱表現を一緒に見る

![メロディー・コーラス・歌詞・歌唱表現を一緒に見る](../../images/structure/ja/vocal-data-lanes.svg)

図は、主旋律がD4とF4で「Sa」を伸ばし、コーラスの別声部がA3とC4を歌う例です。文字「Sa」を表示しながら、子音の [s] はノートの頭より前に発音できます。

| 保存する層 | JSONでの対応 |
|---|---|
| メロディー | `tracks[].clips[].notes[]` に音高・開始・長さ。`song.primaryMelodyTrackId` で主旋律を示す。 |
| コーラス | 各声部のノートと `lyrics.voices[]` を保存。`kind: "chorus"` の Special Track は `memberTrackIds` で Vocal 宣言をまとめる。各 Vocal 宣言は `voiceId` で声部を指す。 |
| 表示歌詞 | `lyrics.units[].text` に文字。`lyrics.alignments[]` の `voiceId`、`unitIds`、`noteIds` で「誰が何をどの音で歌うか」を結ぶ。1単位を複数ノートで歌える。 |
| 発音歌詞 | `lyrics.units[].pronunciation` に読み、`phonetics` にIPAなどの音素表記。 `phonemeEvents[]` で音素の開始・長さ・表記体系を指定。 |
| 歌唱表現 | クリップ内の `vocalPerformances[]` を `voiceId` で声部へ結ぶ。任意の `noteIds` で対象ノートを絞る。発音や曲線の時刻はクリップ起点のtick。 |

<a id="vocal-expression-controls"></a>

## どんな歌い方を指定できる？

![どんな歌い方を指定できる？](../../images/structure/ja/vocal-expression-controls.svg)

| 歌い方 | OSTFが記録するもの |
|---|---|
| しゃくり上げる、語尾を揺らす | `pitchCurves[]` にノートの基準音からのずれをセントで記録。−50 → 0なら半音の半分だけ低い位置から立ち上げる。 |
| だんだん強く、息っぽく歌う | `expressionCurves[]` に強弱（`dynamics`）、息っぽさ（`breathiness`）、張り（`tension`）、明るさ（`brightness`）、有声性（`voicing`）の曲線を個別に記録。どれも0～1の表現意図で、ミキサーのdBとは別。 |
| 裏声・ささやき・がなりで歌う | `techniques[]` に技法・区間・任意の強さ・対象ノートを記録。ほかに、しゃくり、フォール、ビブラート、ポルタメント、レガート、スタッカート、アクセント、ハミング、ラップ、メリスマを指定できる。 |
| フレーズ前に息を吸う | `breathEvents[]` に吸う息／吐く息の開始・長さ・任意の強さを記録。息っぽい声質を指定する曲線とは別に扱う。 |
| 言語や発声方法を伝える | `vocalProfile` に言語、歌う・ラップ・話す・ハミングの区別、声質の説明を置く。 |

SDKの実例ではノートと歌詞の対応や子音・母音の時刻を読み取れます。これらの記録から歌声を生成するのは対応する歌唱エンジンです。

[lyric-window](#lyric-window) · [phoneme-window](#phoneme-window)

<a id="vocal-editor-exchange"></a>

## Synthesizer V・VOCALOIDへの受け渡し設計

![Synthesizer V・VOCALOIDへの受け渡し設計](../../images/structure/ja/vocal-editor-exchange.svg)

ここで示すのは変換アダプターの設計です。現行SDKで確認済みの範囲は、ノート・歌詞の対応・音素イベントの読み取りです。製品別プロジェクトの自動生成と実機での往復変換は未検証です。

| 確認する情報 | Synthesizer V Studio 2 Pro | VOCALOID6／7 |
|---|---|---|
| ノート、テンポ、声部 | 標準MIDIのインポート、または公開スクリプトAPIで声部別のTrack／Note Groupを作る案。開始・長さをPPQからblickに換算し、`setOnset`、`setDuration`、`setPitch` に渡す。 | 声部別の標準MIDIをインポート。テンポ・拍子の読み込み設定と歌唱トラック種別を確認。 |
| 表示歌詞・発音 | `setLyrics` で文字、移行先の言語・音素セットに対応するものを `setPhonemes` で指定。時刻と長さは別途確認。 | MIDIの歌詞と文字コードを確認し、対応するボイスバンクで発音記号・発音時刻を調整。Coreの音素イベントを移すには別の対応付けが必要。 |
| ピッチ・強弱・技法 | 公開パラメーターに単位・範囲・補間が合う曲線を渡す案。曲線に含めたビブラートを技法でも重ねない。 | エディターでピッチ・ビブラート・強弱を確認。音源やトラック種別による差を照合する。 |
| 編集用ファイル | エディターから `.svp` に保存。 | 6は `.vpr`、7は `.vprx` に保存。対応版の `.vsqx` は製品側のインポート形式。 |

変換ではノートの開始と終了を換算し、移行先の丸めを記録します。複数音をまたぐ歌詞は継続音として扱います。声部・ノート・歌詞の元IDを残し、先行子音、コーラス、文字コード、曲線・技法の欠落を確認して試聴します。対応しない音素・曲線・技法はID付きで報告し、元のOSTFを編集用ファイルやWAVと一緒に保存します。

[Synthesizer V Studio 2 Pro](https://sv2.docs.dreamtonics.com/en/project) · [Dreamtonics Note API](https://resource.dreamtonics.com/scripting/Note.html) · [VOCALOID6](https://rsc-net.vocaloid.com/assets/pdf_files/bb/VOCALOID_Reference_Manual_ENG.pdf#page=15) · [VOCALOID7](https://rsc-net.vocaloid.com/assets/pdf_files/cc/VOCALOID_Reference_Manual_ENG.pdf#page=15)

<a id="lyric-window"></a>

## 選んだ区間のノートと歌詞を読む

歌唱エディターでサビを開き、どの音をひとつの音節で歌うか表示できます。この例ではD4からF4まで「Ah」を伸ばし、次のE4には歌詞がありません。

![D4・F4で「Ah」を伸ばし、E4には歌詞を割り当てない例](../../images/api/ja/lyric-window.svg)

4800〜6720 tickを選ぶとF4とE4が返ります。対応グループにはD4とF4の両方が残るため、F4が「Ah」の続きだと表示できます。歌詞の文字列はユニットIDで引きます。ユニット数とノート数は異なる場合があります。

単体Core 6.0.0のバイト列、トラックID、Source Tickでの開始・終了、入力バイト数の上限、探索回数の上限を順に渡します。開始を含み終了を含まない区間に重なるノートは、元の開始・終了位置を保ちます。

```js
const { notes, alignments, unitText } =
  readCoreLyricWindow(score, "lead", 4800, 6720, 65536, 2000);
console.log(notes.map(n => n.id));                  // ["lead.f", "lead.e"]
console.log(unitText[alignments[0].unitIds[0]]);    // "Ah"
```

```python
part = read_core_lyric_window(score, "lead", 4800, 6720, 65536, 2000)
print([n.id for n in part.notes])                  # ['lead.f', 'lead.e']
print(part.unit_text[part.alignments[0].unit_ids[0]])  # Ah
```

この読み取りは元のタイムラインの保存済みCompを使います。Clip Choicesは未対応です。不正な区間、参照先の欠落、上限超過はSDKの診断で区別できます。発音の推定と歌声の生成は歌唱エンジンが担当します。

[chorus.ostf](../../../examples/sdk/lyric-window/chorus.ostf) · [JavaScript / TypeScript](../../../examples/sdk/lyric-window/read.mjs) · [Python](../../../examples/sdk/lyric-window/read.py)

<a id="phoneme-window"></a>

## ノートより先に始まる子音を読む

「Sa」の子音をサビの頭より先に発音する例です。クリップの開始は3840 tick。子音 s は120 tick先行して3720から3880まで続き、母音 a は3880から4440まで続きます。

![ノートより先に始まる子音を読む](../../images/api/ja/phoneme-window.svg)

[3800, 3960) を選ぶと両方の音素が返ります。各行には完全な区間、クリップからの符号付きオフセット、音素の表記体系と記号、歌詞ユニットIDが入り、記録されていればノートID・名前空間・順序も入ります。クリップ開始にオフセットを足した値がスコア上の開始位置です。

```js
const events = readCorePhonemeWindow(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000);
console.log(events.map(e => [e.symbol, e.startTick]));  // [["s", 3720], ["a", 3880]]
```

```python
events = read_core_phoneme_window(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000)
print([(e.symbol, e.start_tick) for e in events])  # [('s', 3720), ('a', 3880)]
```

結果はスコア上の開始順です。同じ開始位置に順序を指定する場合は、全イベントに異なる値が必要です。全件で省略した場合は表示用にファイル内の並びを保ち、発音順は未確定です。歌詞に読み方があっても、音素の時刻を記録していないクリップでは空の一覧が返ります。

[phrase.ostf](../../../examples/sdk/phoneme-window/phrase.ostf) · [JavaScript](../../../examples/sdk/phoneme-window/read.mjs) · [Python](../../../examples/sdk/phoneme-window/read.py)

<a name="midi-messages"></a>

### D4を伸ばしている間のMIDI操作を読む

この例にはSDK 0.7.0候補版またはそれ以降の開発ビルドを使用します。

開発版SDKでは、Coreの指定クリップに記録されたMIDI操作を点で表示できます。CC11はエクスプレッション、チャンネルATはチャンネル全体への圧力、キー別ATには対象のキー番号が入ります。ピッチベンドの中央は8192で、何音分動くかは音源の設定で決まります。

![D4を伸ばしている間のMIDI操作](../../images/api/ja/midi-messages.svg)

図で元のスコアの4800 tick以上、6720 tick未満を選ぶと、CC11の96、チャンネルATの64、D4のキー別ATの80、ベンドの10240が入ります。中央8192に戻す操作は右端の6720 tickにあり、次の区間に入ります。ノートを弾き始めるベロシティは80のままです。

[Core](../../../examples/sdk/score-expression/hold-the-d.ostf) · [JavaScript](../../../examples/sdk/score-expression/read-midi.mjs) · [Python](../../../examples/sdk/score-expression/read-midi.py)
