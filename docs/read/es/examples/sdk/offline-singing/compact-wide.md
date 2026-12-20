# Offline singing 0.2 · --singer compact-wide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/compact-wide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/compact-wide.md) [![Español](../../../../../images/nav/lang-es.svg)](compact-wide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/compact-wide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/compact-wide.md)

[Español](#es)


[円唇母音と短い高音 / Rounded vowels and short high notes / Vocales redondeadas y agudos breves / 圆唇元音与短高音](rounded-line.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_compact_wide.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [ɯ](unrounded-ku.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

混在スコア「す / ah / sí / 雨 / est」で、主旋律全体の実効値をそろえた3本を比較します。mapped.wav は従来の compact-unrounded で ɑ・y・ɛ を a・i・e に近似します。direct.wav は compact-wide で3音とも直接合成し、smooth.wav はさらに --vowel-blend で隣り合う母音の響きを重ねます。下声だけを同じ設定に替えた二声は both/mix.wav です。

表は母音の境界で音量が行き戻りする量です。境界の35 ms前から5 ms後まで5 ms間隔で、各点を中心に10 ms窓の実効値を測りました。dBの変化の絶対値を合計し、両端の差の絶対値を引きます。小さいほど一方向に近い変化です。音程は後続母音の開始150～200 ms後に測定しました。この例の指定IPAを検証しました。各言語の発音全般と聴感上の自然さは未評価です。

<a id="en"></a>
## English

Compare three RMS-matched leads from the same score. In mapped.wav, compact-unrounded approximates ɑ, y and ɛ with a, i and e. In direct.wav, compact-wide renders all three directly. In smooth.wav, --vowel-blend also overlaps adjacent vowel resonances. In both/mix.wav only the lower singer has changed from the smooth mix to match the lead.

Measure 10 ms RMS windows centered every 5 ms from 35 ms before to 5 ms after the boundary. Sum the absolute dB changes and subtract the absolute endpoint difference. Lower values indicate less level reversal. Pitch was measured 150–200 ms into the incoming vowel. Verification covers the supplied IPA in this fixture. General language coverage and perceived naturalness remain untested.

<a id="es"></a>
## Español

Compare tres melodías con el mismo nivel eficaz global. En mapped.wav, compact-unrounded aproxima ɑ, y y ɛ con a, i y e. En direct.wav, compact-wide sintetiza directamente las tres vocales. En smooth.wav, --vowel-blend superpone además las resonancias de vocales contiguas. En both/mix.wav solo cambia la voz inferior para usar la misma configuración que la principal.

Se toman ventanas de 10 ms centradas cada 5 ms desde 35 ms antes hasta 5 ms después del límite. De la suma de cambios absolutos del nivel eficaz en dB se resta la diferencia absoluta entre extremos. Un valor menor indica menos oscilación. El tono se mide entre 150 y 200 ms tras el inicio de la vocal. La prueba cubre los sonidos IPA indicados en este ejemplo. Falta evaluar la cobertura general y la naturalidad.

<a id="zh"></a>
## 简体中文

比较同一文件生成的三段主旋律，整体有效值已匹配。mapped.wav 使用 compact-unrounded，将 ɑ、y、ɛ 近似为 a、i、e。direct.wav 使用 compact-wide 直接合成这三个元音。smooth.wav 还启用 --vowel-blend，让相邻元音的共鸣重叠。both/mix.wav 仅将低声部切换到与主旋律相同的配置。

从边界前 35 ms 到边界后 5 ms，每隔 5 ms 取一个以该时刻为中心的 10 ms 窗口。将有效值电平的变化绝对值相加，减去首尾电平差的绝对值。数值越小，往返波动越少。音高取自后续元音开始后 150–200 ms。本例只验证指定的 IPA，尚未评估各语言的整体发音和自然度。

```text
mixed.ostf · 48 kHz
IPA      frame     direct.wav    smooth.wav    smooth F0
ɯ → ɑ    60000       6.15 dB       0.20 dB     493.89 Hz
i → y   156000       3.00 dB       0.42 dB     493.88 Hz
y → ɛ   204000       9.71 dB       1.96 dB     439.98 Hz
smooth/mix.wav = no-map/mix.wav
```

`preflight.json` · `map.json` · `decisions.json` · `measurements.json`

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_compact_wide.py mixed-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_compact_wide.py mixed-output
```
