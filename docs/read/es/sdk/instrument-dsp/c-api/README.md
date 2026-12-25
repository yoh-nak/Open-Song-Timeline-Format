# Keys C ABI 1 · 0.27.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/instrument-dsp/c-api/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/instrument-dsp/c-api/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/instrument-dsp/c-api/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/instrument-dsp/c-api/README.md)

[Español](#es)


[Stable scope and migration](STABILITY.md) · [Compatibility tests](../../../../../../sdk/instrument-dsp/c-api/verify.cmd)

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · Machine-assisted

[Public header](../../../../../../sdk/instrument-dsp/c-api/ostf_keys.h) · [DLL implementation](../../../../../../sdk/instrument-dsp/c-api/ostf_keys.cpp) · [C11 host](../../../../../../sdk/instrument-dsp/c-api/host.c) · [Contract tests](../../../../../../sdk/instrument-dsp/c-api/test.c) · [License](../../../../../../sdk/instrument-dsp/LICENSE)

<a id="ja"></a>
## 日本語

Cホストから既存の2パート音源を鳴らします。生成は制御スレッドで行い、開始後は各ブロックの先頭から数えたMIDI位置と左右別の出力を渡します。開始を再度呼ぶと保存設定に戻り、発音中の音は消えます。停止後は無音です。エラー時はイベントを消費せず、入力を修正して同じブロックを再送します。実機試験は無音で、2回目に期限超過がありました。

<a id="en"></a>
## English

Drive two parts from a C host. Create on the control thread. After start, submit block-relative MIDI offsets and separate output channels. Starting again restores the prepared setup and clears voices. Stop silences the instance. On event failure retain the cursor, fix the input and retry the block. Silent device testing included a missed deadline.

<a id="es"></a>
## Español

Controle dos partes desde C. Cree la instancia en el hilo de control. Tras iniciar, envíe posiciones MIDI relativas al bloque y salidas separadas. Reiniciar recupera la configuración y borra las voces. Al detener, la salida queda en silencio. Si falla un evento, conserve la posición y repita el bloque corregido. La segunda prueba silenciosa incumplió un plazo.

<a id="zh"></a>
## 简体中文

C 宿主可驱动两个声部。在控制线程创建实例，启动后传入块内 MIDI 帧偏移和左右独立缓冲区。再次启动会恢复预设配置并清除发声，停止后静音。事件失败时保留位置，修正输入后重试同一块。第二次静音设备测试出现一次超时。

## Build and embed

Windows 11 x64, Visual Studio 2022 x64 developer command prompt. Start in the package root and use a new output directory. The [build script](../../../../../../sdk/instrument-dsp/c-api/build.cmd) builds the DLL and import library. The [consumer build](../../../../../../sdk/instrument-dsp/c-api/check.cmd) uses only the C header, library and DLL. The independent [writer](../../../../../../sdk/instrument-dsp/save_host.cpp) supplies test files.

```bat
set "SRC=%CD%"
mkdir c-build
cd c-build
call "%SRC%\c-api\build.cmd"
cl /nologo /O2 /EHsc /std:c++17 "%SRC%\save_host.cpp"
save_host.exe
copy "%SRC%\c-api\host.c" .
copy "%SRC%\c-api\test.c" .
copy "%SRC%\c-api\check.cmd" .
call check.cmd
bin\host.exe --wasapi
```

For your application add include to the header path, link lib\ostf_keys.lib and place bin\ostf_keys.dll beside the executable. Use a trusted DLL directory. Windows x64 uses the platform C calling convention. No C++ type crosses the boundary. A loader must handle a missing library or export before calling the version query.

```mermaid
flowchart LR
 A[Create stopped handle] --> B[Start or reset]
 B --> C[Process block]
 C -->|Next MIDI offsets| C
 C --> D[Stop]
 D --> B
 D --> E[Destroy]
```

音声スレッドは process だけを呼びます。停止・再設定・破棄の前に呼び出しを止めてください。Only process belongs in the audio callback. Quiesce it before changing or destroying the handle.

```c
#include <stddef.h>
#include "ostf_keys.h"
int one_block(float *left, float *right) {
    ostf_keys *k = NULL;
    ostf_keys_event on = {31, 0, {0x90, 60, 96}};
    if (ostf_keys_abi() != OSTF_KEYS_ABI) return OSTF_KEYS_VERSION;
    int rc = ostf_keys_create(48000, 480, NULL, 0, &k);
    if (!rc) rc = ostf_keys_start(k);
    if (!rc) rc = ostf_keys_process(k, left, right, 480, &on, 1);
    if (k) ostf_keys_stop(k);
    ostf_keys_destroy(k);
    return rc;
}
```

This one-shot example requires 480 writable floats per channel. For continuous playback keep the handle across blocks as in host.c.

## ABI reference

- `uint32_t ostf_keys_abi(void)` returns 1. Check before creation.
- `int32_t ostf_keys_create(uint32_t rate, uint32_t max_frames, const void *state, uint32_t state_bytes, ostf_keys **out)` prepares one stopped handle. Integer Hz 32000–192000, block limit 1–512. NULL and 0 select tracks 0/1 on channel 0 and 2/3 on channel 1, zero based. Otherwise pass the exact [KeysState 1 bytes](../../../../../../sdk/instrument-dsp/handoff/keys.state), without a terminator. The embedded engine keeps its cpp17-source, org.open-song-timeline-format, instrument.keys, 0.26.0-rc.1 identity. ABI and package versions do not rewrite it. Input can be released on return. Use an empty output slot. Failure sets it to NULL.
- `int32_t ostf_keys_start(ostf_keys *keys)` starts or resets from prepared state. `int32_t ostf_keys_stop(ostf_keys *keys)` clears voices. Neither resumes a suspended note. To change settings prepare a separate handle outside processing.
- `int32_t ostf_keys_process(ostf_keys *keys, float *left, float *right, uint32_t frames, const ostf_keys_event *events, uint32_t count)` replaces planar float32 output, 1 through configured maximum. Process larger buffers in slices and rebase offsets. One caller per handle. Caller owns non-overlapping channels and event storage. No file I/O, locks or dynamic allocation in the wrapper callback. Up to 64 events. NULL events only with count zero. The 8-byte event holds uint32 frame, uint8 track and three MIDI bytes. Offsets are in [0,frames). Order is frame, track, then input order. Send boundary events in the next block. Note on/off, pitch bend and supported CC messages use explicit status and two 7-bit data bytes. See [controller handling](../../../../../../sdk/instrument-dsp/shared_keys.hpp). No program change, running status, SysEx, GM or GM2 in this ABI.
- `void ostf_keys_destroy(ostf_keys *keys)` releases the instance in the DLL. NULL is safe. Never free it in the host.

All status functions return OSTF_KEYS_OK (0) on success. ARGUMENT (1) covers null arguments, inconsistent state pointer/length and overlapping or misaligned channels. RATE (2), STATE (3), ID (4), VERSION (5), APPLY (6), VERIFY (7), MEMORY (8) identify preparation failures. STOPPED (9) and EVENTS (11) silence valid channels without advancing. EVENTS includes misaligned event storage, channel mismatch, invalid track, offset, unsupported MIDI, note rejection and excess count. BLOCK (10) rejects invalid lengths. ARGUMENT and BLOCK leave output untouched. INTERNAL (12) contains unexpected creation failures. MISSING (13) is reserved for missing installed identity, unreachable with this built-in engine. The host must detect DLL loading failures itself.

## Evidence

The following runs are the 0.27.0-rc.1 baseline. See [0.27.0 results](STABILITY.md#acceptance-and-change-policy) for the new DLL.

MSVC /O2. At 44.1 kHz and 128 frames the C tests check isolated handles, rejected late MIDI with no state advance, guards, stop/reset and the 64-event limit. At 48 kHz, three tracks, two parts and 20 events, each of 1, 63, 127, 480, 512 and alternating frame counts matched 72000 stereo frames from the separate 512-frame writer exactly (absolute error 0). The sampled fixture includes pedal, bend and note changes. No assumption of universal plug-in equivalence.

Shared WASAPI stereo float32 at 48 kHz, 1440-frame queue, 150 silent 480-frame submissions per run. QueryPerformanceCounter includes MIDI slicing and process, excludes sample comparison, buffer transfer and event wait. Times are elapsed µs, nearest-rank p99. Empty counts zero padding at refill after Start. No audible output, scheduler attribution, sustained deadline or third-party DAW claim.

|Run|Median|p99|Max|Above 10 ms|Empty|
|---|---:|---:|---:|---:|---:|
|[Initial](../../../../../../sdk/instrument-dsp/c-api/live1.txt)|131.05|592.4|811.9|0|0|
|[Isolated C consumer](../../../../../../sdk/instrument-dsp/c-api/live2.txt)|148.35|3550.6|331793.3|1|1|

Both runs matched the source samples before silent submission. The isolated run used dumpbin to confirm the six public exports are imported by the C executable.
