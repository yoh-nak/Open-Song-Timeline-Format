# offline-singing/0.2 · parallel_vowels.py --soft-si

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/engine-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/engine-si.md) [![Español](../../../../../images/nav/lang-es.svg)](engine-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/engine-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/engine-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Filter](../../../../../../examples/sdk/offline-singing/duet_si.py) · [Host test](../../../../../../examples/sdk/offline-singing/check_engine_si.py) · [Input](../../../../../../examples/sdk/offline-singing/mixed.ostf)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_engine_si.py" engine-si
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
python parallel_vowels.py --singer compact|extended --soft-si
stdin → capabilities / render → stdout JSON
formants-{compact,extended}-parallel-soft-si/1   softSI=true
48 kHz mono s16le   latency 0   lookahead 7392   tail 480 frames
120 → 60 BPM      PPQ 960    /s/ + /i/              6–10 kHz
singer       offset ticks   MIDI    /s/ ms   /i/ frame   resume   Δ dB
compact            0        58→60     75      108000     60000   −1.73
extended         240        74→76    125      120000     72000   −4.03
engine-si/{compact,extended}/{dry,soft}.wav   RMS 2048 ± 0.1
0 ms ─────── /s/ ────── 300 ms /i/ ───── 400…700 ms F0 ───── 800 ms
~~~

## ja

[母音からの再開](join-si.md#ja)

[合成後の比較例](duet-si.md#ja)をエンジン内で選択できます。既定動作は維持し、専用IDに対して生成した `map.json` を使います。二重に適用しないでください。50 msの /s/ は従来の `--steady-entry` と一致。音素境界の移動では主旋律を全合成し、音程だけの変更では途中再開しました。下声は再利用し、両配役で全合成とPCM、チェックポイント、ミックスが一致しました。表は母音直前25〜5 msの主旋律の差です。試聴用WAVの計28地点で音程誤差は最大0.04セント。聴感、言語別の明瞭度、実機DAW、リアルタイム動作は未検証です。

## en

[Seek at vowel onset](join-si.md#en)

Select the [postprocess example](duet-si.md#en) inside the engine. Defaults remain unchanged. Use the generated engine-specific `map.json` and avoid applying the filter twice. At 50 ms the lead matched `--steady-entry`. Moving a phone boundary required a full lead render. Pitch-only edits resumed and matched full PCM, checkpoints and mix for both casts. The lower voice was reused. The table measures lead changes 25–5 ms before /i/. Peak pitch error across 28 WAV probes was 0.04 cents. Listening, language intelligibility, actual DAWs and real time remain untested.

## es

[Inicio en la vocal](join-si.md#es)

El [procesamiento posterior](duet-si.md#es) se puede activar en el motor sin cambiar los valores predeterminados. Use el `map.json` generado para el motor y evite aplicar dos veces el filtro. Con 50 ms la voz principal coincidió con `--steady-entry`. Mover el límite del fonema exigió regenerar la voz principal completa. Al cambiar solo el tono se reanudó la síntesis y coincidieron el PCM, los puntos de control y la mezcla con la síntesis completa en ambos casos. Se reutilizó la voz grave. La tabla mide la voz principal entre 25 y 5 ms antes de /i/. Error máximo de 0,04 cents en 28 puntos WAV. Sin evaluación auditiva, de inteligibilidad por idioma, DAW real ni tiempo real.

## zh

[从元音恢复](join-si.md#zh)

可在引擎中启用[后处理示例](duet-si.md#zh)，默认行为不变。使用生成的引擎专用 `map.json`，避免重复滤波。50毫秒时主旋律与 `--steady-entry` 一致。移动音素边界会重新合成整个主旋律，仅修改音高则从检查点恢复。两种配置均复用低声部，PCM、检查点及混音均与完整合成一致。表中测量主旋律在 /i/ 前25至5毫秒的变化。WAV共28处音高误差最大0.04音分。尚未验证听感、各语言清晰度、真实DAW和实时运行。
