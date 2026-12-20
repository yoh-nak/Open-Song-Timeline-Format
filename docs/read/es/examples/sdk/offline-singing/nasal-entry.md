# OSTF 6.0.0 · offline-singing/0.2 · --nasal-closure

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-entry.md)

[Español](#es)


[高音の m / High m / m aguda / 高音 m](nasal-support.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_nasal_entry.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Nasal closure](nasal-closure.md) · [Release](nasal-flow.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_nasal_entry.py entry-demo
```

```text
flow.ostf             そ       の       ま       ま       に
IPA                   so      no       ma      ma      ni
BPM                   120  →  150
Vowel frames                  840      840     840
extended-ab.wav       nasalclose → 500 ms → nasalclose2
compact-wide-ab.wav   nasalclose → 500 ms → nasalclose2
after/mix.wav         nasalclose2 + harmony
```

measurements.json · 48 kHz · 959 → 960 frames · A = nasalclose · B = nasalclose2

Singer | IPA | A Δ dB | B Δ dB | A RMS(Δ)/RMS | B RMS(Δ)/RMS
---|---|---:|---:|---:|---:
extended | o→m | 0.645 | 0.021 | 0.48982 | 0.00249
extended | a→m | 2.680 | 0.028 | 0.62430 | 0.00257
extended | a→n | 0.926 | 0.002 | 0.60432 | 0.00159
compact-wide | o→m | 2.070 | 0.022 | 0.51907 | 0.00256
compact-wide | a→m | 0.292 | 0.026 | 0.72370 | 0.00255
compact-wide | a→n | 0.784 | 0.002 | 0.65658 | 0.00151

<a id="ja"></a>
## 日本語

「そのままに」の主旋律を実効値をそろえて比較できます。新版は母音から m/n へ移る時間が5〜10 msのとき、共鳴を動かす方式と二つの響きを混ぜる方式の比率を徐々に変え、鼻音へ向けて減衰を強めます。旧版のキャッシュは再生成してください。

表は別の試験で、母音の終わりを1サンプル遅らせました。新しい境界の前後2.5〜7.5 msの実効値比が何 dB 変わったかと、前後10 msの差分波形の実効値を編集前の実効値で割った値を示します。試聴例の「の→ま」で境界直前と直後の各10 msを比べると、新版でも13.05 dBと10.82 dBの低下が残ります。自然さは未試聴です。

<a id="en"></a>
## English

The leads are RMS matched. For 5–10 ms closures into m/n, B varies the mix of swept and fixed resonances while increasing nasal damping. Rebuild old caches. Separate probes delay vowel end by one frame. Δ dB measures the change in the RMS ratio between windows 2.5–7.5 ms before and after the new boundary. The last columns normalize the difference waveform by the original RMS within ±10 ms. In the demo, the 10 ms before and after o→m still show drops of 13.05 and 10.82 dB. Listening is pending.

<a id="es"></a>
## Español

Las voces tienen el mismo nivel RMS. En cierres hacia m/n de 5 a 10 ms, B mezcla resonancias móviles y fijas mientras aumenta la atenuación nasal. Regenere la caché. En pruebas aparte se retrasa una muestra el final de la vocal. Δ dB mide el cambio de la relación RMS entre 2,5 y 7,5 ms antes y después del nuevo límite. Las últimas columnas dividen el RMS de la diferencia por el original en ±10 ms. En la muestra, al comparar los 10 ms a cada lado de o→m quedan caídas de 13,05 y 10,82 dB. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

主唱已对齐均方根电平。元音向 m/n 过渡的时长为 5 至 10 ms 时，新版逐步改变移动共振峰与固定共振峰的混合比例，并增加鼻音衰减。请重新生成旧缓存。表中另做测试，将元音终点推迟一个采样点。Δ dB 表示新边界前后各 2.5 至 7.5 ms 窗口的均方根比值变化。最后两列为边界前后各 10 ms 内差分波形与原波形的均方根之比。示例中 o→m 前后各 10 ms 的电平仍下降 13.05 和 10.82 dB。尚未试听。
