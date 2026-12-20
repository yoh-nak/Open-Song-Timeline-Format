# OSTF 6.0.0 · offline-singing/0.2 · --breath-tail

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/breath-tail.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/breath-tail.md) [![Español](../../../../../images/nav/lang-es.svg)](breath-tail.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/breath-tail.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/breath-tail.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_breath_tail.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Input](phrase-v2.md) · [Final vibrato](smooth-cadence.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_phrase_v2.py lines-demo
python examples/sdk/offline-singing/check_breath_tail.py lines-demo breath-demo
~~~

~~~text
breath-demo/slow/lead.wav    --phrase-v2 → 0.5 s → --phrase-v2 --breath-tail
breath-demo/slow/duet.wav    RMS matched, 48 kHz mono
breath-demo/slow-swap/duet.wav    singers exchanged

slow / lead /a/  (dBFS)       10 ms windows before rest
                   −60     −50     −40     −30     −20     −10    0 ms
off                 −21.8   −22.9   −23.5   −24.6   −27.1   −37.5 | silence
on                  −21.9   −23.5   −25.1   −27.6   −30.4   −37.2 | silence
~~~

| Folder | Voice | /a/ Δ dB | /e/ Δ dB |
|---|---|---:|---:|
| slow | lead | 10.44 → 6.74 | 11.39 → 7.36 |
| slow | lower | 9.74 → 6.01 | 9.27 → 5.85 |
| slow-swap | lead | 9.77 → 6.97 | 10.18 → 6.03 |
| slow-swap | lower | 10.37 → 6.03 | 9.90 → 5.85 |

`--breath-tail` · requires `--gradual-release --soft-ending` and their prerequisites · `breathTail` · `-breathtail/1`

<a id="ja"></a>
## 日本語

長い母音を伸ばしてから休むときの任意の処理です。ノート末尾で休符に入る単独の母音で、ピッチカーブがなく450ミリ秒を超える場合、長さと休符に応じて最後の60ミリ秒以内で周期音を徐々に弱めます。最後の減衰中に息の成分を残します。曲末、休符、出力の長さは変えません。

表は休符直前の10ミリ秒ずつの2区間で測った RMS の落差です。遅い設定で声帯パルスの位相は一致し、最後の10ミリ秒の息の励振エネルギーは増えました。聴感は未評価です。

<a id="en"></a>
## English

Optional release for a single sustained vowel ending on its note before a rest, without a pitch curve. Above 450 ms, vowel duration and gap length control how much periodic drive recedes over the last 60 ms. Airflow persists through the final fade. The terminal note, rests and output length stay unchanged.

The table compares the RMS drop across the last two 10 ms windows before each rest. In the slower cases, glottal phase matched and breath excitation energy increased in the final 10 ms. Listening is pending.

<a id="es"></a>
## Español

Opción para una vocal sostenida sin curva de altura que termina con su nota antes de una pausa. Por encima de 450 ms, la duración de la vocal y la pausa regulan la reducción de la excitación periódica en los últimos 60 ms. Se mantiene el aire durante la atenuación final. La última nota, las pausas y la longitud de salida se conservan.

La tabla compara la caída RMS entre las dos últimas ventanas de 10 ms. En las versiones lentas se mantuvo la fase glótica y aumentó la energía de excitación del aire durante los últimos 10 ms. Falta la escucha.

<a id="zh"></a>
## 简体中文

此选项用于与音符同时结束、后接休止且没有音高曲线的单个长元音。时长超过 450 毫秒时，根据元音和休止长度，在最后 60 毫秒内逐渐减弱周期激励，并在末尾衰减时保留气声。末音、休止和输出长度不变。

表中比较休止前最后两个 10 毫秒窗口的 RMS 降幅。慢速版本的声门脉冲相位保持一致，最后 10 毫秒的气声激励能量增加。听感尚未评估。
