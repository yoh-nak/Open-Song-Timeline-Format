# OSTF 6.0.0 · offline-singing/0.2 · G5 / A5

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](continuous.py) · [Checks](check_high_vowel_level.py) · [Octave](rising-carry.md) · [Listening](blind-turn.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_high_vowel_level.py high-demo
```

```text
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
| A5 · extended | 2.43 → 0.45 | 8.24 → 2.15 | -0.91 → -9.31 |
| A5 · compact | 0.48 → 0.30 | 2.54 → 2.53 | -13.10 → -13.10 |
| A5 · compact-wide | 2.16 → 0.31 | 4.69 → 1.25 | 6.75 → -3.52 |

<a id="ja"></a>
## 日本語

新しい出力先を指定し、G5 と A5 それぞれの `compare.html` で「ひゅうー」の高音が弱まるか、響きが変わるかを比べます。各ページに音量を合わせた主旋律と二声が計6組あり、順序は非公開です。回答は音域ごとに別名で保存します。

`--high-vowel-level` は `--rising-carry` と `--carry-balance` が必要です。連結した /ɯ/ と /u/ で、第2共鳴の80%を超えない範囲で第1共鳴の上限を最大900 Hz に広げます。高音に向かう長い移行では10 ms のハン窓で音量を追い、両端を結ぶ傾向からのずれを最大±1 dB 補正します。

表は音量合わせ前の主旋律で、12 ms のハン窓を5 ms ごとに測定。高音到着前65 ms から到着までの最大変化と、前90 ms から後40 ms までの音量幅を分けています。倍音比は到着後10～50 ms の第2～8倍音の合計パワーと基音の比です。G5 では2設定で音量幅が最大0.14 dB 増加。A5 では2設定で倍音比が約8～10 dB 低下しました。音色の好みと自然さは未評価です。

<a id="en"></a>
## English

Choose a new directory. Open each `compare.html` to compare thinning and timbre on ひゅうー. Each register has six blinded, RMS-matched lead and duet pairs. Save responses under distinct names.

`--high-vowel-level` requires `--rising-carry` and `--carry-balance`. For linked /ɯ/ and /u/ the F1 ceiling can reach 900 Hz but stays at or below 80% of F2. On extended high rises, a 10 ms Hann envelope guides up to ±1 dB of correction around the trend between endpoints.

Before matching, sample the lead with 12 ms Hann windows every 5 ms. Compare the largest step from −65 to 0 ms with the full span from −90 to +40 ms around arrival. H2–H8 power is relative to H1 at +10 to +50 ms. Two G5 spans grew by up to 0.14 dB. Two A5 harmonic ratios fell by about 8–10 dB. Timbre preference and naturalness remain unassessed.

<a id="es"></a>
## Español

Usa un directorio nuevo. Abre cada `compare.html` para comparar la pérdida de intensidad y el timbre en ひゅうー. Cada registro incluye seis pares a ciegas en solo y a dúo con RMS igualado. Guarda las respuestas con nombres distintos.

`--high-vowel-level` requiere `--rising-carry` y `--carry-balance`. En /ɯ/ y /u/ enlazadas, el límite de F1 puede alcanzar 900 Hz sin superar el 80 % de F2. En ascensos agudos prolongados se corrige hasta ±1 dB respecto a la tendencia entre extremos con una ventana de Hann de 10 ms.

Antes del ajuste se usan ventanas de Hann de 12 ms cada 5 ms. Se mide el mayor cambio de −65 a 0 ms y el rango de −90 a +40 ms. La potencia de H2–H8 se compara con H1 de +10 a +50 ms. En G5 dos rangos crecieron hasta 0,14 dB. En A5 dos relaciones de armónicos bajaron unos 8–10 dB. Falta evaluar el timbre y la naturalidad.

<a id="zh"></a>
## 简体中文

请选择新目录。分别打开两个 `compare.html`，比较「ひゅうー」的高音是否变弱、音色是否变化。每个音区有六组匹配 RMS 的独唱与二重唱盲听样本。请用不同文件名保存回答。

`--high-vowel-level` 需要 `--rising-carry` 和 `--carry-balance`。连接 /ɯ/ 和 /u/ 时，第一共振峰上限可提高到 900 Hz，同时不超过第二共振峰的 80%。高音上行过渡延长时，使用 10 ms 汉恩窗跟踪电平，相对于两端之间的趋势最多校正 ±1 dB。

匹配电平前，每 5 ms 用 12 ms 汉恩窗测量主旋律。分别计算到达高音前 65 ms 至到达时的最大步幅，以及前 90 ms 至后 40 ms 的电平范围。到达后 10～50 ms 比较第 2～8 次谐波总功率与基频功率。G5 有两种设置的电平范围最多增加 0.14 dB。A5 有两种设置的谐波比下降约 8～10 dB。尚未评估音色偏好和自然度。
