# 雨 → eau · offline-singing/0.2 · --sweep-level=adaptive

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/sweep-fall.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/sweep-fall.md) [![Español](../../../../../images/nav/lang-es.svg)](sweep-fall.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/sweep-fall.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/sweep-fall.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host and test](../../../../../../examples/sdk/offline-singing/check_sweep_fall.py) · [External excerpts](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_sweep_fall.py fall-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · A4 → A3
B−120 ms    B−100 ms        B−72 ms         B−40 ms        B
| reference |                | adaptive      | bridge       | /o/
                              maximum 10 ms RMS rise (dB)
                B (frame)     extended /y o/     compact /i o/
100 BPM         203040        3.08 → 2.05         4.73 → 2.52
 90 BPM edit    203200        3.18 → 1.93         4.63 → 2.28
fall-test/compare.html
~~~

## ja

[従来の補正](sweep-bridge.md#ja) を使う設定で `--sweep-level=adaptive` を選ぶと、4半音を超える下降で、母音の切り替え前に音量の山を探す範囲を40 msから最大72 msまで広げます。下降幅、音程移行の長さ、直前の母音の長さに応じて2 ms刻みで決めます。エンジンIDは変わります。状態形式と先読み量は同じです。

表は境界前72 msを1 ms刻みで測った10 ms RMSの最大値と基準との差です。境界前72 msから後10 msの発振周波数と、境界以降のPCMは従来の設定と一致しました。外部プロセスの8区間、テンポ編集後の両声部とミックスは全曲合成と一致しました。比較試聴、言語別の明瞭度、実DAWとリアルタイムは未評価です。

## en

Use `--sweep-level=adaptive` with the [bridge prerequisites](sweep-bridge.md#en). On descents greater than four semitones, the peak correction window can grow from 40 to 72 ms in 2 ms steps according to interval, slide length and outgoing vowel duration. The engine ID changes. State format and lookahead stay the same.

The table reports the highest 10 ms RMS relative to the reference, sampled every millisecond in the last 72 ms. Oscillator frequency from −72 to +10 ms and PCM from the boundary onward matched bridge mode. Eight external excerpts, edited stems and mix matched full renders. Listening, intelligibility, DAW and real-time use remain untested.

## es

Con los [mismos requisitos](sweep-bridge.md#es), `--sweep-level=adaptive` amplía la ventana de corrección de 40 a 72 ms en pasos de 2 ms para descensos de más de cuatro semitonos según el intervalo, el deslizamiento y la duración de la vocal anterior. Cambia el ID y se mantienen el formato de estado y la anticipación.

La tabla compara el máximo RMS de 10 ms cada milisegundo en los últimos 72 ms con la referencia. Coincidieron la frecuencia del oscilador de −72 a +10 ms y el PCM desde el cambio con el modo anterior. Ocho fragmentos externos, las voces editadas y la mezcla coincidieron con la síntesis completa. Faltan pruebas de escucha, inteligibilidad, DAW y tiempo real.

## zh

沿用[相同条件](sweep-bridge.md#zh)，选择 `--sweep-level=adaptive`。下行超过四个半音时，按音程、滑音长度及前一元音时长，以2 ms为步长将峰值校正窗口从40 ms扩展到最多72 ms。引擎ID改变，状态格式与前瞻长度不变。

表中为末尾72 ms内每毫秒测量的10 ms RMS最大值与基准的差值。边界前72 ms至后10 ms的振荡频率及边界后的PCM与原模式一致。外部进程的8个片段、变速后的声部和混音均与完整合成一致。尚未评估听感、语言清晰度、实际DAW及实时运行。
