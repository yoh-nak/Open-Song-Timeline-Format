# /mi/ · offline-singing/0.2 · --held-slide-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/held-slide-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/held-slide-level.md) [![Español](../../../../../images/nav/lang-es.svg)](held-slide-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/held-slide-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/held-slide-level.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_held_slide_level.py) · [Pitch](wide-held-slide.md) · [32–48 ms](../phoneme-window/short-offset.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_held_slide_level.py balance
~~~

~~~text
48 kHz     120 BPM           60 BPM
MIDI       66  ───╱   79  ──────╲   66
RMS dip below endpoint trend, dB (10 ms windows, 2 ms hop)
              rise                fall
              off → on            off → on
compact       4.41 → 1.64         6.06 → 2.48
extended      5.91 → 2.27         5.92 → 2.10
~~~

## ja

参照CLIの `--wide-held-slide` に `--held-slide-level` を加えると、6半音を超える移行中の音量の谷を最大4 dB補います。両端の音量をdBで直線補間し、落ち込みが0.75 dBを超えた部分を対象にします。エンジンIDが変わるため再合成してください。

Windows x64、CPython 3.12.14。日本語「み」の13半音の上下を2音色で測定。発振音程は全サンプルで一致。第1〜6倍音の振幅合計に占める各成分の割合の変化は最大0.68ポイント未満でした。途中再開4区間と下声を再利用した編集も通し合成と一致。`balance/compare.html` で音量を揃えて比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--held-slide-level` to `--wide-held-slide` in the reference CLI. For intervals above six semitones, support dips exceeding 0.75 dB below the line between endpoint levels in dB. Boost is capped at 4 dB. Render again for the changed engine ID.

Windows x64, CPython 3.12.14. Two profiles, Japanese /mi/, 13 semitones up and down. Oscillator frequencies matched at every sample. Each harmonic’s share of the first six magnitudes changed by less than 0.68 percentage points. Four resumes and an edit reusing the lower voice matched full renders. Level-matched pairs in `balance/compare.html`. Listening, DAW and real-time use untested.

## es

Añada `--held-slide-level` a `--wide-held-slide` en la CLI de referencia. En intervalos de más de seis semitonos se compensan caídas superiores a 0,75 dB respecto a la línea entre los niveles extremos en dB. Ganancia máxima de 4 dB. Vuelva a sintetizar con el nuevo identificador del motor.

Windows x64, CPython 3.12.14. Dos perfiles, /mi/ en japonés, subida y bajada de 13 semitonos. Frecuencia del oscilador idéntica en cada muestra. La proporción de cada armónico en la suma de las primeras seis amplitudes cambió menos de 0,68 puntos porcentuales. Cuatro reanudaciones y una edición reutilizando la voz grave coincidieron con la síntesis completa. Pares nivelados en `balance/compare.html`. Sin evaluación auditiva, DAW ni tiempo real.

## zh

在参考命令行中为 `--wide-held-slide` 添加 `--held-slide-level`。音程超过6个半音时，按两端电平的分贝值线性插值，对低于该线0.75 dB以上的部分进行补偿，最大增益4 dB。引擎标识改变后需重新合成。

Windows x64、CPython 3.12.14。两种音色演唱日语 /mi/，上行和下行各13个半音。每个采样点的振荡器频率一致。前六次谐波中各分量的振幅占比变化均小于0.68个百分点。4次恢复和复用低声部的编辑与完整合成一致。`balance/compare.html` 提供音量匹配的样本。听感、DAW和实时运行尚未验证。
