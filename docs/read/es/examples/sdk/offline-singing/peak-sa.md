# offline-singing/0.2 · peak_sa.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/peak-sa.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/peak-sa.md) [![Español](../../../../../images/nav/lang-es.svg)](peak-sa.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/peak-sa.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/peak-sa.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/peak_sa.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_peak_sa.py) · [Sine controls](../../../../../../examples/sdk/offline-singing/check_register_sa.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/register_sa.py" register
python -B -X utf8 "$d/peak_sa.py" register
python -B -X utf8 "$d/check_peak_sa.py" register
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
register/81/{original,reverse}/selected.wav → aligned.wav · RMS 2048 ±0.1
aligned.json · 48000 Hz mono s16 [28800,191280) · resume 100800
/sa/ MIDI 81 × 4 · turn ±55 cents at 18.75 ms
                                      selected   aligned   worse
phase RMS (degrees)                      4.304     0.459    0/4
mean |peak estimate − target| (cents)
  phase slopes                           4.921     0.815    0/4
  15 ms autocorrelation                 16.825    17.112    2/4
sine calibration · 2 directions × 8 phases × 3 offsets (−20,0,+20 cents)
MIDI                                      57        69       81
max |estimate − actual| (cents)          2.044     1.443    0.482
~~~

## ja

[倍音](high-s.md#ja)

[音域比較](register-sa.md#ja)の高音 /sa/ だけで、指定カーブに沿う基本波の位相から母音内の読み出し位置を最大6サンプルずらす。3.75〜30 msに限定し、先行子音と他の音符は保持。基本波が弱い場合や5 msの実効値差が5%を超える場合は見送る。測定した実効値比は0.9936〜1.0099。二声の配役を交換し、部分と全体のPCMが一致。

推定には音声、基準のMIDI音高、折り返し時刻を使う。前後の位相変化を2種類の幅で測り、ピークまで外挿する。正弦波144例と一定音48例で確認。従来の窓では平均偏差が増えた。実際の歌声の瞬間音程は未確定。共通コードのオフライン例で、聴感、言語全般、実機DAW、リアルタイムは未評価。

## en

[Harmonics](high-s.md#en)

For high /sa/ in the [register comparison](register-sa.md#en), shift read positions by up to six samples using fundamental phase relative to the score. Limit changes to 3.75–30 ms in the vowel. Preserve consonants and other notes. Bypass weak fundamentals and 5 ms RMS changes over 5%. Measured ratios were 0.9936–1.0099. Resumed and full PCM matched with swapped parts.

Estimate the peak from audio, nominal MIDI and turn time by extrapolating symmetric phase slopes at two widths. Tested on 144 sine turns and 48 flat controls. The legacy window showed higher mean deviation. Instantaneous vocal pitch remains uncertain. Shared offline code only. Listening, general language support, DAWs and real time untested.

## es

[Armónicos](high-s.md#es)

En el /sa/ agudo de la [comparación de registros](register-sa.md#es), la fase fundamental respecto al tono indicado desplaza la lectura hasta seis muestras entre 3,75 y 30 ms de la vocal. Se conservan consonantes y demás notas. Se omite el ajuste con fundamental débil o cambios RMS superiores al 5% en 5 ms. Razones medidas de 0,9936 a 1,0099. El PCM parcial coincidió con el completo al intercambiar las voces.

Se extrapolan pendientes de fase simétricas de dos anchos usando audio, MIDI nominal e instante de giro. Se probaron 144 giros sinusoidales y 48 controles constantes. La ventana anterior mostró mayor desviación media. El tono vocal instantáneo sigue siendo incierto. Código común sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[谐波](high-s.md#zh)

仅对[音区比较](register-sa.md#zh)中的高音 /sa/，依据基频相对指定音高的相位调整读取位置，最多六个采样点。仅处理元音的 3.75–30 ms，保留辅音与其他音符。基频弱或 5 ms 均方根变化超过 5% 时跳过。实测比值为 0.9936–1.0099。交换声部后局部和完整合成 PCM 一致。

根据音频、标称 MIDI 音高和转折时刻，用两种宽度的对称相位斜率外推峰值。测试 144 个正弦转折和 48 个恒定音。原窗口的平均偏差增加。歌声瞬时音高仍未确定。仅验证共享代码的离线示例，未评估听感、通用语言支持、实际 DAW 或实时性能。
