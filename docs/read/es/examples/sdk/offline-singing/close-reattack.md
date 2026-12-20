# OSTF 6.0.0 · offline-singing/0.2 · --close-reattack

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/close-reattack.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/close-reattack.md) [![Español](../../../../../images/nav/lang-es.svg)](close-reattack.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/close-reattack.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/close-reattack.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[短い音節 / Short syllables / Sílabas breves / 短音节](brief-reattack.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_close_reattack.py) · [Mapped vowels](reattack-support.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_close_reattack.py singer-demo
~~~

~~~text
す / ah / sí / 雨 / est · down.ostf (75 → 68) · up.ostf (75 → 82)
48 kHz mono PCM16 · RMS matched · 0.90 s | 0.50 s silence | 0.90 s
down.wav / up.wav                extended off  → extended on
down-switch.wav / up-switch.wav  extended on   → compact on
                                  i → y           i → i
                                  0.40 s          1.80 s

MIDI × 100 · 10-cent grid    −36 ms   −18    −9     0    +9   +18   +36
down · extended on             7500  7500  7320  7140  6950  6800  6800
down · compact on              7500  7500  7320  7130  6950  6800  6800
up   · both on                 7500  7510  7680  7850  8030  8200  8200
RMS dip vs ±48 ms             extended off   extended on   compact on
down                                1.04          9.20        10.92 dB
up                                  4.73          6.64         8.06 dB
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。「sí」から「雨」へ移る0.40秒と1.80秒を聴き比べてください。extended は /y/ を使い、compact は /i/ に近似します。既定では無効です。--reattack-support と併用すると、明示的に再発音を指定した隣接音節で、異なる狭母音にも音量の谷と指定したスライドを適用できます。両側が100 ms以上で、参照エンジンの第1フォルマント設定がともに400 Hz未満の場合に限ります。

5言語のIPA付きスコアの主声を使用しました。どちらの歌手でも上下の完全5度で途中再開と全合成の波形が一致しました。表の音量差は音節を区切るためのものです。聴感、発音精度、自動読み付け、外部接続、変換、リアルタイムは未評価です。

<a id="en"></a>
## English

Choose a new directory. Compare “sí” to “雨” at 0.40 and 1.80 s. Extended uses /y/ while compact approximates it with /i/. This option defaults off and requires --reattack-support. Explicitly marked adjacent syllables can retain their attack dip and selected slide across distinct close vowels. Each vowel must last at least 100 ms with a reference first formant below 400 Hz.

Both profiles matched resumed and full lead PCM on ascending and descending fifths in this five-language IPA fixture. The dips separate syllables. Listening, pronunciation accuracy, automatic readings, external engines, conversion and real-time use remain untested.

<a id="es"></a>
## Español

Elige una carpeta nueva. Compara «sí» y «雨» a los 0,40 y 1,80 s. Extended usa /y/ y compact la aproxima con /i/. Esta opción está desactivada por defecto y requiere --reattack-support. Las sílabas contiguas marcadas conservan la bajada de volumen y el deslizamiento elegido entre vocales cerradas distintas. Cada vocal debe durar al menos 100 ms y tener un primer formante de referencia inferior a 400 Hz.

Ambas voces produjeron el mismo PCM al reanudar y al sintetizar por completo las quintas ascendentes y descendentes de este ejemplo con IPA en cinco idiomas. Las bajadas separan sílabas. Quedan sin evaluar escucha, pronunciación, lectura automática, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。对比 0.40 秒和 1.80 秒处从「sí」到「雨」的过渡。extended 使用 /y/，compact 用 /i/ 近似。此选项默认关闭，依赖 --reattack-support。明确标记重新起音的相邻音节即使使用不同闭元音，也能保留区分音节的音量下降和选定的滑音。每个元音至少持续 100 毫秒，参考第一共振峰低于 400 Hz。

在五种语言的 IPA 示例中，两位歌手上下行纯五度的主声部恢复合成与完整合成波形一致。尚未评估听感、发音准确度、自动注音、外部引擎、格式转换和实时运行。
