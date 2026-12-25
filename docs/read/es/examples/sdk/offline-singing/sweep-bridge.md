# 雨 → eau · offline-singing/0.2 · --sweep-level=bridge

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/sweep-bridge.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/sweep-bridge.md) [![Español](../../../../../images/nav/lang-es.svg)](sweep-bridge.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/sweep-bridge.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/sweep-bridge.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host and test](../../../../../../examples/sdk/offline-singing/check_sweep_bridge.py) · [External excerpts](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_sweep_bridge.py bridge-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · A4 → A5
B−90 ms     B−70 ms          B−32 ms     B−20 ms          B
| reference |                  | analysis | minimum RMS   | /o/
                               drop from reference (dB)
                 B (frame)     extended /y o/     compact /i o/
100 BPM          203040        4.09 → 1.72         5.01 → 3.55
 90 BPM edit     203200        3.95 → 1.74         5.14 → 3.27
bridge-test/compare.html
~~~

## ja

[上昇時の音量補正](sweep-support.md#ja) の条件で `--sweep-level=bridge` を選ぶと、8半音を超える上昇時に母音の切り替え直前で弱まり、再び強くなる部分を最大3 dB補います。前後の母音が各250 ms以上で、境界をまたぐ補正がない場合に限ります。最後の32 msを4 ms窓で測り、どれかの窓が100 PCM単位のRMSを下回る場合は見送ります。エンジンIDは変わり、状態形式は `+sweep-join/2` のままです。

表は境界前20 msの最小5 ms RMSと基準との差です。境界前50 msから後10 msの発振周波数、境界以降の波形は従来の設定と一致しました。外部プロセスの8区間とテンポ編集後の両声部・ミックスは全曲合成と一致しました。聴感、言語別の明瞭度、実DAW、リアルタイムは未評価です。

## en

Under the [supported prerequisites](sweep-support.md#en), `--sweep-level=bridge` lifts a local trough before a rise greater than eight semitones by up to 3 dB. Both vowels must last at least 250 ms, with no correction across the boundary. Skip if any 4 ms window sampled every 2 ms over the last 32 ms falls below 100 PCM units RMS. The engine ID changes. State stays at `+sweep-join/2`.

The table compares the lowest 5 ms RMS in the final 20 ms to the reference. Oscillator frequency from −50 to +10 ms and PCM from the gate onward matched the previous mode. Eight external excerpts, edited stems and mix matched full renders. Listening, intelligibility, DAW and real-time use remain untested.

## es

Con los [mismos requisitos](sweep-support.md#es), `--sweep-level=bridge` compensa hasta 3 dB una caída local antes de un ascenso de más de ocho semitonos. Ambas vocales deben durar al menos 250 ms sin corrección que cruce el límite. Se omite si alguna ventana de 4 ms cada 2 ms en los últimos 32 ms baja de 100 unidades PCM RMS. Cambia el ID y se mantiene el estado `+sweep-join/2`.

La tabla compara el RMS mínimo de 5 ms en los últimos 20 ms con la referencia. Coincidieron la frecuencia del oscilador de −50 a +10 ms y el PCM desde el cambio con el modo anterior. Ocho fragmentos externos, las voces editadas y la mezcla coincidieron con la síntesis completa. Faltan pruebas de escucha, inteligibilidad, DAW y tiempo real.

## zh

沿用[相同条件](sweep-support.md#zh)，上行超过八个半音时，`--sweep-level=bridge` 对转换前的局部低谷最多补偿3 dB。两个元音各持续至少250 ms，且没有跨边界补偿。末尾32 ms内每2 ms测量4 ms窗口，任一窗口RMS低于100个PCM单位时跳过。引擎ID改变，状态格式仍为 `+sweep-join/2`。

表中比较末尾20 ms内最低5 ms RMS与基准的差值。边界前50 ms至后10 ms的振荡频率及边界后的PCM与原模式一致。外部进程的8个片段、变速后的声部和混音均与完整合成一致。尚未评估听感、语言清晰度、实际DAW及实时运行。
