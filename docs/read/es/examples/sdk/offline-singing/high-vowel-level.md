# OSTF 6.0.0 · offline-singing/0.2 · G5 / A5

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/high-vowel-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/high-vowel-level.md) [![Español](../../../../../images/nav/lang-es.svg)](high-vowel-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/high-vowel-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/high-vowel-level.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_high_vowel_level.py) · [Octave](rising-carry.md) · [Listening](blind-turn.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_high_vowel_level.py high-demo
```

```text
high-demo/detail/    compare.html · spectrum.json · previous ↔ revised
high-demo/{G5,A5}/   upper.ostf · compare.html · listen/ · key.json
frame        33600   36000    39000       42000      45000       48000
               ç      ɯ         ╭────────── ɯ ────────╮           ɯ
G5                    G4 ───────╯           G5        ╰────────── A4
A5                    A4 ───────╯           A5        ╰────────── B4
clip time             0.250 s               0.375 s               0.500 s
compact               u                     u                     u
```

| base → revised | max Δ RMS (dB / 5 ms) | RMS span (dB) | H2–H8 / H1 (dB) |
|---|---:|---:|---:|
| G5 · extended | 0.70 → 0.31 | 1.29 → 0.87 | -0.70 → -0.70 |
| G5 · compact | 0.44 → 0.26 | 1.92 → 1.93 | -10.22 → -10.22 |
| G5 · compact-wide | 0.80 → 0.21 | 1.51 → 1.65 | -2.04 → -2.04 |
| A5 · extended | 2.43 → 0.40 | 8.24 → 2.01 | -0.91 → -8.30 |
| A5 · compact | 0.48 → 0.30 | 2.54 → 2.53 | -13.10 → -13.10 |
| A5 · compact-wide | 2.16 → 0.42 | 4.69 → 1.05 | 6.75 → -2.22 |

### A5 · detail/spectrum.json · dBFS

| profile | mode | H1 · 880 Hz | H2 · 1760 Hz | H3 · 2640 Hz | H4 · 3520 Hz |
|---|---|---:|---:|---:|---:|
| extended | withoutExtension | -17.35 | -27.83 | -19.05 | -31.99 |
| extended | previous | -9.97 | -28.98 | -20.09 | -33.04 |
| extended | revised | -10.05 | -28.28 | -19.13 | -32.12 |
| compact-wide | withoutExtension | -19.72 | -22.52 | -13.57 | -31.73 |
| compact-wide | previous | -10.91 | -24.13 | -15.03 | -33.14 |
| compact-wide | revised | -11.27 | -23.37 | -14.06 | -32.45 |

<a id="ja"></a>
## 日本語

今回の変更だけを聴くには `detail/compare.html` を開き、2組の主旋律で0.375秒からの「う」を比べます。表の withoutExtension は補正なし、previous は従来の高音補正、revised は第1共鳴を広げた分に応じて上側の共鳴も補う現行版です。既存のオプションを使い、エンジン識別子を更新しました。音量調整前の到着後10～50 ms を対称ハン窓で分析し、窓の利得を補正したピーク値を示します。前回比で第3倍音は約0.96 dB 上昇。compact-wide の5 ms ごとの最大変化は0.31から0.42 dB に増えました。

新しい出力先を指定し、G5 と A5 それぞれの `compare.html` で「ひゅうー」の高音が弱まるか、響きが変わるかを比べます。各ページに音量を合わせた主旋律と二声が計6組あり、順序は非公開です。回答は音域ごとに別名で保存します。

`--high-vowel-level` は `--rising-carry` と `--carry-balance` が必要です。連結した /ɯ/ と /u/ で、第2共鳴の80%を超えない範囲で第1共鳴の上限を最大900 Hz に広げます。高音に向かう長い移行では10 ms のハン窓で音量を追い、両端を結ぶ傾向からのずれを最大±1 dB 補正します。

表は音量合わせ前の主旋律で、12 ms のハン窓を5 ms ごとに測定。高音到着前65 ms から到着までの最大変化と、前90 ms から後40 ms までの音量幅を分けています。倍音比は到着後10～50 ms の第2～8倍音の合計パワーと基音の比です。G5 では2設定で音量幅が最大0.14 dB 増加。A5 では2設定で倍音比が約7～9 dB 低下しました。音色の好みと自然さは未評価です。

<a id="en"></a>
## English

Open `detail/compare.html` to compare the vowel at 0.375 s in two solo pairs. The table separates disabled processing (withoutExtension), earlier tracking (previous) and upper resonance support scaled by F1 extension (revised). The same option uses a new engine identifier. Peak levels use a symmetric Hann window corrected for coherent gain at +10 to +50 ms before matching. H3 rose about 0.96 dB from previous. The compact-wide maximum 5 ms step increased from 0.31 to 0.42 dB.

Choose a new directory. Open each `compare.html` to compare thinning and timbre on ひゅうー. Each register has six blinded, RMS-matched lead and duet pairs. Save responses under distinct names.

`--high-vowel-level` requires `--rising-carry` and `--carry-balance`. For linked /ɯ/ and /u/ the F1 ceiling can reach 900 Hz but stays at or below 80% of F2. On extended high rises, a 10 ms Hann envelope guides up to ±1 dB of correction around the trend between endpoints.

Before matching, sample the lead with 12 ms Hann windows every 5 ms. Compare the largest step from −65 to 0 ms with the full span from −90 to +40 ms around arrival. H2–H8 power is relative to H1 at +10 to +50 ms. Two G5 spans grew by up to 0.14 dB. Two A5 harmonic ratios fell by about 7–9 dB. Timbre preference and naturalness remain unassessed.

<a id="es"></a>
## Español

Abre `detail/compare.html` y compara la vocal en 0,375 s en dos pares a solo. La tabla distingue el modo desactivado (withoutExtension), la versión anterior (previous) y el refuerzo de resonancias superiores según la extensión de F1 (revised). La misma opción usa un identificador de motor nuevo. Los picos se miden antes del ajuste de +10 a +50 ms con una ventana de Hann simétrica y corrección de ganancia coherente. H3 subió unos 0,96 dB respecto a previous. En compact-wide el mayor cambio en 5 ms pasó de 0,31 a 0,42 dB.

Usa un directorio nuevo. Abre cada `compare.html` para comparar la pérdida de intensidad y el timbre en ひゅうー. Cada registro incluye seis pares a ciegas en solo y a dúo con RMS igualado. Guarda las respuestas con nombres distintos.

`--high-vowel-level` requiere `--rising-carry` y `--carry-balance`. En /ɯ/ y /u/ enlazadas, el límite de F1 puede alcanzar 900 Hz sin superar el 80 % de F2. En ascensos agudos prolongados se corrige hasta ±1 dB respecto a la tendencia entre extremos con una ventana de Hann de 10 ms.

Antes del ajuste se usan ventanas de Hann de 12 ms cada 5 ms. Se mide el mayor cambio de −65 a 0 ms y el rango de −90 a +40 ms. La potencia de H2–H8 se compara con H1 de +10 a +50 ms. En G5 dos rangos crecieron hasta 0,14 dB. En A5 dos relaciones de armónicos bajaron unos 7–9 dB. Falta evaluar el timbre y la naturalidad.

<a id="zh"></a>
## 简体中文

打开 `detail/compare.html`，在两组独唱中比较 0.375 秒处的元音。表中分别为关闭处理（withoutExtension）、原版本（previous）和根据第一共振峰扩展量补偿高频共振的现行版本（revised）。原选项使用新的引擎标识符。在匹配电平前，取到达后 10～50 ms 的对称汉恩窗，校正相干增益后计算峰值。与上一版相比，第 3 次谐波上升约 0.96 dB。compact-wide 的最大 5 ms 电平变化从 0.31 增至 0.42 dB。

请选择新目录。分别打开两个 `compare.html`，比较「ひゅうー」的高音是否变弱、音色是否变化。每个音区有六组匹配 RMS 的独唱与二重唱盲听样本。请用不同文件名保存回答。

`--high-vowel-level` 需要 `--rising-carry` 和 `--carry-balance`。连接 /ɯ/ 和 /u/ 时，第一共振峰上限可提高到 900 Hz，同时不超过第二共振峰的 80%。高音上行过渡延长时，使用 10 ms 汉恩窗跟踪电平，相对于两端之间的趋势最多校正 ±1 dB。

匹配电平前，每 5 ms 用 12 ms 汉恩窗测量主旋律。分别计算到达高音前 65 ms 至到达时的最大步幅，以及前 90 ms 至后 40 ms 的电平范围。到达后 10～50 ms 比较第 2～8 次谐波总功率与基频功率。G5 有两种设置的电平范围最多增加 0.14 dB。A5 有两种设置的谐波比下降约 7～9 dB。尚未评估音色偏好和自然度。
