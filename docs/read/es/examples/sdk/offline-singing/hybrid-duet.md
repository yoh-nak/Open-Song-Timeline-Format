# C++17 · singing-transfer/2 + singing-playback/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/hybrid-duet.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/hybrid-duet.md) [![Español](../../../../../images/nav/lang-es.svg)](hybrid-duet.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/hybrid-duet.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/hybrid-duet.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/hybrid_duet.hpp) · [CLI](../../../../../../examples/sdk/offline-singing/hybrid_duet.cpp) · [Adapter](../../../../../../examples/sdk/offline-singing/hybrid_voice.py) · [Tests](../../../../../../examples/sdk/offline-singing/check_hybrid_duet.py) · [Sender & timing](stored-duet.md)

~~~text
renderDuet(archive, receipt, trustedPin, engines, requireFresh) → HybridDuet { duet, decisions }
verified 48 kHz mono s16le   [19688, 168272)   148584 frames including tail
voice.lead  extended         fresh            ─┐
voice.lower compact          missing-engine   ─┴→ approved mix (byte identical)
~~~

~~~powershell
# Run the sender block in stored-duet.md first. Use a separate trusted pin for received files.
$python = (Get-Command python).Source
$pyHome = Split-Path $python
$env:PATH = "$pyHome;$env:PATH"
$d = "examples/sdk/offline-singing"
clang++ -std=c++17 -Wall -Wextra -Werror -O2 -municode -static "-I$pyHome/Include" -Isdk/cpp/include "$d/hybrid_duet.cpp" sdk/cpp/src/ostfp_stored_zip.cpp sdk/cpp/src/ostfp_member_identity.cpp sdk/cpp/src/byte_identity_win.cpp "$pyHome/libs/python312.lib" -lbcrypt -o hybrid.exe
.\hybrid.exe . $python mixed.ostfp approved.txt $approved "$d/continuous.py" - fallback new-output
& $python -B "$d/check_hybrid_duet.py" .\hybrid.exe mixed.ostfp approved.txt $approved
~~~

## ja
下声の音源がないときは引数に `-` を指定します。外部で信頼した確認票とOSTFPを照合してから、主旋律を再合成します。下声には発音置換4件を承認済みの保存音声を使います。各声部とミックスは共通の開始位置を持つ .s16le ファイルです。保存音声と完全一致した声部だけが `fresh` です。それ以外は保存音声を選んだ理由を表示します。`strict` では1声部でも再現できないと出力先を作りません。

## en
Pass `-` for an unavailable lower engine. The host checks the independently trusted receipt and package before regenerating the lead. The stored lower part has four approved substitutions. Both stems and mix are .s16le files with the same start. Only exact reproductions report `fresh`. Other decisions explain stored playback. In `strict` mode a failed voice prevents output creation.

## es
Use `-` si falta el motor grave. El receptor verifica el comprobante de confianza independiente y el paquete antes de sintetizar la voz principal. La voz grave guardada tiene cuatro sustituciones aprobadas. Las voces y la mezcla .s16le empiezan en el mismo fotograma. Solo una reproducción exacta indica `fresh`. Los demás códigos explican el uso del audio guardado. Con `strict`, un fallo impide crear la salida.

## zh
低声部缺少引擎时传入 `-`。主机先核对独立可信的凭据和项目包，再合成主声部。低声部使用已批准四处发音替换的录音。两个声部及混音的 .s16le 文件起点相同。仅完全一致时返回 `fresh`，其他代码说明采用已存音频的原因。`strict` 模式下任一声部失败均不创建输出目录。

### Contract / 条件 / Condiciones / 条件

- Host callbacks (trusted, synchronous) · (voice ID, singer ID) → Rendition {voice, singer, PCM}. Host binds the immutable project. Only use trusted local engine paths and a stable installation.
- `missing-engine` / `engine-mismatch` / `pronunciation-mismatch` / `identity-mismatch` / `timing-mismatch` / `pcm-mismatch` / `render-failed` → stored in fallback mode. Invalid receipt or package → fatal in both modes.
- Windows x64 · LLVM-MinGW 23.1.6 · CPython 3.12.14 DLL required for this CLI · continuous/1 · model=null · voicebank=null · 2 voices · offline only. [Standalone playback without Python](stored-duet.md).
- 13 checks · 実DAW・自然さ・言語別品質・リアルタイム未検証 / DAW, naturalness, language quality and real time untested / Sin pruebas de DAW, naturalidad, calidad por idioma ni tiempo real / 未验证实际宿主、自然度、各语言质量或实时表现。
