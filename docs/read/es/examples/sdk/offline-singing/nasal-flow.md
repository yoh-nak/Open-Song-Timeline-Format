# OSTF 6.0.0 · offline-singing/0.2 · --nasal-blend

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-flow.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-flow.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-flow.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-flow.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-flow.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_nasal_flow.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Nasal release](nasal-blend.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_nasal_flow.py flow-demo
```

```text
flow.ostf             そ       の       ま       ま       に
IPA                   so      no       ma      ma      ni
BPM                   120  →  60
m/n frames                    750      700     700     700
extended-ab.wav       nasalblend → 500 ms → nasalblend2
compact-wide-ab.wav   nasalblend → 500 ms → nasalblend2
after/mix.wav         nasalblend2 + harmony
```

measurements.json · 48 kHz · 799 → 800 frames · A = nasalblend · B = nasalblend2

Singer | IPA | A Δ dB | B Δ dB | A RMS(Δ)/RMS | B RMS(Δ)/RMS
---|---|---:|---:|---:|---:
extended | no | 0.236 | 0.014 | 0.43194 | 0.00260
extended | ma₁ | 3.254 | 0.007 | 0.44357 | 0.00304
extended | ma₂ | 0.777 | 0.018 | 0.56974 | 0.00365
extended | ni | 1.267 | 0.003 | 0.09948 | 0.00071
compact-wide | no | 3.363 | 0.013 | 0.44014 | 0.00282
compact-wide | ma₁ | 0.031 | 0.026 | 0.52983 | 0.00290
compact-wide | ma₂ | 1.910 | 0.017 | 0.50909 | 0.00426
compact-wide | ni | 1.316 | 0.004 | 0.12384 | 0.00074

<a id="ja"></a>
## 日本語

「そのままに」の主旋律を実効値をそろえて比較できます。新版は m/n から母音に移る時間が5〜10 msのとき、共鳴を連続的に動かす方式から二つの響きを混ぜる方式へ徐々に移ります。旧版のキャッシュは再生成してください。

表は試聴用スコアとは別に、各鼻音の開始だけを1サンプル早めた試験です。母音開始の前後2.5〜7.5 msの実効値比が編集で何 dB 変わったかと、前後10 msの差分波形の実効値を編集前の実効値で割った値を示します。聞き取りやすさは未試聴です。

<a id="en"></a>
## English

The leads are RMS matched. Over 5–10 ms of release, B gradually moves from swept resonances to mixing two fixed tracts for m/n. Rebuild old caches. Separate probes advance each nasal onset by one frame. Δ dB measures the change in the RMS ratio between windows 2.5–7.5 ms before and after vowel onset. The last columns normalize the difference waveform by the original RMS within ±10 ms. Listening is pending.

<a id="es"></a>
## Español

Las voces tienen el mismo nivel RMS. En aperturas de 5 a 10 ms, B pasa gradualmente del barrido de resonancias a la mezcla de dos filtros fijos para m/n. Regenere la caché. En pruebas aparte se adelanta una muestra cada nasal. Δ dB mide el cambio de la relación RMS entre 2,5 y 7,5 ms antes y después del inicio de la vocal. Las últimas columnas dividen el RMS de la diferencia por el original en ±10 ms. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

主唱已对齐均方根电平。m/n 向元音过渡的时长从 5 增至 10 ms 时，新版逐步从移动共振峰切换到混合两组固定共振。请重新生成旧缓存。表中另做测试，将每个鼻音起点分别提前一个采样点。Δ dB 表示元音起点前后各 2.5 至 7.5 ms 窗口的均方根比值变化。最后两列为起点前后各 10 ms 内差分波形与原波形的均方根之比。尚未试听。
