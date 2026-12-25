# sí 雨 y · offline-singing/0.2 · --brief-light

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/brief-light.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/brief-light.md) [![Español](../../../../../images/nav/lang-es.svg)](brief-light.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/brief-light.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/brief-light.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score generator](../../../../../../examples/sdk/offline-singing/check_reattack_core.py) · [Chain test](../../../../../../examples/sdk/offline-singing/check_light_chain.py) · [Scope test](../../../../../../examples/sdk/offline-singing/check_light_chain_scope.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_light_chain.py chain-test
python -B -X utf8 examples/sdk/offline-singing/check_light_chain_scope.py chain-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 120 → 60 BPM
frame      108000       111600         114600        118800
MIDI       | 75         | 68           | 75          |
           | i          | y (62.5 ms)  | i           |
5 ms boundary RMS dip vs mean of adjacent 10 ms levels (dB)
                       left             right
extended /i y i/       5.18 → 3.82      6.09 → 4.69
compact  /i i i/       7.19 → 5.79      5.49 → 4.10
chain-test/compare.html
~~~

## ja

短い母音を続けて歌うとき、[軽い歌い直し](light-reattack.md#ja) と `--brief-reattack` に `--brief-light` を加えて再合成します。指定した境目の両側で短い方の長さを使い、50～100 msの範囲で下げ幅を調整します。100 ms以上では従来の深さです。既定では無効です。

上の比較は左右とも軽い設定です。中央の母音の真ん中の3分の1と発振周波数は同一でした。途中再開6件と末音をMIDI 74に編集した差分合成が通し合成と一致しました。下声は再利用しました。別の合成リクエストで左右の個別指定と7種類の長さを試験しました。上記HTMLで主旋律を比較できます。指定IPAのみの試験で、聴感、実DAW、リアルタイムは未評価です。

## en

Add `--brief-light` to [light reattack](light-reattack.md#en) and `--brief-reattack`, then render again. At selected boundaries the shorter adjacent vowel sets the depth between 50 and 100 ms. At 100 ms or longer the original depth remains. Off by default.

Both boundaries use light reattacks above. The middle third of the central vowel and oscillator frequencies stayed identical. Six resumed renders and partial edits changing the last note to MIDI 74 matched fresh renders with the lower stem reused for edits. Separate renderer probes tested individual selection and seven durations. HTML compares matched leads. Only authored IPA was tested. Listening, DAW and real-time use are unverified.

## es

Añada `--brief-light` a la [rearticulación suave](light-reattack.md#es) y a `--brief-reattack` y vuelva a sintetizar. En los límites elegidos, la vocal más corta determina la profundidad entre 50 y 100 ms. Desde 100 ms se conserva la profundidad anterior. Desactivado por defecto.

Ambos límites usan rearticulación suave. Se conservaron el tercio central de la vocal intermedia y las frecuencias del oscilador. Seis reanudaciones y las ediciones parciales de la última nota a MIDI 74 coincidieron con la síntesis completa. Se reutilizó la voz inferior. Se probó cada límite por separado y siete duraciones. HTML con voces principales niveladas. Solo IPA indicado. Sin evaluación auditiva, en DAW ni en tiempo real.

## zh

在[轻柔起音](light-reattack.md#zh)和 `--brief-reattack` 基础上添加 `--brief-light` 并重新合成。指定边界两侧较短的元音决定 50 至 100 ms 范围内的衰减深度。达到 100 ms 时保持原有深度。默认关闭。

上表两处边界均使用轻柔起音。中间元音中央三分之一的波形及振荡器频率保持一致。6 次恢复合成以及末音改为 MIDI 74 后复用低声部的局部合成都与完整合成一致。另测两侧单独指定及 7 种时长。HTML 提供主旋律等响度比较。仅验证指定 IPA，尚未评估听感、实际 DAW 或实时运行。
