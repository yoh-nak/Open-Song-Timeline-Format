# Instrument DSP 0.28.0-rc.7 · C11 synth preview

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/instrument-dsp/plugin/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/instrument-dsp/plugin/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/instrument-dsp/plugin/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/instrument-dsp/plugin/README.md)

[Español](#es)


[Shared tracks](#tracks) · [CC66](#cc66) · [Windows x64 CLAP](CLAP.md) · [Module](../../../../../../sdk/instrument-dsp/plugin/instrument.cpp) · [Saving host](../../../../../../sdk/instrument-dsp/plugin/clap_host.cpp) · [Recall reader](../../../../../../sdk/instrument-dsp/plugin/recall.py) · [State format](CLAP.md#state)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted

[API](../../../../../../sdk/instrument-dsp/plugin/synth.h) · [Source](../../../../../../sdk/instrument-dsp/plugin/synth.c) · [C11 host](../../../../../../sdk/instrument-dsp/plugin/host.c) · [Python host](../../../../../../sdk/instrument-dsp/plugin/listen.py) · [Build](../../../../../../sdk/instrument-dsp/plugin/build.cmd)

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

<a id="bend"></a>
## MIDI Pitch Bend · 0.28.0-rc.3

[Pitch test and WAV demo](../../../../../../sdk/instrument-dsp/plugin/bend.py) · [C11 host](../../../../../../sdk/instrument-dsp/plugin/host.c) · [Event](../../../../../../sdk/instrument-dsp/plugin/synth.h)

日本語 · 演奏中にチャンネル別に上下2半音まで音程を変えられます。中央は8192です。ベンドは指定フレームから5 msで変化し、ブロックをまたいで続きます。撥弦では弦の振動を残して遅延時間を変えます。旧版はこのメッセージを拒否します。

English · Bend held and new notes by up to two semitones either way per channel. Center is 8192. The 5 ms ramp starts at the event frame and spans calls. Strings change delay while retaining vibration. Earlier DLLs reject the message.

Español · Cada canal permite variar las notas activas y nuevas hasta dos semitonos en ambos sentidos. El centro es 8192. La transición de 5 ms empieza en el fotograma indicado y continúa entre bloques. La cuerda conserva la vibración al cambiar el retardo. Las DLL anteriores rechazan el mensaje.

简体中文 · 各通道的持续音和新音均可上下弯音两个半音，中心值为 8192。从事件帧开始用 5 毫秒过渡，可跨块延续。拨弦模型调整延迟时保留振动。旧版 DLL 拒绝此消息。

```c
/* Channel 2, held note, two events in a 512-frame callback. */
synth_event wheel[] = {{16,0xe1,127,127,0}, {320,0xe1,0,64,0}};
int result = ostf_synth_process(s,left,right,512,wheel,2);
```

Status 0xE0 through 0xEF selects channel 1 through 16. Value = a + 128 × b, both bytes 0–127. For values below 8192 divide the signed displacement by 8192, otherwise by 8191. Multiply by 200 for target cents. A linear frequency-ratio ramp takes ceil(rate/200) frames, including silent frames. The first step affects phase advance on the event frame. Retargeting uses the current ratio. Reset returns to center. Malformed data yields SYN_MIDI. Keep wheel messages out of blocks sent to rc.2 or earlier. No range negotiation or per-note expression.

Run `python "%EX%\bend.py"` beside the built DLL. The 12-second bend.wav plays a rise and a fall on saw, FM, table and string in turn. Relative pitch is measured at MIDI 69 against the same unbent voice. A normalized autocorrelation over 2048 frames starting at 100 ms uses parabolic interpolation. The acceptance limit is 2 cents for wheel values 0, 4096, 8193, 12288 and 16383. This does not certify absolute tuning. The string retains its original center tuning. Large bends change the delay read speed, so the transient may differ from a steady oscillator.

|Rate Hz|Maximum relative error in cents|
|---:|---:|
|32000|0.26210|
|44100|0.20380|
|48000|0.10866|
|96000|0.06526|

The 4096-frame control matched widths 1, 63, 128, 257 and 512 exactly. Tests cover retargeting, return to center, channel isolation, reset, delay wrap and reuse. Both rc.2 demo WAVs matched byte for byte without bends.

<a id="automation"></a>
## CC74 / CC72 · 0.28.0-rc.2

[Controller test and audio demo](../../../../../../sdk/instrument-dsp/plugin/automation.py) · [MIDI event layout](../../../../../../sdk/instrument-dsp/plugin/synth.h)

日本語 · CC74で鋸歯状波のフィルター、FMの変調量、波表の倍音、弦の減衰を調整します。CC72は離鍵後の余韻を変えます。各チャンネルの初期値は両方とも64です。イベント位置から5 msかけて変化し、途中の再指定は現在値から始まります。旧版ではこの2つのCCを拒否します。

English · CC74 changes saw filtering, FM depth, table harmonics and string damping. CC72 sets release. Both start at 64 per channel. Each change ramps from the current value over 5 ms starting on the event frame. Older rc.1 rejects these CCs.

Español · CC74 ajusta el filtro de sierra, la profundidad FM, los armónicos de la tabla y la amortiguación de la cuerda. CC72 controla la liberación. Ambos parten de 64 por canal. Cada cambio comienza en el fotograma indicado desde el valor actual y tarda 5 ms. La versión rc.1 rechaza estos controles.

简体中文 · CC74 控制锯齿波滤波、FM 深度、波表谐波和弦阻尼。CC72 控制释音。每个通道的初值均为 64。从事件所在帧起，用 5 毫秒从当前值过渡到目标值。旧版 rc.1 拒绝这两个控制器。

```c
/* In a 128-frame callback, brighten channel 2 and extend its release. */
synth_event controls[] = {{16,0xb1,74,110,0}, {96,0xb1,72,96,0}};
int result = ostf_synth_process(s,left,right,128,controls,2);
```

Use 0–127. At 48 kHz a change at offset 16 takes its first step there and reaches its target 239 frames later. Ramps span calls and silence. Repeating a target does not restart it. Reset clears ramps. CC72 values 0, 64, 127 correspond to linear decay from full level in 5, 40, 320 ms. Changing CC72 during release changes the remaining slope. Positive CC74 mixes the table at twice the frequency. Negative CC74 filters it. For strings the feedback changes after excitation. The event layout is unchanged. Keep the rc.1 event subset when targeting older DLLs.

Run `python "%EX%\automation.py"` beside the DLL. The peak-normalized automation.wav gives each engine three seconds, moving from dark to bright with increasing release. The test checks 32, 44.1, 48 and 96 kHz, widths 1, 63, 128, 257 and 512 against a 4096-frame control, untouched channel, reset and release lengths (±12 frames). The original listen.py WAV without automation matched rc.1 byte for byte.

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
- MIDI 1.0 channels 1–16. Note On/Off, velocity zero, CC0/32 latched until Program Change, CC7/10/11, CC64/66, CC72/74, CC120/123. Existing notes keep their patch. Repeated notes release oldest held first. Steal oldest releasing voice then oldest active. Stolen notes have no persistent ID. Instant gain/pan changes and stealing can click. Pitch bend is fixed at ±2 semitones. No SysEx, drum mapping or GM reset. Filter unsupported messages in the wrapper.
- SYN_OK is zero. SYN_ARGUMENT covers invalid setup or buffers. Invalid output geometry is untouched. Valid outputs with invalid event storage, SYN_MIDI (unsupported or malformed message) or SYN_UNMAPPED (unknown program) are silenced without advancing state. Call ostf_synth_reset(s) at transport discontinuities to clear voices, pedals and channel state while retaining patches.
- [Development saw measurements](../../../../../../tools/audio_quality/SAW.md) · PolyBLEP saw with a variable low-pass and a transition to band-limited harmonics from 12.5% to 16% of sample rate, sine phase modulation at 2:1, linear cyclic interpolation and Karplus–Strong with fractional delay during bends. High notes may alias and string tuning is approximate. Preview symbols and sound may change.

## C11 rc.3 benchmark · Windows 11 x64 · MSVC 2022 17.14.45 /O2 · 48 kHz

Independent C11 DLL consumer. QPC elapsed microseconds for 4096 back-to-back calls per row. 32 notes on 16 channels, eight per engine, retriggered every 64 calls. Other calls send CC74 at offset zero, a pitch wheel message halfway through and CC72 on the last frame on all channels. Nearest-rank p99. Late means elapsed over frames / 48000 seconds. No endpoint, CPU-time attribution or DAW test.

|Thread|Frames|Median µs|p99 µs|Max µs|Late|
|---|---:|---:|---:|---:|---:|
|Normal|64|46.4|211.7|8812.7|18|
|Normal|128|93.6|408.6|6214.3|17|
|Normal|480|352.75|5517.2|28933.6|9|
|MMCSS Audio|64|47.1|70.4|96.4|0|
|MMCSS Audio|128|93.3|137.5|2125.0|0|
|MMCSS Audio|480|347.4|2365.2|2468.0|0|

One run per row. Background load varied. Ten power-of-two block sizes 1–512 matched the 4096-frame control exactly. Tests cover pedal, release, panic, invalid blocks, program rejection and nonzero engine output. Python ctypes rendered 576000 stereo frames in 128-frame blocks. The earlier Keys timing evidence applies only to Keys.

<a id="cc66"></a>
## Sostenuto · CC66 · 0.28.0-rc.7

[WASAPI · CC66 · develop](CLAP.md#pedal-replay)

**日本語**　低音を押したままCC66を64以上にすると、その瞬間に押していた音だけを離鍵後も保持します。後から弾いた音や同じ鍵の再打鍵は通常どおり離せます。63以下で解除します。CC64も踏んでいる場合は両方を離すまで保持します。チャンネルごとに独立し、リセットと状態復元で解除されます。旧版のC11はCC66を拒否し、CLAPは無視します。

**English** Hold a bass note, raise CC66 to 64–127 and release the key. Only voices with keys down at that transition remain latched. Later notes and retriggers release normally. Values 0–63 lift the pedal. A released voice held by both CC64 and CC66 waits for both pedals to lift. Each channel is independent. Reset and setup restore clear both pedals. Earlier C11 rejects CC66 and earlier CLAP ignores it.

**Español** Mantenga una nota grave, suba CC66 a 64–127 y suelte la tecla. Solo se retienen las voces pulsadas en esa transición. Las notas posteriores y las repeticiones se sueltan normalmente. Valores de 0 a 63 levantan el pedal. Si también actúa CC64, suelte ambos. Cada canal es independiente. Reiniciar o restaurar borra ambos pedales. Antes C11 rechazaba CC66 y CLAP lo ignoraba.

**简体中文**　按住低音，将 CC66 提升至 64–127 后松键。仅在切换时按住的声部被保持。之后弹奏或重复触键的音正常释放。0–63 抬起踏板。若 CC64 也在保持该音，需松开两个踏板。各通道独立，重置或恢复设置会清除踏板状态。旧版 C11 拒绝 CC66，CLAP 忽略它。

```c
/* Channel 1, one 128-frame call. Release begins at frame 127. */
synth_event pedal[] = {{0,0x90,48,96,0}, {32,0xb0,66,127,0},
                       {64,0x80,48,0,0}, {127,0xb0,66,0,0}};
int result = ostf_synth_process(s,left,right,128,pedal,4);
```

Equal offsets follow input order. Repeated high CC66 values do not capture new voices. CC123 releases keys subject to both pedals. CC120 silences voices immediately. A stolen voice loses its latch. The 8-byte event and the 132-byte CLAP setup revision 1 are unchanged. CC66 is transient MIDI and adds no automation parameter. Existing release curves and latency diagrams still apply.

Build both modules in one empty directory with build.cmd and clap-build.cmd as above, then run `python PATH_TO_PLUGIN/pedals.py` without -O. [Test cases](../../../../../../sdk/instrument-dsp/plugin/pedals.py) compare the output against explicit key releases at the same frame with zero tolerance. Windows 11 x64, MSVC 2022 /O2, Python 3.12. Four engines, C11 at 32/44.1/48/96 kHz with 128-frame partitions and CLAP at 48 kHz with 127-frame partitions. The separate 1024-packet MMCSS Audio smoke test uses the standard workload without CC66. No DAW or GM/GM2 claim.

<a id="tracks"></a>
## Shared tracks · develop · rc.7

[Automation at stop](CLAP.md#automation-restart) · [WASAPI restart](CLAP.md#route-restart) · [Stopped routing](CLAP.md#reroute) · [16 tracks · WASAPI](CLAP.md#track-replay) · [Host merge](../../../../../../sdk/instrument-dsp/plugin/track_merge.h) · [C11 example](../../../../../../sdk/instrument-dsp/plugin/tracks.c) · [CLAP comparison](../../../../../../sdk/instrument-dsp/plugin/tracks.py)

**日本語**　1つの音源を複数トラックで共有します。各トラックに0〜15の異なる送信先を割り当て、ブロックごとに時刻順で統合して1回処理します。元のMIDIチャンネルは送信先に置き換えます。演奏中は割り当てを固定してください。同じ鍵を弾く2トラックのうち片方だけを停止するには、そのトラックにCC64、CC66、CC123を順に値0で送ります。余韻は残ります。即時消音にはCC120を使います。32音の発音枠は全トラックで共有します。

**English** Assign each track a unique destination from 0 to 15 on one synth. The example replaces the source channel, merges by frame and renders once per block. Keep routes stable throughout playback. To stop one track while another holds the same key, send CC64, CC66 and CC123 with value zero to the first track in that order. Release tails continue. CC120 silences immediately. All tracks share the 32-voice pool.

**Español** Asigne a cada pista un destino distinto de 0 a 15 en un sintetizador. El ejemplo sustituye el canal original, ordena los eventos por fotograma y procesa una vez por bloque. Mantenga las rutas durante la reproducción. Para detener una pista sin afectar la misma tecla en otra, envíe CC64, CC66 y CC123 con valor cero en ese orden. La cola continúa. CC120 silencia de inmediato. Las pistas comparten 32 voces.

**简体中文**　多条轨道共享一个音源。为各轨指定不同的目标通道 0–15，替换源通道，按帧合并，每块处理一次。播放时保持路由不变。两轨按下相同琴键时，可向其中一轨依次发送值为零的 CC64、CC66 和 CC123，使该轨进入释音。CC120 立即静音。全部轨道共享 32 个声部。

```c
track_input routes[] = {{15, a, a_count}, {2, b, b_count}};
track_block block;
int status = merge_tracks(&block, frames, routes, 2);
if (status == SYN_OK)
    status = ostf_synth_process(s, left, right, frames, block.events, block.count);
```

The static host helper uses caller storage and no heap allocation. Each input is a sorted single-part stream. Equal frame offsets follow array order, then original order. No event is deduplicated. Empty blocks advance the synth. The merge accepts 1–4096 frames and up to 256 events in total. A duplicate or invalid destination returns SYN_ARGUMENT, excess events SYN_FULL, invalid ordering, offsets or message structure SYN_MIDI. On failure discard the block, silence the outputs and reset or resynchronize before resuming so a lost note-off cannot leave a voice active. The DSP still validates controller support and patch selection. Gain, pedals and program are channel state. Voice stealing and the stereo mix are shared. No same-channel track isolation, GM/GM2 bank or separate audio buses.

In an empty MSVC x64 build directory with the public rc.7 DLL, import library and CLAP module, set SRC to the develop plugin source directory. The example writes tracks.events and tracks.f32. Run Python without -O.

```cmd
cl /nologo /O2 /W4 /WX /std:c11 "%SRC%\tracks.c" ostf_synth.lib /Fe:tracks.exe
tracks.exe
python "%SRC%\tracks.py"
```

Windows 11 x64, MSVC 2022 17.14.45, Python 3.12, 48 kHz offline. Two hard-panned tracks, saw and FM, 16 events, 8192 stereo frames matched byte for byte across C11 (4096) and CLAP (127). The right track matched its solo render. C11 also matched a manually ordered 512-frame block with 16 tracks, 32 voices and 256 events. No DAW or timing test. The develop example adds no exported symbol and is absent from the published rc.7 ZIP.
