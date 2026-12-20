# OSTF 6.0.0 · offline-singing/0.2 · --nasal-support

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-support.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-support.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-support.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-support.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-support.md)

[Español](#es)


[高音の n / High n / n aguda / 高音 n](nasal-n-support.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_nasal_support.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Nasal entry](nasal-entry.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_nasal_support.py support-demo
```

```text
support.ostf           そ       の       ま       ま       に
IPA                    so      no       ma      ma      ni
MIDI                   64      69       69      64      62
BPM                    120  →  150
A                      --nasal-m --nasal-blend --nasal-closure
B                      A + --nasal-support
extended-ab.wav        A → 500 ms → B
compact-wide-ab.wav    A → 500 ms → B
after/mix.wav          B + harmony
```

measurements.json · 48 kHz · o→m · 20 log₁₀(RMS[-10,0) / RMS[0,10)) dB · ms

MIDI | extended A | extended B | compact-wide A | compact-wide B
---:|---:|---:|---:|---:
55 | 1.61 | 1.61 | 1.60 | 1.60
60 | 0.63 | 0.63 | 1.40 | 1.40
64 | 1.95 | 1.95 | 1.81 | 1.81
67 | 7.25 | 5.83 | 5.93 | 4.55
69 | 13.05 | 6.49 | 10.82 | 4.42
71 | 16.31 | 8.99 | 15.48 | 7.93
74 | 13.10 | 4.88 | 17.05 | 8.33
76 | 11.56 | 1.63 | 14.72 | 4.30
79 | 18.61 | 4.73 | 14.33 | 1.32

<a id="ja"></a>
## 日本語

「そのままに」の「の→ま」を、実効値をそろえた主旋律で比較できます。B は A の3設定が必要です。声の基本周波数が350 Hzを超えると m の低い共鳴を275 Hzから徐々に引き上げます。上限は750 Hzです。表は「の」と最初の「ま」を同じ高さに変えた試験です。正の値は m に入った直後の10 msが直前より弱いことを示します。元のメロディーでは両声種とも声帯音源の位相が一致し、最初の m の推定音高は439.99〜440.64 Hzでした。自然さと歌詞の明瞭さは未試聴です。

<a id="en"></a>
## English

Compare the first o→m in the RMS-matched leads. B requires the three flags in A. Above a fundamental of 350 Hz, the lowest m resonance rises gradually from 275 Hz, capped at 750 Hz. The table moves no and the first ma to the same MIDI pitch. Positive values mean the first 10 ms of m are quieter than the preceding 10 ms. Both singers retained the source phase on the original melody. Estimates for the first m were 439.99–440.64 Hz. Naturalness and clarity await listening.

<a id="es"></a>
## Español

Compare la primera transición o→m al mismo nivel RMS. B requiere las tres opciones de A. Si la frecuencia fundamental supera 350 Hz, la resonancia más baja de m sube desde 275 Hz hasta un máximo de 750 Hz. En la tabla, no y la primera ma comparten la misma nota MIDI. Los valores positivos indican que los primeros 10 ms de m son más débiles que los 10 ms anteriores. Ambas voces conservaron la fase de la fuente en la melodía original. La primera m se estimó entre 439,99 y 440,64 Hz. Falta evaluar la naturalidad y la claridad de oído.

<a id="zh"></a>
## 简体中文

两段主唱已对齐均方根电平，可比较第一次 o→m。B 需要 A 中的三个选项。基频超过 350 Hz 时，m 的最低共振峰从 275 Hz 逐渐升高，上限为 750 Hz。表中将 no 和第一个 ma 设为相同的 MIDI 音高。正值表示 m 开始后 10 ms 的电平低于之前的 10 ms。原旋律中两种歌声的声源相位均保持一致，第一个 m 的估算音高为 439.99 至 440.64 Hz。自然度和清晰度尚未试听。
