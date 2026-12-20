# OSTF 6.0.0 · offline-singing/0.2 · --brief-reattack

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/brief-reattack.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/brief-reattack.md) [![Español](../../../../../images/nav/lang-es.svg)](brief-reattack.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/brief-reattack.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/brief-reattack.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[三音節の中央音 / Middle syllable / Sílaba central / 中间音节](reattack-core.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_brief_reattack.py) · [Close vowels](close-reattack.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_brief_reattack.py brief-demo
~~~

~~~text
brief.ostf · す / ah / sí / 雨 / est · 48 kHz mono PCM16
frame         108000         111600         114600
               | i · 75 ms    | y/i · 62.5 ms |
extended.wav / compact.wav · RMS matched
0 s                   0.75 s       1.25 s                 2.00 s
| off                 | silence    | on                   |
  0.35 s · sí → 雨                   1.60 s · sí → 雨

MIDI × 100 · 10-cent grid   −36 ms   −18     0    +18   +36
extended on                   7500  7420  7130  6860  6820
compact on                    7500  7410  7130  6870  6820
8 ms RMS dip vs ±36 ms         off      on
extended                      0.25    9.25 dB
compact                       0.00   11.30 dB
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。両WAVの0.35秒と1.60秒で「sí」と「雨」の区切りを聴き比べてください。--close-reattack と --reentry-slide を併用し、再発音する音節を明示します。既定では無効です。短いほうの狭母音が50 ms以上100 ms未満なら、音量の下降をその24%、上昇を32%に縮めます。スライドの前後半はそれぞれ短い母音の半分までです。

途中再開用の形式に +brief-reattack/1 を付け、短いほうの長さを保存します。両歌手で二境界からの再開と、次の音を半音上げた差分合成が全合成と一致しました。5言語のIPA付きスコアの一例です。聴感、発音精度、自動読み付け、外部接続、変換、リアルタイムは未評価です。

<a id="en"></a>
## English

Use a new directory. Compare “sí” to “雨” at 0.35 and 1.60 s in both WAVs. This option defaults off and requires --close-reattack and --reentry-slide with an explicit attack. For a shorter close vowel of 50 to under 100 ms, the dip falls over 24% and rises over 32% of that length. Each slide half is capped at half that length.

The +brief-reattack/1 checkpoint extension stores the shorter duration. For both singers, two resumes and an incremental semitone edit to the following note matched full renders. This five-language IPA fixture leaves listening, pronunciation accuracy, automatic readings, external engines, conversion and real-time use untested.

<a id="es"></a>
## Español

Elige una carpeta nueva. Compara «sí» y «雨» a los 0,35 y 1,60 s en ambos WAV. Esta opción está desactivada por defecto y requiere --close-reattack y --reentry-slide con ataque explícito. Si la vocal cerrada más breve dura entre 50 y menos de 100 ms, el volumen baja durante el 24 % de esa duración y sube durante el 32 %. Cada mitad del deslizamiento ocupa como máximo la mitad de esa duración.

La extensión +brief-reattack/1 guarda la duración menor. En ambas voces, dos reanudaciones y la edición de un semitono en la nota siguiente coincidieron con la síntesis completa. En este ejemplo con IPA en cinco idiomas quedan sin evaluar escucha, pronunciación, lectura automática, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。对比两个 WAV 中 0.35 秒和 1.60 秒处从「sí」到「雨」的过渡。此选项默认关闭，需要 --close-reattack、--reentry-slide 和明确的重新起音标记。较短闭元音持续至少 50 毫秒且不足 100 毫秒时，音量下降和回升分别占该时长的 24% 和 32%。滑音的前后半段各不超过该时长的一半。

检查点扩展 +brief-reattack/1 保存较短时长。两位歌手各自在两个边界恢复合成及将下一音升高半音后的增量合成均与完整合成一致。此五种语言 IPA 示例尚未评估听感、发音准确度、自动注音、外部引擎、格式转换和实时运行。
