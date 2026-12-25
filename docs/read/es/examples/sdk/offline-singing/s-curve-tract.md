# /se/ · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/s-curve-tract.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/s-curve-tract.md) [![Español](../../../../../images/nav/lang-es.svg)](s-curve-tract.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/s-curve-tract.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/s-curve-tract.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_s_curve_tract.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score source](../../../../../../examples/sdk/offline-singing/first_hearing.py) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_curve_tract.py se-comparison
python examples/sdk/offline-singing/check_s_curve_ease.py se-ease
~~~

`continuous.py --s-curve-tract` · requires `--s-tract-bridge` · engineId suffix `-scurvetract/1` · `sCurveTract=true`

| 48 kHz | /s/ | /e/ | cents at +50 ms | +100 ms |
|---|---:|---:|---:|---:|
| lead | 54720 | 57600 | −45 → 0 | 62400 |
| lower | 54720 | 57600 | +35 → 0 | 62400 |

| WAV | Max Δ RMS (dB), 5 ms | Pitch error at +100 ms (cents) |
|---|---:|---:|
| extended-0.wav | 13.81 → 6.81 | −2.23 |
| extended-1.wav | 6.55 → 5.98 | −6.12 |
| compact-0.wav | 13.18 → 6.44 | −3.86 |
| compact-1.wav | 6.10 → 5.69 | −4.28 |

[se-ease](../../../../../../examples/sdk/offline-singing/check_s_curve_ease.py) · `--s-curve-ease` · requires `--s-curve-tract --s-rise-control` · engineId suffix `-scurveease/1` · `sCurveEase=true`

| se-ease · /se/ | Max Δ RMS (dB), 5 ms | Max pitch error (cents), 16/25/35/45/60/85 ms |
|---|---:|---:|
| extended-0.wav | 6.81 → 4.55 | 1.65 |
| extended-1.wav | 5.98 → 4.72 | 1.69 |
| compact-0.wav | 6.44 → 4.60 | 1.32 |
| compact-1.wav | 5.69 → 5.63 | 1.18 |

## ja

第2の比較 `se-ease` では、前半に上記の母音補正を使い、後半でさらにカーブ付き母音の最初の20 msに音量上昇を分散する。発音と時刻は同じ。別途、エンジン入力の母音だけを /a e i o u/ に替えた20条件で、最大音量差の平均は6.21→5.23 dB。15 ms窓の正規化相関で音程を推定し、指定カーブとの差は120地点で最大4.85セント未満。5母音は発音試験用で、実際のスコアで比較した歌詞は /se/ のみ。試聴判定は未実施。

「はなのめ、se nota」の /se/ で音程を上下から寄せる。新規出力先の `extended-mix.wav` と `compact-mix.wav` は従来、無音0.5秒、変更後の順。音量を揃えた各テイクの0.75秒地点を聴く。ピッチカーブがある場合も /s/ の末尾に母音の響きを混ぜる。6 msの起音では、有効な `--s-onset-level` と `--s-rise-control` も適用する。表は母音開始の10 ms前から30 ms後までの隣接5 ms区間の最大音量差と、母音の安定部の音程推定。音程移行全体の精度、聞き取りやすさと自然さは未評価。

## en

The second comparison, `se-ease`, starts with the tract treatment above and then spreads the voiced rise over the first 20 ms on curved entries. The score and timing stay fixed. Separately replacing only the engine vowel with /a e i o u/ gave 20 probes. Mean maximum level step fell from 6.21 to 5.23 dB. Normalized correlation with a 15 ms window estimated pitch within 4.85 cents of the curve at 120 sampled points. Only /se/ was compared in the full score. Listening is pending.

Listen for /se/ in “はなのめ、se nota” at 0.75 s in each take of `extended-mix.wav` and `compact-mix.wav` in a new output directory. Each pair plays the old and new versions at matched RMS with half a second of silence between them. Pitch curves retain vowel colouring at the end of /s/. Enabled `--s-onset-level` and `--s-rise-control` also apply to full 6 ms attacks. The table measures the largest adjacent 5 ms level step from −10 to +30 ms and estimates pitch on the plateau. Full glide accuracy, intelligibility and naturalness remain unassessed.

## es

La segunda comparación, `se-ease`, comienza con el tratamiento anterior y después reparte la subida de nivel en los primeros 20 ms de la vocal con curva. Se mantienen el archivo y los tiempos. En 20 pruebas separadas se cambió solo la vocal del motor por /a e i o u/. El promedio del salto máximo bajó de 6,21 a 5,23 dB. La correlación normalizada en ventanas de 15 ms estimó una desviación inferior a 4,85 cents en 120 puntos. Solo se comparó /se/ en la canción completa. Falta la evaluación auditiva.

Escuche /se/ en «はなのめ、se nota» a los 0,75 s de cada toma en `extended-mix.wav` y `compact-mix.wav`. En la carpeta nueva, cada par contiene la versión anterior y la nueva con RMS igualado y medio segundo de silencio. Con curvas de tono se conserva el color de la vocal al final de /s/. Los controles activos `--s-onset-level` y `--s-rise-control` también se aplican a ataques completos de 6 ms. La tabla mide el mayor salto entre ventanas contiguas de 5 ms de −10 a +30 ms y estima el tono estable. Quedan sin evaluar la transición completa, la inteligibilidad y la naturalidad.

## zh

第二组对比 `se-ease` 的前半段使用上述处理，后半段将带音高曲线的元音起音增幅分散到前 20 毫秒。歌曲和时序不变。另在引擎输入中仅将元音替换为 /a e i o u/，20 组测试的最大电平差均值从 6.21 降至 5.23 dB。使用 15 毫秒窗口的归一化相关估算音高，120 个采样点与曲线的偏差均小于 4.85 音分。完整歌曲仅对比了 /se/，尚未进行听感评估。

在新输出目录中的 `extended-mix.wav` 和 `compact-mix.wav` 里，听每段第 0.75 秒的「はなのめ、se nota」中的 /se/。旧版和新版已匹配均方根电平，中间静音半秒。有音高曲线时，/s/ 末尾也保留元音共鸣。完整的 6 毫秒起音也应用已启用的 `--s-onset-level` 和 `--s-rise-control`。表格测量从 −10 到 +30 毫秒内相邻 5 毫秒窗口间的最大电平差，并估计稳定段音高。尚未评估完整音高过渡、可懂度和自然度。
