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

For a B-flat instrument choose `chordReference=concert` to keep Cmaj7/E as supplied, or `written` to import it as concert Bbmaj7/D. Choose the reference again on export. Mid-score interval changes are unsupported. [check_notation_harmony.py](../conversion-host/check_notation_harmony.py)

Written D4 on a B-flat instrument sounds as C4. The staff keeps D major while the song uses concert C major. Set transposition once per part. All parts must agree on concert keys and their positions.  [check_notation_transpose.py](../conversion-host/check_notation_transpose.py)

D-flat and C-sharp keep distinct spellings at the same sounding pitch. D major changes to B-flat minor at tick 1920, the start of bar two. Specify major or minor in all parts from the opening, with up to seven sharps or flats. Repeated identical clefs at a key change are omitted with a warning.  [check_notation_keys.py](../conversion-host/check_notation_keys.py)

Harmony and sections last until the next like mark or the end. Cmaj7/E spans ticks 0–2400, Bbm spans 2400–3840. The second section starts at tick 1920. Plain rehearsal labels at bar lines become section names. [check_notation_symbols.py](../conversion-host/check_notation_symbols.py)

The example changes to 96, 112.125, 80 and 120 BPM at ticks 0, 240, 1920 and 2400. Use up to 256 steps including the opening. Place later quarter directions before notes with matching playback and exact bar offsets at 480 PPQ. No ramps. [check_notation_tempos.py](../conversion-host/check_notation_tempos.py)

An opening dotted quarter at 64 gives 96 quarter BPM. Whole, half, quarter and eighth beats support one optional dot. In the example divisions change from 4 to 12 at measure 2. A half note of 24 units starts at tick 1920 and lasts 960 ticks. Export uses quarter beats and 480 PPQ. Conflicting playback tempo and inexact conversions are rejected. [check_notation_clock.py](../conversion-host/check_notation_clock.py)

