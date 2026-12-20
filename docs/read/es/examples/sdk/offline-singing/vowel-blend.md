# Offline singing 0.2 · --glottal --vowel-blend

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-blend.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-blend.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-blend.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-blend.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-blend.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_vowel_blend.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Index](README.md)

<a id="ja"></a>
## 日本語

「sí 雨 est」の i → y → ɛ を聴き比べます。下行は down-sweep.wav と down.wav、上行は up-sweep.wav と up.wav です。各組は同じスコアで主旋律の実効値をそろえました。二声は down/mix.wav と up/mix.wav です。両方で音程を滑らかに移し、新版では母音の響きを30 ms重ねて、強め合いや打ち消し合いを補正します。

下図は境界の35 ms前から5 ms後まで、10 ms窓の実効値を5 msごとに測った結果です。各変化量の絶対値の合計から、両端の差の絶対値を引きました。ゼロは一方向に変化したことを示します。聴感上の自然さは未評価です。

<a id="en"></a>
## English

Compare i → y → ɛ in sí 雨 est. Use down-sweep.wav and down.wav for the descent, up-sweep.wav and up.wav for the ascent. Each pair uses the same score and matched lead RMS. Duets are in down/mix.wav and up/mix.wav. Both versions slide pitch. The new version blends two vowel resonances over 30 ms and compensates for correlated energy.

From −35 to +5 ms around each boundary the test samples 10 ms RMS windows every 5 ms. It sums absolute dB changes and subtracts the absolute difference between endpoints. Zero indicates a monotonic level. Listening quality remains unassessed.

<a id="es"></a>
## Español

Compare i → y → ɛ en sí 雨 est. Para el descenso use down-sweep.wav y down.wav, y para el ascenso up-sweep.wav y up.wav. Cada par comparte archivo de origen y nivel RMS. Las mezclas están en down/mix.wav y up/mix.wav. Ambas versiones deslizan el tono. La nueva mezcla dos resonancias durante 30 ms y compensa su correlación.

Entre −35 y +5 ms se mide el nivel RMS en ventanas de 10 ms cada 5 ms. A la suma de cambios absolutos en dB se le resta la diferencia absoluta entre extremos. Cero indica una evolución monótona. No se ha evaluado la naturalidad percibida.

<a id="zh"></a>
## 简体中文

请比较「sí 雨 est」的 i → y → ɛ。下行为 down-sweep.wav 和 down.wav，上行为 up-sweep.wav 和 up.wav。每组来自同一文件，主旋律均方根电平一致。双声部混音为 down/mix.wav 和 up/mix.wav。两版都使用滑音，新版在 30 毫秒内混合两种元音共鸣，并补偿相关性造成的电平变化。

在边界前 35 毫秒至后 5 毫秒之间，每 5 毫秒测量一次 10 毫秒窗口的均方根电平。将每次分贝变化的绝对值相加，减去首尾差的绝对值。零表示电平单调变化。尚未评估听感自然度。

### 48 kHz · Σ|ΔdB| − |dB₉ − dB₁| · sweep → blend

```text
           i → y          y → ɛ
down    5.33 → 0.29    9.08 → 1.11
up      3.74 → 0.00    8.50 → 1.13
```

### PowerShell · down.ostf / up.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_vowel_blend.py $r
```
