# Legato · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/legato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/legato.md) [![Español](../../../../../images/nav/lang-es.svg)](legato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/legato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/legato.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_legato.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/singing/check_legato.py build/legato24
```

```text
lead  D4 ─ F4 ─ A4 ─ G4    F4 ─ E4   rest   D4 ─ D4
      | alignment 1   |    |     alignment 2      |
      0             2.50s         3.672–3.75s     5s
```

Windows x64 · CPython 3.12.14 · legato.ostf · warm[-before].wav · bright[-before].wav · mono PCM16 · RMS 3000

| F4 → A4 · MIDI | −40 ms | −15 ms | 0 ms | +15 ms | +40 ms |
|---|---:|---:|---:|---:|---:|
| warm |65.00|65.63|67.03|68.34|69.00|
| bright |64.99|65.63|67.05|68.35|69.00|

## en

A single lyric alignment spanning adjacent notes sustains the vowel. Pitch and spectrum glide for up to 30 ms on each side. Rests separate attacks. See also [nasal joins](nasal.md#en). Compare the lead at fixed playback gain. The table estimates pitch from 16 ms of PCM. For both voices, joining equal pitches matched one long note sample for sample. Tested at fixed tempo. Listening and DAW tests pending.

## ja

一つの歌詞割り当てが隣り合う音符にまたがるとき、母音を保って音程と響きを境界の前後最大30ミリ秒で移します。休符では音を区切ります。[撥音の接続](nasal.md#ja)も参照してください。再生音量を固定して主旋律を比較してください。表は16ミリ秒の波形から求めた音程です。同音の連結は両声質とも1音にまとめた波形と完全一致しました。この例は一定テンポで、聴感と実DAWは未検証です。

## es

Una misma alineación sostiene la vocal entre notas contiguas. El tono y el espectro cambian durante un máximo de 30 ms a cada lado. Los silencios separan las notas. Véase también [el enlace nasal](nasal.md#es). Compare la melodía al mismo volumen. La tabla estima el tono en ventanas de 16 ms. Para ambas voces, unir notas iguales produjo las mismas muestras que una nota larga. Prueba a tempo fijo. Faltan pruebas auditivas y en DAW.

## zh

同一歌词对齐跨越连续音符时，元音持续，音高和频谱在边界两侧各最多30毫秒内过渡。休止仍会分开音符。另见[拨音连接](nasal.md#zh)。请以相同音量比较主旋律。表中音高根据16毫秒的波形估算。两种音色的同音连接均与一个长音逐采样一致。本例采用固定速度预览，尚未进行听评或实际 DAW 测试。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
