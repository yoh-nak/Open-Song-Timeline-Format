# OSTF 6.0.0 · offline-singing/0.2 · H2–H5

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/harmonic-blend.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/harmonic-blend.md) [![Español](../../../../../images/nav/lang-es.svg)](harmonic-blend.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/harmonic-blend.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/harmonic-blend.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_harmonic_blend.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Pitch curves](native-curve.md) · [i ↔ u](rounded-bend.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_harmonic_blend.py blend-demo
```

```text
mixed-bends.ostf      す   ah   sí   雨   est
IPA                   sɯ   ɑ    si   y    ɛ
frame @ 48 kHz                  156000
A    --close-support --close-join --curve-join
B    A + --vowel-blend
extended-ab.wav        A → 500 ms → B
compact-wide-ab.wav    A → 500 ms → B
```

measurements.json · 20 ms Hann · H2–H5 power sum · −45…+15 ms / 3 ms · range in dB

Singer | H2–H5 A | H2–H5 B | F0 B (7 windows)
---|---:|---:|---:
extended | 6.95 | 0.82 | 1.21
extended-reverse | 6.91 | 1.34 | 0.65
compact-wide | 6.80 | 1.69 | 0.91
compact-wide-reverse | 7.10 | 1.93 | 1.85

<a id="ja"></a>
## 日本語

「sí」から「雨」に移る途中で声が細くならないか、実効値をそろえた主旋律を比べます。表は母音の補間を使わない A と使う B の比較です。逆方向は合成器だけで音素を入れ替えました。今回の修正では補強用の高い共鳴も母音と一緒に切り替えます。補間を有効にした旧版と新版の比較は下表に分けました。自然さや発音の正しさは未試聴です。

<a id="en"></a>
## English

Compare RMS-matched leads for a thinning sound between /i/ and /y/. A sweeps resonances. B blends two vocal tracts and applies the same weights and energy correction to the extra upper resonances. Reverse rows swap the phones only in the renderer. The F0 column uses the seven [pitch windows](native-curve.md). The curveblend5 engine ID invalidates old renders. No new checkpoint fields. Listening is pending.

<a id="es"></a>
## Español

Compare las voces al mismo nivel RMS. La primera tabla compara el barrido de resonancias con la mezcla de vocales. La corrección aplica la misma transición al refuerzo de los armónicos superiores. Las filas inversas intercambian los fonemas solo en el sintetizador. La segunda tabla compara versiones con la mezcla activada. Falta evaluar la pronunciación y la naturalidad de oído.

<a id="zh"></a>
## 简体中文

试听均方根电平匹配的主唱。第一表比较共鸣峰滑动与元音混合。修正后，高频共鸣的补强也跟随元音混合。反向测试只在合成器中互换音素。第二表比较启用同一混合设置时的新旧版本。尚未试听评估发音和自然度。

### 同一設定 / Same settings / Mismos ajustes / 相同设置

B · /i/ → /y/ · 640e8028e → curveblend · peak absolute third difference of s16 PCM at samples 155999–156002

Singer | H2–H5 range (dB) | Peak | Prior 10 ms peak (new)
---|---:|---:|---:
extended | 0.894 → 0.820 | 341 → 64 | 389
compact-wide | 1.764 → 1.687 | 1946 → 250 | 328

旧版は同じ合成要求を旧版の render に渡して比較しました。波形の急変を検出する指標で、聴感評価は別途必要です。

The same request was replayed through the earlier render function. The third difference detects abrupt waveform changes. It does not establish audibility.
