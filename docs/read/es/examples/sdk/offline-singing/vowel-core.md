# Offline singing 0.2 · --brief-overlap --vowel-core

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-core.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-core.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-core.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-core.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-core.md)

[Español](#es)


[円唇母音と短い高音 / Rounded vowels and short high notes / Vocales redondeadas y agudos breves / 圆唇元音与短高音](rounded-line.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_vowel_core.py) · [Source](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Overlap](brief-overlap.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「雨」の y を25 msに縮めた short.ostf で、前の i から次の ɛ へつながる部分を聴き比べます。各組の主旋律は全体の実効値をそろえました。--vowel-core は --brief-overlap が必要です。この例では y の後半11.25 msに次の母音を重ねます。指定ピッチカーブや休符がある場合は従来の処理を保ちます。

母音中央の最大20 msにハン窓を掛け、第1～8倍音の振幅をベクトルにして長さを1にそろえました。表は同じ音高で y を保った合成音とのユークリッド距離です。小さいほど倍音の構成が近くなります。上段は試聴曲、下段は五音高での単独発声の平均です。人による聞き取りや自然さは未評価です。

<a id="en"></a>
## English

Compare the RMS-matched leads in short.ostf, where y lasts 25 ms between i and ɛ. The optional --vowel-core requires --brief-overlap. In this score the next vowel overlaps the final 11.25 ms of y. Gaps and authored pitch curves retain the earlier behavior.

Apply a Hann window of up to 20 ms at the vowel center. Normalize the first eight harmonic amplitudes to a unit vector. The table shows Euclidean distance to a synthetic y held at the same pitch. Smaller means closer harmonic shape. The top row uses the listening score. The others average isolated starts at five pitches. Human intelligibility and naturalness remain unrated.

<a id="es"></a>
## Español

Compare las melodías con el mismo nivel eficaz global de short.ostf. La y dura 25 ms entre i y ɛ. --vowel-core requiere --brief-overlap. En este ejemplo la vocal siguiente se superpone durante los últimos 11,25 ms de y. Las pausas y las curvas de tono explícitas conservan el tratamiento anterior.

Se aplica una ventana de Hann de hasta 20 ms en el centro de la vocal y se normaliza a longitud uno el vector de las primeras ocho amplitudes armónicas. La tabla muestra la distancia euclídea a una y sintética sostenida a la misma altura. Una distancia menor indica mayor semejanza espectral. La primera fila corresponde a la escucha y las demás promedian cinco alturas con inicio aislado. Falta evaluar inteligibilidad y naturalidad.

<a id="zh"></a>
## 简体中文

请比较 short.ostf 中整体有效值相同的主旋律。i 和 ɛ 之间的 y 持续 25 ms。--vowel-core 需要 --brief-overlap。本例仅在 y 最后的 11.25 ms 叠加下一个元音。遇到间隔或指定音高曲线时沿用原有处理。

在元音中心取最长 20 ms 的汉宁窗，将前八个谐波的振幅向量归一化为单位长度。表中数值是与同音高持续合成的 y 之间的欧氏距离，越小表示谐波构成越接近。首行为试听文件，其余为五个音高下单独起音的平均值。尚未进行听辨和自然度评价。

```text
48 kHz · y [202800,204000) → ɛ [204000,252000)
                         extended          compact-wide
i → y → ɛ    25 ms       0.598 → 0.043     0.571 → 0.055
    y → ɛ    25 ms       0.395 → 0.033     0.485 → 0.030
    y → ɛ    35 ms       0.257 → 0.023     0.308 → 0.019
    y → ɛ    40 ms       0.069 → 0.015     0.080 → 0.012
    y → ɛ    50 ms       0.003 → 0.003     0.003 → 0.003
y MIDI 59 / 64 / 67 / 71 / 74 · ɛ MIDI 57 / 62 / 65 / 69 / 72

extended-before.wav     → extended.wav        extended/mix.wav
compact-wide-before.wav → compact-wide.wav    compact-wide/mix.wav
```

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_vowel_core.py core-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_vowel_core.py core-output
```
