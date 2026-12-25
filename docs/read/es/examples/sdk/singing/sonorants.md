# /m/ · /n/ · /l/ — 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/sonorants.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/sonorants.md) [![Español](../../../../../images/nav/lang-es.svg)](sonorants.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/sonorants.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/sonorants.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_sonorants.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/singing/check_sonorants.py build/sonorants24
```

```text
D4       ma   na   la   mi   ni   li   mo   no
ms       0    625  1250 1875 2500 3125 3750 4375
/m/      |────────╲            |
/n/      |───────╲             | vowel
/l/      |─────╲               |
         0                     70 ms
```

Windows x64 · CPython 3.12.14 · syllables.ostf → warm.wav, bright.wav · PCM16 mono · RMS 3000

| MIDI | warm | bright |
|---|---:|---:|
| 48 | 0.1990 | 0.2248 |
| 62 | 0.0779 | 0.0973 |
| 76 | 0.4824 | 0.5633 |

## en

The preview now uses distinct resonances, spectral dips and opening times for these three IPA consonants. The table shows minimum Euclidean distance between unit-energy PCM vectors for isolated attacks, samples [200,480), across /a,i,o/. Previously all three attacks matched. After 70 ms the raw audio matched the previous version for all 16 demo notes. No API or score change. Tested at fixed tempo. Waveform differences do not establish intelligibility. Listening and DAW tests pending.

## ja

3つのIPA子音に異なる共鳴、特定の周波数帯の減衰、母音への移行時間を設定しました。表は単音の先頭から200以上480未満のサンプルを取り、エネルギーを1に揃えた波形間のユークリッド距離の最小値です。後続母音は /a,i,o/ です。旧版は3子音とも同一でした。比較用16音の70ミリ秒以降は音量調整前の波形が旧版と一致しました。一定テンポで検証し、APIとスコア形式の変更はありません。聞き取りやすさと実DAWは未検証です。

## es

Las tres consonantes IPA tienen resonancias, atenuaciones espectrales y tiempos de apertura distintos. La tabla muestra la distancia euclídea mínima entre ataques aislados con energía unitaria, muestras [200,480), para /a,i,o/. Antes los tres ataques eran idénticos. Desde 70 ms las 16 notas sin normalizar coinciden con la versión anterior. Prueba a tempo fijo, sin cambios de API ni formato. Faltan pruebas de inteligibilidad y en DAW.

## zh

三个 IPA 辅音采用不同的共鸣、频带衰减及过渡时间。表中为单音起始采样区间 [200,480) 归一化到单位能量后的最小欧氏距离，后接 /a,i,o/。旧版三个辅音波形相同。16个示例音在70毫秒后均与旧版音量调整前的波形一致。本例采用固定速度，API 和格式不变。尚未验证可懂度或实际 DAW。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
