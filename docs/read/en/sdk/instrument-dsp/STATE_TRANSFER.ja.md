<a id="keys-0260-rc1--ホスト間の設定引き継ぎ"></a>
# Keys 0.26.0-rc.1 · Setting transfer between hosts

[![English](../../../../images/nav/lang-en.svg)](STATE_TRANSFER.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/instrument-dsp/STATE_TRANSFER.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/instrument-dsp/STATE_TRANSFER.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/instrument-dsp/STATE_TRANSFER.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/instrument-dsp/STATE_TRANSFER.ja.md)


[Japanese API](../../../../../sdk/instrument-dsp/README.md) · [English](../../../../../sdk/instrument-dsp/START.en.md) · [Español](../../../../../sdk/instrument-dsp/START.es.md) · [简体中文](../../../../../sdk/instrument-dsp/START.zh.md)

<a id="契約の範囲"></a>
## Scope of contract

[StateTransfer](../../../../../sdk/instrument-dsp/state_transfer.hpp) is an independent contract for playing the C++17 source built-in two-part keyboard sound source from the head in the settings at the time of saving.OSTF score specification, VST3, CLAP, AU binary state will not be changed.Identify different formats and plugins of the same name.

|Identification|The value that this version accepts|
|---|---|
|Exchange format|KeysState 1|
|Implementation format|cpp17-source|
|namespace|org.open-song-timeline-format|
|Plugin ID pluginId|instrument.keys|
|version|0.26.0-rc.1|
|Save Settings|SharedKeys 1 to 4 regular output and 2 part reuse flag|

The namespace of this library is a logical name.A string is matched with a case-sensitive match.No implicit migration to patch, official and other RC.Normal and high-speed versions use the same preservative expression.There is no guarantee to match the calculation round.

Saved Slots 17 [WriterAdapter](../../../../../sdk/instrument-dsp/save_host.cpp)session/B [ConsumerAdapter](../../../../../sdk/instrument-dsp/restore_consumer.cpp) Only solved.Get Identity from a registered implementation.Do not pass the string in the file as it is, or load it as a path.The receiver keeps the unknown original as it is, and does not automatically select the substitute sound source.

<a id="バイト表現と互換条件"></a>
## Byte expression and compatibility conditions

[Examples](../../../../../sdk/instrument-dsp/handoff/keys.state) accepts at most 2304 ASCII bytes with LF and no BOM. The first line contains CRC-32/ISO-HDLC of the remaining bytes as eight lowercase hexadecimal digits. The next five lines follow the table from interchange format to implementation version. The next line gives one digit per part in order 0, 1. A value of 1 enables voice reuse. The remaining data is [SharedSetup](../../../../../sdk/instrument-dsp/shared_setup.hpp) The output itself contains the LF of the end.CRC detects accidental changes and cannot be used to authenticate the sender.

Save routing, ADSR, filters, bend range, vibrato, receive channel, portamento and reuse settings separately from playback position.

<a id="api-と失敗時の扱い"></a>
## API and failure handling

```cpp
static Result StateTransfer::save(const SharedKeys& source, std::string& out);
static Result StateTransfer::restore(SharedKeys& live, double rate, std::string_view bytes,
                                     const Identity* installed, Confirm confirm = nullptr);
using Confirm = bool (*)(const SharedKeys&) noexcept;
```

Use a prepared instrument on an exclusive control thread or stop the instrument first. Save and restore allocate strings and may throw on allocation failure. Keep them outside audio callbacks. Inspect the temporary instance without retaining a reference.

```mermaid
flowchart LR
  A[原本とローカル登録情報] --> B[CRC・識別情報・版を照合]
  B --> C[別インスタンスに適用]
  C --> D[再保存した全バイトとホスト条件を照合]
  D -->|成功| E[切り替え]
  B -->|失敗| F[原本と現行音源を維持]
  C -->|失敗| F
  D -->|失敗| F
```

|Result|Judgment and Treatment|
|---|---|
|ok|Save success or change after confirmation|
|unprepared|Unprepared storage request.Maintain output destination|
|pluginMissing|nullptr local solution results|
|identityMismatch|Different formats, namespaces and IDs|
|versionMismatch|No exchange, implementation, and SharedKeys versions|
|corruptState|Unauthorized size, CRC, structure, flags, and setting values|
|invalidRate / invalidBlock|Rate 32000 to 192000 Hz Outside or host example length 1 to 512|
|applyFailed|Valid settings cannot be applied at the target rate, etc.|
|verificationFailed|Re-save after application is different from the original, or additional host confirmation is rejected|

