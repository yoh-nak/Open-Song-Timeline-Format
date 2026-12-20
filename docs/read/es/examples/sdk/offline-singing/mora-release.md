# Offline singing 0.2 · --glottal --mora-nasal --mora-release

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mora-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mora-release.md) [![Español](../../../../../images/nav/lang-es.svg)](mora-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mora-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mora-release.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_mora_release.py) · [ɴ](mora-nasal.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「えいえんを」の「ん」から「を」へ移る部分を聴き比べます。主旋律は同じスコアで、歌手ごとに全体の実効値をそろえました。--mora-release は次の母音の第1共鳴周波数が ɴ の1.5倍を超えるとき、最長24 msにわたり二つの響きを重ね、共通の声帯音による音量の変化を補正します。--mora-nasal が必要です。短い音や休符を挟む場合は従来の処理を保ちます。

下表の先頭はフレーズ、残りは短い合成試験です。境界の40 ms前から15 ms後まで5 ms刻みで10 ms窓の実効値を求め、dBの変化量の絶対値の合計から両端の差の絶対値を引きました。小さいほど音量の行き戻りが少なくなります。自然さや聞き取りやすさは未評価です。

<a id="en"></a>
## English

Listen to ん opening into を in えいえんを. Lead RMS is matched within each singer pair from one score. With --mora-nasal, --mora-release blends two resonances for up to 24 ms when the vowel’s first resonance exceeds 1.5 times that of ɴ. It compensates for energy shared through the glottal source. Brief gates and gaps retain the prior path.

The first row measures the phrase. Other rows use short probes. Take 10 ms RMS windows starting every 5 ms from 40 ms before to 15 ms after the boundary. Sum absolute dB changes and subtract the absolute endpoint difference. Lower values indicate less level reversal. Naturalness and intelligibility remain unrated.

<a id="es"></a>
## Español

Escuche el paso de ん a を en えいえんを. Cada par de voces principales comparte la misma partitura y el mismo nivel eficaz global. Con --mora-nasal, --mora-release mezcla dos resonancias hasta 24 ms si la primera resonancia de la vocal supera 1,5 veces la de ɴ. Compensa la energía compartida de la fuente glótica. Los sonidos breves y las pausas conservan el tratamiento anterior.

La primera fila mide la frase y las demás corresponden a pruebas cortas. Se toman ventanas de 10 ms cada 5 ms desde 40 ms antes hasta 15 ms después del límite. De la suma de cambios absolutos del nivel eficaz en dB se resta la diferencia absoluta entre extremos. Un valor menor indica menos oscilación. Falta evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

请对比「えいえんを」中从「ん」到「を」的过渡。每位歌手的两段主旋律使用同一份文件，整体有效值已匹配。--mora-release 需配合 --mora-nasal。当后续元音的第一共振频率超过 ɴ 的 1.5 倍时，两组共鸣最多重叠 24 ms，并补偿共同声门激励引起的能量变化。短音和有间隔的音保留原有处理。

首行是整句中的过渡，其余为短音测试。从边界前 40 ms 到边界后 15 ms，每隔 5 ms 取一个 10 ms 窗口。将有效值电平的变化绝对值相加，再减去首尾电平差的绝对值。数值越小，音量往返起伏越少。自然度和清晰度尚未听评。

```text
forever.ostf · 48 kHz · ɴ [156000,204000) → o [204000,252000)
dB              extended          compact
ɴ → o (を)      7.50 → 3.48       6.46 → 2.94
ɴ → a           5.35 → 3.14       4.53 → 2.65
ɴ → i           2.27 → 2.27       2.67 → 2.67
ɴ → u           2.73 → 2.73       4.44 → 4.44
ɴ → e           8.47 → 2.55       8.58 → 2.53
ɴ → o           8.32 → 3.47       6.54 → 3.17

extended-sweep.wav → extended.wav    extended/mix.wav
compact-sweep.wav  → compact.wav     compact/mix.wav
```

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_mora_release.py release-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_mora_release.py release-output
```
