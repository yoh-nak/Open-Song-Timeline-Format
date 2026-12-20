# /se/ · offline-singing/0.2

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](check_s_curve_tract.py) · [Engine](continuous.py) · [Score source](first_hearing.py) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_curve_tract.py se-comparison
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

## ja

「はなのめ、se nota」の /se/ で音程を上下から寄せる。新規出力先の `extended-mix.wav` と `compact-mix.wav` は従来、無音0.5秒、変更後の順。音量を揃えた各テイクの0.75秒地点を聴く。ピッチカーブがある場合も /s/ の末尾に母音の響きを混ぜる。6 msの起音では、有効な `--s-onset-level` と `--s-rise-control` も適用する。表は母音開始の10 ms前から30 ms後までの隣接5 ms区間の最大音量差と、母音の安定部の音程推定。音程移行全体の精度、聞き取りやすさと自然さは未評価。

## en

Listen for /se/ in “はなのめ、se nota” at 0.75 s in each take of `extended-mix.wav` and `compact-mix.wav` in a new output directory. Each pair plays the old and new versions at matched RMS with half a second of silence between them. Pitch curves retain vowel colouring at the end of /s/. Enabled `--s-onset-level` and `--s-rise-control` also apply to full 6 ms attacks. The table measures the largest adjacent 5 ms level step from −10 to +30 ms and estimates pitch on the plateau. Full glide accuracy, intelligibility and naturalness remain unassessed.

## es

Escuche /se/ en «はなのめ、se nota» a los 0,75 s de cada toma en `extended-mix.wav` y `compact-mix.wav`. En la carpeta nueva, cada par contiene la versión anterior y la nueva con RMS igualado y medio segundo de silencio. Con curvas de tono se conserva el color de la vocal al final de /s/. Los controles activos `--s-onset-level` y `--s-rise-control` también se aplican a ataques completos de 6 ms. La tabla mide el mayor salto entre ventanas contiguas de 5 ms de −10 a +30 ms y estima el tono estable. Quedan sin evaluar la transición completa, la inteligibilidad y la naturalidad.

## zh

在新输出目录中的 `extended-mix.wav` 和 `compact-mix.wav` 里，听每段第 0.75 秒的「はなのめ、se nota」中的 /se/。旧版和新版已匹配均方根电平，中间静音半秒。有音高曲线时，/s/ 末尾也保留元音共鸣。完整的 6 毫秒起音也应用已启用的 `--s-onset-level` 和 `--s-rise-control`。表格测量从 −10 到 +30 毫秒内相邻 5 毫秒窗口间的最大电平差，并估计稳定段音高。尚未评估完整音高过渡、可懂度和自然度。
