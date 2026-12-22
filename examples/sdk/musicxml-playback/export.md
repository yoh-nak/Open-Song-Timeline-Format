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

<a id="en"></a>
## English

Use the develop Python SDK to open a melody in a notation editor. The sample holds G4 across the first barline from tick 1440 to 2400. The two tied fragments sound as one note. Output is a new UTF-8 score-partwise file. The printed opening mark is derived from playback BPM. Identifiers and source formatting stay in OSTF.

Use single-staff output from `stage_notation_melody` with one or two voices. Chords, rests, dots, ties, triplets, quintuplets, pickups and supported meter changes are included. Keep the SDK field order. Unsupported content such as repeats, lyric extensions, extra marks or misaligned parts stops export. Keep the original for editing. MXL, arbitrary OSTF scores and a full reverse conversion are outside this command.

<a id="ja"></a>
## 日本語

開発版のPython SDKで作ったメロディーを楽譜ソフトに渡す例です。表のG4は1440 tickで始まり、最初の小節線を越えて2400 tickまで続きます。書出後はタイでつないだ2音で、発音は1回です。UTF-8のscore-partwise形式で新規ファイルを作り、冒頭の再生テンポからメトロノーム記号を生成します。元のIDとJSONの書式はOSTF側に残ります。

`stage_notation_melody` の1段譜・1〜2声の出力を、SDKのフィールド順で渡します。和音、休符、付点、タイ、3連符、5連符、弱起、対応する拍子変更を扱えます。反復、歌詞の伸長線、追加の記号、小節のずれたパートなどがある場合は書き出しを停止します。MXL、任意のOSTFスコア、楽譜全体の逆変換は対象外です。編集用には元のスコアを残してください。

<a id="es"></a>
## Español

El SDK de Python en desarrollo genera un archivo nuevo UTF-8 score-partwise. En el ejemplo, Sol4 suena una vez entre los ticks 1440 y 2400 gracias a una ligadura entre compases. El tempo inicial genera una marca de metrónomo. Conserve el OSTF para editar y preservar los identificadores.

Se admite la salida de `stage_notation_melody` en el orden del SDK con un pentagrama y una o dos voces, acordes, silencios, puntillos, ligaduras de prolongación, tresillos, quintillos, anacrusa y cambios de compás. Se rechazan repeticiones, prolongaciones de letra, marcas adicionales y partes desalineadas. No incluye MXL ni la conversión inversa completa.

<a id="zh"></a>
## 简体中文

开发版 Python SDK 新建 UTF-8 score-partwise 文件。示例中 G4 从第 1440 tick 持续到第 2400 tick，跨小节的两个音符由延音线连接，只发音一次。起始播放速度生成节拍器标记。请保留原始 OSTF 以便编辑并保留标识符。

按 SDK 字段顺序提供 `stage_notation_melody` 生成的单谱表一至两个声部。支持和弦、休止符、附点、延音线、三连音、五连音、弱起和拍号变化。遇到反复、歌词延长线、额外记号或小节未对齐的乐部时停止导出。不含 MXL 和完整逆向转换。

## Verification / 検証 / Verificación / 验证

Windows x64 · Python 3.12.14 · lxml 6.1.1 · [W3C MusicXML v4.0](https://github.com/w3c/musicxml/tree/v4.0/schema)

Set `OSTF_MUSICXML_XSD` to the local `musicxml.xsd` alongside `xml.xsd` and `xlink.xsd` to enable independent schema validation. The SDK needs only the standard library. Without this setting the test still reconstructs pitches and note gates, checks opening tempo reuse, refusals, output identity and overwrite protection.

```sh
python sdk/python/tests/test_musicxml_export.py
```

143 successful exports including repeat runs · 136 eighth-grid intervals · sample SHA-256 `a36c6ea0c88e4403d1cc2ca864baa2f8d2286923653622bdce9640185a4b06ad`

Machine-assisted translations · 機械翻訳併用 · Traducciones asistidas · 机器辅助翻译
