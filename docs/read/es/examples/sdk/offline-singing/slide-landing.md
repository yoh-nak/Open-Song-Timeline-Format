# OSTF 6.0.0 · offline-singing/0.2 · --slide-landing

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/slide-landing.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/slide-landing.md) [![Español](../../../../../images/nav/lang-es.svg)](slide-landing.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/slide-landing.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/slide-landing.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[歌手と狭母音 / Close vowels by singer / Vocales cerradas / 闭元音与歌手](close-reattack.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_slide_landing.py) · [Slide duration](wide-reentry.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_slide_landing.py landing-demo
~~~

~~~text
compact · す / ah / sí / 雨 / est · 48 kHz mono PCM16 · RMS matched
down.ostf → down.wav · up.ostf → up.wav
0 s                    0.9 s        1.4 s                   2.3 s
| original             | silence    | local attenuation      |
  0.40 s · sí → 雨                   1.80 s · sí → 雨

12 ms RMS · max(20…80 ms) − median(90, 102, 114, 126, 138 ms)
                   original     adjusted
down · 75 → 63      1.856 dB     0.707 dB
up   · 75 → 87      0.957 dB     0.686 dB
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。両WAVの0.40秒と1.80秒で「雨」に入った直後の音量を聴き比べてください。--wide-reentry-slide と併用する任意の設定です。次の母音の安定部分を基準に、音節境界から16〜84 msの間で突出した音量を最大2.25 dB抑えます。200 ms以下の母音と2半音以内の移動には適用しません。

上下オクターブで7点の音程推定値（10セント刻み）と途中再開の波形が一致しました。上下の完全5度では波形に変化がありませんでした。5言語のIPA付きスコアを使った主声の試験です。聴感、発音精度、他のシンガー、外部接続、変換、リアルタイムは未評価です。

<a id="en"></a>
## English

Use a new directory. Compare the level just after “雨” starts at 0.40 and 1.80 s in each WAV. This optional setting requires --wide-reentry-slide. It uses the later vowel as a reference and trims excess level by at most 2.25 dB between 16 and 84 ms after the boundary. It skips vowels up to 200 ms and intervals up to two semitones.

For both octaves, seven pitch estimates matched on a 10-cent grid and resumed PCM matched full synthesis. Both fifths were unchanged. This lead test used a five-language IPA score. Listening, pronunciation accuracy, other singers, external engines, conversion and real-time use remain untested.

<a id="es"></a>
## Español

Usa una carpeta nueva. Compara el nivel al comienzo de «雨» a los 0,40 y 1,80 s de cada WAV. Esta opción requiere --wide-reentry-slide. Usa la parte estable de la vocal como referencia y atenúa hasta 2,25 dB entre 16 y 84 ms después del límite. Se excluyen vocales de hasta 200 ms e intervalos de hasta dos semitonos.

En ambas octavas coincidieron siete estimaciones en una cuadrícula de 10 cents y el PCM reanudado con la síntesis completa. Las dos quintas quedaron intactas. La prueba usa la voz principal de un ejemplo con IPA en cinco idiomas. Quedan sin evaluar escucha, pronunciación, otras voces, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。对比各 WAV 中 0.40 秒和 1.80 秒处「雨」起音后的音量。此可选功能依赖 --wide-reentry-slide，以元音后段为参照，在音节交界后 16 至 84 毫秒内最多衰减 2.25 dB。持续不超过 200 毫秒的元音和不超过两个半音的音程不处理。

上下行八度的七个音高测点在 10 音分步长下均保持一致，恢复合成与完整合成的 PCM 一致。上下行纯五度的波形未变。测试使用五种语言 IPA 示例中的主声部。尚未评估听感、发音准确度、其他歌手、外部引擎、格式转换和实时运行。
