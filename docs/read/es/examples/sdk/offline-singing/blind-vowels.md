# Offline singing 0.2 · a i ɯ e o u · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/blind-vowels.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/blind-vowels.md) [![Español](../../../../../images/nav/lang-es.svg)](blind-vowels.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/blind-vowels.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/blind-vowels.md)

[Español](#es)


[日西混在のブラインド試聴 / Blind phrase comparison / Comparación a ciegas / 混合语言盲听](blind-phrase.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/blind_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_blind_vowels.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Resonance](carry-resonance.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_blind_vowels.py listen-demo
```

```text
vowels-72.ostf   F4 → C5     vowels-79.ostf   C5 → G5
original         --carry-vowel (marked pairs)
tuned            original + --carry-resonance
detail           tuned + --carry-detail
set-1 / set-2    36 × [240 ms WAV + 760 ms silence]
```

| Minimum distance | original | tuned | detail |
|---|---:|---:|---:|
| extended · C5 | 0.273 | 0.098 | 0.165 |
| extended · G5 | 0.123 | 0.049 | 0.107 |
| compact-wide · C5 | 0.359 | 0.081 | 0.177 |
| compact-wide · G5 | 0.292 | 0.097 | 0.132 |

| ɯ · RMS range (dB) | original | tuned | detail |
|---|---:|---:|---:|
| extended · C5 | 10.77 | 1.98 | 1.92 |
| extended · G5 | 5.06 | 1.05 | 3.49 |
| compact-wide · C5 | 8.93 | 1.99 | 1.91 |
| compact-wide · G5 | 5.19 | 0.87 | 3.45 |

<a id="ja"></a>
## 日本語

set-1、set-2 の各フォルダーだけを試聴者に渡します。listen.wav は1秒に1問で、01.wav から36.wav でも再生できます。各組で実効値をそろえました。responses.json の heard に聞こえた母音（a、i、ɯ、e、o、u、不明なら ?）、naturalness に自然さ（1＝機械的、5＝自然）を記入し、回答後に key.json で照合します。未回答は null のままにします。実際の聴取評価は未実施です。

detail は第1フォルマントを上げるときに上の共鳴も強めます。表1は正規化した第1～6倍音の振幅ベクトル間のユークリッド距離で、母音15組の最小値です。音符開始80～160 msを測定しました。表2は試聴用の音量調整前に音符境界で測った変動幅です。G5では tuned より母音間の最小距離が広がる一方、ɯ の音量変動が増えました。聞き分けの正答率は不明です。

<a id="en"></a>
## English

Give listeners only set-1 and set-2. Each listen.wav plays one trial per second. Individual files run from 01.wav to 36.wav. RMS is matched within each set. In responses.json record heard as a, i, ɯ, e, o, u or ? and naturalness from 1 (mechanical) to 5 (natural). Leave unanswered fields null. Consult key.json only after responding. No listener ratings have been collected.

Detail reinforces upper resonances as the first formant rises. Table 1 reports minimum Euclidean distance across 15 pairs of normalized harmonic magnitude vectors (harmonics 1–6, 80–160 ms after note onset). Table 2 measures level range at the join before matching. At G5 detail increases minimum distance over tuned but also increases ɯ level variation. Identification accuracy remains unknown.

<a id="es"></a>
## Español

Entregue solo set-1 y set-2. listen.wav presenta una prueba por segundo. También hay archivos de 01.wav a 36.wav con RMS igualado en cada grupo. En responses.json anote en heard la vocal percibida (a, i, ɯ, e, o, u o ?) y en naturalness un valor de 1 (mecánica) a 5 (natural). Deje null si no responde. Consulte key.json al terminar. Aún no se han recogido valoraciones.

Detail refuerza las resonancias superiores cuando sube el primer formante. La primera tabla muestra la distancia euclídea mínima entre 15 pares de vectores normalizados de amplitud de los armónicos 1–6, de 80 a 160 ms tras el inicio de la nota. La segunda mide la variación de nivel en el enlace antes de igualar el RMS. En G5 aumentaron tanto la distancia mínima como la variación de nivel de ɯ respecto a tuned. Se desconoce la tasa de aciertos.

<a id="zh"></a>
## 简体中文

只将 set-1 和 set-2 交给试听者。listen.wav 每秒播放一题，也可单独播放 01.wav 至 36.wav。每组内均方根电平已匹配。在 responses.json 的 heard 填入听到的元音（a、i、ɯ、e、o、u 或 ?），在 naturalness 填入自然度评分（1 为机械，5 为自然）。未回答的项目保留 null。回答后再查看 key.json。尚未收集听感评价。

detail 在第一共振峰升高时加强上方共鸣。表一为音符开始后 80 至 160 毫秒内第 1 至 6 次谐波幅度归一化向量的欧氏距离，取 15 对中的最小值。表二为匹配电平前音符交界处的电平变化范围。G5 上相较 tuned，最小距离增大，但 ɯ 的电平波动也增大。尚不清楚实际辨识正确率。
