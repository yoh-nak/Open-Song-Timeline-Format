# コード譜と歌声データを渡す

[![English](../../images/nav/lang-en.svg)](../en/score.md) [![日本語](../../images/nav/lang-ja.svg)](score.md) [![Español](../../images/nav/lang-es.svg)](../es/score.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/score.md)

鍵盤アプリには四小節のコード譜、歌声エディターには音素と音符を結んだScoreを渡します。用途に応じて、下の例を一つ選んでください。

[![セッション・AI](../../images/nav/sessions-ja.svg)](sessions.md) [![音声編集](../../images/nav/audio-ja.svg)](audio.md)

## 目的を選ぶ

- [コード譜だけを配る](#lite)
- [同じ進行を鍵盤とギターで共有する](#harmony)
- [歌詞とノートをボーカルソフトに渡す](#handoff)

<a name="setup"></a>

### サンプルを動かす準備

使用する言語の配布ファイルを作業コピーのルートにダウンロードし、対応するコマンドを実行します。Node.jsは22以降、Pythonは3.11以降の仮想環境を使用します。 [配布ファイル](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

**JavaScript / TypeScript**

```sh
npm install --offline ./ostf-sdk-development-0.1.0.tgz
```

**Python**

```sh
python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
```

例は作業コピーのルートで実行します。JavaScriptの例は `.mjs` として保存します。各章の `ostf-validate` コマンドはPython版の導入後に使用できます。

<a name="lite"></a>

## コード譜だけを配る

リハーサル前に4小節だけ送りたいときは、曲名、拍子、小節数、コードをLiteに書けば、相手は小節ごとのコードを表示できます。

![4小節のAm・F・C・Gが、Coreの0、3840、7680、11520 Tickに並ぶ。](../../images/workflows/lite.svg)

*4小節のAm・F・C・Gが、Coreの0、3840、7680、11520 Tickに並ぶ。*

**実装**　例の `sections[0].chords` を読みます。時刻付きのデータが要るときは `expandLite`／`expand_lite` に展開上限を渡します。Lite 1.0.0の展開先はCore 5.4.0です。6.0への変換は別の明示的な移行操作です。逆変換で表現しきれない内容は損失報告で確認します。

### 試す · JavaScript / Python

```js
import { readFile } from "node:fs/promises";
import { expandLiteBytes } from "ostf-sdk-development";

const bytes = await readFile("examples/sdk/four-bars.ostfl.json");
const { core } = expandLiteBytes(bytes, 65536, 128);
console.log(core.harmony.chords.map(({ start, label }) => [start, label]));
```

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

data = Path("examples/sdk/four-bars.ostfl.json").read_bytes()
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

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json) · [lite-expansion.md](../../../examples/sdk/lite-expansion.md)

<a name="harmony"></a>

## 同じ進行を鍵盤とギターで共有する

同じAmでも、ギターと鍵盤では自然な押さえ方が違います。コードの意味・小節位置を渡すと、各アプリが自分の楽器向けの演奏を組み立てられます。

![左のコード列を共有し、右の音の積み方は演奏側が選ぶ。](../../images/workflows/harmony.svg)

*左のコード列を共有し、右の音の積み方は演奏側が選ぶ。*

**実装**　Coreの `harmony.chords` の `id`、`start`、`duration`、`label` と `ppq`、テンポ・拍子を読みます。セクション境界や明示されたキー・スケールは別に保持します。正確な転回形やリズムも共有したいときは、実音のノートをトラックへ書きます。コード名から特定のボイシングを推定して固定しません。

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json)

<a name="handoff"></a>

## 歌詞とノートをボーカルソフトに渡す

サンプルでは2小節目から「あ・い・う」を歌います。発音エディターは、各母音に対応する音符とIPAの音素を読み込めます。

![歌詞単位u1と音符n1をIDで結ぶ。音符の時刻はクリップ開始位置からの相対値。](../../images/workflows/handoff.svg)

*歌詞単位u1と音符n1をIDで結ぶ。音符の時刻はクリップ開始位置からの相対値。*

**実装**　`openProject`／`open_project` でScoreを開き、`lyrics.alignments` の `unitIds` と `noteIds` をそれぞれ解決します。`voiceId` がある場合は声部のトラックと歌詞文書も照合します。入力先には歌詞・音素体系・MIDI音高・長さ・曲頭からの時刻を渡します。複数音にまたがる歌詞を配列の添字で1対1に変換するとメリスマが失われます。

### 試す · Python

```python
import json
from pathlib import Path
from ostf_sdk import inspect_native_core_candidate

source = Path("examples/sdk/three-vowels.ostf").read_bytes()
handle = inspect_native_core_candidate(source, 65536)
score = json.loads(handle.original.copy_bytes())
units = {u["id"]: u for u in score["lyrics"]["units"]}
notes = {n["id"]: (clip["start"] + n["start"], n["duration"], n["pitch"])
         for track in score["tracks"] for clip in track["clips"] for n in clip["notes"]}
for link in score["lyrics"]["alignments"]:
    print([units[u]["phonetics"][0]["symbols"] for u in link["unitIds"]],
          [notes[n] for n in link["noteIds"]])
```

先頭の出力は母音 `a`、曲頭から3840 Tick、長さ960 Tick、MIDI音高60です。これは受け渡し用の抽出例です。

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf)

## 関連資料

[![API 索引](../../images/nav/api-ja.svg)](../../../sdk/API_REFERENCE.md) [![ダウンロード](../../images/nav/download-ja.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
