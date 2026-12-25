# /ne/ · /no/ · offline-singing/0.2 · --rest-n-opening

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rest-n-opening.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rest-n-opening.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-n-opening.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rest-n-opening.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rest-n-opening.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_rest_n_opening.py) · [Vowel entry](rest-air-span.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_rest_n_opening.py nasal
~~~

~~~text
48 kHz     100 ms silence | /n/ 75 ms                | /e/ or /o/
frame                     39600       41040          43200
                                      ← 45 ms blend →
Maximum RMS rise in 4 ms (8 ms windows at 1 ms steps), dB
                 /ne/              /no/
                 off → on          off → on
compact          0.916 → 0.817     1.131 → 0.930
extended         1.022 → 0.837     1.155 → 0.904
~~~

## ja

[高音の /n/](high-rest-n.md#ja)

参照CLIで `--rest-entry --nasal-n --oral-opening --mid-front-opening` と各前提設定に `--rest-n-opening` を追加します。同じ歌詞内でノートに先行する /n/ が /e/ または /o/ に移る時間を、休符の長さに応じて最長46 msまで延ばします。延長時は鼻音の頭を30 ms以上残します。曲頭も長い休符後と同じ扱いです。エンジンIDが変わるため再合成してください。

Windows x64、CPython 3.12.14。「めね」「もの」の2音色で100 msと725 msの休符を試験。途中合成48区間と下声を再利用した編集が通し合成と一致。休符なし、20 msの休符、50 msと64 msの鼻音は合成リクエストで従来のPCMと一致しました。`nasal/e/compare.html` と `nasal/o/compare.html` で音量を揃えて比較できます。合成リクエストで音高を変えた24条件のうち23条件で最大上昇幅が縮小し、Extendedの「ね」のMIDI 60では約0.006 dB増加しました。聴感、実DAW、リアルタイムは未評価です。

## en

[High /n/](high-rest-n.md#en)

Add `--rest-n-opening` to `--rest-entry --nasal-n --oral-opening --mid-front-opening` and their prerequisites in the reference CLI. A pre-note /n/ opening into /e/ or /o/ in the same lyric unit can use up to 46 ms according to the pause. Extensions preserve at least 30 ms of nasal closure. Song start counts as a full rest. Render again for the new engine ID.

Windows x64, CPython 3.12.14. Two profiles, Japanese /me ne/ and /mo no/, 100 and 725 ms rests. All 48 excerpts and edits reusing the lower stem matched full renders. Renderer controls preserved legacy PCM for zero and 20 ms gaps and 50 and 64 ms nasals. Level-matched pairs in `nasal/e/compare.html` and `nasal/o/compare.html`. In 24 renderer pitch probes, maximum rise decreased in 23 and increased by about 0.006 dB for Extended /ne/ at MIDI 60. Listening, DAW and real-time use untested.

## es

[/n/ aguda](high-rest-n.md#es)

Añada `--rest-n-opening` a `--rest-entry --nasal-n --oral-opening --mid-front-opening` y sus requisitos en la CLI de referencia. La transición de /n/ anticipada a /e/ u /o/ en la misma unidad puede durar hasta 46 ms según la pausa. La extensión conserva al menos 30 ms de cierre nasal. El inicio equivale a una pausa larga. Vuelva a sintetizar con el nuevo identificador del motor.

Windows x64, CPython 3.12.14. Dos perfiles, /me ne/ y /mo no/ en japonés, pausas de 100 y 725 ms. Los 48 fragmentos y las ediciones reutilizando la voz grave coincidieron con la síntesis completa. Se conservó el PCM anterior en pruebas del motor con pausas de 0 y 20 ms y nasales de 50 y 64 ms. Pares nivelados en `nasal/e/compare.html` y `nasal/o/compare.html`. La subida máxima disminuyó en 23 de 24 pruebas de tono del motor y aumentó unos 0,006 dB en Extended /ne/ con MIDI 60. Sin evaluación auditiva, DAW ni tiempo real.

## zh

[高音 /n/](high-rest-n.md#zh)

在参考命令行中为 `--rest-entry --nasal-n --oral-opening --mid-front-opening` 及其前置选项添加 `--rest-n-opening`。同一歌词单元中，音符前的 /n/ 向 /e/ 或 /o/ 过渡的时长可随休止延长至最多46毫秒。延长时保留至少30毫秒鼻音闭合。歌曲起点按长休止处理。引擎标识改变后需重新合成。

Windows x64、CPython 3.12.14。两种音色演唱日语 /me ne/ 和 /mo no/，休止100和725毫秒。48个片段及复用低声部的编辑与完整合成一致。渲染器测试中，0和20毫秒休止以及50和64毫秒鼻音的PCM与旧模式一致。可在 `nasal/e/compare.html` 和 `nasal/o/compare.html` 比较音量匹配的样本。渲染器的24项音高测试中，23项最大升幅减小，Extended 的 /ne/ 在 MIDI 60 时增加约0.006 dB。听感、DAW和实时运行尚未验证。
