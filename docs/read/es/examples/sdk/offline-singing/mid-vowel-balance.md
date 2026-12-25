# /e/ · /o/ · offline-singing/0.2 · --mid-vowel-balance

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mid-vowel-balance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mid-vowel-balance.md) [![Español](../../../../../images/nav/lang-es.svg)](mid-vowel-balance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mid-vowel-balance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mid-vowel-balance.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_mid_vowel_balance.py) · [Period test](../../../../../../examples/sdk/offline-singing/check_mid_vowel_period.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_mid_vowel_balance.py mid
python -B -X utf8 examples/sdk/offline-singing/check_mid_vowel_period.py mid
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · MIDI 77–90
RMS range in dB across 14 pitches, 50–100 ms into each vowel
                  /e/            /o/
                 off → on       off → on
compact         9.58 → 5.15    8.00 → 3.83
extended        9.26 → 5.34   11.42 → 7.08

gain (dB)     0 → compensation → 0
              45 ms           55 ms
Local autocorrelation lag at 50–150 ms (samples)
MIDI 81 /e/     55 → 55 (both profiles)
MIDI 78 /o/     65 → 65 (both profiles)
mid/{e,o}/{compact,extended}/levels.tsv
mid/e/compare.html · mid/o/compare.html
~~~

## ja

[休符明けの /m/](rest-m-opening.md#ja) · [休符明けの /n/](rest-n-opening.md#ja) · [高い /n/](high-rest-n.md#ja)

参照CLIの `--mid-vowel-balance` は、ノート全体を占める /e/ と /o/ で基本音から第5倍音までの声道フィルター応答を音色別に計算し、音量を−2～+3 dBの範囲で補正します。対象は100 msを超え、指定ピッチカーブがなく、ノートの基準周波数が600～1600 Hzの母音です。既定は無効です。有効にするとエンジンIDが変わるので再合成してください。

表は合成リクエストの音高を変えた結果です。スコア試験では「めね」の末尾をMIDI 81、「もの」を78にして、120→60 BPM、休符100→725 msを確認しました。途中合成64区間と下声を再利用した編集は通し合成と一致しました。上記HTMLで音量を揃えて比較できます。聴感、実DAW、リアルタイムは未評価です。

## en

[Pre-note /m/](rest-m-opening.md#en) · [Pre-note /n/](rest-n-opening.md#en) · [High /n/](high-rest-n.md#en)

The reference CLI flag `--mid-vowel-balance` estimates each profile’s filter response at harmonics 1–5. It adjusts gain by −2 to +3 dB for whole-note /e/ and /o/ events longer than 100 ms without explicit pitch curves, at nominal frequencies between 600 and 1600 Hz. Off by default. Re-render under the new engine ID when enabled.

The table varies pitch in renderer requests. Japanese two-voice scores end me ne on MIDI 81 and mo no on 78 at 120→60 BPM with a rest edited from 100 to 725 ms. All 64 excerpts and edits reusing the lower voice matched fresh renders. Use the HTML files for matched comparisons. Listening, DAW and real-time performance are untested.

## es

[/m/ anticipada](rest-m-opening.md#es) · [/n/ anticipada](rest-n-opening.md#es) · [/n/ aguda](high-rest-n.md#es)

La opción `--mid-vowel-balance` de la CLI de referencia estima la respuesta de cada perfil en los armónicos 1–5. Ajusta de −2 a +3 dB las vocales /e/ y /o/ que ocupan toda la nota, duran más de 100 ms y no tienen curva explícita, entre 600 y 1600 Hz nominales. Está desactivada por defecto. Al activarla cambia el ID del motor y se debe volver a sintetizar.

La tabla varía el tono en solicitudes de síntesis. En japonés, me ne termina en MIDI 81 y mo no en 78, a 120→60 BPM con pausa de 100 a 725 ms. Los 64 fragmentos y las ediciones con reutilización de la voz inferior coincidieron con la síntesis completa. Los HTML permiten comparar a igual volumen. Sin evaluación auditiva, en DAW ni en tiempo real.

## zh

[休止后的 /m/](rest-m-opening.md#zh) · [休止后的 /n/](rest-n-opening.md#zh) · [高音 /n/](high-rest-n.md#zh)

参考 CLI 的 `--mid-vowel-balance` 根据各音色第 1～5 次谐波的滤波响应，在 −2 至 +3 dB 范围内调整音量。适用于占满整个音符、时长超过 100 ms、无显式音高曲线且标称频率在 600 至 1600 Hz 之间的 /e/ 和 /o/。默认关闭，启用后引擎 ID 改变，需要重新合成。

表格来自改变合成请求音高的测试。日语双声部「めね」「もの」的末音分别为 MIDI 81 和 78，速度从 120 变为 60 BPM，休止从 100 改为 725 ms。64 个片段和复用低声部的编辑均与完整合成一致。可通过 HTML 等响度比较。尚未进行听感、实际 DAW 或实时测试。
