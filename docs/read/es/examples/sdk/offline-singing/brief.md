# offline-singing/0.2 · parallel_vowels.py --brief

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/brief.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/brief.md) [![Español](../../../../../images/nav/lang-es.svg)](brief.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/brief.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/brief.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Process](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_brief_vowels.py) · [DSP](../../../../../../examples/sdk/offline-singing/continuous.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_brief_vowels.py" brief-test
python -B -X utf8 "$d/negotiate.py" --strict --ipa-map brief-test/map.json --mix brief-test/short.ostf compact-test python "$d/parallel_vowels.py" --singer compact --brief
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz mono PCM16 · lookahead 2304 · tail 480
formants-{compact,extended}-parallel-brief/1
formant-state-le/1+vowel-blend/1+short-vowels/1
MIDI 59 · ai ia ei ie ou uo ae io × 2 singers × 6 lengths
gate (ms)    mean reversal (dB)       max with --brief (dB)
 60             0.540 → 0.286               0.992
 72             0.583 → 0.002               0.030
 84             0.614 → 0.000               0.000
 95             0.532 → 0.001               0.015
 96             0.000 → 0.000               0.000  identical PCM
160             0.000 → 0.000               0.000  identical PCM
brief-test/short.ostf · 100 → 125 BPM · extended lead + compact lower
original.wav / brief.wav · 16770 frames · RMS 2047.996 / 2048.002
~~~

## ja

[速いフレーズ](rapid.md#ja)

[母音の並列処理](parallel.md#ja)に --brief を付けると、短い母音で混合の割合と長さを段階的に変えます。既定の処理は同じです。再開状態は別管理とし、compact は生成した置換表を確認して指定します。

表は内部の合成処理を直接測った値です。境界の48ミリ秒前から12ミリ秒後までを12ミリ秒ずつ区切り、実効値のdB変化のうち全体の増減と逆向きに動いた量を合計しました。別途、2声のスコアを外部プロセスで合成し、両方式で下声の編集後に7200フレーム目から再開して全体合成とPCMが一致しました。60ミリ秒では揺れが残ります。聴感、言語別の明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Fast phrases](rapid.md#en)

Add --brief to the [parallel filters](parallel.md#en) to grade the blend amount and duration on short vowels. Defaults are unchanged. Keep resume states separate and review the generated mapping for compact.

The table probes DSP directly. Sum the dB movement opposite to the net change across five 12 ms RMS windows from −48 to +12 ms. In a separate two-voice subprocess test both modes resumed a lower part edit at frame 7200 and matched full PCM. Reversals remain at 60 ms. Listening, language intelligibility, DAWs and real-time use remain untested.

## es

[Frases rápidas](rapid.md#es)

Añada --brief a los [filtros paralelos](parallel.md#es) para graduar la mezcla y su duración en vocales cortas. El modo predeterminado se conserva. Separe los estados de reanudación y revise el mapa generado para compact.

La tabla mide el DSP directamente. Se suman los cambios en dB opuestos a la variación neta en cinco ventanas RMS de 12 ms entre −48 y +12 ms. En otra prueba de dos voces por proceso externo, ambos modos retomaron la edición inferior en el fotograma 7200 y coincidieron con el PCM completo. Quedan inversiones a 60 ms. Sin evaluar escucha, inteligibilidad por idioma, DAW ni tiempo real.

## zh

[快速乐句](rapid.md#zh)

为[并行滤波器](parallel.md#zh)添加 --brief，按短元音长度渐变混合量和持续时间。默认处理不变。恢复状态需分开管理，使用 compact 前请核对生成的映射表。

表中直接测试合成处理。在边界前48毫秒至后12毫秒的五个12毫秒窗口中，累计与整体变化相反的 RMS 分贝变化。另用外部进程合成双声部，两种模式编辑下声部后均从第7200帧恢复，PCM 与完整合成一致。60毫秒时仍有波动。尚未评估听感、各语言清晰度、实际 DAW 和实时运行。
