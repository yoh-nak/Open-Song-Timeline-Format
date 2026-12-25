# 25–70 ms · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/short-tail.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/short-tail.md) [![Español](../../../../../images/nav/lang-es.svg)](short-tail.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/short-tail.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/short-tail.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_short_tail.py) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [CV](short-cv.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_short_tail.py build/short-tail24
python -X utf8 examples/sdk/singing/preview.py build/tail-take --score build/short-tail24/blue.ostf --tracks lead --independent-attacks --frames 0 21000
```

```text
blue.ostf    あ     お     い     そ     ら     の     し     た
frame        0     2625   5250   7875   10500  13125  15750  18375

/ta/ · MIDI 48 · RMS [end − 288, end)
gate (ms)   fade (frames)     warm              bright
25          288 → 150         4501 → 5238       3971 → 4607
31.25       288 → 187         3898 → 4975       3454 → 4411
40          288 → 240         4385 → 4885       3885 → 4331
48          288 → 288         4525 → 4525       3994 → 3994
70          288 → 288         4151 → 4151       3685 → 3685
```

Windows x64 · CPython 3.12.14 · mono PCM16 · 0.875 s · RMS 3000

## en

Compare warm-before.wav and warm.wav or the bright pair. The CLI emits the unnormalized interval. The table uses separate raw /ta/ probes. Fade length is one quarter of the gate rounded down, up to 12 ms. Explicit pre-roll is excluded. A linked vowel fades only at the end. Equal-pitch subdivisions of the same vowel share its duration.

For 10 vowels at MIDI 36, 60 and 84 in two timbres, all 60 final samples were zero. The largest last step was two PCM units. The split sustain matched the unsplit waveform. Checked rests, partial renders, an edit and an explicitly timed vowel ending early. Listening and DAW use remain untested.

## ja

「青い空の下」の warm-before.wav と warm.wav、または bright の組を比較できます。CLI例は音量補正前の同一区間を出力します。表は別途合成した「た」の末尾12ミリ秒の実効値です。減衰時間は音符長の4分の1をフレーム単位で切り捨て、最長12ミリ秒とします。時刻指定した母音は前の子音を含めず、実際の発音終了位置までの長さを使います。連結中は途中で減衰させません。同じ音高の同じ母音を分割した場合は長さを合算します。

10母音、MIDI 36・60・84、2声質の計60例で、最後のサンプルはすべてゼロ、直前からの変化は最大2でした。持続音の分割前後で波形が一致しました。休符、部分合成、編集、時刻指定した母音の早い終了も確認しました。試聴と実DAWは未検証です。

## es

Compare warm-before.wav con warm.wav o el par bright. La CLI genera el tramo sin normalizar. La tabla usa pruebas independientes de /ta/ sin normalizar. El fundido dura un cuarto de la nota, redondeado hacia abajo, hasta 12 ms. Con tiempos explícitos solo cuenta la vocal. El fundido se aplica al final del enlace. Las divisiones de una misma vocal a igual altura comparten su duración.

Las 60 pruebas de diez vocales en MIDI 36, 60 y 84 con dos timbres terminaron en cero. El salto final máximo fue de dos unidades PCM. La onda sostenida coincidió antes y después de dividir la nota. Se comprobaron pausas, intervalos, edición y final anticipado. Sin escucha ni DAW.

## zh

比较 warm-before.wav 和 warm.wav 或 bright 组。命令行示例输出相同区间的未归一化音频。表格为另行合成的 /ta/ 末尾 12 毫秒的原始均方根。淡出时长取音符长度的四分之一，按帧向下取整，最长 12 毫秒。显式定时时仅计算实际元音时长。连音仅在最后淡出，同音高同元音的拆分音符合并计算。

十个元音、MIDI 36、60、84 和两种音色共 60 例的末尾采样均为零，最后一步变化最多两个 PCM 单位。持续音拆分前后的波形一致。已验证休止、区间合成、编辑和提前结束的定时元音。未试听或验证实际 DAW。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
