# Offline audition · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/audition-duet.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/audition-duet.md) [![Español](../../../../../images/nav/lang-es.svg)](audition-duet.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/audition-duet.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/audition-duet.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Receiver build & fixture](hybrid-duet.md) · [Host](../../../../../../examples/sdk/offline-singing/audition_duet.py) · [Timing probe](../../../../../../examples/sdk/offline-singing/harmonic.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_audition_duet.py)

~~~text
48 kHz mono s16le     19688   22500      132184    139306      167792   168272   168752
lead (stored)         | /s/   | vowels   | silence | vowel     | tail    | zeros  |
lower (audition)      | zeros | vowels   | silence | vowel     | 960-frame tail   |
~~~

~~~powershell
# Complete the hybrid-duet.md sender and build steps first.
$env:PYTHONPATH="sdk/python/src"
& $python -B "$d/audition_duet.py" .\hybrid.exe mixed.ostfp approved.txt $approved node new-preview
& $python -B "$d/check_audition_duet.py" .\hybrid.exe mixed.ostfp approved.txt $approved node
~~~

`audition(host, archive, receipt, pin, commands, *, window=None) → (report, buffers)`

- host = trusted hybrid.exe, archive and receipt = bytes, pin = independently trusted receipt SHA-256. commands = voice ID → trusted local argv. Original score IPA only. No package-supplied executables.
- window = absolute [startFrame, endFrame) after full render. Outside output → ValueError. Invalid receipt → CalledProcessError before engine execution.
- audition.json → routes, original endFrame per stem, latency/lookahead/tail, unsupported events. voice.lead.s16le + voice.lower.s16le → mix.s16le (floor mean). missing-engine, unsupported-phoneme, diagnostics, render-failed → stored.
- Windows x64 · CPython 3.12.14 · Node 24.19.0 · harmonic-mixed/1 (s ɯ ɑ i y ɛ) · 256/64/960 frames. Default harmonic/1 remains a-only.

## ja
C++ホストで確認票と保存音声を検証してから、Pythonが別プロセスで原スコアの発音を試聴します。図は主旋律の7音素が未対応で保存音声に戻り、下声だけを試聴した例です。短い声部の末尾を無音で補います。試聴結果を確認済みの再合成として登録しません。音程と時間の試験用で、歌唱の自然さ、言語別品質、実DAW、リアルタイム動作は未検証です。

## en
After C++ verifies stored playback, Python auditions the original score in a separate process. Seven unsupported lead events select stored audio while the lower voice uses the probe. Shorter stems receive trailing zeros. Previews never certify reproduction. Naturalness, language quality, DAWs and real time are untested.

## es
Tras verificar el audio en C++, Python prueba la partitura en otro proceso. Siete eventos incompatibles activan el audio guardado de la voz principal. La grave usa la prueba. Se añade silencio al final de la pista corta. La prueba no certifica la reproducción. Sin pruebas de naturalidad, calidad por idioma, DAW ni tiempo real.

## zh
C++ 验证存储音频后，Python 在独立进程中试听原始发音。主声部有七处不支持的音素，改用已存音频，低声部使用测试引擎。较短声部末尾补零。试听不作为复现证明。未验证自然度、各语言质量、实际宿主或实时表现。
