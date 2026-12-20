# Offline singing 0.2 · offline-pitch-comparison/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/compare-pitch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/compare-pitch.md) [![Español](../../../../../images/nav/lang-es.svg)](compare-pitch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/compare-pitch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/compare-pitch.md)

[Español](#es)


[母音の無音区間 / Vowel gaps / Silencios en vocales / 母音静音区间](vowel-gaps.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Compare](../../../../../../examples/sdk/offline-singing/compare_pitch.py) · [Test](../../../../../../examples/sdk/offline-singing/check_pitch_comparison.py) · [Pitch plan](pitch-plan.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

母音「ɑ」を3音に伸ばした試験では、Compact は先行子音と下声を残し、未対応の母音区間だけを無音にしました。6か所とも unsupported を返し、音程差は省略します。周期が曖昧な波形は uncertain として理由を示します。DAWでは値のない音程差を0セントとして表示しないでください。

同じスコアの合成結果を声部IDで照合し、指定した曲頭基準フレームの音程を比較します。下の例では左のWAVが21,000フレーム目、右が曲頭から始まります。右のエンジンは「s」を発音できません。厳格モードでは停止し、通常モードでは無音を置きます。遅延補正後の右の主旋律と下声は、どちらも24,000フレーム目で鳴り始めました。

対象は48 kHzの単独声部で、目標周波数が250～500 Hzの安定した母音区間です。6か所で測った差の最大値は約0.38セントでした。音質や発音の自然さは評価していません。

<a id="en"></a>
## English

In the three-note ɑ test, Compact retained the consonant and lower voice and silenced the unsupported vowel. All six positions returned unsupported. Ambiguous PCM returns uncertain with a reason. Leave missing pitch differences blank.

Compare the same score by voice ID and absolute song frame. The left WAV starts at frame 21000 and the right at zero. The right engine lacks s. Strict mode stops, while permissive mode leaves silence. After latency compensation both right stems first sound at frame 24000.

Use individual 48 kHz stems and sustained vowels with targets from 250 to 500 Hz. The largest measured difference at six positions was about 0.38 cents. This does not assess pronunciation or perceived quality.

<a id="es"></a>
## Español

En la prueba de ɑ sobre tres notas, Compact conservó la consonante y la voz inferior y silenció la vocal. Los seis puntos devolvieron unsupported. Si el periodo es ambiguo, uncertain indica el motivo. Deje en blanco las diferencias ausentes.

Compare la misma canción por ID de voz y posición absoluta. El WAV izquierdo empieza en 21000 y el derecho en cero. El motor derecho no admite s. El modo estricto detiene la síntesis y el permisivo deja silencio. Tras compensar la latencia, ambas voces del motor derecho empiezan en 24000.

Use pistas vocales individuales a 48 kHz y vocales sostenidas con objetivos de 250 a 500 Hz. La diferencia máxima en seis puntos fue de unos 0,38 cents. No se evaluaron la pronunciación ni la calidad percibida.

<a id="zh"></a>
## 简体中文

在跨三个音符的 ɑ 测试中，Compact 保留先行辅音和低声部，仅将不支持的元音静音。六处均返回 unsupported。周期不明确时，uncertain 附带原因。缺失的音高差应留空，不要显示为零。

按声部 ID 和歌曲绝对帧号比较同一首歌。左侧 WAV 从第 21000 帧开始，右侧从零开始。右侧引擎不支持 s，严格模式会停止合成，宽松模式则保留静音。补偿延迟后，右侧两个声部都在第 24000 帧开始发声。

请使用 48 kHz 的单独声部和目标频率在 250 至 500 Hz 之间的持续元音。六个测量位置的最大差异约为 0.38 音分。未评估发音自然度或主观音质。

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "pitch-comparison-demo"
python "$d/check_pitch_comparison.py" $r
python "$d/compare_pitch.py" "$r/python" "$r/node" voice.lead 30000 42000 54000 72000 96000 120000
```

Use a new directory. The first command saves ramp.ostf, comparison.json and the render directories. The second only reads trusted local stems, requests and receipts. Compare the lead WAVs (0.wav), not the mixes. The mixed directory combines the Node.js lead and the reused Python lower voice.

```text
song frame      0       21000    24000      36000        156000
Python                  s ────── a ──────────┬───────────┤ +480
Node.js         silence ──────── a ──────────┴───────────┤ +960
BPM             120 ─────────────────────────┤ 60
```

| Song frame | Python Hz | Node.js Hz | Right − left (cents) |
| ---: | ---: | ---: | ---: |
| 30000 | 302.206 | 302.272 | +0.375 |
| 42000 | 315.652 | 315.668 | +0.084 |
| 54000 | 324.864 | 324.915 | +0.273 |
| 72000 | 354.320 | 354.309 | −0.054 |
| 96000 | 344.233 | 344.218 | −0.074 |
| 120000 | 433.690 | 433.691 | +0.004 |

### Host contract

- Supply 1–64 integer song frames. The source digest and projected note, curve and phoneme plans must match. Origins, latency and release may differ. Each wavFrame equals frame minus that side’s startFrame. The host has already compensated latency.
- Keep 2600 frames on either side within the same phoneme and pitch segment. Invalid windows, missing voices, stale receipts or incompatible plans stop the comparison. Targets come from the projected note and cents at the requested frame.
- The probe compares two 4800-sample windows using squared differences. It searches approximately ±10% around the target **period** and interpolates the minimum. It cannot establish octave accuracy or reliably track arbitrary speech, noise or rapid modulation.
- estimated provides measuredHz and errorCents. Only two estimates yield rightMinusLeftCents. Other statuses are unsupported (engine inventory), flat (constant samples), outside-search (minimum at a search edge) and uncertain (weak or ambiguous minimum). A completed comparison can contain non-estimates. No automatic acceptance threshold is applied by the command.
- These local probes demonstrate timing and pitch only. No commercial engine, real-time or general language coverage was tested.

<a id="confidence"></a>
### [check_pitch_confidence.py](../../../../../../examples/sdk/offline-singing/check_pitch_confidence.py) · offline-pitch-comparison/1

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "pitch-confidence-demo"
python "$d/check_pitch_confidence.py" $r
python "$d/compare_pitch.py" "$r/compact" "$r/extended" voice.lead 30000
```

Use a new directory. comparison.json uses Extended on the left. The second command reverses the order. probes.json contains separate synthetic PCM measurements.

```text
48 kHz          21000  24000      60000         108000       156000
Extended lead   s ──── ɑ ───────── ɑ ─────────── ɑ ───────────┤
Compact lead    s ──── silence ───────────────────────────────┤
Compact lower          a ─────────────────────────────────────┤
```

| status | reason | Interpretation |
| --- | --- | --- |
| unsupported | — | The engine does not advertise this event. No PCM estimate was attempted. |
| uncertain | vowel-silence | The measurement overlaps a [silent vowel interval](vowel-gaps.md). See gaps for frame positions. |
| uncertain | weak-periodicity | No reference variation or minimum squared difference above 20% of mean-centered reference energy. |
| uncertain | ambiguous-minimum | Tied minima or no positive curvature for interpolation. |
| uncertain | shorter-period | A half or third period fits within an extra 2% of reference energy. periodDivisor identifies the tested divisor. |

A constant window outside the vowel silence check remains flat. An edge minimum remains outside-search. Never fill an absent measuredHz, errorCents or rightMinusLeftCents with zero. Existing readers may ignore reason and periodDivisor. Some previously estimated windows now return uncertain.

The test used four target frequencies (250, 300, 359.46 and 500 Hz) at two DC offsets (0 and 12000 signed PCM units). All eight matching tones were measured within 0.01 Hz. The probe withheld all 16 double/triple-frequency tones and both seeded noise windows. These heuristics do not identify the actual octave or guarantee that arbitrary noise will be rejected. The thresholds are local to this example.
