# Offline singing 0.2 · Causal checkpoints

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/continuous.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/continuous.md) [![Español](../../../../../images/nav/lang-es.svg)](continuous.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/continuous.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/continuous.md)

[Español](#es)


[母音の先読み / Vowel lookahead / Anticipación vocálica / 元音前瞻](lookahead.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [SDK](../../../../../../sdk/python/src/ostf_sdk/_singing_checkpoints.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_continuous.py) · [Base score](../../../../../../examples/sdk/offline-singing/phrase.ostf) · [Independent events](range.md)

<a id="ja"></a>
## 日本語

「さいせいを」の上声を編集します。音素の境界で声帯の位相や声道フィルターの状態を保存し、変更が及ぶ最初の音素の直前から再開します。その後の音も位相が変わるため、余韻まで作り直します。音符の開始より早い子音も対象です。

リポジトリ直下から新規フォルダーを指定して実行します。original/duet.wav と last/duet.wav で2声の編集前後を比較できます。検証は声部ごとの 0.wav と 1.wav を使います。合成音なので音量に注意してください。

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_continuous.py" state-test
python "$d/negotiate.py" --strict --reuse state-test/original state-test/middle.ostf another-take python "$d/continuous.py"
```

| 編集 | 再開位置（曲頭からのフレーム） | 再合成本体（各声部） | 更新する声部 |
|---|---:|---:|---|
| 3音目を2半音上げる | 102000 | 150000 | 上声 |
| 続けて5音目を2半音下げる | 204000 | 48000 | 上声 |
| 4音目の母音を i から e に変更 | 156000 | 96000 | 両方 |

48 kHz。全体の本体は231000フレーム、余韻は480フレームです。Windows で3回の編集について、2声のWAVと各音素の保存状態が一括合成と一致しました。以前の独立音素方式も引き続き使えます。OSTF 6.0.0 と公開SDK APIは変更していません。

<a id="en"></a>
## English

The commands generate an original two-part score, three successive edits, controls and example mixes. Use fresh output folders. In the second command the final python and script path select the engine. Use the same executable as the first command. Keep the request, report and WAV files together for reuse.

```text
48 kHz         21000        102000 108000       156000      204000      252000 252480
lead edit      [  retained  )[ s    | e            | i           | o           | tail )
later edit     [  retained                                      )[ o           | tail )
```

The first edit affects a note at 108000. Its preceding s starts 6000 frames earlier. A different phase reaches the next unchanged note. Restore the state before s and regenerate all following samples including release. A second edit reuses the refreshed state at 204000. The third edit changes the shared fourth vowel. Six stem WAVs and their checkpoint lists matched separate full renders on Windows. Checkpoint damage, missing points, misplacement and a mismatched first restored point were refused. No real-time or elapsed-time claim follows from these frame counts.

### Optional process extension

Under [offline-singing/0.2](negotiation.md), advertise `range: {"mode":"causal-checkpoints/1","stateFormat":"formant-state-le/1"}` with a stable nonempty format ID and zero lookahead. This requires deterministic forward-only synthesis. A state may depend only on earlier events, the clock and fixed configuration. It must contain everything needed for a sample-exact restart. Bind model, voice, settings and implementation changes to a changed engineId. Global normalization, future context and untracked randomness invalidate this mode.

Return checkpoints in phoneme order, exactly one object per event. Use eventId, absolute integer frame equal to startFrame, and state as nonempty standard base64. Snapshot immediately before the first sample, after any gap reset and before applying new event controls. At most 65536 encoded characters per state and 4 MiB encoded per list. The host treats state as opaque bytes. Never deserialize executable content. The example uses little-endian nine binary64 values (phase, gain, previous noise, two samples for each of three resonators) and one uint32 noise seed.

The host compares the same controls and identity fields as the independent-event path. A changed clock, event placement, alignment or engine contract forces a full render. A changed note, pitch curve, unit or phone selects the earliest affected event. The request includes its checkpoint as resume, all remaining events, a shortened body on the original clock and a new requestId. The first returned checkpoint must exactly echo resume. Keep earlier points and replace the suffix. The report adds resumedAt on partial renders. The local receipt extends SHA-256 over canonical job bytes and PCM with the canonical checkpoint array. This detects accidental corruption in trusted local files. Missing or damaged receipts require a fresh run without --reuse. Checkpoints never enter the OSTF source.

The example synthesizes explicit IPA a, i, u, e, o, ɯ and s with a phase-continuous sawtooth, three resonances and deterministic filtered noise. A gap or unsupported event resets state. Only the written s, a, i, e and o were exercised here. No reading inference, intelligibility assessment, commercial host or language coverage test was performed.

<a id="es"></a>
## Español

Ejecute los comandos en carpetas nuevas. Compare original/duet.wav y last/duet.wav. El motor conserva la fase, los filtros y el estado del ruido antes de cada fonema. La edición de la tercera nota vuelve al fotograma 102000 para incluir la s adelantada y regenera hasta la cola. Una segunda edición empieza en 204000. Al cambiar la cuarta vocal se actualizan ambas voces. Seis WAV y sus estados coincidieron con la síntesis completa. No se evaluaron naturalidad, idiomas ni tiempo real.

<a id="zh"></a>
## 简体中文

用新目录运行上述命令，比较 original/duet.wav 和 last/duet.wav。引擎在每个音素开始前保存振荡相位、滤波器和噪声状态。修改第三个音符后，从第 102000 帧的提前辅音 s 开始重新合成，直到尾音结束。第二次修改从第 204000 帧开始。改变第四个元音时两个声部都更新。六个 WAV 及保存状态均与完整合成一致。未评估自然度、语言覆盖和实时性能。

Machine-assisted text · 機械支援による記述 · Texto asistido por máquina · 机器辅助编写
