# OSTF 6.0.0 · offline-singing/0.2 · --nasal-n-support

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-n-support.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-n-support.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-n-support.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-n-support.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-n-support.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_nasal_n_support.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [High m](nasal-support.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_nasal_n_support.py high-n-demo
```

```text
support.ostf           そ       の       な       の       り
IPA                    so      no       na      no      ɾi
MIDI                   64      69       69      64      62
BPM                    120  →  150
A                      --nasal-n --nasal-blend --nasal-closure
B                      A + --nasal-n-support
extended-ab.wav        A → 500 ms → B
compact-wide-ab.wav    A → 500 ms → B
after/mix.wav          B + harmony
```

measurements.json · 48 kHz · o→n · 20 log₁₀(RMS[-10,0) / RMS[0,10)) dB · ms

MIDI | extended A | extended B | compact-wide A | compact-wide B
---:|---:|---:|---:|---:
55 | 2.06 | 2.06 | 2.03 | 2.03
60 | 1.10 | 1.10 | 1.83 | 1.83
64 | 0.28 | 0.28 | 0.12 | 0.12
67 | 5.21 | 5.10 | 3.92 | 3.82
69 | 9.44 | 6.76 | 7.30 | 4.71
71 | 15.51 | 8.96 | 14.65 | 7.87
74 | 4.53 | 2.78 | 8.27 | 6.08
76 | 6.45 | 1.69 | 9.67 | 4.45
79 | 5.96 | 4.17 | 2.12 | 0.74

<a id="ja"></a>
## 日本語

「その名乗り」の「の→な」を実効値をそろえた主旋律で比較できます。B は A の3設定が必要です。基本周波数が375 Hzを超えると n の低い共鳴を300 Hzから引き上げ、600 Hz以上では補正を抑えます。表は「の」と「な」を同じ高さに動かした試験です。正の値は n の最初の10 msが直前の10 msより弱いことを示します。

別の試験では同じ440 Hzで n と m を入れ替え、最初の12.5 msの第4倍音と基本波の振幅比を fourth.json に記録します。倍音差は音響上の特徴です。自然さや聞き分けやすさは未試聴です。

<a id="en"></a>
## English

Compare o→n in the RMS-matched leads. B requires the three flags in A. Above 375 Hz the lowest n resonance rises from 300 Hz, with less correction above 600 Hz. The table moves no and na together. Positive values mean the first 10 ms of n are quieter than the preceding 10 ms. A separate 440 Hz substitution measures fourth harmonic relative to fundamental over the first 12.5 ms of n and m in fourth.json. Naturalness and intelligibility await listening.

<a id="es"></a>
## Español

Compare o→n al mismo nivel RMS. B requiere las tres opciones de A. Por encima de 375 Hz la resonancia inferior de n sube desde 300 Hz, con menor corrección a partir de 600 Hz. En la tabla, no y na comparten la nota MIDI. Los valores positivos indican que los primeros 10 ms de n son más débiles que los 10 ms anteriores. Otra prueba a 440 Hz registra en fourth.json el cuarto armónico respecto de la fundamental durante los primeros 12,5 ms de n y m. Falta evaluar de oído la naturalidad y la claridad.

<a id="zh"></a>
## 简体中文

两段主唱已对齐均方根电平，可比较 o→n。B 需要 A 中的三个选项。基频超过 375 Hz 时，n 的最低共振峰从 300 Hz 逐渐升高，600 Hz 以上减小修正幅度。表中将 no 和 na 设为相同的 MIDI 音高。正值表示 n 开始后 10 ms 的电平低于之前的 10 ms。另一项测试在 440 Hz 下替换 n 和 m，将起始 12.5 ms 内第四谐波与基波的振幅比记录在 fourth.json 中。自然度和可辨度尚未试听。
