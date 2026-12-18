# Offline singing 0.2 · Melisma

[長い母音の展開 / Held vowel / Vocal sostenida / 延长元音](sustain.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Score](melisma.ostf) · [Choices](melisma.json) · [Host](negotiate.py) · [SDK](../../../sdk/python/src/ostf_sdk/_singing_mapping.py) · [Checks](check_melisma.py) · [Single-note timing](timing.md)

<a id="ja"></a>
## 日本語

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

Run the commands above in fresh directories. Compare held, melody and edited under comparison. The upper part sings one syllable over three pitches. The lower part holds MIDI 50. Frame positions in the diagram are absolute, before the 480-frame release. The 120 to 60 BPM change occurs at tick 1440.

### Optional host policy

The ipa-choice/3 file accepts earlier choice rows and adds a multi-note timing form. It changes neither Core 6.0.0 nor the engine transport. See [selection](choices.md) and [absolute timing](timing.md) for inherited fields. A multi-note row adds both arrays below to timing.

- noteIds supplies the owner of every output interval. Consecutive runs must reproduce the single dedicated alignment's note list exactly. Require two or more contiguous notes and explicit source noteId values. The first span may include a leading consonant. Each transition must coincide with a note boundary and the final span ends at the final gate. These checks apply to both original and projected timing.
- symbolIndices selects a zero-based index into the chosen IPA sequence for each output interval. Start at zero, use every token in order and repeat an index only on a note change. Token identity is explicit. The host does not guess which phonemes can be sustained.

The host expands the sequence into timed events for the existing engine, preserves note pitches and targetNoteId curves and includes sourceNoteIds, noteIds and symbolIndices in timingChanges. Keep the score and sidecar together. An unresolved event across multiple notes, gaps or multiple competing alignments are outside this subset. The transport carries adjacent events. Continuous phase depends on the receiving engine.

Windows checks used the Extended formant example. A 100 ms window within each note was measured by minimizing squared differences at candidate periods and interpolating around the minimum. The same-pitch three-gate lead WAV matched a single sustained gate byte for byte. The middle-note edit replaced frames [58560,156480) with lookahead and release. Both stems matched independent full renders. A separate IPA choice propagated ɑ across all three gates while preserving the preceding s. No listening quality, external engine or real-time claim is implied.

<a id="es"></a>
## Español

La voz superior canta una sola sílaba en tres notas. El índice 0 corresponde a s y el 1 a la vocal a. La secuencia [0, 1, 1, 1] prolonga la vocal sin repetir la consonante. Cada intervalo tiene un identificador de nota explícito. El ejemplo rechaza silencios intermedios y límites incompatibles. Con la misma altura, las tres notas produjeron el mismo WAV que una nota sostenida. Se verificó el motor experimental, sin evaluar la naturalidad.

<a id="zh"></a>
## 简体中文

高声部将一个音节唱在三个连续音符上。索引 0 表示辅音 s，索引 1 表示元音 a。[0, 1, 1, 1] 只发一次辅音，随后跨三个音符延长元音。每个区间都明确标注音符 ID。遇到休止或边界不一致时停止处理。三个同音高音符的 WAV 与单个长音逐字节一致。仅验证了示例引擎，未评估自然度。

Machine-assisted text · 機械支援による記述 · Texto asistido por máquina · 机器辅助编写
