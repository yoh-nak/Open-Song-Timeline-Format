# OSTF 6.0.0 · offline-singing/0.2 · --curve-vibrato-entry

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/curve-vibrato-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/curve-vibrato-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](curve-vibrato-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/curve-vibrato-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/curve-vibrato-entry.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[短い保持音 / Short holds / Notas breves / 短保持音](curve-vibrato-exit.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_curve_vibrato_entry.py) · [Pitch](curve-swell.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_curve_vibrato_entry.py vibrato-demo
~~~

~~~text
み · 120 → 60 BPM · mono PCM16 · 48000 Hz · start 21000 · 135480 frames
frame         24000           60000                   108000          156000
mixed.ostf    | 77 → 79       | 79 · automatic        | 79 → 80       |
explicit.ostf | 77 → 79       | 79 · explicit 0 cent  | 79 → 80       |

compact.wav / extended.wav · mixed.ostf · RMS matched
0 s                    2.8225 s     3.3225 s                  6.145 s
| new 260 ms delay     | silence    | shared vowel age        |
  0.8125 s                            4.135 s
  ↓                                   ↓
max |Δ cents| in first 240 ms of middle note · 25 period estimates
compact   0.64                       21.79
extended  0.61                       21.86
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。0.81秒と4.14秒付近から「み」の揺れを聴き比べてください。後半では、先行する曲線を同じ母音で歌った時間を260 msの待ち時間に含め、曲線が終わってから220 msかけて揺れを深くします。自動ビブラートの対象は曲線のない600 ms以上の保持区間です。中央に0セントの曲線を明示すると揺れを加えません。既定では無効で、--curve-swell と --vibrato-join が必要です。

両シンガーで前後の曲線を各2点で測定し、二境界からの再開が全合成と一致しました。中央に曲線を追加したときは主声を再合成し、下声を再利用しました。日本語の一例で、聴感、他言語、外部接続、変換、リアルタイムは未評価です。

<a id="en"></a>
## English

Use a new directory. Compare “mi” around 0.81 and 4.14 s. In the second half the preceding bend counts toward the 260 ms delay on the same vowel. Depth grows over 220 ms starting after the bend. Automatic vibrato requires an uncurved hold of at least 600 ms. An explicit zero-cent curve suppresses it. The option defaults off and requires --curve-swell and --vibrato-join.

Both profiles passed two pitch probes per bend and exact resumes at both joins. Adding the middle curve rendered the lead again and reused the lower voice. This Japanese example leaves listening quality, other languages, external engines, conversion and real-time use untested.

<a id="es"></a>
## Español

Usa una carpeta nueva. Compara «mi» cerca de 0,81 y 4,14 s. En la segunda mitad, el tiempo de la curva anterior en la misma vocal cuenta para la espera de 260 ms. Tras la curva, la profundidad aumenta durante 220 ms. El vibrato automático requiere al menos 600 ms sin curva. Una curva explícita de cero cents lo suprime. La opción está desactivada por defecto y requiere --curve-swell y --vibrato-join.

Ambas voces superaron dos mediciones por curva y las dos reanudaciones exactas. Al añadir la curva central se volvió a sintetizar la voz principal y se reutilizó la grave. En este ejemplo japonés quedan sin evaluar la naturalidad auditiva, otros idiomas, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。对比约 0.81 秒和 4.14 秒处的「み」。后半段把同一元音在前一条曲线上持续的时间计入 260 毫秒等待期，曲线结束后用 220 毫秒逐渐加深颤音。自动颤音要求无曲线的持续区间至少为 600 毫秒。显式零音分曲线会抑制自动颤音。此选项默认关闭，依赖 --curve-swell 和 --vibrato-join。

两位歌手均通过每条曲线两个音高测点及两个边界的恢复合成检查。添加中间曲线后重新合成主声部，复用低声部。此日语示例尚未评估自然听感、其他语言、外部引擎、格式转换和实时运行。
