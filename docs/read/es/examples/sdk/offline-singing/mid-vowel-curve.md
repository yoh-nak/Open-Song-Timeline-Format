# /e/ · /o/ · offline-singing/0.2 · --mid-vowel-curve

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mid-vowel-curve.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mid-vowel-curve.md) [![Español](../../../../../images/nav/lang-es.svg)](mid-vowel-curve.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mid-vowel-curve.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mid-vowel-curve.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_mid_vowel_curve.py) · [Pitch test](../../../../../../examples/sdk/offline-singing/check_mid_curve_pitch.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_mid_vowel_curve.py bend
python -B -X utf8 examples/sdk/offline-singing/check_mid_curve_pitch.py bend
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · 120 → 60 BPM
ms                 0       50       150      250    300
cents              0 ────── 0 ↗ ±400 ↘ 0 ──── 0
RMS range, dB · 20 ms windows every 5 ms within 50–250 ms
                    +400               −400
                   off → on           off → on
compact  /e/     13.55 → 10.25      13.28 → 10.02
extended /e/      9.84 →  8.50       6.49 →  5.66
compact  /o/     12.63 →  9.34      13.85 → 11.87
extended /o/     12.45 →  9.88       9.88 →  8.99

bend/{e,o}/{compact,extended}/levels.tsv
bend/e/compare.html · bend/o/compare.html
~~~

## ja

[母音の音量補正](mid-vowel-balance.md#ja) に `--mid-vowel-curve` を追加し、新しいエンジンIDで再合成します。ノート全体を占める100 ms超の /e/ と /o/ が対象です。開始値との差が100セント以内では開始時の補正量を維持し、200セントまで徐々に追従させます。1 msごとに更新し、時定数8 msで滑らかにします。

2声の「めね」「もの」で末尾を400セント上げて戻しました。休符を100 msから725 msに変え、途中合成64区間と下声を再利用した編集が通し合成と一致しました。発振器の周波数は補正前後で一致しました。下降と±100セントは合成リクエストで検証しました。上記HTMLで音量を揃えて比較できます。聴感、実DAW、リアルタイム、段階補間は未評価です。

## en

Add `--mid-vowel-curve` to [mid-vowel balance](mid-vowel-balance.md#en) and render under the new engine ID. Applies to /e/ and /o/ spanning the entire note for over 100 ms. Hold initial compensation within 100 cents of the starting offset, then blend into tracking by 200 cents. Update every millisecond with an 8 ms smoothing time constant.

Two-voice Japanese me ne and mo no scores rise 400 cents and return. With the rest edited from 100 to 725 ms, 64 excerpts and edits reusing the lower voice matched full renders. Oscillator frequencies matched before and after. Falling and ±100-cent arcs used renderer requests. See HTML for matched comparisons. Listening, DAW, real-time and step interpolation untested.

## es

Añada `--mid-vowel-curve` al [ajuste de vocales](mid-vowel-balance.md#es) y vuelva a sintetizar con el nuevo ID. Para /e/ y /o/ de más de 100 ms que ocupan toda la nota, se conserva la compensación inicial hasta 100 cents de diferencia y se activa el seguimiento gradualmente hasta 200 cents. Actualización cada 1 ms y constante de suavizado de 8 ms.

En japonés a dos voces, me ne y mo no suben 400 cents y vuelven. Al cambiar la pausa de 100 a 725 ms, 64 fragmentos y las ediciones con la voz inferior reutilizada coincidieron con la síntesis completa. La frecuencia del oscilador se conservó. El descenso y ±100 cents se probaron con solicitudes al motor. Comparaciones niveladas en HTML. Sin pruebas auditivas, en DAW, en tiempo real ni con interpolación escalonada.

## zh

在[元音音量补偿](mid-vowel-balance.md#zh)基础上添加 `--mid-vowel-curve`，以新引擎 ID 重新合成。适用于占满音符且超过 100 ms 的 /e/ 和 /o/。相对起始音高偏移不超过 100 音分时保持初始补偿，到 200 音分逐渐完全跟随。每 1 ms 更新，平滑时间常数为 8 ms。

日语双声部「めね」「もの」升高 400 音分后返回原音。休止从 100 改为 725 ms，64 个片段和复用低声部的编辑均与完整合成一致。补偿前后振荡器频率一致。下降及 ±100 音分通过合成请求验证。HTML 提供等响度比较。尚未测试听感、实际 DAW、实时运行或阶梯插值。
