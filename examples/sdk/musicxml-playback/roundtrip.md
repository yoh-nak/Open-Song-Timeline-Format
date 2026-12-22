# MusicXML 4.0 ↔ OSTF Core 6.0

[English](#guide) · [日本語](#guide.ja) · [Español](#guide.es) · [简体中文](#guide.zh)

[Independent piano input .musicxml](piano-input.musicxml) · [Single staff .ostf](melody-export.ostf) · [CLI](../../../sdk/API_REFERENCE.md#import-musicxml) · [Tests](../../../sdk/python/tests/test_musicxml_export.py)

```sh
ostf-convert import-musicxml examples/sdk/musicxml-playback/piano-input.musicxml piano.ostf
ostf-convert export-musicxml piano.ostf replay.musicxml
ostf-convert import-musicxml replay.musicxml replay.ostf
```

| 3/4 · ♩ = 96.5 | 1 | 2 | 3 |
|---|---|---|---|
| G · staff 1 | C4 + E4 | ↓ | 𝄽 |
| F · staff 2 | C3 → | C3 + G3 (voice 1) | 𝄽 |

<a id="guide"></a>
## English

Experimental Python CLI on develop. Import creates a new standalone score without a base file. The G3 in the diagram belongs to voice 1 and appears on the lower staff. C3 sounds once for two beats. The sample converts four divisions per quarter to 480 PPQ exactly. After normalization the second import reproduces the first Core bytes.

One part with one or two voices on one staff, or piano with two staves. The checked subset covers chords, rests, ties, dots, triplets, quintuplets, pickups, meter changes and opening tempo. Import regenerates IDs and clip layout. Missing title, single-staff clef and voice default to part name, treble and voice 1. A bare sound tempo or a printed undotted quarter mark supplies the other tempo representation. The command compares the normalized XML tree after re-export and refuses differences, including unsupported layout and alternate rhythmic spellings. No MXL, lyrics, repeats, multiple parts or host certification. Retain the original.

<a id="guide.ja"></a>
## 日本語

開発版のPython CLIによる実験段階の相互変換です。元になるOSTFがなくてもMusicXMLから新規スコアを作れます。図のG3は第1声のまま下段に表示され、C3は2拍続けて1回だけ鳴ります。入力の四分音符あたり4分割を480 PPQに正確に変換します。この例では再書出後の取込で最初のOSTFとバイト単位で一致します。

1パートの1段譜（1〜2声）またはピアノ2段譜が対象です。和音、休符、タイ、付点、3連符・5連符、弱起、拍子変更、冒頭テンポを検証しました。IDとクリップ構成は再生成します。曲名、1段譜の音部記号、声部番号を省略した場合は、それぞれパート名、ト音記号、第1声を補います。冒頭の再生テンポまたは付点なしの四分音符の速度記号からもう一方を補います。

取込時に再書出して、分割数などをそろえたXMLの構造を比較します。表記が異なるリズムや未対応のレイアウトなど、再現できない内容があれば保存を停止します。圧縮MXL、歌詞、反復、複数パートは対象外です。外部楽譜ソフトでの動作は未検証です。原本は保管してください。

<a id="guide.es"></a>
## Español

CLI experimental de Python en desarrollo. Crea una partitura independiente. Sol3 conserva la voz 1 en el pentagrama inferior. Do3 dura dos pulsos. El ejemplo convierte cuatro divisiones por negra a 480 PPQ y recupera los mismos bytes de Core en la segunda importación.

Una parte con una o dos voces o piano en dos pentagramas. Admite acordes, silencios, ligaduras de prolongación, puntillos, tresillos, quintillos, anacrusa, cambios de compás y tempo inicial. Se regeneran identificadores y clips. Se pueden completar título, clave de sol, voz 1 y tempo de negra. Se rechaza cualquier diferencia del árbol XML normalizado tras reexportar, incluidas otras grafías rítmicas. Sin MXL, letra, repeticiones, varias partes ni verificación en editores. Conserve el original.

<a id="guide.zh"></a>
## 简体中文

开发版 Python 命令行的实验性双向转换，可直接新建独立乐曲。图中 G3 属于第一声部，显示在下谱表。C3 持续两拍。示例将每四分音符 4 个单位精确转换为 480 PPQ，再次导入时 Core 字节一致。

支持一个乐部的单谱表一至两个声部或钢琴双谱表，包括和弦、休止符、延音线、附点、三连音、五连音、弱起、变拍号和起始速度。重新生成标识符和片段。可补充标题、高音谱号、第一声部和四分音符速度。重新导出后比较规范化的 XML 树，不一致时停止保存，包括不支持的节奏写法和布局。不含 MXL、歌词、反复和多乐部，未验证外部编辑器。请保留原件。

[MusicXML 4.0 XSD replay](export.md#en) · Windows x64 · CPython 3.12.14 · lxml 6.1.1 · Machine-assisted translations / 機械翻訳併用 / Traducciones asistidas / 机器辅助翻译
