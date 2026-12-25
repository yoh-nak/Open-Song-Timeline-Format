# /e/ · /o/ · offline-singing/0.2 · --mid-vowel-step

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mid-vowel-step.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mid-vowel-step.md) [![Español](../../../../../images/nav/lang-es.svg)](mid-vowel-step.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mid-vowel-step.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mid-vowel-step.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_mid_vowel_step.py) · [Pitch test](../../../../../../examples/sdk/offline-singing/check_mid_step_pitch.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_mid_vowel_step.py steps
python -B -X utf8 examples/sdk/offline-singing/check_mid_step_pitch.py steps
python -B -X utf8 examples/sdk/offline-singing/check_mid_step_resume.py steps
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 120 → 60 BPM
frame     0           4850          9650         14400
cents     0 ───────────┐             ┌──────────── 0
                       └── ±400 ─────┘
20 ms RMS range (dB) every 5 ms within 50–250 ms
                     +400              −400
                    off → on          off → on
compact  /e/       9.17 → 4.87      11.86 → 6.94
extended /e/       4.76 → 4.07       4.24 → 3.67
compact  /o/      12.05 → 7.14      16.17 → 11.16
extended /o/      13.82 → 8.75      10.07 → 6.14

steps/{e,o}/{compact,extended}/levels.tsv
steps/e/compare.html · steps/o/compare.html
~~~

## ja

[ピッチカーブ補正](mid-vowel-curve.md#ja) に `--mid-vowel-step` を追加し、新しいエンジンIDで再合成します。ノート全体を占める100 ms超の /e/ と /o/ が対象です。MIDI 69より高いノートで、開始から20 msを過ぎて50セントを超える段差がある場合に動作します。短期と長期の音量差が1.5 dBを超えると、最大±3 dBの補正をかけます。

「めね」「もの」の末尾を400セント上げて戻し、休符を100 msから725 msに変更しました。発振周波数は補正前後で一致し、途中合成64区間と下声を再利用した編集は通し合成と一致しました。合成リクエストで下降、±200セント、短い間隔での連続切り替えも検証しました。Extendedの /e/ で200セント下げた場合の変化は約0.02 dBでした。上記HTMLで音量を揃えて比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

Add `--mid-vowel-step` to [pitch tracking](mid-vowel-curve.md#en) and render with the new engine ID. This applies to /e/ and /o/ spanning an entire note longer than 100 ms above MIDI 69. Steps over 50 cents after the first 20 ms can trigger up to ±3 dB of correction when short and long level estimates differ by more than 1.5 dB.

Japanese me ne and mo no rise 400 cents and return. Changing the rest from 100 to 725 ms yielded 64 exact excerpts and edits reusing the lower voice matched fresh renders. Oscillator frequencies matched with and without correction. Renderer requests also covered falls, ±200 cents and repeated switches. Extended /e/ at −200 cents changed only about 0.02 dB. HTML provides matched comparisons. Listening, DAW and real-time performance are untested.

## es

Añada `--mid-vowel-step` al [seguimiento de tono](mid-vowel-curve.md#es) y vuelva a sintetizar con el nuevo ID. Para /e/ y /o/ que ocupan una nota de más de 100 ms por encima de MIDI 69, los saltos de más de 50 cents tras los primeros 20 ms permiten corregir hasta ±3 dB cuando los niveles a corto y largo plazo difieren más de 1,5 dB.

En japonés, me ne y mo no suben 400 cents y vuelven. Al cambiar la pausa de 100 a 725 ms, 64 fragmentos y las ediciones con la voz inferior reutilizada coincidieron con la síntesis completa. Se mantuvo la frecuencia del oscilador. Se probaron también descensos, ±200 cents y saltos consecutivos en solicitudes al motor. El cambio de /e/ en Extended a −200 cents fue de solo 0,02 dB. HTML con niveles igualados. Sin evaluación auditiva, en DAW ni en tiempo real.

## zh

在[音高跟踪](mid-vowel-curve.md#zh)基础上添加 `--mid-vowel-step`，用新引擎 ID 重新合成。适用于占满音符、时长超过 100 ms 且高于 MIDI 69 的 /e/ 和 /o/。起音 20 ms 后出现大于 50 音分的跳变，且短期与长期电平相差超过 1.5 dB 时，最多补偿 ±3 dB。

日语「めね」「もの」升高 400 音分后返回原音。休止从 100 改为 725 ms。64 个片段和复用低声部的编辑均与完整合成一致。补偿前后振荡器频率一致。通过合成请求验证下降、±200 音分和连续跳变。Extended 的 /e/ 下降 200 音分时仅变化约 0.02 dB。HTML 提供等响度比较。尚未测试听感、实际 DAW 或实时运行。
