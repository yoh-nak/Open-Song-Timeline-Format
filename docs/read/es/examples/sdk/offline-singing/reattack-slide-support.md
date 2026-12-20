# OSTF 6.0.0 · offline-singing/0.2 · --reattack-support --reentry-slide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/reattack-slide-support.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/reattack-slide-support.md) [![Español](../../../../../images/nav/lang-es.svg)](reattack-slide-support.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/reattack-slide-support.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/reattack-slide-support.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[広い音程の移動 / Wide slides / Saltos amplios / 大音程滑音](wide-reentry.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_reattack_slide_support.py) · [Mapped vowels](reattack-support.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_reattack_slide_support.py slide-demo
~~~

~~~text
down.ostf / up.ostf · す / ah / sí / 雨 / est · compact · 48 kHz PCM16
down.wav / up.wav · RMS matched · sí → 雨 · frame 156000
0 s                     1.25 s         1.75 s                     3 s
| reset resonance       | silence      | continued resonance      |
  0.50 s                                 2.25 s

fundamental dip vs ±48 ms         reset     continued
down · MIDI 79 → 78             30.69 dB      9.03 dB
up   · MIDI 79 → 80             29.99 dB      8.60 dB

ms       −36     −18      −9       0      +9     +18     +36
down Hz  786.45  783.35  775.90  762.67  749.49  741.80  740.09
up Hz    786.45  786.37  792.82  804.95  817.98  827.59  830.58
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。各WAVの0.50秒と2.25秒で「sí」から「雨」への移り方を聴き比べてください。どちらも /y/ を /i/ に近似し、48 msかけて音程を変えます。後半では二音目の発音を区切る音量変化を残し、共鳴をつなぎます。--reattack-support と --reentry-slide の併用時に、実際にスライドが成立した場合に適用します。明示的なピッチカーブはこの処理の対象外です。

上下半音の再開波形と、下降から上昇への差分合成を全合成と照合しました。5言語のIPA付きスコアの一部分です。聴感、発音精度、他の音程幅、外部エンジン、変換、リアルタイムは未評価です。

<a id="en"></a>
## English

Use a new directory. Compare “sí” to “雨” at 0.50 and 2.25 s in each WAV. Both halves map /y/ to /i/ and slide for 48 ms. The second retains resonance beneath the separate attack. Combining --reattack-support and --reentry-slide enables this only for an active slide. Explicit pitch curves are excluded.

Resumes in both directions and an incremental edit from falling to rising matched full renders. This excerpt uses a five-language IPA score. Listening, pronunciation accuracy, other intervals, external engines, conversion and real-time use remain untested.

<a id="es"></a>
## Español

Usa una carpeta nueva. Compara «sí» y «雨» a los 0,50 y 2,25 s de cada WAV. Ambas mitades aproximan /y/ con /i/ y deslizan el tono durante 48 ms. La segunda mantiene la resonancia al separar los ataques. La combinación de --reattack-support y --reentry-slide solo se aplica si hay deslizamiento activo. Se excluyen curvas de tono explícitas.

Ambas reanudaciones y la edición incremental de descenso a ascenso coincidieron con la síntesis completa. El fragmento procede de un ejemplo con IPA en cinco idiomas. Quedan sin evaluar la escucha, la pronunciación, otros intervalos, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。对比各 WAV 中 0.50 秒和 2.25 秒处从「sí」到「雨」的过渡。两段均用 /i/ 近似 /y/，滑音持续 48 毫秒。后半段区分音节起音，同时保留共鸣。组合使用 --reattack-support 和 --reentry-slide 时，仅在滑音实际生效时启用此处理，显式音高曲线除外。

上下半音的恢复合成及从下行改为上行的增量合成均与完整合成一致。片段来自五种语言的 IPA 示例。尚未评估听感、发音准确度、其他音程、外部引擎、格式转换和实时运行。
