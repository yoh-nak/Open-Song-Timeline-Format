# --gap-tail-shape · 48 kHz · s16le

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/gap-tail.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/gap-tail.md) [![Español](../../../../../images/nav/lang-es.svg)](gap-tail.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/gap-tail.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/gap-tail.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_gap_tail.py) · [25 ms](gap-vowels.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/offline-singing/check_gap_tail.py build/gap-tail-test
python -B examples/sdk/offline-singing/check_gap_tail_contexts.py build/gap-tail-extra
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · extended + compact-wide · /a i ɯ e o u/ → 25 ms → /sa/

D = 20 log₁₀(RMS[−5, 0 ms) / RMS[−10, −5 ms))

| MIDI 69, 72, 74, 76 · 24 pairs | --gap-vowel-balance | + --gap-tail-shape |
|---|---:|---:|
| mean abs(D₁ − D₂) | 1.310 dB | 1.012 dB |
| max abs(D₁ − D₂) | 2.558 dB | 1.944 dB |
| MIDI 72 /e/ | 0.216 dB | 0.214 dB |
| MIDI 72 /o/ | 0.165 dB | 0.165 dB |

[+24](../../../../../../examples/sdk/offline-singing/check_gap_tail_contexts.py) · gaptail2/1 · MIDI 71 /i ma/, 73 /e na/, 75 /o a/

| ms | pairs | mean abs(D₁ − D₂) | + --gap-tail-shape |
|---|---:|---:|---:|
| 6.25, 25, 35.417 | 9 | 1.564 dB | 1.236 dB |
| 50 | 3 | PCM | = |

## en

The revised engine limits the requested change in decay ratio smoothly to 0.7 dB. A 0.625 ms ramp at both ends of each bin reduces sensitivity to waveform peaks. In the additional test each pickup was paired with one pitch and vowel. Silence and following samples were unchanged.

Add --gap-tail-shape to --gap-vowel-balance to adjust the last 10 ms before a short rest. Depth rises from 400 to 500 Hz. The trial targets a final 5 ms RMS one quarter of the previous 5 ms, with 0.75 dB tolerance and at most 1.5 dB gain or attenuation per sample. The singer difference narrowed in 20 pairs and stayed level in 4 at 0.001 dB precision. Across 72 cases the 10 ms level changed by less than 0.001 dB. MIDI 55 and 67, silence and the next syllable were unchanged. No listening, DAW or realtime test.

## ja

改訂版では減衰比の補正量に0.7 dBの緩やかな上限を設け、各区間の両端で0.625ミリ秒かけてゲインを変えます。追加試験は後続音ごとに音高と母音を1種類ずつ組み合わせました。無音と後続音の波形は変わりませんでした。

--gap-vowel-balance に --gap-tail-shape を加えると、短い休符前の最後の10ミリ秒で減衰を調整します。400～500 Hzで徐々に効きます。最後の5ミリ秒の実効値を直前5ミリ秒の4分の1に近づける試験設定で、許容幅は0.75 dB、各サンプルの増減は最大1.5 dBです。シンガー間の差は0.001 dB単位で20組が縮小、4組が同じでした。全72例で10ミリ秒全体の音量変化は0.001 dB未満でした。MIDI 55と67、休符と後続音は変化していません。試聴、実DAW、実時間処理は未検証です。

## es

La revisión limita suavemente el cambio de la razón de decaimiento a 0,7 dB. Cada extremo de la ventana usa una rampa de 0,625 ms. La prueba adicional combina cada ataque con una altura y vocal. Silencio y muestras siguientes sin cambios.

Añada --gap-tail-shape a --gap-vowel-balance para ajustar los últimos 10 ms antes de una pausa breve. La intensidad aumenta de 400 a 500 Hz. El objetivo experimental del RMS final de 5 ms es un cuarto del anterior, con tolerancia de 0,75 dB y ajuste máximo de 1,5 dB por muestra. La diferencia entre voces disminuyó en 20 pares y se mantuvo en 4 con precisión de 0,001 dB. En 72 casos el nivel de 10 ms cambió menos de 0,001 dB. MIDI 55 y 67, silencio y sílaba siguiente sin cambios. Sin escucha, DAW ni tiempo real.

## zh

新版将衰减比的调整平滑限制在 0.7 dB，每个窗口两端使用 0.625 毫秒的渐变。额外测试中每种后续音搭配一个音高和元音。静音与后续波形保持不变。

在 --gap-vowel-balance 基础上添加 --gap-tail-shape，调整短停顿前最后 10 毫秒的衰减。强度从 400 至 500 Hz 逐渐增加。实验目标为最后 5 毫秒的有效值接近前 5 毫秒的四分之一，容差 0.75 dB，每个采样点最多增减 1.5 dB。两种声线差异以 0.001 dB 为单位在 20 组缩小、4 组不变。全部 72 例的 10 毫秒整体电平变化小于 0.001 dB。MIDI 55、67、静音和后续音节均未改变。未验证听感、真实 DAW 或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
