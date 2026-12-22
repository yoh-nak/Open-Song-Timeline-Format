# OSTF Synth 0.28.0-rc.4 · Windows x64 CLAP preview

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted

<a id="ja"></a>
## 日本語

OSTFSynth.clap をホストがスキャンする CLAP フォルダーに置き、再スキャン後にインストゥルメントとして読み込みます。MIDI 1.0 を有効にしてノートを送ります。初期音色は鋸歯状波です。各チャンネルで下表の Program Change をノートより先に送ってください。プロジェクトを開き直したときも音色とコントローラーを再送してください。専用画面と状態保存は未実装です。実 DAW と再生期限は未検証です。

<a id="en"></a>
## English

Place OSTFSynth.clap in a CLAP folder scanned by the host. Rescan, insert OSTF Synth as an instrument and send MIDI 1.0. The default is saw. Send the program before the first note on each channel. Resend programs and controllers when reopening projects. No editor or saved state. DAW operation and audio deadlines remain unverified.

<a id="es"></a>
## Español

Coloque OSTFSynth.clap en una carpeta CLAP que examine el anfitrión. Vuelva a explorar, inserte OSTF Synth como instrumento y envíe MIDI 1.0. La onda inicial es de sierra. Envíe el programa antes de la primera nota de cada canal. Al reabrir, reenvíe programas y controles. Sin editor ni estado guardado. No se verificaron DAW ni plazos de audio.

<a id="zh"></a>
## 简体中文

将 OSTFSynth.clap 放入宿主扫描的 CLAP 文件夹。重新扫描并加载 OSTF Synth 乐器，发送 MIDI 1.0。默认波形为锯齿波。各通道先发送音色切换，再发送音符。重新打开工程时需重发音色和控制器。没有编辑器或状态保存功能。未验证实际 DAW 或音频处理期限。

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

## Contract

- ID `org.ostf.instrument.synth`. One MIDI 1.0 input, one main stereo float32 output, no audio input. No separate synth DLL. Host owns device and scheduling. No CLAP native note dialect, MIDI 2, MPE, GUI, state, exposed parameters or GM/GM2 bank.
- Port 0 takes Note On/Off, CC7/10/11/64/72/74/120/123, Pitch Bend ±2 semitones and local Program Change 0–3. Ignore other controls, bank selects, unrelated messages, ports and programs. Some hosts display programs as 1–4. At offset 0 send C0 01 then 90 45 64 to play FM A4 on channel 1. Send 80 45 00 to release.
- Process in sorted frame order. Keep simultaneous events in input order. Split requests over 4096 frames internally. Up to 4096 input headers and 256 accepted events per callback. Invalid timing, malformed MIDI payloads and overload return CLAP_PROCESS_ERROR, silence valid stereo output and reset voices and channels. Stop/start retains voices. Reset and deactivation clear them.
- CLAP activation accepts finite 1000–1000000 Hz including fractional rates. This is an input bound, not a quality guarantee. Delay storage scales with rate at activation. Notes whose fundamental could reach Nyquist at maximum bend are ignored. The separate C11 DLL retains integer 32000–96000 Hz. No allocation or device calls in the audio callback.

## Build and check

Use an empty folder in the VS 2022 x64 Developer Command Prompt. Set EX to the source plugin folder. Use the [official MIT CLAP headers](https://github.com/free-audio/clap/tree/29ffcc273be7c7c651f6c9953b99e69700e2387a) 1.2.7. No SDK libraries are linked. Retain both license files with the module. The [validator](https://github.com/free-audio/clap-validator/releases/tag/0.4.1) is an optional separate test tool.

```bat
git clone --depth 1 --branch 1.2.7 https://github.com/free-audio/clap.git clap-sdk
set "CLAP_SDK=%CD%\clap-sdk"
call "%EX%\clap-build.cmd"
call "%EX%\clap-test.cmd"
certutil -hashfile clap-demo.wav SHA256
clap-validator validate "%CD%\OSTFSynth.clap"
```

Windows 11 x64, MSVC 2022 17.14.45, instrument probe 1. The host loads the module dynamically with no DSP linkage. At 48 kHz, widths 1, 63, 128, 257, 512, 4096, 4097 and 8192 produced the same 576000 stereo PCM16 frames as the published C11 synth demo. WAV SHA-256 `a9e34e72e45e2166f04d3b636f154554fbc5fa23dfbb8377d6f24892f179f5e3`. Also checked offset 4096, stop/resume, reset, event overflow, unordered events and recovery. clap-validator 0.4.1 reported 19 passed, 0 failed, 0 warnings, 25 skipped. Skips are not coverage. No physical audio endpoint or third-party DAW was tested.
