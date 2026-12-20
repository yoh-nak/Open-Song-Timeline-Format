# OSTF 6.0.0 · offline-singing/0.2 · Harmony

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/harmony-phase.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/harmony-phase.md) [![Español](../../../../../images/nav/lang-es.svg)](harmony-phase.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/harmony-phase.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/harmony-phase.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_harmony_phase.py) · [Measurement](pulse-phase.md) · [Lyrics](moon.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_harmony_phase.py harmony-demo
~~~

~~~text
harmony.ostf · 120 → 100 → 80 BPM · 48000 Hz · start 21600 · length 211680
relative frame    0             46980                 118980               211680
semitones         12 7 9 7 12   | 4 3 4 3 4 3 4       | 12 7 5 4 7 12
extended          0             | 14/16               |  5/16
compact           13/16         |  6/16               |  0

132 windows       RMS dB (0 → selected)   minimum dB (0 → selected)   minimum dB (fixed 5/8)
extended          0.895 → 0.350           −1.732 → −1.052             −7.240
compact           0.715 → 0.690           −1.396 → −1.396             −5.854
extended.wav / compact.wav       0 (4.41 s) | 0.50 s | selected (4.41 s)
~~~

<a id="ja"></a>
## 日本語

日本語とスペイン語の同じ歌詞に、三度、五度、オクターブなどを組み合わせた。下声を16通り合成し、主声ごとに各区間で母音の最大減衰が初期値より大きくならない候補から、声部別パワーの和に対するRMS偏差が最小のものを選ぶ。全候補が無音の休符の中央でつなぐ。表の位置は出力先頭からのフレーム数。WAVは全体のRMSを合わせた比較用。compactの最大減衰は変わらなかった。自然さと歌詞の聞き取りは未試聴。

<a id="en"></a>
## English

Run in a new directory. This Japanese/Spanish duet changes the lower pitches while preserving the lyric and timing. Reusing the octave example's 5/8 offset makes cancellation worse. For each lead and section, minimize RMS deviation from independent power among 16 lower takes with equal window counts and no deeper minimum than phase zero. Cuts are midpoints of shared, exactly silent gaps of at least 960 frames. Mismatched scores, gates, PCM clocks or residual sound in such gaps raise ValueError.

preview.json identifies candidate requests, relative half-open spans, zero-based indices and metrics (zero, fixed 5/8, selected). The two *-lower.wav files are assembled stems without resumable state. Use original requests for edits. With the final offset pinned, raising the last lower note two semitones matched a full render of that take. The duet comparisons are RMS matched. No listening test, real-time test, new language or external engine validation.

<a id="es"></a>
## Español

El dúo en japonés y español alterna terceras, quintas y octavas. Para cada voz principal y tramo se elige entre 16 tomas graves la de menor desviación RMS sin empeorar la atenuación máxima frente a la fase cero. Los cortes se hacen en el centro de silencios comunes. La tabla indica posiciones relativas en muestras. Cada WAV compara la fase cero con la selección al mismo nivel RMS. La atenuación máxima de compact no cambió. Faltan pruebas de escucha y de tiempo real.

<a id="zh"></a>
## 简体中文

这段日语和西班牙语二重唱包含三度、五度和八度等音程。针对每种主唱和每个区段，从低声部的 16 个版本中选出最大衰减不超过零相位版本且均方根偏差最小的版本。仅在所有声部都静音的休止段中点拼接。表中帧数相对于输出起点。每个 WAV 先播放零相位版本，再播放所选版本，两段均方根电平一致。compact 的最大衰减没有变化。尚未进行听感和实时测试。
