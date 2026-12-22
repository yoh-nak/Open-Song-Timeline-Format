# Instrument DSP 0.28.0-rc.1 · C11 synth preview

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted

[API](synth.h) · [Source](synth.c) · [C11 host](host.c) · [Python host](listen.py) · [Build](build.cmd)

<a id="ja"></a>
## 日本語

プラグインの初期化時に音源を1つ作り、各トラックのMIDIを別々のチャンネルへ振り分けます。時刻順にまとめてブロックごとに1回処理し、左右の出力をホストへ渡します。既定の鋸歯状波、2オペレーターFM、ユーザー波形、撥弦モデルを最大32音で共有します。バンクと音色の番号はホストが決めます。GM・GM2音色セット、実DAW、処理期限は未保証です。既存のKeysとは別の試作DLLです。

<a id="en"></a>
## English

Create one instance on activation. Route tracks to separate MIDI channels, merge events by frame and render once per block into host stereo outputs. A filtered saw, two-operator FM, custom table and plucked string share 32 voices. Hosts assign banks and programs. This separate preview DLL supplies no GM or GM2 set, DAW certification or deadline guarantee.

<a id="es"></a>
## Español

Cree una instancia al activar el complemento. Asigne cada pista a un canal MIDI, ordene los eventos por fotograma y procese una vez por bloque en estéreo. La sierra filtrada, la FM de dos operadores, la tabla propia y la cuerda pulsada comparten hasta 32 voces. El anfitrión asigna bancos y programas. Esta DLL experimental es independiente de Keys. No incluye bancos GM ni GM2 y no garantiza plazos ni compatibilidad con DAW.

<a id="zh"></a>
## 简体中文

激活插件时创建一个实例。将各轨道分配到不同的 MIDI 通道，按帧合并事件，每个块调用一次并输出立体声。滤波锯齿波、双算子 FM、自定义波表和拨弦模型共享最多 32 个声部。宿主指定音色库与程序号。此预览 DLL 独立于 Keys，不含 GM 或 GM2 音色库，未保证 DAW 兼容性或实时期限。

```mermaid
flowchart LR
 A[Track MIDI 1..16] --> B[Ordered block events]
 B --> C[Bank and program per channel]
 C --> D[Shared voice pool 1..32]
 D --> E[Planar float L and R]
```

## Integration

Build in an empty directory with VS 2022 x64 Developer Command Prompt. Set EX to this plugin source directory. Link ostf_synth.lib and keep ostf_synth.dll beside the host. No OSTF TypeScript or Python SDK dependency. Python 3.10+ is optional.

```bat
call "%EX%\build.cmd"
host.exe --mmcss
python "%EX%\listen.py"
```

The WAV plays saw, FM, table and string for two seconds each, then four seconds together. The DLL does not manage device, thread priority or plug-in format. A wrapper must supply those. Do not change priority on a DAW-owned thread. The standalone test owns its thread.

```c
#include "synth.h"
/* On activation, check for a null result. */
ostf_synth *activate(void) {
    ostf_synth *s = ostf_synth_create(48000, 32);
    if (s && ostf_synth_patch(s, 0, 1, SYN_FM, NULL)) {
        ostf_synth_destroy(s);
        return NULL;
    }
    return s;
}
/* First 128-frame block. Submit subsequent events only once. */
int first_block(ostf_synth *s, float *left, float *right) {
    synth_event ev[] = {{0,0xc1,1,0,0}, {32,0x91,69,100,0}};
    return ostf_synth_process(s,left,right,128,ev,2);
}
```

- ostf_synth_create(rate, voices) returns an owned handle or NULL. Integer 32000–96000 Hz, 1–32 voices. Release via ostf_synth_destroy(s) off the audio thread. One caller at a time. No KeysState import or change to Keys ABI 1.
- ostf_synth_patch(s, bank, program, engine, table) installs or replaces one of 128 slots when no voices are active. Bank = 128 × MSB + LSB, program 0–127. Slot zero initially maps 0/0 to saw. SYN_TABLE copies 1024 normalized samples, other engines require NULL. Reset before editing. SYN_FULL means no free slot.
- ostf_synth_process(s, left, right, frames, events, count) overwrites 1–4096 nonoverlapping aligned float frames per channel. Leave mix headroom. No limiter. Separate readable event storage, 0–256 events sorted by zero-based frame within the block. Equal offsets retain order. Set reserved and the unused Program Change byte to zero. NULL events only at zero count. No allocation, file I/O or locking in processing.
- MIDI 1.0 channels 1–16. Note On/Off, velocity zero, CC0/32 latched until Program Change, CC7/10/11, CC64, CC120/123. Existing notes keep their patch. Repeated notes release oldest held first. Steal oldest releasing voice then oldest active. Stolen notes have no persistent ID. CC changes and stealing can click. No pitch bend, SysEx, drum mapping or GM reset. Filter unsupported messages in the wrapper.
- SYN_OK is zero. SYN_ARGUMENT covers invalid setup or buffers. Invalid output geometry is untouched. Valid outputs with invalid event storage, SYN_MIDI (unsupported or malformed message) or SYN_UNMAPPED (unknown program) are silenced without advancing state. Call ostf_synth_reset(s) at transport discontinuities to clear voices, pedals and channel state while retaining patches.
- PolyBLEP saw with fixed low-pass, sine phase modulation at 2:1, linear cyclic interpolation and Karplus–Strong with integer delay. High notes may alias and string tuning is approximate. Preview symbols and sound may change.

## Windows 11 x64 · MSVC 2022 17.14.45 /O2 · 48 kHz

Independent C11 DLL consumer. QPC elapsed microseconds for 4096 back-to-back calls per row. 32 notes on 16 channels, eight per engine, retriggered every 64 calls. Nearest-rank p99. Late means elapsed over frames / 48000 seconds. No endpoint, CPU-time attribution or DAW test.

|Thread|Frames|Median µs|p99 µs|Max µs|Late|
|---|---:|---:|---:|---:|---:|
|Normal|64|29.1|102.4|5500.1|9|
|Normal|128|59.9|219.5|4466.7|1|
|Normal|480|227.8|2659.0|11198.9|1|
|MMCSS Audio|64|30.6|43.7|56.8|0|
|MMCSS Audio|128|60.8|87.2|2080.9|0|
|MMCSS Audio|480|229.5|320.2|2282.5|0|

One run per row. Background load varied. Ten power-of-two block sizes 1–512 matched the 4096-frame control exactly. Tests cover pedal, release, panic, invalid blocks, program rejection and nonzero engine output. Python ctypes rendered 576000 stereo frames in 128-frame blocks. The earlier Keys timing evidence applies only to Keys.
