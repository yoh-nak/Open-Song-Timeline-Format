# OSTF Synth 0.28.0-rc.6 · Windows x64 CLAP preview

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted

<a id="ja"></a>
## 日本語

OSTFSynth.clap をホストがスキャンする CLAP フォルダーに置き、再スキャン後にインストゥルメントとして読み込みます。MIDI 1.0 を有効にしてノートを送ります。初期音色は鋸歯状波です。各チャンネルで下表の Program Change をノートより先に送ってください。ホストがCLAPの状態を保存すると、16チャンネルの音色、音量、パン、エクスプレッション、明るさ、余韻を復元できます。発音中の音、ペダル、ベンドはリセットします。専用画面はありません。実 DAW と再生期限は未検証です。

<a id="en"></a>
## English

Place OSTFSynth.clap in a CLAP folder scanned by the host. Rescan, insert OSTF Synth as an instrument and send MIDI 1.0. The default is saw. Send the program before the first note on each channel. CLAP state restores the program, volume, pan, expression, brightness and release on all 16 channels. Voices, pedal and bend reset. No editor. DAW operation and audio deadlines remain unverified.

<a id="es"></a>
## Español

Coloque OSTFSynth.clap en una carpeta CLAP que examine el anfitrión. Vuelva a explorar, inserte OSTF Synth como instrumento y envíe MIDI 1.0. La onda inicial es de sierra. Envíe el programa antes de la primera nota de cada canal. El estado CLAP restaura programa, volumen, panorama, expresión, brillo y liberación en los 16 canales. Se reinician voces, pedal y rueda de tono. Sin editor. No se verificaron DAW ni plazos de audio.

<a id="zh"></a>
## 简体中文

将 OSTFSynth.clap 放入宿主扫描的 CLAP 文件夹。重新扫描并加载 OSTF Synth 乐器，发送 MIDI 1.0。默认波形为锯齿波。各通道先发送音色切换，再发送音符。CLAP 状态可恢复 16 个通道的音色、音量、声像、表情、亮度和释音。重置发声、踏板和弯音。无编辑器。未验证实际 DAW 或音频处理期限。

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

[Implementation](clap_controls.hpp) · [Independent test](clap_controls_test.hpp)

Query CLAP_EXT_PARAMS. Stable IDs in this preview are 0x1000 + 8 × (channel − 1) + field. Fields 6 and 7 are reserved. For example 0x100C controls channel 2 brightness. Send CLAP_EVENT_PARAM_VALUE with note_id, port_index, channel and key all −1. Values are plain stepped numbers, clamped and truncated. Unknown IDs, nonfinite values and note-specific changes are ignored. No modulation extension. Time offsets are relative to the block. Equal offsets use input order. Gain and pan changes are immediate and may click.

Use flush for edits outside process, never concurrently with it. Times are ignored during flush, which accepts up to 4096 headers. A mapped MIDI change produces CLAP_EVENT_DONT_RECORD feedback with its original offset. Host automation is not echoed. A rejected output event requests a main-thread value rescan when the host supports it. State load requests a value rescan. Older rc.5 hosts can restore the same 132-byte setup but the rc.5 module does not expose automation lanes. Keep automation in the host project.

The Windows x64 probe enumerated all 96 controls, round-tripped every legal display value, verified inactive and active flush and compared parameter changes to MIDI across the 4096-frame split. All 8192 stereo float frames matched at 48 kHz. A further block contained 8192 parameter changes and one MIDI CC in both final-frame orders. This checks rendering correctness, not processing deadlines.

## Contract

- ID `org.ostf.instrument.synth`. One MIDI 1.0 input, one main stereo float32 output, no audio input. No separate synth DLL. Host owns device and scheduling. No CLAP native note dialect, MIDI 2, MPE, GUI or GM/GM2 bank.
- Port 0 takes Note On/Off, CC7/10/11/64/72/74/120/123, Pitch Bend ±2 semitones and local Program Change 0–3. Ignore other controls, bank selects, unrelated messages, ports and programs. Some hosts display programs as 1–4. At offset 0 send C0 01 then 90 45 64 to play FM A4 on channel 1. Send 80 45 00 to release.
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
