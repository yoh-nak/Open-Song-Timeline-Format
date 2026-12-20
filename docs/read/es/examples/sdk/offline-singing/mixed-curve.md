# OSTF 6.0.0 · offline-singing/0.2 · sí → 雨

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mixed-curve.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mixed-curve.md) [![Español](../../../../../images/nav/lang-es.svg)](mixed-curve.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mixed-curve.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mixed-curve.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_mixed_curve.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Pitch curves](curve-join.md) · [IPA map](../../../../../../examples/sdk/offline-singing/compact.json) · [i → y](native-curve.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_mixed_curve.py mixed-demo
```

```text
mixed-bends.ostf      す   ah   sí   雨   est
extended              sɯ   ɑ    si   y    ɛ
compact               su   a    si   i    e
                                77 ↗ 79 ↗ 80
frame @ 48 kHz                    156000
A   compact · --close-support --close-join --reattack=a.lead.3
B   A + --curve-join
compact-ab.wav        A        → 500 ms → B
switch-ab.wav         extended → 500 ms → B
```

measurements.json · MIDI 79 · 20 ms Hann · dBFS before RMS matching

ms | −48 | −24 | 0 | +32 | +48 | Dip (dB)
---|---:|---:|---:|---:|---:|---:
A | -13.58 | -14.88 | -43.61 | -13.26 | -13.48 | 30.08
B | -13.58 | -13.81 | -22.02 | -14.00 | -13.95 | 8.25

<a id="ja"></a>
## 日本語

「sí」と「雨」の境目で、二つの音節が聞き分けられるかを比較します。compact は中国語の /y/ を /i/ に近似します。B は明示された歌い直しの強弱を残し、両側の指定音高が一致するときに共鳴を引き継ぎます。表の落ち込みは前後48 msの2地点の平均と境界の差です。主旋律の実効値をそろえました。元の歌声に戻したミックスは完全に一致しました。5言語の発音の正しさと自然さは未試聴です。

<a id="en"></a>
## English

Listen for two syllables without a dropout. The host selects a reattack after explicit IPA approximation. B retains only resonance across different lyric units when the same rendered close vowel spans two contiguous gates of at least 100 ms each, the second is marked and both authored curves meet. The articulation dip remains. Unmarked units and a one-cent mismatch stayed separate. The curvejoin5 engine ID invalidates old renders. Dip is the mean of the two outer dB levels minus the center level. Switching back reproduced the original mix exactly. Language accuracy and naturalness await listening.

<a id="es"></a>
## Español

Escuche si se distinguen las dos sílabas. compact aproxima /y/ por /i/. B conserva el nuevo ataque y mantiene la resonancia si las curvas coinciden. La caída se mide desde el promedio en −48 y +48 ms hasta el centro. Las voces principales tienen el mismo nivel RMS. Al recuperar la voz inicial se obtuvo la misma mezcla. Falta evaluar la pronunciación y la naturalidad de oído.

<a id="zh"></a>
## 简体中文

比较「sí」和「雨」两个音节是否清楚。compact 将 /y/ 近似为 /i/。B 保留指定的重新起音，在两侧曲线音高相等时延续共鸣。表中下降量取边界前后各 48 ms 的平均电平减去中心电平。主唱已按均方根电平匹配。切回原声后混音完全一致。尚未试听评估五种语言的发音和自然度。
