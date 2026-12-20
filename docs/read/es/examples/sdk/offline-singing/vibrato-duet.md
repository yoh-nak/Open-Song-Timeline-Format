# OSTF 6.0.0 · offline-singing/0.2 · --vibrato-rate

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vibrato-duet.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vibrato-duet.md) [![Español](../../../../../images/nav/lang-es.svg)](vibrato-duet.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vibrato-duet.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vibrato-duet.md)

[Español](#es)


[休符前の語尾 / Pre-rest releases / Finales antes de pausas / 休止前的尾音](staggered-preview.md)

[子音と語尾の保護 / Vowel-only preview / Solo vocales / 仅处理元音](vowel-preview.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_vibrato_duet.py) · [Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Vibrato](evolving-vibrato.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_vibrato_duet.py duet-demo
python examples/sdk/offline-singing/duet_preview.py duet-demo/67-vary
~~~

~~~text
64.ostf G4 + E4 · 67.ostf G4 + G4 · 120 → 60 BPM
PCM 48 kHz mono s16 · start 21000 · /i/ 24000 · 135000 + 480 frames
0 s               2.8225    3.3225                 6.145 s
rates-64.wav      auto    | 0.5 s | 5.75 Hz
rates-67.wav      auto    | 0.5 s | 5.75 Hz
unison-vary.wav   mix     | 0.5 s | preview   (auto)
unison-5.75.wav   mix     | 0.5 s | preview   (5.75 Hz)

results.json · /i/ + 0.5–2.5 s · 40 ms RMS · 10 ms hop
                 F0 modulation Hz    r      mix ΔdB → preview ΔdB
64-steady       5.30 / 5.25       -0.941      1.08 → 1.08
64-vary         5.32 / 5.25       -0.936      1.17 → 1.17
64-4.9          5.32 / 4.88        0.375      1.35 → 1.35
64-5.75         5.32 / 5.73       -0.075      1.29 → 1.29
67-steady       5.30 / 5.25       -0.933      6.33 → 3.17
67-vary         5.32 / 5.26       -0.933      7.56 → 3.80
67-4.9          5.32 / 4.88        0.372     10.54 → 6.93
67-5.75         5.32 / 5.73       -0.080     11.38 → 7.64
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。rates は下声だけの速さを変え、unison は同じ二声のミックスを比較します。各組の実効値をそろえました。steady は従来の揺れ、vary は深さと速さが変化する設定です。r は各声部の指定音からのずれの相関、Δ は音量の最大値と最小値の差です。揺れが独立してもユニゾンの音量差が広がる場合があります。

--vibrato-rate は --vibrato と併用し、声部ごとに基準値を4〜7 Hzで指定できます。省略時は従来どおりです。主旋律の最後を A4 に編集した部分合成と全体合成は試聴用ミックスまで一致しました。

2行目の Python コマンドは、同じ開始位置と長さに整列した2本の offline-mix/1 の声部から preview.wav を再生成します。40 ms の窓で干渉を測り、5 ms ごとに −1.8〜+3.5 dB の範囲でゲインを補間します。必要時は全体を縮小します。完全に相殺した音は戻せません。元の音声は保持します。聴感とリアルタイム処理は未検証です。

<a id="en"></a>
## English

Use a new directory. RMS-matched rates pairs change only the lower voice rate. Unison pairs compare mixes of identical stems. Steady uses the earlier vibrato, vary the evolving one. The pitch deviations have correlation r. Δ is the level range. Less correlated motion can still increase unison level swings.

With --vibrato, --vibrato-rate sets a nominal 4–7 Hz per voice. Omitting it retains the default. A final lead edit to A4 matched fresh rendering through the preview.

The second Python command regenerates preview.wav from two aligned equal-length offline-mix/1 stems. It measures interference over 40 ms, interpolates gains every 5 ms within −1.8 to +3.5 dB and scales the result down if necessary. Complete cancellation is unrecoverable. Originals remain intact. Listening and real time are untested.

<a id="es"></a>
## Español

Use una carpeta nueva. Los pares rates igualados por RMS cambian solo la velocidad de la voz inferior. Unison compara mezclas de las mismas pistas. Steady usa el vibrato anterior y vary el variable. r es la correlación de las desviaciones de tono y Δ el recorrido de nivel. Una correlación menor puede aumentar las oscilaciones al unísono.

Con --vibrato, --vibrato-rate fija una frecuencia nominal por voz de 4 a 7 Hz. Sin la opción se conserva el valor habitual. La edición final a A4 coincidió con la síntesis completa, incluida la preescucha.

El segundo comando Python regenera preview.wav a partir de dos pistas offline-mix/1 alineadas de igual longitud. Mide interferencias en 40 ms, interpola ganancias cada 5 ms entre −1,8 y +3,5 dB y reduce el nivel global si hace falta. No recupera cancelaciones totales. Conserva los originales. Sin evaluación auditiva ni pruebas en tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。各组按 RMS 匹配音量。rates 只改变低声部颤音速度，unison 比较相同分轨的两种混音。steady 使用原颤音，vary 使用渐变颤音。r 表示两声部音高偏差的相关系数，Δ 表示音量极差。相关性降低时，齐唱音量起伏仍可能增大。

配合 --vibrato 使用 --vibrato-rate 可为每个声部指定 4 至 7 Hz 的基准频率。省略时保留原设置。主旋律末音改为 A4 后，局部与完整合成的试听混音一致。

第二条 Python 命令用两条已对齐且等长的 offline-mix/1 分轨重新生成 preview.wav。在 40 ms 窗口内测量干涉，每 5 ms 插值调整 −1.8 至 +3.5 dB 的增益，必要时降低整体音量。完全抵消的信号无法恢复。保留原音频。尚未测试听感和实时处理。
