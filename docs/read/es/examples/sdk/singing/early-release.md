# す · ah · sí · 雨 · est

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/early-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/early-release.md) [![Español](../../../../../images/nav/lang-es.svg)](early-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/early-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/early-release.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [OSTF](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Python](../../../../../../examples/sdk/singing/check_early_release.py) · [IPA](timed-ipa.md) · [CLI](../../../../../../examples/sdk/singing/preview.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_early_release.py build/early-release24
python -X utf8 examples/sdk/singing/preview.py build/mixed-preview --score examples/sdk/offline-singing/mixed.ostf --tracks lead lower --timed-ipa --independent-attacks --vowel-link lead lead.2 lead.3 80 --vowel-link lead lead.3 lead.4 80
```

```text
tick            1920        2760    2880         3840     4800     5760
24 kHz          30000       51000   54000        78000    102000   126000
48 kHz          60000       102000  108000       156000   204000   252000
MIDI            |────── ah ─────────|──── sí ────|── 雨 ───|── est ──|
lead            |──── ɑ ────|── s ──|──── i ─────|── y ───|── ɛ ────|
lower           |────── ɑ ──────────|──── i ─────|── y ───|── ɛ ────|
```

Windows x64 · CPython 3.12.14 · 2 voices · 12 IPA events · 10 MIDI notes · RMS 3000 · 4.8125 s

## en

In timed IPA mode a vowel starts at note onset and can end early. Its minimum length is 25 ms. The lead releases 125 ms before the end of ah to make room for /s/. The lower voice sustains. The host reports the exclusive sound end as `endFrame` and the original note end as `noteEndFrame`. A gap stays silent and separates phrase dynamics and breath. Overlaps are rejected. Touching vowels can use [links with pitch curves](curve-links.md#en). The new /y/ and /ɛ/ settings require explicit IPA.

Compare separate24.wav and linked24.wav for the two 80 ms lead links i → y → ɛ. Both use warm and bright. extended48.wav uses the separate extended engine. All three files cover the same active interval starting at 437.5 ms, excluding the engine tail. Timing matched across engines. Five windows and the gap edit matched full renders. Listening, language fluency, lexical tone, real-time and DAW use are untested.

## ja

時刻付きIPAでは、母音をノート開始位置から25ミリ秒以上保ち、ノートの途中で終えられます。主旋律では「ah」を125ミリ秒早く終えて次の /s/ を入れ、低声部は母音を保ちます。ホストの報告では発音終了を `endFrame`、元のノート終了を `noteEndFrame` とし、どちらもその位置を含みません。空白は無音のまま保ち、フレーズの強弱と息の処理を区切ります。音素の重複は拒否します。隣り合う母音は[音程曲線を保って連結](curve-links.md#ja)できます。追加した /y/ と /ɛ/ はIPAで明示します。

separate24.wav と linked24.wav は同じ warm と bright を使い、主旋律の i → y → ɛ を各80ミリ秒でつなぐ設定だけを変えました。extended48.wav は別の extended エンジンです。3ファイルは曲頭から437.5ミリ秒の位置で始まり、エンジンの余韻を除く同一区間です。両エンジンの音素時刻が一致し、途中5区間と空白の編集結果は全体合成と一致しました。聴感、各言語の流暢さ、声調、リアルタイム、実DAWは未検証です。

## es

Con AFI temporizado, la vocal empieza con la nota y puede terminar antes tras al menos 25 ms. La melodía libera 125 ms de ah para /s/. La voz grave sostiene la vocal. El informe separa el fin exclusivo del sonido `endFrame` del de la nota `noteEndFrame`. Los huecos quedan en silencio y separan dinámica y respiración. Se rechazan solapamientos. Las vocales contiguas admiten [enlaces con curvas de tono](curve-links.md#es). /y/ y /ɛ/ requieren AFI explícito.

Compare separate24.wav y linked24.wav con warm y bright. Solo cambian los dos enlaces de 80 ms de i → y → ɛ en la melodía. extended48.wav usa otro motor, extended. Los tres cubren el mismo tramo desde 437,5 ms sin cola. Coincidieron los tiempos entre motores y cinco intervalos y una edición con el renderizado completo. Sin evaluación auditiva, fluidez, tono léxico, tiempo real ni DAW.

## zh

使用定时 IPA 时，元音从音符起点开始，持续至少 25 毫秒后可提前结束。主声部将 ah 提前 125 毫秒结束以容纳 /s/，低声部保持元音。报告用 `endFrame` 表示发音终点，用 `noteEndFrame` 表示音符终点，均不含终点。空隙保留静音并分隔乐句力度和气声。拒绝重叠。相邻元音支持[带音高曲线的连接](curve-links.md#zh)。/y/ 和 /ɛ/ 需要显式 IPA。

对比 separate24.wav 与 linked24.wav，均使用 warm 和 bright，仅改变主声部 i → y → ɛ 的两处 80 毫秒连接。extended48.wav 使用独立的 extended 引擎。三者均从曲首后 437.5 毫秒开始，截取同一区间并去除尾音。两个引擎的音素时间一致。五个区间和空隙编辑与完整合成一致。未试听或验证语言流利度、声调、实时运行及实际 DAW。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
