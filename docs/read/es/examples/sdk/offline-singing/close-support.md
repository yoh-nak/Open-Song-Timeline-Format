# OSTF 6.0.0 · offline-singing/0.2 · 高音の「ひ」「ふ」

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/close-support.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/close-support.md) [![Español](../../../../../images/nav/lang-es.svg)](close-support.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/close-support.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/close-support.md)

[Español](#es)


[共鳴と音程変化 / Resonance and bends / Resonancia y afinación / 共鸣与滑音](s-resonance.md)

[高音の立ち上がり / High vowel entries / Ataques agudos / 高音起音](voiced-entry.md)

[短い高音の母音 / Short high vowels / Vocales agudas breves / 短高音元音](short-close.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_close_support.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [A](syllable-balance.md) · [i ↔ u](rounded-bend.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_close_support.py register-demo
```

```text
flowers.ostf       はな はな    ひら ひら    ふわ ふわ
extended (MIDI)    69   70      74   76      75   78
compact-wide       62   64      72   73      72   74
A                  --jet-balance --syllable-balance
B                  A + --close-support
duet-ab.wav        A → 500 ms → B     mono 48 kHz s16
extended-ab.wav    A → 500 ms → B
compact-wide-ab.wav
                   A → 500 ms → B
```

measurements.json · 30–80 ms · MIDI 53, 63, 67–78 · Δ harmonics 1.8–4 kHz and local period error at MIDI 72–78

Singer | IPA | RMS range A (dB) | RMS range B (dB) | Δ min (dB) | Δ max (dB) | max cents B
---|---|---:|---:|---:|---:|---:
extended | i | 7.99 | 3.25 | -0.14 | 0.47 | 0.093
extended | ɯ | 6.06 | 3.26 | -0.80 | 0.99 | 0.090
compact-wide | i | 8.65 | 3.46 | 0.07 | 1.12 | 0.068
compact-wide | ɯ | 5.90 | 2.97 | -1.01 | 1.10 | 0.029

<a id="ja"></a>
## 日本語

二声と各声部で全体のRMSをそろえました。高音で「ひ」「ふ」の母音が細くならないか、「い」と「う」が聞き分けられるかを比べます。表は同じ位置で音程を変えた単音の測定です。B では基音に追従する共鳴を加え、母音の特徴を残すため上の二つの共鳴も補います。音量の幅は縮まりました。自然さと聞き取りやすさは未試聴です。

<a id="en"></a>
## English

Compare the RMS-matched duet and solos for weak high notes and vowel identity. The table uses isolated notes at frame 24000. B adds a pitch-following resonance and reinforces the two upper resonances. It fades in and out over 30 ms on vowels with F1 below 400 Hz lasting over 60 ms. Use with --glottal, excluding --high-vowels and --carry-resonance. Local period estimates near the expected pitch cannot rule out octave errors. Listening is pending.

<a id="es"></a>
## Español

Compare el dúo y las voces con el mismo nivel RMS. Escuche si las vocales agudas pierden cuerpo o se confunden. La tabla mide notas aisladas en una misma posición. B añade una resonancia que sigue la frecuencia fundamental y refuerza las dos resonancias superiores. Disminuyó la variación de nivel. Falta evaluar la naturalidad y la inteligibilidad de oído.

<a id="zh"></a>
## 简体中文

二重唱和各声部均按整体均方根电平匹配。试听高音是否变薄、两个元音是否容易区分。表中数据来自同一起点的单音测试。B 增加跟随基频的共鸣，并补偿上方两个共鸣峰。电平变化范围缩小，尚未试听评估自然度和清晰度。
