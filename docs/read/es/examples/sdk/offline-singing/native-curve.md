# OSTF 6.0.0 · offline-singing/0.2 · /i/ → /y/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/native-curve.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/native-curve.md) [![Español](../../../../../images/nav/lang-es.svg)](native-curve.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/native-curve.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/native-curve.md)

[Español](#es)


[短い母音の連結 / Brief vowel joins / Enlaces breves / 短元音衔接](brief-vowel-join.md)

[同じ高さで母音を変える / Equal-pitch vowels / Vocales a la misma altura / 同音高换元音](plain-vowel.md)

[母音を変えて音高を保つ / Holding pitch across vowels / Mantener el tono entre vocales / 换元音时保持音高](vowel-hold.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_native_curve.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Pitch curves](curve-join.md) · [Mapped IPA](mixed-curve.md) · [H2–H5](harmonic-blend.md) · [i ↔ u](rounded-bend.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_native_curve.py native-demo
```

```text
mixed-bends.ostf    す   ah   sí   雨   est
IPA                 sɯ   ɑ    si   y    ɛ
MIDI                          77 ↗ 79 ↗ 80
frame @ 48 kHz                  156000
A   --close-support --close-join
B   A + --curve-join
extended-ab.wav       A → 500 ms → B
compact-wide-ab.wav   A → 500 ms → B
```

measurements.json · 20 ms Hann · −100, −48, −15, 0, +15, +48, +100 ms · dB

Singer | F0 range A | F0 range B | H2−H4 B (−100 ms) | H2−H4 B (+100 ms) | Max pitch error B (cents)
---|---:|---:|---:|---:|---:
extended | 15.29 | 1.56 | -8.45 | 20.52 | 1.00
compact-wide | 18.24 | 1.03 | -0.90 | 12.82 | 1.00

<a id="ja"></a>
## 日本語

主旋律の実効値をそろえました。「sí」から「雨」に移るときに声が細くならないか、母音の違いが聞こえるかを比べます。両方の歌声で /i/ と /y/ をそのまま使います。B は指定音高が一致する境界で基音を支える共鳴を保ち、母音を形作る高い共鳴を移します。表は基音の音量幅と、第2倍音と第4倍音の音量差です。発音の正しさと自然さは未試聴です。

<a id="en"></a>
## English

Compare the RMS-matched leads for a break or loss of vowel contrast. The table uses unmatched audio and a local pitch search in 2-cent steps. H2−H4 is the second harmonic level minus the fourth. It measures a spectral difference. Perceptual identity and naturalness await listening.

With --curve-join, contiguous distinct IPA vowels at a note boundary can share the low resonator if both last at least 100 ms, F1 is below 400 Hz and either --vowel-blend is active or 0.8 × F2 reaches 820 Hz for each. The pitches must meet exactly. An uncurved note contributes zero cents. With two uncurved notes, --close-join alone handles equal MIDI pitches. Namespace overrides and marked reattacks exclude this transition. The low resonance gain follows the new F1 over the final 30 ms. Upper resonances still move independently. Regenerate caches for curvejoin5. Checkpoint layout is unchanged.

<a id="es"></a>
## Español

Compare las voces principales con el mismo nivel RMS. Ambas mantienen /i/ e /y/. Si coinciden las alturas absolutas, B mantiene la resonancia baja mientras cambian las superiores. La tabla muestra el recorrido del nivel de la fundamental y la diferencia entre el segundo y el cuarto armónico. Falta evaluar de oído la pronunciación y la naturalidad.

<a id="zh"></a>
## 简体中文

比较均方根电平匹配的主唱。两种歌声都保留 /i/ 和 /y/。当两侧指定音高一致时，B 延续低频共鸣，同时让高频共鸣随元音变化。表中列出基频电平变化范围和第二、第四谐波的电平差。尚未试听评估发音和自然度。
