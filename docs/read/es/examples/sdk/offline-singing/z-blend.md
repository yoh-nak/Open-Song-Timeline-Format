# Offline singing 0.2 · --glottal --fricative-z --z-blend

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/z-blend.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/z-blend.md) [![Español](../../../../../images/nav/lang-es.svg)](z-blend.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/z-blend.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/z-blend.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_z_blend.py) · [Pitch](z-slide.md) · [Index](README.md) · [「ぜ」の強弱 / Release level / Nivel final / 尾部音量](wind-song.md)

<a id="ja"></a>
## 日本語

「かぜのこえ」の「あ」から「ぜ」へ移る部分を聞き比べられます。上行は up-control.wav と up.wav、下行は down-control.wav と down.wav です。各組で同じスコアと音程補間を使い、主旋律の実効値をそろえました。二声版は up/mix.wav と down/mix.wav です。

有声成分を母音の末尾から弱め、次の母音へ向けて最大32ミリ秒かけて戻します。摩擦音の発生時刻は変えません。図は各境界の前後30ミリ秒で、隣り合う5ミリ秒区間の実効値の差が最大だった箇所を示します。測定には音量調整前の主旋律を使いました。自然さは未試聴です。

<a id="en"></a>
## English

Listen for /a z e/ in かぜのこえ. Compare up-control.wav with up.wav and down-control.wav with down.wav. Each pair uses one score and pitch glide with RMS-matched leads. Hear both parts in up/mix.wav and down/mix.wav.

The voiced level eases down from the preceding vowel and returns over up to 32 ms without shifting friction. The chart shows the largest RMS difference between adjacent 5 ms windows within ±30 ms of each boundary on the original leads before level matching. Perceived naturalness remains untested.

<a id="es"></a>
## Español

Escuche /a z e/ en かぜのこえ. Compare up-control.wav con up.wav y down-control.wav con down.wav. Cada par usa la misma partitura y transición de tono, con las voces principales al mismo nivel RMS. Ambas voces se oyen en up/mix.wav y down/mix.wav.

El nivel de la parte sonora baja desde la vocal anterior y se recupera en 32 ms como máximo sin desplazar la fricción. El gráfico muestra la máxima diferencia RMS entre ventanas consecutivas de 5 ms dentro de ±30 ms de cada límite, antes del ajuste de nivel. Falta evaluar la naturalidad de oído.

<a id="zh"></a>
## 简体中文

请听「かぜのこえ」中的 /a z e/。上行对比 up-control.wav 和 up.wav，下行对比 down-control.wav 和 down.wav。每组主唱使用相同的乐谱和滑音，RMS 已对齐。双声部音频为 up/mix.wav 和 down/mix.wav。

浊声成分从前一个元音末尾开始减弱，在最多 32 毫秒内恢复，摩擦声的时刻保持不变。图中显示调整音量前，在每个边界前后 30 毫秒内，相邻 5 毫秒窗口的最大 RMS 电平差。尚未进行自然度听评。

### 48 kHz · z 125 ms · max |Δ RMS| (dB) · control → blend

```text
                  a → z             z → e
5 ms stride ↑   5.41 → 2.55       2.40 → 1.99
            ↓   5.41 → 2.57       5.10 → 1.75
1 ms stride ↑   6.20 → 3.35       3.65 → 2.54
            ↓   6.21 → 3.35       6.18 → 2.05
```

### PowerShell · up.ostf / down.ostf → WAV + measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_z_blend.py $r
```
