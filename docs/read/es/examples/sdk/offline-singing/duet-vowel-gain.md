# offline-singing/0.2 · duet_vowel_gain.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/duet-vowel-gain.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/duet-vowel-gain.md) [![Español](../../../../../images/nav/lang-es.svg)](duet-vowel-gain.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/duet-vowel-gain.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/duet-vowel-gain.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[PCM](../../../../../../examples/sdk/offline-singing/duet_vowel_gain.py) · [Test](../../../../../../examples/sdk/offline-singing/check_duet_vowel_gain.py) · [Input](sustain-preview.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/sustain_preview.py" sustain
python -B -X utf8 "$d/check_sustain_preview.py" sustain
python -B -X utf8 "$d/duet_vowel_gain.py" sustain
python -B -X utf8 "$d/check_duet_vowel_gain.py" sustain
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz s16 mono
sustain/{A,B}/{original,leveled}.wav · 248019 frames · RMS 2048 ± 0.1
A = extended lead + compact lower    B = compact lead + extended lower
IPA  ɯ ɑ i y ɛ / u a i i e
                     300–500 ms RMS spread (dB) over five vowels
                     original     leveled
A lead                 9.420       4.710
A lower                5.253       2.626
B lead                11.031       5.515
B lower                5.359       2.679
gain envelope (ms)   0  80     280      end−250   end−50  end
unity                ────╱─────── plateau ───────╲─────────
~~~

## ja

[主旋律と下声のバランス](duet-fader.md#ja)

[入力の作成](sustain-preview.md#ja)。同じビブラート付き2声を比較する任意の後処理例。600 ms以上の図中の母音だけを対象に、16ビットPCMでRMS 6300との差をdBで半分だけ補正します。上限は±4 dBで、増幅時にはピークも制限します。200 msかけて滑らかに増減します。各声部の子音、休符、先頭80 ms、末尾50 msはミックス前に保持。差分合成後も声部全体を処理し、全合成からの結果と4件一致しました。指定音程とのずれは208地点で最大0.75セント未満。意図した強弱も弱まり得ます。試聴、言語別の明瞭度、実機DAW、リアルタイム動作は未評価です。

## en

[Duet balance](duet-fader.md#en)

[Prepare input](sustain-preview.md#en). Optional offline comparison of the same duet with vibrato. For the listed vowels lasting at least 600 ms, correct half the dB difference to RMS 6300 in s16 units, limited to ±4 dB with peak protection and smooth 200 ms ramps. Before mix normalization, consonants, rests and the first 80 and last 50 ms stay unchanged. Process whole assembled stems even after partial synthesis. All four matched full renders after processing. Pitch error stayed below 0.75 cents at 208 probes. Intentional dynamics may also narrow. Listening, language intelligibility, real DAWs and real time remain untested.

## es

[Equilibrio del dúo](duet-fader.md#es)

[Preparar la entrada](sustain-preview.md#es). Comparación opcional del mismo dúo con vibrato sin conexión. Para las vocales indicadas de al menos 600 ms se corrige la mitad de la diferencia en dB respecto a RMS 6300 en s16, con límite de ±4 dB, protección de picos y rampas suaves de 200 ms. Antes de normalizar la mezcla se conservan consonantes, silencios, los primeros 80 ms y los últimos 50 ms. Se procesan las pistas completas incluso tras síntesis parcial. Las cuatro coincidieron con la síntesis completa procesada. Error inferior a 0,75 cents en 208 puntos. Puede reducir la dinámica intencionada. Sin evaluación auditiva, de inteligibilidad por idioma, DAW real ni tiempo real.

## zh

[二重唱平衡](duet-fader.md#zh)

[生成输入](sustain-preview.md#zh)。可选离线后处理，用同一段带颤音的二重唱比较。只处理图中至少600毫秒的元音，按16位PCM的RMS 6300为基准补偿分贝差的一半，限制在±4 dB内，保护峰值并用200毫秒平滑过渡。混音归一化前保留辅音、休止、开头80毫秒和末尾50毫秒。局部合成后也处理拼接完整的声部，四份结果与全曲合成后处理一致。208处音高误差均小于0.75音分。可能削弱有意的强弱变化。尚未评估听感、各语言清晰度、实际DAW和实时运行。
