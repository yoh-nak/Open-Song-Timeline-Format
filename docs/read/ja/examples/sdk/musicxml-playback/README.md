<a id="musicxml-notation-and-playback-fixture"></a>
# MusicXMLの記譜と再生を確認するサンプル

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/musicxml-playback/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/musicxml-playback/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/musicxml-playback/README.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../examples/sdk/musicxml-playback/README.md)



[MusicXMLと記譜・再生のガイド](../../../../../guides/ja/score.md#exchange-notation-control)

[2つのエンディング](../../../../../../examples/sdk/musicxml-playback/two-endings.musicxml)はフルートとチェロのための3小節のMusicXML 4.0楽譜です。[期待結果](../../../../../../examples/sdk/musicxml-playback/expected.json)には、読み込み時に保持すべき情報を記録しています。元の楽譜と合わせて参照してください。

```mermaid
flowchart LR
    T["Dotted quarter = 90"] --> M["Notation mark: quarter, one dot, 90"]
    T --> Q["Calculated: 90 × 3/2 = 135"]
    S["MusicXML sound tempo = 135"] --> B["Core playback: 135 quarter-note BPM"]
    H["Flute wedge: first beat only"] --> N["Notation span: flute, staff 1, voice 1"]
    N --> A["Playback intensity pending a mapping"]
    R["Written measures: common bar, 1st ending, 2nd ending"] --> V["Core Visits: 1 → 2 → 1 → 3"]
```

| MusicXMLの入力 | 確認するOSTFへの対応 |
| --- | --- |
| `metronome` と `sound tempo` | 表示上の拍を `notation.marks[].tempo` に保持します。明示的な再生テンポを `timeline.tempoChanges[].bpm` に使います。4分音符基準への換算は別途記録します。 |
| フルートの `wedge` の開始と終了 | 声部・譜表のアンカー付きで `notation.spans[]` に保持します。チェロは範囲外です。両端の値と対象が決まるまで、再生の強さは未確定です。 |
| `repeat` と番号付きの `ending` | 開いたままの2番括弧も含め、楽譜上の小節線を `notation.navigation[]` に保持します。展開した演奏順は `performancePlans[].visits[]` で表し、各Visitの元の位置を保持します。 |

検証器はメモリ上の2つの変化例も実行します。3例とも楽譜の付点4分音符＝90を保持し、4分音符基準では135 BPMになります。対応案では正の `sound tempo` があれば優先し、なければ表示テンポから換算します。

| MusicXMLの再生指示 | 選択する4分音符BPM | 2/4拍子の第1小節 |
| --- | ---: | ---: |
| `sound tempo="135"` | 135 | 8/9 s |
| `sound tempo="108"` | 108 | 10/9 s |
| `sound` 要素なし | 135 | 8/9秒 |

リポジトリのPython SDKをインストールしてから実行します。

```sh
python examples/sdk/musicxml-playback/check.py
```

検証ツールは、この例のXMLを作成時の期待値と比較します。読み取った再生順からCoreの再生プランを組み、ノートの発音位置も照合します。一般的なインポート、書き出し、再生レンダリングは今後の実装対象です。 [W3C MusicXML 4.0リファレンス](https://www.w3.org/2021/06/musicxml40/musicxml-reference/)

<a id="repeat-order-reader"></a>

<a id="inspect-the-playback-order-of-written-measures"></a>
## 書かれた小節の再生順を確認する

MusicXML 4.0のスコアを繰り返しリーダーで読みます。この例には導入、共通の1小節、それぞれ2小節の第1・第2括弧、結びの小節があります。

```sh
python examples/sdk/musicxml-playback/read_repeat_order.py examples/sdk/musicxml-playback/repeat-order.musicxml
```

結果は記譜上の小節番号を保持し、再生順を0、1、2、3、1、4、5、6と返します。繰り返すのは共通小節だけです。繰り返しのないスコア、開始と終了が明示された繰り返し1組、連続する第1・第2括弧を扱います。括弧なしの繰り返しは既定で2回とし、終端の反復記号に1〜16回の指定があれば読み取ります。小節の通過数は4,096までです。すべてのパートで小節番号と再生指示が一致している必要があります。

入れ子や暗黙の繰り返し、ジャンプ、パート間の不一致、対応範囲外の括弧は診断します。通過順は括弧番号で判断します。公開済みの two-endings.musicxml には第1括弧の終端にある反復記号に times が書かれています。検証では、作業用のコピーからこの属性を除いたうえで再生順を取得し、既存のCore Visit再生APIで照合します。 [MusicXMLの繰り返し記号](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/repeat/) · [MusicXMLの第1・第2括弧](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/ending/)

<a id="repeat-order-core-visits"></a>

<a id="derive-core-visit-source-ranges"></a>
### Core Visitの元tick範囲を求める

```sh
python examples/sdk/musicxml-playback/read_repeat_order.py examples/sdk/musicxml-playback/repeat-order.musicxml --ppq 480
```

PPQ 480では、小節1の2回目の通過も開始tick 480、長さ480 tickの元範囲を指します。この例での再生開始位置は1920 tickです。結果には小節ごとの元範囲、元スコアと再生順の合計tick数、CoreのorderedFinite Performance Plan候補が加わります。同じ元の時間軸を持つCoreスコアで候補を使います。

MusicXMLのdivisionsとdurationを用いて正確に計算します。ノート、休符、forwardでカーソルが進み、backupで戻ります。最も先まで到達した位置を小節の長さとします。和音の追加音と装飾音は記譜上の長さを加えません。小節の境界ではdivisionsを変更できます。全パートの小節範囲が一致し、選んだPPQで各範囲を整数tickとして表せる必要があります。独立した小節線、小節途中でのdivisions変更、整数tickにならない長さは診断します。 [MusicXMLのduration](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/duration/) · [MusicXMLのdivisions](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/divisions/)

<a id="repeat-order-core-stage"></a>

<a id="preview-and-stage-a-repeat-in-an-existing-core-score"></a>
### 既存Coreの繰り返しをプレビューして候補を作る

MusicXMLの記譜順に、小節を安定したNotation小節IDとCoreタイムラインのセクションIDに対応付けます。プレビューは3者の長さとCoreのtick上のセクション開始位置を照合します。この例の取り込み範囲は480 tickの前奏の後から始まります。各VisitはCore上の絶対tick範囲を参照します。

```sh
python examples/sdk/musicxml-playback/stage_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml examples/sdk/musicxml-playback/repeat-target.ostf examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml > repeat-preview.json
python examples/sdk/musicxml-playback/stage_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml examples/sdk/musicxml-playback/repeat-target.ostf examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml --accept-preview repeat-preview.json > repeat-candidate.ostf
```

候補を作る前に小節範囲、Visit、追加か再利用かを確認します。候補の生成時は3つの入力のダイジェストを照合し、プレビューを再計算します。承認済みのPerformance Planを追加するか、同一のプランを再利用します。候補を開き直し、SDKでVisitの経路を読めることを確認します。候補は標準出力に書き出されます。入力スコアを保持するには別の出力先を指定します。 [小節の対応表](../../../../../../examples/sdk/musicxml-playback/repeat-measure-map.json) · [対象Coreスコア](../../../../../../examples/sdk/musicxml-playback/repeat-target.ostf)

参考コマンドは単体Core用のPython Conversion APIを呼び出します。プレビューとConversionResultは、参考コマンドを実行しなくてもアプリから利用できます。 [Python API契約](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

TypeScriptとJavaScriptのConversionでも単体Coreの反復を確認し、保存候補を作れます。例のディレクトリで３ファイルをバイト列として読み込み、確認したプレビューを候補作成時に渡します。候補はメモリ上で返り、保存は呼び出し側が行います。 [TypeScriptの反復取り込みリファレンス](../../../sdk/reference/typescript/migrate.md#previewmusicxmlrepeat)

```javascript
import { readFile } from "node:fs/promises";
import { previewMusicXmlRepeat, stageMusicXmlRepeat } from "ostf-sdk-development/conversion";

const [xml, score, mapping] = await Promise.all(
  ["repeat-order.musicxml", "repeat-target.ostf", "repeat-measure-map.json"].map(path => readFile(path)),
);
const planId = "from-musicxml";
const accepted = await previewMusicXmlRepeat(xml, score, mapping, { planId });
const result = await stageMusicXmlRepeat(xml, score, mapping, { planId, accepted });
console.log(result.status, accepted.performanceDurationTicks);
```

反復記号の装飾や1番括弧の表示文字などは、元のパート・小節・小節線上の位置とともに報告されます。Performance Planには再生順が入ります。単体CoreとOSTFPの両方で、該当する診断があれば既定では候補を返しません。診断を確認して `allow_omissions=True` を渡すと、部分変換候補と、同じ診断を含む損失報告を受け取れます。 [MusicXMLの繰り返し記号](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/repeat/) · [MusicXMLの第1・第2括弧](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/ending/)

<a id="repeat-order-ostfp-stage"></a>

<a id="stage-a-repeat-in-an-ostfp-project"></a>
### OSTFPプロジェクトに繰り返しを追加する候補を作る

[API契約](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

OSTFP内のCoreスコアに同じ小節対応表を使います。プレビューは変更するメンバーとアーカイブのダイジェストを示します。ルーティング専用Productionがある場合はManifestとProductionのScoreダイジェストを更新し、束縛済み音声を元のバイト列で保持します。ほかの付随文書や時間依存のProductionは個別の確認が必要です。

静的ルーティングでは、TypeScriptとJavaScriptのConversion APIはPythonと同じプレビューと候補ZIPを返します。3つの入力をバイト列として読み込み、変更対象のメンバーを確認してから候補を保存します。

```js
import { readFile } from "node:fs/promises";
import { previewMusicXmlOstfpRepeat, stageMusicXmlOstfpRepeat } from "ostf-sdk-development/conversion";

const xml = await readFile("repeat-order.musicxml");
const project = await readFile("your-project.ostfp");
const map = await readFile("repeat-measure-map.json");
const planId = "from-musicxml";
const accepted = await previewMusicXmlOstfpRepeat(xml, project, map, { planId });
console.log(accepted.changedMembers, accepted.plan.visits);
// In an app, confirm the preview before staging.
const result = await stageMusicXmlOstfpRepeat(xml, project, map, { planId, accepted });
```

```sh
python examples/sdk/musicxml-playback/stage_ostfp_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml your-project.ostfp examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml > repeat-package-preview.json
python examples/sdk/musicxml-playback/stage_ostfp_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml your-project.ostfp examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml --accept-preview repeat-package-preview.json > repeat-candidate.ostfp
```

プレビュー後にXMLや小節対応が変わると、ステージングは変更された入力を報告し、候補を返しません。配布検証ではPythonのwheelを使ってCoreとOSTFPの候補を作ります。インストールしたJavaScript SDKで両方を開き、反復時のノート順、WAVのバイト列、更新後のパッケージのダイジェストを照合します。

候補の生成時には、プロジェクトを開く前に元のアーカイブのダイジェストも照合します。アーカイブが変わった場合や、プレビューにJSONで表せない値がある場合は、診断を返し、候補は作成しません。承認した演奏順プランがすでにあれば、元のアーカイブのバイト列をそのまま返します。

ネイティブ再生のPCM WAV録音を含むプロジェクトでは、 `reviewRecordings: true` をJavaScriptの両方の呼び出しで指定します。Pythonでは `--review-recordings` を両方のPythonコマンドで指定します。プレビューにはソースフレーム範囲、理想フレーム位置、Visitがフレーム範囲の末端に達するかどうかが含まれます。候補作成時に録音レビューを再計算し、確認済みのプレビューとの一致を検査します。Fit再生、フェード、ピッチ方針、Comp、オートメーションは対象外です。

この録音例では、2つのVisitが同じソース区間とWAVフレームを参照します。演奏位置を見ると、それぞれの回がいつ再生されるか分かります。

| Visit | ソースtick | 演奏tick | WAVの理想フレーム位置 |
| --- | --- | --- | --- |
| 初回 | 960–1440 | 480–960 | 4000–8000 |
| 反復後 | 960–1440 | 1920–2400 | 4000–8000 |

<a id="initial-tempo-reader"></a>

<a id="inspect-the-initial-tempo-before-importing"></a>
## 読み込み前に先頭のテンポを確認する

Pythonの参照リーダーはSource Tick 0のテンポを抽出し、結果の元になったMusicXMLの指示を示します。Python 3.11以降とOSTFのPython SDKをインストールして実行します。

```sh
python examples/sdk/musicxml-playback/read_initial_tempo.py examples/sdk/musicxml-playback/two-endings.musicxml
python examples/sdk/musicxml-playback/test_initial_tempo.py
```

JSON結果にはパート、小節番号、小節内の子要素の1始まりの位置が入ります。`printedMark` は拍の単位、付点、元の10進表記を、`soundQuarterBpm` は明示的な再生テンポを保持します。`quarterBpmFromPrintedMark` と `selectedQuarterBpm` は `"135"` や `"865/8"` のような正確な有理数文字列です。`selectedFrom` は `sound` とメトロノーム換算のどちらを使ったかを記録します。呼び出し側は元XMLを保管し、後でNotationとCoreに割り当てられます。

対象は非圧縮、名前空間なし、UTF-8、1 MiB以下で、DTDや実体宣言を含まないMusicXML 4.0 `score-partwise` です。最初のパートの第1小節でノート、backup、forwardより前にあるテンポ指示1つに対応します。1つの `sound tempo`、表示される `metronome` 1つ、または両方を含められます。拍単位は全・2分・4分・8分・16分音符で、付点は0〜3個です。テンポは32文字以内の正の10進表記です。「Allegro」などの語は元XMLに残ります。レイアウト、残りの楽譜、完全なスキーマ検証は抽出範囲外です。

| 診断 | 該当する条件 |
| --- | --- |
| `input-limit`, `input-read` | 入力が上限を超えているか、ファイルを読み込めません。 |
| `unsupported-document`, `invalid-xml` | 文字コード、ルート、バージョン、宣言が対象外か、XMLの解析に失敗しました。 |
| `tempo-absent` | メトロノーム記号も明示的な再生テンポもありません。 |
| `tempo-outside-scope` | 別の位置にテンポがあるか、指示にオフセット、声部、譜表、周回が指定されています。小節直下の `sound` も対象外です。 |
| `tempo-multiple` | 開始テンポの指示が競合しているか、先頭の指示に同じ種類の宣言が複数あります。 |
| `invalid-location` | テンポの位置にパートIDか小節番号がありません。 |
| `unsupported-metronome`, `unsupported-sound-tempo` | テンポを適用できません。範囲指定、拍の等価変換、一時停止を表す `sound tempo="0"` などが該当します。 |

失敗時は終了コード2で標準エラーにJSON診断を出します。リーダーはテンポ1件の参考情報を返し、プロジェクトの書き込みは後続アダプターが担当します。[MusicXML direction](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/direction/) · [Metronome](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/metronome/) · [Sound](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/sound/)

<a id="tempo-placement"></a>

<a id="see-where-the-two-values-live-in-core"></a>
## Coreのどこに2つの値を置くか

[テンポ配置のスコア](../../../../../../examples/sdk/musicxml-playback/tempo-placement.ostf)は、明示的に108.125 BPMを指定した場合のCoreの例です。検証器は参照リーダーの結果と比較し、Python SDKで開きます。

| 用途 | スコアの参照先 | 値 |
| --- | --- | --- |
| ソースの起点の再生テンポ | `timeline.tempoChanges[0]` | `at: 0`、`bpm: 108.125`（正確には865/8） |
| 表示する拍と速さ | `notation.marks[0].tempo` | 付点4分音符、毎分90 |
| 楽譜上の位置 | `notation.marks[0].anchor` | `opening-measure` の開始、4分音符基準のオフセット0/1 |

```sh
python examples/sdk/musicxml-playback/check_tempo_placement.py
```

参照リーダーのレポートにはMusicXML内の位置と108.125 BPMを選んだ理由が入り、Coreの例には2つの保存先が入っています。

<a id="tempo-import-preview"></a>

<a id="preview-an-import-into-an-existing-score"></a>
## 既存スコアへの取り込みをプレビューする

プレビューでは `direction-element-not-imported` の診断を表示します。対象は `direction-type` 内の、選択した冒頭テンポと同じ指示にある要素です。たとえば `words` あるいは `dynamics`。パート、小節、およびXML内で1から数えた子要素の位置を示します。テンポ候補にはこれらの要素を反映せず、元のMusicXMLに保持します。候補の作成時には同じSHA-256を要求するため、アプリは取り込み元のファイルと診断を対応付けられます。診断の対象は選択した指示です。

プレビューは `sound-content-not-imported` を、選択したディレクション内の `sound` 要素に再生の強弱やダンパーペダルなどの指示がある場合に表示します。診断位置は `sound` 要素そのものを指し、 `typeChild: 0`になります。厳密変換では候補を返しません。省略を許可すると、同じ診断とともにテンポの部分変換候補を返します。

プレビューは `metronome-content-not-imported` を対象の記号の位置に報告します。括弧や、 `per-minute`の書体指定などが対象です。既定では候補を返さず、省略を許可すると数値テンポと基本の記号を含む部分変換を返します。既定値の `parentheses="no"` そして、 `print-object="yes"` は基本の記号を保つため、その指定だけでは損失は報告されません。 [MusicXMLのmetronome属性](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/metronome/) · [MusicXMLのper-minute属性](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/per-minute/)

Pythonのプレビューに元のMusicXMLと取り込み先のCore 6.0.0を渡します。元に表示テンポがある場合は、Notationで対応する冒頭小節のIDを指定します。記号を追加する場合は未使用のNotation IDを渡します。

```sh
python examples/sdk/musicxml-playback/plan_initial_tempo.py examples/sdk/musicxml-playback/two-endings.musicxml examples/sdk/musicxml-playback/tempo-placement.ostf --measure-id opening-measure --mark-id imported-tempo
python examples/sdk/musicxml-playback/test_tempo_plan.py
```

最初のコマンドは、元が135 BPMを要求し、取り込み先のtick 0にはすでに108.125 BPMがある競合例です。終了コード2で標準エラーに `playback-conflict` のJSONを出します。試験では、テンポが一致したときの再利用と追加も確認します。

```mermaid
flowchart LR
    X["MusicXML: playback value and printed mark"] --> P["Preview reads the two values"]
    C["Existing Core: tick 0 and mapped measure ID"] --> P
    P --> N["Missing → propose insertion"]
    P --> S["Equivalent → reuse"]
    P --> F["Different or ambiguous → diagnose"]
```

| 保存先 | 提案する処理 |
| --- | --- |
| tick 0のCore | 同じBPMが1件なら再利用し、なければ追加します。BPMが異なるかtick 0のイベントが複数あれば診断します。後続のテンポは変更範囲外です。 |
| 対応先の冒頭小節のNotation | 同じ小節内位置アンカーを持つ、対象範囲指定のない同等の表示記号が1件なら再利用します。異なる記号、範囲付き、イベントに結び付く開始記号は診断します。冒頭にテンポ記号がなければ、指定の未使用IDで追加します。 |
| 再生テンポだけのMusicXML | Coreのテンポだけを計画し、Notationは更新対象から外します。 |

呼び出し側が小節の対応関係を指定します。プレビューはそのIDと、パートの先頭小節であることを確認します。パート名、小節のラベル、配列上の順番からIDを推定しません。元資料の出典を保持し、両入力のSHA-256と候補値の正確な10進文字列を出力します。JSONは計画です。スコアの再読込や挿入のシミュレーションは別の検証で行います。このコマンドは元ファイルや差し替え用Coreを書き込みません。

<a id="tempo-import-staging"></a>

<a id="generate-and-reopen-a-core-candidate"></a>
## Coreの候補を生成して開き直す

リポジトリからPython SDKを使える状態で候補作成例を実行します。成功したプレビューの `sourceSha256` と `baseSha256`、同じ小節と記号のIDを渡します。候補のUTF-8バイト列が標準出力に出ます。

```sh
python examples/sdk/musicxml-playback/stage_initial_tempo.py SOURCE.musicxml BASE.ostf \
  --source-sha256 SOURCE_SHA256 --base-sha256 BASE_SHA256 \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/test_tempo_stage.py
```

候補作成では両方の元のバイト列を照合し、競合を再検出して不足分だけを挿入します。BPMと表示テンポは正確なJSONの10進表記にし、既存のテンポイベント、記譜内容、無関係なJSONバイトを保持します。両方の値を再利用できれば元のCoreのバイト列をそのまま出力します。

標準出力に書く前にPython SDKで候補を開き直します。元または取り込み先が変わっている場合は `source-changed` または `base-changed` を報告し、終了コード2で標準出力は空になります。候補は単体のCoreスコアです。

Pythonの参照関数 `stage_initial_tempo_result` は候補と `ConversionResult` のレポートを返します。厳密モードでは省略が報告された候補を拒否します。 `allow_omissions=True` を指定すると、同じ省略箇所を記録した部分変換の候補が返ります。完全変換の範囲は冒頭テンポです。レポートには入力XML、編集前のCore、出力CoreのSHA-256とバイト長を記録します。入力の変更やテンポの競合はエラーになります。参照例はインストール済みのPythonパッケージ内の処理を呼び出します。

SDKの配布検査では、インストール済みのPythonパッケージで冒頭テンポの5件の結果を生成します。JavaScriptは同じXMLのバイト列を読み込み、Conversion APIで同じ入力を処理します。プレビュー、除外箇所、結果報告、候補のバイト列を比較します。108.125 BPMを持つ有効なCoreの例では、再生テンポを再利用し、付点四分音符90の速度記号を追加します。スキーマ一式を指定した場合は、この入力と生成したCore候補をすべて検証します。浮動小数点に変換すると精度が落ちる十進数も検査します。NodeNextの利用側コードでインストール済みのConversionの宣言を確認します。 [冒頭テンポのAPI](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

TypeScriptのリーダーはsaxes 6.0.0と依存先のxmlchars 2.2.0を使います。両方の版をロックファイルに記録し、npm SDKにはライセンス表示を同梱します。オフライン配布検査では、ロックファイルに従ってインストールした依存ライブラリをパッケージにして使います。 [依存ライブラリのライセンス表示](../../../../../../sdk/typescript/THIRD-PARTY-NOTICES)

```sh
python examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py > outcomes.json
node examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs sdk/typescript/dist/index.js outcomes.json
```

<a id="tempo-import-save"></a>

<a id="follow-a-competing-save-then-undo-and-redo"></a>
## 保存競合からUndo・Redoまでをたどる

Python参照ホストは一時SQLiteデータベースに2接続を開き、先頭の再生テンポと表示記号を1回の編集にまとめます。最初の接続が保存前に読み取ってから条件付き更新を試みるまでの間に、別の接続で曲名変更を保存します。

```sh
python examples/sdk/musicxml-playback/check_tempo_save.py
```

```mermaid
sequenceDiagram
    participant A as Tempo editor
    participant S as SQLite checkpoint
    participant B as Second editor
    A->>A: Stage the tempo and mark against the current Core
    A->>S: Read saved revision 1
    B->>S: Save the title at revision 2
    A->>S: Check revision 1 and attempt Save
    S-->>A: Reject the outdated Save
    A->>S: Reload revision 2 and stage a fresh candidate
    A->>S: Save tempo and mark together at revision 3
    A->>S: Undo and save exact title-only bytes at revision 4
    A->>S: Redo and save exact imported bytes at revision 5
```

検証器は、競合に負けた保存には確定記録が作られず、再読込後は新しいプロジェクト改訂で送っても古い提案が拒否されることを確認します。Undoは別の編集側が保存した完全なバイト列を復元します。復元したバイト列が元の取り込み条件と一致しても、旧プロジェクト改訂の提案は古いままです。Redoは別の編集側の曲名と後続のテンポ変更も含め、取り込み済みのバイト列を復元します。最終保存は別のSQLite接続で開き直します。この例は単体Coreと一時データベースを使います。

TypeScript SDKのビルド後、`node:sqlite` があるNode.jsでJavaScript参照ホストを実行できます。候補のバイト列はPythonが作り、JavaScriptホストはタイトル変更、保存競合、再読込、Undo・Redoを独立して実行します。ランナーは両方の記録を比較し、PythonでJavaScriptのデータベースを再度開いて保存確定記録を照合します。

```sh
python examples/sdk/musicxml-playback/check_tempo_save.py --compare-javascript
```

<a id="tempo-import-ostfp"></a>

<a id="stage-the-import-inside-an-ostfp"></a>
## OSTFPへの取り込み候補を作る

Pythonの参照コマンドはCore 6.0のスコアを含むOSTFP 2.0を受け取ります。`--preview` で、ZIP全体、埋め込まれたCore、MusicXMLのSHA-256と、変更対象のメンバーパスを取得します。この3つのダイジェストと同じ小節・記号IDを渡すと、新しいOSTFP候補を出力します。

```sh
python examples/sdk/musicxml-playback/stage_ostfp_initial_tempo.py SOURCE.musicxml BASE.ostfp --preview \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/stage_ostfp_initial_tempo.py SOURCE.musicxml BASE.ostfp \
  --package-sha256 PACKAGE_SHA256 --base-sha256 CORE_SHA256 --source-sha256 MUSICXML_SHA256 \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/test_ostfp_tempo_stage.py
```

```mermaid
flowchart LR
    C["Core: initial tempo and Notation mark"] --> H["New Score SHA-256"]
    H --> M["Manifest score.sha256"]
    H --> P["Routing-only Production score.sha256"]
    P --> D["Manifest documents[].sha256"]
    A["Local WAV and its resource binding"] --> K["Same member bytes and binding"]
```

| パッケージの内容 | 処理結果 |
| --- | --- |
| Core、ローカル素材、任意で静的ルーティングのみのProduction Session 1つ | Coreの変更候補を作り、対応するハッシュを再設定します。ローカル素材と紐付けを保持し、新しいZIPを開き直します。 |
| 既存の値をすべて再利用できる | 元のZIPのバイト列を返します。 |
| オーディオ配置、オートメーション、Productionが使うプラグイン状態、他の付随文書、バージョン付きCore識別情報、Manifest履歴、未宣言のメンバー、外部素材 | 変更要求があれば処理を止め、確認が必要な依存関係を診断します。 |

出力ZIPのメンバーは無圧縮です。ZIPの構造が変わっても、変更していないメンバーの内容はバイト単位で維持します。候補は標準出力に書き、入力ファイルは保持します。

<a id="tempo-import-ostfp-save"></a>

<a id="save-the-ostfp-candidate-and-restore-it-with-undo"></a>
## OSTFP候補を保存し、Undoで復元する

一時SQLiteデータベースへの独立した2接続を持つPython参照ホストを実行します。

```sh
python examples/sdk/musicxml-playback/check_ostfp_tempo_save.py
```

```mermaid
flowchart LR
    A["Stage tempo against the original ZIP"] --> B["Peer saves a new Manifest title"]
    B --> C["Reject the old ZIP candidate"]
    C --> D["Reload and stage against the peer's ZIP"]
    D --> E["Save tempo and mark together"]
    E --> F["Undo restores the peer's exact ZIP"]
    F --> G["Redo restores the imported ZIP"]
```

競合する編集はManifestを変更し、埋め込まれたCoreのバイト列を保持します。それでも以前の提案は元のZIPに紐付くため拒否されます。取り込み・Undo・Redoの後に保存済みパッケージを開き、同じWAVと同じフルートからマスターへの経路を参照できることを確認します。CoreとProductionのハッシュをManifestと照合し、Productionのスコア参照も確認します。試験は一時ストレージと静的ルーティングを使います。DAW連携と、タイミングに依存する付随文書を含むパッケージは別途検証します。

TypeScript SDKのビルド後、`node:sqlite` を提供するNode.jsで両ホストを実行します。

```sh
python examples/sdk/musicxml-playback/check_ostfp_tempo_save.py --compare-javascript
```

JavaScriptホストはManifestの曲名を独立に編集し、Pythonが作成した候補を別のデータベースに保存します。ランナーは改訂、ZIP・Core・Production・WAVのダイジェスト、出力経路を比較します。PythonからJavaScriptのデータベースを開き、成功した保存4件の確定記録と、拒否された保存の記録が存在しないことも確認します。

<a id="native-region-tempo"></a>

<a id="compare-tempo-changes-with-a-native-audio-region"></a>
## ネイティブ再生のAudio Regionでテンポ変更を比較する

OSTFPの例では、同じ8,000 HzのWAVリージョンを、4分音符480 tickでソースの `[480, 1440)` に配置しています。ソースフレーム `[2000, 10400)` を選び、WAV本来のレートで再生します。テンポがアレンジ上の開始・終了時刻を決め、ソースの窓がWAVの利用可能範囲を決めます。

```mermaid
flowchart LR
    T["Saved region: ticks 480–1440"] --> S["120 BPM: 0.500–1.500 s"]
    T --> R["108.125 BPM: 0.555–1.665 s"]
    W["Same WAV: frames 2000–10399"] --> S
    W --> R
    R --> E["Source window runs out before the region ends"]
```

| 保存テンポ | アレンジの開始 | アレンジの終了 | 終了時の理想ソースフレーム | ソースの窓 |
| --- | ---: | ---: | ---: | --- |
| 120 BPM | 1/2秒 | 3/2秒 | 10,000 | 利用可能なフレームを残して再生が終わります。 |
| 108.125 BPM | 96/173秒 | 288/173秒 | 1,882,000/173 | 窓はフレーム10,400で終わり、ネイティブ再生ルールでは残り207/3460秒が無音になります。 |
| 120.1 BPM | 600/1201秒 | 1800/1201秒 | 12,002,000/1201 | 利用可能なフレームを残して再生が終わります。 |

```sh
python examples/sdk/musicxml-playback/check_native_region_tempo.py
python examples/sdk/musicxml-playback/check_native_region_tempo.py --compare-javascript
```

SDKから理想フレーム座標を取得し、アレンジ上の秒数を別途正確な演算で求めます。ネイティブVisitのphaseとCompの切り出し検査には元Core JSONの10進テンポを使います。120.1 BPM・9,608 Hzの別例は1 tickが正確に10フレームとなり、tick 720〜840の切り出しはソースフレーム `[4400, 5600)` に対応します。JavaScriptとの比較にはビルド済みのTypeScript SDKを使います。Audio RegionがあるOSTFPは、プレビューと候補作成のどちらでも確認待ちになることを検証します。一時素材を使い、ネイティブ再生時の想定値を求めます。実音声のレンダーは行いません。

<a id="native-region-tempo-review"></a>

<a id="review-timing-before-changing-a-project-with-a-recording"></a>
## 録音を含むプロジェクトのタイミングを変更前に確認する

読み取り専用の確認で、保存済みの初期テンポとMusicXMLの採用値を比較します。アレンジのtickとソースフレーム範囲は元のままと仮定します。リージョン内を含む後続の保存済みテンポはタイムラインに残します。

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp
python examples/sdk/musicxml-playback/test_native_region_tempo_review.py
```

レポートは元のOSTFP、埋め込みCore、MusicXML、WAVのSHA-256を記録します。変更前と候補のBPM、リージョンのtick区間、宣言済みソースの窓を示します。開始・終了秒数、到達したソースフレームの終端、素材で再生できる長さ、末尾の無音の長さを変更前後の正確な有理数で示します。値はミキシング前の理想タイミングです。

| 確認する項目 | 120 → 108.125 BPMの例 |
| --- | --- |
| アレンジ上の配置 | 最初のサンプルは1/2秒から96/173秒へ移動します。 |
| 利用できるソースの窓 | 宣言範囲は `[2000, 10400)` のままです。変更前はフレーム10,000で終了し、変更後はフレーム10,400で素材を使い切って末尾が207/3460秒の無音になります。 |

対象は、ミュートされていないネイティブ再生リージョン1件、ローカルのPCM WAVE素材1件、静的ルーティング、tick 0の有効な保存済みテンポです。フェード、音程ポリシー、オートメーション、テイク・コンプ、他の付随文書、解決できないソース宣言は別途確認します。WAVEのレート、チャンネル数、利用可能フレームを素材宣言と照合します。このタイミングを使うには、tickとフレームのアンカーを保持し、新しい配置と無音の長さを受け入れる明示的な判断が必要です。レポートの作成時点ではプロジェクトの候補は作らず、入力も書き換えません。

<a id="native-region-tempo-acceptance"></a>

<a id="record-acceptance-of-the-reviewed-timing"></a>
## 確認したタイミングへの承認を記録する

配置と末尾の無音を確認した後、表示された `reviewSha256` を渡して判断を記録します。後続処理の前に同じ元ファイルで記録を検証します。

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp \
  --accept-review-sha256 REVIEW_SHA256 > acceptance.json
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp \
  --verify-acceptance acceptance.json
```

記録はレビュー全体とOSTFP・Core・MusicXML・WAVのバイト列を固定します。検証時は現在のファイルからレポートを再計算します。候補BPMが同じでも、Manifestだけの変更やMusicXMLの再シリアライズがあれば再確認が必要です。判断は確認済みの内容に紐付き、本人確認と権限管理はアプリが担当します。参照ツールは承認を検証し、OSTFPの書き込みや候補の公開は行いません。

<a id="native-region-tempo-candidate"></a>

<a id="stage-the-accepted-recording-tempo"></a>
## 承認済みの録音テンポを保存候補にする

元のファイルと承認記録を別の候補作成コマンドに渡すと、標準出力にOSTFP候補のバイト列が出ます。

```sh
python examples/sdk/musicxml-playback/stage_reviewed_native_region_tempo.py SOURCE.musicxml BASE.ostfp acceptance.json
python examples/sdk/musicxml-playback/test_reviewed_native_region_tempo_stage.py
```

```mermaid
flowchart LR
    R["Current files and accepted timing"] --> V["Verify the review and input digests"]
    V --> T["Replace playback BPM at tick 0"]
    T --> P["Update the Score and Production hashes"]
    P --> C["Reopen the OSTFP and recheck timing"]
    W["Same WAV, region ticks and source frames"] --> C
```

候補はCoreのtick 0の再生BPMと、影響するManifest・Productionのハッシュを更新します。後続のテンポ、記譜されたテンポ記号、録音のtickとフレームのアンカー、紐付け、WAVのバイト列は保持します。候補を開き直して、保存後のタイミングが承認した比較と一致するかを照合します。BPMが同じ場合は元のZIPを返します。承認が古いか不正なら診断だけを返します。プロジェクトへの上書きとDAW連携は別途行います。

<a id="native-region-tempo-save"></a>

<a id="save-accepted-recording-timing-and-undo-it"></a>
## 承認済みの録音タイミングを保存してUndoする

Python参照ホストは、一時SQLiteデータベースへの2接続を使って保存競合を検証します。

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py
```

最初の接続が候補を保持している間に、別の接続でManifestの曲名変更を保存します。条件付き書込は失敗し、古い承認も新しいZIPには使えません。再確認を明示的に承認する操作を例示し、新しい候補を作ります。Undoは先に保存された曲名と旧タイミングを持つZIPを完全に復元し、Redoは取り込み済みのZIPと承認済みタイミングを復元します。保存された各OSTFPを開き直し、WAV、リージョンのアンカー、タイミング、楽譜のテンポ記号を比較します。元の入力は保持します。

TypeScript SDKをビルドし、`node:sqlite` のあるNode.jsで参照ホストを比較します。

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --compare-javascript
```

```mermaid
flowchart LR
    A["Two accepted reviews and Python-staged ZIPs"] --> P["Python host and SQLite"]
    A --> J["JavaScript host and separate SQLite"]
    P --> R["ZIP identity, Save receipts, Undo and Redo"]
    J --> R
    J --> T["Native Visit frame phase and silent tail"]
    T --> C["Compare with accepted timing"]
```

JavaScriptは、個々の承認が入力ZIP、Core、MusicXML、WAVと正確に対応することを確認し、SDKのネイティブVisitのphaseから録音タイミングを再計算します。両ホストは競合保存を独立に実行し、保存ZIPのハッシュとタイミングを比較します。相手のデータベースを互いに開いて、成功した保存の確定記録と、拒否された保存の記録がないことを確認します。

録音リージョン内に後続のテンポ変更がある例でも同じ検査を実行します。

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --inside-region --compare-javascript
```

```mermaid
flowchart LR
    A["Tick 480 · recording starts"] -->|"108.125 BPM · 96/173 s"| B["Tick 960 · later tempo change"]
    B -->|"144 BPM · 5/12 s"| C["Tick 1440 · recording ends"]
```

保存後のリージョンは `96/173` 秒から `3169/2076` 秒です。変更前後ともWAVの窓に収まり、末尾に無音はありません。Undoでは開始時の120 BPMが復元され、録音の終了は `17/12` 秒に戻ります。保存・Undo・Redoでは144 BPMのイベント、アンカー、WAVのバイト列を保持します。ここで測定するのは保存プロジェクトとSDKのフレーム位置です。DAWでの音声出力は未検証です。

録音リージョンはtick 480から1440です。保存後は途中のtick 960まで108.125 BPM、その後は144 BPMで時間を計算します。録音の終端は保存後が `3169/2076` 秒、Undo後が `17/12` 秒です。後続のテンポ変更、ソースフレームの指定、WAVの内容を維持したまま、両参照ホストで保存と復元を照合できます。

<a id="multiple-recordings"></a>

<a id="preview-the-effect-on-several-recordings"></a>
## 複数の録音への影響をプレビューする

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings
```

`recordings` 配列の順番はProduction Sessionのリージョン順です。各項目にオーディオチャンネル、tickとソースフレームの範囲、WAVのダイジェスト、前後のタイミングが入ります。例はミュートされておらず、フェードも音程ポリシーも設定していないネイティブリージョンと、ローカルで紐付いたPCM WAVを使います。

```mermaid
flowchart LR
    A["Initial BPM changes at tick 0"] --> B["Recording · ticks 480–1440"]
    A --> C["Overdub · ticks 1440–1920"]
    B --> D["Crosses the 144 BPM boundary at tick 960"]
    C --> E["Both ends move on the time axis"]
    E --> F["Still 5/12 s · same source end frame"]
```

複数の録音を読み取り専用で比較できます。各リージョンのチャンネル、秒位置、参照するWAVとソースフレームの範囲が分かります。図の2本目は変更前から144 BPMの区間内にあるので、曲の先頭のテンポを変えても読み出す区間は同じです。

TypeScript SDKをビルドしてから、JavaScriptのネイティブVisit検査と比較します。

```sh
python examples/sdk/musicxml-playback/check_native_region_tempo.py --compare-javascript
```

各チャンネルに異なるWAVを紐付ける例です。テンポ変更前後で、各素材のダイジェストとタイミングが両SDKで一致します。11,025 Hzのオーバーダブは引き続きソースフレーム `[1000,5000)` を再生し、`95/1764` 秒の無音が続きます。8,000 Hzの録音に末尾の無音はありません。比較対象はフレーム位置とWAVヘッダーです。

このコマンドは両SDKでチャンネルごとに異なるWAVを解決し、再生位置と無音区間を照合します。11,025 Hzの録音は5,000フレーム目の境界で素材が尽き、リージョンの末尾まで `95/1764` 秒が無音になります。8,000 Hzの録音では末尾に無音はありません。

<a id="multiple-recordings-acceptance"></a>

<a id="accept-and-recheck-all-reviewed-recordings"></a>
## 確認した全録音を承認し、再検証する

全録音の確認後、`REVIEW_SHA256` をレポートのダイジェストに置き換え、承認記録を保存します。

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings --accept-review-sha256 REVIEW_SHA256 > accepted.json
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings --verify-acceptance accepted.json
```

```mermaid
flowchart LR
    A["OSTFP + MusicXML"] --> B["Review every region and bound WAV"]
    B --> C["User accepts the exact report"]
    C --> D["Recompute against current inputs"]
    D -->|Same report and WAVs| E["Return verified report"]
    D -->|Any input changed| F["Review again"]
```

バージョン1の記録は `OSTF-Native-Recordings-Tempo-Review-Acceptance` です。`recordingWavSha256` 配列はレポートのリージョン順で、複数リージョンがWAVを共有すると同じ値を含みます。入力とレポートのSHA-256および配列順を照合します。WAVの1サンプルかManifestの曲名だけでも変われば再確認が必要です。

全リージョンの比較結果を確認し、レポートが返した `reviewSha256` を指定すると受け入れ記録を作れます。再検証では、2本目のWAVだけを差し替えた場合も、Manifestの曲名だけを変えた場合も再確認が必要です。

<a id="multiple-recordings-stage"></a>

<a id="stage-a-candidate-for-all-reviewed-recordings"></a>
## 全録音の確認結果を使って候補を作る

```sh
python examples/sdk/musicxml-playback/stage_reviewed_native_region_tempo.py tempo.musicxml song.ostfp accepted.json --all-recordings > candidate.ostfp
```

ネイティブコマンドのバイト列を保持するシェルで、バイナリ出力を別ファイルにリダイレクトします。候補作成は承認記録を検査し、最初の再生BPMと必要なダイジェストを更新します。候補を開き直し、全リージョンの承認済みタイミングを確認します。両WAVと楽譜のテンポ記号は完全に保持します。

複数録音用の受け入れ記録から、別ファイルとして候補を出力します。候補を開き直し、確認済みの全リージョンのタイミングとWAVを照合します。

<a id="multiple-recordings-save"></a>

<a id="save-the-tempo-change-and-restore-both-recordings"></a>
## テンポ変更を保存し、両方の録音を復元する

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --all-recordings --compare-javascript
```

```mermaid
sequenceDiagram
    participant Editor
    participant Peer
    participant SQLite
    Peer->>SQLite: Save the new Manifest title
    Editor->>SQLite: Try to save the older candidate
    SQLite-->>Editor: Reject the older package revision
    Editor->>Editor: Review both recordings and accept again
    Editor->>SQLite: Save the candidate from the new revision
    Editor->>SQLite: Undo to the peer's exact OSTFP
    Editor->>SQLite: Redo to the accepted OSTFP
```

両ホストは同じWAV 2つと後続テンポイベントを保持します。11,025 Hzのオーバーダブは保存後に `3169/2076` 秒で始まり、Undoでは `17/12` 秒に戻り、Redoでは保存後の位置に移動します。ソース終端の5000フレームと `95/1764` 秒の無音は変わりません。両ホストは保存改訂ごとの完全なZIPと成功した確定記録を照合し、拒否時に確定記録がないことを確認します。

別の編集者が先に曲名を保存した場合は、両方の録音を再確認してからテンポ変更を保存します。Undoでは相手の曲名と変更前の再生位置が復元され、Redoでは確認済みの位置に戻ります。実DAWでの出音は未検証です。

<a id="multiple-recordings-replacement"></a>

<a id="keep-a-wav-replaced-by-the-other-editor"></a>
### 別の編集者が差し替えたWAVを保持する

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --replace-overdub --compare-javascript
```

別の編集者がオーバーダブの窓のフレーム1200にあるPCMサンプルを1つ変更し、ProductionとManifestのダイジェストを更新します。Coreと最初のWAVは完全に同じです。両録音のタイミングは変更前と同じですが、2つ目のWAVのダイジェストが変わります。新たな承認は変更済みWAVも対象とし、取り込みとUndo・RedoでそのWAVを保持します。

相手が2本目のWAVの1サンプルを変更すると、再生位置が同じでも古い確認記録は失効します。再確認後にテンポを保存し、Undoしても相手が差し替えたWAVは保持されます。

<a id="multiple-recordings-move"></a>

<a id="keep-the-other-editors-placement-when-undoing-tempo"></a>
### テンポをUndoしても別の編集者の配置を保持する

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --move-overdub --compare-javascript
```

別の編集者がオーバーダブをtick 1440から720へ移動すると、tick 960の144 BPMへの変化をまたぎます。WAVとソースフレームの窓は同じです。新しい確認結果ではオーバーダブの開始と末尾の無音が変わります。108.125 BPMを保存すると開始は `144/173` 秒です。Undo時は冒頭を120 BPMに復元し、tick 720の配置を保ったまま `3/4` 秒で開始します。Redoで承認したタイミングに戻ります。両SDKは完全なZIPと双方のSQLite保存確定記録を比較します。

相手が2本目の録音をtick 720へ移動すると、録音が途中のテンポ変更をまたぐため、秒位置と無音区間を再確認します。テンポ変更をUndoしても相手が選んだtick 720とWAVは保持されます。

<a id="daw-tempo-capture"></a>

<a id="check-a-daws-saved-ostfps-and-isolated-audio"></a>
## DAWが保存したOSTFPと個別の音声を照合する

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --compare-javascript
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check --compare-javascript
```

`prepare` は入力OSTFP、冒頭100 BPMのMusicXML、採取依頼を書き出します。`verify` は別フォルダーのDAW出力をPythonのネイティブVisit検査で確認します。TypeScript SDKをビルドして `--compare-javascript` を追加すると、同じZIPで両SDKの範囲境界とハッシュを比較します。`self-check` は合成したチャンネル音声と参照ホストのSQLiteから読んだZIPを使い、`referenceStorageTrace` に競合拒否とその後の保存・Undo・Redoを記録します。

```mermaid
flowchart LR
    A["seed · open the original OSTFP"] --> B["peer · move the overdub to tick 720"]
    B --> C["saved · confirm 100 BPM and save"]
    C --> D["undo · restore 120 BPM and keep tick 720"]
    D --> E["redo · restore 100 BPM"]
    B --> F["Each stage · OSTFP + 2 isolated WAVs"]
    E --> F
```

各段階で `<stage>.ostfp` を保存し、`<stage>-recording.wav` と `<stage>-overdub.wav` を出力します。各チャンネルはtick 0からフェーダー前、素材の12,000 Hz、モノラルPCM16、正確に28,800フレーム（2.4秒）です。前後の無音を残し、ゲインは1、正規化とディザは無効にします。テンポ変更の試験前に相手のOSTFPでMusicXMLを再確認し、新しいタイミングを承認します。トランスポート、ミックス再生、UIはこの採取の範囲外です。

出力先の `capture.json` に `"profile": "OSTF-Native-Tempo-DAW-Capture-1"`、`"source": "daw-export"`、DAW名と版を文字列の `"producer"` に記録します。検証器は楽曲の保存状態、元WAV 2つ、ソースフレームのオフセット、配置、無音を確認し、ダイジェストとPCMの最大誤差を返します。許容差を超えると、最初の不一致フレーム、再生区間、両サンプル値を報告します。フレーム番号は0からです。sourceとproducerは提出ファイルの申告です。独立したDAWでの採取は未実施です。

各時点のOSTFPと、フェーダー前の2チャンネルを別々に書き出したWAVをそろえます。WAVは12,000 Hz、モノラルPCM16、曲頭から28,800フレームです。テンポ変更のUndoでは120 BPMに戻り、相手が選んだtick 720と元の音声素材は維持されます。自動試験は合成音声を使っており、実DAWでの出音は未確認です。

<a id="capture-at-48-khz"></a>
### 48 kHzで採取する

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check --sample-rate 48000 --compare-javascript
```

48 kHzの初期プロジェクトから各チャンネル115,200フレームのモノラルPCM16を出力します。`capture.json` のプロファイルは出力された `request.json` に従い `OSTF-Native-Tempo-DAW-Capture-2` にします。採取時間は2.4秒です。元WAV 2つも48 kHzなのでサンプルを直接比較できます。保存後のオーバーダブの可聴範囲は `[43200,59200)` です。

48 kHzで書き出すDAWでは、専用のOSTFPを開き、曲頭から115,200フレームを書き出します。`capture.json` のプロファイル名は同梱の `request.json` に合わせてください。48 kHz版も曲頭から2.4秒を検証します。

実装間の検証では、SDKのSQLite参照ホストが5つのOSTFPを保存し、別のDAWのオフライン再生処理が10本の分離音声を生成しました。全音声のPCM誤差はゼロでした。DAW自身の編集と書き出し操作を通したキャプチャーは未検証です。

自己検証の保存とRedoはSDKが作ったOSTFPを使います。DAWは内容とメンバー順を保持する限り再圧縮できます。先頭の `mimetype` は無圧縮、`manifest.json` は2番目です。結果に、提出ZIP、チャンネルごとの元WAV、書き出したWAVのSHA-256を別々に記録します。元音声を差し替えたプロジェクトはハッシュ宣言が有効でも拒否します。

自己検証では、競合で古い候補を拒否したあと、再確認してSQLiteに保存したOSTFPを開きます。UndoとRedoでも、SQLiteから読み出したファイルを照合します。OSTFPの先頭メンバーの規則と中身を保った再圧縮は許容します。結果にはZIP、各チャンネルの元WAV、出音のWAVそれぞれのSHA-256が載ります。

<a id="submitted-save-trace"></a>

<a id="compare-a-submitted-save-trace"></a>
### 提出された保存履歴を比較する

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --save-trace daw-capture/save-trace.json --compare-javascript
```

JSONに `kind: "OSTF-Tempo-Capture-Save-Trace"`、`version: 1`、`steps` 配列を入れます。表はストレージの改訂11から始まる例です。SHA-256の2列には指定名の採取済みOSTFPのハッシュを入れます。該当箇所はJSONの `null` を使います。

| `step` | `outcome` | `expectedStorageRevision` | `storageRevision` | `baseSha256` | `ostfpSha256` |
| --- | --- | ---: | ---: | --- | --- |
| `seed` | `saved` | `null` | 11 | `null` | `seed.ostfp` |
| `peer` | `saved` | 11 | 12 | `seed.ostfp` | `peer.ostfp` |
| `conflict` | `rejected` | 11 | 12 | `seed.ostfp` | `peer.ostfp` |
| `saved` | `saved` | 12 | 13 | `peer.ostfp` | `saved.ostfp` |
| `undo` | `saved` | 13 | 14 | `saved.ostfp` | `undo.ostfp` |
| `redo` | `saved` | 14 | 15 | `undo.ostfp` | `redo.ostfp` |

提出履歴は `reportedSaveTrace`、合成試験は別に `referenceStorageTrace` を報告します。採取は任意の非負整数の改訂から始められ、成功した書き込みごとに改訂が1つ進みます。拒否された場合、相手側の改訂とZIPが最新のままです。再圧縮していれば実際の出力ファイルのSHA-256を使います。

保存履歴を提出する場合は、表の順に各操作を記録します。競合を拒否した直後は、相手の改訂番号とOSTFPが残ります。Undoは保存後の改訂とZIPを指定します。再圧縮した時点には、実際に提出するファイルのSHA-256を記録してください。

<a id="submitted-review-proof"></a>

<a id="verify-the-review-receipts-from-before-and-after-the-conflict"></a>
### 保存競合前と再確認後の承認記録を検証する

両方の確認に使ったMusicXMLを採取先に `tempo.musicxml` として置きます。`review-proof.json` の `kind` を `OSTF-Tempo-Capture-Review-Proof`、`version` を1とし、全録音の完全な承認オブジェクトを `beforeConflict` と `afterConflict` に入れます。前者は提出する `seed.ostfp`、後者は `peer.ostfp` に対応します。検証器は両方のレビューを再計算し、承認した配置とソース範囲を保存・Redoと照合します。

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture \
  --save-trace daw-capture/save-trace.json --review-proof daw-capture/review-proof.json --compare-javascript
```

競合前と再確認後の受け入れ記録を、対応するOSTFPと取り込みに使ったMusicXMLに照合します。確認後にどちらかの原本が変わった場合は、その原本から新しい確認記録が必要です。受け入れ記録と保存履歴はそれぞれ任意で、同じ検証コマンドで指定できます。

<a id="export-the-reference-capture"></a>

<a id="export-the-reference-capture"></a>
### 参照ホストの採取結果を書き出す

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check \
  --sample-rate 48000 --compare-javascript --output reference-capture
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify reference-capture \
  --save-trace reference-capture/save-trace.json --review-proof reference-capture/review-proof.json --compare-javascript
```

新しい出力フォルダーには19点が入ります。OSTFP 5点はSQLiteから取り出し、WAV 10点は合成です。残りは `capture.json`、`tempo.musicxml`、`save-trace.json`、`review-proof.json` です。ソースラベルは `reference` のままです。実行ごとに新規フォルダーを選びます。

参照ホストが保存したOSTFPと合成WAV、MusicXML、保存履歴、受け入れ記録をまとめて出力し、外部から提出されたデータと同じコマンドで再検証できます。出力先には新しいフォルダーを指定します。

<a id="capture-adapter-request"></a>

<a id="read-the-capture-request-in-a-daw-adapter"></a>
### DAWアダプターで採取依頼を読む

`prepare` は種類 `OSTF-Tempo-Capture-Request`、バージョン1の `request.json` を作ります。`inputs` のパスは依頼ファイルからの相対パスです。開く前に各入力のSHA-256を確認します。`captureMetadata` と `operations[].capture` の出力パスはアダプターの採取フォルダーからの相対パスです。

| 操作 | 期待する結果 |
| --- | --- |
| `open-input-and-stage-tempo` | 入力を採取し、保存済み改訂に基づく候補を用意します。 |
| `move-audio-region` | 別の編集者がオーバーダブをtick 720で保存した状態を採取します。 |
| `save-stale-candidate` | 古い候補を拒否します。相手が保存した状態を維持します。この段階は `capture: null` です。 |
| `review-and-save-tempo` | 相手の保存状態を確認し、tick 0の100 BPMを承認して保存・採取します。 |
| `undo-tempo` | 相手が保存した配置と元の冒頭テンポを採取します。 |
| `redo-tempo` | 承認済みのテンポと相手の配置を再び採取します。 |

採取する段階はOSTFPと各チャンネルIDのWAV名を指定します。依頼のPCM設定を使用します。任意の履歴と承認証跡には、対応する保存済み状態を記録します。

`request.json` には、実行する順序と各時点の出力名が入っています。競合の操作だけは出力ファイルがなく、直前に相手が保存した状態を維持します。入力のSHA-256は出力先の指定と別に記録されています。

<a id="run-a-local-capture-adapter"></a>

<a id="run-a-local-capture-adapter"></a>
### ローカルの採取アダプターを実行する

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py run-adapter tempo-input-48k daw-capture \
  --adapter ./my-daw-adapter.py --compare-javascript
```

コマンドは指定のPythonスクリプトかローカル実行ファイルを2つの位置引数で起動します。第1引数は入力ファイルと同じ場所にある照合済みの `request.json`、第2引数は新しい出力フォルダーです。入力のバイト列を `seed.ostfp` として保持します。`review-proof.json` を出力するなら元のMusicXMLも `tempo.musicxml` として添えます。`save-trace.json` があれば自動で照合します。

既定のタイムアウトは900秒です。`--timeout SECONDS` で変更できます。レポートにアダプターと依頼のSHA-256が入ります。ソースラベルは `capture.json` から取得します。ランナーの試験には合成出力を使いました。

指定したアダプターへ、照合済みの依頼ファイルと新しい出力先を渡します。終了後にOSTFPとWAVを検証し、保存履歴や受け入れ記録もあれば照合します。アダプターが正常終了しても、古い受け入れ記録が返れば検証は失敗します。

出力が不完全でもアダプターが正常終了した場合は、不足するファイルをすべて報告します。時間切れや終了コードが0以外の場合は失敗を報告し、すでに出力されたファイルを保持します。

[保存とタイミングの証跡をアダプターに要求する](DAW_DIAGNOSTICS.md#require-adapter-evidence)

書き出しが途中までの場合は、不足しているファイル名をまとめて表示します。時間切れや異常終了でも、書き出されたファイルは出力先に残ります。

<a id="capture-mismatch-diagnostics"></a>

<a id="identify-a-mismatched-channel-or-stage"></a>
### 不一致が出たチャンネルや段階を特定する

OSTFPの元WAVが変わると、メンバーのパス、チャンネル、期待したSHA-256と観測値を報告します。他チャンネルの素材と同じならそのチャンネル名も出します。ステム音声が異なると、最初にずれたPCMフレームと、全区間で許容差内に収まる他の参照ステムを列挙します。相手の保存とUndoなど同じ音になる段階では複数候補が出ます。

元WAVの差し替えは、ファイル名、チャンネル、2つのSHA-256で確認できます。出音が異なる場合は、最初にずれたフレームと、全区間が一致する別の出力名を表示します。競合相手の保存とUndoのように同じ音になる段階は、該当する名前をすべて表示します。

有効なOSTFPを別の段階に提出した場合は、再圧縮されていても一致する参照状態を示します。リージョンの参照先が異なる場合は、両方の元WAVが同じでも実際と期待の素材IDを報告します。

別の段階のOSTFPを提出した場合は、再圧縮されていても中身が一致する段階を表示します。元WAVが変わらず録音リージョンの参照先だけが変わった場合は、該当するリージョンと実際・期待の素材IDを表示します。

<a id="capture-json-diagnostics"></a>

<a id="read-a-json-diagnostic"></a>
### JSON診断を読む

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --diagnostics-json
```

このオプションを付けると、検証失敗時に `verify` と `run-adapter` は終了コード2で標準エラーにJSONオブジェクトを1つ返します。必ず `code` と `message` が入ります。アダプター自身の標準エラーは混ざりません。

| コード | 詳細 |
| --- | --- |
| `archive-state-mismatch` | `stage` と不一致の `part` |
| `source-wav-mismatch` | `stage`、`channelId`、`memberPath`、期待・実測のSHA-256 |
| `region-source-mismatch` | `stage`、`regionId`、`channelId`、両方の素材ID |
| `stem-pcm-mismatch` | `stage`、`channelId`、`stemPath`、最初の不一致 `frame`、サンプル値、誤差上限 |
| `wav-format-mismatch` | `wavPath`、レート・チャンネル数・ビット深度・フレーム数に対する `expected`、`observed`、`mismatchedFields` |
| `wav-invalid` / `wav-truncated` | `wavPath`。PCMが途中で終わった場合は期待・実測のバイト数も含みます。 |
| `capture-files-missing` | `missingFiles` |
| `adapter-exit` / `adapter-timeout` | `exitStatus` または `timeoutSeconds` |
| `save-trace-invalid` / `review-proof-invalid` | 証跡の構造、種類、バージョンが不正 |
| `save-trace-mismatch` | `step`、`field`、改訂・ハッシュ・結果の `expected` と `observed` |
| `review-acceptance-failed` | 承認記録の `step`、採取の `stage`、`reason`、OSTFPとMusicXMLの期待・実測ハッシュ |
| `review-timing-mismatch` | `stage`、承認・観測したテンポと録音タイミング |
| `capture-json-invalid` | `file`。構文エラーは `line`、`column`、`characterOffset` も報告します。 |
| `capture-json-encoding` | `file`、`encoding`、`byteOffset` |
| `capture-file-too-large` | `file`、`limitBytes`、`observedAtLeastBytes` |
| `capture-verification-failed` | その他の検証エラー |

不一致の出力が別の参照データと同じ場合は `referenceMatches` が入ります。OSTFP・PCMの不一致ではファイル名、元WAVの不一致ではチャンネルIDが入ります。

JSONでは、エラーコードから書き出しの問題を判別できます。出音がずれた場合は最初にずれたフレーム番号を取得でき、他の出力と一致した場合は `referenceMatches` に候補が入ります。

WAVの設定が違う場合は、`expected` と `observed` に4項目の設定が入り、`mismatchedFields` に違った項目だけが入ります。ヘッダーが読めない場合とPCMの途中で終わる場合は別のコードです。

保存履歴の不一致では失敗した操作と項目を返します。たとえばUndoが古い改訂を参照した場合は、`step` が `undo`、`field` が `expectedStorageRevision` になり、必要だった改訂番号と提出された番号が入ります。

JSONの行・列は1から、文字位置とバイト位置は0から数えます。サイズ超過では上限を超えることが分かったところで読み取りを止めるため、`observedAtLeastBytes` はファイル全体のサイズの下限です。

<a id="diagnostic-fixture"></a>

<a id="try-the-diagnostics-without-a-daw"></a>
### DAWを起動せずに診断を試す

[DAW採取の診断を4言語で読む](DAW_DIAGNOSTICS.md)

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics --check
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify tempo-diagnostics/stale-undo \
  --save-trace tempo-diagnostics/stale-undo/save-trace.json --diagnostics-json
```

バージョン1の素材は12 kHzの合成採取例を6件出力します。フォルダーごとに、ステム欠落、レート不一致、異なるOSTFP、古いUndo改訂、古い承認の再利用、不正なJSONのいずれかを1件含みます。`expectations.json` に終了コードと必要な診断フィールドが入ります。対応のフラグがあれば `--save-trace` または `--review-proof` を付けます。期待フィールドは実際の診断の一部です。

合成データで、DAWを起動せずに診断を試せます。各フォルダーには1つの異常だけを入れてあります。`expectations.json` に終了コードと必要な診断項目があるので、アダプターで受け取ったJSONと照合できます。

`--check` は出力済みの全事例で検証器を動かします。期待する終了コード、空の標準出力、必要項目を含む標準エラーのJSON 1件を確認します。試験ランナー自体は標準出力にレポートを1件返します。修復されて検証が通る場合を含め、期待から外れた例があれば終了コード1です。

`--check` を付けると、全例の結果を1つのJSONで取得できます。期待したエラーが出ない例が1つでもある場合は終了コードが1になります。

developのSDK適合性ワークフローでは、独立したUbuntuの診断ジョブが合成の参照採取で両レートを検証します。12 kHzの結果は `ostf-tempo-diagnostic-report`、48 kHzは `ostf-tempo-diagnostic-report-48k` に保管されます。