First check the original size and CRC.If there are multiple causes, it will return the first detection.Even if it can be converted to settings, if the byte expression changes, it will not switch.Maintain the sound source and the sound being played when failing.

<a id="独立したオフライン試験"></a>
## Independent offline testing

[Save Host](../../../../../sdk/instrument-dsp/save_host.cpp) 512 frames are played by the normal renderStereo.[Processes](../../../../../sdk/instrument-dsp/restore_consumer.cpp) returns the state and [MIDI Event Column](../../../../../sdk/instrument-dsp/handoff/keys.events) Read only and play 127 frames at high speed version renderCombined.This is an independent consumer that incorporates the same DSP source.Comparison of output [Python Script](../../../../../sdk/instrument-dsp/verify_handoff.py) will be done later.

- KeysEvents 1 starts with the version, 48000 Hz and 72000 frames. The next 20 lines give absolute frame, zero-based track, MIDI 1.0 status and two data bytes in decimal. This custom fixture is distinct from SMF. Sort equal positions by track and retain file order within each track.
- 48 kHz for 1.5 seconds, interleaved stereo little-endian float32, no header, 576000 bytes. No timing or gain correction. Both files must have finite samples, peak 0.01 to 1 and per-channel maximum error at most 1e-6 and RMS error at most 1e-7 relative to full scale 1.
- Windows 11 x64 22621.4317, MSVC 2022/O2, 2026-12-20 results are the maximum error and error 0 on both sides.Peak 0.272948623.SHA-256 for both files `9afeb79270d927d68b0524fab4fab2f539535a566d970174e3c38dde79a2f376`。WAV for hearing is converted to PCM16 after comparison.

Use Visual Studio 2022 x64 Developer Prompt and Python 3.10 or higher in the root of a new working copy.Output is overwritten.

```bat
mkdir producer
mkdir consumer
cl /nologo /EHsc /std:c++17 /W4 /O2 /Fe:producer\save_host.exe save_host.cpp
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE /Fe:consumer\restore_consumer.exe restore_consumer.cpp
cd producer
save_host.exe
cd ..
copy /b producer\keys.state consumer\keys.state
copy /b producer\keys.events consumer\keys.events
cd consumer
restore_consumer.exe
cd ..
python verify_handoff.py
python check_rejections.py consumer\restore_consumer.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 state_tests.cpp && state_tests.exe
```

Copy the handoff 2 file to the consumer if you want to play without running the saver.[Denied Test](../../../../../sdk/instrument-dsp/check_rejections.py) also checks invalid examples with recomputed CRCs.[State Test](../../../../../sdk/instrument-dsp/state_tests.cpp) also compares subsequent audio after a failure.

<a id="リアルタイム試験は別判定"></a>
## Real-time tests are determined separately

[KeysHost](../../../../../sdk/instrument-dsp/host_example.hpp) Call Transfer::Result prepareState(int rate, std::size_t block, std::string_view bytes, const Transfer::Identity* installed, Transfer::Confirm confirm=nullptr) and Transfer::Result capture(std::string& bytes) const on the control thread. Start restores prepared state and stop silences immediately. Discard events while stopped. Capture returns prepared state while stopped. Save changes exclusively before stopping. Playback position is not restored.

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 host_controls.cpp && host_controls.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 wasapi_host.cpp && wasapi_host.exe
wasapi_host.exe --starve
```

- [Control Test](../../../../../sdk/instrument-dsp/host_controls.cpp) 12 conditions of 48/96/192 kHz × 64/127/480/512 frame succeeded.Checked press key, pedal, re-attach key, silence, and restart during stopping.In the state test, we confirmed unprepared, unauthorised length, the 63rd in the block, the end rejection and silent, and reset settings restore.
- [WASAPI](../../../../../sdk/instrument-dsp/wasapi_host.cpp) starts by saving and restoring a dedicated four-track setup, separate from the offline three-track material.

|Number of sounds|Examination|Median µs|p99 µs|Max µs|Overruns|Empty queue at notification|Extra refills|
|---:|---|---:|---:|---:|---:|---:|---:|
|8|Default|837.90|6584.30|27609.70|1|0|1|
|32|Default|1307.20|5720.60|11274.80|1|0|0|
|8|Intended supply stop|531.25|1898.70|7221.90|0|1|2|
|32|Intended supply stop|1541.45|10469.10|16239.00|4|1|5|

--starve takes about 90 ms off the supply just before waiting for notification after 100 block supply.This wait is not included in the processing time.Detects the queue empty in both conditions, and the residual amount returned positively after retargeting.It is not confirmed that it is not compatible with commercial DAW and other OS.Normal processing also prevents overtime.
