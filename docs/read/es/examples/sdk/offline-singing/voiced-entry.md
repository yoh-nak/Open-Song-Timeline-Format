# OSTF 6.0.0 · offline-singing/0.2 · --rest-entry + --close-support

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/voiced-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/voiced-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](voiced-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/voiced-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/voiced-entry.md)

[Español](#es)


[摩擦音後の母音 / Vowels after /s/ / Vocales tras /s/ / 摩擦音后的元音](s-entry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_voiced_entry.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_voiced_entry.py entry-demo
```

```text
scale.ostf       あ       い       い       い       い
48 kHz frame     24000    36000    60000    84000    108000
MIDI lead        64       69       76       79       81
MIDI harmony     52       57       64       67       69
*-ab.wav         A (closesupport2)  | 500 ms |  B (closesupport3)
```

| measurements.json | MIDI | 5–25 ms Δ dB | r > 0.95 (ms A → B) |
|---|---:|---:|---:|
| extended | 79 | +4.20 | 12 → 11 |
| extended | 81 | +3.97 | 14 → 13 |
| compact-wide | 79 | +4.32 | 12 → 10 |
| compact-wide | 81 | +4.10 | 14 → 13 |

<a id="ja"></a>
## 日本語

休符後の高い「い」で、息の長さを保ちながら基本波の補強を早めます。両オプションの併用時はキャッシュを再生成します。新しいフォルダーに出力し、主旋律の全体RMSをそろえた比較音源で最後の2音を聴き比べてください。表は音量調整前の指定周波数成分の差と、指定周期の相関が4回続けて基準を超える最初の窓の開始時刻です（窓8 ms、間隔1 ms）。聴感上の発音時刻や音程の精度は未評価です。72条件で持続部（100–140 ms）のRMS差は0.011 dB未満でした。自然さは未試聴です。

<a id="en"></a>
## English

After a rest, support rises earlier on high /i/ without shortening the air. Regenerate caches when combining both options. Use a new folder and compare the last two notes of each RMS-matched lead pair. The table gives the change at the written frequency before matching and the first of four consecutive windows above the written-period correlation threshold (8 ms, 1 ms hop). Sustained RMS (100–140 ms) differed by less than 0.011 dB across 72 probes. Perceived onset, tuning accuracy and naturalness remain unevaluated.

<a id="es"></a>
## Español

Tras una pausa, el refuerzo de /i/ aguda empieza antes sin acortar el soplo. Regenere la caché al combinar las dos opciones. Use una carpeta nueva y compare las dos últimas notas de la voz principal con RMS igualado. La tabla muestra el cambio en la frecuencia escrita antes del ajuste y el inicio de la primera de cuatro ventanas seguidas que superan el umbral de correlación al período escrito (8 ms, paso de 1 ms). En 72 pruebas la diferencia de RMS sostenido (100–140 ms) fue inferior a 0,011 dB. Quedan por evaluar el inicio percibido, la afinación y la naturalidad.

<a id="zh"></a>
## 简体中文

休止后，高音 /i/ 的基频增强提前，气声时长保持不变。合用两个选项时需重新生成缓存。输出到新目录，比较整体 RMS 匹配后主旋律的最后两个音。表中列出匹配前谱面指定频率的分量变化，以及按指定周期计算的相关性连续四次超过阈值的首个窗口起点（窗长 8 ms，步长 1 ms）。72 组测试中持续段（100–140 ms）的 RMS 差异小于 0.011 dB。听感起音、音准与自然度尚未评估。
