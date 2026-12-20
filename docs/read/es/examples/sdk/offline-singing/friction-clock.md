# Offline singing 0.2 · --glottal --friction-clock

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/friction-clock.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/friction-clock.md) [![Español](../../../../../images/nav/lang-es.svg)](friction-clock.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/friction-clock.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/friction-clock.md)

[Español](#es)


[「ばだが」の反復 / Voiced stops / Oclusivas sonoras / 浊塞音](voiced-stop-clock.md)

[「ぱたか」の反復 / Repeated stops / Oclusivas repetidas / 重复塞音](stop-clock.md)

[「ち」「つ」の反復 / Repeated affricates / Africadas repetidas / 重复塞擦音](affricate-clock.md)

[「し」の反復 / Repeated し / Repetición de し / 重复的 し](sh-clock.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_friction_clock.py) · [z / n / m](voiced-smooth.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「かぜのむき」の wind.ostf から主旋律の実効値をそろえた shared.wav と separate.wav を作ります。後者では s と z の摩擦音を声部とフレーム位置で決め、声帯の乱数と分けます。冒頭の k の破裂音と息も変わります。二声は separate/mix.wav です。

下図は別の一定音程の試験です。母音開始を固定し、子音を5,999から6,000フレームに延ばしたときの波形差を示します。子音中央の20 msと母音開始後200〜300 msを測りました。ゼロは測定窓内の一致を示します。自然さは未試聴です。

<a id="en"></a>
## English

Compare the RMS-matched leads shared.wav and separate.wav from wind.ostf (かぜのむき). The latter derives s and z friction from voice and frame position independently of glottal noise. The initial k burst and airflow also change. Hear both parts in separate/mix.wav.

A separate constant-pitch test extends the consonant from 5,999 to 6,000 frames with vowel onset fixed. The figure shows RMS differences over 20 ms within the consonant and 200–300 ms into the vowel. Zero means identical samples in that window. Listening quality remains unassessed.

<a id="es"></a>
## Español

Compare las voces de shared.wav y separate.wav de wind.ostf (かぜのむき), con igual nivel RMS. La segunda genera la fricción de s y z según la voz y la posición de la muestra, independientemente del ruido glótico. También cambian la explosión y el soplo de la k inicial. La mezcla está en separate/mix.wav.

Otra prueba a tono constante alarga la consonante de 5.999 a 6.000 muestras sin mover la vocal. Se mide la diferencia RMS durante 20 ms de la consonante y entre 200 y 300 ms de la vocal. Cero indica muestras idénticas en esa ventana. No se ha evaluado la naturalidad percibida.

<a id="zh"></a>
## 简体中文

请对比 wind.ostf「かぜのむき」生成的 shared.wav 和 separate.wav，主旋律均方根电平一致。后者按声部和帧位置生成 s 和 z 的摩擦音，与声门噪声相互独立。开头 k 的爆破声和气流声也会变化。双声部混音为 separate/mix.wav。

另一项固定音高测试保持元音起点不变，将辅音从 5,999 帧延长至 6,000 帧。下图显示辅音中间 20 毫秒及元音开始后 200–300 毫秒内波形差的均方根值。零表示该窗口内的样本完全一致。尚未评估听感自然度。

### 48 kHz · PCM16 RMS Δ · shared → separate

```text
          −75 … −55 ms          +200 … +300 ms
s        2852.86 → 0.00           38.27 → 0.00
z        1924.49 → 0.19           38.19 → 0.00
```

### PowerShell · wind.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_friction_clock.py $r
```
