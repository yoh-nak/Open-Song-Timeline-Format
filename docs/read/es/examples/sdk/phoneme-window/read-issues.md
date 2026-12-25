# offline-preflight/1 · timed-xsampa/1 → JSON

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/read-issues.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/read-issues.md) [![Español](../../../../../images/nav/lang-es.svg)](read-issues.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/read-issues.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/read-issues.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Node](../../../../../../examples/sdk/phoneme-window/read_issues.mjs) · [--pitch](pitch-reader.md) · [Python](../../../../../../examples/sdk/phoneme-window/check_read_issues.py) · [formant-bank/1](formant-bank.md) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_read_issues.py build/issue-demo
Get-Content -Raw -Encoding UTF8 build/issue-demo/moved.input.json | node examples/sdk/phoneme-window/read_issues.mjs build/issue-demo/duet.ostf
```

Windows PowerShell 5.1 · set `$OutputEncoding = [System.Text.UTF8Encoding]::new($false)` before piping UTF-8.

`node read_issues.mjs SCORE.ostf` · UTF-8 stdin {audit,report,bindings,startFrame,moves} → stdout JSON array · exit 2 + stderr on inconsistency.  
`xsampa_host.render(..., pitch_plan=True, singer_bindings=bindings)` → `negotiate.UnsupportedPhonemes` · audit = exc.notation · report = exc.report

```text
48 kHz · PPQ 960 · 120 → 60 BPM
tick       960       984        1440         1920
song     24000 ─── 24600 ───── 36000 ────── 60000
PCM      12000 ─── 12600 ───── 24000 ────── 48000
                     └──── す / M → ɯ ────────┘
```

| text | pronunciation | language | symbol → IPA | [startFrame, endFrame) | offsetFrames |
|---|---|---|---|---|---|
| す | ス | ja | M → ɯ | [24600, 60000) | 12600 |
| ah | ah | en | A → ɑ | [60000, 102000) | 48000 |
| 雨 | yǔ | zh | y → y | [156000, 204000) | 144000 |
| est | è | fr | E → ɛ | [204000, 252000) | 192000 |

## en

Use a new directory. The host retains its singer choices, render origin and boundary edits. Supply these separately from the engine report and notation audit. Locate missing phones by voice and event. sourceFrame is the original onset, startFrame the edited onset, offsetFrames the position relative to the requested PCM origin. No audio is produced on failure. The independent reader checks the duet with integer frames per tick, one IPA candidate per unit and X-SAMPA M/A/E. Windows x64, Python 3.12.14 and Node 24.19.0 covered 12 events per take and 15 rejected packets, including a shared one-frame error. Local consistency only. No engine authentication, pitch-value validation, DAW or listening test.

## ja

新しい出力先で実行します。ホストが保持した配役、レンダー開始位置、音素境界の編集内容を、エンジンの診断と表記の記録に添えて渡します。声部とイベントで未対応音素を特定します。sourceFrame は元の発音位置、startFrame は編集後の曲頭基準、offsetFrames は要求したPCM先頭からの位置です。失敗時は音声を出力しません。1ティックが整数フレーム、歌詞単位ごとにIPA候補1件、X-SAMPA は M/A/E の二声例に限定しています。Windows x64、Python 3.12.14、Node 24.19.0で各回12イベントを照合し、両記録が同時に1フレームずれた例を含む15件を拒否しました。ローカルでの整合性検査です。音源の真正性、ピッチ値、DAW、聴感は未検証です。

## es

Use una carpeta nueva. El anfitrión conserva voces, origen y cambios de límites por separado del informe y la auditoría. Identifique cada sonido ausente por voz y evento. sourceFrame indica el inicio original, startFrame el editado y offsetFrames la posición desde el inicio PCM pedido. No se genera audio al fallar. El dúo requiere cuadros enteros por tick, una opción IPA por unidad y X-SAMPA M/A/E. En Windows x64 con Python 3.12.14 y Node 24.19.0 se cotejaron 12 eventos por toma y se rechazaron 15 entradas, incluido un error común de un cuadro. Solo coherencia local. Sin autenticación del motor, pruebas de valores de tono, DAW ni escucha.

## zh

请使用新目录。宿主单独保留选声、渲染起点和边界编辑，并与引擎报告和标记记录一起传入。按声部和事件定位缺音。sourceFrame 为原起点，startFrame 为编辑后的歌曲绝对位置，offsetFrames 为相对请求 PCM 起点的位置。失败时不生成音频。此二重唱示例要求每 tick 为整数帧，每个歌词单元仅一个 IPA 候选，X-SAMPA 限 M/A/E。在 Windows x64、Python 3.12.14、Node 24.19.0 下每次核对12个事件，拒绝15个异常输入，包括两份记录同时偏移一帧。只检查本地一致性，未验证引擎真实性、音高值、DAW 或听感。
