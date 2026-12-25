# offline-singing/0.2 · paired_mix.py --local

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/local-deess.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/local-deess.md) [![Español](../../../../../images/nav/lang-es.svg)](local-deess.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/local-deess.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/local-deess.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](../../../../../../examples/sdk/offline-singing/paired_s.py) · [Mixer](../../../../../../examples/sdk/offline-singing/paired_mix.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_local_deess.py) · [Clock and spectrum](../../../../../../examples/sdk/offline-singing/check_paired_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/paired_s.py" duet
python -B -X utf8 "$d/paired_mix.py" duet
python -B -X utf8 "$d/check_paired_s.py" duet
python -B -X utf8 "$d/paired_mix.py" duet --local
python -B -X utf8 "$d/check_local_deess.py" duet
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48 kHz mono s16
duet/local/extended-compact/{before.wav,after.wav}  RMS 2048 ±0.1
mix.wav  [28800,191280)   100 → 80 BPM @ 100800
placement.json  sibilantDetector = local-peak-v1
6 kHz × 2   peak 108…269 step 1    max |Δ peak|   fixed 40 → local 1
4 casts × 4 overlaps × 3 windows (20 ms, offsets −5/0/+5 ms)
4–10 kHz    raw +1.867…+3.351 dB    local +0.340…+1.437 dB
~~~

## ja

[二声の接続](cross-s.md#ja)

[従来方式](paired-s.md#ja)は既定のままです。二声の IPA /s/ が重なる途中で片方が弱まる場合に --local を使います。17タップの高域残差を前後192フレームで測り、強い側のRMSが64から128の間で補正を徐々に有効にします。係数を前後96フレームで平均し、12 ms以下は通過、24 msで通常の深さに達します。amount は実際に適用した係数の最大値です。

表の基準はミックスゲイン適用後の強い側の帯域エネルギーです。重なり外のPCMと差分・全体合成の一致は mix.wav で確認し、試聴用の2本だけ全体音量を合わせました。4組は摩擦音の生成方式を共有します。聴感、言語別の明瞭度、実機DAW、リアルタイム動作は未評価です。

## en

[Routed duet](cross-s.md#en)

The [fixed mode](paired-s.md#en) remains the default. Use --local when one singer fades during overlapping IPA /s/. Measure the 17-tap high-band residual within ±192 frames. Fade in control as the stronger RMS rises from 64 to 128 and average coefficients over ±96 frames. Bypass up to 12 ms and reach normal depth at 24 ms. The amount field reports peak applied depth.

The reference is the stronger band energy at mix gain. The raw mix.wav check covers unchanged samples outside intersections and identical partial and full renders. Only the listening pair uses whole-file RMS matching. Four casts share one friction design. Listening, language intelligibility, DAW and real-time operation remain untested.

## es

[Dúo por rutas](cross-s.md#es)

El [modo fijo](paired-s.md#es) sigue por defecto. Use --local si una voz se debilita durante el solapamiento de /s/ en IPA. Se mide el residuo agudo del filtro de 17 coeficientes en ±192 cuadros. La corrección entra gradualmente entre 64 y 128 de RMS de la voz más fuerte y se promedia en ±96 cuadros. Hasta 12 ms se omite y a 24 ms alcanza la profundidad normal. El campo amount indica el máximo aplicado.

La referencia es la mayor energía de banda con la ganancia de mezcla. En mix.wav coinciden las síntesis parcial y completa y se conserva el exterior de los cruces. Solo el par de escucha iguala el RMS global. Las cuatro combinaciones comparten el generador de fricción. Sin evaluar escucha, inteligibilidad por idioma, DAW ni tiempo real.

## zh

[双声部路由](cross-s.md#zh)

默认保留[固定模式](paired-s.md#zh)。当一个声部在 IPA /s/ 重叠期间减弱时，可用 --local。在前后各192帧内测量17抽头滤波器的高频残差。较强声部的 RMS 从64增至128时逐渐启用衰减，在前后各96帧内平均系数。重叠不超过12毫秒时跳过，24毫秒达到正常深度。amount 表示实际应用的最大系数。

以施加混音增益后较大的频带能量为基准。mix.wav 的重叠区外采样不变，局部与完整合成一致。仅试听对照文件匹配全局 RMS。四种组合共用摩擦音生成方式。尚未评估听感、各语言清晰度、真实 DAW 或实时运行。
