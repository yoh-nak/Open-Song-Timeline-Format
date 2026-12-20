# OSTF 6.0.0 · offline-singing/0.2 · きみと、pasito a paso、きみと

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/chorus-inhale.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/chorus-inhale.md) [![Español](../../../../../images/nav/lang-es.svg)](chorus-inhale.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/chorus-inhale.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/chorus-inhale.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[弱声の息継ぎ / Soft passages / Pasajes suaves / 弱声换气](inhale-level.md)

[Host](../../../../../../examples/sdk/offline-singing/inhale_preview.py) · [Example](../../../../../../examples/sdk/offline-singing/check_chorus_inhale.py) · [Duet](staggered-inhale.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_chorus_inhale.py chorus-demo
~~~

~~~text
chorus.ostf → chorus.wav · PCM16 mono · 48000 Hz · [21600,197160)
breaths.json → voice.{lead,middle,lower}.wav · inhale only
voice      independent         ensemble           /kʲ/                final /o/
lead       [141000,150264)     [141000,147176)    [151800,154680)     182280
middle     [142200,150504)     [144968,150504)    [153000,155880)     182280
lower      [157080,162312)     [157080,162312)    [163800,166680)     182280
compare.wav · RMS matched · independent 3.6575 s | silence 0.5 s | ensemble 3.6575 s
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。比較音源の2.49秒と6.65秒付近で「き」の直前を聴き比べてください。前半は各声部が独立に息を吸い、後半は次の歌い出し順に吸気をずらします。どちらも他声部の子音を避けます。主声と中声の重なりは168 msから46 msに減り、下声は同じです。声部順を反転してもPCMは一致しました。中声の入りを15 ms遅らせると下声の吸気開始は157800に移り、差分合成は全合成と一致しました。日本語・スペイン語の合成例です。自然さの聴取評価、外部エンジン、形式変換、リアルタイム動作は未検証です。

<a id="en"></a>
## English

Choose a new output directory. Listen just before “ki” around 2.49 and 6.65 s. Both halves protect other parts’ consonants. Planning one gap per selected voice in entrance order reduced lead/middle overlap from 168 to 46 ms and left the lower intake unchanged. Reversing track order preserved PCM. Delaying the middle entrance by 15 ms moved the lower intake to frame 157800. Incremental and fresh mixes matched. This synthetic Japanese/Spanish example has no listening verdict or external engine, conversion or real-time validation.

<a id="es"></a>
## Español

Elige una carpeta nueva. Escucha antes de «ki» cerca de 2,49 y 6,65 s. Ambas versiones protegen las consonantes de las otras voces. Al coordinar las respiraciones por orden de entrada, la superposición entre la voz principal y la intermedia bajó de 168 a 46 ms. La grave no cambió. Invertir las pistas conservó el PCM. Al retrasar la entrada intermedia 15 ms, la inhalación grave pasó al cuadro 157800. Las mezclas incremental y completa coincidieron. En este ejemplo sintético en japonés y español quedan sin evaluar la naturalidad auditiva, los motores externos, la conversión y el tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。对比约 2.49 秒和 6.65 秒处「き」之前的吸气声。两段都避开其他声部的辅音。后半段按进入顺序协调吸气，主声部与中声部的重叠从 168 毫秒减至 46 毫秒，低声部不变。颠倒音轨顺序后 PCM 一致。中声部推迟 15 毫秒进入时，低声部吸气起点移至第 157800 帧，增量与完整合成的混音一致。此日语和西班牙语合成示例尚未评估听感自然度、外部引擎、格式转换或实时运行。
