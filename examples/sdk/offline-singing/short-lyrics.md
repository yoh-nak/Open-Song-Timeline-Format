# そらから、su casa · offline-singing/0.2

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score and check](check_short_lyrics.py) · [Engine](continuous.py) · [Pitch curves](s-curve-tract.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_lyrics.py short-lyrics
~~~

`--short-s-curve` · requires `--s-curve-ease` · engineId suffix `-shortscurve/1` · `shortSCurve=true`

| 48 kHz · 180 → 200 BPM | /so/ | /su/ | /sa/ |
|---|---:|---:|---:|
| Vowel start frame | 16000 | 36800 | 46400 |
| Vowel length (ms) | 33.33 | 25 | 100 |
| Extended lead Δ dB | 9.50 → 6.21 | 9.71 → 6.67 | = |
| Extended lower Δ dB | 10.75 → 6.04 | 11.69 → 7.74 | = |
| Compact lead Δ dB | 9.82 → 6.50 | 8.84 → 7.29 | = |
| Compact lower Δ dB | 11.32 → 6.21 | 11.77 → 7.81 | = |

## ja

新しい出力先の `extended-mix.wav` と `compact-mix.wav` は、同じスコアの従来版、無音0.5秒、変更版の順で音量を揃えた。/s/ 後のカーブ付き母音が20 ms超40 ms未満のとき、冒頭15 msの強弱を調整する。表は開始5 ms前から15 ms後までの隣接5 ms区間の最大音量差。語尾と次の子音は同一。14 ms時点の音程推定は指定から最大20.2セントずれた。短い窓には音程移行も含まれる。聞き取りやすさと自然さは未評価。

## en

In a new directory, `extended-mix.wav` and `compact-mix.wav` play matched old and new takes separated by 0.5 s. For curved vowels after /s/ lasting strictly between 20 and 40 ms, adjust the first 15 ms. The table shows maximum adjacent 5 ms level differences from −5 to +15 ms. Releases and following consonants were identical. Pitch estimates at 14 ms differed from the target by up to 20.2 cents. The short window includes the glide. Intelligibility and naturalness remain unassessed.

## es

En la carpeta nueva, `extended-mix.wav` y `compact-mix.wav` presentan la versión previa y la nueva con niveles igualados y 0,5 s de silencio. Para vocales con curva tras /s/ de más de 20 y menos de 40 ms, se ajustan los primeros 15 ms. La tabla muestra el máximo salto entre ventanas contiguas de 5 ms desde −5 hasta +15 ms. Los finales y las consonantes siguientes se conservaron. A los 14 ms la desviación estimada alcanzó 20,2 cents. La ventana incluye la transición tonal. Faltan pruebas de inteligibilidad y naturalidad.

## zh

新目录中的 `extended-mix.wav` 和 `compact-mix.wav` 先播放旧版，静音 0.5 秒后播放新版，电平已匹配。对 /s/ 后时长大于 20 毫秒且小于 40 毫秒、带音高曲线的元音调整前 15 毫秒。表格显示从 −5 到 +15 毫秒内相邻 5 毫秒窗口间的最大电平差。尾音和后续辅音不变。第 14 毫秒的音高估计偏差最大为 20.2 音分，短窗口包含音高过渡。尚未评估可懂度和自然度。
