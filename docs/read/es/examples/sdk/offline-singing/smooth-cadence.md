# OSTF 6.0.0 · offline-singing/0.2 · --smooth-cadence

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/smooth-cadence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/smooth-cadence.md) [![Español](../../../../../images/nav/lang-es.svg)](smooth-cadence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/smooth-cadence.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/smooth-cadence.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_smooth_cadence.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Input](breath-tail.md) · [High vowel endings](close-tail.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_phrase_v2.py lines-demo
python examples/sdk/offline-singing/check_breath_tail.py lines-demo breath-demo
python examples/sdk/offline-singing/check_smooth_cadence.py breath-demo cadence-demo
~~~

~~~text
cadence-demo/slow/lead.wav      off → 0.5 s → on (RMS matched)
cadence-demo/slow/duet.wav     mi mano、さよなら … /a/
cadence-demo/authored.ostf     lead pitch curve 0 → −35 → +15 cents

slow lead /a/   30 ms PCM windows · estimated cents relative to D4
start (ms)      −125      −90      −60      −42
off             +21.6     +2.9     −5.2     −3.4
on               −6.1    −14.9    −20.0    −22.2
~~~

`--phrase-v2 --breath-tail` → add `--smooth-cadence` · `smoothCadence` · `-smoothcadence/1`
Requires `--vibrato --phrase-dynamics` · incompatible with `--vibrato-join`

<a id="ja"></a>
## 日本語

曲末の独立した母音で、ノート全体を占め、ピッチカーブがない場合に使います。母音が400ミリ秒を超えるとビブラートを徐々に深くし、600ミリ秒以上で通常の深さに達します。終わりの約220ミリ秒で揺れを弱め、最後の180ミリ秒で最大24セント下げます。これは作例の調整値です。

表は母音の終端から逆算した測定開始時刻です。8声部で4区間の推定音程が順に下降しました。400・600ミリ秒の境界は合成器内で長さを1フレームずつ変えて検証しました。ピッチカーブを追加した主声部は処理の有無で同じ波形です。自然さは未評価です。

<a id="en"></a>
## English

Use on a separate terminal vowel spanning its entire note without an authored pitch curve. Vibrato depth grows with vowel duration from 400 to 600 ms. The example retires vibrato over at least the last 220 ms and lowers pitch by up to 24 cents over the last 180 ms.

Window starts are relative to the vowel end. PCM estimates fell across all four windows on eight stems. Renderer-only tests varied duration by one frame around 400 and 600 ms. An authored final bend produced identical lead PCM with the option on and off. Listening is pending.

<a id="es"></a>
## Español

Para una vocal final independiente que ocupa toda la nota sin curva de altura escrita. La profundidad del vibrato aumenta con la duración entre 400 y 600 ms. El ejemplo reduce el vibrato durante al menos los últimos 220 ms y baja hasta 24 cents en los últimos 180 ms.

Los tiempos indican el inicio de cada ventana respecto al final de la vocal. En ocho pistas la altura estimada en el PCM descendió en las cuatro ventanas. Se varió la duración un fotograma de audio alrededor de 400 y 600 ms en el sintetizador. Con una curva escrita en la última nota principal, el PCM fue idéntico con y sin el ajuste. Falta la escucha.

<a id="zh"></a>
## 简体中文

适用于占满整个音符且没有指定音高曲线的独立末尾元音。元音时长从 400 增至 600 毫秒时，颤音深度逐渐增加。本例至少在最后 220 毫秒内减弱颤音，并在最后 180 毫秒内最多下降 24 音分。

表中起始时刻相对于元音终点。八条声部的 PCM 音高估计值在四个窗口内依次下降。合成器测试在 400 和 600 毫秒边界前后各改变一帧。为主声部末音添加音高曲线后，开关此选项所得 PCM 完全相同。听感尚未评估。