[◎ Stable Python CLI export and migration](export.md#en)

In `rests-input.musicxml`, two eighth rests precede D4. A dotted quarter rest and an eighth rest follow it. The next silent bar retains two half rests. Each voice keeps its own grouping. Custom rests start on a sixteenth grid within a bar outside tuplet beats.

In `chord-input.musicxml`, C4, E4 and G4 sound together from tick 240 to 1200. Each half note becomes an eighth, a quarter and an eighth tied together. Only the attack of E4 carries “海”. Use up to eight distinct pitches in ascending order with equal durations. `splitNoteCount` counts pitches, so it is 3 on import and 0 on reimport.

The choir example keeps two verses on the same soprano notes. Each track and verse has its own vocal voice. The alto half note on beat two of 3/4 becomes two tied quarters with the lyric only on the first. The import report shows `splitNoteCount` of 1, then 0 on reimport. In `dotted-input.musicxml`, an eighth rest precedes a double-dotted half. Export ties an eighth to a dotted half. The lyric stays on the attack, with one sounding note from tick 240 to 1920. Styled dots cannot be split. Preserve both written text and vocal alignments when editing. One plain text per attack and verse is supported, including syllabic values and language tags. Phonemes, elisions and extensions are refused.

Stable Python CLI profile on develop. Import creates a new standalone score without a base file. The G3 in the diagram belongs to voice 1 and appears on the lower staff. C3 sounds once for two beats. The sample converts four divisions per quarter to 480 PPQ exactly. After normalization the second import reproduces the first Core bytes.

Use 1–8 aligned parts with one or two voices each. In the ensemble above the flute enters on beat two. Its 12 divisions and the piano’s 4 divisions per quarter map to 480 PPQ. Parts must agree on meter changes, pickup and measure lengths. Only the first part needs an opening tempo. Preserve the generated part prefixes for re-export. The checked subset covers chords, rests, ties, dots, triplets, quintuplets, pickups, meter changes and opening tempo. Import regenerates IDs and clip layout. Missing title, single-staff clef and voice default to part name, treble and voice 1. A bare sound tempo or a printed undotted quarter mark supplies the other tempo representation. The command compares the normalized XML tree after re-export and refuses differences, including unsupported layout and other unsupported rhythmic spellings. No lyric extensions, repeats, independent meters or host certification. Retain the original.

<a id="guide.ja"></a>
## 日本語

変ロ調の楽器のコード Cmaj7/E を読み込む例です。コードがすでに実音なら `chordReference=concert` でそのまま残します。記譜音なら `written` で実音の Bbmaj7/D に変換します。書き出し時にも基準を指定します。曲中の移調量変更は対象外です。 [check_notation_harmony.py](../conversion-host/check_notation_harmony.py)

変ロ調の楽器が譜面のレ（D4）を吹くと、実音はド（C4）です。記譜上のニ長調を譜表に残し、曲全体は実音のハ長調にします。パートごとに冒頭で移調量を指定し、実音の調と転調位置をそろえます。 [check_notation_transpose.py](../conversion-host/check_notation_transpose.py)

変ニと嬰ハは同じ再生音高でも元の音名を保ちます。ニ長調から第2小節の先頭（1920 tick）で変ロ短調に転調します。冒頭と転調先の長調・短調を明記し、全パートでそろえます。調号はフラット7個からシャープ7個まで対応します。転調時の同一音部記号の再掲は省略し、警告を返します。 [check_notation_keys.py](../conversion-host/check_notation_keys.py)

コードとセクションの終わりは、次の同種の記号または曲末です。例では Cmaj7/E が0〜2400 tick、Bbm が2400〜3840 tickで、セクション「サビ & A」は1920 tickからです。小節先頭のリハーサル記号をセクション名として扱います。 [check_notation_symbols.py](../conversion-host/check_notation_symbols.py)

曲中で速度が変わる場合、小節先頭からの距離を480 PPQに換算します。例では0、240、1920、2400 tickで96、112.125、80、120 BPMになります。冒頭を含め256件まで。後続の指定は音符の前に置き、四分音符の表示と再生速度をそろえます。連続変化は対象外です。 [check_notation_tempos.py](../conversion-host/check_notation_tempos.py)

冒頭の付点四分音符が毎分64なら、四分音符換算で96 BPMです。全音符、二分音符、四分音符、八分音符と各付点1つまでを扱います。第2小節の先頭で divisions が4から12に変わる例では、長さ24の二分音符が1920 tickで始まり、960 tick続きます。書出では四分音符と480 PPQに統一します。再生速度と表示速度の不一致や、正確に換算できない値は拒否します。 [check_notation_clock.py](../conversion-host/check_notation_clock.py)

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

Para un instrumento en si bemol, use `chordReference=concert` para conservar Cmaj7/E o `written` para leerlo como Bbmaj7/D de concierto. Elija de nuevo al exportar. No se admiten cambios de intervalo. [check_notation_harmony.py](../conversion-host/check_notation_harmony.py)

En un instrumento en si bemol, el re escrito (D4) suena como do (C4). El pentagrama conserva re mayor y la canción usa do mayor de concierto. Fije el intervalo al inicio de cada parte. Las tonalidades de concierto y sus posiciones deben coincidir.  [check_notation_transpose.py](../conversion-host/check_notation_transpose.py)

Re bemol y do sostenido conservan su escritura aunque suenen igual. Re mayor pasa a si bemol menor al inicio del segundo compás (tick 1920). Indique mayor o menor desde el inicio en todas las partes, hasta siete sostenidos o bemoles. La repetición de la misma clave musical se omite con aviso.  [check_notation_keys.py](../conversion-host/check_notation_keys.py)

Cada acorde o sección dura hasta la siguiente marca del mismo tipo o el final. Cmaj7/E ocupa los ticks 0–2400 y Bbm los ticks 2400–3840. La segunda sección comienza en 1920. Las marcas de ensayo al inicio del compás dan nombre a las secciones. [check_notation_symbols.py](../conversion-host/check_notation_symbols.py)

El ejemplo cambia a 96, 112,125, 80 y 120 BPM en los ticks 0, 240, 1920 y 2400. Hasta 256 cambios incluido el inicio. Indique las negras antes de las notas con idéntico tempo de reproducción y posición exacta desde el inicio del compás a 480 PPQ. Sin rampas. [check_notation_tempos.py](../conversion-host/check_notation_tempos.py)

Una negra con puntillo a 64 equivale a 96 negras por minuto. Se admite redonda, blanca, negra o corchea con un puntillo opcional. Al pasar de 4 a 12 divisiones al inicio del compás 2, una blanca de 24 unidades empieza en el tick 1920 y dura 960 ticks. Se exporta en negras y 480 PPQ. Se rechazan desacuerdos de tempo y conversiones inexactas. [check_notation_clock.py](../conversion-host/check_notation_clock.py)

[◎ Garantía de exportación de la CLI de Python y migración](export.md#es)

En `dotted-input.musicxml`, tras un silencio de corchea, la blanca con doble puntillo se escribe como una corchea ligada a una blanca con puntillo. La letra queda en el único ataque, con sonido del tick 240 al 1920. No se dividen puntillos con atributos de estilo.

En `rests-input.musicxml`, dos silencios de corchea preceden al re. Le siguen un silencio de negra con puntillo y uno de corchea. El compás siguiente conserva dos silencios de blanca. Cada voz mantiene su agrupación dentro del compás, con inicios en la rejilla de semicorcheas fuera de los grupos irregulares.

En `chord-input.musicxml`, do, mi y sol suenan del tick 240 al 1200. Cada blanca se divide en corchea, negra y corchea ligadas. Solo el ataque de mi lleva «海». Use hasta ocho alturas distintas en orden ascendente y de igual duración. `splitNoteCount` cuenta las notas divididas, 3 al importar y 0 al reimportar.

El coro conserva dos estrofas en las mismas notas de soprano. Cada pista y estrofa tiene su propia voz. La blanca de contralto en el segundo pulso de 3/4 se convierte en dos negras ligadas con la letra solo en la primera. El campo `splitNoteCount` cuenta las notas individuales divididas dentro del compás. Vale 1 al importar y 0 al reimportar. Mantenga sincronizados el texto escrito y las alineaciones vocales. Se admiten sílabas e idioma, sin fonemas, elisiones ni prolongaciones.

Perfil estable de la CLI Python en desarrollo. Crea una partitura independiente. Sol3 conserva la voz 1 en el pentagrama inferior. Do3 dura dos pulsos. El ejemplo convierte cuatro divisiones por negra a 480 PPQ y recupera los mismos bytes de Core en la segunda importación.

De 1 a 8 partes con una o dos voces cada una. La flauta entra en el segundo pulso. Las divisiones 12 y 4 se convierten a 480 PPQ. Alinee anacrusa, compases y cambios de compás. El tempo inicial va en la primera parte. Conserve los prefijos de los identificadores. Admite acordes, silencios, ligaduras de prolongación, puntillos, tresillos, quintillos, anacrusa, cambios de compás y tempo inicial. Se regeneran identificadores y clips. Se pueden completar título, clave de sol, voz 1 y tempo de negra. Se rechaza cualquier diferencia del árbol XML normalizado tras reexportar, incluidas las grafías rítmicas no admitidas. Sin prolongaciones de letra, repeticiones, compases independientes ni verificación en editores. Conserve el original.

<a id="guide.zh"></a>
## 简体中文

降 B 乐器使用 `chordReference=concert` 保留实音 Cmaj7/E，或用 `written` 将记谱和弦转换为实音 Bbmaj7/D。导出时再次选择。暂不支持中途更改移调量。 [check_notation_harmony.py](../conversion-host/check_notation_harmony.py)

降 B 乐器记谱 D4，实音 C4。谱表保留 D 大调，歌曲使用实音 C 大调。各声部仅在开头指定移调量，实音调性及转调位置须一致。 [check_notation_transpose.py](../conversion-host/check_notation_transpose.py)

降 D 和升 C 即使音高相同也保留各自的写法。第 2 小节开始（1920 tick）从 D 大调转到降 B 小调。所有声部从开头起须明确指定相同的大调或小调，最多七个升号或降号。转调时省略重复的相同谱号并给出警告。 [check_notation_keys.py](../conversion-host/check_notation_keys.py)

和弦和段落持续到下一同类标记或曲末。Cmaj7/E 占 0–2400 tick，Bbm 占 2400–3840 tick。第二段从 1920 tick 开始。小节开头的排练标记用作段落名。 [check_notation_symbols.py](../conversion-host/check_notation_symbols.py)

示例在第 0、240、1920、2400 tick 处分别设为 96、112.125、80、120 BPM。含开头最多 256 个速度点。后续四分音符速度标记放在音符之前，播放速度须相同，相对小节起点的位置须能精确换算为 480 PPQ。不支持渐变。 [check_notation_tempos.py](../conversion-host/check_notation_tempos.py)

开头附点四分音符每分钟 64 拍等于四分音符每分钟 96 拍。支持全、二分、四分和八分音符，可带一个附点。示例在第 2 小节开头将 divisions 从 4 改为 12，长度为 24 个单位的二分音符从 1920 tick 开始，持续 960 tick。导出采用四分音符和 480 PPQ。拒绝冲突的速度和无法精确换算的时值。 [check_notation_clock.py](../conversion-host/check_notation_clock.py)

[◎ Python CLI 导出稳定保证及迁移说明](export.md#zh)

在 `dotted-input.musicxml` 中，八分休止符后的复附点二分音符拆成八分音符和附点二分音符，用延音线连接。歌词仅保留在起音处，从第 240 到第 1920 刻度只发音一次。不拆分带样式属性的附点。

在 `rests-input.musicxml` 中，两个八分休止符后是 D4，接着是一个附点四分休止符和一个八分休止符。下一小节保留两个二分休止符。每个声部独立保留分组。指定的休止符须在小节内从十六分音符网格开始，避开连音组所在的拍。

在 `chord-input.musicxml` 中，C4、E4、G4 从第 240 到第 1200 刻度同时发声。每个二分音符拆成用延音线连接的八分、四分和八分音符。“海”只保留在 E4 的起音上。请按音高升序排列最多八个不同的等长音。`splitNoteCount` 统计拆分的原音数量，首次导入为 3，再次导入为 0。

合唱谱在相同的女高音音符上保留两段歌词，每条轨道的每段歌词对应独立的歌唱声部。女低音在 3/4 拍第二拍开始的二分音符拆分为两个用延音线相连的四分音符，歌词只出现在首音。`splitNoteCount` 统计小节内被拆分的原始单音数，首次导入为 1，再次导入为 0。每段每个起音支持一个文本、音节类型和语言标签。编辑时请同步谱面和歌唱歌词。不支持音素、连音省略或歌词延长线。

开发版 Python 命令行的限定范围稳定双向转换，可直接新建独立乐曲。图中 G3 属于第一声部，显示在下谱表。C3 持续两拍。示例将每四分音符 4 个单位精确转换为 480 PPQ，再次导入时 Core 字节一致。

支持 1 至 8 个乐部，每个乐部可为单谱表一至两个声部或钢琴双谱表。长笛在第二拍进入，长笛和钢琴分别按每四分音符 12 和 4 个单位换算为 480 PPQ。各乐部的弱起、小节长度及变拍号应一致，起始速度写在第一乐部。请保留各乐部的标识符前缀。支持的内容，包括和弦、休止符、延音线、附点、三连音、五连音、弱起、变拍号和起始速度。重新生成标识符和片段。可补充标题、高音谱号、第一声部和四分音符速度。重新导出后比较规范化的 XML 树，不一致时停止保存，包括不支持的节奏写法和布局。不含歌词延长线、反复和独立拍号，未验证外部编辑器。请保留原件。

[MusicXML 4.0 XSD replay](export.md#en) · Windows x64 · CPython 3.12.14 · lxml 6.1.1 · Machine-assisted translations / 機械翻訳併用 / Traducciones asistidas / 机器辅助翻译

### Percussion · 打楽器 · Percusión · 打击乐

- English · One percussion staff, one voice, explicit channel 10. F4 and G5 are staff positions. The example plays MIDI keys 36 and 42. An x head stays on the second hit. Mixed parts and tied percussion are unsupported.
- 日本語　打楽器1段・1声でMIDI第10チャンネルを明示します。譜面上の位置はF4とG5、再生するMIDI番号は36と42です。2音目の×符頭を保持します。ほかのパートとの混在や打楽器のタイは未対応です。
- Español · Un pentagrama de percusión y una voz con canal 10 explícito. F4 y G5 indican posiciones gráficas. Suenan las notas MIDI 36 y 42. Se conserva la cabeza en x del segundo golpe. Sin mezcla de partes ni ligaduras de prolongación.
- 中文 · 单行打击乐谱、单声部，明确指定 MIDI 通道 10。F4 和 G5 表示谱面位置，实际播放 MIDI 36 和 42。保留第二音的叉形符头。不支持混合声部或打击乐延音线。

[check_notation_drums.py](../conversion-host/check_notation_drums.py) · [API](../../../sdk/API_REFERENCE.md)

```sh
python examples/sdk/conversion-host/check_notation_drums.py
```

<a id="technical"></a>

## Fingering · 運指 · Digitación · 指法

- English · The E in the chord carries two ordered fingerings, string 1 and open fret 0. Subdivision retains them only at the attack. A separately marked tie continuation retains its own fingering. Plain text only, with string and fret supplied together.
- 日本語　和音のミに運指2件と第1弦の開放弦（0フレット）を指定します。音符をタイで分割したときは先頭の音にだけ残し、継続音に別の運指があればその位置に残します。運指は単純な文字列、弦とフレットは対で指定します。
- Español · El mi del acorde lleva dos indicaciones de digitación ordenadas, cuerda 1 y traste 0. Al dividir la nota se conservan en el ataque. Una digitación en la continuación ligada se mantiene allí. Solo texto simple y pares de cuerda y traste.
- 简体中文　和弦中的 E 音带有两个有序指法标记和第 1 弦空弦（0 品）。拆分音符时仅在起音处保留标记，延音线后单独标注的指法保留在原位置。指法限纯文本，弦号与品位成对指定。

[XML / MXL ↔ Core 6, OSTFP 1.2 / 2.0](../conversion-host/check_notation_technical.py) · [API](../../../sdk/API_REFERENCE.md) · `notation.events[].technical`

```json
{"fingerings":["2","p"],"stringNumber":1,"fret":0}
```

```sh
python examples/sdk/conversion-host/check_notation_technical.py
```

## MXL · [Tests](../../../sdk/python/tests/test_musicxml_container.py)

```sh
ostf-convert export-mxl examples/sdk/musicxml-playback/melody-export.ostf score.mxl
ostf-convert import-musicxml score.mxl restored.ostf
```

- EN · One score. Archive and XML each ≤1 MiB, UTF-8 manifest ≤16 KiB. Stored or deflated files only. Extra resources or CRC failures stop conversion. The report separates archive and inner XML digests.
- 日本語 · 楽譜は1点。ZIPとXMLはそれぞれ1 MiB以内、UTF-8の格納先一覧は16 KiB以内です。無圧縮またはDeflateに対応し、追加素材やCRC不一致があれば保存を止めます。ZIPと内部XMLのハッシュを分けて報告します。
- ES · Una partitura. ZIP y XML de hasta 1 MiB cada uno, índice UTF-8 de hasta 16 KiB. Solo almacenamiento directo o Deflate. Se rechazan recursos adicionales y errores CRC. El informe distingue los hashes del ZIP y del XML.
- 中文 · 单份乐谱。ZIP 和 XML 各限 1 MiB，UTF-8 清单限 16 KiB。仅接受存储或 Deflate。额外资源或 CRC 错误会中止保存。分别报告 ZIP 和内部 XML 的哈希值。

<a id="grouped-beams"></a>

## Beams in grouped meters / 変拍子の連桁 / Barras en compases agrupados / 分组拍号中的符杠

[5/8 · Quintuplet / 5連符 / Quintillo / 五连音 · .musicxml](grouped-beams.musicxml) · [XML tests](../../../sdk/python/tests/test_musicxml_export.py) · [MXL tests](../../../sdk/python/tests/test_musicxml_container.py)

~~~sh
ostf-convert import-musicxml examples/sdk/musicxml-playback/grouped-beams.musicxml entry.ostf
ostf-convert export-mxl entry.ostf entry.mxl
ostf-convert import-musicxml entry.mxl back.ostf
ostf-convert export-musicxml back.ostf back.musicxml
~~~

| Source Tick · 480 PPQ | 720 | 816 | 912 | 1008 | 1104 |
|---|---|---|---|---|---|
| Beam 1 / 主連桁 | begin | end | begin | continue | end |
| Beam 2 / 第2連桁 | begin | end | begin | continue | end |

EN · The development Python CLI reproduces the 3+2 grouping, five equal subdivisions and a primary break at tick 912. The held note sounds once from 720 to 1200. The SDK regenerates local IDs. It checks numbered primary and secondary beams and hooks against a fresh export, with one mark per level on the first member of each chord. A manual tie request belongs to a specific note in OSTF. The CLI refuses export if that information would be lost.

JA · 開発版の Python CLI は、3＋2 の拍のまとまり、5連符、912 Tick の連桁の切れ目を保持します。演奏音は 720〜1200 Tick の1音です。読込時にローカル ID は再生成されます。和音の先頭音に段ごとの連桁を記録し、番号付きの主連桁・第2連桁・片側の連桁を再書き出しで照合します。タイの分割を手動で指定した構成音を保持できない場合は書き出しを止めます。

ES · La CLI de Python en desarrollo conserva la agrupación 3+2, el quintillo y la separación en el tick 912. Una sola nota suena de 720 a 1200. Se regeneran los ID locales y se verifican las barras numeradas de ambos niveles y sus ganchos. Se rechaza la exportación si se pierde la identidad de la nota que solicitó una división manual.

ZH · 开发版 Python CLI 保留 3+2 拍组、五连音和第 912 Tick 的符杠断点。演奏音从 720 持续到 1200，只起音一次。导入时重新生成本地 ID，并通过重新导出核对带编号的一、二级符杠和单侧符杠。无法保留手动拆分所对应的和弦成员时拒绝导出。

| SDK.UNSUPPORTED_FORMAT | Reason / 理由 |
|---|---|
| beam positions, levels or hooks | Cannot reproduce the written beams / 連桁の位置・段数・向きが再現できない |
| manual tie split ownership | Cannot retain the requesting note ID / 分割を指定した音の情報が失われる |

Windows x64 · CPython 3.12.14 · 118 XML cases across 5/8, 6/8, 7/8, 9/8 and 12/8. The supplied XML → OSTF → MXL → OSTF → XML example matched byte for byte. [Independent checks](#pickup-reader) / 118通りの XML 往復と、添付例の MXL 経由での XML バイト一致を確認。[独立検証](#pickup-reader)

<a id="pickup-reader"></a>

## Silent pickups / 休符だけの弱起 / Anacrusas en silencio / 仅含休止符的弱起

EN · The development Python CLI writes rests with explicit values in a silent pickup. It still accepts the earlier SDK measure-rest spelling and converts it on export. A dotted pickup rest does not select dotted notation for later pitches. Ordinary full bars keep their measure rests.

JA · 開発版の Python CLI では、弱起の声部全体が休符なら、拍のまとまりに合わせて休符の音価を明記します。旧 SDK の小節休符も読み込め、再出力時に新しい表記になります。弱起の付点休符は後続音の付点・タイの選択に影響しません。通常小節の小節休符はそのままです。

ES · La CLI de Python en desarrollo escribe valores explícitos para los silencios que cubren la anacrusa. Acepta la grafía anterior y la convierte al exportar. El puntillo del silencio no cambia la escritura de las notas posteriores. Se conservan los silencios de compás completo.

ZH · 开发版 Python CLI 为占满弱起小节的休止符明确标注时值。旧版写法仍可读取，再导出时转换。弱起的附点休止符不会影响后续音符的附点或延音线。普通完整小节保留整小节休止符。

| Source Tick · 480 PPQ | OSTF | Earlier XML / 旧表記 · Verovio | Develop XML / 新表記 · Verovio |
|---|---:|---:|---:|
| First attack / 最初の発音 | 480 | 0 | 480 |
| 5/8 (3+2) · tuplet / 連符 | 1200 | 720 | 1200 |
| 7/8 (2+3+2) · tuplet / 連符 | 2880 | 2400 | 2880 |

[Tests / 試験](../../../sdk/python/tests/test_musicxml_export.py) · [W3C MusicXML 4.0 schema](https://github.com/w3c/musicxml/tree/v4.0/schema) · [Verovio 5.6.0](https://pypi.org/project/verovio/5.6.0/) (LGPL-3.0-only, optional test tool)

Windows x64 · CPython 3.12.14 · lxml 6.1.1 · Verovio 5.6.0. With both checks enabled, 32 MusicXML tests passed. For 118 placements plus the supplied 5/8 fixture the tests validate XML, render SVG and compare MEI meter, beam groups, tie endpoints and rational note times. The pickup tests cover 46 lengths across seven meters and two mixed-meter piano cases. No DAW, audio playback or visual layout review.

両検証を有効にして32件合格。118通りと添付の5/8作例では、XSD適合、SVG生成、MEIの拍子・連桁・タイ接続・分数による音符位置を照合しました。弱起は7種類の拍子で46通りと変拍子のピアノ譜2例を確認。DAW、音声再生、目視によるレイアウト評価は未検証です。

Use the three unmodified schema files from tag v4.0 in one directory. Set the XSD path below for your copy. The tests resolve the two schema imports locally. Without these options the normal SDK suite skips the external checks. / 公式 v4.0 の3ファイルを同じフォルダーに置き、パスを指定します。外部検証は任意です。

~~~powershell
python -m pip install lxml==6.1.1 verovio==5.6.0
$env:PYTHONPATH = (Resolve-Path sdk/python/src).Path
$env:OSTF_MUSICXML_XSD = (Resolve-Path schema/musicxml.xsd).Path
$env:OSTF_MUSICXML_VEROVIO = '1'
python -B -m unittest discover -s sdk/python/tests -p 'test_musicxml*.py'
~~~

| Input | SHA-256 |
|---|---|
| musicxml.xsd | `bfe37ed25a9ec00e6f2591d53df260b84efe12aed209ba3ac0a76f9287665a99` |
| xml.xsd | `616a3077df5cfc954ac74a75abe9697b95eef7a85dbe09367d995a483e840eb5` |
| xlink.xsd | `6e601f8eeb41618b50e4c7f944dff754e57ea43b602755470dda24c9c2f6df92` |
| verovio-5.6.0-cp312-cp312-win_amd64.whl | `a65fd42a139868cfa04601d37b54a56ea296ffd2736b0e12294fb6a51ccbbe65` |

<a id="mixed-pickup"></a>

## Omitted pickup voice / 弱起で省略された声部 / Voz omitida en la anacrusa / 弱起中省略的声部

[MusicXML 4.0 · mixed-pickup.musicxml](mixed-pickup.musicxml) · Python CLI (develop) · OSTF Core 6.0.0

~~~sh
ostf-convert import-musicxml examples/sdk/musicxml-playback/mixed-pickup.musicxml mixed.ostf
ostf-convert export-musicxml mixed.ostf mixed.musicxml
~~~

| 480 PPQ | 0–480 | 480–720 | 720 |
|---|---|---|---|
| P1 | rest | rest | C5 |
| P2 · 1 | added rest | added rest | C3 |
| P2 · 2 | rest | C4 + E4 | D4 |

**JA** 第2パートの弱起には第2声部だけが書かれています。入力の四分音符あたり2単位を480 Tickに換算し、同時に鳴る和音は1回だけ数えます。第1声部の休符を補い、最初の完全小節は720 Tickから始まります。再出力では補った休符も明記します。

**EN** Only voice 2 appears in the pickup of part 2. The importer converts two divisions per quarter to 480 PPQ and counts the chord once. It adds rests for voice 1 through tick 720, the first downbeat. Re-export writes these rests explicitly.

**ES** La anacrusa de la segunda parte solo indica la voz 2. Se convierten dos divisiones por negra a 480 PPQ y se cuenta el acorde una vez. Los silencios añadidos a la voz 1 hasta el primer compás completo (tick 720) quedan escritos al exportar.

**ZH** 第二声部单独出现在第二分谱的弱起中。导入时将每四分音符两个单位转换为 480 PPQ，和弦时值只计一次。第一声部补休止符到首个完整小节的第 720 Tick，导出时明确写出这些休止符。

`addedPickupRests` → `[{"partNumber":2,"voice":1,"durationTicks":720}]`

- JA · 先頭の `implicit="yes"` に声部番号が明記され、後続の全小節が2声部の場合に限定します。声部間やパート間で弱起の長さが違う場合は保存しません。
- EN · Requires one explicitly numbered voice in the initial implicit measure and two voices in every later measure. Unequal pickup lengths between voices or parts block import.
- ES · Se exige una voz numerada en el primer compás implícito y dos voces en todos los siguientes. Las duraciones distintas entre voces o partes impiden importar.
- ZH · 首个隐式小节须明确标出唯一声部的编号，后续各小节须有两个声部。声部或分谱之间弱起长度不一致时拒绝导入。

Windows x64 · CPython 3.12.14 · `test_mixed_pickup_positions` · 46 × 2 = 92 · 3/4, 4/4, 5/8, 6/8, 7/8, 9/8, 12/8 · MusicXML 4.0 XSD · Verovio 5.6.0 · [Setup](#pickup-reader)

<a id="tied-pickup"></a>

## Tied pickup / 弱起のタイと符尾 / Anacrusa con ligadura / 弱起延音线

[MusicXML 4.0 · tied-pickup.musicxml](tied-pickup.musicxml) · Python CLI (develop) · OSTF Core 6.0.0

~~~sh
ostf-convert import-musicxml examples/sdk/musicxml-playback/tied-pickup.musicxml tied.ostf
ostf-convert export-musicxml tied.ostf tied.musicxml
~~~

| Source Tick | 480–720 | 720–960 | 960–1200 |
|---|---|---|---|
| 1 ↑ | C4 (start) | C4 (stop) | ← C4 |
| 2 ↓ | rest | C3 | rest |

**JA** 第1声部のC4は480 Tickで始まり、720 Tickの小節線で弾き直さず1200 Tickまで続きます。第2声部は720 Tickで入ります。同じ五線の2声部で符尾の向きが省略されている場合、再出力時の向きを補います。この例では3か所です。明記された向きやタイを再現できない場合は保存しません。

**EN** C4 lasts from tick 480 to 1200 without a new attack at the barline (720), where voice 2 enters. On one staff with two voices the importer fills absent stem directions from the SDK projection, three here. Explicit directions or ties that cannot be reproduced block import.

**ES** El do4 suena del tick 480 al 1200 sin nuevo ataque en el 720, donde entra la segunda voz. Con dos voces en un pentagrama se completan las direcciones de plica omitidas según la salida del SDK, tres aquí. Si no se pueden reproducir las direcciones o ligaduras indicadas, se rechaza la importación.

**ZH** C4 从第 480 Tick 延续到第 1200 Tick，在第 720 Tick 的小节线处不重新起音，此时第二声部进入。同一谱表有两个声部时，按 SDK 导出结果补全省略的符干方向，本例共三处。无法还原明确指定的符干方向或延音线时拒绝导入。

`addedStemCount` → `3` · `addedPickupRests` → `[{"partNumber":1,"voice":2,"durationTicks":720}]`

Windows x64 · CPython 3.12.14 · `test_tied_pickup_without_stems` · 46 × 2 = 92 · 3/4, 4/4, 5/8, 6/8, 7/8, 9/8, 12/8 · MusicXML 4.0 XSD · Verovio 5.6.0 · [Setup](#pickup-reader)
