# OSTF → MusicXML 4.0

[MusicXML ↔ OSTF · 相互変換 · Intercambio · 双向转换](roundtrip.md)

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)

[Core 6.0 .ostf](melody-export.ostf) → [MusicXML 4.0 .musicxml](melody-export.musicxml) · [CLI](../../../sdk/API_REFERENCE.md#export-musicxml) · [Tests](../../../sdk/python/tests/test_musicxml_export.py)

```sh
ostf-convert export-musicxml examples/sdk/musicxml-playback/melody-export.ostf result.musicxml
```

| 480 PPQ | 1 · 4/4 | 2 · 3/4 | 3 · 3/4 |
|---|---|---|---|
| 1 | C4 + E4 · G4 → | → G4 | A4 ♩. |
| 2 | C3 | D3 | 𝄻 |

<a id="export"></a>
<a id="en"></a>
## English

Use the develop Python SDK to open a melody in a notation editor. The sample holds G4 across the first barline from tick 1440 to 2400. The two tied fragments sound as one note. Output is a new UTF-8 score-partwise file. The printed opening mark is derived from playback BPM. Identifiers and source formatting stay in OSTF.

The stable develop CLI contract covers 1–8 aligned SDK parts, one or two voices per part, single staff or piano, 1–64 bars at 480 PPQ. Keep the SDK field order. Chords, grouped rests, ties, dotted notes, triplets, quintuplets, pickups, meter changes and text verses are supported. Preserve the original for editing. Repeats, phonetics, lyric extensions, arbitrary layouts and multi-resource MXL are outside the profile.

Before saving, the CLI reopens the candidate and checks timing, pitches, staves, written events and lyric bindings. Input, output and reconstructed Core must each fit 1 MiB. An unverifiable score can now fail before writing. Read the additive `projectionChecked` field in report v1. Existing files are never replaced. For [single-score MXL and import](roundtrip.md#guide), use the same score profile. External editors were not tested.

<a id="export.ja"></a>
<a id="ja"></a>
## 日本語

開発版のPython SDKで作ったメロディーを楽譜ソフトに渡す例です。表のG4は1440 tickで始まり、最初の小節線を越えて2400 tickまで続きます。書出後はタイでつないだ2音で、発音は1回です。UTF-8のscore-partwise形式で新規ファイルを作り、冒頭の再生テンポからメトロノーム記号を生成します。元のIDとJSONの書式はOSTF側に残ります。

開発版Python CLIの安定保証は、SDKのフィールド順で記録した480 PPQ、1〜64小節、小節がそろった1〜8パート、各1〜2声のスコアに適用します。1段譜とピアノ大譜表、和音、休符の区切り、タイ、付点、3連符・5連符、弱起、拍子変更、複数番の歌詞に対応します。反復、発音記号、歌詞の伸長線、任意のレイアウト、複数素材を含むMXLは対象外です。

保存前に出力候補を読み直し、時間位置・音高・譜表・記譜内容・歌詞の対応を元のスコアと照合します。入力・出力・再構築したCoreはそれぞれ1 MiBまでです。従来書き出せたスコアでも、照合できなければ保存を停止します。既存ファイルは上書きしません。成功時はバージョン1のレポートに `projectionChecked: true` が加わります。[単一楽譜のMXLと相互変換](roundtrip.md#guide.ja)も同じ範囲に対応します。外部楽譜ソフトの動作は未検証です。

<a id="export.es"></a>
<a id="es"></a>
## Español

El SDK de Python en desarrollo genera un archivo nuevo UTF-8 score-partwise. En el ejemplo, Sol4 suena una vez entre los ticks 1440 y 2400 gracias a una ligadura entre compases. El tempo inicial genera una marca de metrónomo. Conserve el OSTF para editar y preservar los identificadores.

La garantía estable de la CLI de desarrollo cubre de 1 a 8 partes alineadas, una o dos voces por parte, pentagrama simple o piano, de 1 a 64 compases a 480 PPQ y el orden de campos del SDK. Admite acordes, silencios agrupados, ligaduras, puntillos, tresillos, quintillos, anacrusas, cambios de compás y estrofas. No incluye repeticiones, fonemas, prolongaciones de letra, maquetación arbitraria ni MXL con recursos adicionales.

Antes de guardar se vuelven a leer y comparar tiempos, alturas, pentagramas, notación y letras. Entrada, salida y Core reconstruido tienen un límite individual de 1 MiB. Se rechazan resultados que antes podían guardarse sin verificar. No se sobrescriben archivos. El informe v1 añade `projectionChecked: true`. El mismo perfil se aplica a [MXL de una partitura y a la importación](roundtrip.md#guide.es). No se probaron editores externos.

<a id="export.zh"></a>
<a id="zh"></a>
## 简体中文

开发版 Python SDK 新建 UTF-8 score-partwise 文件。示例中 G4 从第 1440 tick 持续到第 2400 tick，跨小节的两个音符由延音线连接，只发音一次。起始播放速度生成节拍器标记。请保留原始 OSTF 以便编辑并保留标识符。

开发版 Python CLI 的稳定保证适用于按 SDK 字段顺序保存的 480 PPQ 乐曲，1 至 64 小节、1 至 8 个对齐的乐部，每个乐部 1 至 2 个声部。支持单谱表、钢琴大谱表、和弦、休止符分组、延音线、附点、三连音、五连音、弱起、拍号变化和多段歌词。不含反复、音标、歌词延长线、任意排版及多资源 MXL。

保存前重新读取候选文件，核对时间、音高、谱表、记谱内容和歌词对应关系。输入、输出和重建的 Core 各限 1 MiB。以前能写出的文件若无法核对，现在会停止保存。不会覆盖已有文件。版本 1 的报告新增 `projectionChecked: true`。[单份乐谱 MXL 和导入](roundtrip.md#guide.zh)适用同一范围。未验证外部编辑器。

### Percussion · 打楽器 · Percusión · 打击乐

- English · One percussion staff, one voice, explicit channel 10. F4 and G5 are staff positions. The example plays MIDI keys 36 and 42. An x head stays on the second hit. Mixed parts and tied percussion are unsupported.
- 日本語　打楽器1段・1声でMIDI第10チャンネルを明示します。譜面上の位置はF4とG5、再生するMIDI番号は36と42です。2音目の×符頭を保持します。ほかのパートとの混在や打楽器のタイは未対応です。
- Español · Un pentagrama de percusión y una voz con canal 10 explícito. F4 y G5 indican posiciones gráficas. Suenan las notas MIDI 36 y 42. Se conserva la cabeza en x del segundo golpe. Sin mezcla de partes ni ligaduras de prolongación.
- 中文 · 单行打击乐谱、单声部，明确指定 MIDI 通道 10。F4 和 G5 表示谱面位置，实际播放 MIDI 36 和 42。保留第二音的叉形符头。不支持混合声部或打击乐延音线。

[check_notation_drums.py](../conversion-host/check_notation_drums.py) · [API](../../../sdk/API_REFERENCE.md)

```sh
python examples/sdk/conversion-host/check_notation_drums.py
```

### [Fingering · 運指 · Digitación · 指法](roundtrip.md#technical)

- English · Preserve plain fingering text and string/fret pairs at each written note. Bends and fingering attributes are unsupported.
- 日本語　各音符の運指の文字列と弦・フレットの組を保持します。ベンドや運指の追加属性は未対応です。
- Español · Se conservan el texto de digitación y el par cuerda/traste por nota. No se admiten estiramientos ni atributos de digitación.
- 中文 · 每个音符保留指法文本及弦号与品位组合。暂不支持推弦或指法附加属性。

## Verification / 検証 / Verificación / 验证

Windows x64 · Python 3.12.14 · lxml 6.1.1 · [W3C MusicXML v4.0](https://github.com/w3c/musicxml/tree/v4.0/schema)

Set `OSTF_MUSICXML_XSD` to the local `musicxml.xsd` alongside `xml.xsd` and `xlink.xsd` to enable independent schema validation. The SDK needs only the standard library. Without this setting the test still reconstructs pitches and note gates, checks opening tempo reuse, refusals, output identity and overwrite protection.

```sh
python sdk/python/tests/test_musicxml_export.py
python examples/sdk/musicxml-playback/check_export_cli.py
```

[Installed CLI check](check_export_cli.py) · [7 baseline outputs](export-baseline.json) · 23 tests with XSD · 136 eighth-grid intervals · sample SHA-256 `a36c6ea0c88e4403d1cc2ca864baa2f8d2286923653622bdce9640185a4b06ad`

Machine-assisted translations · 機械翻訳併用 · Traducciones asistidas · 机器辅助翻译
