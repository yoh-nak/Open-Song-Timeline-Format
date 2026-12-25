# Keys 0.27.0 · C ABI 1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/instrument-dsp/c-api/STABILITY.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/instrument-dsp/c-api/STABILITY.md) [![Español](../../../../../images/nav/lang-es.svg)](STABILITY.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/instrument-dsp/c-api/STABILITY.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/instrument-dsp/c-api/STABILITY.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · Machine-assisted

[Declarations](../../../../../../sdk/instrument-dsp/c-api/ostf_keys.h) · [API and errors](README.md#abi-reference) · [C host](../../../../../../sdk/instrument-dsp/c-api/host.c) · [Matrix](../../../../../../sdk/instrument-dsp/c-api/matrix.c) · [Independent state consumer](../../../../../../sdk/instrument-dsp/c-api/verify_abi.py)

<a id="ja"></a>
## 日本語

Windows x64 の C ABI 1 では、6 関数の呼び出し方、イベント配置と順序、戻り値、開始・停止、左右別のブロック出力、対応する KeysState 1 の復元を互換保証の対象とします。0.27.0-rc.1 のホストは再コンパイル不要です。音声処理を止め、旧 DLL でインスタンスを破棄してから差し替え、新しいインスタンスで保存設定を読み込みます。発音途中の状態は保存されません。C++ のバイナリ互換性、音切れのない実時間再生、他社 DAW への適合は保証に含めません。

<a id="en"></a>
## English

On Windows x64 the stable contract covers six C calls, event layout and ordering, result codes, start and stop, planar block rendering and compatible KeysState 1 restore. Existing 0.27.0-rc.1 consumers need no recompilation. Quiesce callbacks, destroy instances through the old DLL, replace it, then recreate from saved settings. Sounding voices are not serialized. C++ binary compatibility, uninterrupted real-time playback and external DAW support are outside the guarantee.

<a id="es"></a>
## Español

En Windows x64 se garantizan las seis llamadas C, la disposición y el orden de eventos, los códigos, el inicio y la parada, la salida por canales separados y la restauración compatible de KeysState 1. Los clientes de 0.27.0-rc.1 no necesitan recompilación. Suspenda el procesamiento, destruya las instancias con la DLL anterior, sustitúyala y restaure la configuración. Las voces activas no se guardan. Se excluyen la ABI de C++, los plazos en tiempo real y los DAW externos.

<a id="zh"></a>
## 简体中文

Windows x64 上的稳定范围包括六个 C 函数、事件布局与顺序、返回码、启动与停止、分离声道的音频块处理以及兼容的 KeysState 1 恢复。0.27.0-rc.1 宿主无需重新编译。暂停回调后使用旧 DLL 销毁实例，再替换 DLL 并从保存设置重建。正在发声的状态不会保存。不保证 C++ 二进制兼容、实时无中断播放或第三方 DAW 适配。

## Compatibility policy

For ABI 1, preserve the [header signatures](../../../../../../sdk/instrument-dsp/c-api/ostf_keys.h), Windows x64 calling convention, DLL name, integer widths and error numbers 0–13. Existing symbols remain available. New optional entry points require explicit detection. Incompatible changes require a new ABI number and a distinct library identity. Reject an unknown ABI before creating handles. A package update alone does not change state identity.

|ABI 1 field|Byte offset|Storage|
|---|---:|---|
|frame|0|uint32_t|
|track|4|uint8_t|
|midi|5|uint8_t[3]|

The event occupies 8 bytes aligned to 4. Use natural alignment, valid pointers and nonoverlapping writable float32 channels. Never transfer a handle between DLL instances. Blocks accept 1–512 frames up to the prepared limit and 0–64 events. Events at frame N belong to the following block when the current length is N. Equal offsets use track then original order. Within one accepted call, event failure leaves musical state unchanged and silences the output. A host splitting larger requests must handle failures after previously committed slices.

Keep the exact KeysState 1 tuple: cpp17-source, org.open-song-timeline-format, instrument.keys, 0.26.0-rc.1. Preserve original bytes if restore fails. A future state format requires an explicit migration path. Replay MIDI to reconstruct voices. Package 0.27.0 does not rename that embedded identity. This standalone unit uses the standard C++17 library and Windows system APIs. No OSTF document runtime or main SDK is linked.

## Acceptance and change policy

Run from an empty build directory with SRC set to the absolute instrument-dsp package folder in an MSVC 2022 x64 developer prompt.

```bat
call "%SRC%\c-api\verify.cmd" && python -B "%SRC%\c-api\verify_abi.py"
```

Before a compatible update, test the old executable with the new DLL and the original fixture. Keep ABI assertions, status vectors and reference inputs fixed. Require exact outputs for the default build's partition tests and saved fixture on the measured toolchain. Cross-compiler sample identity, optional fast sine, untested rates, GM/GM2, timing and audio-device behavior are outside the acceptance evidence. Do not silently adjust fixtures for an incompatible change.

```mermaid
flowchart LR
 A[Existing C11 executable] --> C[New ABI 1 DLL]
 B[Independent state reader] --> C
 C --> D[Compare stereo samples]
 E[Saved KeysState and MIDI] --> D
```

Windows 11 x64 build 22621, MSVC 2022 /O2. At 32000, 44100, 48000, 88200, 96000 and 192000 Hz every limit from 1 through 512 reproduced the 1537-frame, four-track, 20-event test at that rate exactly against the 512-frame control. This covers 3072 configurations. The old C11 host reproduced 432000 stereo frames and the old variable-buffer host reproduced 864000. The independent Python consumer matched 144000 stereo frames at 48 kHz and checked eight invalid state cases. The DLL's own C and C++ tests cover atomic failures, channel isolation, stop/reset, oversize requests and output guards.

[Silent replay](../../../../../../sdk/instrument-dsp/c-api/stable-live.txt) used the old C11 host at 48 kHz, 480 frames, 1440 queued capacity. Render wall time in µs was 128.85 median, 622.4 nearest-rank p99 and 865.7 maximum, with 0/150 over 10 ms and two empty observations. Empty padding does not prove audible loss. Previous [continuous host results](README.md#evidence) include missed deadlines. No real DAW was tested.

## Changes since 0.27.0-rc.1

Freeze C ABI 1, enforce field layout at build time, reject misaligned audio or MIDI storage before access, add exhaustive block-limit checks and independent restore diagnostics. Existing well-formed C callers, engine voicing and saved state bytes are unchanged.
