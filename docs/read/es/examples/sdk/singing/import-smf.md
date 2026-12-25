# SMF 1 ↔ OSTF Core 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/import-smf.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/import-smf.md) [![Español](../../../../../images/nav/lang-es.svg)](import-smf.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/import-smf.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/import-smf.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · Machine-assisted text

[Import](../../../../../../examples/sdk/singing/import_smf.py) · [Export](../../../../../../examples/sdk/singing/export_smf.py) · [Checks](../../../../../../examples/sdk/singing/check_import_smf.py) · [Audio preview](README.md) · [Input score](../../../../../../examples/sdk/singing/voices.ostf)

```sh
# Repository root, Python 3.11+, sdk/python/src on PYTHONPATH
python examples/sdk/singing/check_import_smf.py
python examples/sdk/singing/export_smf.py examples/sdk/singing/voices.ostf export-out
python examples/sdk/singing/import_smf.py export-out/voices.mid import-out --clip-report export-out/report.json
python examples/sdk/singing/export_smf.py import-out/candidate.ostf second-out --clicks-from import-out/source.mid --channels-from import-out/source.mid
python examples/sdk/singing/export_smf.py import-out/candidate.ostf compact-out --running-status
python examples/sdk/singing/export_smf.py import-out/candidate.ostf fixed-out --clocks-per-click 36 --channel t1=3 --channel t2=16 --channel t3=1
python examples/sdk/singing/export_smf.py import-out/candidate.ostf shared-out --channel t1=3 --channel t2=16 --channel t3=3 --allow-shared-channels
```

<a id="ja"></a>
## 日本語

0.11では、同じステータスが続くときにステータスバイトを省略したMIDIも自動で読み込みます。書出は従来どおり毎回明記します。省略するには `--running-status` を指定してください。歌詞の直後と各トラックの先頭では必ず明記します。実際に省略したバイト数は両方向とも `report.json` の `omittedStatusBytes` で確認できます。

0.10では、離鍵の強さを `releaseVelocity`（0～127）に保存します。0は明示値です。未指定ならベロシティ0のNote Onで音を止め、再取込でも未指定のままです。0.9以前に取り込んだスコアに値がなければ、元のMIDIから再取込すると明示値を回収できます。離鍵の強さだけを編集しても元チャンネルを復元できます。

書出時の `report.json` を `--clip-report` で指定すると、MIDIのSHA-256と各音符の範囲を確認し、クリップの位置と長さを復元します。IDは新しくなります。レポートなしでは各声部を1クリップにまとめます。下の例では曲頭から840 Tickの音符が、2番目のクリップ内では30 Tickに戻ります。複数クリップの復元後も `--channels-from` で元のチャンネルに戻せます。

クリック間隔は四分音符を24とするMIDIクロック数です。取込時に `report.json` の `clickMap` に記録し、スコア単体には保存しません。書出時に `--clicks-from` で元の歌声MIDIを指定すると、歌詞や音高を編集した後も間隔を復元できます。PPQと全拍子の位置・分子・分母が一致しない場合は拒否します。全区間を同じ間隔にするには `--clocks-per-click` で1～255を指定します。省略時は24です。

