# OSTF ↔ SVP / VSQX / VPR / USTX / VSQ / UST / DAWproject

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/note-exchange.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/note-exchange.md) [![Español](../../../../images/nav/lang-es.svg)](note-exchange.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/examples/sdk/note-exchange.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../examples/sdk/note-exchange.md)


[SDK CLI preview](vocal-cli.md#guide) · [SDK CLIプレビュー](vocal-cli.md#guide.ja) · [Vista previa CLI](vocal-cli.md#guide.es) · [SDK CLI 预览](vocal-cli.md#guide.zh)

[English](#guide) · [日本語](#guide.ja) · [Español](#guide.es) · [简体中文](#guide.zh)

[Core 6.0.0 input](../../../../../examples/sdk/singing/voices.ostf) · [Python CLI](../../../../../examples/sdk/note_exchange.py) · [Replay](../../../../../examples/sdk/check_note_exchange.py) · [Optional Windows x64 lock](../../../../../examples/sdk/singing/requirements-exchange-win312.txt)

<a id="guide"></a>
## English

Checked Python example on develop. Use only trusted local projects and plug-ins in an isolated environment. Keep the originals. The command creates a new file and prints the source and output hashes, counts and known losses. It checks the converted note data on reopen. External converters may already have simplified the original on import. No editor or synthesis engine was tested.

Use SVP for Synthesizer V, VSQX or VPR for VOCALOID, and USTX for OpenUtau. Conversion goes through optional LibreSVIP format plug-ins. One lyric per nonoverlapping note. The VSQX default changed 啦 to la in this sample, so the command refuses to save it. Use the tested language setting below. Blank VPR track names become Voice 1–3. Phonemes, tuning, singer, velocity, track names and trailing silence are not guaranteed. See the VSQ and UST limits below.

For the installed [DAWproject CLI preview](dawproject-cli.md#en), use develop. This script is a reference example. Use one full-length clip per track, channel zero and MIDI velocity (default 100). Lyrics, audio, routing, devices and automation do not transfer.

<a id="guide.ja"></a>
## 日本語

開発版のPython変換例です。隔離した環境で信頼できるファイルとプラグインだけを使用し、原本を保管してください。出力は新規ファイルです。入力と出力のハッシュ、音符数、失われる項目をJSONで報告し、再読込で音符を照合します。外部変換器が読込時に省略した内容までは検出できません。各製品での読込・発声は未検証です。

Synthesizer VのSVP、VOCALOIDのVSQX・VPR、OpenUtauのUSTXは任意導入のLibreSVIPを経由します。各声部は単音で1音につき歌詞1単位です。VSQXは既定設定で「啦」が「la」に変わるため、このサンプルでは保存を拒否します。下記の言語設定を指定してください。VPRで空になったトラック名はVoice 1〜3として補います。発音記号、調声、歌手、ベロシティ、トラック名、末尾の無音は保証しません。旧VSQ・USTの制約は下記を参照してください。

SDK単体で使う場合は[開発版CLIプレビュー](dawproject-cli.md#ja)を参照してください。この参照例では、各トラックの全長を覆う1クリップ、チャンネル0、音高、発音区間、ベロシティを扱います。ベロシティ省略時は100です。歌詞、音声、経路、機器、オートメーションは移しません。

<a id="guide.es"></a>
## Español

Ejemplo verificado en Python. Use archivos y complementos de confianza en un entorno aislado. Conserve los originales. Se crea otro archivo y se informa de las pérdidas. La lectura externa puede omitir datos. No se probó ningún editor ni motor de voz.

LibreSVIP convierte SVP, VSQX, VPR y USTX con una sílaba por nota sin solapamiento. En VSQX use la opción indicada para evitar que 啦 cambie a la. En VPR se generan nombres para pistas sin título. No se garantizan fonemas, afinación, cantante, velocidad ni silencio final. DAWproject 1.0 intercambia notas y velocidad (100 por defecto) en un clip por pista, canal 0. Se omiten letra, audio, dispositivos, rutas y automatización.

<a id="guide.zh"></a>
## 简体中文

开发版 Python 转换示例。请在隔离环境中仅使用可信的文件和插件，保留原件。程序新建输出并报告损失。外部转换器在读取时可能已忽略部分数据。未验证编辑器或歌声引擎。

通过可选的 LibreSVIP 转换 SVP、VSQX、VPR、USTX。每个声部单音，每个音符一个歌词单元。VSQX 请使用下方语言设置，避免把“啦”改为“la”。VPR 的空轨名会重新生成。不保证音素、调声、歌手、力度或末尾静音。DAWproject 1.0 每轨一个覆盖全长的片段，通道 0，交换音符和力度（默认 100）。不含歌词、音频、设备、路由和自动化。

## CLI / 実行例 / Comandos / 命令

Windows x64 · CPython 3.12.14 · PowerShell 7 · repository root · OSTF Python SDK installed

```powershell
python examples/sdk/note_exchange.py examples/sdk/singing/voices.ostf song.dawproject --allow-projection
python examples/sdk/note_exchange.py song.dawproject restored.ostf --allow-projection
python examples/sdk/check_note_exchange.py
```

[LibreSVIP 2.9.3 (MIT)](https://pypi.org/project/libresvip/2.9.3/) · optional / 歌声形式のみ / opcional / 可选

```powershell
python -m pip install --require-hashes -r examples/sdk/singing/requirements-exchange-win312.txt
python examples/sdk/note_exchange.py examples/sdk/singing/voices.ostf song.svp --allow-projection
python examples/sdk/note_exchange.py song.svp from-svp.ostf --allow-projection
python examples/sdk/note_exchange.py examples/sdk/singing/voices.ostf song.vsqx --allow-projection --output-options '{"default_lang_id":0}'
python examples/sdk/check_note_exchange.py svp vsqx vpr ustx vsq ust --options '{"vsqx":{"default_lang_id":0}}'
```

| Limits / 制限 / Límites / 限制 | Example / 例 / Ejemplo / 示例 |
|---|---|
| 1–8 tracks × 1–2048 notes · 4 MiB | 3 × 8 = 24 |
| Exact 480 PPQ · constant 4/4 and tempo | 960 → 480 PPQ · 96 BPM |
| First gate / 最初の音 / Primera nota / 首音 | [0, 960) → [0, 480) · MIDI 62 |
| DAWproject · 480 PPQ beat grid | [Project.xsd](https://github.com/bitwig/dawproject/blob/main/Project.xsd) + [MetaData.xsd](https://github.com/bitwig/dawproject/blob/main/MetaData.xsd) · PASS |

Machine-assisted translations · 機械翻訳併用 · Traducciones asistidas · 机器辅助翻译

## VSQ / UST · LibreSVIP 2.9.3 · [Tests](../../../../../examples/sdk/check_note_exchange.py)

- EN · LibreSVIP 2.9.3, Shift_JIS kana. VSQ 3 tracks/24 notes, UST 1 track/8 notes. Rechecks pitch, timing and lyrics. Use the original kana, one syllable per note. Unencodable lyrics stop export. UST requires exactly one track. The test makes a separate kana fixture.
- 日本語 · LibreSVIP 2.9.3、Shift_JISのかな歌詞。VSQは3声24音、USTは単声8音で音高・発音区間・歌詞を往復照合。1音にかな1文字を使います。符号化できない歌詞や複数トラックのUST出力は拒否します。試験用のかな譜例は別に作成し、変換時に歌詞を置換しません。
- ES · LibreSVIP 2.9.3, kana en Shift_JIS. VSQ 3 pistas y 24 notas, UST 1 pista y 8 notas. Comprueba altura, tiempos y letra. Una sílaba por nota. Se rechazan letras no codificables y UST con varias pistas. La prueba usa otro ejemplo en kana.
- 中文 · LibreSVIP 2.9.3，Shift_JIS 假名歌词。VSQ 三轨 24 音、UST 单轨 8 音，往返核对音高、起止时间及歌词。每音一个假名。拒绝无法编码的歌词和多轨 UST。测试单独创建假名样例。

`reportVersion: 1` · `projectionChecked: true` · `status: experimental-projection → checked-projection`

- EN · Compare the reopened notes before publishing a new file. Consumers of the earlier example should use the version and check flag.
- 日本語 · 新規保存前に音符を再照合します。旧版の出力を読む場合は上記の状態名の変更に注意し、版と照合結果を確認してください。
- ES · La verificación precede al guardado. Al migrar, compruebe la versión y el indicador de verificación.
- 中文 · 保存前重新核对音符。迁移时请检查版本和核对标志。
