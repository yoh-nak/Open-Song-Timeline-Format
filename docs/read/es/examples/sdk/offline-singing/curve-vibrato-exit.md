# OSTF 6.0.0 · offline-singing/0.2 · --curve-vibrato-exit

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/curve-vibrato-exit.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/curve-vibrato-exit.md) [![Español](../../../../../images/nav/lang-es.svg)](curve-vibrato-exit.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/curve-vibrato-exit.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/curve-vibrato-exit.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[同じ母音への置換 / Mapped vowels / Vocales aproximadas / 元音替代](reattack-support.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_curve_vibrato_exit.py) · [Entry](curve-vibrato-entry.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_curve_vibrato_exit.py exit-demo
~~~

~~~text
short.ostf · み · 120 → 60 BPM · mono PCM16 · 48 kHz · start 21000 · 135480 frames
frame        24000          60000         72000                    156000
MIDI         | 77 → 79      | 79          | 79 → 80                |
                            |   250 ms    |
compact.wav / extended.wav · RMS matched
0 s                   2.8225 s     3.3225 s                 6.145 s
| 600 ms minimum      | silence    | scaled depth           |
  0.8125–1.0625 s                    4.135–4.385 s

25 pitch probes · cents    peak |Δ| before    peak |Δ| after    Δ at 240 ms
compact                       0.64              10.07              +0.45
extended                      0.61              10.15              +0.49
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。上の時間帯で「み」の揺れが次の音程変化へ収まる様子を聴き比べてください。--curve-vibrato-entry と併用する任意の設定です。同じ母音で次の曲線の開始音程が一致するとき、揺れの開始から曲線までの時間が140 ms以下なら揺らさず、340 msまで徐々に深さを増やします。終端の110 msで揺れを収めます。

両シンガーで100＋150 msに分割した波形と途中再開が一致しました。末尾編集では主声全体を再合成し、下声を再利用しました。compact の追加試験で599、600、601 msの先頭480 msが一致しました。日本語の一例で、聴感、他言語、外部接続、変換、リアルタイムは未評価です。

<a id="en"></a>
## English

Use a new directory. Compare how “mi” settles into the next bend at the marked times. This option requires --curve-vibrato-entry. When the next curve starts at matching pitch on the same vowel, up to 140 ms from vibrato onset to the bend gives no motion. Depth increases progressively to full scale at 340 ms and fades over the final 110 ms.

Both profiles matched a 100 + 150 ms split and a checkpoint resume. The final edit rerendered the lead and reused the lower voice. The compact profile matched the first 480 ms across 599, 600 and 601 ms holds. Listening quality, languages beyond this Japanese example, external engines, conversion and real-time operation remain untested.

<a id="es"></a>
## Español

Usa una carpeta nueva. Compara cómo se atenúa el vibrato de «mi» antes de la curva. Esta opción requiere --curve-vibrato-entry. Si la curva siguiente comienza a la misma altura en la misma vocal, no hay vibrato cuando quedan hasta 140 ms desde su inicio previsto. La profundidad aumenta hasta 340 ms y se atenúa durante los últimos 110 ms.

Ambas voces coincidieron al dividir la nota en 100 + 150 ms y al reanudarla. La edición final regeneró la voz principal y reutilizó la grave. En compact coincidieron los primeros 480 ms de notas de 599, 600 y 601 ms. Quedan sin evaluar la naturalidad auditiva, otros idiomas aparte del japonés, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。对比标注时段内「み」的颤音如何收束并进入下一条曲线。此选项依赖 --curve-vibrato-entry。同一元音连接下一条曲线且音高匹配时，从颤音预定起点到曲线的时间不超过 140 毫秒则不产生颤音，随后逐渐加深，至 340 毫秒达到完整深度。最后 110 毫秒逐渐收束。

两位歌手均通过 100 + 150 毫秒分段和中途恢复的波形一致性检查。编辑末尾时重新合成整个主声部并复用低声部。compact 在 599、600 和 601 毫秒条件下的前 480 毫秒一致。此日语示例尚未评估自然听感、其他语言、外部引擎、格式转换和实时运行。
