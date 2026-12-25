# OSTF Synth 0.28.0-rc.7 · Windows x64 CLAP preview

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/instrument-dsp/plugin/CLAP.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/instrument-dsp/plugin/CLAP.md) [![Español](../../../../../images/nav/lang-es.svg)](CLAP.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/instrument-dsp/plugin/CLAP.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/instrument-dsp/plugin/CLAP.md)

[Español](#es)


[Shared tracks](README.md#tracks) · [CC66 · Sostenuto · 0.28.0-rc.7](README.md#cc66) · [日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted

<a id="ja"></a>
## 日本語

OSTFSynth.clap をホストがスキャンする CLAP フォルダーに置き、再スキャン後にインストゥルメントとして読み込みます。MIDI 1.0 を有効にしてノートを送ります。初期音色は鋸歯状波です。各チャンネルで下表の Program Change をノートより先に送ってください。ホストがCLAPの状態を保存すると、16チャンネルの音色、音量、パン、エクスプレッション、明るさ、余韻を復元できます。発音中の音、ペダル、ベンドはリセットします。専用画面はありません。実 DAW は未検証です。独立ホストで期限超過を観測しました。

<a id="en"></a>
## English

Place OSTFSynth.clap in a CLAP folder scanned by the host. Rescan, insert OSTF Synth as an instrument and send MIDI 1.0. The default is saw. Send the program before the first note on each channel. CLAP state restores the program, volume, pan, expression, brightness and release on all 16 channels. Voices, pedal and bend reset. No editor. DAW operation is unverified. The standalone probe missed deadlines.

<a id="es"></a>
## Español

Coloque OSTFSynth.clap en una carpeta CLAP que examine el anfitrión. Vuelva a explorar, inserte OSTF Synth como instrumento y envíe MIDI 1.0. La onda inicial es de sierra. Envíe el programa antes de la primera nota de cada canal. El estado CLAP restaura programa, volumen, panorama, expresión, brillo y liberación en los 16 canales. Se reinician voces, pedal y rueda de tono. Sin editor. Sin verificar en DAW. Se superaron los plazos en la prueba independiente.

<a id="zh"></a>
## 简体中文

将 OSTFSynth.clap 放入宿主扫描的 CLAP 文件夹。重新扫描并加载 OSTF Synth 乐器，发送 MIDI 1.0。默认波形为锯齿波。各通道先发送音色切换，再发送音符。CLAP 状态可恢复 16 个通道的音色、音量、声像、表情、亮度和释音。重置发声、踏板和弯音。无编辑器。尚未验证实际 DAW。独立宿主测试出现超时。

|Program Change (wire byte)|日本語|English|Español|简体中文|
|---:|---|---|---|---|
|0|鋸歯状波|Saw|Sierra|锯齿波|
|1|FM|FM|FM|FM|
|2|波表|Wavetable|Tabla de ondas|波表|
|3|撥弦|Plucked string|Cuerda pulsada|拨弦|

```mermaid
flowchart LR
 A[MIDI 1.0 port 0] --> B[16 channels]
 B --> C[32 shared voices]
 C --> D[Float32 stereo]
```

<a id="controls"></a>
## CLAP parameters · 0.28.0-rc.6

日本語 · ホストのオートメーション一覧で Channel 01～16 を開きます。例えば Channel 02 の Program を FM に設定し、Brightness を 20 から 110 へ動かすと、演奏中に変調量が変わります。音色変更は次の発音から、明るさと余韻は5 msかけて反映します。保存形式は rc.5 と共通です。

English · Select Channel 01–16 in the host automation list. Set Channel 02 Program to FM and move Brightness from 20 to 110 to change modulation depth while playing. Program affects new notes. Brightness and Release ramp over 5 ms. State layout is shared with rc.5.

Español · En la lista de automatización elija Channel 01–16. Seleccione FM en Program del Channel 02 y mueva Brightness de 20 a 110 para cambiar la profundidad de modulación. Program afecta a las notas nuevas. Brightness y Release cambian durante 5 ms. Se conserva el formato de estado de rc.5.

简体中文 · 在宿主自动化列表中选择 Channel 01–16。将 Channel 02 的 Program 设为 FM，演奏时把 Brightness 从 20 调到 110 可改变调制深度。音色切换从新音符开始生效。亮度与释音在 5 毫秒内过渡。状态格式与 rc.5 相同。

|Field|Host name|Range|Initial|MIDI equivalent|
|---:|---|---|---:|---|
|0|Program|0–3|0|Program Change|
|1|Volume|0–127|100|CC7|
|2|Pan|0–127|64|CC10|
|3|Expression|0–127|127|CC11|
|4|Brightness|0–127|64|CC74|
|5|Release|0–127|64|CC72|

```mermaid
flowchart LR
 A[Host parameter] --> C[Ordered frame events]
 B[MIDI] --> C
 C --> D[16 channels]
 D --> E[Stereo output]
 D --> F[State 1]
```

[Implementation](../../../../../../sdk/instrument-dsp/plugin/clap_controls.hpp) · [Independent test](../../../../../../sdk/instrument-dsp/plugin/clap_controls_test.hpp)

Query CLAP_EXT_PARAMS. Stable IDs in this preview are 0x1000 + 8 × (channel − 1) + field. Fields 6 and 7 are reserved. For example 0x100C controls channel 2 brightness. Send CLAP_EVENT_PARAM_VALUE with note_id, port_index, channel and key all −1. Values are plain stepped numbers, clamped and truncated. Unknown IDs, nonfinite values and note-specific changes are ignored. No modulation extension. Time offsets are relative to the block. Equal offsets use input order. Gain and pan changes are immediate and may click.

Use flush for edits outside process, never concurrently with it. Times are ignored during flush, which accepts up to 4096 headers. A mapped MIDI change produces CLAP_EVENT_DONT_RECORD feedback with its original offset. Host automation is not echoed. A rejected output event requests a main-thread value rescan when the host supports it. State load requests a value rescan. Older rc.5 hosts can restore the same 132-byte setup but the rc.5 module does not expose automation lanes. Keep automation in the host project.

The Windows x64 probe enumerated all 96 controls, round-tripped every legal display value, verified inactive and active flush and compared parameter changes to MIDI across the 4096-frame split. All 8192 stereo float frames matched at 48 kHz. A further block contained 8192 parameter changes and one MIDI CC in both final-frame orders. This checks rendering correctness, not processing deadlines.

## Contract

- ID `org.ostf.instrument.synth`. One MIDI 1.0 input, one main stereo float32 output, no audio input. No separate synth DLL. Host owns device and scheduling. No CLAP native note dialect, MIDI 2, MPE, GUI or GM/GM2 bank.
- Port 0 takes Note On/Off, CC7/10/11/64/66/72/74/120/123, Pitch Bend ±2 semitones and local Program Change 0–3. Ignore other controls, bank selects, unrelated messages, ports and programs. Some hosts display programs as 1–4. At offset 0 send C0 01 then 90 45 64 to play FM A4 on channel 1. Send 80 45 00 to release.
- Process in sorted frame order. Keep simultaneous events in input order. Split requests over 4096 frames internally. Up to 65536 input headers and 256 accepted MIDI messages per process callback. Invalid timing, malformed MIDI payloads and overload return CLAP_PROCESS_ERROR, silence valid stereo output and reset voices and transient controls. Stop/start retains voices. Reset and deactivation clear voices but retain the channel setup.
- CLAP activation accepts finite 1000–1000000 Hz including fractional rates. This is an input bound, not a quality guarantee. Delay storage scales with rate at activation. Notes whose fundamental could reach Nyquist at maximum bend are ignored. The separate C11 DLL retains integer 32000–96000 Hz. No allocation or device calls in the audio callback.

## Build and check

Use an empty folder in the VS 2022 x64 Developer Command Prompt. Set EX to the source plugin folder. Use the [official MIT CLAP headers](https://github.com/free-audio/clap/tree/29ffcc273be7c7c651f6c9953b99e69700e2387a) 1.2.7. No SDK libraries are linked. Retain both license files with the module. The [validator](https://github.com/free-audio/clap-validator/releases/tag/0.4.1) is an optional separate test tool.

```bat
git clone --depth 1 --branch 1.2.7 https://github.com/free-audio/clap.git clap-sdk
set "CLAP_SDK=%CD%\clap-sdk"
call "%EX%\clap-build.cmd"
call "%EX%\clap-test.cmd"
python "%EX%\recall.py"
certutil -hashfile clap-demo.wav SHA256
clap-validator validate "%CD%\OSTFSynth.clap"
```

Windows 11 x64, MSVC 2022 17.14.45, instrument probe 1. The host loads the module dynamically with no DSP linkage. At 48 kHz, widths 1, 63, 128, 257, 512, 4096, 4097 and 8192 produced the same 576000 stereo PCM16 frames as the published C11 synth demo. WAV SHA-256 `a9e34e72e45e2166f04d3b636f154554fbc5fa23dfbb8377d6f24892f179f5e3`. Also checked offset 4096, stop/resume, reset, event overflow, unordered events and recovery. clap-validator 0.4.1 reported 33 passed, 0 failed, 0 warnings, 11 skipped. Skips are not coverage. No physical audio endpoint or third-party DAW was tested.

<a id="state"></a>
## CLAP state 1 · 0.28.0-rc.5

日本語 · 保存ホストはメインスレッドで CLAP_EXT_STATE の save を呼びます。復元側はプラグイン ID を確認し、load 後に再保存して照合します。再生中の変更は次のブロック境界で適用されます。保存対象は最後に処理した設定値です。rc.4 には保存機能がないため、初回は音色とコントローラーを MIDI で指定してください。

English · Call save on the main thread. Check the plug-in ID before load and compare a fresh save afterwards. Running instances apply a complete pending setup at a block boundary. Save captures the last processed targets. For rc.4 projects, replay the original MIDI setup once because that version did not save state.

Español · Guarde desde el hilo principal. Compruebe el ID antes de cargar y compare el estado guardado de nuevo. Durante la reproducción, los valores de destino se aplican al inicio de un bloque. Para proyectos rc.4, reenvíe la configuración MIDI original una vez porque esa versión no guardaba el estado.

简体中文 · 主线程调用保存。加载前检查插件 ID，加载后重新保存并比对。播放中在块边界应用完整设置，保存最近处理的目标值。rc.4 未保存状态，首次打开旧工程需重发原 MIDI 设置。

|Bytes|Meaning|
|---|---|
|0–30|ASCII `CLAP:org.ostf.instrument.synth` with terminating NUL|
|31|Layout revision 1|
|32–127|16 channels in order, each program 0–3, CC7, CC10, CC11, CC74, CC72 (0–127)|
|128–131|Little-endian CRC-32 over bytes 0–127, accidental damage detection only|

Use exact format and namespace, plug-in ID and layout revision. No KeysState conversion. Hosts own their own IDs. CLAP returns a boolean for load/save. The host distinguishes missing module, absent extension and ID mismatch before load. The reader fixture reports missing, unsupported, format, id, revision, corrupt, apply and verify. Invalid ranges count as corrupt. Host stubs exercise apply and verify failures. Reject short, trailing or invalid records without changing settings. Compare a new save to detect readback mismatch. A pending save reflects the accepted setup before rendering. The audio thread rechecks the applied fields, with process failure on mismatch. A load racing a callback can take effect one block later. A newer pending load supersedes the previous one. Save can return false under contention. Retry from the main thread. No active notes, delay memory, automation progress, bend, pedal or host routing in the record. Ramps resume at their targets.

Run the commands above in order with Python 3.10+ without optimization. The C++ host writes setup.bin in up to seven-byte chunks, recall.events as decimal frame/status/data tuples and recall.f32 as planar little-endian float32. The independent Python CLAP consumer reads three bytes at a time and compares the same 32 events in 127-frame calls against one 8192-frame call. At 48 kHz on Windows x64, all 8192 stereo frames matched bit for bit. Nine malformed states, two stream failures and 256 concurrent load/save pairs per run were tested in ten runs. The writer fills an inactive bank before publishing it, so a paused write leaves the previous setup available. This is an offline functional check, not a deadline test.

<a id="timing"></a>
## CLAP timing · Instrument probe 1 · 2026-12-23

[Reroute](#reroute) · [16 tracks](#track-replay) · [CC66 WASAPI](#pedal-replay) · [CLAP blocks](#slices) · [120 s](#sustained) · [MMCSS](#mmcss) · [WASAPI](#wasapi) · [Periodic playback / 周期再生 / Reproducción periódica / 周期播放](#paced)

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · CLAP 1.2.7 · OSTFSynth.clap 0.28.0-rc.6
SHA-256 `2d02ffdd36f1f4710eb429510c7da9c224b6c55543cb0b4a3c306beb1c47c4f8`

`clap-build.cmd` → `clap-test.cmd` → `clap_host.exe --timing` → `timing-{64,128,480}.csv`

**日本語**　計測には develop の試験ホストを使用します。rc.6 ZIP にこのオプションはありません。空の作業フォルダーで上記を実行します。48 kHz、16チャンネル、32音、4音色。64ブロックごとに再打鍵し、他のブロックでは先頭にCC74、中央にベンド、末尾にCC72を送ります。各条件で64ブロックの予熱後、休止を挟まず4096回測定しました。全条件で期限を超えた回があります。実DAWや音声デバイスでの音切れは未確認です。合計の差にはCPU時間の丸め誤差が含まれ、個別のOS待ち時間は特定できません。

**English** Use the develop host in an empty working directory. The rc.6 ZIP predates this option. At 48 kHz, retrigger 32 voices on 16 channels across four programs every 64 blocks. Other blocks carry CC74 at frame zero, bend halfway and CC72 on the last frame, 48 events per call. After 64 warm-up calls per width, run 4096 unpaced calls. All widths missed deadlines. DAW and device dropouts were not tested. The aggregate residual includes CPU accounting error and cannot isolate per-block OS waits.

**Español** Use el anfitrión de develop en una carpeta vacía. El ZIP rc.6 es anterior a esta opción. A 48 kHz se reactivan 32 voces en 16 canales con cuatro programas cada 64 bloques. Los demás llevan CC74 al inicio, inflexión a mitad y CC72 al final. Tras 64 bloques de calentamiento se miden 4096 sin pausas por tamaño. Hubo retrasos en todos. Sin prueba de cortes en DAW o dispositivo. La diferencia total incluye el redondeo del tiempo de CPU y no separa la espera del sistema por bloque.

**简体中文**　在空目录中使用 develop 的测试宿主。rc.6 ZIP 尚无此选项。48 kHz、16 通道、32 声部、4 种音色，每 64 块重新触发。其他块在首帧、中间和末帧分别发送 CC74、弯音和 CC72。每种块长预热 64 块后连续测量 4096 块。所有块长均出现超时，未测试实际 DAW 或设备的音频中断。总差值包含 CPU 计时误差，无法分离每块的系统等待时间。

| Frames | Deadline µs | Median µs | p99 µs | Max µs | Late / 4096 | Thread cycles median / p99 / max | Cycles at max µs |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 64 | 1333.33 | 51.1 | 1289.2 | 81482.3 | 40 | 172713 / 276792 / 545494 | 235284 |
| 128 | 2666.67 | 103.3 | 6481.5 | 119518.9 | 77 | 340492 / 444342 / 1109020 | 397282 |
| 480 | 10000 | 379.4 | 15335.9 | 171861.2 | 64 | 1204535 / 1495554 / 2635580 | 1232376 |

| Frames | Loop wall ms | Thread CPU ms | Wall − CPU ms |
|---:|---:|---:|---:|
| 64 | 637.717 | 250.000 | 387.717 |
| 128 | 1614.914 | 468.750 | 1146.164 |
| 480 | 4381.841 | 1437.500 | 2944.341 |

[Measurement code](../../../../../../sdk/instrument-dsp/plugin/clap_timing.hpp) uses QueryPerformanceCounter around process and QueryThreadCycleTime around both counter reads. Cycles are reported without time conversion. Median averages the middle pair. p99 uses nearest rank. A miss means elapsed time strictly exceeds frames / 48000 seconds. Loop totals include host work between calls. GetThreadTimes adds kernel and user time with [coarse accounting](../HOST_REALTIME.ja.md). CSV writing and sorting follow the timed loop. Use a fresh directory because each run replaces the CSV files.

<a id="paced"></a>
### Periodic playback · develop · Windows 11 x64

`clap_host.exe --paced` → `paced-{64,128,480}.csv` → `python PATH_TO_PLUGIN/paced.py`

**日本語**　上記と同じビルド、音源、48 kHz・32音の負荷を使い、空の作業フォルダーで実行します。PATH_TO_PLUGIN は develop の [試験スクリプト](../../../../../../sdk/instrument-dsp/plugin/paced.py) があるフォルダーです。64回の予熱後、Windows の高分解能タイマーで4096回の呼び出しを予定します。遅延しても予定をずらさず全ブロックを処理します。開始時点で期限に達した回、期限前に開始して処理が1周期を超えた回、開始遅延と処理の合計で超えた回に分けました。開始遅延には前の処理の遅れとホストの準備も含みます。実機の音切れやOS待ち時間は測っていません。

**English** Use the same build, binary and 48 kHz, 32-voice workload as above. Run in an empty directory with PATH_TO_PLUGIN pointing to the develop host sources. After 64 warm-ups a Windows high-resolution waitable timer targets 4096 absolute offsets from the first measured block. Never skip or rebase. A block misses if it finishes strictly after its scheduled end. Count it once, first as expired at entry, otherwise as a call longer than one period, otherwise as a combined delay. Start delay includes backlog and host preparation. Timer waits are outside process and included in loop totals. Neither device dropouts nor OS wait durations were measured.

**Español** Use la misma compilación a 48 kHz con 32 voces en una carpeta vacía. PATH_TO_PLUGIN apunta al código del anfitrión de develop. Tras 64 llamadas de calentamiento, el temporizador de alta resolución de Windows programa 4096 bloques sin saltos ni reajustes. Cada retraso se cuenta una vez por orden de prioridad. El plazo ya venció al inicio, la llamada superó un período o la suma de demora y procesamiento agotó el margen. La demora incluye trabajo pendiente y preparación. No se midieron cortes de dispositivo ni esperas del sistema.

**简体中文**　在空目录中使用上述构建和 48 kHz、32 声部负载，PATH_TO_PLUGIN 指向 develop 测试宿主源码目录。预热 64 次后，Windows 高分辨率计时器按固定时间表运行 4096 块，不跳块、不重设起点。每次超时按顺序只计一类，分别为开始时已到期、调用本身超过一周期、开始延迟与处理时间合计超时。开始延迟包括积压和宿主准备。未测量设备断音或系统等待时间。

| Frames | On time | Missed | Expired at entry | Long call after timely entry | Combined |
|---:|---:|---:|---:|---:|---:|
| 64 | 531 | 3565 | 3543 | 3 | 19 |
| 128 | 788 | 3308 | 3270 | 10 | 28 |
| 480 | 2772 | 1324 | 1253 | 10 | 61 |

| Frames | Start delay µs median / p99 / max | Process µs median / p99 / max | Finish from scheduled start µs median / p99 / max | All calls over one period |
|---:|---:|---:|---:|---:|
| 64 | 9432.467 / 85584 / 115134.467 | 55 / 1113.7 / 22215.4 | 9536.133 / 85632.9 / 115189.967 | 39 |
| 128 | 8867.733 / 72682.933 / 104403.467 | 107.5 / 3519.6 / 40684.5 | 9090.483 / 73797.867 / 104522.667 | 52 |
| 480 | 3523.4 / 68686.6 / 145674.6 | 400.1 / 6843.6 / 100432.6 | 4229.65 / 70383.6 / 151641.8 | 24 |

The last column includes calls already expired at entry. Do not add it to the first table. Loop wall / coarse thread CPU totals in ms were 5468.917 / 328.125, 10927.443 / 437.500 and 40950.858 / 1515.625 respectively. The subsequent unpaced control run had 16, 28 and 5 calls longer than a period. The timer simulation has no audio device or driver callback. The existing rc.6 source ZIP remains unchanged.

<a id="wasapi"></a>
### WASAPI · Instrument probe 1 · develop

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · CLAP 1.2.7 · OSTFSynth.clap 0.28.0-rc.6 · Python 3.12

`clap-build.cmd` → `clap-test.cmd` → `clap_host.exe --wasapi` → `python PATH_TO_PLUGIN/wasapi.py`

**日本語**　空の作業フォルダーで develop の試験ホストをビルドします。PATH_TO_PLUGIN は [集計スクリプト](../../../../../../sdk/instrument-dsp/plugin/wasapi.py) のあるフォルダーです。既定の出力を共有モードで開き、WASAPI の通知ごとに空き容量に合わせて CLAP を処理します。48 kHz、ステレオ、16チャンネル、32音で、512ブロック処理後に停止・リセットして再開しました。生成した音声を左右交互に格納し、デバイスには無音として渡します。全1024ブロックで無音化前の信号を確認しました。超過は処理時間がそのブロックの音声の長さを超えた回数です。残量ゼロや超過だけでは音切れは判定できません。実 DAW での再生は未検証です。

**English** Build the develop probe in an empty working directory. PATH_TO_PLUGIN points to the directory containing [wasapi.py](../../../../../../sdk/instrument-dsp/plugin/wasapi.py). The [host](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) waits for shared-mode events on the default console render endpoint and fills the available frames. Two 512-block passes at 48 kHz stereo use the 16-channel, 32-voice workload above with stop, reset and restart between passes. All 1024 blocks had finite, nonzero signal before silent submission. Interleaved samples are released with AUDCLNT_BUFFERFLAGS_SILENT. A duration over the rendered span or zero queued frames alone cannot establish audible dropout. No DAW was tested.

**Español** Compile el anfitrión de develop en una carpeta vacía. PATH_TO_PLUGIN es el directorio del script. Cada aviso de la salida predeterminada compartida activa el procesamiento de los cuadros libres a 48 kHz en estéreo, con 16 canales y 32 voces. Se detuvo, reinició y reanudó el flujo entre dos tandas de 512 bloques. Los 1024 bloques tenían señal antes de entregarse en silencio. Superar la duración del bloque o encontrar la cola vacía no demuestra cortes audibles. No se probó en DAW.

**简体中文**　在空目录构建 develop 测试宿主。PATH_TO_PLUGIN 指向脚本所在目录。默认输出以共享模式发送事件，宿主按空闲帧数调用 CLAP。48 kHz 立体声、16 通道、32 声部，运行两轮各 512 块，期间停止、重置并重启。全部 1024 块在静音提交前均有信号。处理时间超过块时长或队列为空均不能单独证明可听断音。未在实际 DAW 中验证。

| Frames | Blocks | Zero padding | Process µs median / p99 / max | Wake to release µs median / p99 / max | Over span process / release |
|---:|---:|---:|---:|---:|---:|
| 480 | 1017 | 0 | 409.700 / 3188.300 / 70348.600 | 424.100 / 3201.900 / 70363.000 | 3 / 3 |
| 576 | 2 | 0 | 471.750 / 473.600 / 473.600 | 478.900 / 480.600 / 480.600 | 0 / 0 |
| 960 | 3 | 0 | 879.000 / 1160.400 / 1160.400 | 895.700 / 3742.500 / 3742.500 | 0 / 0 |
| 1056 | 2 | 2 | 2232.400 / 2563.400 / 2563.400 | 2304.550 / 2581.400 / 2581.400 | 0 / 0 |
| All | 1024 | 2 | 410.350 / 3188.300 / 70348.600 | 424.400 / 3282.300 / 70363.000 | 3 / 3 |

The shared mix was stereo 48 kHz, capacity 1056 frames, default period 10 ms. Five full-buffer wakes were skipped. Intervals between serviced wakes within each pass were 10002.1 / 16989.0 / 70365.9 µs (median / nearest-rank p99 / max). QPC measures elapsed time including preemption. The two over-span columns overlap. Each compares against frames / 48000 seconds, independent of remaining queue time. No CPU or scheduler attribution. Small groups describe individual observations only.

Each successful run replaces `wasapi.csv` after stopping. Use a fresh directory. No endpoint, unsupported format, capacity above 8192 frames or a two-second event timeout fails the probe. There is no timer fallback. The rc.6 ZIP predates the host option.

<a id="mmcss"></a>
### WASAPI · MMCSS Audio · 2026-12-24

**日本語**　上記の develop 用ビルドを使います。通常の `--wasapi` に加え、`--wasapi-mmcss` ではホストの処理スレッドを各再生区間だけ MMCSS の Audio に登録し、停止後に解除します。登録失敗時は試験を中止します。プラグインは優先度を変更しません。各回の CSV を別名で保存します。残量が正の場合、残りの音声時間から残量取得直後〜送出完了の経過時間を引き、余裕がゼロ以下になった回を推定しました。最初から空の回は別集計です。CPUサイクル数は時間に換算していません。短時間の無音試験で、実際の音切れやOSの待ち時間、DAWでの効果は未確認です。

**English** Use the develop build above. The optional mode registers only the host thread with MMCSS Audio for each pass, reverts on stop and fails if registration fails. The plug-in sets no scheduling policy. Keep each CSV separately. For positive padding, estimate margin as queued duration minus time from just after the padding read to release completion. Count nonpositive margins separately from initially empty queues. Thread cycles are raw counts. These short silent trials cannot establish audible dropouts, OS wait time or DAW performance.

**Español** Use la compilación de develop indicada arriba. El modo opcional registra el hilo del anfitrión en MMCSS Audio durante cada tanda y revierte el registro al parar. Si falla el registro, se cancela la prueba. El complemento no cambia la prioridad. Guarde cada CSV por separado. Al tiempo de audio en cola se le resta el tiempo desde la lectura hasta la entrega. Los márgenes estimados no positivos se cuentan aparte de las colas vacías al inicio. Los ciclos no se convierten a tiempo. Sin medir cortes audibles, espera del sistema ni rendimiento en DAW.

**简体中文**　使用上述 develop 构建。可选模式只在每轮播放时将宿主线程注册到 MMCSS Audio，停止后撤销，注册失败则终止测试。插件不改变优先级。分别保存各次 CSV。队列非空时，用剩余音频时长减去读取后到提交完成的时间，估计余量。余量非正与起始队列为空分开统计。线程周期不换算成时间。短时静音测试无法确认可听断音、系统等待时间或实际 DAW 性能。

```powershell
foreach ($name in 'plain1','audio1','audio2','plain2') {
    $mode = if ($name.StartsWith('audio')) { '--wasapi-mmcss' } else { '--wasapi' }
    ./clap_host.exe $mode
    if ($LASTEXITCODE) { throw $name }
    Copy-Item wasapi.csv "$name.csv"
}
python PATH_TO_PLUGIN/wasapi.py plain1.csv audio1.csv audio2.csv plain2.csv
```

Windows 11 x64 · 48 kHz stereo · 32 voices · 1056-frame buffer · 10 ms default period · 1024 blocks/run · same rc.6 binary and restart as above.

| Run | Frames observed | Process µs median / p99 / max | Process over span | Initially empty | Positive queue, estimated margin ≤ 0 | Minimum margin µs excluding empty | Cycles at max / same-width median |
|---|---|---:|---:|---:|---:|---:|---:|
| plain1 | 96, 480, 960, 1056 | 431.25 / 3430.2 / 12020.9 | 1 | 4 | 3 | −5108.0 | 1310182 / 1346624 |
| audio1 | 480 | 491.15 / 1636.1 / 1985.9 | 0 | 0 | 0 | 9977.7 | 4646326 / 1542580 |
| audio2 | 480 | 464.80 / 1565.4 / 2179.2 | 0 | 0 | 0 | 9778.8 | 5471734 / 1514376 |
| plain2 | 96, 480, 960 | 638.55 / 3851.0 / 8930.2 | 0 | 0 | 1 | −5670.4 | 5406698 / 1821786 |

All four slowest calls had 480 frames. Process and margin counts may overlap. In plain2 a 960-frame block took 7.6704 ms from padding read to release while only 96 frames (2 ms) remained. A 20 ms block-span test alone misses this risk. Sampling and driver buffering limit the estimate. Workload and scheduling varied between runs.

CSV adds `pad_to_release_us`, `thread_cycles` (QueryThreadCycleTime around the QPC pair) and `mmcss` (0 or 1). The analyzer still reads earlier CSVs without these columns and omits unavailable metrics. No arguments reads wasapi.csv.

<a id="sustained"></a>
### Sustained WASAPI replay · 2026-12-24

`clap_host.exe --wasapi-mmcss-long` → `python PATH_TO_PLUGIN/wasapi.py wasapi-long.csv`

**日本語**　上の develop 用ビルドで、停止を挟まず12,000ブロックを処理します。48 kHz、16チャンネル、32音、4音色で、64ブロックごとに再打鍵します。各ブロック48イベントです。無音送出前の左右の値をメモリに保存し、WASAPI停止・MMCSS解除後に新しいCLAPインスタンスで実測のブロック長と同じイベント列を再現します。全サンプルを許容差ゼロで比較します。空の作業フォルダーで実行し、終了コードと一致フレーム数を確認してください。実際の音切れやDAWでの動作は未検証です。

**English** Use the develop build above in a fresh directory. One uninterrupted pass processes 12,000 blocks at 48 kHz, 16 channels, 32 voices and four programs, with retriggers every 64 blocks and 48 events per block. The host stores stereo floats before silent submission. After WASAPI stops and MMCSS registration ends, a new instance replays the observed packet sizes and identical events offline. Every finite sample must match numerically with zero tolerance. Check the exit status and matched frame count. The same binary and event generator are used for both passes. This checks repeatability, not independent DSP correctness or audible device playback.

**Español** Use la compilación de develop en una carpeta vacía. Se procesan 12 000 bloques sin pausa a 48 kHz, 16 canales, 32 voces y cuatro programas. Se reactivan las voces cada 64 bloques con 48 eventos por bloque. Se guardan en memoria las muestras estéreo antes de la entrega en silencio. Tras detener WASAPI y salir de MMCSS, otra instancia reproduce los mismos eventos y tamaños de bloque sin conexión. Se exige igualdad numérica exacta. Compruebe el código de salida y el total de cuadros. No se verificaron cortes audibles ni DAW.

**简体中文**　在空目录中使用上述 develop 构建。连续处理 12,000 块，48 kHz、16 通道、32 声部、4 种音色，每 64 块重新触发，每块 48 个事件。静音提交前将立体声样本保存在内存中。停止 WASAPI 并退出 MMCSS 后，使用新实例按实测块长和相同事件离线重放，所有样本须以零容差逐一匹配。检查退出码及匹配帧数。未验证可听断音或 DAW。

The host reserves 12,000 × endpoint capacity × 8 bytes for the stereo copy before starting. It rejects captures above 128 MiB. The copy is included in submission time and excluded from process time. No PCM file is written by this mode. A mismatch reports zero-based block, frame and channel, then returns failure. The CSV is written only after successful comparison. The analyzer also reports 1,000-block windows. Existing short modes and the rc.6 release candidate are unchanged.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · CLAP 1.2.7 · Instrument probe 1 · rc.6 · WASAPI shared stereo · MMCSS Audio · 48 kHz · 480 frames · 32 voices · 1056-frame buffer

| Measurement | Median | p99 | Maximum | Over 10 ms |
|---|---:|---:|---:|---:|
| Process µs | 390.7 | 542.5 | 1181.9 | 0 / 12000 |
| Wake to release µs | 404.8 | 559.6 | 1214.8 | 0 / 12000 |
| Wake interval µs | 10000.2 | 10102.3 | 11004.1 | n/a |
| Thread cycles | 1295924 | 1406706 | 3470026 | n/a |

- 120 s · 576,000 MIDI events · 5,760,000 stereo frames matched · 0 silent blocks before submission
- 0 full wakes · 0 empty queues · 0 estimated nonpositive margins · minimum estimated margin 10788.9 µs
- Slowest process at block 9459. The 12 windows of 1000 blocks had process medians of 389.9–391.5 µs.
- One run on one endpoint. Wake intervals measure cadence. Process and submission are compared with the rendered block span. No per-block CPU time or OS wait attribution.

<a id="slices"></a>
### WASAPI engine period and CLAP blocks · 2026-12-24

**日本語**　上記の develop 用ホストで共有モードの周期を指定できます。指定値がデバイスの範囲や刻みに合わない場合は終了コード2を返し、別の周期に切り替えません。今回の既定出力は48 kHzで480フレームのみ対応しました。分割モードでは480フレームの音声をさらに小さく区切り、各イベントの時刻を区間の先頭から数え直します。指定値はCLAP呼び出しの上限で、デバイスの周期は変わりません。全条件で未分割の別インスタンスと各491,520ステレオフレームが完全一致しました。表の時間は分割処理を合計した通知1回分です。短周期の実機再生と実DAWは未検証です。

**English** Use the develop host above. The period option checks the 48 kHz shared engine range and step, returns 2 for an unsupported request and verifies the active period after initialization. Other failures return 1. The tested endpoint offered only 480 frames. Slice mode caps each CLAP call within a packet, preserves event order, rebases timestamps and allows a shorter final call. Each limit matched 491,520 stereo frames exactly against a fresh unsplit offline instance. Times cover the entire packet including splitting. No short device period or DAW playback was verified.

**Español** El anfitrión de develop devuelve 2 si el período solicitado está fuera del rango o del paso admitido. La salida compartida solo admitió 480 cuadros a 48 kHz. El modo de división limita cada llamada CLAP, conserva el orden y ajusta los tiempos al inicio de cada tramo. No cambia el período del dispositivo. Con cada límite coincidieron exactamente 491 520 cuadros estéreo con otra instancia sin división. Los tiempos corresponden al paquete completo. Sin verificar períodos cortos del dispositivo ni DAW.

**简体中文**　使用上述 develop 测试宿主。指定周期不符合共享模式范围或步长时返回 2，不自动改用其他周期。此设备在 48 kHz 下只支持 480 帧。分段模式限制单次 CLAP 调用的帧数，保留事件顺序并将时间换算为段内偏移，不改变设备周期。每种上限均与新实例未分段离线输出的 491,520 个立体声帧精确一致。表中时间为整包耗时。未验证设备短周期或实际 DAW。

```powershell
./clap_host.exe --wasapi-period min
foreach ($n in 64,128,256) {
    ./clap_host.exe --wasapi-period $n
    if ($LASTEXITCODE -notin 0,2) { throw "period $n" }
    ./clap_host.exe --wasapi-slice $n
    if ($LASTEXITCODE) { throw "slice $n" }
    python PATH_TO_PLUGIN/wasapi.py "wasapi-slice-$n.csv"
}
```

Use a fresh directory. Period mode writes wasapi-period-N.csv with engine_frames for the selected N and uses two 512-packet passes. Slice mode writes wasapi-slice-N.csv with slice_limit after a single 1024-packet pass and exact replay. Both use MMCSS Audio and silent submission. The previous rc.6 source ZIP predates these probe options.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · CLAP 1.2.7 · rc.6 · 48 kHz stereo · 32 voices · 1056-frame buffer. IAudioClient3 default, fundamental, minimum and maximum were all 480 frames. Requests for 64, 128 and 256 returned 2. The minimum was confirmed active at 480.

| Mode | CLAP frames per 480-frame packet | Calls | Process µs median / p99 / max | Wake to release µs median / p99 / max | Over 10 ms process / release |
|---|---|---:|---:|---:|---:|
| Minimum period | 480 | 1024 | 388.10 / 1184.8 / 1444.4 | 404.6 / 1218.9 / 1477.7 | 0 / 0 |
| Slice 64 | 7 × 64 + 32 | 8192 | 399.35 / 1470.0 / 1591.5 | 415.7 / 1526.0 / 1639.6 | 0 / 0 |
| Slice 128 | 3 × 128 + 96 | 4096 | 381.45 / 786.5 / 1271.2 | 397.4 / 812.6 / 1303.2 | 0 / 0 |
| Slice 256 | 256 + 224 | 2048 | 373.30 / 479.4 / 711.6 | 388.7 / 493.4 / 728.9 | 0 / 0 |

No empty queues or estimated nonpositive margins in these runs. The separate unpaced `--timing` probe (no MMCSS) measured individual calls. Both `--timing` and `--paced` now include 256 frames. Only the unpaced series was rerun here.

| Frames | Process µs median / p99 / max | Over block span / 4096 |
|---:|---:|---:|
| 64 | 47.5 / 200.3 / 5490.5 | 16 |
| 128 | 93.4 / 2297.3 / 12342.9 | 38 |
| 256 | 187.4 / 3352.1 / 14959.5 | 10 |
| 480 | 354.5 / 4622.6 / 17159.6 | 2 |

<a id="pedal-replay"></a>
### CC66 · WASAPI · 2026-12-24

**日本語**　公開版rc.7のCLAPモジュールを、developの試験ホストで検証します。ホストが16チャンネルでソステヌート、再打鍵、サステインの併用を繰り返します。別のインスタンスにはペダルを送らず、保持が終わる位置まで離鍵を遅らせます。分割処理した出力と未分割の比較演奏が全サンプルで一致することを確認します。実ペダル入力、実DAW、可聴出力は未検証です。

**English** Build the module from the public rc.7 ZIP and the probe from develop. The host injects MIDI on 16 channels, repeating sostenuto, retriggers and overlapping sustain. A fresh offline instance receives no pedals and delays note-offs until the expected releases. Every stereo sample from the sliced stream must equal the unsplit reference. No physical pedal, DAW or audible output was tested.

**Español** Compile el módulo del ZIP público rc.7 y el anfitrión de develop. Este envía eventos MIDI en 16 canales con sostenuto, repeticiones y pedal de resonancia. Otra instancia sin pedales retrasa las liberaciones hasta el momento previsto. Se exige coincidencia exacta entre las muestras procesadas por tramos y la referencia sin división. Sin prueba de pedal físico, DAW ni salida audible.

**简体中文**　从公开的 rc.7 ZIP 构建模块，从 develop 构建测试宿主。宿主在 16 个通道发送 MIDI 事件，重复测试选择性延音、重复触键与延音踏板叠加。另一个实例不接收踏板事件，而是将松键推迟到预期释放时刻。分段处理与未分段离线参考的每个立体声样本必须完全一致。未测试实体踏板、DAW 或可听输出。

Use a fresh directory with OSTFSynth.clap and the MSVC x64 environment described above. The released host predates this option.

```powershell
& "$env:SRC/clap-test.cmd"
if ($LASTEXITCODE) { throw "host" }
./clap_host.exe --wasapi-pedals
if ($LASTEXITCODE) { throw "pedal replay" }
python "$env:SRC/wasapi.py" wasapi-pedals.csv
```

SRC points to the develop plugin directory. The [event generator](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) rotates all four programs every 32 packets. Each channel holds one voice with CC66 at offset 128 and releases its key at the last frame of packet 2 (zero-based). A second voice uses either the same or a different key. Repeated CC66 high must not latch the later voice. Half the channels add CC64 before CC66 lifts. The pedal-free reference uses delayed key releases in packets 10 and 14. The CSV adds pedal_phase (0–31) and records timings per packet. A mismatch returns failure before writing the CSV.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · CLAP 1.2.7 · Instrument probe 1 · public rc.7 · silent WASAPI shared stereo · MMCSS Audio · 48 kHz · 480 frames per packet · 32 voices maximum · 128-frame CLAP limit

| Measurement | Median µs | p99 µs | Maximum µs | Over 10 ms |
|---|---:|---:|---:|---:|
| Process including splits | 177.0 | 577.7 | 760.0 | 0 / 1024 |
| Wake to release | 191.3 | 604.4 | 786.5 | 0 / 1024 |

32 cycles, 4096 CLAP calls, 491520 stereo frames matched numerically at zero tolerance. No empty queue or estimated nonpositive margin. Minimum estimated margin 11218.3 µs. The same probe with the earlier rc.6 module failed at packet 2, frame 479, channel 0, the first key release. This is a single 10.24 s run. The 128-frame limit does not establish a 128-frame device period.

<a id="track-replay"></a>
### Shared tracks · WASAPI · Instrument probe 1

**日本語**　公開版rc.7からビルドしたCLAPモジュールを、developのホストに読み込みます。16トラックの入力をそれぞれ別のチャンネルに割り当て、同じ鍵番号を使いながら各トラックを順に停止します。CC66で最初の音を、CC64で次の音を保持します。比較側では統合処理とペダルを使わず、別インスタンスに送信先を直接指定して停止位置で離鍵します。左右の全サンプルを許容差ゼロで照合します。実DAW、物理MIDI入力、可聴出力は未検証です。

**English** Load the CLAP module built from public rc.7 into the develop host. Assign the 16 input tracks to distinct channels. All tracks use the same two keys. Hold the first with CC66 and the second with CC64, then stop each track in turn. A fresh offline instance receives direct channel messages with delayed note-offs, bypassing the merge, pedals and slicing. Compare every stereo sample with zero tolerance. No DAW, physical MIDI input or audible output was tested.

**Español** Cargue el módulo CLAP compilado desde rc.7 en el anfitrión de develop. Asigne las 16 pistas a canales distintos. Todas usan las mismas dos teclas. CC66 sostiene la primera y CC64 la segunda. Detenga las pistas una a una. Otra instancia recibe mensajes directos por canal con liberaciones diferidas, sin mezcla de eventos, pedales ni división. Se exige igualdad exacta de todas las muestras estéreo. Sin prueba de DAW, entrada MIDI física ni salida audible.

**简体中文**　用 develop 测试宿主加载从公开版 rc.7 构建的 CLAP 模块。16 轨分配到不同通道，各轨使用相同的两个键。CC66 保持第一个音，CC64 保持第二个音，然后逐轨停止。独立实例直接接收指定通道的事件并延后松键，不合并事件、不使用踏板或分段。逐样本零容差比较立体声输出。未验证 DAW、实体 MIDI 输入或可听输出。

Use a fresh MSVC x64 build directory with OSTFSynth.clap. Set SRC to the develop plugin directory and CLAP_SDK as above. The published host predates this option.

```powershell
& "$env:SRC/clap-test.cmd"
if ($LASTEXITCODE) { throw "host" }
./clap_host.exe --wasapi-tracks
if ($LASTEXITCODE) { throw "track replay" }
python "$env:SRC/wasapi.py" wasapi-tracks.csv
```

The [host example](../../../../../../sdk/instrument-dsp/plugin/clap_tracks.hpp) uses [merge_tracks](../../../../../../sdk/instrument-dsp/plugin/track_merge.h) with input channel 0, destinations 15 down to 0 and at most 48 events per packet. A packet above 4096 frames fails the merge. Each 32-packet cycle rotates four programs. Stop messages CC64, CC66 and CC123 have the same offset and preserve input order. The CSV records the merged event count per packet. A mismatch returns failure before writing a new CSV.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · CLAP 1.2.7 · rc.7 · silent WASAPI shared stereo · MMCSS Audio · 48 kHz · 480 frames per packet · up to 32 voices · 128-frame CLAP limit

| Measurement | Median µs | p99 µs | Maximum µs | Over 10 ms |
|---|---:|---:|---:|---:|
| Process including splits, after merge | 204.55 | 888.1 | 1164.9 | 0 / 1024 |
| Wake to release including merge | 225.4 | 923.2 | 1203.4 | 0 / 1024 |

One 10.24 s run, 5632 events, 4096 CLAP calls, 491520 stereo frames matched. Zero empty queues. Minimum estimated queue margin 10801.5 µs. The rc.6 control failed at packet 2, frame 479, channel 0 (zero-based), the first release under CC66. Timing covers whole packets. The 128-frame limit applies to individual CLAP calls. The stereo mix and voice pool remain shared. No GM/GM2 bank or same-channel track isolation.

<a id="reroute"></a>
### Stopped track routing · CLAP setup 1 · develop

[WASAPI restart](#route-restart) · [Automation at stop](#automation-restart) · [Recovery](#route-recovery) · [Timing](#restart-timing) · [Repeated restart](#restart-loop) · [MMCSS comparison](#restart-mmcss) · [Concurrent load](#restart-load) · [Same process](#parallel-instances) · [Stereo mix](#synchronous-mix) · [Gain and mute](#mix-controls) · [Mute fades](#mute-fades) · [Stereo pan](#stereo-pan) · [Host blocks](#host-blocks) · [Automation seek](#automation-seek)

[Host example](../../../../../../sdk/instrument-dsp/plugin/reroute.py) · [Offline consumer test](../../../../../../sdk/instrument-dsp/plugin/reroute_test.py) · [State layout](#state)

**日本語**　停止中にトラックの送信先を入れ替える例です。処理を停止して音源を非アクティブにし、ホスト側のトラックIDごとに音色、音量、パン、エクスプレッション、明るさ、余韻を移します。再開時には発音、ペダル、ベンドを引き継ぎません。変更前後のID集合と送信先の集合は同一にし、各送信先を1回だけ割り当てます。復元後に保存し直して一致を確認し、成功時だけ経路を切り替えます。元の設定に戻せない場合は停止を維持してください。

**English** Stop processing and deactivate before exchanging track destinations. Program, volume, pan, expression, brightness and release follow stable host track IDs. Voices, pedals and bend clear on reactivation. Keep the same track IDs and destination set, each destination assigned once. Commit routes only after saving the restored setup and checking its bytes. Keep playback stopped if recovery fails.

**Español** Detenga el procesamiento y desactive el instrumento antes de intercambiar destinos. Programa, volumen, panorama, expresión, brillo y liberación siguen los identificadores de pista. Al reactivar se borran las voces, los pedales y la inflexión. Mantenga los mismos identificadores y destinos, sin duplicar canales. Confirme las rutas solo tras guardar y comprobar los bytes restaurados. Si falla la recuperación, mantenga la reproducción detenida.

**简体中文**　停止处理并停用音源后再交换轨道目标通道。音色、音量、声像、表情、亮度和释音随宿主的稳定轨道 ID 迁移。重新激活时清除发声、踏板与弯音。保持轨道 ID 集合和目标通道集合不变，每个通道只分配一次。重新保存并核对恢复后的字节，成功后再切换路由。如果无法恢复原设置，请保持停止状态。

```python
# Control thread after stop_processing and deactivate, with event delivery paused.
from reroute import reroute
current = {"lead": 0, "bass": 15}
proposed = {"lead": 15, "bass": 0}
reason, checked = reroute(state, plugin, current, proposed)
if reason != "ok":
    raise RuntimeError(reason)
current = checked
```

Use only with org.ostf.instrument.synth and its documented 132-byte setup revision 1. The host supplies a current, authoritative map of 1–16 nonempty string IDs to distinct integer channels 0–15. Snapshot reads and writes must be serialized with all other control changes. Unlisted channel setup bytes are preserved. Deactivation ends **all** voices, including unlisted channels. Clear queued old-route events and route subsequent MIDI and channel automation through the new map before activation. Track IDs stay outside the record. Do not edit opaque state from other plug-ins.

`reroute(state, plugin, current, proposed)` returns a reason and a map. Missing module, missing extension and save failure report `missing`, `unsupported` or `save`. Record checks use `format`, `id`, `revision` or `corrupt`. Invalid assignments return `routes`. A failed load or mismatched readback returns `apply` or `verify` after verified recovery. All these failures retain the old map. A failed recovery returns `rollback` and None. Discard the instance and recover a trusted snapshot before resuming. No audio-thread use.

Run `python PATH_TO_PLUGIN/reroute_test.py` without -O beside OSTFSynth.clap. The develop example uses the public rc.7 module and [Recall reader 1](../../../../../../sdk/instrument-dsp/plugin/recall.py). Windows 11 x64, Python 3.12, 48 kHz, 127-frame calls, offline. A five-channel rotation across 16 tracks moved 96 settings. The rotation and inverse each matched the original 8192 stereo frames byte for byte. Changing routes alone produced different samples. The two-channel swap preserved 14 untouched channel records. Tests injected failed loads, wrong setups and failed recovery. No live switching, DAW or device timing test.

<a id="route-restart"></a>
### WASAPI restart · 16 tracks · CLAP setup 1

**日本語**　公開版rc.7からビルドした音源を develop のホストで試験します。発音、ペダル、ベンドが残る状態でWASAPIを停止してリセットし、CLAPの処理を止めます。同じインスタンスに移行済みの設定を読み込み、保存し直したバイト列と、リセット後の全96項目を照合します。各トラックの送信先を5チャンネルずつ循環移動し、再開直後の無音と、その後の出力を元の経路の参照演奏で確認します。設定が一致しない場合はデバイスを再開せず、試験を終了します。

**English** Use the develop probe with the module built from public rc.7. Stop and reset WASAPI while notes, pedals and bend are active. Stop CLAP processing, load the prepared setup on the same activated instance and verify the saved bytes. After CLAP start and reset, check all 96 parameter values by track before starting WASAPI. Destinations rotate by five modulo 16. Check silence on restart and compare both passes against a separate instance on the original routes. On mismatch the probe exits without restarting the device.

**Español** Use el anfitrión de develop con el módulo público rc.7. Detenga y reinicie WASAPI con notas, pedales e inflexión activos. Detenga el procesamiento CLAP, cargue el estado en la misma instancia y compruebe los bytes guardados. Tras iniciar y reiniciar CLAP, compruebe los 96 valores por pista antes de reanudar WASAPI. Los destinos avanzan cinco canales módulo 16. Verifique el silencio inicial y compare ambas pasadas con otra instancia que use las rutas originales. Una discrepancia impide reanudar el dispositivo.

**简体中文**　使用 develop 测试宿主和公开版 rc.7 编译的模块。在发声、踏板和弯音仍有效时停止并重置 WASAPI。停止 CLAP 处理，在同一实例加载迁移后的状态并核对重新保存的字节。启动并重置 CLAP 后，按轨核对全部 96 个参数，再启动 WASAPI。目标通道循环平移 5 位。检查重启时的静音，并用原路由的另一实例逐样本核对两段输出。设置不匹配时不重启设备。

In a fresh MSVC x64 build directory with OSTFSynth.clap, set SRC to the develop plugin directory and CLAP_SDK as above. The published ZIP predates this host option.

```powershell
& "$env:SRC/clap-test.cmd"
if ($LASTEXITCODE) { throw "setup.bin" }
python "$env:SRC/reroute.py"
if ($LASTEXITCODE) { throw "rotated.bin" }
./clap_host.exe --wasapi-reroute
if ($LASTEXITCODE) { throw "restart" }
python "$env:SRC/wasapi.py" wasapi-reroute.csv
```

[Fixture preparation](../../../../../../sdk/instrument-dsp/plugin/reroute.py) uses setup.bin from the host test and writes rotated.bin. The [probe](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) uses these fixed snapshots. No setup controls change during the two passes. A production host must save the latest setup and serialize changes. The [channel comparison](../../../../../../sdk/instrument-dsp/plugin/clap_tracks.hpp) reads each track at its expected destination. Substituting setup.bin for rotated.bin in a separate run rejected the stale map before the second WASAPI start. The test exits on failure and does not roll back. See the [deactivated host example](#reroute) for recovery.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · CLAP 1.2.7 · Instrument probe 1 · rc.7 · silent WASAPI shared stereo · MMCSS Audio · 48 kHz · 480 frames per packet · up to 32 voices · 128-frame CLAP limit

| Packet measurement | Median µs | p99 µs | Maximum µs | Over 10 ms |
|---|---:|---:|---:|---:|
| Process before stop | 281.45 | 1120.6 | 1356.4 | 0 / 512 |
| Process after restart | 254.15 | 844.8 | 1378.5 | 0 / 512 |
| Process combined | 272.75 | 1053.0 | 1378.5 | 0 / 1024 |
| Wake to release combined | 286.0 | 1088.1 | 1416.7 | 0 / 1024 |

Two passes of 245760 stereo frames each matched at zero tolerance, with 4096 CLAP calls in total. Each first packet was silent and each last packet had signal. Zero empty queues. Minimum estimated margin 10588.4 µs. CSV route_shift is 0 then 5. Timings exclude the stopped interval, state I/O and device startup. No uninterrupted switching, physical MIDI, audible dropout or DAW test.

<a id="automation-restart"></a>
### Automation at stop · 16 tracks · CLAP setup 1

**日本語**　停止直前の変更を再開後も維持する試験です。各トラックの音色、音量、パン、エクスプレッション、明るさ、余韻を演奏中に2回変更します。2回目は停止直前の最終サンプルです。停止後に全96項目の目標値を読み取り、送信先を5チャンネルずつ循環移動します。再開前に設定を照合し、元の経路にMIDIで同じ変更を送った別インスタンスと出力を比較します。発音、ペダル、ベンド、変化途中の補間位置は引き継ぎません。

**English** Change program, volume, pan, expression, brightness and release on each track twice during playback. The second update lands on the last sample before stop. Read all 96 targets before moving any channel, rotate destinations by five modulo 16 and verify before restarting the endpoint. Compare against a fresh instance on the original routes receiving equivalent MIDI. Voices, pedals, pitch bend and intermediate ramp positions clear on reset.

**Español** Cambie dos veces el programa, volumen, panorama, expresión, brillo y liberación por pista. La segunda actualización llega a la última muestra antes de parar. Lea los 96 valores objetivo, desplace los destinos cinco canales módulo 16 y verifique antes de reanudar. Compare con otra instancia que recibe MIDI equivalente en las rutas originales. El reinicio borra voces, pedales, inflexión y posiciones intermedias de las rampas.

**简体中文**　播放期间两次修改每轨的音色、音量、声像、表情、亮度和释音。第二次修改落在停止前的最后一个样本。停止后先读取全部 96 个目标值，再将通道循环平移 5 位，核对后重启设备。使用另一实例在原通道接收等效 MIDI，逐样本比较输出。重置会清除发声、踏板、弯音和渐变的中间位置。

Use a fresh MSVC x64 directory containing the public rc.7 module. Set SRC to the develop plugin directory and CLAP_SDK as above. The published ZIP predates this host option.

```powershell
& "$env:SRC/clap-test.cmd"
if ($LASTEXITCODE) { throw "setup.bin" }
./clap_host.exe --wasapi-automation-restart
if ($LASTEXITCODE) { throw "automation restart" }
python "$env:SRC/restart_check.py"
```

The [probe](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) prepares two CLAP parameter batches before playback. In pass one, packets 255 and 511 (zero-based) reserve their final slice for parameters only. The [host](../../../../../../sdk/instrument-dsp/plugin/clap_tracks.hpp) stops WASAPI and CLAP processing, reads the public parameter values and saves captured.bin. It applies the rotated values via CLAP_EXT_PARAMS flush and saves moved.bin. State I/O occurs outside the measured callbacks. A failed transfer now triggers [recovery](#route-recovery) before endpoint restart. The [independent check](../../../../../../sdk/instrument-dsp/plugin/restart_check.py) verifies final values, compares the complete rotated record with [Python setup migration](../../../../../../sdk/instrument-dsp/plugin/reroute.py), and checks param_events in wasapi-automation-restart.csv. Use only files from the same successful run.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · Instrument probe 1 · rc.7 · silent WASAPI shared stereo · MMCSS Audio · 48 kHz · 480 frames per packet · up to 32 voices · 128-frame CLAP limit

| Packet measurement | Median µs | p99 µs | Maximum µs | Over 10 ms |
|---|---:|---:|---:|---:|
| Process before stop | 231.75 | 1428.6 | 1718.5 | 0 / 512 |
| Process after restart | 188.30 | 518.2 | 666.8 | 0 / 512 |
| Process combined | 200.45 | 1087.0 | 1718.5 | 0 / 1024 |
| Wake to release combined | 213.90 | 1124.6 | 1766.1 | 0 / 1024 |

One run, 4096 CLAP calls. Both passes matched the unsplit MIDI reference exactly across 491520 stereo frames total. Zero empty queues. Minimum estimated margin 10240.3 µs. Negative checks rejected stale or truncated setup and missing or misplaced parameter counts. Timings exclude the stopped interval. No uninterrupted route change, audible output or DAW test.

<a id="route-recovery"></a>
## Recovering the original routing after a partial transfer

[Automation setup](#automation-restart) · [Host](../../../../../../sdk/instrument-dsp/plugin/clap_tracks.hpp) · [Device](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) · [Verifier](../../../../../../sdk/instrument-dsp/plugin/restart_check.py)

Use the same build and setup.bin as above in a fresh working directory. Run the verifier immediately after the first command. The last command intentionally exits with a nonzero code and must report `rollback mismatch before WASAPI restart`.

```powershell
./clap_host.exe --wasapi-recover
python "$env:SRC/restart_check.py" --recovered
./clap_host.exe --wasapi-recovery-fail
```

EN · The host sends only 48 of 96 writes to the new channels while stopped. On failed verification it restores all 16 tracks from memory on their original channels and checks again after reset. If only one restore write arrives, WASAPI stays stopped. Active notes are cleared. Silent Windows test only.

JA · 停止中に移行先へ96項目中48項目だけを書き込みます。不一致を検出するとメモリ上の値で16トラックを元のチャンネルに戻し、リセット後に再確認します。復旧時も1項目しか届かない場合はWASAPIを再開しません。発音中の音はリセットされます。Windowsの無音試験です。

ES · Con la reproducción detenida se envían solo 48 de 96 cambios. Ante la discrepancia, el host restaura las 16 pistas en sus canales originales desde la memoria y comprueba los valores tras el reinicio. Si solo llega un valor durante la recuperación, WASAPI sigue detenido. Se borran las notas activas. Prueba silenciosa en Windows.

中文 · 停止时只向目标通道写入96项中的48项。发现不一致后，宿主从内存恢复16轨的原通道设置，并在重置后复核。如果恢复时只写入一项，WASAPI 保持停止。重置会清除正在发声的音符。仅在 Windows 静音测试。

The Python check requires byte identity between captured.bin and recovered.bin, all 96 final targets and zero route shift throughout wasapi-recovered.csv. The recovered flag changes at packet 512. Wrong shift, wrong boundary and a rotated record supplied as recovery were rejected. The normal five-channel rotation also passed.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 480 frames · up to 32 voices · 128-frame CLAP limit

| Recovery run, per packet | Median µs | p99 µs | Maximum µs | Over 10 ms |
|---|---:|---:|---:|---:|
| Process before stop | 254.90 | 1087.7 | 1434.8 | 0 / 512 |
| Process after recovery | 183.45 | 1124.8 | 1568.3 | 0 / 512 |
| Process combined | 210.10 | 1102.0 | 1568.3 | 0 / 1024 |
| Wake to release combined | 225.55 | 1138.5 | 1722.4 | 0 / 1024 |

One run, 4096 calls, zero empty queues. All 491520 stereo frames before silencing matched unsplit MIDI replay exactly. Packet times measure elapsed time and exclude the stopped interval. CPU cycles median/p99/max were 687089/3573456/4443934. OS wait time was not isolated. No DAW, audible output or uninterrupted switch tested.

<a id="restart-timing"></a>
## Timing the stopped interval and the audio thread

Use the [automation setup](#automation-restart) in a fresh directory. Check each run before starting the next one because captured.bin is reused.

```powershell
./clap_host.exe --wasapi-automation-restart
python "$env:SRC/restart_check.py" --timed
./clap_host.exe --wasapi-recover
python "$env:SRC/restart_check.py" --timed --recovered
```

EN · Read CPU per 512 packets, event wait per packet and one stop-to-start interval per run. Wait includes normal device pacing. It cannot identify preemption within DSP. No audible gap measurement.

JA · CPU時間は512パケット単位、音声イベント待ちはパケット単位、停止から再開までは試験ごとに1回測定します。待ち時間にはデバイスの通常の通知待ちを含みます。DSP処理中の割り込み時間や実際に音が途切れる長さは特定できません。

ES · Se mide la CPU por cada 512 paquetes, la espera del evento por paquete y el intervalo de parada a arranque una vez por prueba. La espera incluye el ritmo normal del dispositivo. No se mide la interrupción del DSP por el sistema ni el corte audible.

中文 · 每512个数据包统计一次线程 CPU 时间，每包统计音频事件等待时间，每次测试记录一次停止至重启的间隔。等待包含设备正常的通知间隔，无法确定 DSP 处理中的抢占时间或可听中断时长。

[Probe](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) · [Analyzer](../../../../../../sdk/instrument-dsp/plugin/wasapi.py) · [Setup verifier](../../../../../../sdk/instrument-dsp/plugin/restart_check.py) · [Rollback procedure](#route-recovery)

| CSV field (µs) | Scope |
|---|---|
| wait_us | QPC around WaitForSingleObject until wake, accumulating any full-buffer wakes before a packet |
| pass_cpu_us | GetThreadTimes kernel plus user delta across the packet loop on its calling thread, stored only on blocks 511 and 1023 (global index) |
| restart_us | QPC just before WASAPI Stop through return from the next Start, stored only on global block 512 |
| transfer_us | Nested move_route call including setup I/O, validation and any rollback, also on block 512 |

Other positions for pass and restart totals contain zero. CPU accounting is coarse and includes host work. Do not subtract these totals from individual process times. The existing thread_cycles field covers processing per packet. No cycle-to-time conversion. The --timed option requires the new columns. Without it older traces still work. Seven malformed variants were rejected, covering missing, negative, nonfinite, misplaced and inconsistent timings.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 480 frames · up to 32 voices · 128-frame CLAP limit · 16 tracks

| One run each (µs) | Rotation | Recovery |
|---|---:|---:|
| Stop through restart | 2217.8 | 1926.4 |
| Of which transfer | 862.5 | 889.3 |
| Thread CPU before / after | 62500 / 46875 | 62500 / 46875 |
| Event wait median / p99 / max | 9795.75 / 10029.5 / 10859.9 | 9794.75 / 10026.7 / 10824.5 |
| Process elapsed median / p99 / max | 188.9 / 449.6 / 612.8 | 191.2 / 534.9 / 1146.4 |
| Wake to release median / p99 / max | 202.35 / 462.9 / 627.2 | 205.0 / 550.5 / 1179.4 |
| Process / submission over 10 ms | 0 / 0 | 0 / 0 |

Each run had 1024 packets, 4096 CLAP calls, no empty queues and 491520 exact stereo frames against MIDI replay. The denied rollback case stopped before endpoint restart. No DAW coverage or general latency guarantee.

<a id="restart-loop"></a>
## Repeated rotation and recovery on one instance

Use the [automation setup](#automation-restart) and a fresh directory. Check the files before another run overwrites the snapshots.

```powershell
./clap_host.exe --wasapi-restart-loop
python "$env:SRC/restart_check.py" --loop
```

EN · 100 rotations alternate with 100 partial transfers restored to the most recent routing. All packets met their deadlines. In 19 of 200 transitions the stopped interval exceeded 10 ms. No seamless switching claim.

JA · 同じインスタンスで通常移行100回と、部分的な書き込みから直前の経路に戻す復旧100回を交互に実行しました。再生中は全パケットが期限内でした。停止から再開までに10 msを超えたのは200回中19回です。無停止切り替えは未検証です。

ES · Se alternaron 100 rotaciones con 100 restauraciones de la última asignación tras una escritura parcial. Todos los paquetes cumplieron el plazo. En 19 de 200 transiciones la parada superó los 10 ms. No se probó la conmutación continua.

中文 · 同一实例交替执行100次通道轮换和100次部分写入后的原路由恢复。所有播放包均按时完成。200次停止至重启中有19次超过10毫秒。未验证无缝切换。

The [host](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) runs 201 passes of 32 packets using the final pedal and pitch bend cycle of the [routing fixture](../../../../../../sdk/instrument-dsp/plugin/clap_tracks.hpp). Only the first pass changes 96 controls at the last sample of packets 7 and 31. Each odd pass advances five channels modulo 16. Each subsequent even pass drops half of the writes and restores the preceding map. Every reset checks all 96 targets. A fresh instance using unsplit MIDI on the original channels matched all 3087360 stereo frames before silencing. The [verifier](../../../../../../sdk/instrument-dsp/plugin/restart_check.py) checks the last moved, captured and recovered records at shift four. Earlier records were overwritten in this initial measurement. Current builds retain [all transitions](#restart-mmcss). The [analyzer](../../../../../../sdk/instrument-dsp/plugin/wasapi.py) checks every shift, recovery flag and timing boundary in wasapi-restart-loop.csv. Eight altered traces were rejected.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 480 frames · up to 32 voices · 128-frame CLAP limit · 16 tracks

| Elapsed time in µs | Median | p99 | Max | Over 10 ms |
|---|---:|---:|---:|---:|
| Stop to Start, rotation | 1587.85 | 38357.5 | 136778.5 | 10/100 |
| Stop to Start, recovery | 1592.75 | 37282.9 | 37686.0 | 9/100 |
| Packet processing | 351.60 | 495.6 | 1287.7 | 0/6432 |
| Wake to release | 366.30 | 515.9 | 1328.0 | 0/6432 |

Initial run with file I/O during transfers, 25728 CLAP calls, zero empty queues. The 10 ms comparison for stopped intervals is descriptive. Playback deadlines apply only during playback. [Timing conventions](#restart-timing) apply with CPU totals recorded every 32 packets and phase durations on the first packet after each restart.

| QPC interval | CSV field | Slowest rotation, pass 29 (µs) | Slowest recovery, pass 78 (µs) |
|---|---|---:|---:|
| WASAPI Stop and Reset | stop_reset_us | 357.1 | 551.6 |
| Through MMCSS revert and CLAP stop_processing | detach_us | 134617.2 | 36086.9 |
| Parameter transfer including state I/O | transfer_us | 1200.3 | 614.9 |
| CLAP restart, checks, priming and MMCSS registration | prepare_us | 29.6 | 28.0 |
| WASAPI Start | start_us | 574.3 | 404.6 |

The detach interval includes any scheduling delays. Individual causes remain unresolved. An earlier run without phase counters reached 73761.2 µs for rotation and 59814.2 µs for recovery. No audible gap measurement or DAW test.

<a id="restart-mmcss"></a>
## Keeping MMCSS registration across short restarts

EN · A dedicated host thread can retain its Audio registration through the [restart loop](#restart-loop). Both modes now defer file writes until after final deregistration. One silent trial per mode. The retained run had zero restarts above 10 ms. No DAW or audible gap test.

JA · 専用ホストスレッドで短い停止中もMMCSSのAudio登録を維持する選択肢を追加しました。両方式とも最後に登録を解除してから保存履歴を書き出します。各方式1回の無音試験で、登録維持時に再開が10 msを超えた回数は0回でした。実DAWと実際の音切れは未検証です。

ES · El hilo dedicado del host puede mantener su registro Audio en MMCSS durante las paradas breves. Ambos modos escriben los archivos al finalizar el registro. En una prueba silenciosa por modo, ningún reinicio con registro mantenido superó 10 ms. Sin pruebas en DAW ni de cortes audibles.

中文 · 宿主专用线程可在短暂停止时保留 MMCSS Audio 注册。两种模式均在最终注销后写入文件。每种模式各做一次静音测试，保持注册时重启超过10毫秒的次数为零。未测试实际 DAW 或可听中断。

Build the [probe](../../../../../../sdk/instrument-dsp/plugin/clap_host.cpp) using the [automation setup](#automation-restart). Run each pair in its own fresh directory containing clap_host.exe, OSTFSynth.clap and setup.bin.

```powershell
./clap_host.exe --wasapi-restart-loop
python "$env:SRC/restart_check.py" --loop
```

```powershell
./clap_host.exe --wasapi-restart-retained
python "$env:SRC/restart_check.py" --retained
```

The [host](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) registers its own thread once in retained mode and reverts after the last Stop and Reset. The final revert falls outside restart measurements. A scope guard also attempts cleanup on early exit. Registration spans stopped control work including parameter batch allocations. Use this probe only on its dedicated thread. No scheduling change is made by the plug-in.

Both modes capture [fixed records](../../../../../../sdk/instrument-dsp/plugin/clap_tracks.hpp) in memory during stopped transfers. transitions.bin contains 200 consecutive before/after pairs of 132 bytes per record. The [checker](../../../../../../sdk/instrument-dsp/plugin/restart_check.py) validates each mapping, rollback, continuity and final snapshot. Histories matched byte for byte across modes. Three malformed histories and six malformed timing traces were rejected. Single rotation, recovery and rejected rollback also passed. Earlier CSV layouts remain readable.

[Analyzer](../../../../../../sdk/instrument-dsp/plugin/wasapi.py) · wasapi-restart-loop.csv or wasapi-restart-retained.csv · retained is 0 or 1. QPC spans revert_us and plugin_stop_us are contained in detach_us. A skipped revert is recorded as zero. These elapsed times include possible scheduling delays.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 480 frames · up to 32 voices · 128-frame CLAP limit · 16 tracks

| Median / p99 / maximum in µs | Revert each pass | Retain until end |
|---|---:|---:|
| Stop through Start | 970.05 / 31719.5 / 79876.4 | 824.8 / 2461.8 / 3169.4 |
| MMCSS revert during restart | 14 / 30804.2 / 78968.6 | skipped |
| CLAP stop_processing | 0.3 / 1.0 / 11.6 | 0.2 / 0.6 / 0.7 |
| Setup transfer | 63.1 / 1627.6 / 6034.4 | 61.2 / 146.0 / 204.4 |
| Packet processing | 355.5 / 1217.5 / 2178.2 | 350.7 / 1060 / 1783.1 |
| Restarts above 10 ms | 17/200 | 0/200 |
| Late packets | 0/6432 | 0/6432 |

Of the 17 long restarts, 15 exceeded 10 ms inside the revert call and two inside WASAPI Stop plus Reset. Final deregistration took 24.7 and 13.0 µs respectively. Each run matched 3087360 stereo frames against unsplit MIDI, with zero empty queues. Stopped intervals are separate from packet deadlines. These sequential runs do not establish a latency bound.

<a id="restart-load"></a>
## Restarting while two other CLAP instances render

EN · With two offline consumers running, retaining MMCSS registration first gave 0/200 restarts above 10 ms. Reverting each pass gave 12/200. Both runs met all playback deadlines. Each consumer runs in a separate process.

JA · 別プロセスのCLAP音源2つが並行してオフライン処理する中で、先にMMCSS登録維持、次に毎回解除の順で測定しました。再開に10 msを超えたのはそれぞれ0/200回、12/200回です。両方式とも再生中の処理は全パケットが期限内でした。

ES · Con dos instancias CLAP en procesos separados renderizando sin conexión, se midió primero el registro MMCSS mantenido. Superaron los 10 ms 0/200 reinicios al mantenerlo y 12/200 al retirarlo en cada pasada. Todos los paquetes cumplieron el plazo.

中文 · 两个独立进程同时运行 CLAP 离线渲染。先保持 MMCSS 注册，再逐轮注销，重启超过10毫秒的次数分别为0/200和12/200。两组播放包均按时完成。

Follow the [MMCSS build and setup](#restart-mmcss). Run the [load comparison](../../../../../../sdk/instrument-dsp/plugin/restart_load.py) from the build directory containing clap_host.exe, OSTFSynth.clap, setup.bin, recall.events and recall.f32. Choose a new output directory. The command uses the default shared render endpoint silently and runs two CPU workers for about two minutes.

```powershell
python "$env:SRC/restart_load.py" reverse
```

The optional --loop-first flag reverses the order again. This measurement used the default order. Each trial starts two [offline consumers](../../../../../../sdk/instrument-dsp/plugin/recall.py) before the host. Each resets its own 16-channel instance and checks every 8192-frame render against recall.f32 using 127-frame blocks and a short tail. The host has a 120 s timeout per trial. A worker failure, a different packet size or mismatched transition histories prevents comparison.json from being written. The mode directories keep the CSV, snapshots and transitions.bin for [independent verification](../../../../../../sdk/instrument-dsp/plugin/restart_check.py). A corrupted PCM reference was rejected before readiness. An existing output directory was refused.

Windows 11 x64 · 4 logical processors · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 480 frames · up to 32 voices · 128-frame CLAP limit · 16 tracks

| Measurement | Retained first | Reverted each pass second |
|---|---:|---:|
| Restart median / p99 / max (ms) | 0.750 / 1.375 / 2.020 | 0.819 / 38.925 / 83.679 |
| Restarts above 10 ms | 0/200 | 12/200 |
| Processing median / p99 / max (µs) | 346.15 / 428.2 / 585.8 | 345.6 / 468.0 / 592.8 |
| Wake to release median / p99 / max (µs) | 359.4 / 444.9 / 600.8 | 358.9 / 481.6 / 610.8 |
| Late packets | 0/6432 | 0/6432 |
| Background renders per worker | 18002 / 18022 | 17852 / 17661 |
| Background process CPU seconds | 40.48 / 40.73 | 32.50 / 33.00 |

Each trial matched 3087360 stereo frames against unsplit MIDI. Both transition histories matched byte for byte. All 12 long restarts included a revert call exceeding 10 ms. No empty queues. Worker CPU time includes the Python host and PCM checks. Worker counts were fixed but CPU usage varied. One sequential pair on a single machine cannot establish a latency bound. No same-process contention, audible gap or DAW test.

<a id="parallel-instances"></a>
## Three CLAP instances in one process

EN · A single loaded module runs a WASAPI instance and two independent offline workers. Each worker matched its own serial reference throughout 201 playback passes and preserved its setup. Only the WASAPI instance has a device deadline.

JA · 1つのCLAPモジュールから3インスタンスを作成しました。主音源はWASAPIで再生し、残る2音源は別々のスレッドでオフライン処理します。全201区間で両音源の出音がそれぞれの単独処理と一致し、終了時の設定も開始時と一致しました。デバイスの処理期限は主音源だけに適用されます。

ES · Un módulo CLAP ejecuta una instancia WASAPI y dos instancias sin conexión en hilos separados. Ambas coincidieron con sus respectivas referencias individuales durante las 201 pasadas y conservaron su configuración. Solo la instancia WASAPI tiene plazo de entrega al dispositivo.

中文 · 同一个 CLAP 模块创建三个实例。主实例使用 WASAPI，另两个实例在独立线程上离线处理。全部201段播放期间，两者的输出分别与单独运行时一致，结束时的设置也与初始设置一致。仅主实例受设备处理期限约束。

Build the [host](../../../../../../sdk/instrument-dsp/plugin/clap_host.cpp) and prepare setup.bin and rotated.bin using the [routing example](#route-restart). Use a fresh build directory with OSTFSynth.clap. The dedicated device thread retains its [MMCSS registration](#restart-mmcss).

```powershell
python "$env:SRC/reroute.py"
./clap_host.exe --wasapi-parallel
python "$env:SRC/restart_check.py" --parallel
```

The [two workers](../../../../../../sdk/instrument-dsp/plugin/clap_parallel.hpp) receive identical MIDI on 16 channels with different setups. Before launching threads, the host requires distinct setup records and distinct non-silent reference outputs. Each worker repeatedly resets its own instance and checks 32 blocks of 128 stereo frames sample by sample. Threads stop and join before final state capture and before the separate offline replay of the primary stream. Only the primary instance receives the 200 routing changes.

The [device probe](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) records peer_a_cycles and peer_b_cycles on the final packet of each pass in wasapi-parallel.csv. These count completions between the pre-Start sample and end of the packet loop. Whole-run counts include work outside these windows. The [checker](../../../../../../sdk/instrument-dsp/plugin/restart_check.py) verifies all 200 setup transitions and the [analyzer](../../../../../../sdk/instrument-dsp/plugin/wasapi.py) requires both workers to progress in every pass. An identical pair of setups and six malformed traces were rejected. The earlier retained-mode trace still passed.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · 48 kHz · 480 frames · up to 32 voices per instance · 128-frame CLAP limit · one run

| Primary instance | Median µs | p99 µs | Maximum µs | Over 10 ms |
|---|---:|---:|---:|---:|
| Stop through Start | 762.9 | 1160.1 | 4600.0 | 0/200 |
| Packet processing | 346.1 | 434.6 | 839.6 | 0/6432 |
| Wake to release | 357.8 | 448.1 | 857.2 | 0/6432 |

| Worker | Whole-run cycles | In playback windows | Minimum per pass |
|---|---:|---:|---:|
| Original setup | 20075 | 20049 | 27 |
| Rotated setup | 20127 | 20102 | 28 |

All 3087360 primary stereo frames matched unsplit MIDI replay. Zero empty queues. The transition history matched the [separate-process trial](#restart-load) byte for byte. Stopped intervals are reported separately from packet deadlines. This test does not cover a shared output mix, three synchronized real-time streams or a DAW.

<a id="synchronous-mix"></a>
## Three synchronized instruments on one stereo bus

EN · All three instances and the stereo sum share one audio thread and one 480-frame deadline. The host sets the maximum CLAP call length to 64, 128 or 256 frames. Each mix matched three separately rendered sources sample for sample before silencing.

JA · 1本の音声スレッドで3音源を同じサンプル時刻から順に処理し、ステレオに合成します。出力期限は480フレーム分で、ホストからCLAPの処理上限を64・128・256フレームに設定できます。各条件で無音化前の全サンプルが個別処理した3音源の合成結果と一致しました。

ES · Un hilo procesa las tres instancias y la suma estéreo con un plazo común de 480 cuadros. El host limita cada llamada CLAP a 64, 128 o 256 cuadros. Antes de silenciar la salida, cada mezcla coincidió muestra por muestra con la suma de los tres renderizados individuales.

中文 · 同一音频线程按相同的采样时刻依次处理三个实例并混合成立体声，共用480帧的处理期限。宿主可将每次 CLAP 调用限制为64、128或256帧。各组静音前的混音结果均与单独渲染后相加的结果逐样本一致。

Use the [host build and setup.bin](#route-restart) in a fresh directory. The [host](../../../../../../sdk/instrument-dsp/plugin/clap_host.cpp) rejects unsupported limits. Check exit status before reading the trace.

```powershell
foreach ($limit in 64,128,256) {
    ./clap_host.exe --wasapi-mix $limit
    if ($LASTEXITCODE) { throw "mix failed" }
    python "$env:SRC/wasapi.py" "wasapi-mix-$limit.csv"
    if ($LASTEXITCODE) { throw "trace failed" }
}
```

The [device loop](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) prepares three input queues and output buffers before playback. The [mixer](../../../../../../sdk/instrument-dsp/plugin/clap_mix.hpp) uses the same steady_time for all sources and advances it by the slice offset. Each instance has a separate 16-channel state. Inputs and linear gains are fixed for this test.

| Source | Input | Gain | Unsplit offline check |
|---|---|---:|---|
| A | 16 merged tracks | 1/4 | Direct channel events |
| B | Retriggers, CC64 and CC66 | 1/8 | Explicit key releases |
| C | Restored setup, pedals and pitch bend | 1/16 | Same MIDI without slicing |

Fresh instances render one complete source at a time. The reference adds them in A, B, C order. Acceptance requires non-silent sources and exact float equality in both channels. The [analyzer](../../../../../../sdk/instrument-dsp/plugin/wasapi.py) checks mix_sources and cumulative mix_frame. It reports mix_wait_us for device event waits and the coarse GetThreadTimes total mix_cpu_us on the final row. Packet processing includes all three renders and summation. Wake to release also includes event preparation and output copy. Device wait includes normal pacing and does not isolate preemption.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 480 frames per packet · up to 32 voices per instance · one run per limit

| CLAP limit | Total calls | Processing µs median / p99 / max | Wake to release µs median / p99 / max | Processing / submission over 10 ms |
|---:|---:|---:|---:|---:|
| 64 | 24576 | 723.50 / 1523.3 / 2319.6 | 746.85 / 1556.9 / 2352.7 | 0 / 0 |
| 128 | 12288 | 740.05 / 2869.8 / 3515.2 | 759.25 / 2909.3 / 3560.6 | 0 / 0 |
| 256 | 6144 | 670.40 / 1010.3 / 1148.8 | 687.10 / 1031.9 / 1178.8 | 0 / 0 |

Each run included 1024 packets, 491520 exact stereo frames and zero empty queues. Packet peaks matched across limits, with maximum 0.188996. The host rejected limit 129. Six malformed traces were rejected and the existing single-instance track test passed. No DAW, audible output, or device periods shorter than 480 frames were tested here.

<a id="mix-controls"></a>
## Sample-timed gain and mute on the stereo bus

EN · The [three-source mix](#synchronous-mix) can change each source level at a specified sample. A mute silences that contribution while voices, pedals and gain ramps continue. This development host uses a fixed test sequence. The published plug-in parameter list is unchanged.

JA · [3音源ミックス](#synchronous-mix)で音源ごとに指定サンプルから音量を変更できます。ミュート中も発音、ペダル、フェードは進み、解除時点の音量で合成に戻ります。開発用ホストの試験列は固定です。公開プラグインのパラメーターは変更していません。

ES · Cada fuente de la [mezcla](#synchronous-mix) cambia de nivel en la muestra indicada. Durante el silencio siguen avanzando las voces, los pedales y las rampas. El host de prueba usa una secuencia fija. Los parámetros publicados del complemento se mantienen.

中文 · [三音源混音](#synchronous-mix)可从指定采样点调整各音源音量。静音时发声、踏板和音量渐变继续推进，解除静音后按当前音量混合。测试宿主使用固定序列，已发布的插件参数保持不变。

Use the same build directory and setup.bin as the fixed mix. Run the [device-free test](../../../../../../sdk/instrument-dsp/plugin/clap_mix_controls_test.cpp) from an x64 MSVC developer shell. The [host](../../../../../../sdk/instrument-dsp/plugin/clap_host.cpp) and [CSV analyzer](../../../../../../sdk/instrument-dsp/plugin/wasapi.py) use separate files for each slice limit.

```powershell
cl /nologo /O2 /MT /W4 /std:c++17 /EHsc "$env:SRC/clap_mix_controls_test.cpp"
if ($LASTEXITCODE) { throw "build failed" }
./clap_mix_controls_test.exe
if ($LASTEXITCODE) { throw "gain test failed" }
foreach ($limit in 64,128,256) {
    ./clap_host.exe --wasapi-mix-controls $limit
    if ($LASTEXITCODE) { throw "mix failed" }
    python "$env:SRC/wasapi.py" "wasapi-mix-controls-$limit.csv"
    if ($LASTEXITCODE) { throw "trace failed" }
}
```

[Host control code](../../../../../../sdk/instrument-dsp/plugin/clap_mix_controls.hpp) · [Mixer](../../../../../../sdk/instrument-dsp/plugin/clap_mix.hpp) · [Device loop](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp)

The host validates the ordered list before starting WASAPI. Offsets are zero-based within a repeating 15360-frame period. Source indices 0–2 select A–C. Gain is linear in [0,1]. Duration zero sets the level immediately. A ramp of N frames applies its first increment at the event and reaches its target on the Nth frame. A new ramp starts from the current level. Events at the same offset use list order. Mute accepts only 0 or 1 and zero duration. Immediate switches can click. No live edits or click suppression were tested.

| Source | Gain changes by frame | Muted frames, inclusive |
|---|---|---|
| A | 479 to 1/8 over 256 frames, 8192 to 1/4 over 128 | 1920–3840 |
| B | 512 to 1/4 immediately, 8192 to 1/8 over 128 | 128–3423 |
| C | 3841 to 1/8 immediately, 8192 to 1/16 over 128 | 2655–6975 |

The offline reference derives gains directly from absolute sample position. The device-free test checks all three gains across 491520 frames, interrupted ramps, equal-time ordering and invalid controls. The analyzer checks mix_controls and all_muted_frames per packet and zero peak for fully muted packets. Ten altered traces were rejected. The fixed 128-frame mix still passed.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 480 frames per packet · up to 32 voices per instance · one run per limit

| CLAP limit | Processing µs median / p99 / max | Wake to release µs median / p99 / max | Processing / submission over 10 ms |
|---:|---:|---:|---:|
| 64 | 754.25 / 2947.0 / 3602.0 | 773.65 / 2987.7 / 3642.1 | 0 / 0 |
| 128 | 772.60 / 2413.2 / 3165.4 | 792.30 / 2443.8 / 3208.3 | 0 / 0 |
| 256 | 761.50 / 2472.9 / 2896.4 | 779.95 / 2505.1 / 2936.4 | 0 / 0 |

Each run had 384 events, 24608 fully muted frames, 1024 packets and zero empty queues. All 491520 stereo frames matched the separately rendered sum exactly before endpoint silencing. Peak 0.140081. No DAW or audible test.

<a id="mute-fades"></a>
## Reversible mute fades

EN · The development host can fade each mute over 128 frames (2.67 ms at 48 kHz). A reversal starts from the current level. The [immediate mode](#mix-controls) remains available. The measurements below are numerical, with no listening test.

JA · 開発用ホストに、音源ごとに128フレーム（48 kHzで約2.67 ms）かけてミュートと解除を行う設定を追加しました。途中で反転するとその時点の係数から戻ります。[即時切り替え](#mix-controls)も選べます。以下は波形の測定値で、聴感は未検証です。

ES · El host de desarrollo permite silenciar y reactivar cada fuente en 128 cuadros (2,67 ms a 48 kHz). Al invertir el cambio se parte del nivel actual. Se conserva el [modo inmediato](#mix-controls). Solo se midió la señal, sin prueba de escucha.

中文 · 开发宿主支持用128帧（48 kHz 时约2.67毫秒）淡出静音或淡入恢复。中途反向从当前系数开始。仍可使用[即时切换](#mix-controls)。以下仅为波形测量结果，未做听感测试。

Use the same build, setup.bin and [device-free test](../../../../../../sdk/instrument-dsp/plugin/clap_mix_controls_test.cpp) as the gain example. The new mode uses the same 384 events. The plug-in ABI and parameters are unchanged.

```powershell
foreach ($limit in 64,128,256) {
    ./clap_host.exe --wasapi-mix-fades $limit
    if ($LASTEXITCODE) { throw "fade test failed" }
    python "$env:SRC/wasapi.py" "wasapi-mix-fades-$limit.csv"
    if ($LASTEXITCODE) { throw "trace failed" }
}
```

The [host control](../../../../../../sdk/instrument-dsp/plugin/clap_mix_controls.hpp) multiplies ongoing gain automation by a separate linear mute envelope. The first step occurs at the event sample and the last reaches the target exactly. A repeated target does not prolong a fade. Mute event duration stays zero. The host selects the fade length at preparation. Each 15360-frame cycle is fully muted from frame 2782 through 3423 inclusive. The [trace checker](../../../../../../sdk/instrument-dsp/plugin/wasapi.py) validates mute_fade_frames and counts only frames where all three envelopes are zero.

[Offline comparison](../../../../../../sdk/instrument-dsp/plugin/clap_mix.hpp) uses the same separately rendered source samples for both mixes. For each of 192 mute or unmute events, compare the 128 output frames starting at the event with their immediately preceding samples. Absolute maxima over both channels use linear sample units.

| Maximum absolute change | Immediate | 128-frame fade |
|---|---:|---:|
| Adjacent samples in full mix | 0.0828337 | 0.0782519 |
| Gain-change term per source | 0.0600813 | 0.000809105 |

For source sample x and effective gain g, the second row measures |x[n] × (g[n] − g[n−1])| where the two gain increments differ. The approximately 98.7% reduction applies only to this term. The mixed signal also contains source waveform changes. No perceptual reduction or click-free output is inferred.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 480 frames per packet · 3 sources up to 32 voices each · one run per limit

| CLAP limit | Processing µs median / p99 / max | Wake to release µs median / p99 / max | Processing / submission over 10 ms |
|---:|---:|---:|---:|
| 64 | 724.45 / 1846.9 / 2511.5 | 742.00 / 1878.5 / 2570.1 | 0 / 0 |
| 128 | 812.80 / 2738.1 / 3940.8 | 829.85 / 2775.4 / 3983.2 | 0 / 0 |
| 256 | 844.25 / 3181.8 / 3718.4 | 863.55 / 3261.8 / 3770.8 | 0 / 0 |

Each run matched 491520 stereo frames exactly, with 20544 fully muted frames and no empty queues in 1024 packets. The unit test checked both modes frame by frame, reversed a fade during a gain ramp and exercised duplicate targets and cycle boundaries. Thirteen altered traces and slice limit 129 were rejected. Immediate mode passed at limit 128. No DAW test.

<a id="stereo-pan"></a>
## Sample-timed stereo pan

EN · Each of the three sources moves independently while [gain and mute fades](#mute-fades) continue. Center preserves the original stereo image. At either extreme both inputs sum to the selected side. Reserve headroom for correlated signals.

JA · [音量とミュートのフェード](#mute-fades)中も3音源の定位を個別に動かせます。中央では元のステレオ信号を保ち、左右端では両チャンネルを片側に足します。左右に似た信号が入るとピークが上がるため、音量に余裕を持たせてください。

ES · Las tres fuentes se desplazan de forma independiente durante los [fundidos](#mute-fades). En el centro se conserva la imagen estéreo. En los extremos se suman ambos canales en un lado. Deje margen para señales correlacionadas.

中文 · [音量和静音渐变](#mute-fades)期间仍可单独控制三个音源的声像。居中时保持原来的立体声，移到两端时将左右信号相加送至一侧。左右信号相似时需留出峰值余量。

Use the [three-source setup](#synchronous-mix) and run the [device-free test](../../../../../../sdk/instrument-dsp/plugin/clap_mix_controls_test.cpp) as in the [gain example](#mix-controls). This is a fixed development-host sequence. The published plug-in ABI and parameters are unchanged.

```powershell
foreach ($limit in 64,128,256) {
    ./clap_host.exe --wasapi-mix-pan $limit
    if ($LASTEXITCODE) { throw "pan test failed" }
    python "$env:SRC/wasapi.py" "wasapi-mix-pan-$limit.csv"
    if ($LASTEXITCODE) { throw "trace failed" }
}
```

The [pan control](../../../../../../sdk/instrument-dsp/plugin/clap_pan.hpp) validates a sorted list before playback. Position p ranges from −1 to +1. For p ≥ 0 the [mixer](../../../../../../sdk/instrument-dsp/plugin/clap_mix.hpp) uses ((1−p)L, R+pL). For p < 0 it uses (L−pR, (1+p)R). This linear mapping preserves L+R before gain. Power can vary and opposing signals can cancel. There is no limiter.

Each event starts a linear ramp on its zero-based frame and reaches the target on the last frame of its duration. Duration zero switches immediately. Equal timestamps follow list order. Retargeting uses the current position. Muted sources continue moving. Each 15360-frame period starts centered.

| Source | First move | Next move | Return to center |
|---|---|---|---|
| A | Frame 127, left over 128 frames | 3841, right over 256 | 8192 over 256 |
| B | Frame 512, right over 256 frames | Hold | 8192 over 256 |
| C | Frame 479, left over 128 frames | 6976, right over 128 | 8192 over 256 |

The offline comparison uses an absolute-time formula and separate unsliced renders. The [analyzer](../../../../../../sdk/instrument-dsp/plugin/wasapi.py) checks pan_events, left_peak and right_peak. It checks zero right output on packets wholly within frames 606–3423 and zero left within 7103–8191. Unit checks cover center, extremes, channel sum, reversal, ordering and invalid events. Eighteen altered traces and slice limit 129 were rejected. The earlier mute fade mode passed at 128.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 480 frames per packet · 3 sources up to 32 voices each · one run per limit

| CLAP limit | Processing µs median / p99 / max | Wake to release µs median / p99 / max | Processing / submission over 10 ms |
|---:|---:|---:|---:|
| 64 | 769.95 / 2902.2 / 3633.5 | 793.00 / 2941.5 / 3674.0 | 0 / 0 |
| 128 | 769.30 / 1813.8 / 1987.2 | 789.45 / 1839.5 / 2018.8 | 0 / 0 |
| 256 | 707.30 / 1978.9 / 2862.2 | 728.15 / 2005.2 / 2904.8 | 0 / 0 |

Each run had 256 pan events and 384 gain or mute events. All 491520 stereo frames matched exactly. Each run had 1024 packets and zero empty queues. Linear peaks were 0.194078 left and 0.271754 right. No listening or DAW test.

<a id="host-blocks"></a>
## Host-supplied automation in variable blocks

EN · A C++17 host can supply gain, mute and pan lists for each block. Keep one mixer across calls. Empty lists continue active ramps. Invalid input leaves the mixer and output unchanged. Only the inner CLAP and mix blocks varied in this trial.

JA · C++17のホストからブロックごとに音量・ミュート・パンのイベント列を渡せます。同じミキサーを使い続けると、イベントがない区間でもフェードが進みます。不正な入力は出力と制御状態を変更せずに拒否します。可変長にしたのはCLAPとミキサーの処理単位です。

ES · El host C++17 entrega listas de ganancia, silencio y paneo por bloque. Conserve el mezclador entre llamadas. Las rampas continúan sin eventos. Una entrada inválida deja intactos la salida y el estado. Solo varió la longitud de los bloques internos de CLAP y mezcla.

中文 · C++17 宿主按块传入音量、静音和声像事件。复用同一混音器时，无事件的块仍会继续渐变。无效输入不会改变输出或控制状态。本次仅改变 CLAP 和混音器的内部块长。

[Host example](../../../../../../sdk/instrument-dsp/plugin/clap_mix_blocks.hpp) · [Independent consumer](../../../../../../sdk/instrument-dsp/plugin/clap_mix_blocks_test.cpp) · [Device integration](../../../../../../sdk/instrument-dsp/plugin/clap_mix.hpp) · [Analyzer](../../../../../../sdk/instrument-dsp/plugin/wasapi.py)

The example mixes three planar stereo inputs. For example, a host can change source B on the last frame of a block and continue the fade through a shorter block. The compiled [consumer](../../../../../../sdk/instrument-dsp/plugin/clap_mix_blocks_test.cpp) compares a non-repeating 1024-frame sequence against 12 calls with different lengths. No CLAP library or device is needed for this test.

```cpp
bool HostMix::process(unsigned n, const Input (&in)[3], float *left, float *right,
                      const MixControl *controls, unsigned count,
                      const PanEvent *pan, unsigned pans);
```

Use 1–8192 frames and at most 256 events per list. Offsets are relative to this call, sorted in [0,n). Events at n belong to the next block at zero. Equal timestamps preserve order within a list. Null event pointers require zero count. Buffers must span n floats per plane. Use separate left and right outputs, either disjoint from inputs or exactly replacing the corresponding first input planes. The caller owns all buffers and lists for the call. Keep one HostMix per stream on the audio thread. No allocation or file I/O occurs in process. It returns false before rendering on validation failure. See [gain](#mix-controls), [128-frame mute fades](#mute-fades) and [pan](#stereo-pan) for value ranges and timing. This reference example adds no plug-in ABI or public SDK export.

Run in an x64 MSVC developer shell with SRC pointing to this directory. For the device test, use the [stereo setup](#synchronous-mix) and the rebuilt host.

```powershell
cl /nologo /O2 /MT /W4 /WX /std:c++17 /EHsc "$env:SRC/clap_mix_blocks_test.cpp"
if ($LASTEXITCODE) { throw "build failed" }
./clap_mix_blocks_test.exe
if ($LASTEXITCODE) { throw "block test failed" }
foreach ($limit in 64,128,256) {
    ./clap_host.exe --wasapi-mix-blocks $limit
    if ($LASTEXITCODE) { throw "device test failed" }
    python "$env:SRC/wasapi.py" "wasapi-mix-blocks-$limit.csv"
    if ($LASTEXITCODE) { throw "trace failed" }
}
```

The host rotates through 1, 63, 64, 127, 128, 97, 255 and 256 frames, clipping each request to the selected limit and remaining packet. Each 480-frame packet advances the starting index by one. The analyzer reconstructs the schedule and checks mix_blocks. The device test uses the existing repeating pan and gain fixture. Validation covers rejected blocks, continuation after failure, in-place output and 20 altered traces. The fixed 128-frame pan regression passed.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 480 frames per packet · 3 sources up to 32 voices each · one run per limit

| Block min–max | Mix blocks | CLAP calls | Processing µs median / p99 / max | Wake to release µs median / p99 / max | Processing / submission over 10 ms |
|---|---:|---:|---:|---:|---:|
| 1–64 | 9344 | 28032 | 680.20 / 1038.1 / 1775.1 | 699.40 / 1057.2 / 1806.3 | 0 / 0 |
| 1–128 | 5504 | 16512 | 748.80 / 3230.3 / 3748.7 | 768.65 / 3283.4 / 3801.2 | 0 / 0 |
| 1–256 | 4352 | 13056 | 747.15 / 2692.8 / 3304.6 | 767.60 / 2730.2 / 3349.8 | 0 / 0 |

Each run matched 491520 stereo frames exactly against separate unsliced renders. All 1024 packets had positive padding. The three runs had identical per-packet left and right peaks. No variable device period, external DAW or listening test.

<a id="automation-seek"></a>
## Restoring mixer automation on seeks and loop returns

EN · Seek the [three-source mixer](#host-blocks) to any prepared frame, including the middle of a fade. The audio clock keeps advancing. The host restores gain, mute and pan only. Voices, pedals and effect tails continue.

JA · [3音源ミキサー](#host-blocks)で、フェード途中を含む指定位置の音量・ミュート・パンを復元します。音声処理の時計は進み続け、発音・ペダル・残響は巻き戻しません。曲全体のシークは未検証です。

ES · El [mezclador](#host-blocks) recupera ganancia, silencio y paneo incluso en mitad de una transición. El reloj de audio sigue avanzando. Las voces, los pedales y las colas de efectos continúan.

中文 · [三音源混音器](#host-blocks)可恢复指定位置的音量、静音和声像，包括渐变中途。音频时钟持续前进，发声、踏板和效果尾音不会回退。

[Timeline example](../../../../../../sdk/instrument-dsp/plugin/clap_mix_timeline.hpp) · [Device-free consumer](../../../../../../sdk/instrument-dsp/plugin/clap_mix_timeline_test.cpp) · [Device integration](../../../../../../sdk/instrument-dsp/plugin/clap_device.hpp) · [Trace checker](../../../../../../sdk/instrument-dsp/plugin/wasapi.py)

```cpp
bool MixTimeline::prepare(unsigned frames, const MixControl *events, unsigned count,
                          const PanEvent *positions, unsigned panCount);
bool MixTimeline::restore(unsigned frame, HostMix &mix) const;
```

Build the timeline off the audio thread. Prepare copies both sorted lists with absolute frame offsets, up to 256 events per list and 1–1048576 frames. Invalid input returns false and preserves the previous timeline. Rebuild after edits and keep it immutable during playback. Each checkpoint holds the state immediately before its frame. Restore copies one checkpoint and advances at most 127 frames without allocating. An unprepared timeline or a frame outside [0,frames) returns false without modifying the mixer.

Split a block at any jump. Restore before processing the destination and supply events starting at that frame exactly once, rebased to block offsets. Restore frame zero for a reset. The [consumer](../../../../../../sdk/instrument-dsp/plugin/clap_mix_timeline_test.cpp) compares all 15360 target positions and up to 37 following frames including the target against a continuous render. It also checks invalid requests, copied inputs and event ownership at frame 128.

Use an x64 MSVC developer shell and the [host block setup](#host-blocks). The first test needs no device.

```powershell
cl /nologo /O2 /MT /W4 /WX /std:c++17 /EHsc "$env:SRC/clap_mix_timeline_test.cpp"
if ($LASTEXITCODE) { throw "build failed" }
./clap_mix_timeline_test.exe
if ($LASTEXITCODE) { throw "seek test failed" }
foreach ($limit in 64,128,256) {
    ./clap_host.exe --wasapi-mix-seek $limit
    if ($LASTEXITCODE) { throw "device test failed" }
    python "$env:SRC/wasapi.py" "wasapi-mix-seek-$limit.csv"
    if ($LASTEXITCODE) { throw "trace failed" }
}
```

The probe restores every four packets. The automation_frame targets 0, 530, 530, 3444, 8250, 6976, 2690 and 3841 repeat 32 times. The repeated 530 region exercises a 1920-frame loop. The mix_frame clock and CLAP steady_time remain monotonic. This fixed fixture requires 480-frame device packets. The [offline replay](../../../../../../sdk/instrument-dsp/plugin/clap_mix.hpp) uses absolute-time gain and pan formulas with separate unsliced source renders.

Windows 11 x64 · MSVC 2022 17.14.45 /O2 · Python 3.12 · CLAP 1.2.7 · rc.7 · silent shared WASAPI · MMCSS Audio · 48 kHz · 3 instances up to 32 voices each · one run per limit

| Inner block min–max | Processing including restore µs median / p99 / max | Wake to release µs median / p99 / max | Processing / submission over 10 ms |
|---|---:|---:|---:|
| 1–64 | 722.95 / 2758.4 / 3298.8 | 741.65 / 2801.2 / 3346.6 | 0 / 0 |
| 1–128 | 746.45 / 1957.2 / 3806.1 | 765.20 / 1985.0 / 3852.8 | 0 / 0 |
| 1–256 | 840.00 / 3414.8 / 4095.9 | 869.05 / 3463.7 / 4151.2 | 0 / 0 |

Each run included 256 restores, 512 gain or mute events and 320 pan events. All 491520 stereo frames matched exactly, with zero empty queues over 1024 packets. The checker rejected 25 altered traces. The prior variable-block mode passed at limit 128. No DAW, audible continuity test or plug-in ABI change.
