# OSTF 6.0.0 · offline-singing/0.2 · --sibilant + --close-support

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/s-resonance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/s-resonance.md) [![Español](../../../../../images/nav/lang-es.svg)](s-resonance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/s-resonance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/s-resonance.md)

[Español](#es)


[し と sí / Comparing し and sí / Comparar し y sí / 对比 し 和 sí](shi-entry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_s_resonance.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Fixed pitch](s-entry.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_resonance.py bend-demo
```

```text
bend.ostf             sí          sí          sí          sí
48 kHz · /s/          34800       57000       81000       105000
/i/ · curve start     36000       60000       84000       108000
curve end             37600       61600       85600       109600
MIDI                  78 → 79     79 → 78     85 → 84     80 → 81
*-ab.wav              A (-sentry/1) | 500 ms | B (-sentry2/1)
```

| RMS (10–20 ms) − RMS (100–140 ms) · A → B | 78 → 79 | 79 → 78 | 85 → 84 | 80 → 81 |
|---|---:|---:|---:|---:|
| extended (dB) | +0.98 → −0.01 | +1.29 → +0.37 | +0.58 → +0.43 | −0.12 → −0.12 |
| compact-wide (dB) | −2.22 → −2.22 | +0.68 → +0.67 | −1.07 → −1.07 | +1.09 → +1.02 |
| extended · B (cents) | 0 | 0 | −2 | +2 |
| compact-wide · B (cents) | 0 | +1 | +1 | +2 |

| 300 ms · fixed MIDI · /si/ | A (dB) | B (dB) |
|---|---:|---:|
| extended · 78 | +1.14 | +0.23 |
| extended · 85 | +0.08 | −0.02 |
| compact-wide · 79 | +0.46 | −0.48 |

<a id="ja"></a>
## 日本語

/s/ 直後の母音で第2・第3倍音のどちらかが第2フォルマントに近いとき、基本波の補強を控えます。新しいフォルダーを指定し、全体RMSを合わせた主旋律で最初の「sí」2音を比較してください。表の下2行は要求された1,600フレームのカーブの後ろ75%に最も合う音高のずれです。1セント刻みの推定で、瞬間ごとの誤差は分かりません。自然さと明瞭度は未試聴です。

<a id="en"></a>
## English

After /s/, the attack receives less support when harmonic 2 or 3 approaches the second formant. Use a new directory and compare the first two “sí” syllables in the RMS-matched lead. The last two rows show the best constant pitch offset over the final 75% of the requested 1,600-frame sweep. The 1-cent grid cannot resolve instantaneous errors. Naturalness and intelligibility remain untested.

<a id="es"></a>
## Español

Tras /s/ se reduce el refuerzo cuando el segundo o tercer armónico se acerca al segundo formante. Use una carpeta nueva y compare las dos primeras sílabas «sí» con RMS igualado. Las dos últimas filas indican el desplazamiento constante que mejor se ajusta al 75 % final de la curva de 1600 muestras. La estimación en pasos de un cent no mide errores instantáneos. Quedan por evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

在 /s/ 后，当第二或第三次谐波接近第二共振峰时，减弱起音增强效果。指定新目录，比较整体 RMS 匹配后主旋律的前两个“sí”。表格最后两行是请求中 1600 帧滑音后 75% 的最佳固定音高偏移，步长为 1 音分，无法反映瞬时误差。自然度和清晰度尚未听评。
