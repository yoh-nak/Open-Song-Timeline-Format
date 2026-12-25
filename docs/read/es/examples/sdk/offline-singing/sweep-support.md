# 雨 → eau · offline-singing/0.2 · --sweep-level=supported

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/sweep-support.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/sweep-support.md) [![Español](../../../../../images/nav/lang-es.svg)](sweep-support.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/sweep-support.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/sweep-support.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host and test](../../../../../../examples/sdk/offline-singing/check_sweep_support.py) · [External excerpts](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_sweep_support.py support-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · A4 → E5
B−90 ms     B−70 ms          B−6 ms   B           B+10 ms           B+90 ms
| reference |                  | rise | first RMS | return to unity     |
                               drop from reference (dB)
                 B (frame)     extended /y o/     compact /i o/
100 BPM          203040        6.16 → 3.29         1.31 → 1.31
 90 BPM edit     203200        6.19 → 3.31         1.28 → 1.28
support-test/compare.html · Extended · lower / duet
~~~

## ja

[母音境界の音量補正](sweep-join.md#ja) の条件で `--sweep-level=supported` を選ぶと、5半音以上の上昇で両母音が各250 ms以上の場合に弱い声を支えます。直前の母音の最後の5 msが基準より2.5 dBを超えて下がった分を最大3 dB補い、90 msかけて戻します。表は次の母音の最初の10 msの音量低下です。

新しいエンジンIDと状態形式 `+sweep-join/2` では補正量を符号付き16ビットのリトルエンディアンで保存します。単位は0.01 dBで、負値が増幅です。再開データは再生成してください。従来の `joined` は変更ありません。外部の8区間、テンポ編集後の両声部とミックスは全曲合成と一致しました。Compactの比較区間は波形が同じなので、比較試聴にはExtendedの下声部とミックスを収録しました。聴感、言語別の明瞭度、実DAWとリアルタイムは未評価です。

## en

With the [joined prerequisites](sweep-join.md#en), `--sweep-level=supported` supports rises of at least five semitones between vowels lasting at least 250 ms each. For the last 5 ms of the outgoing vowel, restore up to 3 dB of loss beyond 2.5 dB, returning to unity over 90 ms. The table measures the first 10 ms of the incoming vowel.

Regenerate checkpoints for the new engine ID and `+sweep-join/2` state. Signed 16-bit little-endian cuts use 0.01 dB units, negative for gain. The original `joined` mode remains available. Eight external excerpts, edited stems and mix matched full renders. Compact was unchanged at the transition, so blind pairs use the Extended lower voice and mix. Listening, intelligibility, DAW and real-time use remain untested.

## es

Con los [mismos requisitos](sweep-join.md#es), `--sweep-level=supported` actúa en ascensos de cinco semitonos o más entre vocales de al menos 250 ms cada una. Si la caída en los últimos 5 ms supera 2,5 dB, recupera hasta 3 dB del exceso y vuelve a ganancia unidad en 90 ms. La tabla mide los primeros 10 ms de la vocal siguiente.

Regenere los puntos de control del nuevo ID y estado `+sweep-join/2`. La atenuación se guarda en 16 bits con signo, little-endian, en unidades de 0,01 dB. Los negativos amplifican. Se mantiene `joined`. Ocho fragmentos externos, las voces editadas y la mezcla coincidieron con la síntesis completa. Compact no cambió en la transición. La comparación usa la voz grave y la mezcla Extended. Faltan pruebas de escucha, inteligibilidad, DAW y tiempo real.

## zh

沿用[相同条件](sweep-join.md#zh)，`--sweep-level=supported` 用于两个元音各持续至少250 ms且上行至少五个半音的情况。前一元音末尾5 ms的降幅超过2.5 dB时，对超出部分最多补偿3 dB，在90 ms内恢复原增益。表中测量下一元音前10 ms的降幅。

新引擎ID和 `+sweep-join/2` 状态需重新生成检查点。衰减量为有符号16位小端整数，单位0.01 dB，负值表示放大。保留 `joined`。外部进程的8个片段、变速后的声部和混音均与完整合成一致。Compact在转换时保持不变，盲听采用Extended低声部和混音。尚未评估听感、语言清晰度、实际DAW及实时运行。
