# /s/ · /h/ — 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/air.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/air.md) [![Español](../../../../../images/nav/lang-es.svg)](air.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/air.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/air.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_air.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/singing/check_air.py build/air
python examples/sdk/singing/check.py
```

```text
D4   sa   ha   se   he   so   ho   si   hi
     0    625  1250 1875 2500 3125 3750 4375 ms
     |--70 ms--|------555 ms------|
       /s,h/        vowel
```

Windows x64 · CPython 3.12.14 · air.ostf → warm.wav, bright.wav · mono PCM16 · 120000 frames · RMS 3000

| Σ(x[n]−x[n−1])² / Σx[n]² · [240,1000) | sa | ha | se | he | so | ho | si | hi |
|---|---|---|---|---|---|---|---|---|
| warm |3.361|0.319|3.389|0.465|3.350|0.268|3.338|0.540|
| bright |3.361|0.404|3.389|0.526|3.350|0.295|3.338|0.616|

## en

The preview filters the same noise source differently for high-frequency /s/ and breath through the next vowel for /h/. The table measures rapid sample changes before the vowel blend. Compare each pair at the same playback gain. The raw vowel after 70 ms matched the prior renderer in all 16 notes. Listening and DAW tests are pending. No API change.

## ja

プレビューでは共通の雑音から /s/ の高域の摩擦と、後続母音の響きを含む /h/ の息を作ります。表は母音が混ざる前の波形の変化量です。再生音量を固定して各組を聴き比べてください。音量調整前の70ミリ秒以降は16音とも旧版と一致しました。聴感と実DAWは未検証です。API変更はありません。

## es

La vista previa filtra el ruido para generar la fricción aguda de /s/ y la aspiración de /h/ según la vocal siguiente. La tabla mide cambios rápidos antes de la mezcla. Compare los pares al mismo volumen. Desde los 70 ms las 16 vocales sin normalizar coinciden con la versión anterior. Faltan pruebas auditivas y en DAW. Sin cambios de API.

## zh

预览用同一噪声源生成 /s/ 的高频摩擦音和带后续元音共鸣的 /h/ 气声。表中测量了混入元音前的采样变化。请以相同音量比较各组。归一化前，16个音从70毫秒起均与旧版一致。尚未进行听评或实际 DAW 测试。API 未变。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
