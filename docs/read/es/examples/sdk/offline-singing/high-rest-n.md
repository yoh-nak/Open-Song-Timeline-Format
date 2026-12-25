# /ne/ · /no/ · offline-singing/0.2 · --high-rest-n

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/high-rest-n.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/high-rest-n.md) [![Español](../../../../../images/nav/lang-es.svg)](high-rest-n.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/high-rest-n.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/high-rest-n.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_high_rest_n.py) · [Opening](rest-n-opening.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_high_rest_n.py high
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 120 → 60 BPM · MIDI 84
100 ms rest | /n/ 75 ms          | /e/ or /o/
            39600                43200 frames
                20–30 ms RMS         50–100 ms RMS
                off → on (dBFS)      |Δ| dB       max 4 ms rise (8 ms RMS), dB
compact  ne     -32.20 → -24.77      0.0025       3.126 → 1.410
extended ne     -32.38 → -24.77      0.0032       2.349 → 0.783
compact  no     -33.64 → -24.77      0.0024       2.953 → 1.604
extended no     -33.74 → -24.77      0.0030       2.455 → 1.465

--high-rest-n + --rest-n-opening --nasal-register --n-fundamental
high/e/compare.html · high/o/compare.html
~~~

## ja

参照CLIの上記設定と前提オプションを併用すると、休符明けに同じノートの /e/ または /o/ に先行する /n/ の共鳴を補えます。ピッチカーブがなく、基本周波数が820～1460 Hzの範囲が対象です。エンジンIDが変わるので再合成してください。

「めね」「もの」で休符を100 msから725 msに変更。途中合成48区間と下声を再利用した編集は通し合成と一致しました。母音の波形には差があります。上記HTMLで音量を揃えた比較ができます。聴感、実DAW、リアルタイムは未評価です。

## en

Use the flags above with their prerequisites in the reference CLI. This supports the resonance of a pre-note /n/ after silence before /e/ or /o/ on the same note, without an explicit pitch curve, within 820–1460 Hz. Render again under the new engine ID.

Japanese me ne and mo no, rest changed from 100 to 725 ms. All 48 excerpts and edits reusing the lower voice matched fresh renders. Vowel samples differ between settings. Use the HTML files for level-matched comparisons. Listening, DAW and real-time performance remain untested.

## es

En la CLI de referencia, las opciones indicadas y sus requisitos refuerzan la resonancia de /n/ tras una pausa antes de /e/ u /o/ en la misma nota, sin curva de tono explícita, entre 820 y 1460 Hz. Vuelva a sintetizar con el nuevo ID del motor.

En japonés, me ne y mo no, pausa de 100 a 725 ms. Los 48 fragmentos y las ediciones que reutilizan la voz inferior coincidieron con la síntesis completa. Las muestras de las vocales cambian. Los archivos HTML permiten comparar a igual volumen. Sin evaluación auditiva, en DAW ni en tiempo real.

## zh

在参考 CLI 中启用上述选项及其前置选项，可增强休止后同一音符内先于 /e/ 或 /o/ 的 /n/ 的共鸣。适用于无显式音高曲线、基频在 820 至 1460 Hz 之间的情况。引擎 ID 已改变，请重新合成。

日语「めね」「もの」的休止从 100 ms 改为 725 ms。48 个片段和复用低声部的编辑结果均与完整合成一致。两种设置下的元音波形有差异。可通过上述 HTML 等响度比较。尚未进行听感、实际 DAW 或实时测试。
