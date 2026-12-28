# OSTF → PDF

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)

[Across the Meadow · OSTF](meadow.ostf) → [A4 · PDF](meadow.pdf) · [API](../../../sdk/API_REFERENCE.md#export-pdf) · [PDF / PNG → OSTF](../score-recognition/README.md) · [Tests](../../../sdk/python/tests/test_score_pdf.py)

```sh
python -m pip install "./sdk/python[pdf]"
ostf-convert export-pdf examples/sdk/score-pdf/meadow.ostf printed.pdf
```

![Across the Meadow · first systems / 冒頭の五線 / Primeros sistemas / 开头谱表](meadow.png)

<a id="ja"></a>
## 日本語

開発版のPython CLIでスコアを印刷用のA4ベクター楽譜にします。リポジトリ直下から上記を実行します。譜例は16小節で、第3小節のファにシャープとナチュラルが付きます。改行と改ページは自動です。既存ファイルは上書きしません。

- SDKの単旋律スコア、ト音記号1声、A3〜C6、480 PPQ、3/4・4/4拍子、1〜64小節、1 MiBまで。全音符から八分音符、休符、付点、タイに対応。歌詞は1番のみで、1音につき下側の短いテキスト1つ（幅24ポイントまで）。和音、複数声部、連符、反復、十六分音符などは拒否します。
- 日本語には埋め込み可能なTrueTypeフォントのローカルパスを環境変数 `OSTF_PDF_FONT` で指定します。Windowsでは利用可能な場合にメイリオを既定で使用します。
- [認識例](../score-recognition/README.md)の確認済み候補は、記譜情報を持たない所定の4/4単旋律に限り五線を再構築し、レポートに `notationRebuilt: true` を返します。元のフラットがシャープに変わる場合があります。原本の配置は復元しません。任意のPDFの再認識は未検証です。

<a id="en"></a>
## English

Run the commands above from the checkout to print a new A4 vector score with automatic line and page breaks. The 16-bar example shows F sharp and F natural in bar 3. No overwrite.

The develop CLI accepts one SDK treble melody, A3–C6, 480 PPQ, 3/4 or 4/4, 1–64 bars and at most 1 MiB. Whole through eighth notes, rests, dots, ties and a short plain verse 1 below each attack (24 pt wide) are supported. Chords, multiple voices, tuplets, repeats and sixteenth notes are refused. For non-ASCII text set `OSTF_PDF_FONT` to a local TrueType font licensed for embedding. Windows defaults to Meiryo when present.

Reviewed notation-free 4/4 candidates matching the recognition profile are re-engraved with `notationRebuilt: true`. Flats may become sharps. The original layout is not restored. The reader has not been verified on arbitrary PDFs.

<a id="es"></a>
## Español

Desde la raíz del repositorio, los comandos crean una partitura vectorial A4 con saltos automáticos sin sobrescribir archivos. El ejemplo tiene 16 compases y muestra fa sostenido y fa natural en el tercero.

La CLI de desarrollo admite una melodía del SDK en clave de sol, A3–C6, 480 PPQ, 3/4 o 4/4, 1–64 compases y hasta 1 MiB. Admite de redondas a corcheas, silencios, puntillos, ligaduras y un texto breve de la primera estrofa bajo cada ataque (24 puntos de ancho). Rechaza acordes, varias voces, grupos irregulares, repeticiones y semicorcheas. Para texto no ASCII indique una fuente TrueType local con permiso de incrustación en `OSTF_PDF_FONT`. En Windows se usa Meiryo si está disponible.

Los candidatos revisados sin notación del perfil de reconocimiento en 4/4 se vuelven a grabar con `notationRebuilt: true`. Los bemoles pueden convertirse en sostenidos. No se restaura la disposición original ni se ha verificado la lectura de PDF arbitrarios.

<a id="zh"></a>
## 简体中文

在仓库根目录运行上述命令，即可新建自动换行和分页的 A4 矢量乐谱，不覆盖已有文件。示例共 16 小节，第 3 小节显示升 F 和还原 F。

开发版 CLI 支持 SDK 高音谱号单声部旋律，A3 至 C6，480 PPQ，3/4 或 4/4 拍，1 至 64 小节，最大 1 MiB。支持全音符至八分音符、休止符、附点、延音线和每个起音下方的一段短歌词（第 1 段，宽度不超过 24 点）。拒绝和弦、多声部、连音组、反复和十六分音符。非 ASCII 文本请通过 `OSTF_PDF_FONT` 指定允许嵌入的本地 TrueType 字体。Windows 默认使用可用的 Meiryo。

符合识别配置且不含记谱信息的已复核 4/4 候选乐曲可重新排版，报告返回 `notationRebuilt: true`。降音可能改写为升音。原版面不会恢复，未验证任意 PDF 的识别。

<a id="two-voices"></a>
## Two voices · 2声の採用譜面 · Dos voces · 双声部

[Worker v1](../conversion-host/README.md#paired-tab) · [Python fixture](../conversion-host/check_adopted_tab_voices.py) · [Worker.test_adopted_pdf_voices](../../../sdk/python/tests/test_conversion_worker.py)

- English · Bind both tracks of the adopted treble part. Voice 1 stems point up, voice 2 down. A lower entry after an eighth rest adds one column between the upper attacks. Each voice supports single-note ties and a short plain first verse. The two lyric lines sit 13 pt apart. Supply TAB tuning for string positions.
- 日本語　採用したト音記号のパートに属する両トラックを指定します。上声の符尾は上、下声は下に向けます。下声が八分休符の後に入ると、上声の音符の間に1列を追加します。各声部の単音にタイと1番の短い歌詞を付けられます。歌詞は上下13ポイント間隔の2行です。弦指定があればTABの調弦も必要です。
- Español · Seleccione ambas pistas de la parte en clave de sol. Las plicas van hacia arriba en la primera voz y hacia abajo en la segunda. La entrada tras un silencio de corchea añade una columna. Cada voz admite ligaduras en notas individuales y una primera estrofa breve. Las líneas se separan 13 puntos. Indique la afinación si hay cuerdas.
- 中文 · 指定所选高音谱表的两条音轨。第一声部符干向上，第二声部向下。低声部在八分休止符后进入时，增加一列。各声部的单音支持延音线和简短的第一段歌词。两行歌词相距 13 点。指定弦位时需提供调弦。

```python
import runpy
from ostf_sdk import conversion_worker as worker
demo = runpy.run_path("examples/sdk/conversion-host/check_adopted_tab_voices.py")
data = demo["fixture"](moving=True)
options = dict(adoptedPart=demo["choice"](data))
meta, pdf = worker.prepare(dict(source=worker.CORE, target="score-pdf@1", options=options), data)
assert meta["report"]["onsetColumns"] == 62
```

Use `demo["fixture"](moving=True, phrasing=True)` in the example above to print separate lyrics and ties. `report.lyricEvents = 2`, `report.voiceTies = 3`. [Worker.test_two_voice_pdf_phrasing](../../../sdk/python/tests/test_conversion_worker.py) checks the two baselines and five drawn arcs.

| Measures / 小節 / Compases / 小节 | 2–3 | 4–5 | 8–9 |
|---|---|---|---|
| Tie / タイ / Ligadura / 延音线 | System break / 改段 / Cambio de sistema / 换行 | Same system / 同じ段 / Mismo sistema / 同行 | Page break / 改ページ / Cambio de página / 换页 |

Windows x64, ReportLab 4.4.10 · 16 bars, 2 pages. With a sustained bass the same part has 61 onset columns. Each column represents a distinct written start within a measure. Spacing is equal per column. Without string positions omit `tablature`. The standalone melody CLI keeps its previous limits.

<a id="paired-chords"></a>
## TAB chords · TAB併記の和音 · Acordes con TAB · 双谱表和弦

[Example · C4 E4 G4](../conversion-host/README.md#paired-tab) · Windows x64 · ReportLab 4.4.10

- English · Use 2–8 equal values at least a third apart with at most one visible accidental. Each member may carry ties, ordered fingerings and one short verse-1 lyric. Labels run from high to low. A slash preserves finger order. Without string positions, TAB is optional.
- 日本語　同じ長さの2～8音で、隣の音と3度以上離れ、表示する臨時記号は1つまでです。和音の各音にタイ、運指、1番の短い歌詞を付けられます。高い音から順に表示し、同じ音の指番号は指定順に「/」で区切ります。弦指定のない採用譜は五線譜だけでも出力できます。
- Español · Use 2–8 notas de igual duración separadas por terceras o más, con una alteración visible como máximo. Cada nota admite ligaduras, digitación ordenada y una sílaba breve de la primera estrofa. Las etiquetas se leen de agudo a grave. La barra conserva el orden de los dedos. Sin posiciones de cuerda se puede omitir la TAB.
- 中文 · 和弦包含 2 至 8 个等时值音，相邻音至少相距三度，最多显示一个临时变音记号。每个音可附延音线、指法和第一段的简短歌词。按音高从高到低排列，同一音的指法用斜线按原顺序分隔。无弦位时可只输出五线谱。

[Worker.test_chord_member_labels](../../../sdk/python/tests/test_conversion_worker.py) · `demo["fixture"](moving=True, phrasing=True, tied_chords=True, multiple_words=True, fingering=True)`

| Pitch / 音高 / Altura / 音高 | Fingering / 運指 / Digitación / 指法 | Lyric / 歌詞 / Letra / 歌词 |
|---|---|---|
| G4 | 4 | Sol |
| E4 | 2/3 | Mi |
| C4 | 1 | Do |

`report.chordFingerings = 9` · `report.chordLyrics = 9` · 6 strings · 4 pages

[Worker.test_pdf_chord_ties](../../../sdk/python/tests/test_conversion_worker.py) · `demo["fixture"](moving=True, phrasing=True, tied_chords=True)` · C4 E4 G4 · 16 bars · 6 strings · 3 pages

| Measures / 小節 / Compases / 小节 | 2–3 | 4–5 | 5–6 |
|---|---|---|---|
| Chord ties / 和音のタイ / Ligaduras / 和弦延音线 | 3 | 3 | 3 |
| Arcs / 弧 / Arcos / 弧线 | 6 | 3 | 6 |

`report.chordTieStarts = 9` · `report.chordLyrics = 3`

<a id="playing"></a>
## Playing indications · 運指と弦・フレット · Digitación y posiciones · 指法与弦品

- English · Each written note can carry ordered fingerings above the staff. A circled string number and fret appear above the fingering. Open strings show fr. 0. Tied segments can have separate indications. The exporter refuses a measure too wide for the page. Optional paired TAB uses the same positions below each staff. [TAB](../conversion-host/README.md#paired-tab)
- 日本語　音符の上に運指を記載順に並べ、その上に丸囲みの弦番号とフレット番号を印刷します。開放弦は fr. 0 です。タイでつないだ後の音にも別の指定ができます。小節がページ幅に収まらない場合は出力を停止します。設定すると、各段の下に同じ弦・フレットでTAB譜を併記します。 [TAB](../conversion-host/README.md#paired-tab)
- Español · La digitación aparece en el orden escrito. Encima se muestran la cuerda en un círculo y el traste. Una cuerda al aire indica fr. 0. Las notas ligadas pueden llevar indicaciones distintas. Si el compás no cabe, se detiene la exportación. La tablatura opcional muestra esas posiciones debajo del pentagrama. [TAB](../conversion-host/README.md#paired-tab)
- 中文 · 按原顺序在音符上方打印指法，再在上方标注带圈弦号及品位。空弦标为 fr. 0。延音线后可单独标注。若小节超出页宽则停止导出。可在五线谱下方按相同弦号和品位附加指板谱。 [TAB](../conversion-host/README.md#paired-tab)

[Adopted part example](../conversion-host/check_adopted_part.py) · Windows x64 · ReportLab 4.4.10 · 16 measures on one A4 page. The existing unmarked example is unchanged.

```json
{"technical":{"fingerings":["1","3"],"stringNumber":1,"fret":2}}
```

`report.fingeringEvents` and `report.stringFretEvents` count marked events when technical indications are present. Run `python examples/sdk/conversion-host/check_adopted_part.py` with the PDF extra.

## Verification / 検証 / Verificación / 验证

Windows x64 · CPython 3.12.14 · [ReportLab 4.4.9, BSD](https://pypi.org/project/reportlab/4.4.9/) · pypdf 6.21.4 · Poppler. [Recognition fixture prerequisites](../score-recognition/README.md) · [Replay](check.py)

```sh
python -m unittest discover -s sdk/python/tests -p test_score_pdf.py
python examples/sdk/score-pdf/check.py
```

Machine-assisted translations · 機械翻訳併用 · Traducción asistida · 机器辅助翻译
