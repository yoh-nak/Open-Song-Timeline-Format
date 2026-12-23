# MusicXML 4.0 ↔ OSTF Core 6.0

[English](#guide) · [日本語](#guide.ja) · [Español](#guide.es) · [简体中文](#guide.zh)

[Rests · 休符 · Silencios · 休止符 .musicxml](rests-input.musicxml) · [Triad · 三和音 · Tríada · 三和弦 .musicxml](chord-input.musicxml) · [Dotted · 複付点 · Doble puntillo · 复附点 .musicxml](dotted-input.musicxml) · [Choir · 合唱譜 · Coro · 合唱谱 .musicxml](choir-input.musicxml) · [Flute + piano .musicxml](ensemble-input.musicxml) · [Independent piano input .musicxml](piano-input.musicxml) · [Single staff .ostf](melody-export.ostf) · [CLI](../../../sdk/API_REFERENCE.md#import-musicxml) · [Tests](../../../sdk/python/tests/test_musicxml_export.py)

```sh
ostf-convert import-musicxml examples/sdk/musicxml-playback/rests-input.musicxml rests.ostf
ostf-convert export-musicxml rests.ostf rests.musicxml
ostf-convert import-musicxml rests.musicxml rests-back.ostf

ostf-convert import-musicxml examples/sdk/musicxml-playback/chord-input.musicxml chord.ostf
ostf-convert export-musicxml chord.ostf chord.musicxml
ostf-convert import-musicxml chord.musicxml chord-back.ostf

ostf-convert import-musicxml examples/sdk/musicxml-playback/dotted-input.musicxml dotted.ostf
ostf-convert export-musicxml dotted.ostf dotted.musicxml
ostf-convert import-musicxml dotted.musicxml dotted-back.ostf

ostf-convert import-musicxml examples/sdk/musicxml-playback/choir-input.musicxml choir.ostf
ostf-convert export-musicxml choir.ostf choir.musicxml
ostf-convert import-musicxml choir.musicxml choir-back.ostf

ostf-convert import-musicxml examples/sdk/musicxml-playback/ensemble-input.musicxml ensemble.ostf
ostf-convert export-musicxml ensemble.ostf ensemble.musicxml
ostf-convert import-musicxml ensemble.musicxml ensemble-back.ostf

ostf-convert import-musicxml examples/sdk/musicxml-playback/piano-input.musicxml piano.ostf
ostf-convert export-musicxml piano.ostf replay.musicxml
ostf-convert import-musicxml replay.musicxml replay.ostf
```

| 3/4 · ♩ = 96.5 | 1 | 2 | 3 |
|---|---|---|---|
| Flute · 12 divisions | 𝄽 | A4 | 𝄽 |
| Piano · G · 4 divisions | C4 + E4 | ↓ | 𝄽 |
| F · staff 2 | C3 → | C3 + G3 (voice 1) | 𝄽 |

| Choir · 3/4 | 1 | 2 | 3 |
|---|---|---|---|
| Soprano · 1 | あ | さ | 𝄽 |
| Soprano · 2 | morn- | ing | 𝄽 |
| Alto · 1 | 𝄽 | 光 & 風 → | → |

<a id="guide"></a>
## English

[◎ Stable Python CLI export and migration](export.md#en)

In `rests-input.musicxml`, two eighth rests precede D4. A dotted quarter rest and an eighth rest follow it. The next silent bar retains two half rests. Each voice keeps its own grouping. Custom rests start on a sixteenth grid within a bar outside tuplet beats.

In `chord-input.musicxml`, C4, E4 and G4 sound together from tick 240 to 1200. Each half note becomes an eighth, a quarter and an eighth tied together. Only the attack of E4 carries “海”. Use up to eight distinct pitches in ascending order with equal durations. `splitNoteCount` counts pitches, so it is 3 on import and 0 on reimport.

The choir example keeps two verses on the same soprano notes. Each track and verse has its own vocal voice. The alto half note on beat two of 3/4 becomes two tied quarters with the lyric only on the first. The import report shows `splitNoteCount` of 1, then 0 on reimport. In `dotted-input.musicxml`, an eighth rest precedes a double-dotted half. Export ties an eighth to a dotted half. The lyric stays on the attack, with one sounding note from tick 240 to 1920. Styled dots cannot be split. Preserve both written text and vocal alignments when editing. One plain text per attack and verse is supported, including syllabic values and language tags. Phonemes, elisions and extensions are refused.

Stable Python CLI profile on develop. Import creates a new standalone score without a base file. The G3 in the diagram belongs to voice 1 and appears on the lower staff. C3 sounds once for two beats. The sample converts four divisions per quarter to 480 PPQ exactly. After normalization the second import reproduces the first Core bytes.

Use 1–8 aligned parts with one or two voices each. In the ensemble above the flute enters on beat two. Its 12 divisions and the piano’s 4 divisions per quarter map to 480 PPQ. Parts must agree on meter changes, pickup and measure lengths. Only the first part needs an opening tempo. Preserve the generated part prefixes for re-export. The checked subset covers chords, rests, ties, dots, triplets, quintuplets, pickups, meter changes and opening tempo. Import regenerates IDs and clip layout. Missing title, single-staff clef and voice default to part name, treble and voice 1. A bare sound tempo or a printed undotted quarter mark supplies the other tempo representation. The command compares the normalized XML tree after re-export and refuses differences, including unsupported layout and other unsupported rhythmic spellings. No lyric extensions, repeats, independent meters or host certification. Retain the original.

<a id="guide.ja"></a>
## 日本語

[◎ Python CLI書出の安定保証と移行上の注意](export.md#ja)

`dotted-input.musicxml` では八分休符の後の複付点二分音符を、八分音符と付点二分音符に分けてタイでつなぎます。「空」は先頭だけに付き、240〜1920ティックの間に発音する音は1つです。表示位置や色を指定した付点の分割は対象外です。

`rests-input.musicxml` では、八分休符2つの後に「星」を歌い、続いて付点四分休符と八分休符を置きます。次の小節は二分休符2つのままです。休符の区切りは声部ごとに保持します。明示する休符は小節内の十六分音符単位の位置から始め、連符の拍を避けてください。

`chord-input.musicxml` ではド・ミ・ソが240ティック目に同時に始まり、1200ティック目に終わります。各二分音符を八分・四分・八分音符に分け、タイでつなぎます。「海」はミの先頭にだけ付きます。異なる音高を低い順に最大8音まで並べ、長さをそろえてください。`splitNoteCount` は分割した構成音の数なので、初回は3、再取込は0です。

合唱例ではソプラノの同じ音符に日本語の1番と英語の2番が付き、歌唱用の声はトラックと番ごとに分かれます。アルトの3/4拍子の第2拍から始まる二分音符は、タイでつないだ四分音符2つになります。「光 & 風」は先頭にだけ付きます。小節内で分割した元の単音の数を示す `splitNoteCount` は初回が1、再取込が0です。各番は発音開始音ごとにテキスト1つで、音節区分と言語タグを保持します。楽譜の歌詞と歌唱用の歌詞を編集するときは両方の内容をそろえてください。発音指定、複数音節の連結、伸長線は変換を拒否します。

開発版のPython CLIによる対応範囲を定めた相互変換です。元になるOSTFがなくてもMusicXMLから新規スコアを作れます。図のG3は第1声のまま下段に表示され、C3は2拍続けて1回だけ鳴ります。入力の四分音符あたり4分割を480 PPQに正確に変換します。この例では再書出後の取込で最初のOSTFとバイト単位で一致します。

1〜8パート、各パートは1段譜（1〜2声）またはピアノ2段譜に対応します。合奏例では四分音符をフルートは12分割、ピアノは4分割し、どちらも480 PPQに換算します。フルートは2拍目だけ鳴ります。拍子変更・弱起・小節長をそろえ、冒頭テンポは先頭パートに指定します。再書出のためにパートごとのID接頭辞と順序を保ってください。和音、休符、タイ、付点、3連符・5連符、弱起、拍子変更、冒頭テンポを検証しました。IDとクリップ構成は再生成します。曲名、1段譜の音部記号、声部番号を省略した場合は、それぞれパート名、ト音記号、第1声を補います。冒頭の再生テンポまたは付点なしの四分音符の速度記号からもう一方を補います。

取込時に再書出して、分割数などをそろえたXMLの構造を比較します。対応範囲外のリズム表記や未対応のレイアウトなど、再現できない内容があれば保存を停止します。歌詞の伸長線、反復、パートごとに異なる拍子は対象外です。外部楽譜ソフトでの動作は未検証です。原本は保管してください。

<a id="guide.es"></a>
## Español

[◎ Garantía de exportación de la CLI de Python y migración](export.md#es)

En `dotted-input.musicxml`, tras un silencio de corchea, la blanca con doble puntillo se escribe como una corchea ligada a una blanca con puntillo. La letra queda en el único ataque, con sonido del tick 240 al 1920. No se dividen puntillos con atributos de estilo.

En `rests-input.musicxml`, dos silencios de corchea preceden al re. Le siguen un silencio de negra con puntillo y uno de corchea. El compás siguiente conserva dos silencios de blanca. Cada voz mantiene su agrupación dentro del compás, con inicios en la rejilla de semicorcheas fuera de los grupos irregulares.

En `chord-input.musicxml`, do, mi y sol suenan del tick 240 al 1200. Cada blanca se divide en corchea, negra y corchea ligadas. Solo el ataque de mi lleva «海». Use hasta ocho alturas distintas en orden ascendente y de igual duración. `splitNoteCount` cuenta las notas divididas, 3 al importar y 0 al reimportar.

El coro conserva dos estrofas en las mismas notas de soprano. Cada pista y estrofa tiene su propia voz. La blanca de contralto en el segundo pulso de 3/4 se convierte en dos negras ligadas con la letra solo en la primera. El campo `splitNoteCount` cuenta las notas individuales divididas dentro del compás. Vale 1 al importar y 0 al reimportar. Mantenga sincronizados el texto escrito y las alineaciones vocales. Se admiten sílabas e idioma, sin fonemas, elisiones ni prolongaciones.

Perfil estable de la CLI Python en desarrollo. Crea una partitura independiente. Sol3 conserva la voz 1 en el pentagrama inferior. Do3 dura dos pulsos. El ejemplo convierte cuatro divisiones por negra a 480 PPQ y recupera los mismos bytes de Core en la segunda importación.

De 1 a 8 partes con una o dos voces cada una. La flauta entra en el segundo pulso. Las divisiones 12 y 4 se convierten a 480 PPQ. Alinee anacrusa, compases y cambios de compás. El tempo inicial va en la primera parte. Conserve los prefijos de los identificadores. Admite acordes, silencios, ligaduras de prolongación, puntillos, tresillos, quintillos, anacrusa, cambios de compás y tempo inicial. Se regeneran identificadores y clips. Se pueden completar título, clave de sol, voz 1 y tempo de negra. Se rechaza cualquier diferencia del árbol XML normalizado tras reexportar, incluidas las grafías rítmicas no admitidas. Sin prolongaciones de letra, repeticiones, compases independientes ni verificación en editores. Conserve el original.

<a id="guide.zh"></a>
## 简体中文

[◎ Python CLI 导出稳定保证及迁移说明](export.md#zh)

在 `dotted-input.musicxml` 中，八分休止符后的复附点二分音符拆成八分音符和附点二分音符，用延音线连接。歌词仅保留在起音处，从第 240 到第 1920 刻度只发音一次。不拆分带样式属性的附点。

在 `rests-input.musicxml` 中，两个八分休止符后是 D4，接着是一个附点四分休止符和一个八分休止符。下一小节保留两个二分休止符。每个声部独立保留分组。指定的休止符须在小节内从十六分音符网格开始，避开连音组所在的拍。

在 `chord-input.musicxml` 中，C4、E4、G4 从第 240 到第 1200 刻度同时发声。每个二分音符拆成用延音线连接的八分、四分和八分音符。“海”只保留在 E4 的起音上。请按音高升序排列最多八个不同的等长音。`splitNoteCount` 统计拆分的原音数量，首次导入为 3，再次导入为 0。

合唱谱在相同的女高音音符上保留两段歌词，每条轨道的每段歌词对应独立的歌唱声部。女低音在 3/4 拍第二拍开始的二分音符拆分为两个用延音线相连的四分音符，歌词只出现在首音。`splitNoteCount` 统计小节内被拆分的原始单音数，首次导入为 1，再次导入为 0。每段每个起音支持一个文本、音节类型和语言标签。编辑时请同步谱面和歌唱歌词。不支持音素、连音省略或歌词延长线。

开发版 Python 命令行的限定范围稳定双向转换，可直接新建独立乐曲。图中 G3 属于第一声部，显示在下谱表。C3 持续两拍。示例将每四分音符 4 个单位精确转换为 480 PPQ，再次导入时 Core 字节一致。

支持 1 至 8 个乐部，每个乐部可为单谱表一至两个声部或钢琴双谱表。长笛在第二拍进入，长笛和钢琴分别按每四分音符 12 和 4 个单位换算为 480 PPQ。各乐部的弱起、小节长度及变拍号应一致，起始速度写在第一乐部。请保留各乐部的标识符前缀。支持的内容，包括和弦、休止符、延音线、附点、三连音、五连音、弱起、变拍号和起始速度。重新生成标识符和片段。可补充标题、高音谱号、第一声部和四分音符速度。重新导出后比较规范化的 XML 树，不一致时停止保存，包括不支持的节奏写法和布局。不含歌词延长线、反复和独立拍号，未验证外部编辑器。请保留原件。

[MusicXML 4.0 XSD replay](export.md#en) · Windows x64 · CPython 3.12.14 · lxml 6.1.1 · Machine-assisted translations / 機械翻訳併用 / Traducciones asistidas / 机器辅助翻译

## MXL · [Tests](../../../sdk/python/tests/test_musicxml_container.py)

```sh
ostf-convert export-mxl examples/sdk/musicxml-playback/melody-export.ostf score.mxl
ostf-convert import-musicxml score.mxl restored.ostf
```

- EN · One score. Archive and XML each ≤1 MiB, UTF-8 manifest ≤16 KiB. Stored or deflated files only. Extra resources or CRC failures stop conversion. The report separates archive and inner XML digests.
- 日本語 · 楽譜は1点。ZIPとXMLはそれぞれ1 MiB以内、UTF-8の格納先一覧は16 KiB以内です。無圧縮またはDeflateに対応し、追加素材やCRC不一致があれば保存を止めます。ZIPと内部XMLのハッシュを分けて報告します。
- ES · Una partitura. ZIP y XML de hasta 1 MiB cada uno, índice UTF-8 de hasta 16 KiB. Solo almacenamiento directo o Deflate. Se rechazan recursos adicionales y errores CRC. El informe distingue los hashes del ZIP y del XML.
- 中文 · 单份乐谱。ZIP 和 XML 各限 1 MiB，UTF-8 清单限 16 KiB。仅接受存储或 Deflate。额外资源或 CRC 错误会中止保存。分别报告 ZIP 和内部 XML 的哈希值。
