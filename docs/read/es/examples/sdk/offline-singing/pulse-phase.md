# OSTF 6.0.0 · offline-singing/0.2 · --pulse-phase

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/pulse-phase.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/pulse-phase.md) [![Español](../../../../../images/nav/lang-es.svg)](pulse-phase.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/pulse-phase.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/pulse-phase.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_pulse_phase.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](moon.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_pulse_phase.py pulse-demo
~~~

~~~text
moon.ostf · 120 → 100 → 80 BPM · 48 kHz · start 21600 · 211200 + 480 frames
lead + compact-wide    lower 0 → 5/8 cycle     minimum dB     RMS deviation dB
extended               132 vowel windows      −5.88 → −2.81    3.42 → 1.16
compact                132 vowel windows      −7.27 → −0.58    3.92 → 0.78
extended.wav / compact.wav / lower.wav   A 4.41 s | 0.50 s | B 4.41 s
~~~

<a id="ja"></a>
## 日本語

日本語とスペイン語の二声で、同時に歌う母音が弱くなる現象を測定した。下声の声帯振動の読み出し位置を8通り試し、主声を切り替えても音量のずれが小さい5/8周期をこの曲用に選んだ。表は声部別のパワーの和を基準にした最小値と二乗平均平方根。各WAVは全体のRMSを合わせ、変更前、変更後の順に収録。下声の最終音を編集しても選んだ値を固定し、差分合成と全体合成が一致した。聞き取りやすさ、自然さ、他の言語やリアルタイム動作は未評価。

<a id="en"></a>
## English

Use a new output directory. The experimental renderer accepts --pulse-phase CYCLES with --glottal only, finite and in [0, 1). Zero preserves the default engine identity. A nonzero offset changes its cache identity. No SDK or score change.

For this Japanese/Spanish octave duet, measure() returns window count, extrema and RMS deviation of 10 log10(sum((x+y)²) / sum(x²+y²)), floored at −30 dB. Use 40 ms windows every 20 ms entirely inside both vowel masks with each RMS above 100 s16 units. Missing joint windows or incompatible clocks raise ValueError. The table shows minima and RMS. selection.json records all eight lower offsets k/8 and minimizes the larger RMS across two leads. Pin the selected value for edits. Four resumes and a final note edit (+2 semitones) matched full PCM and checkpoints. WAV pairs are RMS matched, original first. Listening, other languages and real-time operation remain untested.

<a id="es"></a>
## Español

En este dúo en japonés y español se probaron ocho fases de la voz grave. Se eligieron 5/8 de ciclo para reducir la desviación con ambas voces principales. La tabla indica el mínimo y la desviación RMS respecto a la suma de potencias individuales en vocales simultáneas. Cada WAV reproduce primero el original y luego el ajuste con el mismo nivel RMS. Al editar la última nota con fase fija, el cálculo parcial coincidió con el completo. Quedan pendientes la escucha, otros idiomas y el tiempo real.

<a id="zh"></a>
## 简体中文

在这段日语和西班牙语二重唱中，测试了低声部的八种相位。综合两种主唱的结果，本曲选择了 5/8 周期。表中以两声部各自功率之和为基准，列出同时唱元音时的最小偏差和均方根偏差。每个 WAV 先播放原版，再播放调整版，两段的均方根电平一致。固定相位后编辑最后一个音符，局部合成与完整合成一致。尚未进行听感、其他语言或实时测试。
