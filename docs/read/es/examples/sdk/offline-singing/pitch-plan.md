# Offline singing 0.2 · offline-pitch-plan/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/pitch-plan.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/pitch-plan.md) [![Español](../../../../../images/nav/lang-es.svg)](pitch-plan.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/pitch-plan.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/pitch-plan.md)

[Español](#es)


[2エンジンの音程比較 / Compare pitch / Comparar tonos / 比较音高](compare-pitch.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Test](../../../../../../examples/sdk/offline-singing/check_pitch_plan.py) · [Held vowel](melisma.md#reselect) · [Index](README.md)

<a id="ja"></a>
## 日本語

DAWで伸ばした母音の音程を確認するには、--pitch-plan と --inspect を併用します。合成せずに、音素とノートの対応、ピッチカーブ、区間の先頭と最後のフレームのセント値を取得できます。--inspect を外すと合成結果にも同じ計画が付きます。実際の音程は別途WAVから測ります。

例では「さ」の母音を3音に伸ばします。1音目の途中でテンポが半分になるため、同じ100セントの上昇に後半は倍の時間がかかります。2音目は下降し、3音目は一定です。下図は曲頭からのフレームです。WAV内の位置は21,000を引いた値です。

<a id="en"></a>
## English

Use --pitch-plan with --inspect to display phoneme assignments, curves and first/last sample targets without rendering. Remove --inspect to include the plan in render reports. Measure the actual pitch separately from the WAV.

The vowel in さ spans three notes. Halving the tempo doubles the time needed for the second 100-cent rise. The next note falls and the last stays level. Subtract 21,000 from the absolute frames below for WAV offsets.

<a id="es"></a>
## Español

Use --pitch-plan con --inspect para ver los fonemas de cada nota, las curvas y los valores iniciales y finales sin sintetizar. Quite --inspect para incluir el plan en el informe de síntesis. La frecuencia real se mide en el WAV.

La vocal de さ abarca tres notas. Al reducir el tempo a la mitad, el segundo ascenso de 100 cents tarda el doble. La segunda nota desciende y la tercera se mantiene. Reste 21 000 a las posiciones absolutas del diagrama para localizar las muestras en el WAV.

<a id="zh"></a>
## 简体中文

同时使用 --pitch-plan 和 --inspect，无需合成即可查看音素与音符的对应关系、音高曲线以及区间首尾采样点的音分值。去掉 --inspect，合成报告也会包含该计划。实际音高需从 WAV 单独测量。

「さ」的元音延续三个音符。速度减半后，后半段上升 100 音分所需的时间加倍。第二个音符下降，第三个保持不变。下图的绝对帧号减去 21,000 即为 WAV 内的位置。

### 48 kHz · PPQ 960 · MIDI 62 / 65 / 69

```text
frame    21000   24000   36000           60000              108000       156000
BPM      120 ────────────┤ 60 ────────────────────────────────────────────────
IPA      s ───── a ──────────────────────┤ a ───────────────┤ a ─────────────┤
cents            0 ↗     +100 ↗     +200 │ +50 ↘        −50 │ −25 ───────────┤
```

| Frame | Target Hz | WAV Hz |
| ---: | ---: | ---: |
| 30000 | 302.27 | 302.21 |
| 42000 | 315.65 | 315.65 |
| 54000 | 324.90 | 324.86 |
| 72000 | 354.31 | 354.32 |
| 96000 | 344.22 | 344.23 |
| 120000 | 433.69 | 433.69 |

### PowerShell · Python 3.11+

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "pitch-demo"
python "$d/check_pitch_plan.py" $r
python "$d/negotiate.py" --strict --inspect --pitch-plan --mix --ipa-choices "$r/alternate.json" --apply-ipa "$r/selected.json" "$r/ramp.ostf" "$r/cli" python "$d/continuous.py" --singer compact
```

Use a new directory. Compare plans.json, measured.json and after/0.wav. The table uses the compact test singer after selecting a instead of ɑ. The estimator compares 100 ms windows separated by a candidate period, centered around the indicated frame. The test allows 0.25 Hz error at these six positions. The mix starts at frame 21000 and lasts 135480 frames including release. Editing the falling curve required refreshing the selection. The unchanged lower voice was reused. Both mixes matched full renders with explicit IPA. No naturalness, general language, real-time or third-party performance claim follows.

### Host contract

- The optional per-voice pitchPlan contains format, notes, pitchCurves and phonemes. It leaves the engine request and score unchanged. Join phonemes.noteId and pitchCurves.targetNoteId to notes.id. The projected symbol may be unsupported. Consult unsupported for silence diagnostics.
- Each note carries MIDI pitch (midi), gate ticks and frames, curveId or null, and segments. All frame intervals are absolute and half-open. firstCents applies at startFrame and lastCents at endFrame minus one. Interpolate linearly between these samples. A one-frame interval has one value. The diagram shows mathematical endpoints. At a step the new value takes effect at the boundary.
- Points carry clip-relative at and absolute frame. Linear ramps split at tempo changes with derived=true. Within the gate hold the nearest endpoint outside the points, or use zero without a curve. Multiple curves for one note are rejected in this mode. No pitch is inferred for pre-roll, release or unvoiced intervals from the plan. See the phoneme frames for early consonants.
- At frame f the reference target in Hz is 440 × 2^((midi − 69 + cents(f)/100)/12). This target describes note control, independent of voicing or engine response.
