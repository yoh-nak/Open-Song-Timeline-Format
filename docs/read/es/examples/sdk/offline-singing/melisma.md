# Offline singing 0.2 · Melisma

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/melisma.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/melisma.md) [![Español](../../../../../images/nav/lang-es.svg)](melisma.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/melisma.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/melisma.md)

[Español](#es)


[母音の音程移行 / Legato / Transiciones de tono / 音高衔接](legato.md)

[声帯音源の試聴 / Glottal excitation / Fuente glótica / 声门激励](glottal.md)

[ピッチ区間と実測 / Pitch plan / Plan de tono / 音高区间](pitch-plan.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[長い母音の展開 / Held vowel / Vocal sostenida / 延长元音](sustain.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Score](../../../../../../examples/sdk/offline-singing/melisma.ostf) · [Choices](../../../../../../examples/sdk/offline-singing/melisma.json) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [SDK](../../../../../../sdk/python/src/ostf_sdk/_singing_mapping.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_melisma.py) · [Single-note timing](timing.md)

<a id="ja"></a>
## 日本語

シンガーが「ɑ」に対応しない場合、同じ言語のスコア内候補「s a」を1回選ぶと、3音すべてに a が適用されます。先行子音と各音のピッチカーブは維持されます。下の実測例では中央の音を2半音上げると、再選択後の周波数は359.46 Hzから403.48 Hzに変わりました。

「さ」の子音 s を最初の音より62.5 ms早く発音し、母音 a を切らずに3音を歌います。下声は同じ高さの母音を伸ばします。歌詞は1単位のまま、上声の各ノートに固有のピッチカーブを適用します。

```text
曲頭 Tick        840     960         1440      1920           2880           3840
48 kHz frame   21000   24000       36000     60000         108000         156000
上声 lead       [ s     )[ a                    | a              | a              )
IPA index          0       1                      1                1
MIDI                      62                     65               69
cents                      0                    +50              −25
下声 lower      [ silence)[ a · MIDI 50                                          )
```

リポジトリ直下で出力先に新規フォルダーを指定します。最初のコマンドは声部ごとのWAVを作ります。2番目の試験で作る comparison/held/duet.wav は同じ高さで伸ばした例、comparison/melody/duet.wav は3音の例、comparison/edited/duet.wav は中央の音を2半音上げた例です。上声だけを聴くには各フォルダーの 0.wav を使います。

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/negotiate.py" --strict --ipa-choices "$d/melisma.json" "$d/melisma.ostf" rendered python "$d/continuous.py" --singer extended
python "$d/check_melisma.py" comparison
```

ipa-choice/3 はスコアの音素イベントに明示されたノートIDを確認します。timing.noteIds で各区間の担当ノートを、symbolIndices で選択したIPA列の何番目の音素を使うかを0から指定します。例の [0, 1, 1, 1] は s を1回、a を3音連続で歌う指定です。休符、順番違い、ノート境界をまたぐ無指定の音素は推測せず停止します。

| 上声 | 指定からの計算値 | WAVからの実測値 |
|---|---:|---:|
| D4 | 293.66 Hz | 293.67 Hz |
| F4 +50 cents | 359.46 Hz | 359.46 Hz |
| A4 −25 cents | 433.69 Hz | 433.69 Hz |

同じ音高で3音をつないだ上声と、同じ長さの単音の上声がバイト単位で一致しました。中央の音を編集した場合、上声を部分合成して下声を再利用した結果が両声部とも一括合成に一致しました。これは試作エンジンでの測定です。聴感、他社製品、実時間性能は未評価です。

<a id="en"></a>
## English

If the singer lacks ɑ, select the same-language score variant s a once for all three notes. The early consonant and pitch curves remain in place. Raising the middle note two semitones and refreshing the choice changed its measured frequency from 359.46 to 403.48 Hz.

Run the commands above in fresh directories. Compare held, melody and edited under comparison. The upper part sings one syllable over three pitches. The lower part holds MIDI 50. Frame positions in the diagram are absolute, before the 480-frame release. The 120 to 60 BPM change occurs at tick 1440.

### Optional host policy

The ipa-choice/3 file accepts earlier choice rows and adds a multi-note timing form. It changes neither Core 6.0.0 nor the engine transport. See [selection](choices.md) and [absolute timing](timing.md) for inherited fields. A multi-note row adds both arrays below to timing.

- noteIds supplies the owner of every output interval. Consecutive runs must reproduce the single dedicated alignment's note list exactly. Require two or more contiguous notes and explicit source noteId values. The first span may include a leading consonant. Each transition must coincide with a note boundary and the final span ends at the final gate. These checks apply to both original and projected timing.
- symbolIndices selects a zero-based index into the chosen IPA sequence for each output interval. Start at zero, use every token in order and repeat an index only on a note change. Token identity is explicit. The host does not guess which phonemes can be sustained.

The host expands the sequence into timed events for the existing engine, preserves note pitches and targetNoteId curves and includes sourceNoteIds, noteIds and symbolIndices in timingChanges. Keep the score and sidecar together. An unresolved event across multiple notes, gaps or multiple competing alignments are outside this subset. The transport carries adjacent events. Continuous phase depends on the receiving engine.

Windows checks used the Extended formant example. A 100 ms window within each note was measured by minimizing squared differences at candidate periods and interpolating around the minimum. The same-pitch three-gate lead WAV matched a single sustained gate byte for byte. The middle-note edit replaced frames [58560,156480) with lookahead and release. Both stems matched independent full renders. A separate IPA choice propagated ɑ across all three gates while preserving the preceding s. No listening quality, external engine or real-time claim is implied.

<a id="es"></a>
## Español

Si la voz no admite ɑ, elija una vez la variante s a del mismo idioma para las tres notas. Se conservan la consonante anticipada y las curvas de tono. Al subir dos semitonos la nota central y renovar la selección, su frecuencia pasó de 359,46 a 403,48 Hz.

La voz superior canta una sola sílaba en tres notas. El índice 0 corresponde a s y el 1 a la vocal a. La secuencia [0, 1, 1, 1] prolonga la vocal sin repetir la consonante. Cada intervalo tiene un identificador de nota explícito. El ejemplo rechaza silencios intermedios y límites incompatibles. Con la misma altura, las tres notas produjeron el mismo WAV que una nota sostenida. Se verificó el motor experimental, sin evaluar la naturalidad.

<a id="zh"></a>
## 简体中文

歌手不支持 ɑ 时，在同语言的候选中选择一次 s a，三个音符都会使用 a。先行辅音和各音符的音高曲线保持不变。将中间音符升高两个半音并重新选择后，实测频率从 359.46 Hz 变为 403.48 Hz。

高声部将一个音节唱在三个连续音符上。索引 0 表示辅音 s，索引 1 表示元音 a。[0, 1, 1, 1] 只发一次辅音，随后跨三个音符延长元音。每个区间都明确标注音符 ID。遇到休止或边界不一致时停止处理。三个同音高音符的 WAV 与单个长音逐字节一致。仅验证了示例引擎，未评估自然度。

Machine-assisted text · 機械支援による記述 · Texto asistido por máquina · 机器辅助编写

<a id="reselect"></a>
### [check_melisma_selection.py](../../../../../../examples/sdk/offline-singing/check_melisma_selection.py) · [offline-selection/1](selection.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "melisma-selection-demo"
python "$d/check_melisma_selection.py" $r
python "$d/negotiate.py" --strict --mix --ipa-choices "$r/alternate.json" --apply-ipa "$r/selected.json" "$d/melisma.ostf" "$r/cli" python "$d/continuous.py" --singer compact
```

```text
48 kHz frame   21000   24000         60000        108000       156000
symbolIndices    0       1             1             1
[s, a]           s ───── a ─────────── a ─────────── a ──────────┤
MIDI + cents             62 + 0        65 + 50       69 − 25
Hz                       293.67        359.46        433.69
65 → 67                                403.48
```

Use a new directory. Inspect plans.json and selected.json. In each affected multi-note phonemeIssues group, match timingChange.noteIds to notes by id and pitchCurves by targetNoteId. The frames array includes the final end boundary. Events identify unsupported intervals only. A selection uses the compact IPA sequence, with the same consonants, length and language as timingChange.selectedSymbols. The host expands it with the current symbolIndices and revalidates the note gates. Single-note splits and merges without this mapping still require explicit policy edits or mapping.

The compact test singer produced the measured frequencies above. The first 3,000 frames contain the anticipatory consonant. A middle-note edit invalidated the old selection. After refreshing it, only the lead needed a partial render. Both mixes matched independent full renders with [melisma.json](../../../../../../examples/sdk/offline-singing/melisma.json). These checks cover pitch and placement in this fixture only.