取込・書出ともに、冒頭を含めテンポと拍子をそれぞれ最大4096件扱います。拍子変更の試験例ではTick 480で1/4から1/8へ、Tick 720で6/8へ変わります。Tick 720でテンポが120から80 BPMに変わり、次の「a」は750 msで始まります。[歌声プレビュー](tempo.md#ja)の上限はテンポ指定256件で、MIDI同時出力は単一拍子です。

書出では原本 `source.ostf`、`voices.mid`、`report.json` を保存します。各声部に、重ならない複数のクリップを置けます。各クリップに音符が必要です。末尾の休符と指定済みベロシティを保持し、発音時の値が未指定の場合だけ88を使います。`extendMissingLyrics` が真なら再取込に `--extend-missing-lyrics` を付けます。既定ではトラック順にチャンネルを割り当てます。

元のチャンネルに戻すには `--channels-from` で取込元のMIDIを指定します。PPQ、トラックID・名前、音符ID・曲頭からの位置・長さ・音高・発音時ベロシティ、トラック終端が一致すれば、声部の並べ替えや歌詞編集の後も復元できます。音符やトラック名を変更した場合は、全トラックに `--channel ID=番号` を指定してください。番号は1～16です。

複数の声部を同じ音源で鳴らす場合は `--channel` または `--channels-from` と一緒に `--allow-shared-channels` を指定します。同じチャンネルの別声部で同じ音高を使う場合は、前の終了と次の開始を1 Tick以上離してください。取込は衝突を報告し、共有書出は拒否します。別チャンネルへ割り当て直せます。

歌詞付きの単音トラックを声部ごとに分け、編集用のスコア候補を作るPython実行例です。出力先は新規フォルダーを指定します。原本は `source.mid`、候補は `candidate.ostf`、両者のSHA-256、テンポの丸め、チャンネルと省略項目は `report.json` に残ります。音高・位置・長さ・発音時のベロシティを保持します。声部ごとに歌詞を連結し、IDを新しく作ります。発音、声質、元のIDは復元できません。

歌詞のない音符は既定で拒否します。前の歌詞を伸ばす意図がある場合だけ `--extend-missing-lyrics` を指定します。冒頭の歌詞は必須です。下の図は独立した試験入力の再読込結果です。歌詞と声部の参照を検査します。一般のMIDIや専用プロジェクトの互換性は未確認です。

<a id="en"></a>
## English

Version 0.11 reads running status automatically. Export still writes explicit status by default. Use `--running-status` to omit repeated note status bytes. Each track starts fresh and a lyric cancels the previous status. Both reports count omissions in `omittedStatusBytes`.

Version 0.10 stores release velocity in `releaseVelocity` (0–127). Explicit zero is preserved. An omitted field uses Note On with velocity zero to end the note and stays absent on reimport. To recover explicit values missing from older imports, reimport the original MIDI. Release-only edits still allow channel restoration.

Pass the export `report.json` to `--clip-report` to restore clip positions and lengths after checking the MIDI SHA-256 and note bounds. IDs are regenerated. Without it each part becomes one clip. In the example below the note at song tick 840 returns to local tick 30 in clip 2. After restoring multiple clips, use `--channels-from` to recover the source channels.

There are 24 MIDI clocks per quarter note. Import records the interval in `report.json` under `clickMap`, outside standalone Core. Use `--clicks-from` with the original vocal MIDI after lyric or pitch edits. PPQ and every meter tick, numerator and denominator must match. Alternatively set `--clocks-per-click` to 1–255 for all meters. The default is 24.

Both directions accept up to 4096 events per map including tick zero. The meter test moves from 1/4 to 1/8 at tick 480 and to 6/8 at tick 720. At tick 720 the tempo drops from 120 to 80 BPM and the next lyric a starts at 750 ms. [Audio preview](tempo.md#en) supports 256 tempo entries. Its MIDI copy requires one meter.

Export saves the original `source.ostf`, `voices.mid` and `report.json`. Each part accepts multiple nonoverlapping clips containing notes. Trailing rests and authored velocities survive. Missing attack velocities use 88. When `extendMissingLyrics` is true, reimport with `--extend-missing-lyrics`. Channels default to track order.

Use `--channels-from` with the original MIDI after reordering tracks or editing lyrics. Match PPQ, track IDs and names, note IDs, absolute starts, durations, pitches, attack velocities and track ends. After changing notes or track names, use `--channel ID=N` for every track. Use channels 1–16.

To share a sound across parts, add `--allow-shared-channels` to `--channel` or `--channels-from`. For the same pitch in different tracks on one channel, leave at least one tick between note-off and note-on. Import reports conflicts. Shared export rejects them. Assign separate channels to keep the gates.

This Python example creates an editable score candidate from monophonic vocal tracks. Use a new directory. It contains the original `source.mid`, `candidate.ostf` and `report.json` with both SHA-256 digests, tempo rounding, channels and omissions. Pitch, tick positions, duration and attack velocity survive import. Each track gets one concatenated phrase and new IDs. Pronunciation, timbre and original IDs cannot be recovered.

Use `--extend-missing-lyrics` only when an unlabelled note continues the previous lyric. Otherwise missing lyrics fail. The first lyric is mandatory. The diagram shows the independent input read back through the SDK. Checks cover lyric and voice references. General MIDI file and native project compatibility remain unverified.

<a id="es"></a>
## Español

La versión 0.11 lee automáticamente el running status. La exportación mantiene los bytes de estado explícitos por defecto. Use `--running-status` para omitir los repetidos. Cada pista empieza sin estado previo y cada evento de letra lo cancela. Ambos informes cuentan los bytes omitidos en `omittedStatusBytes`.

La versión 0.10 conserva la velocidad de liberación en `releaseVelocity` (0–127), incluido el cero explícito. Si falta, la nota termina con Note On de velocidad cero y el campo sigue ausente al reimportar. Para recuperar valores omitidos por versiones anteriores, vuelva a importar el MIDI original. Cambiar solo la liberación permite restaurar los canales.

Indique el `report.json` de exportación con `--clip-report` para recuperar posiciones y duraciones tras verificar el SHA-256 del MIDI y los límites de las notas. Se generan nuevos ID. Sin informe se crea un clip por voz. En el ejemplo, la nota del tick 840 vuelve al tick local 30 del segundo clip. Tras recuperar varios clips, restaure los canales con `--channels-from`.

Una negra equivale a 24 pulsos de reloj MIDI. La importación guarda el intervalo en `clickMap` de `report.json`, fuera de Core. Tras editar la letra o la altura, use `--clicks-from` con el MIDI vocal original. Deben coincidir los PPQ, la posición y la fracción de cada compás indicado. Para un intervalo fijo use `--clocks-per-click` de 1 a 255. El valor predeterminado es 24.

Ambas direcciones admiten hasta 4096 eventos por mapa, incluido el inicial. En la prueba el compás pasa de 1/4 a 1/8 en el tick 480 y a 6/8 en el tick 720. En el tick 720 el tempo baja de 120 a 80 BPM y la sílaba a comienza a los 750 ms. La [vista previa](tempo.md#es) admite 256 tempos y su copia MIDI requiere un solo compás.

La exportación guarda el original `source.ostf`, `voices.mid` y `report.json`. Cada voz admite varios clips con notas sin solapamiento entre clips. Se mantienen los silencios finales y las velocidades de ataque indicadas. Si faltan se usa 88. Si `extendMissingLyrics` es verdadero, reimporte con `--extend-missing-lyrics`. Por defecto, los canales siguen el orden de las pistas.

Use `--channels-from` con el MIDI original tras reordenar las pistas o editar la letra. Deben coincidir los PPQ, ID, nombres y finales de pista, así como los ID, inicios absolutos, duraciones, alturas y velocidades de ataque de las notas. Si cambia notas o nombres, indique `--channel ID=N` para cada pista con números del 1 al 16.

Para compartir canal, añada `--allow-shared-channels` a `--channel` o `--channels-from`. Deje al menos un tick entre el final y el inicio de notas de igual altura en distintas pistas del mismo canal. La importación informa de conflictos. La exportación compartida los rechaza. Puede asignar canales separados.

Este ejemplo de Python crea una propuesta de partitura con pistas vocales monofónicas. En una carpeta nueva guarda el original `source.mid`, la propuesta `candidate.ostf` y `report.json` con ambos SHA-256, redondeo del tempo, canales y omisiones. Conserva altura, posición, duración y velocidad de ataque. Concatena la letra por pista y crea identificadores nuevos. No recupera pronunciación, timbre ni identificadores originales.

Use `--extend-missing-lyrics` solo si las notas sin letra prolongan la sílaba anterior. La primera requiere letra. El diagrama muestra la lectura de la prueba independiente. Se comprueban referencias de letra y voz. No se ha verificado la compatibilidad general con MIDI ni con proyectos nativos.

<a id="zh"></a>
## 简体中文

0.11 版自动读取运行状态（running status）。导出默认保留所有状态字节。用 `--running-status` 省略重复的音符状态字节。每条轨道从头开始，歌词事件会清除之前的状态。导入和导出报告的 `omittedStatusBytes` 记录省略的字节数。

0.10 版以 `releaseVelocity` 保存离键力度（0–127），保留明确指定的 0。若未指定，则以力度为 0 的 Note On 结束音符，重新导入后仍省略该字段。旧版导入时遗漏的值可通过重新导入原始 MIDI 恢复。仅修改离键力度仍可恢复通道。

用 `--clip-report` 指定导出的 `report.json`，校验 MIDI 的 SHA-256 和音符范围后恢复片段位置和长度。ID 会重新生成。不提供报告时，每声部合并为一个片段。下例中，全曲 Tick 840 的音符在第二个片段内恢复到 Tick 30。恢复多个片段后也可用 `--channels-from` 恢复原始通道。

每个四分音符有 24 个 MIDI 时钟脉冲。导入时将节拍器间隔记录在 `report.json` 的 `clickMap` 中，单独的 Core 文件不保存该间隔。编辑歌词或音高后，使用 `--clicks-from` 指定原始歌声 MIDI。PPQ 以及每个拍号的位置、分子和分母必须一致。也可用 `--clocks-per-click` 为全曲指定 1 至 255 的固定间隔，默认值为 24。

导入和导出均支持速度和拍号事件各 4096 条（含起点）。测试中拍号在 Tick 480 从 1/4 变为 1/8，在 Tick 720 变为 6/8。此时速度从 120 降至 80 BPM，音节「a」从 750 毫秒开始。[试听](tempo.md#zh)最多支持 256 个速度事件，其 MIDI 副本要求单一拍号。

导出保存原件 `source.ostf`、`voices.mid` 和 `report.json`。每声部支持多个互不重叠且含音符的片段。保留末尾休止和指定力度，未指定起音力度时使用 88。若 `extendMissingLyrics` 为真，重新导入时请加上 `--extend-missing-lyrics`。默认按轨道顺序分配通道。

重排轨道或编辑歌词后，可使用 `--channels-from` 指定原始 MIDI。PPQ、轨道 ID、名称和结束位置，以及音符 ID、绝对起点、时长、音高和起音力度必须一致。修改音符或轨道名称后，请为所有轨道分别指定 `--channel ID=N`，通道编号为 1 至 16。

要共享通道，请将 `--allow-shared-channels` 与 `--channel` 或 `--channels-from` 一起使用。同一通道不同轨道上的同音高音符，前音结束和后音开始至少相隔 1 Tick。导入会报告冲突，共享导出会拒绝冲突。可改用不同通道。

此 Python 示例将单音歌唱轨转换为可编辑的候选曲谱。在新目录中保存原件 `source.mid`、候选文件 `candidate.ostf` 和记录两份 SHA-256、速度舍入、通道及省略项的 `report.json`。保留音高、位置、时长和起音力度。逐轨拼接歌词并生成新 ID。无法恢复发音、音色和原 ID。

默认拒绝缺少歌词的音符。仅当该音符延续前一个歌词单元时使用 `--extend-missing-lyrics`，首音必须有歌词。下图是独立测试输入的回读结果。已检查歌词与声部引用，尚未验证通用 MIDI 文件和原生工程兼容性。

```text
PPQ 480
Tick     0       240     480     720     960 1080
Meter    1/4             1/8     6/8
BPM      120                     80
Clocks   24              12      36
ms       0       250     500     750     1125
         |-------|---------------|-------|---|
MIDI 60          [ あ · vel 80   )
MIDI 62                          [a · 64 )
```

```text
PPQ 480    Clip [start, end)   Note [start, end)   Local onset
1          [120, 720)          [240, 720)          120
2          [810, 1080)         [840, 960)           30
```

```text
Channel 3 · MIDI 60 · Track B starts at tick 240
Track A ends    Gap (ticks)    Shared export
239             +1             OK
240              0             same-tick
241             -1             overlap
```

```text
Channel 3 · Pitch 60 · velocity 80
Note On     End event   Core releaseVelocity
92 3C 50    82 3C 00    0
92 3C 50    82 3C 7F    127
92 3C 50    92 3C 00    (omitted)
```

```text
Channel 3 · Pitch 0 → 60 · 128 ticks between notes
Explicit    92 00 7F  81 70 92 00 00  81 00 92 3C 41  78 82 3C 7F
Running     92 00 7F  81 70    00 00  81 00    3C 41  78 82 3C 7F
```

### SMF 1 · 1 MiB · PPQ 1–32767

- Track 0 · Tick 0 · FF 51 (≤1000 BPM) + FF 58 (1–64 / 1, 2, 4, 8, 16, 32 · 1–255, 8), either order → 0–4095 additional events of each type, strictly increasing within each type before score end → FF 2F
- `meterMap[]` · Both reports list `at`, `numerator`, `denominator`. At a shared tick either input order is accepted. Export writes meter first. Nonzero `barOrigin` and `beatGroups` are unsupported.
- `tracks[].clips[]` · Export lists absolute `start`, `duration` and note count `notes` in chronological order. Import accepts a matching report up to 32 MiB. Use the original report. The MIDI digest checks the file pairing and cannot authenticate edits to the report. Clip names, original IDs and other clip metadata are omitted.
- `channelMap` · Track ID → 1–16 in both reports. Existing `channelsZeroBased` and `tracks[].channelZeroBased` remain 0–15. Export reports `channelMode` (track-order, explicit, source) and `channelSourceSha256` in source mode. `sharedChannels` lists shared channels (1–16). `firstChannelConflict` is null or records the earliest conflict with tick, channel, pitch, kind (`same-tick` or `overlap`), tracks and notes. Click and channel settings are independent.
- `clickMap[]` · `at` (source tick), `clocksPerClick` (MIDI clocks). Export records `clickMode` (default, fixed, source) and `clickSourceSha256` for source mode. The source must pass the vocal SMF importer. Only click intervals are copied.
- Import · `tempoMap[]` records source tick `at`, `microsecondsPerQuarter`, `elapsedMicroseconds` [numerator, denominator] and `bpmRounded` per event. Top-level rate refers to tick 0 and the rounding flag covers any event. Score duration includes `conductorEndTick`.
- Export · Core ≤32 MiB, explicit duration, delta ticks < 2²⁸. `tempoMap[]` records `at`, `sourceBpm`, `microsecondsPerQuarter` (nearest integer, ties to even), and `rounded`. Rates outside 60000–16777215 after rounding fail. Only consecutive notes may share a lyric alignment.
- Tracks 1–8 · FF 03 (UTF-8, tick 0) → (FF 05 UTF-8 + simultaneous 9n → (8n 0–127 or 9n 0)) × 1–2048 → FF 2F
- `implicitNoteOffNotes` · Both reports list note IDs whose ending uses Note On with velocity zero. The audio preview in `preview.py` remains separate and writes explicit zero on Note Off.
- One channel per track, explicit or running note status, positive gates, no other events. No channel routing or metronome settings in Core. The preview exporter uses velocity 88 and omits trailing silence.
