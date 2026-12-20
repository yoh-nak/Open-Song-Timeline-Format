# OSTF 6.0.0 · offline-singing/0.2 · --phrase-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-level.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-level.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_phrase_level.py) · [歌唱アクセント / Sung accents / Acentos cantados / 歌唱重音](accent-host.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Three lines](phrase-v2.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_phrase_level.py level-demo
~~~

~~~text
mi mano、そのまま   なみのね、me mece   mi mano、さよなら
level-demo/{lead,swap,slow,slow-swap}/{lead,lower,duet}.wav
A   --phrase-v2 --breath-tail --smooth-cadence --close-support --final-breath
    --close-tail --nasal-core --short-close-support
B   A + --phrase-level
A → 0.5 s → B    48 kHz mono · RMS matched

       0          25%                   75%          100%
       |-----------|=====================|-------------|
       | 8 ms |    ←  RMS measurement  →        | 8 ms |
gain   0 dB   ╭─────── up to ±1.1 dB ─────────╮   0 dB
~~~

| Case | Voice | Δ max–min (dB) | な → の (dB) |
|---|---|---:|---:|
| lead | extended | 4.51 → 2.86 | 3.88 → 2.57 |
| lead | compact | 3.56 → 2.43 | 3.54 → 2.42 |
| swap | compact | 4.44 → 2.82 | 4.44 → 2.82 |
| swap | extended | 3.29 → 2.31 | 3.12 → 2.23 |
| slow | extended | 3.98 → 2.62 | 3.54 → 2.42 |
| slow | compact | 3.25 → 2.29 | 3.08 → 2.21 |
| slow-swap | compact | 4.18 → 2.70 | 4.05 → 2.65 |
| slow-swap | extended | 2.96 → 2.16 | 2.67 → 2.03 |

`--phrase-level` · requires `--phrase-dynamics` · `phraseLevel` · `-phraselevel/1`

<a id="ja"></a>
## 日本語

「なみのね」の「な」が弱く「の」が強いときなど、短い母音の中央の音量を整えます。45〜260ミリ秒の範囲で、中央半分の RMS が −13 dBFS から ±0.75 dB を超えて離れた場合に最大1.1 dB補正します。この基準は作例の音源に合わせたものです。行末と母音の両端8ミリ秒は変更しません。

表は各声部の21母音の最大・最小の差と、2行目の「な」から「の」への変化です。試聴では子音の明瞭さやアクセントが残るかを確認してください。聴感未評価です。

<a id="en"></a>
## English

Use this example control when a weak vowel precedes a much stronger one. For vowels between 45 and 260 ms, it adjusts the middle half by up to 1.1 dB when its RMS falls outside −13 ± 0.75 dBFS. The reference level belongs to this example engine. Line endings and the outer 8 ms at each edge remain unchanged.

The table gives the range across 21 vowel bodies per voice and the change from な to の in line two. Listen for retained accents and consonant clarity. Listening is pending.

<a id="es"></a>
## Español

Este control permite equilibrar una vocal débil y otra más fuerte. Entre 45 y 260 ms ajusta la mitad central hasta 1,1 dB si su RMS sale del intervalo de −13 ± 0,75 dBFS. La referencia corresponde al motor de ejemplo. Se conservan los finales de frase y los 8 ms de cada extremo.

La tabla muestra el rango de 21 vocales por voz y el cambio de な a の en la segunda línea. Falta comprobar de oído los acentos y la claridad de las consonantes.

<a id="zh"></a>
## 简体中文

此选项用于减轻短元音之间过大的音量差。对于 45 至 260 毫秒的元音，若中间一半的 RMS 超出 −13 ± 0.75 dBFS，最多调整 1.1 dB。参考电平仅适用于此示例引擎。句尾和元音两端各 8 毫秒保持不变。

表中列出每个声部 21 个元音的电平范围，以及第二行从「な」到「の」的变化。重音和辅音的清晰度仍待试听。
