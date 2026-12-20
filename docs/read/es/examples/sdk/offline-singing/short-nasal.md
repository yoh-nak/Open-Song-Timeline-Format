# OSTF 6.0.0 · offline-singing/0.2 · --nasal-curve

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/short-nasal.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/short-nasal.md) [![Español](../../../../../images/nav/lang-es.svg)](short-nasal.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/short-nasal.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/short-nasal.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_short_nasal.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Longer m/n](nasal-curve.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_nasal.py short-nasal-demo
```

```text
short.ostf            さ       め       た       な       ら
IPA                   sa      me       ta      na      ɾa
BPM                   120  →  60
A                     +nasal-curve/1
B                     +nasal-curve/2
extended-ab.wav       A → 500 ms → B
compact-wide-ab.wav   A → 500 ms → B
after/mix.wav         B + harmony
```

measurements.json · 48 kHz · MIDI · 0% = nasal onset · 100% = vowel onset

Singer | IPA | Frames | A 50% | B 50% | A 90% | B 90% | B 140%
---|---|---:|---:|---:|---:|---:|---:
extended | m | 900 | 70.33 | 67.21 | 70.33 | 68.70 | 69.01
extended | n | 1600 | 64.56 | 66.51 | 63.49 | 64.31 | 63.95
compact-wide | m | 900 | 70.33 | 67.21 | 70.86 | 68.70 | 69.01
compact-wide | n | 1600 | 64.44 | 66.64 | 63.49 | 64.31 | 63.95

<a id="ja"></a>
## 日本語

実効値をそろえた「さめたなら」の「め」と「な」を聴き比べます。旧版では短い鼻音ほどノート冒頭の音程補正が弱まりました。新版は到達音高を保ち、6〜18 msで前の音からの移行幅を広げます。--nasal-blend 併用時は鼻音の末尾60%（最長24 ms）で母音へ移ります。旧版の再開データは使わず再合成してください。表は8 ms窓の推定値で、自然さは未試聴です。

<a id="en"></a>
## English

Compare me and na in the RMS-matched leads. A weakened the note-on cents correction on short nasals. B retains the target and scales the excursion over 6–18 ms. With --nasal-blend the last 60% of the nasal opens into the vowel, capped at 24 ms. Render again without old checkpoints. The table uses 8 ms estimates. Listening is pending.

<a id="es"></a>
## Español

Compare me y na al mismo nivel RMS. A reducía la corrección de tono inicial en nasales breves. B conserva el destino y amplía el recorrido entre 6 y 18 ms. Con --nasal-blend la apertura ocupa el 60% final de la nasal, hasta 24 ms. Vuelva a sintetizar sin reutilizar estados anteriores. Las estimaciones usan ventanas de 8 ms. Falta evaluar la naturalidad de oído.

<a id="zh"></a>
## 简体中文

两段主唱已对齐均方根电平，可比较 me 和 na。旧版会减弱短鼻音的起始音高修正。新版保留目标音高，在 6 至 18 ms 范围内逐渐加大滑音幅度。启用 --nasal-blend 时，鼻音的最后 60% 用于向元音过渡，最长 24 ms。请重新合成，勿复用旧版检查点。表中音高采用 8 ms 窗口估算，自然度尚未试听。
