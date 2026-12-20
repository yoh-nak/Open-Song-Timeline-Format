# OSTF 6.0.0 · offline-singing/0.2 · --glottal --soft-voice AMOUNT

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/soft-voice.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/soft-voice.md) [![Español](../../../../../images/nav/lang-es.svg)](soft-voice.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/soft-voice.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/soft-voice.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[伸ばした母音の強弱 / Sustained vowels / Vocales sostenidas / 长元音的强弱](swell-voice.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_soft_voice.py) · [Breathing](inhale-level.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_soft_voice.py soft-demo
~~~

~~~text
reprise.ostf · きみと、pasito a paso、きみと · 48 kHz mono PCM16
lead.wav / lower.wav / duet.wav · RMS matched
0 s                3.6575 s      4.1575 s              7.815 s
| amount 0         | silence     | amount 1            |

Δ 10 log10(Σ power H5…12 / Σ power H1…4) · 12 × 80 ms per voice
                       0          0.5           1       max |Δ pitch| at 1
lead  · compact     0 dB      −2.88 dB     −6.21 dB        0.185 cent
lower · extended    0 dB      −3.27 dB     −5.78 dB        0.238 cent
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。lead.wav の前半と後半で「きみと」の母音を聴き比べてください。設定は声部ごとに固定し、0（既定）から1まで指定できます。0以外は --glottal が必要です。声門の閉鎖にかける時間を延ばし、母音の両端で20 msかけて効果を出し入れします。つながった保持音では両端の処理を共有します。

日西混在の二声で各母音中央の80 msを測定しました。24区間すべてで倍音比が段階的に低下しました。設定を変えると再合成し、主声編集時は差分合成と全合成が一致しました。自然さの聴取評価、他言語、外部エンジン、変換、リアルタイムは未検証です。

<a id="en"></a>
## English

Choose a new directory. Compare “kimi to” in both halves of lead.wav. The amount is fixed per voice from 0 (default) to 1. Nonzero values require --glottal. Longer pulse closure fades in and out over 20 ms at vowel edges. Joined holds share these ramps.

The harmonic ratio fell at both steps in all 24 central 80 ms vowel windows of the Japanese/Spanish duet. Changing the setting triggered fresh synthesis. Incremental and fresh renders matched after a lead edit. Listening quality, other languages, external engines, conversion and real-time operation remain untested.

<a id="es"></a>
## Español

Elige una carpeta nueva. Compara «kimi to» en ambas mitades de lead.wav. El valor se fija por voz entre 0 (predeterminado) y 1. Si es distinto de cero, requiere --glottal. El cierre más lento se introduce y retira en 20 ms en los extremos de la vocal. Las notas sostenidas enlazadas comparten estas transiciones.

La relación de armónicos bajó en ambos pasos en las 24 ventanas centrales de 80 ms del dúo japonés y español. El cambio de ajuste provocó una síntesis completa. Tras editar la voz principal, coincidieron las versiones incremental y completa. Quedan sin evaluar la naturalidad auditiva, otros idiomas, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。对比 lead.wav 前后两段的「きみと」。每个声部的参数固定在 0（默认）至 1 之间，非零值需要 --glottal。延长声门闭合过程，在元音两端各用 20 毫秒渐入和渐出。连续保持的长音共用过渡段。

日语和西班牙语二重唱的 24 个元音中心窗口各长 80 毫秒，谐波比均随两次调节逐步降低。更改参数后重新合成，编辑主声部后增量与完整合成一致。尚未评估自然听感、其他语言、外部引擎、格式转换和实时运行。
