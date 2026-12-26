# OSTF SDK adoption and acceptance

[![English](../../../images/nav/lang-en.svg)](SDK_ADOPTION.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SDK_ADOPTION.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SDK_ADOPTION.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SDK_ADOPTION.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../SDK_ADOPTION.md)



Development companion to SDK 1.0.0 and OSTF 6.0.0. Hosts own their selection, interface, audio callback and output device. The contract applies to DAWs, notation applications, standalone audio software and plug-ins. [SDK 1.0.0 release](releases/SDK-1.0.0.md) · [Machine-readable SDK scope](../../../../sdk/SCOPE.json) · [Developer guide](../sdk/DEVELOPER_GUIDE.ja.md)

## Run and share the reference acceptance matrix

From the source tree, use the Python SDK environment and build TypeScript first, or point the runner to the installed Python and npm packages. The runner records independent checks for capability selection, offline PCM, Tools discovery and editing, MIDI preparation and OSTFP handoff. Supply the local C ABI library or the CLAP reference binaries to include the relevant native checks.

```sh
python examples/sdk/check-sdk-adoption.py artifacts/adoption
python examples/sdk/check-sdk-adoption.py artifacts/adoption-installed --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py artifacts/adoption-native --native DSP_LIBRARY --sidechain --clap CLAP_HOST POLYPHONIC_MODULE --clap-notes NATIVE_NOTE_MODULE
python examples/sdk/check-sdk-adoption.py artifacts/adoption-native --verify
python examples/sdk/check-sdk-adoption.py artifacts/adoption-installed --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

Each new output directory contains the matrix, transcripts and retained artifacts. The matrix records pass, failure and skipped checks, along with the environment, SDK version, observed native ABI and artifact digests. Verification rehashes the files and replays passing OSTFP handoff checks from the saved archives, presets and WAVs. When the retained-render cases are present, it also re-renders the graphs and checks the bound audio, delay, tempo, media offsets and one-tick refusal. Use the JavaScript SDK version recorded in the report. The matrix records third-party DAWs, device I/O and callback deadlines as separate evidence.

Passing OSTF Tools checks are also revalidated from the saved proposals, projects, Undo outputs and discovery traces. Replay compares the verified case summaries to the captured summaries. It uses the recorded source identity where available and checks the SDK package fingerprints for discovery. The replay commands read the capture without starting a DAW, Tool or reference host.

[Reference acceptance runner](../../../../examples/sdk/check-sdk-adoption.py)

### Render saved gain steps before a filter and delay

The reference OSTFP binds a normalized step lane in Production Session to a gain parameter. The device chain runs gain, a two-tap averaging biquad, and a three-frame delay. Each step takes effect on the first audio frame at or after its Source Tick. When steps land on the same audio frame, the later Tick supplies the value for that frame. The point at the exclusive end of the render is omitted.

The reference checks 48 and 96 kHz using a tempo change at Tick 8. At 48 kHz, Ticks 1 and 2 both map to frame 1, and Ticks 9 and 12 both map to frame 5. At 96 kHz, those steps occupy distinct frames. Continuous C ABI processing matches an independently computed stereo Float32 signal for each of four block sizes, including the four-frame tail. Moving gain after the filter changes the output at frame 4 and the receiver refuses that saved device order.

At 44.1 kHz, Ticks 8 and 9 both map to frame 4. The point at Tick 9 supplies that frame's gain. The exact exclusive end is frame 25.725, so the input has 26 frames followed by four filter and delay tail frames. The C ABI replay compares all 30 frames against the rational reference. Earlier evidence with only 48 and 96 kHz still replays.

```sh
python examples/sdk/check-saved-gain-series.py DSP_LIBRARY --export EVIDENCE
python examples/sdk/check-saved-gain-series.py --verify EVIDENCE
```

The native acceptance matrix records this test when given the C ABI library. The evidence includes the OSTFP, input, expected and captured Float32 data. Verification recompiles the saved lane and compares the retained outputs without loading the native library. The measurement covers offline processing of a synthetic stereo input before the channel fader.

### Replay the saved gain steps in a CLAP callback

Build the Basic Graph CLAP example with `PORTABLE_DSP_CLAP_NOTE_TRACE=ON`. Import `dry.wav` at project frame zero on a stereo track and insert Portable DSP Basic Graph Preview. Launch the host with `OSTF_CLAP_PREPARED_GAIN_STEPS` pointing to `gain-steps.txt`, `OSTF_CLAP_NOTE_TRACE_DIR` pointing to an existing capture folder, and `OSTF_CLAP_CALLBACK_TIMING=1` and `OSTF_CLAP_CALLBACK_PCM=1`. Play continuously from frame zero at 48 kHz for at least two seconds. The example loads the bounded step list at activation. The callback uses the host's CLAP seconds position and submits block-relative gain events before filtering and delaying the audio.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --prepare INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --capture TRACE_JSON CALLBACK_PCM
```

Windows x64 captures in two DAWs matched all 96,000 stereo Float32 frames, including the filter and delay tail. The observed block sizes were 144 and 1,024 in one host and 480 in the other. The 144-frame run applied a step at the first frame of the second block. The verifier checks audio bytes and reports callback timing independently. The opt-in fixture covers continuous playback and block-start transport positions.

For the seek test, prepare the alternate input and play from frame zero. While playing and before project frame 64,797, seek forward to frame 64,800 at 48 kHz (1.35 seconds). The expected output starts the filter and delay with empty history and applies the last saved gain before the destination, even when the host does not call CLAP reset. Windows x64 captures matched in both hosts, with an explicit reset in one and a play-position jump alone in the other.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --seek --prepare SEEK_INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --seek --capture TRACE_JSON CALLBACK_PCM
```

With the trace-enabled CLAP example built using the shared Windows Debug CRT, run the calibrated reference host checks. At each rate, the test checks exact audio across forward and backward jumps, an explicit reset, and 512 consecutive blocks. A control allocation and free exercise the shared CRT hook, and a synchronous read exercises the process I/O counters. An observed callback fails the test if either counter set increases. These measurements cover the reference host on Windows. Real DAW allocation and I/O instrumentation and loop behavior remain to be tested with the prepared schedule.

```sh
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_basic_graph_saved_gain -V
```

For a 96 kHz offline DAW check, prepare the continuous input at that rate. Import the WAV at frame zero, insert the same CLAP example, and render the first two seconds as stereo PCM24 with dithering, normalization, and extra render tail disabled. Pass the exported WAV along with the callback evidence to compare both outputs independently against the saved OSTFP reference. The WAV comparison applies to this fixture whose exact sample values fit in PCM24.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 96000 --prepare INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 96000 --capture TRACE_JSON CALLBACK_PCM --rendered-wave EXPORT.wav
```

At 96 kHz, a Windows x64 DAW exported and captured the expected 192,000 stereo frames using 144- and 1,024-frame processing blocks. The offline timing report counted five callbacks above the nominal audio period in the 144-frame run. Offline timing and PCM agreement are separate observations. The local WASAPI shared device ran at 48 kHz, so 96 kHz hardware playback remains unverified.

Use the same prepare and capture commands with `--rate 44100` for the 44.1 kHz fixture. On Windows x64, REAPER 7.86 and Transit 0.7.6 each matched all 88,200 stereo frames in the Float32 callback and the decoded PCM24 export. Both hosts used the same CLAP binary. REAPER used blocks of 144 and 1,024 frames, and Transit used blocks of 1,024 frames with shorter boundary blocks. In the 144-frame run, frame 144 carried a gain change at the start of the next block. A one-frame shift in the export was detected at project frame 143. The Windows Debug reference host separately observed no shared-CRT allocation, free or process I/O across 520 callbacks. These measurements cover offline DAW exports and reference-host resources. Audio-device playback at 44.1 kHz remains unverified for this saved schedule.

In a separate live Transit run at 44.1 kHz, the CLAP insertion point matched the same 88,200 Float32 frames. The full capture had 253 callbacks of 441 frames, all within their 10 ms periods. The track output was disconnected during this run. The observation covers the plug-in callback with an active device, and a device-output capture remains a separate test.

For a routed playback check, prepare the continuous fixture with `--origin 22050` at 44.1 kHz. This allows a half-second of silence before the test input. Capture the CLAP callback and the paired WASAPI process and isolated endpoint streams. Use the active endpoint mix rate for both WASAPI streams. Their receipts must identify the same process and capture-ready clock. The device checker aligns the two output streams by packet timestamps, and the callback still uses the project-rate reference.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 44100 --origin 22050 --prepare INPUT
python examples/sdk/check-saved-gain-device.py EVIDENCE CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050
```

In this Windows run, a separate reference stream reported a 48 kHz shared endpoint and conversion from its 44.1 kHz client. The routed Transit callback matched all 88,200 project-rate frames. The 48 kHz process capture contained a 95-frame signal window. The timestamp-aligned isolated endpoint covered that window with silent PCM. The checker reported all 95 differences with no missing frames in the comparison window. This run supplies a device-output refusal, and the cause of the silent endpoint capture remains open.

To check whether the endpoint can capture a known signal, play a stereo PCM16 WAV at the endpoint mix rate and record both WASAPI streams together. The control verifier compares each signal's onset-aligned PCM to the source WAV and checks the paired packet clock independently. In the 48 kHz Windows control, both loopbacks contained signal. Neither reproduced the full source PCM, and the process packet clock had a gap within the signal despite reporting zero discontinuity flags. This control establishes signal presence at the endpoint. Exact device-output playback remains unverified.

```sh
python examples/sdk/check-saved-gain-device.py --control CAPTURE CONTROL.wav
```

Use `--control-stream process` or `--control-stream endpoint` to check a capture collected on its own. Here the same 48 kHz control WAV was played in nine fresh processes, each after the observer signalled readiness and settled for one second. All three process-only captures matched the source PCM and packet clock. All three endpoint-only captures differed from the source. In the three paired runs, even the process PCM differed and its packet clock had gaps while its discontinuity flag count was zero. Keep these acquisition modes separate when qualifying the capture path.

```sh
python examples/sdk/check-saved-gain-device.py --control PROCESS_ONLY CONTROL.wav --control-stream process
python examples/sdk/check-saved-gain-device.py --control ENDPOINT_ONLY CONTROL.wav --control-stream endpoint
```

Use `--process-only` with the saved-gain device checker when the CLAP callback and only the process loopback were captured. Provide the project rate, the prepared origin and the separate endpoint control. When the capture and project rates differ, the checker reports the rate difference and verifies packet continuity without making a sample-by-sample comparison. Use `--callback-index 1` if the host wrote the active trace as basic-graph-1.json after a separate activation.

In Windows x64 Transit 0.7.6, two 44.1 kHz runs with 44.1 kHz process capture matched the CLAP reference but produced different process PCM after aligning signal onsets. Two more runs captured at 48 kHz and had a continuous packet clock over the signal. With the project and capture both at 48 kHz on the 48 kHz shared endpoint, two runs matched the CLAP reference and every frame in the 29-frame active process window. This verifies the standalone process path for the 48 kHz configuration. The device endpoint remains a separate test.

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --process-only --callback-index 1
```

Add `--peer` to verify two standalone captures against the same reference and compare their active PCM. Choose a separate callback index for the peer if needed. On Windows x64, REAPER 7.86 matched Transit 0.7.6 using the same CLAP binary and 48 kHz schedule. At REAPER's observed block sizes of 144 and 1,024, all 29 active frames in each process capture matched Transit byte for byte. Each host's callback matched the full project reference and the process packet clock was continuous over the active window. This comparison covers process loopback. The device endpoint is measured separately.

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE REAPER_CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --process-only --peer TRANSIT_CAPTURE --peer-callback-index 1
```

Use `--endpoint-only` with an independently captured 48 kHz shared endpoint and the corresponding callback trace. The report keeps the capture receipt and returns `no-signal` when there is no onset for waveform or packet alignment. In two REAPER runs the full callback PCM matched, and both endpoint captures contained only zeros. A separate 250 ms tone played in the same DAW without the effect was partially captured, with missing packet time at 144 frames per block and overlapping packet time at 1,024. Device waveform equivalence remains unverified.

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE REAPER_CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --endpoint-only
```

The native capture receipt reports the longest audio-session check as `longestSessionCheckQpcTicks`. Divide it by `packetClock.qpcFrequencyHz` to obtain seconds. In three standalone control runs without a DAW, those checks took up to 46–141 ms across runs and every capture failed waveform or clock verification.

With session checks moved to a separate thread, the endpoint captured the full control tone in all three runs. The device frame positions were continuous while the QPC mapping still overlapped. Two REAPER runs captured the same 29 active frames with continuous packet coverage. Both the control tone and the REAPER waveform were approximately 7.15% of the reference amplitude. The verifier reports the fitted scale and residual separately and still requires exact PCM for equivalence. A competing playback session detected before or during capture prevented the probe from saving PCM. Session checks sample activity periodically.

The playback level comparison uses unchanged samples taken before and after the active window. It converts the recorded endpoint dB value to a linear scale, applies the session volume and compares each sample with the captured PCM. In three WAV controls and in REAPER and Transit, the endpoint was at −22.918 dB, the session volume was 1.0 and neither was muted. The maximum absolute error of the prediction was below 4 × 10⁻¹⁰ in all observations. The two DAWs also produced byte-identical endpoint PCM over the 29 active frames at 48 kHz. The comparison preserves the original PCM and clock verdicts.

For cross-rate playback, prepare a Float32 WAV from the project-rate DSP reference. In a fresh DAW process, play this WAV at the project rate through the same output route with the effect removed. Capture each run at the endpoint mix rate. The native probe can finish after a fixed interval while the host stays open. The verifier checks that the control WAV contains the full project-rate reference and compares the two measured endpoint waveforms at their common rate.

```sh
python examples/sdk/check-saved-gain-rate-control.py prepare EVIDENCE CONTROL.wav --rate 44100 --origin 22050
portable_dsp_c_wasapi --capture-isolated-endpoint PID endpoint.f32le 48000 --duration-ms 4200 > endpoint.json
python examples/sdk/check-saved-gain-rate-control.py verify EVIDENCE CONTROL.wav ACTIVE_CAPTURE CONTROL_CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050
```

In Windows x64 Transit 0.7.6 the 44.1 kHz callback matched all 88,200 project frames. Both 48 kHz endpoint captures covered 95 active frames with continuous packet coverage. Their maximum absolute difference was 4.66 × 10⁻¹⁰. Direct sample comparison between the 44.1 kHz reference and the 48 kHz endpoint was refused.

The independent WASAPI reference host can run the same CLAP fixture at 44.1 kHz and submit the checked output to a 48 kHz shared endpoint. Prepare the native inputs, set the prepared gain-step and callback trace environment variables used above, and give each run a fresh start file. Start endpoint capture against the process ID before creating that file. In the control run, play the prepared reference PCM directly. Verify the two captures with the same rate-control command, passing the prepared raw control instead of a WAV and selecting raw input.

```sh
python examples/sdk/check-saved-gain-rate-control.py prepare-native EVIDENCE PREPARED --rate 44100 --origin 22050
portable_dsp_c_wasapi --clap-graph MODULE --sample-rate 44100 --saved-graph-pcm PREPARED/input.f32le PREPARED/expected.f32le ACTIVE_START_FILE --blocks 480
portable_dsp_c_wasapi --sample-rate 44100 --play-reference-pcm PREPARED/control.f32le CONTROL_START_FILE --blocks 480
python examples/sdk/check-saved-gain-rate-control.py verify EVIDENCE PREPARED/control.f32le ACTIVE_CAPTURE CONTROL_CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050 --control-raw
```

The reference-host callback matched the same 88,200 frames. Its 48 kHz output and its direct control each contained 40 active frames, with a maximum absolute difference of 9.32 × 10⁻¹⁰. The comparison against the Transit control reported different output coverage, so equivalence is reported per playback route.

#### Retain rate-conversion routes in the adoption matrix

Keep the endpoint probe and a version 1 routes manifest at the bundle root. Record the project rate and origin once for the bundle. For each route, record the host kind, version, platform, architecture, binary and CLAP module identities, callback index and control format. Store the active and control endpoint receipts and PCM under separate directories for that route. Retain the callback trace and PCM with the active capture, the control source at the route root, and both native receipts for a reference host.

```text
ROUTE_BUNDLE/
  endpoint-probe.json
  routes.json                         # version, projectRateHz, origin, routes
  ROUTE_ID/                           # id, host, hostVersion, hostKind,
                                      # os, architecture, hostBinary, moduleBinary,
                                      # callbackIndex, controlFormat
    control.wav                       # use control.f32le for raw
    active/
      basic-graph-0.json
      basic-graph-0.f32
      endpoint.json
      endpoint.f32le
    control/
      endpoint.json
      endpoint.f32le
```

Use host kind `daw` or `reference-host`, control format `wave` or `raw`, and a SHA-256 and byte length for each binary identity. Add `native.json` to the active and control directories for a reference host. Matrix verification binds the route observations to the recorded SDK, native ABI and gain oracle. It replays the captured waveform and packet checks for each route without opening the hosts.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --saved-gain-rate-control-evidence ROUTE_BUNDLE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The operating-system comparison also replays any retained rate controls. Its report places each route under the capture that retained it, with the recorded host platform and the verification result. The list of matching portable checks still requires the same result across operating systems.

For the loop fixture, enable `OSTF_CLAP_LOOP_TRACE=1` and play from project frame zero over the range `[0, 46080)` at 48 kHz for at least two wraps. The verifier checks the project clock for every callback, requires each wrap at a block start and compares output with the gain restored and filter and delay history cleared at each wrap. Two Windows x64 DAWs matched the expected audio at block sizes of 144, 480 and 1,024 frames. Neither DAW issued CLAP reset at those wraps. Wraps inside a callback remain outside this fixture.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --prepare LOOP_INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --capture TRACE_JSON CALLBACK_PCM
```

For a loop length that differs from the regular callback size, use `--loop-end` to set the exclusive end frame and `--clock-only` to inspect how each wrap was signalled. The trace records CLAP block-start flags and seconds bounds as well as within-block transport events. The clock report distinguishes each source of timing evidence. Omit `--clock-only` to verify PCM when all wraps were delivered at a block start.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --loop-end 24144 --clock-only --capture TRACE_JSON CALLBACK_PCM
```

At 48 kHz, both Windows x64 DAWs split their callbacks for the 24,144-frame loop and the resulting PCM matched. One DAW also provided the loop bounds in seconds. The other supplied the wrapped position at the start of the next callback. Neither capture required a within-block transport event.

The prepared gain example also accepts an explicit CLAP transport event inside the block. It checks the complete event list before writing audio, then splits the graph at each event offset. A discontinuous project position restores the saved gain and clears filter and delay history. Continuous updates retain history. A transport event outside the block is rejected without changing samples or advancing DSP state.

The Windows reference host delivered forward and backward jumps inside an eight-frame callback at 48 and 96 kHz and checked exact PCM and calibrated allocation and I/O counters. The two independent DAWs still matched expected PCM with host-split callbacks. PCM verification of a wrap inside a callback requires an explicit transport event. The clock report can separately identify seconds loop bounds.

### Retain independent DAW captures in the adoption matrix

In the capture directory, use the file layout below. List two to eight capture entries in the manifest, one per capture ID. Keep the original PCM basename reported by the trace. Store a PCM24 export under export.wav for an offline export capture.

```text
CAPTURES/
  captures.json
  CAPTURE_ID/
    dry.wav
    trace.json
    basic-graph-0.f32
    export.wav
```

Use the following shape for each entry and replace the example labels, digests and lengths with the observed values. The source package digest comes from the fixture preparation command. Live callback modes are continuous, seek and loop. Offline export uses continuous. The loop end is exclusive and is null in the other modes.

```json
{
  "version": 1,
  "captures": [
    {
      "id": "example-host-loop",
      "host": "Example host",
      "hostVersion": "1.0",
      "os": "Windows",
      "architecture": "AMD64",
      "hostBinary": {"sha256": "HOST_SHA256", "byteLength": 1},
      "moduleBinary": {"sha256": "CLAP_SHA256", "byteLength": 1},
      "project": {"sha256": "PROJECT_SHA256", "byteLength": 1},
      "sourceOstfpSha256": "OSTFP_SHA256",
      "execution": "live-callback",
      "mode": "loop",
      "sampleRateHz": 48000,
      "loopEnd": 24144
    }
  ]
}
```

At least two distinct recorded host binaries must have matching mode, rate, loop settings and CLAP binary identity. Replay rechecks the input WAV, callback clock and PCM against the retained OSTFP series. The matrix binds that series to the SDK version, C ABI version and native oracle library digest. Host, module and project digests identify the sources as recorded at capture. Timing remains a separate observation from PCM agreement.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --saved-gain-callback-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

### Check the published SDK 1.0 OSTFP reader

Point to the published 1.0.0 Python and npm packages and select the released reader contract. This check covers 5.4 migration, exact archive retention, the checked retained audio, optional preset digest validation and refusal when a required external preset is missing. The matrix records the reader contract and rechecks the refusal with the published JavaScript reader. The development matrix separately exercises structured preflight, authorized reopening and external audio placement.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --released-handoff-contract --omit-tools
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

### Replay from an edition source ZIP

Extract the edition source ZIP, verify its checksums and run the baseline bootstrap from the extracted root. The archive index links to these instructions. The distribution job uses `--require-adoption` when verifying the archive so it also checks for the replay scripts, reference hosts, fixtures and expected PCM and diagnostic. Run the installed-package command above with the Python and npm distributions from the same SDK build, then verify the resulting matrix. The Ubuntu distribution job runs this replay from the extracted archive, including both reference hosts' Save, Undo and reopen cases. Native and device checks remain in their own jobs or recordings.

Pass `--edition-source ZIP RECEIPT` together with `--distribution` for both capture and replay. The runner checks the extracted bytes against the ZIP before testing, then records the ZIP and receipt hashes in the acceptance matrix. The aggregate job verifies the source ZIP and matches those hashes, the npm archive, the Python wheel and the recorded trial results.

### Replay the retained-audio opening bundle

Use the OSTFP acceptance ZIP from SDK 1.1.26 or later if it contains `expected-retained-render-opening.json`. Read the ZIP hash from the release's `SHA256SUMS.txt`. Run the replay script from this source tree with the installed Python SDK and pass the installed JavaScript SDK entry point. Add `--native-consumer` with the Package C reference executable to compare all three readers.

```sh
python examples/sdk/replay-retained-opening-acceptance.py OSTFP-ACCEPTANCE.zip --sha256 ZIP_SHA256 --javascript-sdk NPM_PACKAGE/dist/index.js
```

The report checks the original ZIP, the diagnostic fields and the verified Score overview. It also checks a missing preset, incorrect preset bytes and successful recovery in a temporary playback checkpoint and verifies the same WAV after reopening and after Undo. The acceptance ZIP and its input projects are read-only.

For an installed development build that exposes the native restore preflight, add `--check-native-restore`. The receiving host compares an unavailable renderer, a matching renderer and a stale archive. Supplying the correct preset then reproduces the same retained WAV at reopen and after Undo. An occupied export path returns `HANDOFF_OUTPUT_EXISTS` and keeps its previous bytes.

### Compare portable captures across operating systems

The distribution workflow uses installed SDK packages and a locally built C ABI library on Linux, macOS and Windows. It retains each capture and compares six portable groups covering capability findings, exact PCM, MIDI, OSTFP handoff and transport. Each capture keeps its own OS, architecture and library identity. The workflow also requires the independent JavaScript and Python Tools hosts to pass discovery, preview, Apply, save, Undo and reopen with those installed packages. The native CLAP, VST3 and AU checks retain separate evidence.

Pass the committed source identity and one capture directory per operating system. The comparator verifies saved file hashes, requires the same SDK and ABI versions and checks the recorded outcomes. It refuses a missing result, a differing outcome or a native report that refers to a different library.

For a CI distribution, pass `--distribution` with the directory containing the distribution report, npm archive and Python wheel. Supply both installation paths and the source commit. Capture and replay compare installed SDK files against the archives. The distribution matrix then matches each capture to the package hashes and report from its own runner.

```sh
python examples/sdk/check-sdk-adoption.py comparison.json --source-commit COMMIT \
  --capture Linux LINUX_CAPTURE --capture Darwin MACOS_CAPTURE --capture Windows WINDOWS_CAPTURE
```

The acceptance replay's `handoffOpening` records missing, mismatched and verified presets against one archive identity. `operations` retains each Script SDK status and reason, `packageCRead` retains the narrower C read decision, and the findings preserve the diagnostic code, target ID and location. When Package C returns `edition-companion-validation-required`, validate the same bytes, limits and verified assets with the Script SDK before promoting the read decision.

The replay's `stateRestore` separates verification of saved bytes, receiver matching, host application and verification after application. Applying native state requires a host adapter. After applying it, the host verifies state readback or measures the relevant signal. A verified retained WAV establishes the reviewed audition route. Editing and real-time processing retain their own requirements.

### Check native restore before loading a plug-in

Use the Plugin API `assessOstfpNativeRestore` or `assess_ostfp_native_restore` with an inspected OSTFP, its reviewed archive hash, a channel ID, a device ID and the renderer observed by the receiving host. Use `renderer: null` for a completed scan with no match. The result ties the saved state hash and byte length to that device and reports a stable code and request pointer for a refusal.

A matching renderer gives `requires-check` with `apply-and-verify-native-state`. An absent or different version, when a version was saved, gives `renderer-version-review-required`. The host uses that result to choose whether to attempt restoration and then checks state readback or an audition. Retained audio uses its separate review of the render and input subjects.

```sh
python examples/sdk/check-native-restore-preflight.py
```

## Capability and diagnostic contract

Read the document family and revision, Implementation Profile revision, operation contract revision and loaded native ABI independently. For example, Core 6.0.0, OSTFP Manifest 2.0.0, Portable DSP 1.0.0 or 1.1.0, Tools proposal revision 1 and Portable DSP C ABI 1 are distinct coordinates. [Versioning and profiles](../spec/6.0/CONFORMANCE_AND_VERSIONING.md) · [C ABI declarations](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Query the installed SDK with `describeCapabilities` or `describe_capabilities` to obtain the installed SDK's Implementation Profile. Call `selectOffer` or `select_offer` with separate requirements for read, preserve, edit and render as applicable. Require an exact family and version for each action. A bounded offer may return `unknown` and requires the operation-specific checks. Inspect the loaded C ABI and its capability IDs independently before preparing a native processor. Real-time acceptance requires evidence for the particular processor and callback path.

Dependency findings include targetId for the dependency identifier and profilePointer for its availability field in the original profile JSON. The existing path remains stable if the dependency array is reordered. For example, a dependency at array index 1 is reported at /dependencies/1/availability.

The shared offer workflow fixture exercises the same request in Python and JavaScript. The viewer satisfies a read-only request, while a request to read, preserve and edit selects the preserving editor. Adding a bounded offline render leaves selection unresolved at 48 kHz stereo. Asking that offer for 44.1 kHz mono adds separate `limit-not-met` findings for sample rate and channel count. The replay checks the offer ID, diagnostic code, location and exact profile bytes. [Workflow fixture](../../../../examples/sdk/adoption-offer-workflows.json)

Keep the reported status, code and JSON Pointer for each offer finding. For an SDK exception, keep its diagnostic code and message and the pointer when the binding supplies one. Add the target identity and input location from the host request when they are known. A serial numerical failure identifies its frame, channel and node when available. Avoid replacing a missing location or identity with a guessed value. [Diagnostics and conversion outcomes](../sdk/API_REFERENCE.md)

The graph renderer reports request-relative pointers for an unknown graph, rate or channel mismatches, and an absent or incorrectly named detector input. In the acceptance report the host supplies the graph ID, and the paths and causes come from the SDK diagnostics. Earlier SDK builds can leave the path empty.

The prepared native preflight reports the graph document version and native ABI separately. A verified endpoint receipt also identifies the client rate, endpoint mix rate, shared-mode conversion and observed block size range. When the host requires a rate-preserving endpoint, the reference preflight can reject a measured conversion before execution. Missing or older evidence leaves the rate requirement pending. A rate-preserving observation still requires callback verification in the requested host. The requirement applies to the requested real-time path and does not change the offline rendering assessment.

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay --library DSP_DLL --processor gain-filter-delay --client-rate 44100 --endpoint-probe WASAPI_EXE --endpoint-report OBSERVATION.json --require-rate-preserving-endpoint
```

Keep a refused or cancelled operation separate from a successful candidate. Preserve original bytes and existing outputs. Before saving a conversion, present the supported loss or substitution report and let the host decide whether to adopt the candidate.

## OSTFP opening preflight

Use `preflightEditionOstfp` or `preflight_edition_ostfp` to get the version 1 opening report. It separates bounded reading, exact source retention, editing, saved audio preview, offline rendering and real-time execution. Package, score and companion versions are reported independently of the runtime ABI.

Read declaredVersions to see the Manifest’s package and Score version pair even when a required asset is missing or the declared edition is unsupported. This field is null if the pair cannot be read from an OSTFP Manifest. The script APIs report verified document versions separately in documentVersions after bounded edition reading succeeds.

For a captured source, the report returns the exact byte identity even when reading is blocked. The caller retains those bytes. A ready read covers the bounded validator. Editing, preview and rendering require their own checks. Preview refers to existing retained audio and requires a matching subject and a decoder. Real-time execution still needs evidence from the exact ABI and host path.

Findings carry a code and cause, with a member path, JSON Pointer or affected ID when available. Treat the code, position and ID as structured data. The cause is display text. An unresolved optional preset remains visible without preventing a bounded read.

For missing declared external assets, the report identifies the asset and its zero-based entry in the OSTFP Manifest. A missing required asset blocks reading but still returns the captured archive identity. The host controls access to external assets.

A host can pass the SHA-256 recorded when it reviewed the OSTFP as expectedArchiveSha256 in JavaScript or expected_archive_sha256 in Python. The SDK hashes its captured archive before parsing the ZIP or consulting supplied assets. If the archive differs, the report preserves the observed identity and returns SDK.STALE_ARTIFACT at /originalIdentity/sha256. Opening stays blocked until the host reviews the new archive.

```javascript
const opening = await preflightEditionOstfp(source, limits, suppliedAssets, {
  expectedArchiveSha256: reviewed.sha256,
});
```

```python
opening = preflight_edition_ostfp(
    source, limits, external_assets=supplied_assets, expected_archive_sha256=reviewed["sha256"]
)
```

Ask for a separate Score overview with includeScoreOverview in JavaScript, include_score_overview in Python, or --score-overview in the reference host. Once the Score member passes its digest and bounded Core checks, the report returns its path, version, title, PPQ and byte identity under scoreOverview. The readScore operation can be ready while a missing asset blocks full project reading. A damaged Score yields no overview, and callers that omit the option receive the previous report shape.

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --score-overview
node examples/sdk/read-ostfp-preflight.mjs PROJECT.ostfp --score-overview
```

```json
{
  "code": "SDK.UNRESOLVED_RESOURCE",
  "targetId": "required-audio",
  "memberPath": "manifest.json",
  "pointer": "/externalAssets/1",
  "cause": "Required external asset was not supplied."
}
```

```sh
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/handoff.ostfp
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/handoff.ostfp
```

[TypeScript declaration](../sdk/reference/typescript/archive.md#preflighteditionostfp) · [Python declaration](../sdk/reference/python/archive.md#preflight_edition_ostfp)

### Locate incompatible format and version fields

When an edition reader refuses an older Manifest, the finding identifies `manifest.json` and `/packageVersion`. If the Manifest's Score descriptor disagrees with the required Core version, the pointer is `/score/version` in the Manifest. If the descriptor matches but the bound Score's own version disagrees, the pointer is `/version` in that Score member. Format mismatches use their corresponding format fields. Earlier SDK builds may omit these locations. The captured archive remains available for preservation or an explicitly selected migration.

```sh
python examples/sdk/read-ostfp-preflight.py examples/sdk/serial-delay.ostfp
node examples/sdk/read-ostfp-preflight.mjs examples/sdk/serial-delay.ostfp
```

For a companion with an unsupported declared profile, the finding identifies the Manifest field by document index and returns its document ID as the target. A mismatch inside the bound companion identifies that member and its field, such as the profile version or the pinned Score version. These findings use the existing invalid-manifest code. Unrecognized optional supplements that the reader can preserve remain available as exact bytes.

### Open a project with authorized external bytes

In the development SDK, supply a map from manifest asset ID to bytes after the host authorizes access. The host owns the source of those bytes and the SDK checks them against the manifest SHA-256. The external map has its own count and total byte budgets, using the same limits as archive member count and expanded size. Both bindings snapshot the supplied bytes before validating the archive.

```ts
const assets = new Map([["required-audio", authorizedBytes]]);
const report = await preflightEditionOstfp(archive, limits, assets);
```

```python
assets = {"required-audio": authorized_bytes}
report = preflight_edition_ostfp(archive, limits, external_assets=assets)
```

The edition inspection and validation APIs accept the same input. A matching digest resolves the asset and allows bounded reading. The SDK 1.0 calling convention omits the map. The source archive and its internal bindings stay byte-identical, and the SDK performs no network access. Keep the authorized bytes under host control and check render capability separately.

When the opening report includes verifiedExternalAssets, each entry identifies a supplied asset that matched its Manifest digest. Entries follow Manifest order and include id, pointer, and the identity of the checked bytes (sha256 and byteLength). Compare these entries after supplying authorized bytes and check the relevant operation again. Missing or mismatched assets do not become verified entries. The report omits the field when no verified entries are available.

For an edition package, pass the verified asset snapshots into the Tools edit-scope check. It reports the original archive identity and the package and companion review requirements. Resolving required bytes allows this inspection to proceed. The reported review still applies before requesting or committing an edit.

```ts
const scope = await inspectOstfpToolsEditScope(archive, limits, { candidate: true, externalAssets: assets });
```

```python
scope = inspect_ostfp_tools_edit_scope(archive, limits, candidate=True, external_assets=assets)
```

The independent Tools host examples accept the archive hash from the opening assessment and explicit local asset selections. Run either command with a captured selection and an existing output directory.

```sh
node examples/sdk/tools-editing/host.mjs SONG.ostfp SELECTION.json OUTPUT --project-sha256 HASH --external-asset required-preset=FILE
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp SELECTION.json OUTPUT --project-sha256 HASH --external-asset required-preset=FILE
```

Omit the asset option to reproduce a missing required asset. Both hosts report `asset-recovery-required` for missing or mismatched bytes. Once the asset verifies, `opening.operations.read.status` becomes `ready` and `dependency-review-required` still applies before an edit proposal. The hosts preserve the archive bytes and keep the Undo history and output directory empty in these cases.

Both reference hosts read at most 1,000,001 bytes from the selected project before contacting the Tool. A project that exceeds the 1,000,000-byte limit or cannot be read returns a finding at /project. The working file, prior SQLite checkpoint and Undo state are preserved.

If the selected project is removed or changes while a Tool prepares its proposal, both reference hosts return SDK.STALE_ARTIFACT at /project/sha256 before writing the preview. They preserve the competing project state.

After a reviewed recovery edit, open the saved OSTFP in a fresh process of the other reference host. Use the saved archive's SHA-256, supply the required preset again, and preview a second edit. Both hosts must read the first edit as their starting value, write the same second archive and restore the first saved archive on Undo. The first archive's pre-edit pin is refused.

To verify a saved fixture with another installed npm SDK, set OSTF_TEST_INSTALLED_NPM to its package directory and run the read-only check below. Supply the preset path only for the recovered fixture and a reader that accepts host-supplied assets. Compare SHA-256 values for the archive, Score and attachment.

```sh
node examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs --verify-saved SAVED.ostfp
node examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs --verify-saved RECOVERED.ostfp PRESET.bin
```

To verify the gate in another DAW, create a test MIDI take and one known Undo entry. Call the reference check from the host before applying an edit. Compare the selected take's event bytes, project revision and Undo and Redo labels after each refusal. Exercise the existing Undo and Redo entry, save the native project, and compare its MIDI events again after reopening it in a new process.

In one Windows x64 DAW capture, the test covered a missing preset, mismatched preset, verified preset pending dependency review, stale archive and unreadable file. All five cases preserved the project revision and Undo and Redo labels. Undo and Redo remained usable, and the MIDI event bytes matched after reopening the native project. The check used a bridge to the Python reference host. Applying an accepted Tool proposal after recovery is a separate operation.

| Finding | Condition |
| --- | --- |
| `SDK.STALE_ARTIFACT` | Supplied bytes differ from the manifest hash |
| `SDK.UNRESOLVED_RESOURCE` | Asset ID is undeclared or the manifest hash is absent |
| `SDK.RESOURCE_LIMIT` | Supplied count or total bytes exceed the limit |

The local-file host example checks the archive SHA-256 from the user's selection before opening the authorized file. It reads the authorized file with a byte bound, prints the edition preflight report, and exits with status 1 when bounded reading is blocked. The handoff checks exercise a matching selection and a stale selection, and the cross-OS comparator includes the required-preset preflight reports when captured.

```sh
node examples/sdk/check_host_external_asset.mjs edition SONG.ostfp SELECTED_ARCHIVE_SHA256 required-preset AUTHORIZED_FILE
node examples/sdk/check_host_external_asset.mjs edition SONG.ostfp SELECTED_ARCHIVE_SHA256 required-preset PRESET_FILE --asset required-audio WAV_FILE
```

Use a separate asset ID for each authorized file. In edition mode the reference command accepts several asset IDs and their file paths and applies an 8 MiB combined input limit. Duplicate IDs are rejected before reading, and a local read failure reports the affected ID. The shared handoff fixture checks correct, missing and replaced WAV bytes alongside a required preset. It compares Python and JavaScript findings and confirms that the original package and both supplied files stay intact.

Preflight reports the external asset blockers it can check in one call. If both required files are missing, the report identifies the preset and the audio separately. If the supplied files have incorrect hashes or include an undeclared ID, it returns the affected IDs and Manifest pointers in the same report. Findings for declared assets follow Manifest order. Reading and rendering stay blocked while a required check fails, and exact source preservation remains available. The edition reader and validator still return the first refusal.

In the shared fixture, supplying both correct files reopens the same archive and preserves the retained WAV. The preview still reports the overlapping external region in the saved Production document. A host must check the requested region and the retained render's dependencies before offering playback.

The C++ preview `preflightOstfpExternalAssets` checks external declarations and caller-supplied byte snapshots after verifying the archive's local members. It returns the original archive identity, optional missing IDs and structured findings. Use `--cpp-reader` to compare the five external asset cases with the same report. Further checks determine document bindings and playback readiness.

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER
```

The Rust preview can join the same replay from the stored ZIP fixtures. Build the example and pass its executable with `--rust-reader`. The two native readers can run in the same command.

```sh
cargo build --offline --manifest-path sdk/rust/Cargo.toml --example check_ostfp_external_assets
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER --rust-reader PATH_TO_RUST_READER
```

The C package ABI rejects writable output spans that overlap one another or any input, including the limits, asset descriptors, asset IDs and payloads. No output is written on refusal. Use the C example with the overlap check enabled to verify this behavior with a valid archive and asset bytes.

```sh
check_ostfp_package_c PROJECT.ostfp --check-overlap --external-assets ASSET_ID LOCAL_FILE
```

To inspect the declared versions and operation readiness from C, use the opening preview of the same consumer. Run it before and after supplying the required asset. Compare the archive identity, the diagnostic code, target and JSON Pointer, and the statuses of `preserve` and `readScore`. Full edition reading and later operations remain subject to their own checks. The existing C asset-only command remains available.

Package C reports scoreOverview whenever readScore is ready. This preview field contains the verified Score member path, format version, song title, PPQ and byte identity. The field is absent when the Score fails verification.

```sh
check_ostfp_package_c PROJECT.ostfp --opening --external-assets
check_ostfp_package_c PROJECT.ostfp --check-overlap --opening --external-assets ASSET_ID LOCAL_FILE
```

To replay missing, mismatched and verified optional presets, run the Python comparison with the installed C consumer, then pass its report to the JavaScript replay. The final comparison checks the same archive identity and diagnostic fields in all three SDKs.

The native reader acceptance compares four optional-preset states on one reviewed archive. Leaving the preset out preserves the Score overview and permits edition reading. Supplying a same-size file with a different digest blocks the edition and points to the preset SHA-256. After recovery, withdrawing the preset restores the initial diagnostic and readiness.

An external asset declaration with a malformed SHA-256 produces `SDK.INVALID_MANIFEST` with its asset ID, `manifest.json` and `/externalAssets/<index>/sha256`. The edition remains blocked while the original OSTFP and verified Score overview remain available. A missing digest for supplied bytes produces `SDK.UNRESOLVED_RESOURCE`. Bytes that disagree with a valid digest produce `SDK.STALE_ARTIFACT`. After correcting a declaration, review the new archive identity before supplying the file again.

```sh
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_C_READER --require-opening --retained-handoff artifacts/handoff --handoff-report-sha256 HANDOFF_REPORT_SHA256 > opening.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --opening-report opening.json
```

The native recovery replay also verifies an explicit repair in a separate OSTFP. It checks the Production member hash, updates the DSP reference and its Manifest digest, and reopens the repaired copy with the authorized preset. The refused archive and all unrelated members are checked byte for byte.

Reopening a repaired archive confirms its structure and bindings. The replay also checks review freshness. A receipt for the old DSP bytes refuses playback without creating output. With an explicitly reviewed receipt for the changed DSP bytes, the same saved WAV can be exported.

Changing ZIP timestamps changes the archive identity while preserving the reviewed member bytes. After rechecking those subjects, the same receipt can still authorize exporting the same saved WAV.

The platform matrix requires two Package C overlap controls from every current distribution runner. One uses no supplied asset and the other uses an authorized preset and recording. Archived readers still replay with the ordinary asset controls. A run with require-overlap-controls additionally requires a consumer built with the overlap check.

The C example loads the package inspection library and emits the same asset report. Build with both C++ reader example and C package ABI options enabled, then run the shared handoff replay with `--c-reader`. The three native examples can run together.

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER --rust-reader PATH_TO_RUST_READER --c-reader PATH_TO_C_READER
```

[Local-file host example](../../../../examples/sdk/check_host_external_asset.mjs)

#### Reassess the same OSTFP after locating required files

Run either reference host without asset arguments to get the initial operation report. Copy its `originalIdentity.sha256` into the second command. Supply each authorized local file with its Manifest asset ID. The project hash is checked before opening the local files.

When a supplied local file is unreadable or exceeds the host limit, both reference commands return host-input-refused and identify the supplied file by asset ID and input position. The assessmentWithoutSuppliedAssets field contains the independent archive assessment with no locally supplied files, including original identity, operation decisions and the Score overview when requested. Fix the local file and retry with the original archive hash.

The Package C reference command returns the same host-input refusal and a baseline opening assessment when used with --opening. If the archive hash changed, it refuses before opening the supplied files. The archive must be reviewed again before attempting recovery.

With a current Windows x64 Package C consumer in the adoption bundle, the following command replays missing local audio, rejection of an outdated archive hash, and successful verification of both required assets from a separate folder. It compares the original package and Score identities and reports which operations still need their own checks.

For distribution verification, the native-reader matrix requires all three runners to report the same guarded local recovery. The matrix checks the archive and both asset identities against the recorded fixture inventory and compares the operation decisions before and after recovery.

```sh
python -B examples/sdk/replay-adoption-bundle.py --live-package-c --require-package-c-local-recovery
```

```sh
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/required-assets.ostfp
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/required-assets.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --asset required-preset=artifacts/handoff/external-preset.bin --asset required-audio=artifacts/handoff/external-audio.wav
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/required-assets.ostfp
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/required-assets.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --asset required-preset=artifacts/handoff/external-preset.bin --asset required-audio=artifacts/handoff/external-audio.wav
```

With both files verified, `operations.read` becomes `ready` and the archive identity stays the same. Editing, retained-audio preview, offline render and real-time processing still require their operation-specific checks. Removing a required selection blocks reading again. An outdated archive selection returns `SDK.STALE_ARTIFACT` before the host opens a file. A file that cannot be read reports its supplied ID and position. Both hosts keep the source bytes and issue a fresh report for each call.

When a declared ZIP member is missing, inspect the Manifest location and declaration ID in the opening report. A missing Score points to /score/path. A missing companion or asset points to its path declaration and includes its ID. The C opening preview can still show a verified Score when a companion or asset is missing. Keep the original archive for recovery.

The Package C opening preview can rule out retained-audio playback when the Manifest has no Production asset binding. It reports no-bound-retained-audio-candidate. When a binding exists, the host still needs to check the render subjects and decoder.

When the Manifest JSON or its version declarations are invalid, the Package C opening report preserves the archive identity, sets declaredVersions to null, and blocks project operations. A declaration finding names the affected JSON Pointer. The earlier asset-only C entry point continues to return its status error.

If the ZIP container itself is damaged, the opening report returns SDK.INVALID_PACKAGE_HEADER and the SHA-256 of the bounded input. It blocks reading and all execution paths so the host can keep the exact bytes and request an intact archive.

For a readable version declaration, the Package C opening report distinguishes an unsupported package version from a Score version that does not match a supported package. The finding points to /packageVersion or /score/version respectively, and preserves the declared pair for migration review.

A bound WAV Region can be ordinary Production input. If the Manifest declares no Portable DSP render alternative, Package C reports no retained renderer output to audition.

When a known Portable DSP document declares a retained render without its Production SHA-256, the opening report blocks project reading and audition. Package C points to the DSP document and /productionSha256. The archive identity and the verified Score overview remain available.

The two reference hosts each reopen the first archive written by the other host, reject the earlier archive pin, and apply a second reviewed edit. The distribution workflow retains the source, both saves and the Undo output. Its comparison checks the two editing directions, the preset and attachment, and the exact restored archive.

A retained Portable DSP render can only use a Production Region that refers to its declared audio asset. Package C reports the render alternative ID and the position in regionIds when the Region is missing or uses another asset. Reading the separately verified Score remains possible.

If the render names an audio asset absent from Production, the opening report identifies audioAssetId and the render alternative ID. The verified Score and original archive remain available.

A declared audio asset also needs its own Manifest binding in the Production document. If that binding is absent, opening reports the retained alternative and blocks preview even when other audio assets are bound.

A bound resource must be an audio source. Opening also checks the declared device, Portable DSP graph and Production source channel of the retained alternative. A missing reference identifies the exact field, while the verified Score and original archive remain available.

Each Region ID can occur only once in a retained alternative. Coverage starts at a nonnegative integer Tick, lasts at least one Tick and ends at or before 2^53 − 1. Opening identifies the repeated regionIds element or the out-of-range coverage object.

The opening preview accepts the draft fixture scope with relationship unassessed and basis authored-fixture. An approximation or an author declaration requires separate review. An alternative with an empty Region list stays readable and offers no saved-audio preview.

The Python and JavaScript opening reports return the same finding as Package C for these Region references and a missing Production pin. The finding includes the DSP member path, the JSON Pointer and the target ID. The host can display the specific cause without reopening project assets.

For the Package C reference consumer, pass the reviewed SHA-256 with `--expected-archive-sha256` before the selected local files. The same archive produces the existing opening report. A byte change, including a changed ZIP comment, reports `SDK.STALE_ARTIFACT` at `/originalIdentity/sha256` before opening any selected file.

```sh
check_ostfp_package_c artifacts/handoff/required-assets.ostfp --opening --expected-archive-sha256 ARCHIVE_SHA256 --external-assets required-preset artifacts/handoff/external-preset.bin required-audio artifacts/handoff/external-audio.wav
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PACKAGE_C_CONSUMER --require-opening --require-freshness --reference-node node
```

For an unsupported package edition, all three SDKs locate the error in manifest.json at `/packageVersion`. If the package edition is recognized and its declared Score version is incompatible, they point to `/score/version`. Both cases return `SDK.UNSUPPORTED_FORMAT`, keep the declared versions for diagnosis and allow the host to retain the original archive.

An embedded Score whose hash matches the Manifest can still declare an incompatible version or format. The opening report uses SDK.UNSUPPORTED_FORMAT with the embedded member path and the JSON Pointer /version or /format. The report retains the Manifest versions and archive identity and blocks the Score overview.

The reviewed opening replay compares C, Python and JavaScript on the same OSTFP. It checks the original archive identity, Score overview, operation status, diagnostic code, target ID and location after preset recovery, preset omission, a same-size hash mismatch, a replaced archive and a damaged ZIP. After recovery, Package C requires companion validation for the edition read. Python and JavaScript report that the bounded edition read is ready.

Supplying both required files verifies their declared digests. If the Production document still has an asset without a local Manifest binding, the Package C opening assessment, Python and JavaScript all report `unbound-resource` with the Production member path and asset ID. Keep the verified external asset identities in the report. The host can use the two facts to guide authorization and relinking separately. Package C still calls for companion validation before treating the full edition as readable.

A local binding belongs to a specific document and resource kind. The reviewed Package C opening report also checks declared Core resources and the recognized Portable DSP and Musical Expression companion resources in the current package edition. When the same resource ID appears in all three, a binding to the DSP resource clears only the DSP finding. The report still identifies the outstanding document paths for Core and Musical Expression.

A local binding can exist while the resource declaration and embedded asset disagree. For a checked resource, an inconsistent digest, media type, purpose or byte length produces `SDK.INVALID_MANIFEST` with the binding's `/bindings/{index}` pointer in `manifest.json` and the document resource ID. A separately verified Score overview and the original archive identity remain available. Edition read, edit, preview and rendering stay blocked until the binding can be checked again.

A known document registry also rejects a binding with the wrong resource kind. For example, a DSP document requires a DSP resource binding. The report identifies the Manifest row and the resource ID so the host can distinguish a broken declaration from a resource that has no binding.

A missing asset declaration, a missing document registry and a repeated binding report distinct causes at the affected Manifest row. The report keeps the verified Score overview available. Editing and rendering require a corrected package and a fresh preflight.

Opaque supplement and metadata documents can be carried as package members. Their contents do not provide a standard resource registry for local bindings. Opening reports identify the invalid Manifest binding while preserving the original archive and the independently verified Score overview.

Retained render coverage requires an integer start Tick and a positive integer duration in the supported range. An absent Tick field or a text value blocks preview. The opening report points to the alternative's coverage and preserves the archive and verified Score overview.

When the coverage object itself is missing or has the wrong JSON type, the opening report identifies the same alternative and coverage field with an invalid Manifest diagnostic. Preview stays blocked, and the host can still show the verified Score overview.

A malformed `renderAlternatives` list or entry reports `SDK.INVALID_MANIFEST` with the DSP companion ID. The JSON Pointer identifies the list or the exact entry, including entries after valid alternatives.

[Acceptance replay](../../../../examples/sdk/test_package_c_reviewed_opening.py)

The C, Python and JavaScript reference hosts report the selected asset ID and its zero-based position when a local file cannot be opened or the supplied files exceed the host’s byte limit. The archive identity check precedes file access. A file refusal preserves the archive and returns without an opening assessment.

Generate the required preset and WAV from the pinned baseline example. Pass the trusted Python executable to the JavaScript acceptance runner to compare the two reference programs with the same expected operation reports, including stale selection and missing local file controls.

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --python-reader python
```

In the C opening report, a changed audio asset or companion document can block full reading while the independently verified Score overview remains available. The handoff replay also changes the Score hash and tests a correctly hashed but malformed Score. Both cases block the overview.

An invalid channel entry in a Production document reports SDK.INVALID_MANIFEST at the specific array position, such as production.json and /channels/1. The C, Python and JavaScript reference hosts compare this diagnosis using the same archive. The C host can still read the independently verified Score overview.

```sh
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PACKAGE_C_CONSUMER --require-opening --retained-handoff artifacts/handoff --handoff-report-sha256 REPORT_SHA256
```

With the same fixture, the JavaScript reference host can independently reopen the required-preset OSTFP and export its verified saved WAV. It checks the Score, Production and DSP documents, input audio, settings, preset, retained WAV and covered Tick range against the reviewed receipt. It compares its output with the Python reference and requires a fresh output path. The adoption replay recreates the WAV in a temporary directory and verifies the recorded digest.

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --python-reader python --export-required-preview artifacts/required-preset-peer.wav
```

### Place an authorized external WAV in a receiving host

The reference reads the external declaration and the Production audio resource selected by the region. The URI, purpose and SHA-256 have to agree. It checks the WAV layout and derives the target range from the saved Source Ticks. Use the full authorized WAV, set its source offset, and place the selected clip on a mono unity route. The fixture uses [17, 12017) of the WAV at [12000, 24000) on the 48 kHz timeline. Export mono PCM16 from frame zero with silence beyond the clip. The verifier reports the first differing absolute frame.

```sh
python examples/sdk/place-external-ostfp-audio.py required-assets.ostfp ARCHIVE_SHA256 external-audio.wav external-preset.bin --render RECEIVING_HOST.wav
```

In Windows x64 REAPER 7.86, two fresh opens of the projected native project produced identical decoded PCM. Moving the output by one frame was refused. The OSTFP, WAV and preset inputs are read-only in this example. The preset digest is checked separately from the WAV. Loading the preset in a plug-in requires a separate receiver check.

#### Reopen a native effect with the external WAV

Generate the effect fixtures with the handoff command below. The reference uses one Native CLAP Gain Preview effect on a stereo route with the mono clip centered. The receiver uses the authorized preset only when its identity agrees with the effect state bound in the OSTFP. This is the policy for this particular example. The conflict fixture has an authorized preset whose bytes differ from the saved state and is refused before the receiver opens the effect.

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/effect-handoff --with-preset-playback
python examples/sdk/place-external-ostfp-audio.py effect-half.ostfp ARCHIVE_SHA256 effect-audio.wav effect-half.bin --preset-playback --reopened-state EXPORTED_STATE.bin --render RECEIVING_HOST.wav
```

In the receiving application, set the clip and source frame ranges from the report, restore the verified bytes on the indicated effect, then save and reopen the native project. Supply the state exported by the reopened instance and render from frame zero at 48 kHz as mono PCM16, with silence before and after the region. Compare the half-gain and unity fixtures separately. To verify the host's Undo, bypass the half-gain effect and export, then undo the bypass, save and repeat the half-gain verification.

In the Windows x64 REAPER 7.86 run, each supported gain returned identical state and PCM on reopen. Bypass returned unity PCM and host Undo restored the half-gain PCM. The verifier refused a substituted state export and a unity render submitted for the half-gain fixture. The receiver used a projected native project. Audio plug-in formats and raw state representations remain specific to their receivers.

#### Verify a VST3 preset container and its component state

The VST3 fixture records the external preset container hash and the bound component hash separately. Its preset has a class ID and two fixed chunks. The receiving path checks the class ID and the matching component and controller bytes before applying state. The fixture uses a stereo gain effect with no detector route. For the left-channel exercise, place the mono WAV on the left and keep the right channel silent. Supply the saved component bytes and a stereo PCM16 render.

```sh
python examples/sdk/place-external-ostfp-audio.py effect-vst3-half.ostfp ARCHIVE_SHA256 effect-audio.wav effect-vst3-half.vstpreset --preset-playback --effect-format vst3 --reopened-state COMPONENT.bin --render RECEIVING_HOST.wav --render-stereo-left
```

Transit 0.7.6 on Windows x64 imported a DAWproject with the full WAV and preserved the source offset. The reference adapter used the state returned by the preset reader to open a saved native project. Both gain settings preserved their component bytes and matched 24500 left-channel samples after fresh-process reopen. The right channel was silent. A different preset class, a stale component state and a nonzero right channel were refused. This parser covers the reference fixture's fixed chunk layout.

#### Capture an AUv3 preset with externally placed audio

The macOS reference probe can capture the fixture effect's document state as a binary property list and feed the authorized WAV through that effect. The sender retains the complete WAV and preset. The receiver checks both hashes, restores the preset in a fresh AUv3 process and renders the region at its saved position. The verifier compares the complete property list by value, Gain and Other gain readback, and all 24500 mono Float32 samples, including leading and trailing silence. It also checks the second instance's parameter readback for isolation.

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_external_preset.py EVIDENCE --probe AU_PROBE --baseline reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_external_preset.py EVIDENCE
```

The first command is the native macOS capture. The second checks the retained evidence without executing the probe. Windows tests exercised the checker with a test double and rejected a one-frame shift and a change to the second parameter. Native capture for this new route is pending.

For an audio check, the independent FluidSynth receiver can load the synthetic SoundFont after the reference host verifies its hash as a required OSTFP asset. Use the same isolated MPE plan in both runs. Compare the Float32 PCM hashes, and inspect the missing and mismatched asset findings in the external run. The host chooses how to load the instrument. This example exercises offline playback with a local asset.

```sh
python examples/sdk/check-mpe-fluidsynth.py MPE_PLAN FLUIDSYNTH_LIBRARY OUTPUT_EXTERNAL --require-external-soundfont
python examples/sdk/check-mpe-fluidsynth.py MPE_PLAN FLUIDSYNTH_LIBRARY OUTPUT_CONTROL
```

To check file exchange, pass the same prepared MPE plan to the standalone player example. It gives the player a SoundFont and a Standard MIDI File, saves the stereo WAV, and compares it with a file that omits the pressure event. The fixture writes one MIDI tick per 48 kHz frame and keeps same-frame messages in order. It checks note onset, release, and pressure on the selected channel. The file audio driver can repeat the same test at specified block sizes. The report records the driver mode, the block size and the measured PCM hash. Device deadlines and DAW behavior require separate measurements.

```sh
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FAST
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FILE_128 --file-driver-block 128
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FILE_512 --file-driver-block 512
python examples/sdk/check-sdk-adoption.py OUTPUT_MATRIX --mpe-player FLUIDSYNTH_EXE
```

[Standalone player acceptance example](../../../../examples/sdk/check-mpe-player.py)

On Windows, the process loopback example captures the separate player's WASAPI stream as 48 kHz stereo Float32. It uses the same authorized SoundFont and two MIDI programs with silent preroll. The capture is scoped to the player PID. The checker requires valid timestamps, continuous packets, the expected stagger between note onsets, release of both notes, and pressure attenuation in the addressed channel. It briefly plays the test tones at low gain through the default output. The measured signal is the Windows process mix. Physical output conversion, DAW hosting and callback deadlines need separate evidence.

```sh
python examples/sdk/check-mpe-player-loopback.py MPE_PLAN FLUIDSYNTH_EXE WASAPI_PROBE OUTPUT_LOOPBACK
```

[WASAPI observer source](../../../../sdk/portable-dsp/examples/c-api/wasapi.cpp) · [Process capture example](../../../../examples/sdk/check-mpe-player-loopback.py)

### Combine opening diagnostics with a native runtime inquiry

The Python reference command can inspect a trusted local C ABI library alongside the opening report. It lists the observed ABI, capability IDs and missing required exports for a named prepared processor path. A WASAPI receipt is accepted only when the executable and library bytes, processor, client rate and channel width agree. This inquiry identifies a processor in the installed runtime. Project graph binding and real-time qualification for the receiving host still require their own checks.

```sh
python examples/sdk/read-ostfp-preflight.py SONG.ostfp --library DSP_DLL --processor mono-sidechain-compressor --client-rate 44100 --channels 2 --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json
```

#### Verify runtime refusal with compiled controls

The installed C consumer example can build five loadable control libraries. They exercise older and newer ABI versions, a missing capability declaration, a missing function export, and a duplicate capability ID. The inquiry checks the exact diagnostic code, processor ID and pointer. In the Windows reference run, opening the same OSTFP with each control blocked only the selected native real-time path. Reading still succeeded, offline rendering kept its separate preflight status and the source archive hash stayed the same. A separate historical ABI 1 consumer produced the same output after replacement with the current Windows library.

```sh
cmake -S sdk/portable-dsp/examples/c-api -B inventory-build -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_CHECK_RUNTIME_INVENTORY=ON
cmake --build inventory-build --config Release
ctest --test-dir inventory-build -C Release -R portable_dsp_runtime_inventory_controls -V
```

[C runtime inquiry test](../../../../sdk/portable-dsp/examples/c-api/check_runtime_inventory_controls.py)

#### Match the selected graph to the prepared path

The development preflight can match a selected graph to either prepared reference path. It checks rate, channel widths, nodes, settings, reset, ports and connections, and reports the bound DSP document identity. A mismatched graph blocks the selected path and prevents the receipt from being attached. The match covers configuration. The declared Float64 arithmetic and the native Float32 callback remain distinct, and the receiving host still needs real-time verification.

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/native-preflight --native-preflight-rate 44100
python examples/sdk/read-ostfp-preflight.py artifacts/native-preflight/native-preflight.ostfp --graph-id mono-sidechain-compressor --library DSP_DLL --processor mono-sidechain-compressor --client-rate 44100 --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json
```

#### Require reference callback evidence before selecting a native path

Use the optional reference callback requirement with a selected graph. It checks that one verified observation covers timing, calibrated heap activity and process I/O for the exact native library, reference processor, rate and channel layout. The report distinguishes an observed result, missing evidence and an observed violation. Timing overruns, heap activity and process I/O each have a diagnostic code, target processor, pointer and cause. I/O counters cover the process during the observed windows, so an increase alone cannot identify the responsible call.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_PROBE DSP_DLL OBSERVATION.json \
  --fixture gain-filter-delay --sample-rate 48000 --blocks 150 --observe-heap --observe-io
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json --require-reference-callback
```

The Windows x64 Debug runs collected 150 processing windows per processor for gain, filter and delay and for the mono-sidechain compressor. Both paths had a capture with timing in budget and no heap or process I/O activity observed. A separate gain-path capture showed one process I/O counter increase and blocked the requested reference policy. A missing receipt and one for the wrong processor both left the requirement pending. The selected project stayed byte-identical. A matching observation still leaves the actual host callback to verify. Offline rendering and project reading keep their own assessments.

#### Attach independent playback evidence to the selected graph

For the fixed stereo gain, filter and delay graph, place the dry and processed Float32 WAV exports alongside the export made after reopening. Name them dry.wav, graph.wav and reopened.wav. Add the saved host project as project.bin, the raw interleaved stereo process capture as live.f32le, and its continuous-capture receipt as capture.json. Supply the frame at which the export starts inside the process capture. The report identifies these files and the supplied host executable and processing module by SHA-256.

```sh
python examples/sdk/check-basic-graph-host-playback.py CAPTURE/report.json HOST_EXE GRAPH_MODULE \
  --host-build "Recorded host version and platform" --start-frame CAPTURE_START --rate 48000
python examples/sdk/check-basic-graph-host-playback.py CAPTURE/report.json HOST_EXE GRAPH_MODULE --rate 48000 --verify
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --host-playback-report CAPTURE/report.json --host-executable HOST_EXE --host-module GRAPH_MODULE
```

The replay derives the expected wet signal from the dry export with a four-frame history, verifies the reopened waveform exactly and compares the indicated live window. The preflight attaches the playback observation only to a matching graph configuration and leaves the C ABI inquiry separate. In a Windows x64 independent DAW, the 96000-frame stereo export, reopened waveform and 48 kHz process playback all matched exactly. Substituting another module file refused the same evidence.

The recorder supplies the association between the process capture and the host, project and module. Replay verifies the file identities and signal comparison. The report covers process-output PCM; callback deadlines, allocation, blocking I/O and physical output have separate evidence.

#### Compare live CLAP callbacks in independent hosts

Build the Basic Graph example with `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`. For each host process, set `OSTF_CLAP_NOTE_TRACE_DIR` to a separate empty directory and set `OSTF_CLAP_CALLBACK_TIMING=1` and `OSTF_CLAP_CALLBACK_PCM=1`. Play the fixture and deactivate the plug-in to write the trace and interleaved stereo Float32 PCM. Use the dry WAV at the plug-in insertion point, before downstream pan, gain or routing. Keep the trace option disabled for normal use.

```sh
python examples/sdk/check-basic-graph-callback.py DRY.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --peer PEER_TRACE.json PEER_PCM.f32 PEER_PROJECT --peer-host PEER_EXE --require-within-period
portable_dsp_clap_host_test --basic-graph-process-check GRAPH_MODULE
```

The checker verifies complete processing records, aligns the common input by its first nonzero sample, and compares the output including the graph tail. This alignment checks the signal across block boundaries. Use a separately measured timeline marker to verify absolute placement. A peer comparison requires identical input and module identities, exact aligned PCM, and different callback sizes. With `--peer-host` it also requires distinct host executables. The timing check compares each measured plug-in call with its block period.

Supply the capture frame corresponding to fixture frame zero with `--start-frame` or, for the peer, `--peer-start-frame`. Determine these offsets independently of the processed waveform. The report records whether it used the supplied frame or detected the onset.

For the fixture placed at project frame zero, use `--timeline --peer-timeline` to derive both start frames from the hosts' CLAP transport. The checker rounds the Q31 seconds to the nearest sample frame and requires consecutive playing callbacks covering the whole fixture on one continuous clock. A transport gap, seek or loop refuses the placement comparison. This measures placement at the plug-in insertion point.

The timeline run in REAPER 7.86 and Transit 0.7.6 matched all 96,000 stereo frames at the host-reported position at 48 kHz. It covered 144-, 1,024- and 480-frame callbacks on Windows x64. The captures used uninterrupted playback from project frame zero.

With all trace modes enabled in the Windows Debug reference host, the same callback check also ran 512 consecutive 144-frame calls at each of 44.1 and 48 kHz. The trace recorded all staging and sustained calls. Across 1,038 measured calls the calibrated counters observed zero shared-CRT heap operations and zero process I/O increments.

#### Verify a forward seek with and without a host reset

Place the generated WAV at project frame zero. Start playback at zero, seek forward to frame 64,800 while the first tone is playing, and continue past the start of the second tone. Capture the plug-in output and transport with the same trace options. If the host uses a mono source with duplicate input channels, generate the mono copy with `--channels 1` for the project and use the stereo fixture for comparison.

```sh
python examples/sdk/prepare-basic-graph-seek-fixture.py SEEK.wav
python examples/sdk/check-basic-graph-callback.py SEEK.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --seek --require-within-period
```

The checker follows the host's clock on both sides of one forward seek and compares the measured waveform with two references. One preserves the four frames of DSP history and the other clears them. The fixture must make the two references observably different. Add `--require-seek-reset` if the receiving workflow requires a reset at the seek boundary.

At 48 kHz on Windows x64, REAPER 7.86 reset at the seek boundary with both 144- and 1,024-frame callbacks. Transit 0.7.6 preserved the history with 480-frame callbacks. Each recording matched the reference for its observed behavior exactly. Requiring a reset refused the Transit recording and reported the boundary frame.

#### Verify repeated playback over a loop boundary

Use the same WAV and set a loop from frame 0 up to, but excluding, frame 24,144. Start playback at frame 0 and let the loop wrap at least once. In addition to the timing and PCM options, set `OSTF_CLAP_LOOP_TRACE=1`. This records transport events with their sample offsets.

```sh
python examples/sdk/check-basic-graph-callback.py SEEK.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --loop-range 0 24144 --require-within-period
```

The report identifies whether each wrap was observed at a block start, reported by an event within the block or inferred from the supplied range and the surrounding block clock. It compares the captured PCM with the DSP state dictated by the observed resets. A gap in the clock or a contradictory event refuses the comparison.

At 48 kHz on Windows x64, REAPER 7.86 and Transit 0.7.6 both split blocks at the wrap, preserved DSP history and matched the reference across three wraps. REAPER supplied ten blocks below the minimum reported at activation across two runs. The Basic Graph example accepts short nonempty blocks within the prepared maximum and reports the discrepancy. The sample-offset event path was verified with synthetic input.

#### Verify host bypass with a downstream tap

Place the generated WAV at project frame zero and insert the Basic Graph followed by the trace-enabled CLAP Gain Preview at unity. Toggle the host's bypass for the Basic Graph only, near project frames 19,200 and 33,600 at 48 kHz. Record the gain tap's trace and PCM, which cover the output while the upstream plug-in may be suspended.

```sh
python examples/sdk/prepare-basic-graph-seek-fixture.py BYPASS.wav --bypass
python examples/sdk/check-basic-graph-callback.py BYPASS.wav TAP.json TAP.f32 PROJECT HOST_EXE TAP_MODULE \
  --bypass-window 19200 33600 --bypass-tolerance 1500 --effect-module GRAPH_MODULE --require-within-period
```

The search tolerance is in project frames. Use bounds appropriate to the host control path and keep them separate from the measured dry interval. The checker compares the complete observed output and the four-frame tail with references for continued, suspended and reset history. Crossfades and other bypass behavior need their own reference.

In the Windows x64 captures, REAPER 7.86 matched the reset reference and Transit 0.7.6 matched the suspended-history reference. Both delivered exact dry PCM during bypass. The measured switch positions differed from the requested points in the REAPER envelope. Transit was switched by live control commands. These observations concern host-managed bypass of the example effect.

#### Replay retained CLAP captures without the DAW or plug-ins

For each case, retain the insertion-point WAV as dry.wav, the callback trace as trace.json, the Float32 sidecar under its original filename and the single-capture checker output as report.json. Put them in the timeline, seek, loop and bypass subdirectories. Use an environment with the Python SDK for replay and Node.js with the JavaScript SDK for the full matrix.

```sh
python examples/sdk/replay-basic-graph-callback.py bypass CAPTURES/bypass
python examples/sdk/check-sdk-adoption.py MATRIX --clap-graph-evidence CAPTURES --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

Replay checks the three input files, recomputes frame placement, PCM and callback timing, and compares the result with the recorded output. Host, plug-in and project hashes come from the original report. Capture provenance requires separate evidence from the recording host. Each case has its own matrix status. A matrix run without captures reports these cases as not run.

Compare two retained timeline captures with the same module and identical dry sample values at two different sample rates. The check uses each capture's own clock and deadline. Matching frame-domain PCM verifies the fixed delay in frames. Its duration in seconds changes with the sample rate.

```sh
python examples/sdk/replay-basic-graph-callback.py timeline CAPTURE_44100 --rate-peer CAPTURE_48000
```

In the Windows x64 Transit 0.7.6 observations, all 96,000 aligned stereo frames matched byte for byte at both rates. All 320 calls of 441 frames at 44.1 kHz and 274 calls of 480 frames at 48 kHz were within their periods. This is evidence at the plug-in insertion point. The two-rate comparison covers one host executable and one CLAP module.

Use the same replay command with `--host-peer` to compare two recorded host executables at the same observed rate. The module and dry samples must match across both captures.

```sh
python examples/sdk/replay-basic-graph-callback.py timeline FIRST_HOST --host-peer SECOND_HOST
```

At 44.1 kHz, the REAPER 7.86 Dummy Audio captures and the Transit 0.7.6 capture matched over all 96,000 stereo frames. REAPER recorded 634 callbacks of 256 frames and 189 of 1,024 frames. Transit recorded 320 callbacks of 441 frames. All recorded callbacks were within their periods. The comparison verifies the scheduled plug-in callbacks and insertion-point PCM. Dummy Audio supplies a scheduling clock for the REAPER run.

When you have the original host executable, CLAP module and project file, pass them in that order with --source for the first capture and --peer-source for the second. The replay checks their byte length and SHA-256 against the capture receipts before comparing the PCM. You can omit the source files to replay a detached capture. A source match verifies the recorded file identities. The replay uses the recorded callbacks and PCM.

Use the bundle replay command to check an extracted capture bundle against the original ZIP and its independently reviewed SHA-256. It checks every member against the inventory and the archive, then recomputes the three 44.1 and 48 kHz comparisons. The applications, modules and DAW projects remain separate from this detached bundle.

```sh
python examples/sdk/replay-basic-graph-callback.py bundle EXTRACTED --archive CAPTURE.zip --archive-sha256 REVIEWED_SHA256
```

The SDK adoption matrix accepts the host comparison and the rate comparison independently. A saved matrix retains both WAVs, traces, Float32 sidecars and capture receipts for each selected pair. Verification recomputes the comparison from the retained files after relocation.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --clap-graph-host-pair HOST_A HOST_B \
  --clap-graph-rate-pair RATE_A RATE_B --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

#### Use retained CLAP evidence in the project preflight

Attach a retained case to the fixed stereo reference configuration at the same sample rate. Use a repeatable requirement to make a replay result part of the receiving application's preflight policy.

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --clap-callback-evidence loop CAPTURES/loop --require-clap-callback-case loop
```

The replay assessment identifies the selected graph document and the recorded source identities. A required case with missing evidence needs a check. A mismatched rate or modified receipt blocks the required replay policy. Successful replay satisfies this policy, and the requested host still needs its own live callback verification.

On Windows x64 at 48 kHz, REAPER 7.86 and Transit 0.7.6 produced the same 96,000 stereo frames as the reference. The observed block sizes were 144 and 1,024 in REAPER and 480 in Transit. The 1,487 recorded calls stayed within their respective periods. Separately, the Windows Debug reference host observed zero shared-CRT allocations or frees and zero process I/O increments across 14 calls at 44.1 and 48 kHz, with positive controls for heap and synchronous read activity. The DAW captures cover plug-in timing and PCM at the insertion point. The shared-CRT and process I/O measurements cover the reference host only.

### Verify the saved DSP graph against the exported sidechain

Supply the optional DSP graph ID when exporting the stereo CLAP reference route. The preview checks its saved channel mapping and compressor parameters against the bound plug-in state. It renders with the detector enabled and with a silent detector, and records both PCM hashes. The receiver repeats the render and compares its DAW captures against those waveforms.

```sh
python examples/sdk/export-sidechain-dawproject.py SOURCE.ostfp ROUTE DEVICE clap PLUGIN PORT --frames FRAMES --dsp-graph GRAPH_ID
```

## Offline DSP acceptance

The prepared host path compares JSON booleans separately from numbers. A rejected node or input includes a detailPointer in the saved graph order, while its pointer still identifies the containing field. The endpoint check begins only after the selected graph matches the prepared configuration.

An unreadable project or an incompatible selected DSP graph stops the native startup check before the library is loaded. The report keeps evidence for endpoint rate, retained host PCM and callback resource activity separate. A matching stored observation leaves live execution on the receiving host pending.

The offline renderer reports a JSON Pointer to the saved graph, input, node or connection when it rejects the corresponding structure. This includes malformed node IDs, duplicate nodes, channel-width mismatches and unsupported fields. A single unknown field is identified by its escaped name. When several fields are unknown, the pointer identifies their containing object.

The [static graph parameter catalog](../../../../examples/sdk/dsp-parameter-contract.json) records the saved field names, units and required values for gain, integer delay and the normalized biquad used by the serial renderer. Gain uses a signed linear amplitude ratio. Delay uses audio frames and is also limited by the configured history budget. All five biquad coefficients are required and the denominator must be stable as a whole. The catalog uses a linear reference control mapping for gain and rounds an integer delay control halfway upward. It defines no UI normalization for individual biquad coefficients.

The catalog applies to Portable DSP profile 1.0.0 and to the static renderer subset. Fields have no implicit defaults, interpolation or smoothing in these cases. Host controls store the converted value in the saved field. Matching the profile version preserves these interpretations. Live controls with smoothing or interpolation use the relevant prepared processor or automation contract.

```sh
python -B examples/sdk/check-dsp-parameter-contract.py
python -B examples/sdk/check-dsp-parameter-contract.py --native PORTABLE_DSP_C_LIBRARY
```

The checker derives temporary cases from the saved OSTFP examples, updates their manifest digests and feeds identical inputs to the Python and TypeScript SDKs. Six cases produce the expected PCM, nine refuse invalid fields and one refuses excessive delay history. The optional native run independently checks a stable biquad near the denominator boundary and rejects three marginal or unstable cases. The detached SDK acceptance ZIP replays the cross-language checks after installing the bundled SDKs.

For current SDK builds, add `--require-pointers` to check error locations as well as codes. The fixture selects the second graph in its saved DSP document. An invalid gain on its second node yields `/graphs/1/nodes/1/gain`. An invalid or missing biquad coefficient points to its field. A coupled stability failure points to the whole biquad node, where the host can read its ID and both denominator coefficients. The verifier keeps the original output and refusal comparisons available for SDK builds that predate these pointers.

The same command checks saved stereo compressor graphs with a mono sidechain. A direct detector feed and the explicit unity duplication matrix produce the same expected PCM. An optional sidechain with no supplied stream supplies silence to the detector. The checker distinguishes saved input and connection errors from invocation errors. For example, an invalid saved detector width points to `/graphs/1/inputs/1/channels`, while a supplied detector buffer with the wrong size points to `/invocation/sidechain/inputF64le`. The optional C ABI replay checks the same mono detector at two block partitions.

### Compare the CLAP reference host with the SDKs

From a source checkout with the SDKs built, use the [CLAP example build](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect) and run the same checker with the ABI library, reference host and sidechain module.

```sh
python -B examples/sdk/check-dsp-parameter-contract.py --require-pointers --native PORTABLE_DSP_C_LIBRARY --clap CLAP_HOST SIDECHAIN_MODULE
```

The CLAP host exercise normalizes the shared detector to `[0, 1, 0.25, 1]` and applies −12 dBFS, a 2:1 ratio and a 50 ms release. At 44.1 and 48 kHz it sends the stereo program and mono detector to separate ports, checks the output against the same calculation as both offline SDKs and the C ABI, then restores the plug-in settings in a fresh process. It checks the four frames in one block and in blocks of 1, 2 and 1. A silent detector must reproduce the dry signal. The JSON report records the port, binary hashes, expected samples and maximum errors. The Windows x64 reference run measured a maximum native error of 1.416 × 10⁻⁸. This test covers the CLAP reference process and waveform agreement.

The SDK acceptance ZIP can run the same comparison with the bundled SDKs and locally built native binaries. From the extracted bundle, pass paths to the ABI library, reference host and CLAP module.

```sh
python -B examples/sdk/replay-adoption-bundle.py --clap-sidechain PORTABLE_DSP_C_LIBRARY CLAP_HOST SIDECHAIN_MODULE
```

The PCM comparison uses the selected two-channel graph at 44.1 kHz and the same 257 input frames for the Python and JavaScript Float64 renderers and the native Float32 processors. The compressor uses the graph's declared mono detector directly. The native comparison repeats after reset with uneven callback-sized blocks. The receipts report PCM differences and do not measure audio-device deadlines.

```sh
python examples/sdk/check_prepared_dsp_pcm.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY mono-sidechain-compressor artifacts/mono-key-pcm
node examples/sdk/check-prepared-dsp-pcm.mjs artifacts/native-preflight/native-preflight.ostfp artifacts/mono-key-pcm
```

Both scripts read the same fixture, validate the bound OSTFP graphs and compare exact Float64 output bytes. Stereo gain and delay use all source samples. The mono biquad uses the left channel. Both cases check the tail, the compensation metadata and rejection at the wrong sample rate. Offer selection retains `unknown` for the bounded claim and rejects the wrong module version, document version or action. [Expected samples](../../../../examples/sdk/adoption-vectors.json) · [Python runner](../../../../examples/sdk/check-adoption.py) · [JavaScript runner](../../../../examples/sdk/check-adoption.mjs)

```sh
npm --prefix sdk/typescript run build
python examples/sdk/check-adoption.py
node examples/sdk/check-adoption.mjs
```

The published graph contract defines typed ports, units, initial state, compensation frames and tail frames. The reference renderer runs from reset with a fixed rate and width. Use the existing Source Tick, finite Visit and sample-frame APIs for placement. Seek reconstruction, automation continuity and real-host callback timing need separate observations. [DSP usage and native examples](../sdk/portable-dsp/README.md) · [Audio guide](../../../guides/en/audio.md)

### Check overlapping notes in an independent host

Load the CLAP sine preview that receives native note events. At 48 kHz and 120 BPM, place MIDI note 69 at frames 0–4800 and another at frames 2400–7200, with velocities 64 and 96. Use one instrument instance and a release of 480 frames. Export 24,000 stereo frames with each note soloed, both notes together, and both again after reopening the saved project. Keep the track gain, patch and export settings fixed. The preview mixes its voices linearly, so the solo exports can be summed for comparison. Use a separate instrument instance for each note as a positive control.

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480
```

The report gives the first differing frame and channel, maximum absolute error and exact sample equality after reopen. It checks the second note separately after the first note's release. The checker reuses the existing WAV decoder and adds no SDK or format requirements. [Source note fixture](../../../../examples/sdk/stacked-notes.ostf) · [WAV checker](../../../../examples/sdk/tools-editing/check_stacked_note_daw.py)

Add the saved project and its observation to bind the WAV results to the receiver's stored note records. Channels are zero-based. Include a note ID when the receiver exposes it in the saved project. Runtime delivery of note IDs requires its own observation.

### Observe the host's CLAP note input

Configure the standalone CLAP example with `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`. Launch a test host with `OSTF_CLAP_NOTE_TRACE_DIR` pointing to an existing, empty directory, open the saved project, render it and unload the instrument. The native-note sine example records event type, note ID, port, channel, key and sample offset. It writes one JSON file per observed activation during deactivation. Use a separate directory per process and discard observations with nonzero `omitted`. The callback copies into a fixed buffer and performs no file writes. Leave this build option disabled for ordinary use.

In a Windows x64 offline capture, both single-instance variants stored gates at frames 0–4800 and 2400–7200. The host sent Note Off for ID 0 and Note On for ID 1 together at frame 2400, then Note Off for ID 1 at 4800. All four native events used channel 0, even when the saved notes used channels 0 and 1. The separate-instance control received a 4800-frame gate on each instance. All three reopened PCM exports matched the corresponding exports from the non-tracing build exactly.

In a separate imported MIDI case, the saved Poly Pressure targeted channel 0 and key 69. At frame 3600 the plug-in received CLAP Pressure with value 32/127 for ID 1, the second voice, after ID 0 had received Note Off. This evidence covers one independent host build and its offline path. The reference host separately delivered a fixture-specific Volume expression addressed to ID 1 while ID 2 was active.

Pass one trace per saved instance. Use the trace frame corresponding to WAV frame zero, measured at the export boundary or with an independent timing marker. Do not align each trace to its first Note On because that would hide shifted note starts. The JSON report keeps trace hashes, measured gates and callback diagnostics alongside the separate PCM diagnostics. For the imported pressure fixture, use CLAP Pressure ID 6 and value 32/127. The optional expression check tests delivery to the first note during the overlap. Checking the effect on audio requires the separate expression WAV comparison.

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json --clap-trace track-1 192000 TRACE.json --clap-expression 3600 6 0.25196850393700787
```

For uninterrupted playback from song frame zero, use `--clap-trace track-1 transport TRACE.json` when the host supplies the CLAP seconds timeline. The checker converts the fixed-point position to audio frames and adds the offset since the latest transport update. It rejects missing position data, looping, preroll and backwards movement for this fixture.

On Windows x64, four 48 kHz real-time playback cases reproduced the offline event results, including the release and expression target mismatches. The transport clock located the callbacks on the song timeline without using Note On as the clock origin. A separate WASAPI process capture matched the corresponding offline PCM exactly after waveform alignment. The capture reported zero discontinuities and timestamp errors. These tests cover callback delivery and captured audio for a single host build. They did not measure allocation or blocking behavior across real-time hosts.

#### Check saved gates and addressed note delivery after reopen

For the fixed 48 kHz A4 fixture, capture the native note rows and the trace-enabled CLAP instrument output before and after reopening the same saved project. Each CSV row contains start frame, exclusive end frame, zero-based channel, pitch and velocity. Use the independent expressed and stacked WAV references from the C ABI renderer. For the second-channel control, place the second note on channel 1 and keep the pressure on channel 0.

Enable PCM recording with `OSTF_CLAP_CALLBACK_PCM=1` in both runs.

```sh
python examples/sdk/check-addressed-note-reopen.py PROJECT expressed.wav --plain-wave stacked.wav \
  --before BEFORE.csv BEFORE.json BEFORE.f32 --reopened REOPENED.csv REOPENED.json REOPENED.f32 \
  --second-channel 1
```

The report checks saved gates, delivered addresses and captured PCM independently. Its reopen comparison matches note identity by event role, which permits an instance to allocate new IDs if it keeps the original address relationships. A waveform that matches the gate-only reference describes the gate result. Addressed expression still requires the correct event and expressed waveform.

In REAPER 7.86 on Windows x64, the same-channel saved-note observation reported the second end at frame 4800 instead of 7200. Separating the channels preserved both observed gates and matched the gate-only PCM exactly. Neither capture supplied distinct CLAP note IDs or addressed pressure. The before and reopen passes matched their own observed note, event and PCM results.

#### Compare an MPE route for the same two notes

Create the audition MIDI from the unchanged Core fixture. The example assigns the overlapping notes to two MPE member channels and applies a 1200× audition scale after converting source ticks to frames. Import the MIDI as a media source, keep it with the saved project, and record the trace and callback PCM before and after reopening with the trace-enabled MPE instrument.

```sh
python examples/sdk/check-addressed-note-mpe-route.py --write-midi intent.mid
python examples/sdk/check-addressed-note-mpe-route.py --midi intent.mid --project PROJECT --reference expressed.wav --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --native-capture NATIVE_CAPTURE --native-second-channel 1
```

The checker compares packet order, frame and member channel, then checks the 8,000-frame stereo signal against the C ABI reference and checks PCM bytes across reopening. Route selection requires both delivery and audio to pass. The optional native capture reports its own refusal separately. This audition uses a manually configured MPE route. It provides evidence for the specified fixture and receiver.

On Windows x64, REAPER 7.86 delivered all seven expected packets both times, including pressure on the first note's member channel at frame 3600. Both PCM captures matched the reference with zero sample error and matched each other byte for byte. With the pressure packet changed to the second note's channel, the checker returned `mpe-message-channel` and left the route unselected.

For read-only replay, keep the named files in the layout below. Use the native control with its second note on zero-based channel 1. The adoption matrix copies the verified inputs and replays the comparison again when verifying the matrix.

```text
CAPTURE/
  intent.mid
  captured.rpp
  expressed.wav
  route-comparison.json
  before/notes-0.json
  before/notes-0.f32
  after/notes-0.json
  after/notes-0.f32
  native/captured.rpp
  native/before-notes.csv
  native/after-notes.csv
  native/before/notes-0.json
  native/before/notes-0.f32
  native/after/notes-0.json
  native/after/notes-0.f32
```

```sh
python examples/sdk/check-addressed-note-mpe-route.py --evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --addressed-note-route-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

### Measure heap and I/O in the CLAP reference callback

Build Portable DSP, the CLAP reference host and the native-note instrument with the shared MSVC Debug CRT. Export the stacked-note plan with the existing runner, then pass the plan to the reference host. The probe first verifies that it can see allocations and frees from the loaded module and a synchronous read of that module. The command returns a failure if either control is missing or the callback produces observed heap or process I/O operations.

```sh
python examples/sdk/check-clap-note-adoption.py CLAP_HOST NATIVE_NOTE_CLAP --export KEEP_RESULTS
CLAP_HOST NATIVE_NOTE_CLAP --sine-native-process-check KEEP_RESULTS/stacked.txt
```

The Windows x64 reference run observed five allocations and five frees during module creation and destruction, plus one calibration read. Across 599 calls at 48 kHz, the measured callback counters were all zero. The test revisits cancellation with overlapping notes and a note-specific Volume event. It checks stereo output and repeated PCM alongside the heap and I/O counters. The scope is the shared Debug CRT and Windows process I/O counters during the reference callback. Kernel waits, independent DAW threads and other allocators require separate measurements.

### Translate VST3 events to Portable DSP voices

The standalone VST3 example accepts one event bus and writes Float32 stereo through the existing Portable DSP voice pool. Note On, Note Off, Volume and Tuning follow the explicit VST3 note ID. A normalized Volume of 0.25 is unity, and 0.125 is a gain ratio of 0.5. Missing IDs, conflicting note addresses and unsupported expression types produce a diagnostic and leave both the current audio block and voice state intact.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build-vst3-notes -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL -DVST3_SDK_ROOT=VST3_HEADERS_ROOT
cmake --build build-vst3-notes --config Release
ctest --test-dir build-vst3-notes -C Release --output-on-failure
```

The direct reference test compares overlapping notes, expression and independent release with two separate sine voices at 44.1 and 48 kHz and at block sizes of 257 and 509 frames. Rejection and reset have separate checks. [VST3 Note Expression event](https://steinbergmedia.github.io/vst3_doc/vstinterfaces/structSteinberg_1_1Vst_1_1NoteExpressionValueEvent.html) · [Example source](../../../../sdk/portable-dsp/examples/vst3/note_events.hpp)

On Windows the example also builds a VST3 instrument module. A second CTest discovers its factory, opens a component and supplies Note On, Volume, Tuning and Note Off through the VST3 event list interface. It compares the rendered PCM in offline and realtime process modes. The module has one event input and one stereo output. The host can discover Tuning on bus zero through the note expression controller. Independent DAW save and reopen of Tuning remain to be measured.

VST3 Tuning applies 240 times the difference between the normalized value and 0.5, in semitones. For example, 0.55 raises the addressed note by an octave, and 0.5 restores its note-on pitch including any cents offset. The voice keeps phase continuity and applies the change at the event's sample offset. Another held note with the same MIDI pitch keeps its own frequency. The example rejects a resulting frequency at or above Nyquist before writing audio. [VST3 Note Expression ranges](https://steinbergmedia.github.io/vst3_doc/vstinterfaces/namespaceSteinberg_1_1Vst.html)

The VST3 reference host also tests an offline transport restart at frame 4000. It stops and resumes processing on the same component, processes and discards the prefix, and checks frames 4000 through 7299 against continuous stereo PCM. Two overlapping A4 notes are active at the restart. The host separately drops an old Note Off and an old Volume event addressed to note ID 17 before constructing the VST3 event list. A missing or unknown note ID is detected by the instrument. A stale event whose ID is valid again can pass instrument validation, as both unfiltered controls demonstrate. Keep the transport generation with queued events until delivery. The test reports the target frame, note ID and a stale-event diagnostic code. This test exercises the reference module's processing lifecycle and offline audio.

An independent Windows DAW scanned the binary as an instrument and rendered six configurations before and after reopening. Each reopened PCM matched its original export. Both single-instance overlap cases released the second voice too early. Splitting the voices across instances matched the sum of VST3 solo exports within the accepted audio tolerance. The imported pressure case changed the PCM, but the host's VST3 event delivery and the target cannot be determined from that waveform alone.

### Observe events received at the VST3 process boundary

Build the module with `-DPORTABLE_DSP_VST3_NOTE_TRACE=ON`. Set `OSTF_VST3_NOTE_TRACE_DIR` to an existing empty directory, then open the project, render it and unload the instrument. Use a separate directory per host process. The observer records sample offsets, the host's project block frame when available and the event that caused a render rejection. A nonzero omission count makes the recording unsuitable for comparison.

At 48 kHz the independent DAW sent Note Off for ID 0 at frame 2400, together with Note On for ID 1. Both used channel 0 even in the split-channel project. At frame 3600 the imported Poly Pressure reached ID 1, although the stored pressure targeted channel 0 and the first note in the fixture. The earlier instrument rejected the unsupported event's block. The reference instrument now uses addressed Poly Pressure as a linear gain ratio for its sine voice, with an ID, pitch and channel check. This response is specific to the reference instrument. The new repeat capture retained the wrong host target, but accepted the event, changed the PCM at frame 3600 and received the later Note Off.

Compare one uninterrupted render of the same saved project per path. Select one trace per instrument activation from each render. The checker compares project frames, event order, note addresses, values and block rejection outcomes. It keeps trace hashes and the declared VST3 process modes in its report. Its result compares event delivery between paths. Use the separate saved-note and PCM acceptance checks to judge musical fidelity.

```sh
python examples/sdk/tools-editing/check_vst3_note_trace.py --offline OFFLINE_TRACE.json --playback PLAYBACK_TRACE.json --sample-rate 48000
```

Four 48 kHz playback cases in the independent Windows DAW matched their corresponding export event traces and PCM after waveform alignment. VST3 reported process mode 0 in both paths. The WASAPI process recording independently established live playback, with no discontinuities or timestamp errors in these runs. The same-instance early release and the pressure addressed to ID 1 at frame 3600 were reproduced in live playback.

A second Windows DAW loaded the reference instrument after it exposed a controller with zero parameters and empty saved state. On reopen, the split-channel project retained both note gates. On a single channel, the saved note observation instead reported both notes ending at frame 4800. In both live captures, the VST3 Note On, Note Off and Poly Pressure events carried note ID `-1`. Their project positions and addresses matched across reopening. The strict instrument refused those events and the repeated pre-device capture contained no audible instrument output. This establishes repeatable delivery without native note identity for the tested paths.

The reference instrument also offers an opt-in address fallback. Set the variable below before starting the host. A Note On with an unspecified ID can start a local voice on a free channel and pitch address. A Note Off or Poly Pressure without an ID can affect exactly one live voice at that address. Ambiguous overlap reports `ambiguous_note_address` (trace block error 11), and the rejected block leaves the voice state and output buffer intact. Volume expression still requires a native ID. The default mode requires native IDs. The option is chosen at activation and the fixture keeps it in the test environment.

```text
OSTF_VST3_NOTE_ADDRESS_FALLBACK=1
```

In the independent Windows host, the split-channel run rendered both 48 kHz gates and applied the pressure at frame 3600 to channel 0. The maximum error against the calculated stereo reference was 1.31e-8. The same-channel control reported an ambiguous address at frame 2400, and the release for the refused voice had no matching gate at 7200. Each 10000-frame capture matched its own reopened capture byte for byte. This mode implements channel-and-pitch addressing for the fixture.

Use the VST3 address evidence option when creating an adoption matrix to retain the two host captures and their verified outcomes. The report lists native note ID availability, channel and pitch fallback, same-address overlap, and saved-project reopen independently. It compares the entire split-channel PCM and the first 1024 frames of the ambiguity control with calculated references. Matrix verification checks file hashes and reruns the comparison. These results describe the supplied host captures.

```text
CAPTURES/{split,same}/
    project.bin                  # Copy of the DAW's saved project
    stored-notes.txt             # startFrame endFrame channel pitch velocity
    audio.f32le                  # Stereo at 48 kHz, project frames 0 through 9999
    trace/notes-0.json
    reopen/stored-notes.txt
    reopen/audio.f32le
    reopen/trace/notes-0.json
```

```sh
python examples/sdk/tools-editing/check_vst3_address_fallback.py CAPTURES
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-address-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

For a recording that also contains stop or preview events, use the exclusive project end option below. It anchors the activation clock at the first event at project frame zero, checks clock agreement inside the window and reports how many later events were excluded. Trace comparison confirms repeatability. Use the saved-gate and note-address check below to qualify musical delivery.

```sh
python examples/sdk/tools-editing/check_vst3_note_trace.py --offline PLAY.json --playback REOPEN.json \
  --sample-rate 48000 --project-end-frame 10000
```

The native ID fixture takes its sample clock from a CLAP host and calls a separately loaded VST3 instrument. Its fixed schedule supplies IDs 17 and 23 for two overlapping A4 notes on channel 0. Volume at frame 3600 targets ID 17, and the releases arrive at frames 4800 and 7200. In a Windows x64 DAW the inner VST3 trace received all five native events and the pre-device stereo PCM matched the calculated reference within 1.12e-8. A fresh process reopened the project and reproduced the 10000-frame PCM byte for byte. This verifies the adapter route. The DAW project contains the adapter and its output routing, and the fixture supplies the note schedule directly to VST3.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build/vst3 \
  -DPORTABLE_DSP_VST3_LIVE_ID_FIXTURE=ON -DPORTABLE_DSP_VST3_NOTE_TRACE=ON \
  -DVST3_SDK_ROOT="PATH_TO_VST3_HEADERS" -DCLAP_INCLUDE_DIR="PATH_TO_CLAP_HEADERS" \
  -DPortableDSP_DIR="PATH_TO_PORTABLE_DSP_CONFIG"
cmake --build build/vst3 --config Release
```

The same build creates a separate Tuning adapter named portable_dsp_vst3_live_tuning_fixture.clap. Its schedule sends normalized Tuning values of 0.55, 0.45 and 0.5 at frames 3600, 4200 and 4600 to note ID 17. The second A4 keeps note ID 23 and its original pitch. For each host, the checker compares all 10000 stereo frames with the phase-continuous reference and requires byte-identical PCM after reopen.

For Windows digital device playback, the same build provides `portable_dsp_vst3_device_id_fixture.clap`. Its 12,000-frame silent lead-in keeps the notes clear of the host's transport-start ramp. The fixture sends two overlapping A4 notes to one VST3 instrument and targets Volume only to ID 17. Keep the adapter and instrument binaries at the bundle root. In the `first` and `reopen` folders, retain the opened and saved projects, host observation, VST3 note trace and both WASAPI streams. The checker verifies that a fresh process opened the exact saved project, that both 10,000-frame process captures are identical, and that each digital endpoint matches the calculated stereo reference at the measured output level.

For a paired capture, place these folders under `primary` and `peer`. Keep each host's original project bytes as `saved.project` and `opened.project` in each phase. Share one copy of each binary at the bundle root. Replay checks four separate processes and two different host executables. It reports byte equality separately from the tolerance check that accounts for the recorded level of each digital endpoint.

To measure the inner VST3 processor, build both binaries with the shared MSVC Debug CRT and set `OSTF_VST3_DEVICE_PROCESS_TRACE_DIR` to the absolute trace folder before starting each host. Keep `trace/device-process-0.json` in each phase and use `--require-activity` with the standalone checker. It verifies a bounded recording for the same process as the WASAPI streams, checks the first and last audio positions against QPC observations and checks each measured call against its own block duration. The allocation control creates and releases a VST3 component. The I/O control reads from the instrument module before playback. Debug CRT counts cover the observed thread and inner process call. I/O counts cover the host process during that call, so they cannot identify the source of an operation or determine whether it blocked.

For a live transport restart, leave the adapter loaded. Start at frame zero and stop after the Volume event while at least one note is still sounding. Leave silence, return to frame zero and play the full sequence. In each of the two host folders, keep the project bytes, one continuous note trace, one process activity report and the two uninterrupted WASAPI recordings. The restart check verifies the actual processor stop position and active note IDs. It checks that the reset falls between the two callback sequences, compares the first audition through the Volume change, and compares all 10,000 frames of the restarted audition with the independent waveform. The reset report covers only the measured reset call.

```sh
python examples/sdk/check-vst3-native-id-restart.py RESTART_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-device-restart RESTART_BUNDLE
```

The device ID adapter also accepts 44.1 kHz. It rounds each absolute event position from the 48 kHz fixture clock to the nearest frame at activation, with ties rounding up. The 250 ms lead-in starts the notes at frames 11,025 and 13,230. Volume changes at frame 14,333 and the releases occur at frames 15,435 and 17,640. At 44.1 kHz, the comparison window covers 9,188 frames after the lead-in.

To verify the instrument output before host mixing and device conversion, also set `OSTF_VST3_DEVICE_PROCESS_PCM=1` and retain `trace/device-process-0.f32le` alongside the note and activity traces. Record the actual audio backend in the host observation. Use `--callback-only` when replaying this bundle. The checker compares the complete interrupted pass and the restarted window, including their silent lead-ins. It reports the processor output separately from the WASAPI results.

```sh
python examples/sdk/check-vst3-native-id-restart.py CALLBACK_BUNDLE --callback-only
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-callback-restart CALLBACK_BUNDLE
```

For the fixed prepared seek, set `OSTF_VST3_DEVICE_PREPARED_SEEK=1` before opening the reference adapter. During activation the fixture advances its VST3 voice state using at most 128 frames of scratch per call and discards the resulting audio. The host starts at frame 14,700 at 44.1 kHz or frame 16,000 at 48 kHz. Both A4 notes are active there, and note 17 has already received Volume. In each sample-rate folder, keep `primary` and `peer` captures with `continuous` and `seek` runs using the same opened project. Retain the VST3 trace from the activation that actually played and the calibrated callback recording. The checker compares 5,513 frames at 44.1 kHz and 6,000 at 48 kHz against the continuous waveform, including both releases. This opt-in fixture prepares one specified target before playback.

```sh
python examples/sdk/check-vst3-prepared-seek.py SEEK_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-prepared-seek SEEK_BUNDLE
```

To exercise prepared handoffs during playback, set `OSTF_VST3_DEVICE_LIVE_HANDOFF=1` alongside the callback trace and PCM options, and play once from zero at 48 kHz. The fixture requests a forward move to source frame 16,000 and a backward move to source frame 14,400. A worker prepares the standby in fixed blocks. The DAW callback continues to render the active instrument until it can adopt the standby at a block boundary. The host transport stays continuous while the fixture changes its own source position.

Keep the opened and saved project files, both native note traces, the handoff decisions, the callback PCM and both WASAPI streams under each of `primary` and `peer`. The checker verifies both waiting periods and both retirement receipts. It derives the expected waveform from each host's actual switch positions and separately compares the processor output, process loopback and digital endpoint. After the backward handoff the same source interval can be compared byte for byte across both hosts.

```sh
python examples/sdk/check-vst3-live-handoff-device.py LIVE_HANDOFF_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-live-handoff LIVE_HANDOFF_BUNDLE
```

To exercise transport moves sent by the DAW itself, enable `OSTF_VST3_DEVICE_HOST_SEEK=1` with the same trace and PCM options. Start at zero at 48 kHz. While playing, move the host project position to frame 17,760, then to 10,128 before the first preparation finishes. The reference worker deliberately delays the first preparation. The audio callback keeps rendering the current source until the newest preparation can be adopted at the exact host block boundary. The example uses a lookahead of 12 request blocks, records a separate continuous output clock and gives the standby back to the worker when an offer is superseded or misses its boundary.

Retain both DAW observations using the same bundle layout as the scripted handoff, with `trace/host-seek-handoff.json` as the decision trace. The acceptance check requires both callbacks and their note traces to match the independent source schedule. It reports process and digital endpoint agreement for each DAW separately. In the initial Windows pair, both callbacks matched within 1.115e-8. One host matched on both digital streams. The other had measurable differences in both streams after the DAW transport moved. These observations cover the reference instrument at 48 kHz with the two recorded moves.

```sh
python examples/sdk/check-vst3-host-seek-device.py HOST_SEEK_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-host-seek HOST_SEEK_BUNDLE
```

To locate output differences, run the same moves at 256, 512 and 1024 frames per callback. Insert the [master capture JSFX](../../../../examples/sdk/tools-editing/ostf_host_seek_master.jsfx) on the unity master. Attach to `OSTF_Host_Seek_Master` and clear cell zero before starting. After stopping, call the [Lua exporter](../../../../examples/sdk/tools-editing/export_host_seek_master.lua) with the output path `master-tap.f32le`. Alongside each run, record the host version, WASAPI mode, sample rate and reported block size as four tab-separated fields in `device.tsv`. Store the runs in directories named `256`, `512` and `1024` beside the same two reference binaries. The checker compares each complete master with its callback output, then reports the differing ranges and packet anchors separately for process and endpoint loopback.

At 256 frames, the 12-block preparation window lasts 64 ms. The reference can report `seek-target-missed-boundary` and keep the active voice playing. For a longer preparation window, set `OSTF_VST3_HOST_SEEK_MIN_PREPARATION_MS` before activation. The reference rounds the configured duration up to a whole callback block and uses at least 12 blocks. With a 240 ms minimum, the same 256-frame test adopted the latest move. Place an optional recovery capture in `recovery-256` along with its two binaries. The checker then requires a missed boundary in the baseline and successful adoption in the recovery capture.

Enable `OSTF_VST3_HOST_SEEK_CANCEL_SUPERSEDED=1` to exercise worker cancellation with the original 12-block window. The reference pauses the first preparation after processing 12,288 frames. The worker checks the latest generation between preparation blocks, discards the partial state when the next move arrives and resets the standby for the new target. Keep the cancellation run and its two binaries in `cancel-256`. Replay requires a partial first preparation without publication, a completed second preparation and adoption exactly at its host boundary. Both native note traces are compared using the actual prepared prefixes.

For an independent cancellation run with both digital streams matching the reference, put the second DAW's evidence in `cancel-peer`. This run uses the same two binaries as the cancellation capture. The replayer checks that the second host and process are distinct.

```sh
python examples/sdk/check-vst3-host-seek-master.py HOST_SEEK_MASTER_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-host-seek-master HOST_SEEK_MASTER_BUNDLE
```

```sh
python examples/sdk/check-vst3-native-id-device.py CAPTURE_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-device-playback CAPTURE_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

The paired check takes primary and peer capture directories. Each includes the saved project, the original and reopened traces and PCM, and an origin.json with the recorded host build, OS, architecture, capture mode and host, adapter and VST3 executable hashes. Both hosts use the same adapter and VST3 module. The comparison reports Float32 error and byte equality separately. In the Windows observations, playback through a pre-device tap and a second host's offline bounce differed by at most 1.51e-16. Both restored the adapter route after reopening their projects. The adapter supplies the Tuning events itself. DAW-authored Tuning editing and recall require a separate test.

```text
primary/ and peer/
  origin.json         hostBuild, os, architecture, captureMode
                      hostExecutableSha256, adapterSha256, vst3ModuleSha256
  project.bin
  audio.f32le
  trace/notes-0.json
  reopen/audio.f32le
  reopen/trace/notes-0.json
```

```sh
python examples/sdk/tools-editing/check_vst3_native_identity.py CAPTURE --tuning
python examples/sdk/tools-editing/check_vst3_native_identity.py PAIR --tuning-pair
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-tuning-pair PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Load the CLAP fixture in a host at 48 kHz. Set the two environment variables before starting the host, and use separate capture and trace directories for the original and reopened runs. Begin playback from project frame zero. Use the same trace and PCM filenames as the address evidence fixture. Pass the saved project bytes to the verifier.

```text
OSTF_VST3_REFERENCE_MODULE=ABSOLUTE_PATH_TO_TEST_VST3_MODULE
OSTF_VST3_NOTE_TRACE_DIR=TRACE_DIRECTORY
```

```sh
python examples/sdk/tools-editing/check_vst3_native_identity.py CAPTURE_DIRECTORY --project SAVED_PROJECT
```

For an adoption matrix, keep the native adapter capture together with a copy of the saved project named project.bin. Pass it as native evidence alongside the address fallback capture directory. The matrix reports the native-ID success under the host-clock adapter scope and the absence of native IDs under the address fallback scope. Verification reruns each comparison from the retained files. The native case checks both the reopened PCM and the calculated waveform, including the first note's Volume change.

```sh
python examples/sdk/check-sdk-adoption.py OUTPUT \
  --vst3-address-evidence ADDRESS_CAPTURES --vst3-native-evidence NATIVE_CAPTURE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

Use a saved project observation and one VST3 trace per instance to check whether a measured receiving path preserves the intended delivery before accepting an exchange. The reference check compares exact frame positions, channel, pitch, note lifetime and the first note's optional pressure or Volume event. It identifies VST3 Volume by bus and note ID, and checks channel and pitch as well for Poly Pressure. A matched event trace between playback and export can still fail this comparison against the saved project.

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json --vst3-trace track-1 TRACE.json --vst3-expression 3600 pressure 0.25196850393700787
```

The measured VST3 path sent the first Note On at frame 1 instead of saved frame 0 in all four cases. With separate instances, the held intervals and PCM still met the waveform comparison. The exact-frame event comparison reported the onset offset independently. The single-instance cases also reported the release, channel or expression target differences when present.

#### Save a Score-derived Tuning schedule

Use the score-driven adapter portable_dsp_vst3_score_tuning_fixture.clap from the same build. The prepare command reads the selected Core clip with the SDK, maps Source Ticks through the tempo map, and converts each targeted 14-bit Pitch Bend to a VST3 Tuning value using an explicit receiver range. The state stores stable fixture note IDs, event frames and normalized values. The adapter adopts a validated state at the beginning of playback. Changes received during playback take effect on the next playback from frame zero.

```sh
python examples/sdk/prepare-vst3-score-tuning.py examples/sdk/stacked-tuning.ostf SCORE_STATE.bin --bend-range 6
python examples/sdk/replay-vst3-score-tuning.py examples/sdk/stacked-tuning.ostf CAPTURE --bend-range 6
```

Supply the generated bytes as the adapter's CLAP state when preparing the host project. Extract the adapter state after the host saves and again after a fresh process opens the saved project. In each capture phase, save the extracted state, VST3 event trace and 10000-frame stereo Float32 PCM. The verifier checks the state bytes and event order against the Score, compares PCM with independently summed voices, and requires byte equality on reopen.

```text
CAPTURE/
  first/state.bin
  first/trace/notes-0.json
  first/audio.f32le
  reopen/state.bin
  reopen/trace/notes-0.json
  reopen/audio.f32le
```

The fixture covers up to eight deterministic pitched notes and 128 events on a linear Source Tick clock at 48 kHz. It refuses channel-wide Pitch Bend, unsupported controls and bends outside a held note. The sample changes tempo from 120 to 150 BPM, and the return to neutral occurs at frame 4520. The Windows DAW observation used project state to restore the adapter. This private state format belongs to the reference adapter and defines no OSTF schema or general-purpose preset format.

For a comparison across two hosts, keep the same Score and receiver range in the pair directory. Copy each host's original and reopened native project bytes next to its extracted state. Record the host and fixture identities using the same origin.json fields as the fixed Tuning adapter capture. Save the Score selection and receiver range in capture.json. The acceptance matrix retains these inputs and recomputes both Score-to-state checks before comparing the two hosts' PCM.

```text
PAIR/
  score.ostf
  capture.json        {"trackId":"lead","clipId":"stacked","bendRangeSemitones":6}
  primary/ and peer/
    origin.json
    first/project.bin, first/state.bin, first/trace/notes-0.json, first/audio.f32le
    reopen/project.bin, reopen/state.bin, reopen/trace/notes-0.json, reopen/audio.f32le
```

```sh
python examples/sdk/replay-vst3-score-tuning.py PAIR --pair
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-score-tuning-pair PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

In the two Windows captures, each reopened project reproduced its state and all 10000 stereo frames byte for byte. The largest difference between the transport tap and the offline bounce was 1.51e-16 or less. A malformed state submitted through the first host's native CLAP state interface was refused and preserved the previous state and PCM. The comparison covers a common Score-driven adapter and two host persistence paths. The matrix does not interpret either native project format.

#### Compare direct CLAP Tuning with the saved VST3 captures

The native CLAP reference host reads the same prepared schedule and sends CLAP Note On, Note Off and Tuning events by note ID. It compares byte-identical Float32 PCM across alternating 257 and 509 frame blocks and a second run with 113 frame blocks. The host also verifies both addressed NOTE_END notifications, including each note's 480 frame release. This exercises CLAP note expressions directly with no VST3 module in that host.

```sh
python examples/sdk/check-clap-score-tuning.py PAIR --native CLAP_HOST NATIVE_NOTE_CLAP --export CLAP_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-score-tuning-pair PAIR --clap-score-tuning-evidence CLAP_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The comparison checks the CLAP output against the Score and both saved VST3 captures. In the Windows test the CLAP output matched the captured offline bounce byte for byte. The maximum difference from the other host's transport capture was about 1.5e-16. The reference host refused a truncated schedule. This verifies the common Score-derived note intent and the tested reference instrument; recording CLAP Tuning authored and saved by an independent DAW remains a separate test.

#### Reopen a host-authored MIDI clip and check CLAP channel bend

Use an isolated REAPER installation with a trace-enabled `portable_dsp_sine_poly_clap` module. Install the [JSFX capture tap](../../../../examples/sdk/tools-editing/ostf_clap_channel_bend_tap.jsfx) in that installation's Effects folder. Set the audio device to WASAPI at 48 kHz with 1024-frame blocks. Start the [ReaScript fixture](../../../../examples/sdk/tools-editing/capture_clap_channel_bend.lua) in an empty project at 120 BPM with 960 MIDI ticks per quarter note. `OSTF_REAPER_WORK` points to a new work directory. Set `OSTF_CLAP_CAPTURE` to its `first` directory and `OSTF_CLAP_NOTE_TRACE_DIR` to `first/trace`. Create both directories before launch. Run the script in a fresh instance for the reopen pass with `OSTF_CLAP_REOPEN=1` and the corresponding `reopen` and `reopen/trace` destinations. The script closes each test instance after capture.

```sh
python examples/sdk/tools-editing/check_clap_channel_bend.py CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --clap-channel-bend-evidence CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The matrix rechecks the saved-position reads, CLAP trace and PCM using only the retained files. It records the host and driver separately from the SDK version used by the other checks. The saved project is kept as a hashed artifact, and the offline checker reads the DAW's saved-position export.

On REAPER 7.86 x64, both overlapping A4 notes and the three bend events reached the CLAP input at the saved MIDI positions. The first note end and the bend reset were saved at frames 4675 and 4500 after the host quantized the requested 4680 and 4520. The receiver applied its fixed ±2 semitone range to MIDI channel 3 while channel 2 retained its original pitch. All 10000 stereo Float32 frames from the tap before device output matched byte for byte after reload. The maximum error from the two-voice mathematical reference was 1.31e-8 at a tolerance of 2e-7. This covers MIDI 1.0 channel bend and does not establish delivery of native CLAP Tuning, runtime MIDI 2.0 or a negotiated MPE zone.

#### Check for pitch expression loss between saving and playback

Use the same two A4 gates and three bends in a single MIDI file. Import the file into a second DAW, assign each trace-enabled reference instrument in turn, save, and bounce again in a fresh instance. The replay checks both saved projects against the input and compares the first and reopened traces and PCM separately for each receiver.

```sh
python examples/sdk/check-clap-bend-delivery-contrast.py --write-midi bend.mid
python examples/sdk/check-clap-bend-delivery-contrast.py CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --clap-bend-delivery-contrast CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The matrix keeps the original MIDI, two saved and two reopened projects, four CLAP traces and four WAV bounces. Its capability record reports preservation, addressed playback loss and no observed native Tuning separately. A passing check means the reported result was reproduced from the retained evidence.

In Transit 0.7.6 on Windows x64, the saved MIDI positions, channels and bend values survived. The monitored plug-in routes collapsed both channels to channel 1 and changed the note-off sequence. The MIDI receiver received three channel bends, while the native CLAP receiver received paired note IDs with no Tuning events. Each receiver produced byte-identical PCM after reopening its project. Hosts can use this contrast to check expression and note lifetimes separately from project preservation.

#### Verify addressed Tuning against the CLAP transport

Use the trace-enabled native-note receiver with the two-note Score audition. Provide its raw CLAP trace, stereo Float32 PCM and the activation frame corresponding to the beginning of the capture. The checker compares project frames with callback offsets, binds the host's note IDs at Note On, and verifies Tuning in semitones and the two independent note gates. When you provide a separately reopened capture, both passes must meet the same event and PCM checks. The host may assign different native IDs after reopening.

```sh
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning.ostf TRACE.json AUDIO.f32le --bend-range 6 --trace-origin FRAME
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning.ostf FIRST.json FIRST.f32le --bend-range 6 --trace-origin FIRST_FRAME --reopen REOPEN.json REOPEN.f32le --reopen-origin REOPEN_FRAME
```

The standalone reference host supplies a positive trace and is useful for checking the measurement setup. Claims about a DAW's own note-expression editor require a capture from that DAW after editing, saving and reopening its own project.

For the finite repeat fixture, pass the performance plan ID when preparing and verifying. The reference uses the resolved Visit order, integrates the written tempo within each source range, then rounds the accumulated time to an audio frame. Each occurrence of a written note has its own native ID. The fixture supports fixed Visits with one explicit source range each and refuses truncated gates.

```sh
python examples/sdk/prepare-vst3-score-tuning.py examples/sdk/stacked-tuning-repeat.ostf SCHEDULE.bin --bend-range 6 --performance-plan repeat
CLAP_HOST NATIVE_NOTE_CLAP --sine-native-score-tuning SCHEDULE.bin > OUTPUT.json
python -c "import json,struct; pcm=json.load(open('OUTPUT.json', encoding='utf-8-sig'))['pcm']; open('AUDIO.f32le','xb').write(struct.pack('<%sf' % len(pcm), *pcm))"
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning-repeat.ostf TRACE.json AUDIO.f32le --bend-range 6 --performance-plan repeat
```

The second Visit begins at frame 6600. Its Tuning reaches the new occurrence at frames 10200, 10800 and 11120. The reference compares both block partitions and measures all four note releases. A trace aimed at the first Visit's old note ID is refused with the second Visit and Performance Tick in the diagnostic.

The same finite-Visit schedule can be saved as reference adapter state in two DAWs. Include `"performancePlanId": "repeat"` in the paired capture settings. Offline replay checks the stored schedule, the VST3 events and the PCM before and after reopening each DAW project. The direct CLAP comparison then checks the same PCM and four NOTE_END events against the saved pair.

```sh
python examples/sdk/replay-vst3-score-tuning.py PAIR --pair
python examples/sdk/check-clap-score-tuning.py PAIR --verify CLAP_CAPTURE
```

The acceptance ZIP can carry the paired captures, direct CLAP comparison, replay scripts and the published Python wheel. Packaging checks the wheel against its release receipt and replays the evidence offline before writing the archive. The included README gives the commands for a clean Python environment.

```sh
python tools/package_tuning_acceptance.py PAIR CLAP_CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Tuning-Acceptance.zip
```

### Measure heap and I/O in the VST3 reference callback

Enable the process test with a Debug installation of Portable DSP and build the VST3 module and reference host with the same shared MSVC Debug CRT. The test requires observable allocations and frees from the module and a synchronous calibration read. It checks the instrument's PCM through repeated overlapping-note sequences and measures only the VST3 processing call.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build-vst3-debug -DCMAKE_PREFIX_PATH=PORTABLE_DSP_DEBUG_INSTALL -DVST3_SDK_ROOT=VST3_HEADERS_ROOT -DPORTABLE_DSP_VST3_PROCESS_CHECK=ON
cmake --build build-vst3-debug --config Debug
ctest --test-dir build-vst3-debug -C Debug --output-on-failure
```

The Windows x64 reference host observed zero shared-CRT allocations, frees and process I/O in 1,586 calls. It exercised 48 kHz with 257-frame blocks in offline mode and 44.1 kHz with 509-frame blocks in realtime mode. The controls detected five allocations, five frees and one synchronous read. This probe covers the reference host and shared CRT. Device-driven scheduling, kernel waits and other allocators require their own evidence.

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json
```

```json
{
  "format": "OSTF-DAWSavedStackedNotes-1",
  "hostBuild": "Receiver version, OS and architecture",
  "projectIdentity": {"sha256": "PROJECT_SHA256", "byteLength": 10000},
  "sampleRateHz": 48000,
  "exports": {
    "stacked": {"sha256": "STACKED_SHA256", "byteLength": 192116},
    "reopened": {"sha256": "REOPENED_SHA256", "byteLength": 192116}
  },
  "notes": [
    {"pitch": 69, "channel": 0, "startFrame": 0, "endFrame": 4800, "instanceId": "voice", "noteId": "a"},
    {"pitch": 69, "channel": 1, "startFrame": 2400, "endFrame": 7200, "instanceId": "voice", "noteId": "b"}
  ]
}
```

The Windows x64 receiver ended both voices at the earlier note's release, including when the two notes were assigned different MIDI channels. The reopened project and a process-scoped WASAPI capture reproduced the same early release exactly. The separate-instance control passed with maximum absolute error 7.46 × 10⁻⁹ and reopened sample equality. A native preset at gain 0.5 was saved, changed to 0.75 and recalled. The recalled state bytes and reopened waveform matched the saved preset. Single-instance note identity still needs independent receiver evidence.

For the first note only, send native CLAP Volume at frame 3600 with a linear ratio of 32 divided by 127. The sine preview applies it immediately and carries it through the release. Export the expression both before and after saving and reopening. The checker compares each export against the two solo waveforms, scaling only the first one from the specified frame. It detects a lost event, a change to both voices, or a change to the wrong note. Applications choose how to translate score pressure into a gain change for a particular instrument.

```sh
python examples/sdk/tools-editing/render_stacked_note_reference.py DSP_LIBRARY REFERENCE
python examples/sdk/tools-editing/check_stacked_note_daw.py REFERENCE/first.wav REFERENCE/second.wav REFERENCE/stacked.wav REFERENCE/stacked-block509.wav --first-off 4800 --second-off 7200 --release 480 --expression-wavs REFERENCE/expressed.wav REFERENCE/expressed-block509.wav --expression-frame 3600 --expression-ratio 0.25196850393700787
```

The reference generator calls the existing C ABI with 257- and 509-frame blocks. On Windows the two expression exports were sample-identical and matched the expected gain within 7.46 × 10⁻⁹. These files establish the offline comparison. They do not record a DAW save or reload. [WAV reference generator](../../../../examples/sdk/tools-editing/render_stacked_note_reference.py)

### Replay AUv3 gain automation at a tempo boundary

The offline AUv3 reference exercise retains the saved OSTFP, the probe identity and mono Float32 output from two fresh processes at 48 kHz. It reads the gain points again from the saved Score and Production lane when reopening. The intended changes occur at frames 256, 511, 512 and 768 across two 512-frame blocks. The verifier checks both outputs, including the untouched second instance, and checks gain readback after each block. It also constructs a control from the captured PCM by holding the previous gain for one extra sample. That control must fail at frame 512. This exercises the authored AUv3 gain fixture.

```sh
xcrun clang++ -std=c++17 -fobjc-arc -Wall -Wextra -Werror examples/sdk/tools-editing/au_parameter_tree_probe.mm -framework AudioToolbox -framework AVFoundation -framework Foundation -o AU_PROBE
python examples/sdk/tools-editing/check_au_timed_evidence.py AU_EVIDENCE --capture --probe AU_PROBE
python examples/sdk/tools-editing/check_au_timed_evidence.py AU_EVIDENCE
```

Capture requires macOS. The last command replays the saved evidence offline and can run on other systems with the SDK installed. Provide the compiled probe with the probe option to check its identity as well.

### Check an independent host's sidechain export

The acceptance example exports a stereo program and a mono detector as Float32 WAVs. The source OSTFP identifies the graph and its unity matrix, which duplicates the detector into the two linked compressor channels. Import both WAVs at frame zero, preserve their sample values including detector peaks above unity, and follow the saved graph settings. Export the stereo result for exactly 257 frames, save and reopen the host project, export again, then mute the detector signal while keeping the route and compressor active and export a third time. Use Float32 or packed PCM24 for the exports.

```sh
python examples/sdk/tools-editing/check_prepared_sidechain_host.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY artifacts/sidechain-wave prepare
python examples/sdk/tools-editing/check_prepared_sidechain_host.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY artifacts/sidechain-wave compare ACTIVE.wav REOPENED.wav SILENT_DETECTOR.wav HOST_PROJECT "Host version, OS and architecture"
```

The checker rebuilds the fixture against the bound graph and verifies the exact sample rate and frame count. For each export it reports maximum sample error and the first mismatch above 2⁻²². It hashes the host project as supplied. Host identity and the circumstances of the captures are declared by the operator. This is an offline PCM acceptance example using existing SDK and C ABI entry points.

Each invalid capture or PCM mismatch carries a diagnostic code, capture role, JSON Pointer and cause. A bad capture leaves the results for the other captures available.

### Native processor acceptance

Build the shared library with `PORTABLE_DSP_BUILD_C_API=ON` and pass its path to the runner. The runner checks ABI 1 and the advertised gain, delay and biquad capabilities before preparing a stream. It uses the existing C functions and Python examples, so the same runner can check an earlier ABI 1 binary that advertises these capabilities. [Native replay runner](../../../../sdk/portable-dsp/examples/c-api/check_adoption_native.py)

```sh
python sdk/portable-dsp/examples/c-api/check_adoption_native.py PATH_TO_SHARED_LIBRARY examples/sdk/adoption-vectors.json
```

At 44.1 and 48 kHz, the runner compares exact Float32 bytes for whole, uneven and single-frame blocks. The fixture identifies the two negative zeros produced by native gain inversion. It repeats from reset and checks that an oversized block leaves the caller buffer and subsequent output intact. The delay uses a fixed frame count and the biquad uses fixed coefficients. The report records the library digest and execution environment. This replay covers PCM at the native processor boundary. OSTFP validation and latency metadata are checked by the graph runners above.

A separate WASAPI replay derives two budgets from QPC observations. DSP time is compared with the duration of the submitted frames at the client sample rate. The queue estimate subtracts time from the start of the padding query through buffer submission from the duration of the queued frames. It reports an empty queue separately and identifies queue warnings that occurred with no DSP overrun. These measurements use silent submission, with the generated PCM checked before submission. Device underrun and audible continuity require separate evidence.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL OBSERVATION_JSON
```

To compare timing with PCM continuity from the same run, capture the 48 kHz stereo marker and replay its report with the captured Float32 file. Repeat in a separate directory with the stall control. The baseline checks all 96,000 marker frames and both guards. The control checks that a deliberate submission stall produces a sample difference near the stalled block and records the hardware clock samples around that difference. Process loopback measures the Windows audio mix of the probe. Physical device output requires a separate capture.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL MARKER_DIR --sample-rate 48000 --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL CONTROL_DIR --sample-rate 48000 --observe-device-clock --stall-control
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL MARKER_DIR/report.json --marker-pcm MARKER_DIR/capture.f32le
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL CONTROL_DIR/report.json --marker-pcm CONTROL_DIR/capture.f32le
```

The optional acceptance archive includes both captures, the matching Windows probe and DLL, and the Python replay commands. Replay reads the binary files to verify their hashes and can run on another operating system without opening an audio device. The packager refuses a baseline and control supplied in the wrong order.

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --wasapi-marker-evidence BINARIES_DIR MARKER_DIR CONTROL_DIR
```

For the mono sidechain compressor, select the same fixture for both marker runs. The program is a sequence of stereo pulses. The detector repeats a 127-frame cycle and halves the pulse amplitude in frames 37 through 90 of each cycle. The Python reference checks the position and amplitude of every pulse, including pulses the detector should leave at their original amplitude. Reuse the timing and packaging commands above with the two sidechain capture directories.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL SIDECHAIN_DIR --fixture mono-sidechain-compressor --sample-rate 48000 --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL SIDECHAIN_CONTROL_DIR --fixture mono-sidechain-compressor --sample-rate 48000 --observe-device-clock --stall-control
```

If shared-mode rate conversion changes the captured samples, the exact comparison retains the observations, capture and first difference as refusal evidence. Replay checks the reported difference against the original capture. The optional mismatch input packages this evidence alongside a verified baseline and stall control for the same fixture.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL CONVERTED_DIR --verify-mismatch
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --wasapi-marker-evidence BINARIES_DIR SIDECHAIN_DIR SIDECHAIN_CONTROL_DIR --wasapi-mismatch-evidence CONVERTED_DIR
```

The Windows installed C ABI probe also passed 16 callbacks through a serial gain, biquad and delay chain with an independent stereo PCM reference. At 48 and 96 kHz, both partitions crossed the gain ramp and retained the filter tail. The calibrated shared Debug CRT registered zero allocations and releases, and the process I/O counters had no increments during those callbacks. The count covers the standalone test process. Other allocators, thread waits and DAW scheduling remain outside this measurement.

A separate Windows wait-chain probe sampled the caller thread while the same installed C ABI chain processed 32,768 consecutive blocks per run. Each of five repeated runs detected the known mutex and its owner during calibration. The 115 active snapshots reported no waits or unknown states, and every run matched the expected final PCM. The background observer samples supported wait chains. Its results cover the sampled instants and do not establish device deadlines or the absence of short or unsupported waits.

The acceptance ZIP can replay this Windows capture from the observed output lines. Staging verifies the original CTest log, injected-wait control and DLL against the measurement hashes. It exports the observed lines without machine paths and records the DLL identity. Replay reconstructs the counts, calibration and refusal without running the Windows observer.

```sh
python examples/sdk/check_portable_dsp_wait_chain.py stage STAGED MEASUREMENT_JSON REPEAT_LOG CONTROL_LOG PORTABLE_DSP_C_DLL
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --dsp-wait-chain-evidence STAGED
```

Add `--sidechain` to require the interleaved compressor sidechain capability. A mono detector at amplitude 4 halves the stereo program at a 0 dB threshold and a ratio of 2. The runner compares both partitions and refuses aliased detector and program buffers before the valid render. [Compressor port and parameter contract](../sdk/portable-dsp/README.md#c-abi-compressor-sidechain)

Build with `PORTABLE_DSP_BUILD_TESTS=ON` to run the separate prepared-processor heap test. Its allocation counter covers the in-process C++ test workload. A real-time host check also needs callback timing, I/O and continuous playback observations in the host.

```sh
ctest --test-dir BUILD_DIRECTORY -C Release -R "^portable_dsp_prepared_heap$" --output-on-failure
```

Use the CLAP reference adapter to save an OSTFP and reopen it in a separate process. Its receipt checks the restored settings, route and PCM. The callback benchmark records calls that exceed the block period. Report this count separately from PCM agreement and record the configured rate, block size and host build. [CLAP save, reopen and timing procedures](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

At 48 kHz the Windows x64 CLAP reference host checked exact Float32 output against direct DSP for 20,000 measured callbacks per path and block size. With 64-frame blocks, 4 CLAP calls and 6 direct calls exceeded the block period. With 1024-frame blocks, neither path exceeded it in the observed run. The benchmark ran on a caller thread without an audio device.

### Observe a Windows audio endpoint

Build the optional WASAPI example against the installed Portable DSP C ABI using MSVC and the Windows SDK. The probe prepares a gain, a two-tap averaging filter and a three-frame delay before starting the stream. It checks the calculated samples for each endpoint buffer and submits the buffer with the silent flag, so the probe produces no audible test tone.

The CLAP example runs the same fixed graph with stereo Float32 ports. Each channel passes through gain 0.5, a two-tap average, and a three-frame delay. An impulse of 0.5 produces 0.125 at frames 3 and 4. The effect declares a four-frame tail, and its three-frame shift is part of the signal. Reset clears the filter and delay history. Activation allocates the working buffers for up to 65,536 frames. There are no adjustable parameters or project-format dependencies.

After configuring the [CLAP example build](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect), build and test the graph. The reference host checks the same impulse at 44.1 and 48 kHz with a full block and with split in-place blocks. If the independent validator was configured, the same CTest selection runs it as well.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_basic_graph_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_basic_graph --output-on-failure
```

For a receiving DAW, place the module on a stereo track, render an impulse with and without it, then compare the wet output at the same rate and timeline position. Use a capture of the receiving DAW's audio process to verify playback PCM. Record callback timing, allocation and blocking I/O separately. [CLAP graph source](../../../../sdk/portable-dsp/examples/clap/basic_graph_plugin.cpp)

When a fresh host pair is checked with the zero-callback-activity policy, the refusal includes the location of the first observed callback window and its recorded counters. Process-wide I/O counters locate activity in time. They do not identify which thread caused it.

### Measure the CLAP callback on a Windows endpoint

Set the WASAPI example flags and point both builds to the same CLAP headers. The reference host opens a stereo endpoint and submits silence while checking the calculated PCM. It measures only the interval around the CLAP process call. Buffer filling, output copying and WASAPI submission have their own scope.

```sh
cmake -S sdk/portable-dsp/examples/c-api -B WASAPI_BUILD -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_BUILD_WASAPI_EXAMPLE=ON -DPORTABLE_DSP_WASAPI_CLAP=ON -DCLAP_INCLUDE_DIR=CLAP_HEADERS
cmake --build WASAPI_BUILD --config Release --target portable_dsp_c_wasapi
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE GRAPH_CLAP REPORT.json --fixture clap-gain-filter-delay --sample-rate 48000 --blocks 300 --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE GRAPH_CLAP REPORT.json --verify
```

Build the DSP library, CLAP module and WASAPI probe with the shared MSVC Debug CRT to add the heap observation. The control observes allocation and free during module activation and deactivation. The I/O control reads one byte from the module before streaming. Windows process I/O counters measure activity during the callback windows. Thread wait attribution needs a separate trace.

#### Measure the CLAP sidechain with the same endpoint probe

Load the sidechain preview with one stereo program port and a separate mono detector port. The host feeds bursts and silence to the detector and checks it stays unchanged. It measures the CLAP call, then compares the stereo samples with the installed C ABI compressor at the same threshold, ratio and release. The receipt identifies the probe, CLAP module and C ABI reference library by hash.

```sh
WASAPI_EXE --clap-sidechain SIDECHAIN_CLAP --self-test
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE SIDECHAIN_CLAP REPORT.json --fixture clap-mono-sidechain-compressor --reference-library DSP_DLL --sample-rate 48000 --blocks 300 --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE SIDECHAIN_CLAP REPORT.json --reference-library DSP_DLL --verify
```

```sh
cmake -S sdk/portable-dsp/examples/c-api -B wasapi-build -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_BUILD_WASAPI_EXAMPLE=ON
cmake --build wasapi-build --config Release --target portable_dsp_c_wasapi
ctest --test-dir wasapi-build -C Release -R portable_dsp_c_wasapi_samples --output-on-failure
wasapi-build/Release/portable_dsp_c_wasapi.exe --blocks 3000
```

The sidechain mode runs a linked compressor. Its independent mono detector repeats a 127-frame pattern, with a high section from frame 37 through 90. The threshold is 0 dBFS and the ratio is 2:1, with instantaneous attack and release. The high section halves the program amplitude on every channel. The probe checks the output and the read-only detector before each silent submission. Run the two device-free sample tests with the pattern below.

```sh
ctest --test-dir wasapi-build -C Release -R 'portable_dsp_c_wasapi_.*samples' --output-on-failure
wasapi-build/Release/portable_dsp_c_wasapi.exe --sidechain --blocks 3000
```

The JSON report retains the endpoint rate, buffer size and reported timing, the audio clock advance, submitted frames, the longest gap between render events and processing-block times. Zero padding is a queue observation. The processing timer covers sample preparation and DSP calls. Record the device and driver separately when sharing evidence. The headless sample check runs without an endpoint. A missing endpoint or unsupported mix format returns a report marked unexecuted.

[WASAPI probe source](../../../../sdk/portable-dsp/examples/c-api/wasapi.cpp)

#### Bind CLAP endpoint observations to a saved graph

Supply the probe, CLAP module and C ABI reference library used for the endpoint observation. The preflight checks all three binary identities, the processor, the client rate and the channel count. A passing observation applies to the reference endpoint and leaves independent host qualification pending.

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id GRAPH_ID --processor mono-sidechain-compressor --library DSP_DLL --client-rate 48000 --endpoint-probe PROBE --endpoint-report CLAP_REPORT.json --endpoint-clap-module SIDECHAIN_CLAP --require-rate-preserving-endpoint --require-reference-callback
```

### Verify the loaded WASAPI library and endpoint observation

The Windows reference probe checks the path of the DLL actually loaded in its process, the ABI and the capabilities required by the selected fixture before opening the endpoint. The wrapper records both executable identities and reports whether any DSP block exceeded its own audio duration.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --fixture mono-sidechain-compressor
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --verify
```

Verification rehashes the binaries and reevaluates the retained timing fields. The probe submits silence and checks the prepared PCM before submission. Real-time qualification remains pending for allocation, blocking I/O and an independent host.

Build both the DLL and the WASAPI example with the dynamic MSVC debug CRT to use the optional heap observation. The probe first checks that it can observe a DLL allocation and free when preparing and destroying a delay. The report then counts allocations, reallocations and frees on the render thread during DSP processing. The counts cover this debug CRT path.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_DLL heap-observation.json --fixture mono-sidechain-compressor --observe-heap
```

#### Measure render submission separately from DSP

With QPC tracing enabled, the probe records the render wake, the start of the padding query, submission completion and the queued frames for each submitted block. The observation checker computes the 99th percentile and maximum wake-to-submission times. It counts empty queues separately from cases where the time to submit exceeded the estimated remaining duration of a nonempty queue.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --sample-rate 48000 --blocks 6000 --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --verify
```

The queue estimate includes host work such as sample checking and the WASAPI submission call. The shorter DSP window remains available for processor analysis. The estimate does not identify device underruns and does not establish a real-time guarantee. [WASAPI queue semantics](https://learn.microsoft.com/en-us/windows/win32/coreaudio/rendering-a-stream)

#### Match render warnings to Windows audio engine events

Record the Microsoft-Windows-Audio provider during the same silent endpoint test. Use a new trace session and files. A shell with permission to start the trace is required.

```powershell
$session = 'OSTF-WasapiAudioCheck'
logman create trace $session -p Microsoft-Windows-Audio 0x0600000000000000 0x5 -ct perf -o engine.etl -ets
if ($LASTEXITCODE -ne 0) { throw 'Trace did not start' }
try {
  python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --blocks 1800 --trace-windows
  if ($LASTEXITCODE -ne 0) { throw 'Endpoint check failed' }
} finally {
  logman stop $session -ets
}
tracerpt engine.etl -o engine.xml -of XML -rts
tracerpt engine.etl -summary engine-summary.txt
python sdk/portable-dsp/examples/c-api/check_wasapi_engine_trace.py PROBE DLL submission.json engine.xml engine-summary.txt correlation.json
```

The checker matches the probe process to one audio engine object using client pump events. It checks the raw QPC clock, reported losses and selected event counts in both tracerpt exports. Glitch and drop events from the same object are matched to submission windows. A queue warning can occur without a matching event. The report leaves audible continuity unverified. [tracerpt options](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tracerpt)

#### Compare the process loopback waveform

This optional Windows test emits a low-level two-second marker through the gain, filter and delay. It captures only the probe process through Windows process loopback. Use a stereo 48 kHz shared endpoint. Each channel is compared sample by sample, including short silence guards before and after the marker.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-capture
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-capture --verify
```

The report retains capture frame counts, discontinuity and timestamp flags, render submission timing and binary hashes. The marker observation concerns the captured process mix. The physical output and production DAW callback behavior require separate measurements. The ordinary endpoint probe still submits silence. [Windows application loopback capture](https://learn.microsoft.com/en-us/samples/microsoft/windows-classic-samples/applicationloopbackaudio-sample/)

#### Compare an intentional buffer stall with captured samples

To exercise the detector, run the marker check with `--stall-control` in a new directory. It pauses submission once at block 80 while continuing to drain loopback capture. The check requires an empty queue and a first PCM difference near the planned block boundary. It rejects a difference that began earlier. This is a deliberate test fault.

```powershell
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stall-capture --stall-control
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stall-capture --verify
```

For a same-run comparison, collect the Windows audio trace around the marker command using the preceding trace procedure. Pass the saved marker report and Float32 file to the engine checker. The checker includes the process-linked render and capture objects. It reports the selected engine events separately from the PCM comparison.

```powershell
python sdk/portable-dsp/examples/c-api/check_wasapi_engine_trace.py PROBE DLL stall-capture/report.json engine.xml engine-summary.txt correlation.json --marker-pcm stall-capture/capture.f32le
```

#### Observe hardware position and loopback PCM in one run

The optional hardware position observation records one result from the WASAPI device clock for each submitted render window. The query runs before reading buffer padding and outside the measured DSP call. Each result stores the hardware frame, the QPC timestamp in 100 ns units, and the call status. The verifier checks ordering and compares the timestamp with the render window on the same QPC clock. Failed queries are counted and excluded from the measured position series. The report keeps hardware positions, queue timing and process-loopback PCM separate. [Microsoft device position reference](https://learn.microsoft.com/en-us/windows/win32/api/audioclient/nf-audioclient-iaudioclock2-getdeviceposition)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL position.json --trace-windows --observe-device-clock --sample-rate 48000
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL position.json --verify
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-clock --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stalled-clock --observe-device-clock --stall-control
```

At 48 kHz on Windows x64, the marker run had 250 valid hardware readings and exact process-loopback PCM for 96,000 frames plus the guards. The deliberate submission stall also had 250 valid readings and the hardware position advanced across the stall. The process-loopback PCM differed at marker frame 33,123 despite reporting zero packet discontinuities and timestamp errors. The hardware position describes time on the device. Samples delivered at the physical output require a separate measurement.

With the same option, the marker probe also records the copied frame offset, length, flags, and QPC timestamp of every loopback packet. The checker estimates the QPC time of the first marker pulse, or of the first differing PCM sample in the stall control, using its offset within the packet. It reports the closest measured hardware positions on either side. A missing observation on either side is shown as a null value. The hardware positions bound the estimate in time. The capture sample is still measured at the process loopback tap.

In the 48 kHz stall control, the first differing sample's estimated QPC time fell inside the recorded submission stall. The nearest hardware observations before and after it were at device frames 37,920 and 41,760. The packet carrying the differing sample had no discontinuity or timestamp-error flag. Replaying the saved report reproduced the result, and gaps or missing rows in the packet evidence were refused.

#### Repeat the endpoint check at different client sample rates

The reference host accepts client rates of 44100, 48000 and 96000 Hz. It records the client rate, the engine mix rate and the smallest and largest DSP blocks seen. When the rates differ, WASAPI converts the client stream to the shared engine format. The probe compares prepared PCM before that conversion and times each DSP call against the duration of its actual client block. [WASAPI stream flags](https://learn.microsoft.com/en-us/windows/win32/coreaudio/audclnt-streamflags-xxx-constants)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL client-44100.json --sample-rate 44100
```

#### Observe I/O in the DSP processing window

The optional I/O check samples the Windows process counters immediately before and after each DSP processing window. A synchronous read of the loaded DLL before starting the endpoint checks that the counters can detect a read. The report keeps reads, writes and other operations separate. Windows accounts for the whole process, so a nonzero delta does not identify a calling thread or distinguish synchronous from asynchronous I/O. [Windows process I/O counters](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-io_counters)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL io-observation.json --fixture mono-sidechain-compressor --observe-io
```

#### Match DSP windows to an external Windows trace

Use both observation flags to record QPC intervals for the render thread, plus a known wait and synchronous file read before the audio stream starts. An independent collector must normalize its trace to the same QPC clock and provide the capture bounds, lost-event count and per-thread spans. The checker verifies the executable and DLL identities, requires both positive controls, and counts matching spans that intersect the half-open DSP windows. A zero count describes the supplied trace only. The checker does not capture or decode ETW.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_trace.py PROBE DLL observation.json trace.json
```

```text
format = "OSTF-Windows-QPC-Spans-1"
clock = "windows-qpc"
frequencyHz, startQpc, endQpc, lostEvents
events[] = {kind: "wait" | "file-io", processId, threadId, startQpc, endQpc}
```

Run the device-free acceptance fixture below before using a live trace. It covers wait and file-I/O matches, boundary-only contact, foreign threads, missing controls, dropped events and changed binary identity. The checker reports DSP windows that are too short to resolve as `unresolvedDspWindows` and refuses a capture with no measurable windows.

```sh
python -B sdk/portable-dsp/examples/c-api/test_wasapi_trace.py
```

### Retain independent CLAP validation with sidechain replay

Use the pinned clap-validator executable to capture lifecycle evidence for the same module as the OSTFP sidechain replay. The validator checks the descriptor, audio processing across block sizes and sample rates, reset and reactivation, parameter events and state restoration. Required cases must pass. The receipt stores the validator and module digests, raw results, and reasons for skipped optional tests.

```sh
python examples/sdk/tools-editing/verify_clap_sidechain_distribution.py CLAP_HOST SIDECHAIN_MODULE artifacts/sidechain-evidence --host-build HOST_BUILD --validator CLAP_VALIDATOR
python examples/sdk/tools-editing/clap_validator_evidence.py CLAP_VALIDATOR artifacts/sidechain-evidence/sidechain-replay/reference-binaries/module artifacts/sidechain-evidence/independent-clap-validator --verify
```

The reference replay checks the declared detector route and compares PCM after saving and reopening the OSTFP. The independent validator checks the module lifecycle and its native state. Keep these observations distinct from a production DAW capture and audio-device timing.

On x86-64 the sidechain adapter treats subnormal operands and underflows as zero during its DSP call. With flushing disabled in the calling host, the fixture checks 16 consecutive blocks. It verifies zero output, unchanged program and detector input bytes, and restoration of the caller's floating-point mode. A non-finite detector sample late in a block must leave both output buffers untouched and restore the caller's mode.

The independent validator measures a larger interval that includes audio-thread setup, generation of the input buffers and processing. Its timing status remains a required check. On a warning or failed exit, the Windows CI retains the captured JSON and stderr for diagnosis. A passing receipt requires the original checks to succeed. [Validator timing source](https://github.com/free-audio/clap-validator/blob/152b982/src/tests/plugin_instance/processing.rs#L157-L206)

Use the x86-64 reference host to time only the CLAP processing callback. The host fills the stereo program and mono detector buffers before timing and runs 20,000 blocks per row, reversing the order of normal and subnormal samples in the second pass. The fixture checks PCM and restoration of the floating-point mode. The CSV reports elapsed times and counts of blocks longer than the audio period for this run.

```sh
CLAP_HOST SIDECHAIN_MODULE --sidechain-denormal-benchmark 48000 256
CLAP_HOST SIDECHAIN_MODULE --sidechain-denormal-benchmark 44100 64
```

The native compressor reuses the gain for detector envelopes at or below its existing numerical floor within a block and recalculates it after a curve change. The PCM and caller's floating-point mode remain part of the comparison. In one Windows x64 reference run, subnormal-input median time for 256 frames at 48 kHz went from 13.9 to 6.2 microseconds. The same run still recorded some blocks that exceeded the period. The independent validator remains a separate required check.

The Gain CLAP example uses the same floating-point guard during gain processing. Its host test checks positive and negative subnormal input and verifies that success and error both restore the caller's floating-point flags.

Use Python and JavaScript packages from the same SDK release for the saved graph replay. The JavaScript renderer reports the version loaded by the process that renders the audio, and the replay checks it against the imported Python SDK before accepting either waveform. Native playback reports the C ABI version and the library hash separately.

### Check sidechain WAV exports from another host

Prepare the stereo program and mono detector WAVs from a verified native detector replay. The fixture records the archive, device state, sample rate, exact frame count and compressor settings. The Windows distribution run includes this fixture and a separate reference-host WAV.

Start both WAVs at frame zero in the receiving host. Route the stereo program to the effect's main input and the mono detector to its detector input at unity gain. Export only the processed stereo program over the exact time range, using Float32 or packed PCM24 WAV at the fixture rate. Disable time stretching, normalization and dither.

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py prepare NATIVE_DETECTOR_REPLAY artifacts/daw-wave
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave HOST_EXPORT.wav --host-name HOST --host-build BUILD
```

The checker verifies the input fixture against the original native replay and compares stereo samples in order. The result reports the maximum absolute error and the first differing frame and channel. Sample-rate and frame-count changes are refused. This check covers the exported PCM. Keep the host project and routing record as evidence of how the export was made.

For a save and reopen acceptance test, export the active route, save and close the DAW project, then reopen it and export again. Make a third export with only the detector route disabled. Pass both additional files with the options below. The first two exports must match the processed reference, and the control must match the dry program from the same fixture. The report identifies each WAV and records its first difference independently.

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav
```

The Windows distribution check stages active, reopened and detector-off reference WAVs at both 48 kHz and 44.1 kHz. It verifies that disabling the detector changes only the route flag and the Production document digest in the saved OSTFP.

To check live playback, capture the receiving process as stereo Float32 PCM at the fixture rate. Supply the capture receipt and the frame in the capture that corresponds to fixture frame zero. The checker requires continuous packets, validates the PCM byte count and compares the declared range with the processed reference. Record callback timing and allocation separately.

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --playback-pcm LIVE.f32le --playback-receipt CAPTURE.json --playback-start-frame START
```

#### Verify the saved detector route and imported media

Supply a route declaration from the saved host project in addition to the three exports and process capture. The verifier checks the source archive, device, state and route identities, compares the host's imported stereo program and mono detector samples to the verified prepared inputs, and binds the saved project, executable and processor module by hash. A self-key or wrong detector track is refused before accepting the declaration.

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY DAW_FIXTURE ACTIVE.wav \
  --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav \
  --saved-project NATIVE_PROJECT --routing-record ROUTE.json --playback-pcm LIVE.f32le \
  --playback-receipt CAPTURE.json --playback-start-frame START \
  --bind-route IMPORTED_PROGRAM.wav IMPORTED_DETECTOR.wav HOST_EXE PROCESSOR_MODULE
```

Use the declaration fields below. The identity objects contain the file byte length and SHA-256 in byteLength and sha256. The saved plug-in state uses the same identity shape for the decoded state bytes.

| Field | Recorder supplies |
| --- | --- |
| format | OSTF-Sidechain-DAW-Route-1 |
| source | archive identity, programChannelId, detectorChannelId, routeId, deviceId, portId and pluginId from the verified OSTFP observation |
| savedProject, pluginState | identities of the native saved project and bound processor state |
| binaries, hostMedia | hostExecutable and processorModule file identities; program and detector WAV file identities |
| hostRoute | programTrackId, detectorTrackId, keyFromTrackId and keyToTrackId as host identifier strings, plus keyToPortId |
| hostRoute | enabled true, tapPoint preFader or postFader, detectorGainDb as a finite dB value, detectorTrimDb and keyGainDb both zero, detectorMuted and detectorDirectOutput both false |

The detector WAV contains the signal already resolved from the OSTFP route. This exercise checks the receiving host's additional static fader setting and excludes the detector from the direct mix. A pre-fader tap uses the prepared detector unchanged. A post-fader tap applies the saved fader gain before advancing the reference compressor envelope. The host declaration records the saved native route; the verifier also checks its supplied media and audio.

On a Windows x64 independent DAW, the pre-fader output at −6.0206 dB matched the unity reference exactly. The post-fader output differed from that waveform and matched its own reference within 1.49e-8 full scale over 3000 stereo frames. Both saved sessions reproduced their waveforms after reopening and in process capture. Undo restored the post-fader route and its exact waveform. Flipping the declared tap while keeping the same captures failed the comparison. The detector-off export matched the unchanged dry program exactly.

#### Check saved detector fader automation in offline and live modes

For a receiver with a measured block interpolation rule, add the following object under hostRoute in the bound route declaration. The breakpoints use zero-based audio frames on the same clock as the prepared media. The first point is at frame zero. The host evaluates its dB curve at the first and last frame of each block, then interpolates the corresponding linear amplitudes across that block. The comparator retains one continuous compressor envelope across every resulting detector sample.

```json
{
  "faderAutomation": {
    "interpolation": "linear-amplitude-per-block",
    "blockFrames": {"offline": 1024, "playback": 480},
    "points": [
      {"frame": 0, "gainDb": 0},
      {"frame": 503, "gainDb": 0},
      {"frame": 997, "gainDb": -6.0206},
      {"frame": 1463, "gainDb": -6.0206},
      {"frame": 1753, "gainDb": 0},
      {"frame": 2999, "gainDb": 0}
    ]
  }
}
```

An isolated detector export and process capture matched this model with 1024-frame offline and 480-frame playback partitions in one Windows x64 DAW. These partitions describe the observed interpolation and do not define OSTF automation semantics or establish callback deadlines. Over 3000 stereo frames, the pre-fader result exactly matched the unchanged key and post-fader output matched each mode's reference within 7.46e-9 full scale. Reopen and Undo retained the correct output. Declaring the offline partition for playback failed only the live comparison.

##### Replay a variable callback partition

For a variable partition, each mode may list its block lengths in processing order. Lengths must be positive and cover the compared extent exactly. A single integer still describes a repeating size with a possibly shorter last block. In the command below, the prepared 3000-frame detector fixture feeds the Portable DSP C ABI in blocks of 257, 1, 480, 512, 257, 699, 1 and 793 frames. The fixture builds the detector samples independently from the stated endpoint gains and retains compressor history across calls.

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY DSP_LIBRARY
```

The Windows x64 native run produced byte-identical output when the same detector samples were supplied in one block. Against the automation reference, the variable-block output had a peak absolute error of 7.46e-9. Reversing the block list in the reference, with the same total length, and resetting compressor state at each boundary each failed separately. This is an offline native reference result. An independent host can supply its observed partition for the same comparison.

The distribution workflow runs this check alongside the CLAP sidechain replay on Linux, macOS and Windows. Each capture retains the detector, variable-block output, single-block output, reset control and exact native library bytes. The comparison independently checks the retained PCM and the two failure cases on the receiving platform without loading the captured library. Within one capture, variable and single-block output must match byte for byte. The comparison across platforms uses the documented PCM tolerance.

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY DSP_LIBRARY \
  --output CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY \
  --verify CAPTURE_DIRECTORY
```

Two distinct Windows x64 native builds produced identical variable-block PCM in local replay. The comparison rejected an omitted capture and a Windows capture labeled as Linux. Linux and macOS execution is wired into the workflow and remains to be verified in CI.

##### Compare actual processor spans during DAW playback

Record the project-frame start and length of every processor call, the enclosing host callback start and length, and the measured nanoseconds. The trace object contains sampleRateHz, omitted and spans. Each span is an array of those five integers, in that order. Trim the audio capture to the same project range and supply its origin. The verifier checks adjacency and the parent callback bounds before deriving the automation partition from the observed processor calls.

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block
```

The recorder supplies the association between the named binaries, project and capture. The command records their hashes, measures agreement against the sidechain reference and reports the processor-call timings separately. Use host-callback scope only when each recorded processor call covers its whole parent callback within the compared range.

Add `--require-processor-budget` to check the sum of measured DSP call times against each enclosing host callback's frame period. The report counts complete and partial callbacks separately. A partial callback can establish an overrun when the measured time alone exceeds the entire period. At least one complete callback is required for a pass. This measures the recorded DSP calls. Host processing, device scheduling and blocking waits outside those calls require their own observations.

The Windows x64 replay of two independent hosts passed this check for five complete 480-frame Transit callbacks and two complete 1024-frame REAPER callbacks at 48 kHz. A copied trace with one DSP duration set one nanosecond beyond the parent callback period was refused while its PCM still matched.

Windows x64 live playback at 48 kHz supplied fixed 1024- and 144-frame host callbacks to a test CLAP adapter. The adapter split them into 9 and 30 processor calls across the same 3000-frame interval. Both captures matched within 7.46e-9 full scale. A one-frame shift with the same block lengths was refused. The adapter emitted silence after the capture tap. These observations cover variable processor spans inside host playback; the host callbacks themselves were fixed in each run.

##### Observe heap and I/O in recorded processor spans

The optional trace field `activity` records the observation method and scope, the counts from positive controls, and one row per processor span. Each row contains project-frame start, length, allocations, frees, reads, writes and other I/O operations in that order. The command checks the coordinates and reports activity separately from waveform agreement. Add `--require-no-activity` to require calibrated observation with zero detected events. Existing traces can still be compared without the flag.

On Windows x64, a debug CRT hook watched eligible heap operations on the DSP thread. Windows I/O counters covered the process during the measured spans. Before playback, the controls registered an allocation, a free and a file read. Both runs recorded zero events across their 9 and 30 spans. The captured PCM matched within 7.46e-9 full scale in both runs. These measurements leave other allocators, blocking waits, I/O attribution and whole-host real-time safety unverified.

##### Replay observations from two host applications

Pass the second trace, capture, host executable, module and saved project with the peer option. Both runs use the same fixture, automation, project origin and trace scope. The command recomputes the reference independently for each observed partition. It reports agreement with the references, byte identity between captures and byte identity between modules. Strict activity checking applies to both runs. Keep the inputs and use the saved-report option to detect changes on replay.

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block --require-no-activity \
  --peer PEER_TRACE.json PEER_LIVE.f32le PEER_HOST_EXE PEER_DSP_MODULE PEER_SAVED_PROJECT > comparison.json
# Repeat the command with --verify-report comparison.json and without the output redirection.
```

A second Windows x64 DAW reopened its saved project and played the same detector and program PCM with the same module. The WASAPI process capture was aligned by the first active sample. The callback clock came separately from the host transport. The DAW supplied 480-frame callbacks and the adapter made 15 processor calls. That capture and the 1024-frame host capture both matched their respective references within 7.46e-9 full scale. Their PCM bytes differed. Both runs passed strict activity checking in the measured scope. Identical host executable bytes are refused. Evidence of independent implementations still comes from the identified hosts.

The [scalar C++ reference](../../../../examples/sdk/tools-editing/sidechain_reference.hpp) implements this fixture without linking the Portable DSP SDK. Feed each program frame and the corresponding scaled detector sample to the same reference instance across all blocks. Reset the envelope before a fresh run. The sample uses a fixed 48 kHz clock, a threshold of -18 dBFS, a 4:1 ratio and a release time constant of 2400 frames.

Add the distinct-modules option to require different processor module bytes for the two runs. One Windows x64 host used the scalar reference through the test adapter and the other used the SDK's compressor. Both matched their partition-specific references within 7.46e-9 full scale and passed the scoped activity check. The verifier refused a comparison with the same module supplied twice under this option. Module hashes distinguish binaries. The reference source and build configuration establish which implementation each module used.

##### Retain sidechain playback in the adoption matrix

Keep the passing comparison produced by the two-host command, the automation points, and the three native detector fixture files. Copy each host's trace and trimmed stereo PCM into the matching capture subdirectory. Record the two host names, versions and platforms in the host manifest.

```text
CAPTURES/
  comparison.json
  automation.json
  hosts.json
  source/
    project.ostfp
    observation.json
    output.f32le
  primary/
    trace.json
    live.f32le
  peer/
    trace.json
    live.f32le
```

```json
{
  "primary": {"name": "First host", "version": "1.0", "os": "Windows", "architecture": "AMD64"},
  "peer": {"name": "Second host", "version": "1.0", "os": "Windows", "architecture": "AMD64"}
}
```

Replay resolves the detector from the source OSTFP and recalculates the expected sample and automation gain at each observed processor start. The two runs each compare with their own measured partition. The matrix binds the verification to the SDK version, C ABI version, and the passing native sidechain capability report. Host, processor and project digests come from the original comparison. The retained bundle contains only the data needed to replay it.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --sidechain --sidechain-daw-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

##### Observe the detector at an automation boundary

Use the sidechain detector tap in a reference adapter to record the mono host input and the effective detector input passed to the compressor. Initialize the bounded buffer before playback, record consecutive spans on the audio thread, and write the paired little-endian Float32 samples after processing stops. Supply the file to the callback clock checker with the source-relative frame of an authored automation point. The checker requires that frame to be an observed processor start and shows whether it also starts a host callback. [Detector tap source](../../../../examples/sdk/tools-editing/sidechain_detector_tap.hpp)

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block --detector-tap DETECTOR.f32le --automation-boundary 1024
```

For a two-host comparison, add the peer arguments and a peer detector tap. Place the two tap files in their capture subdirectories as detector.f32le when retaining a comparison in the matrix. At 48 kHz, the SDK compressor and an independent scalar implementation matched the raw and effective detector samples for all 3,000 frames. The authored point at source frame 1,024 fell at the parent callback start in one DAW and at an adapter sub-block start in the other. Both stereo outputs matched their partition-specific references.

Use `--require-callback-budget` to check the full CLAP processing window for every callback that overlaps the fixture. The timed path includes detector gain, the compressor and the in-memory taps. Each window must enclose the recorded processor spans and fit its parent block period. The allocation and process I/O counters still measure the compressor spans. Older captures can replay with their original scope.

At 48 kHz the same Debug CLAP module ran in REAPER 7.86 and Transit 0.7.6. All 22 callbacks of 144 frames and seven callbacks of 480 frames met their periods. Each 3,000-frame stereo capture matched its partition-specific reference. The calibrated compressor-span observations recorded zero Debug CRT allocations or frees and zero process I/O counter increments. Whole-host timing and blocking waits require separate measurements.

For Windows Debug builds that enable the observer, set `OSTF_SIDECHAIN_ACTIVITY_SCOPE=callback` and point `OSTF_SIDECHAIN_ACTIVITY_MODULE` to the loaded module. This mode opens the resource counters around plug-in processing instead of around each compressor call. Verify with `--require-no-callback-activity` and `--require-callback-budget`. The replay preserves the measured scope and the positive calibration counts.

In the full-window repeat at 48 kHz, all 29 measured callbacks met their periods and both outputs matched the PCM references. The calibrated Debug CRT hook recorded zero allocations and frees on the callback thread. The Windows process counters recorded zero increments during the measured windows. Other allocators and blocking waits need separate observations.

Windows callback-scope traces can carry a QPC clock alongside the timing and resource counters. Each clock row contains the project frame, block size, callback thread ID and the start and end QPC ticks. The trace also records the process ID and clock frequency. Replay checks that the clock rows cover the timed callbacks in order. These intervals identify where to look in an independently recorded thread trace.

Normalize an independently collected Windows trace to `OSTF-Windows-QPC-Spans-1`. Supply the capture identifier, `windows-qpc` clock, frequency, half-open capture interval, lost-event count, collected process IDs and collected event kinds. Each wait or file I/O event carries its process ID, thread ID and half-open QPC interval. Preserve the capture's original QPC timestamps when exporting.

Mark the deliberate wait and file I/O control intervals in an `OSTF-Windows-QPC-Controls-1` document using the same capture identifier, clock and frequency. The controls need process and thread IDs and must be outside the measured callbacks. The checker requires both control events, zero lost events and coverage of the callback process and time range.

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

The result counts events that overlap a callback on its recorded thread and lists the affected project frames. The accompanying test fixtures use real callback windows with synthetic external events. A zero count describes the supplied trace and its declared coverage. An external capture is still needed to assess the live path.

For a decoded Windows kernel export, normalize scheduler waits and file reads before running the existing callback checker. Use `OSTF-Windows-Kernel-QPC-Events-1` with the raw QPC frequency, capture bounds, zero recorded losses, and unique thread lifetimes under `threads`. Supply ordered `events` with `qpc`; use `thread-waiting` and `thread-ready` with `threadId`, and `read-start` and `read-complete` with `requestId`. The read start also needs its initiating `threadId`. The end of a scheduler wait is the ready transition. The initiating thread owns the read even when completion executes elsewhere. Provide both positive controls and a complete lifetime for every selected callback. The input is decoded JSON. ETL collection and decoding are separate steps.

```sh
python examples/sdk/tools-editing/normalize_windows_kernel_qpc.py DECODED_KERNEL.json > EXTERNAL.json
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

###### Read an existing Windows ETL on its original QPC clock

The Windows reference decoder reads an existing ETL with the native raw timestamp option. It exports thread ownership, scheduler waiting and ready transitions, and file read request and completion facts. The exported request IDs are local ordinals. Source paths and kernel pointer values are excluded.

```cmd
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_kernel_etl.cpp /Fe:windows-kernel-etl.exe advapi32.lib tdh.lib
windows-kernel-etl.exe CAPTURE.etl > RAW_KERNEL.json
python examples/sdk/tools-editing/normalize_windows_kernel_qpc.py RAW_KERNEL.json --selection SELECTION.json > EXTERNAL.json
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

```json
{
  "format": "OSTF-Windows-Kernel-Selection-1",
  "captureId": "capture-example",
  "startQpc": 1000000,
  "endQpc": 1800000,
  "threads": [
    {"processId": 1200, "threadId": 3400},
    {"processId": 1200, "threadId": 3500}
  ]
}
```

Use the capture ID from the positive controls. Replace the example QPC ticks and process and thread IDs with the measured selection, including the callback threads and the control threads. The adapter checks thread ownership and refuses unfinished intervals, incomplete stream coverage and recorded loss. The existing checker still requires both positive controls and complete coverage of each callback.

A public ETL sample verified raw timestamps and thread ownership decoding on Windows. It lacked the required scheduler and read events and was refused by the selection step. An authored test covers the entire pairing and callback matching path. A live DAW system capture still needs verification.

Build and run the controlled Windows ETW example to check the recording and replay path. The dedicated fixture emits application markers around actual wait and file-read operations. The ETW consumer uses raw QPC timestamps, and replay checks the controls against QPC bounds captured separately by the application. Expect one wait and one read on the callback thread, plus one concurrent read on another thread. The result covers the instrumented fixture. Live DAW qualification requires an independent system trace.

```sh
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_wait_etw_control.cpp /Fe:windows-wait-etw.exe advapi32.lib
python examples/sdk/tools-editing/check_windows_wait_etw_control.py windows-wait-etw.exe --scratch SCRATCH_DIRECTORY
```

###### Capture the controlled callback with Windows kernel events

The Windows acceptance harness records one test callback and a separate worker using a short WPR profile. It checks independently recorded scheduler and file events against the application markers. Run it from a Windows account authorized to record system performance.

```cmd
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_wait_etw_control.cpp /Fe:windows-wait-etw.exe advapi32.lib
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_kernel_etl.cpp /Fe:windows-kernel-etl.exe advapi32.lib tdh.lib
python examples/sdk/tools-editing/check_windows_kernel_callback.py windows-wait-etw.exe windows-kernel-etl.exe --scratch SCRATCH_DIRECTORY
```

The hosted Windows capture retained 5,913 decoded facts with zero recorded loss. Two waits and one read overlapped the test callback on its own thread. One wait and one read were concurrent on another thread. This fixture measures the controlled callback. A live DAW and continuous real-time safety remain to be verified.

[Controlled kernel evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49966961983) · [Measured replay fixture](../../../../examples/sdk/fixtures/windows-kernel-callback-control.json)

##### Run the sidechain fixture continuously

Prepare consecutive copies of the verified stereo program and mono detector. The adapter allows up to 32 copies at 48 kHz. Set the same count in `OSTF_SIDECHAIN_REPEAT_COUNT`, place both WAVs at project frame 4,096 and route the detector to the sidechain input. The compressor keeps its state across copies. Replay rebuilds the repeated input and checks continuity across the full capture.

```sh
python examples/sdk/tools-editing/prepare_sustained_sidechain.py NATIVE_DETECTOR_REPLAY INPUTS --repeats 32
```

The two Windows DAWs each rendered 96,000 frames with the same CLAP module. All 668 REAPER callbacks and 201 Transit callbacks met their periods, and both outputs matched their partition-specific PCM references. The Transit process counter recorded four other I/O operations during the windows, so the strict zero-activity check refused that capture. The process counter leaves the originating thread and blocking behavior undetermined.

To include the sustained run in the SDK adoption matrix, add the direct checker output from the strict resource run as strict-activity.json beside comparison.json. Use the same timing, PCM and detector options in both runs. The matrix recomputes the strict resource outcome from the retained callback counters. A passing sustained replay can retain a recorded resource refusal.

The Windows Debug sidechain fixture can sample wait chains on an observer thread. Enable it with OSTF_SIDECHAIN_WAIT_SAMPLES in addition to whole-callback activity tracing. The fixture first verifies that the observer detects a real mutex wait. Replay attributes a sample only when the whole query fits inside a callback QPC window on the same thread. An empty or inconclusive observation cannot qualify the callback as wait-free. Wait Chain Traversal covers only the synchronization objects supported by Windows.

[Microsoft Wait Chain Traversal](https://learn.microsoft.com/en-us/windows/win32/debug/wait-chain-traversal)

A sustained replay can also verify a saved Portable DSP compressor graph. Supply the graph project separately and identify the graph. Replay checks that its base program, detector and plug-in state match the measured source. It uses each host's measured effective detector after fader automation. With a supplied C ABI library, replay also renders through the observed processor partition without resetting between blocks. This compares the saved graph and C ABI with the recorded insertion output. The live callback resource result remains separate.

```sh
python examples/sdk/replay-sidechain-daw-captures.py CAPTURES NATIVE_REPORT.json --sustained --saved-graph GRAPH.ostfp GRAPH_ID --native-library LIBRARY --retain RELOCATED
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --sidechain \
  --sidechain-sustained-evidence CAPTURES --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

##### Check the sustained evidence when opening its source OSTFP

When opening the graph-bearing OSTFP, the Python and JavaScript receiving examples can require the selected graph to match the sustained recordings. The receiver checks the saved compressor, the projected program and detector, and the recorded plug-in state for that project. A changed parameter returns its location in the DSP document. Matching the recordings leaves the receiving host's real-time capability pending. The stricter resource policy can refuse real-time use while allowing the project to be read.

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --sustained-sidechain-graph GRAPH_ID --require-sustained-sidechain replay
node examples/sdk/read-ostfp-preflight.mjs PROJECT.ostfp --sustained-sidechain-capture CAPTURES --sustained-sidechain-native-report NATIVE_REPORT.json --sustained-sidechain-graph GRAPH_ID --python PYTHON_EXE --require-sustained-sidechain replay
```

The receiving example replays the recorded DSP projection for the exact source archive. With the replay policy, the evidence satisfies the PCM and callback-period check and the receiving host still needs its own live verification. The zero-activity policy also checks recorded resource activity. A refusal under that policy blocks the real-time operation and preserves the package reading and offline assessment.

```sh
python examples/sdk/read-ostfp-preflight.py SOURCE.ostfp \
  --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --require-sustained-sidechain replay
python examples/sdk/read-ostfp-preflight.py SOURCE.ostfp \
  --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --require-sustained-sidechain zero-callback-activity
```

If edition reading is blocked, the Python and JavaScript receiving examples leave the supplied capture and native report unopened. They return `sustainedSidechainReplay.status = not-checked` with reason `edition-unreadable`. A required replay is blocked at `/operations/read` and identifies the selected graph when one is provided. Original archive preservation and any independently verified Score overview remain available.

The JavaScript example reads the OSTFP and applies the receiving policy in Node.js. It calls the same local Python verifier to replay PCM, timing and resource evidence. Pass the path to a trusted Python installation with the OSTF SDK available. The strict policy uses the same command with zero-callback-activity in place of replay.

```sh
node examples/sdk/read-ostfp-preflight.mjs SOURCE.ostfp \
  --sustained-sidechain-capture CAPTURES --sustained-sidechain-native-report NATIVE_REPORT.json \
  --python PYTHON_EXE --require-sustained-sidechain replay
```

##### Build the detector adapter from source

Point the builds at the CLAP headers and, for the SDK variant, the installed Portable DSP CMake package. Each build produces ostf_sidechain_detector_clap.clap. Load one variant per DAW instance because they share the reference plug-in ID. The scalar variant uses the separate arithmetic implementation and can be built with just the adapter sources, its two helper headers, and the CLAP headers.

```sh
cmake -S examples/sdk/tools-editing/sidechain-detector-clap -B build/detector-sdk \
  -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL
cmake --build build/detector-sdk
cmake -S examples/sdk/tools-editing/sidechain-detector-clap -B build/detector-scalar \
  -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DOSTF_SIDECHAIN_SCALAR_REFERENCE=ON
cmake --build build/detector-scalar
```

Use the program and detector WAVs from the sidechain distribution replay's daw-wave-fixture folder. Place both at project frame 4,096 with unity gain and fades disabled. Send the stereo program to the main input and the mono detector to the sidechain input of OSTF Test Sidechain Partition. Start playback before the fixture at 48 kHz. Set the environment variables below to fresh paths before starting the host. The adapter writes the capture after deactivation. Use the supplied automation.json as the points file and the replay's sidechain-host-run/native-regions-gain folder as the saved OSTFP source.

```text
OSTF_SIDECHAIN_WITNESS=TRACE.json
OSTF_SIDECHAIN_DETECTOR_TAP=DETECTOR.f32le
OSTF_SIDECHAIN_OUTPUT_TAP=LIVE.f32le
```

For calibrated processor-span counters, build with OSTF_SIDECHAIN_WINDOWS_OBSERVATION enabled and the shared MSVC Debug CRT. Set OSTF_SIDECHAIN_ACTIVITY_MODULE to the actual module path and use one fixture instance in each test process. Processor output capture is taken at the plug-in pins. Separate downstream recording in both Windows hosts matched these captured bytes and independently checked their routing.

##### Check that compression state survives processor boundaries

Add the compare-reset-model option to compare the capture with a second reference that resets the envelope immediately before each processor span after the first. The detector automation, inputs and frame partition remain the same. The report gives the reset positions in project frames and the waveform comparison against the reset model. The exit status still requires agreement with the continuous-state reference. A match with the reset model helps diagnose state loss in this fixture.

The scalar adapter was played twice in the same Windows x64 host with the same module. Both traces contained 15 processor spans. The normal run matched the continuous reference within 7.46e-9 full scale. In the run that deliberately reset the envelope, the first difference exceeded tolerance at project frame 4800 and the maximum error was 0.08818 full scale. That capture matched the reset model within 1.50e-8 full scale and failed the continuous-state check.

##### Reconstruct compression state before a seek

Use the seek-frame and history-trace options together. Provide a full-playback history trace, retain the fixture origin and supply a capture and trace starting at the seek frame. For a target inside a history span, evaluate the original gain ramp through the target and keep only the samples before it. From the target onward, use the spans observed after seeking to calculate the gains. The verifier also compares against a fresh envelope. Waveform differences use offsets from the first captured frame.

The test adapter prepared the state during activation by replaying 704 scaled detector samples. It loaded that state at project frame 4800, with no file access in the measured DSP calls. In a Windows x64 WASAPI host the following 2296 stereo frames were byte-identical to the corresponding uninterrupted capture. A second run of the same module started with an empty envelope and failed at the first sample, with maximum error 0.025585 full scale. The restored and empty-envelope outcomes used the same 11 observed spans.

At frame 4750, the target fell inside the original span from 4354 through 4799. Preserving the gain ramp of that span before the cut yielded a maximum error of 7.46e-9 across the 2346 captured frames. Recomputing the historical ramp with the shortened span failed at the first sample with maximum error 0.000193. The correct capture differed from the uninterrupted capture because the post-seek blocks had different ramp boundaries.

##### Verify seek history in the native distribution test

The distribution replay tests the native C ABI with a source-relative seek at frame 654. It retains the rendered suffix, the shortened-ramp control and the empty-envelope control along with the exact library bytes. The expected waveform uses the original gain ramp before the seek and the split partition afterward. The cross-platform comparison requires all three captures, verifies the failure controls and compares the restored PCM across the platform exports.

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py FIXTURE NATIVE_LIBRARY --output CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py FIXTURE --verify CAPTURE_DIRECTORY
```

On Windows x64, the Release and Debug libraries produced byte-identical seek output and controls. The restored output agreed with the reference within 7.46e-9 full scale. The shortened ramp and empty envelope both failed from the first sample. The distribution jobs are configured for Windows, Linux and macOS. Linux and macOS execution remains to be verified.

For Undo, detach the detector and confirm the dry control first. Undo the route edit, check that the detector track and tap are restored in the native project, then compare another export with the active reference. Route the detector away from the audible mix throughout.

#### Retain the host project and routing record

Add the saved project and a routing record to the three-export check. The report records their byte lengths and SHA-256 digests alongside the WAV results. Keep the original files and rerun the comparison with the saved report to detect changes. Inspect the routing record in the host to confirm the input, detector and output connections. The verifier treats project and routing files as opaque bytes.

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --saved-project PROJECT --routing-record ROUTING.json > comparison.json
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --saved-project PROJECT --routing-record ROUTING.json --verify-report comparison.json
```

A saved mono detector can feed a stereo compressor through an explicit unity duplication matrix. The saved Production channel and the sidechain input both remain mono. Visit selection and clearing preserve the route and the matrix. The reference tests compare the detector and stereo PCM across the repeat, check revision-guarded Save and Undo, and refuse a stereo source wired directly to the mono port.

### Replay the saved Visit detector with the C ABI

Enable the native check in the Production WAV acceptance suite by setting the trusted library path. It reads the compressor settings and unity matrix from each saved OSTFP. The SDK suites compare the detector and wet PCM across the repeated Visit. The native check compares mono and explicitly duplicated stereo detector input with one block, a split at the Visit boundary and an uneven split that crosses the boundary. Each partition starts from reset. The optional report records archive, graph, PCM and library hashes. This test measures offline sample agreement.

```sh
OSTF_VISIT_SIDECHAIN_C_LIBRARY=PATH_TO_SHARED_LIBRARY OSTF_VISIT_SIDECHAIN_REPORT=NEW_REPORT.json python -I tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

The eight-frame compressor release case silences only the detector on the repeated Visit. The program continues with attenuation carried from the previous Visit and returns to unity as the detector envelope decays. An explicit reset at frame 55 produces unity gain from the first repeated frame. Both comparisons are within the input interval, with no requested post-input tail.

Set the optional WAV bundle directory to retain the checked OSTFP, the resolved mono detector and the stereo program as WAV files, and the two reference outputs. The bundle contains the exact resolved Float64 detector used to regenerate the references. A receiving host can import the WAV inputs at frame zero, apply the saved settings, and export 110 stereo frames at 48 kHz as Float32 or packed PCM24. Capture continuous processing, reopen the saved host project and capture it again, then repeat with one explicit compressor reset just before frame 55.

```sh
OSTF_VISIT_SIDECHAIN_WAV_BUNDLE=artifacts/visit-wave python -I tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
python examples/sdk/tools-editing/check_visit_sidechain_wave.py artifacts/visit-wave CONTINUOUS.wav REOPENED.wav RESET_AT_VISIT.wav HOST_PROJECT "Host version, OS and architecture"
```

The checker regenerates the reference from the bundled archive and resolved detector, checks the bundle hashes, and compares the three exports separately. The saved host project and claimed host build identify the submission. Supply captures generated by the receiving host for an interoperability result.

The WAV references are computed from the actual Float32 input samples. The fixture records the resulting maximum output difference from the shared suite's Float64 detector replay.

### Share a saved detector between VST3 and CLAP

This Windows example opens one OSTFP with separate native reference hosts. The same mono WAV feeds the VST3 mono gain fixture and the CLAP stereo compressor through their respective detector ports. Each output is checked against its own expected signal.

```sh
python examples/sdk/tools-editing/check_shared_sidechain_hosts.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE artifacts/shared-sidechain
node examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs artifacts/shared-sidechain
```

The acceptance check edits the VST3 detector gain only, rejects a mismatched device ID, and reopens the original archive to verify byte-identical recovery of both PCM captures. It uses the SDK 1.0.0 package inspection and scoped sidechain gain API. Production DAW routing and device timing still need separate measurements.

The optional WAV export writes the receiver inputs and reference outputs. The VST3 fixture uses a mono program and the CLAP fixture uses a stereo program. Both receive the same mono detector WAV. The manifest records the archive, device state, port and WAV identities. Import the program and detector at frame zero, route the detector away from the main mix, and compare each render with its corresponding reference WAV.

An adapter that receives a raw Windows COM-order TUID can convert its first three fields to the canonical VST3 class ID before matching it with OSTFP. Apply that conversion only when the host reports this byte order. The VST3 binding checker verifies the supplied raw value against the class loaded from the same module.

The VST3 reference fixture starts with mono program input and output. It also accepts a stereo program with stereo output when the host negotiates that layout. The auxiliary detector input stays mono in both layouts. To compare a mono program in a host that renders stereo, keep the program on the left at unity, leave the right silent, and verify both channels. Save the native preset and project, change the gain, then recall the preset and reopen the project with the detector route intact.

```sh
python examples/sdk/tools-editing/check_shared_sidechain_hosts.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE OUTPUT --daw-waves
python examples/sdk/tools-editing/check_vst3_sidechain_binding.py VST3_HOST VST3_MODULE VST3_GAIN_MODULE --windows-tuid RAW_WINDOWS_TUID
```

#### Retain sidechain evidence by plug-in format

Store the shared CLAP and VST3 capture directory under shared, and the AU reference capture under au. The shared directory includes the original, edited and restored archives, both PCM streams for each archive, and report.json. The AU directory contains project.ostfp, observation.json and capture.f32le from the reference capture.

```sh
python examples/sdk/replay-sidechain-format-evidence.py CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --sidechain-format-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The report puts the port ID, channel count, binding refusals, saved-state identity and output under each plug-in format. The Windows CLAP and VST3 reference hosts processed the same 512-frame detector. Their reference outputs have different channel counts and signal processing. The scoped VST3 gain change left CLAP unchanged, and reopening the original restored both. The separate AU fixture rechecks its four-frame capture and saved route. These receipts cover reference processing and asset resolution. The next example reuses both captures to build one three-format project.

#### Share one detector between CLAP, VST3 and AU

Build an OSTFP with one mono detector WAV, three routes and one program WAV per device. The Python example reads the saved state from the capture directories above and produces four archives: the original, an edit to the VST3 detector gain, a separate edit to the AU detector gain, and the original restored byte for byte. Each edit halves the detector amplitude on its own route. The JavaScript example reopens the archives and checks the binding refusals, unaffected members, scoped production changes, and output computed from the saved WAVs.

```sh
python examples/sdk/tools-editing/check_three_format_sidechain.py SHARED_CAPTURE AU_CAPTURE OUTPUT
node examples/sdk/tools-editing/check-three-format-sidechain.mjs OUTPUT
python examples/sdk/check-sdk-adoption.py MATRIX --combined-sidechain-evidence OUTPUT
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Add `--clap HOST MODULE` and `--vst3 HOST MODULE` for fresh captures with the reference hosts from the preceding example. On macOS, `--au-probe HOST` uses the AU probe from the separate capture example. With no native option for a format, the report omits its native output. This milestone captured CLAP and VST3 on Windows x64. The AU values match the earlier macOS capture sample for sample, treating positive and negative zero as equal. Fresh AU execution on the combined project and independent DAW callback timing are separate checks.

The matrix retains the original AU observation, its project and PCM, and the separate outputs from the combined project. It records the capture OS, architecture and native binary digests. Move the matrix directory and run verification again to check the archived inputs, manifests and PCM without loading a plug-in. The combined and separate capture checks can be included in the same matrix. A passing replay covers the evidence supplied for that run. Use the native format list to see which formats the capture actually ran.

The macOS reference run saves its four OSTFPs. A Windows receiver can reopen those exact archives with its own CLAP and VST3 probes. The comparison revalidates both captures, compares each archive and its prior AU evidence byte for byte, and compares the native CLAP samples within an absolute tolerance of 0.0000002. It records exact PCM equality separately. With the Windows/macOS requirement enabled, the check requires native CLAP and VST3 on Windows and native CLAP and AU on macOS.

```sh
python examples/sdk/tools-editing/check_three_format_sidechain.py MAC_CAPTURE WINDOWS_CAPTURE --reopen --clap CLAP_HOST CLAP_MODULE --vst3 VST3_HOST VST3_MODULE
python examples/sdk/replay-sidechain-format-evidence.py MAC_CAPTURE --combined --peer WINDOWS_CAPTURE --windows-macos
```

##### Measure the projected CLAP route in two DAWs

Export a 3,000-frame playback fixture from the shared OSTFP's four-frame CLAP program and detector crops. The export repeats the crops and adds a single 137-frame silent interval to the detector so that a four-frame shift can be detected. Import the WAVs at project frame 4,096 and follow the detector adapter setup above. Use a separate downstream recorder as well as the adapter's processor and detector taps. This exercise imports WAVs into the DAW and measures the reference adapter. The original OSTFP, VST3 and AU continue to use their separate reference-host checks.

```sh
python examples/sdk/tools-editing/check_combined_sidechain_daw.py prepare SOURCE.ostfp BUNDLE
python examples/sdk/tools-editing/check_combined_sidechain_daw.py check SOURCE.ostfp BUNDLE TRACE.json DETECTOR.f32le PROCESSOR.f32le DOWNSTREAM.f32le HOST_EXE MODULE HOST_PROJECT \
  --peer PEER_TRACE.json PEER_DETECTOR.f32le PEER_PROCESSOR.f32le PEER_DOWNSTREAM.f32le PEER_HOST_EXE PEER_MODULE PEER_PROJECT
```

Two Windows x64 DAWs ran the projection at 48 kHz using distinct builds of the adapter. At project frame 5,120, the automation point began a 1,024-frame host callback in one DAW and a processor span inside a 480-frame callback in the other. Each downstream recording matched its processor output byte for byte. Both differed from their respective sample references by at most 0.000000015 full scale.

###### Retain the projected DAW captures in the acceptance matrix

Add the original project.ostfp, the two-host comparison.json and hosts.json to the prepared WAV bundle. Use the same primary and peer metadata as in the earlier DAW callback example. In each host subdirectory, keep trace.json, detector.f32le, processor.f32le and downstream.f32le.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --combined-sidechain-evidence COMBINED_CAPTURE --combined-sidechain-daw-evidence DAW_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Replay requires the exact original OSTFP from the combined format check. It regenerates both WAVs, checks the measured callback boundaries, and compares the raw detector, effective detector, processor output and downstream recording. Host, module and saved project digests identify the submitted evidence. Verification after relocation uses those recorded identities and requires neither host nor plug-in executable files.

##### Open a saved native sidechain directly

The reference receiver opens the OSTFP and uses the SDK to inspect the selected device chain and detector binding, resolve the state and WAV assets, and map native audio regions onto the score clock. Pass the route and the detector port reported by your adapter. Add the CLAP host and module to audition the selected stereo reference compressor. The receiver checks the live port again, restores the exact state, and renders from memory starting at score frame zero.

```sh
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID clap PLUGIN_ID PORT_ID --frames 3000
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID clap PLUGIN_ID PORT_ID --frames 3000 --clap HOST MODULE --output-pcm NEW.f32le
```

This example prepares up to one second of PCM16 native regions at 44.1 or 48 kHz from production.json. It represents a selected-device audition. It has adapters for the CLAP reference compressor, the Windows VST3 reference effect and the macOS AU reference effect. A disabled route contributes silence even if its source is absent. An active route with a missing binding, a mismatched detector port, and a fitted region produce separate diagnostics before audition. The original archive stays byte-identical.

For an OSTFP with a reviewed external plug-in preset, add `--expected-sha256 ARCHIVE_SHA256 --external-preset ASSET_ID LOCAL_FILE` to the audition command. The receiver checks the archive before reading the local file. It checks the declared preset hash and compares the verified bytes with the selected device's bound state before loading the device. The report retains the archive identity and records the preset asset, device, location and digest. A missing or differing preset prevents the audition.

The VST3 adapter negotiates the main and auxiliary buses before processing, checks the saved state by reading it back, and renders up to 8,192 frames through 127-frame blocks. The acceptance example checks 48 kHz mono and 44.1 kHz stereo with a mono detector. It produces the original and detector-gain-edited OSTFPs, the interleaved Float32 output, and a receipt for each run.

```sh
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID vst3 PLUGIN_ID PORT_ID --frames 720 --program-channels 1 --vst3 VST3_HOST VST3_MODULE --output-pcm NEW.f32le
python examples/sdk/tools-editing/check_vst3_archive_receiver.py VST3_HOST VST3_MODULE OUTPUT
```

Add the VST3 reopen check to capture the active main input, auxiliary input and main output, then read back the component state after rendering. The runner opens each saved OSTFP in two separate reference host processes. Replay requires different process IDs and identical bus layouts, saved state bytes and Float32 output. The stereo run also measures three routing controls with the live module. Swapping the main inputs, disconnecting the detector and delaying the detector by one frame each change the output.

```sh
python examples/sdk/tools-editing/check_vst3_archive_receiver.py VST3_HOST VST3_MODULE OUTPUT --reopen
python examples/sdk/replay-direct-sidechain-auditions.py OUTPUT --require-vst3-reopen --retain RELOCATED_EVIDENCE
```

The AU adapter checks mono program, mono detector and mono output at 44.1 and 48 kHz. It reads back the restored property list and records semantic and byte equality separately. It compares the four-frame reference with an earlier native macOS capture and prepares 720-frame original and edited projects at both rates. Adding the macOS probe requests fresh renders with 512-frame and 257-frame blocks and compares the PCM bytes across those partitions. The evidence keeps the prior macOS measurement separate from any newly computed PCM.

The strict two-rate check requires all nine native AU auditions. It verifies both input buses and the output rate, compares the returned property lists with the saved AU state, and reruns the scoped detector-gain edit from the retained original archive. For each rate and edit state it also requires the fixed and alternate block partitions to produce the same archived project and PCM bytes. The macOS workflow records its checkout and the Windows job checks the downloaded evidence against that checkout and its original verification report.

```sh
python examples/sdk/replay-direct-sidechain-auditions.py DIRECT_AU_EVIDENCE --require-au-two-rate-native --source-commit COMMIT
python examples/sdk/check-sdk-adoption.py MATRIX --native-au-two-rate-evidence DIRECT_AU_EVIDENCE --source-commit COMMIT
```

```sh
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE OUTPUT
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE NEW_OUTPUT --probe AU_PROBE
python examples/sdk/replay-direct-sidechain-auditions.py OUTPUT
```

The same AU cases can require an explicitly authorized external preset. The fixture declares the captured binary property list by SHA-256 and keeps the device's bound state in the OSTFP. It checks missing and mismatched bytes before audition. With `--probe`, the macOS reference host restores the approved state and checks the readback property list and PCM at both sample rates. Reauthorize `authorized-preset.plist` separately for each case you replay. The saved state and preset declaration are synthetic acceptance data.

```sh
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE OUTPUT --required-external-preset --probe AU_PROBE
```

###### Replay retained direct auditions

Put each original OSTFP and its receiver output in a case directory. Save the receiver's JSON as receipt.json and its measured PCM as output.f32le. For a preparation-only case, keep the prepared receipt and reference.f32le. AU cases also need the prior verified project.ostfp, observation.json and capture.f32le under au-prior.

```json
{
  "format": "OSTF-Direct-Sidechain-Auditions-1",
  "cases": ["clap-48000", "vst3-stereo", "au-reference"]
}
```

Save the case list as cases.json. Replay reconstructs the port, clock, source crops, state and detector gain from the original OSTFP, then compares the PCM with the fixture's reference. Its output labels retained native captures and computed reference PCM separately. For native captures it retains the recorded environment and binary identities.

```sh
python examples/sdk/replay-direct-sidechain-auditions.py CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --direct-sidechain-audition-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

###### Reconstruct the selected sidechain through native host APIs

An integration can open the OSTFP with the SDK, then stage the selected program, detector and exact plug-in state before editing a host session. The preparation example takes a verified archive digest and a detector port observed by the host. The receipt identifies the two aligned Float32 WAVs, the state bytes and the source route. Read the receipt after preparation completes and verify each file identity before importing.

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE clap PLUGIN PORT --sha256 ARCHIVE_SHA256 --frames 3000 --output PREPARED
```

Import both inputs at the reported frame and rate. Stage the detector with its audible output disconnected, restore the device state and connect the detector only to the selected auxiliary input. Its gain is already applied to the prepared WAV. The host manages the commit and Undo. The source OSTFP remains the complete project.

In a Windows x64 host, this integration created a session through native audio import, plug-in state restore and routing calls. The active, detached, Undo and fresh-process reopen renders each matched the relevant OSTFP-derived PCM reference and the equivalent DAWproject capture. The host's own file-open command rejected the OSTFP. The integration used the SDK to read it. This is an offline reference for the selected route. [Preparation example](../../../../examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py)

The editable restore plan gives the host stable track, device and port identifiers, two staged media inputs, the exact device state and an explicit auxiliary route. Import both inputs at unity on the plan clock. Keep the detector off the main output. Connect only the declared auxiliary route if present. Detector trim and region placement are already reflected in the prepared WAVs. Verify the plan and media against the reviewed OSTFP and the receiving host's observed port before editing the native session.

```sh
python -B examples/sdk/tools-editing/stage_native_sidechain_restore.py SOURCE.ostfp ROUTE PORT_OBSERVATION.json STAGED --sha256 ARCHIVE_SHA256 --frames 3000
python -B examples/sdk/tools-editing/stage_native_sidechain_restore.py SOURCE.ostfp ROUTE PORT_OBSERVATION.json STAGED --sha256 ARCHIVE_SHA256 --frames 3000 --verify
```

When the receiving host reports an unavailable native device or auxiliary port, it can stage a retained render for the isolated sidechain window. The reviewer uses the render subjects returned by the example to bind the source OSTFP, route plan, both input WAVs, native state and frame window, then adds the approved render WAV identity. Supply the review digest independently. The receiver checks those identities and the WAV layout and length before writing a package with a single playback source. It keeps the exact original OSTFP and the native inputs together so that a capable host can restore them later. This example uses a pinned review alongside the original OSTFP.

```sh
python -B examples/sdk/tools-editing/stage_native_sidechain_fallback.py SOURCE.ostfp PORT_OBSERVATION.json REVIEW.json RETAINED.wav STAGED --route ROUTE --sha256 ARCHIVE_SHA256 --review-sha256 REVIEW_SHA256 --unavailable device-unavailable --frames 3000
```

Before switching back to a native route, audition it in isolation. The resume reviewer checks the saved restore bundle, the observed port, the device state read back from the host and the audition against the retained audio. The approval binds the exact prepared project bytes. The host can apply the switch as one undoable edit when that prepared project is still current. Until the host commits, the retained source remains selected. The reviewed window is an offline comparison of the selected route.

```sh
python -B examples/sdk/tools-editing/review_native_sidechain_resume.py STAGED PORT_OBSERVATION.json NATIVE_OBSERVATION.json PREPARED_PROJECT STATE_READBACK.bin NATIVE_AUDITION.wav --sha256 ARCHIVE_SHA256 --review-sha256 REVIEW_SHA256
```

A running transport can use the approved audition at an exact frame boundary. The control-side example checks the auditioned project, playback generation and readiness frame. The audio selector receives already aligned native and retained stereo inputs and selects the native pair on the requested frame only when readiness was published earlier for the current generation. REAPER fed both inputs continuously during one tested forward pass. Its 144- and 1,024-frame callbacks both switched on the same interior frame, and stale or late messages left the retained path selected. The capture records the selected input per frame separately from the master PCM.

A discontinuity invalidates the previous playback generation in the audio selector. After seeking, publish readiness again with a newer generation before the requested frame. The backward-seek fixture leaves an older publication visible in one run and publishes fresh readiness in another. Its verifier replays the host-observed seek, the selected input per frame and the retained master reference from a moved capture directory.

```sh
python -B examples/sdk/replay_sidechain_seek_boundary.py STAGED HOST_CAPTURE
```

The native C++ sidechain selector accepts a ready publication over a bounded control-to-audio queue. It applies the selection at the exact project frame, including inside a callback block. A seek without a fresh generation invalidates the queued approval. The standalone prepared-heap test runs a compressor and selector on the same material across 144- and 1,024-frame partitions, checks every output frame against a reference and counts C++ heap calls on the processing thread. The elapsed-time samples describe the standalone process on the measured system. DAW callback deadlines and direct C heap activity require their own measurements.

```sh
cmake -S sdk/portable-dsp -B BUILD -DPORTABLE_DSP_BUILD_TESTS=ON
cmake --build BUILD
ctest --test-dir BUILD -R portable_dsp_prepared_heap --output-on-failure -V
```

The separate CLAP sidechain handoff fixture runs the C++ selector in a DAW callback. It uses the host's project-seconds timeline and retains the backup when that clock is unavailable. The fixture parameter arms a project frame after control-side review, and the armed value expires with the playback generation. Measure the native adapter callback with the optional debug CRT and QPC probes. Process-wide I/O deltas cover the entire host during the measured spans. The upstream compressor and whole audio engine have separate timing scopes.

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED HOST_CAPTURE --start-frame 48000 --boundary-frame 49333
```

Compare the master capture with a second host’s post-selector track capture using the same CLAP binary. At 48 kHz, a 1,024-frame callback and a 480-frame callback both selected native audio at project frame 49,333. Without an arm request, both kept the retained audio. The two observation points delivered identical Float32 PCM over the 3,000-frame comparison window. Their callback times and process I/O counts describe separate measurements.

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED MASTER_CAPTURE --peer-track-capture TRACK_CAPTURE --start-frame 48000 --boundary-frame 49333
```

For a backward-seek capture, the verifier checks the host seek receipt against the observed callback clock and its new generation. In the 480-frame host, seeking to frame 12,000 invalidated the earlier request. A new request in the new generation selected native audio at frame 49,333. Without the new request, the retained audio continued. Both cases matched the reference PCM.

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED SEEK_CAPTURE --post-selector-trace --require-backward-seek --start-frame 48000 --boundary-frame 49333
```

Set the fixture’s armed project frame to zero to withdraw a pending switch. Audio that has already switched stays live for the current playback generation.

To verify a withdrawal, capture one uninterrupted pass with the request left in place and a second pass with the request cleared before its boundary. Replay checks the host command receipts, queue and cancellation decisions, playback generation and captured PCM.

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED CANCELLATION_CAPTURE --post-selector-trace --require-cancellation --start-frame 48000 --boundary-frame 49333
```

For scheduler wait attribution, place the independently decoded scheduler intervals in each capture phase as scheduler-waits.json. Include only intervals in a scheduler waiting state. Runnable time and background-thread waits are excluded from callback wait totals. The verifier requires coverage of the callback and calibration threads, zero reported event loss and an observed overlap with the known sleep control. Without a scheduler capture, it reports not-measured. A matched wait identifies time on the callback thread, while the cause of that wait requires separate evidence.

```text
format          "OSTF-SchedulerWaits-1"
clock           "windows-qpc"
frequencyHz     integer
processId       integer
capturedQpc     [firstTick, lastTick]
coveredThreads  [threadId, ...]
lostEvents      0
waits           [[threadId, startTick, endTickExclusive], ...]
```

###### Replay the native host saves

Keep the source OSTFP, the prepared files and the preparation receipt together. Add the host project and Float32 WAV for each phase. Use a new process for the reopened phase. The routing observation uses the phase fields documented for the DAWproject receiver below. In this case all four phases use a device and the detector has its main output disconnected.

```text
source.ostfp
{program,detector}.wav
device-state.bin
receipt.json
routing.json
{active,detached,undo,reopened}.project
{active,detached,undo,reopened}.wav

routing.json:
  format = "OSTF-NativeSidechainHostRouting-1"
  preparation = {byteLength, sha256} of receipt.json
  archive, clock = values from receipt.json
  host = {name, version, os, architecture}
  phases = {active, detached, undo, reopened}
```

```sh
python examples/sdk/replay-native-sidechain-host.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-host-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

Replay regenerates the two WAVs, state and preparation receipt from the OSTFP. It compares four native bounces with the dry or active reference and binds each routing observation to its exact project and bounce. Host-specific project formats remain opaque to the verifier. [Replay sample](../../../../examples/sdk/replay-native-sidechain-host.py)

When preparing a project with a reviewed external preset, add `--external-preset ASSET_ID LOCAL_FILE` to the preparation command and supply the same authorization to the replay command. The receipt records the preset ID, device ID, location and digest. Keep the authorized file path in the receiving host's local configuration. The prepared files carry the device's saved state and the two audio inputs. Replay compares the manifest, saved device state, receipt and audio inputs again before interpreting the host captures.

The [recorded sidechain fixture](../../../../examples/sdk/fixtures/reviewed-sidechain-preset-host-acceptance.zip) contains a Windows DAW's offline active, detached, Undo and fresh-process reopen captures. Each phase matched all 2,400 stereo frames at 48 kHz. WAV container hashes differed between captures. To replay the synthetic fixture, extract it and pass `--external-preset reviewed-preset DIRECTORY/device-state.bin`. This fixture uses identical bytes for the explicitly selected preset and the bound state.

The [VST3 DAW fixture](../../../../examples/sdk/fixtures/reviewed-vst3-preset-host-acceptance.zip) adds a mono program, mono detector and a mono output mapped to the left of the captured stereo signal. It matches 2,400 frames at 48 kHz for active, detached, Undo and fresh-process reopen. The same native host replay command accepts its synthetic `device-state.bin` as the explicitly authorized preset. The [separate VST3 reference audition](../../../../examples/sdk/fixtures/reviewed-vst3-preset-audition.zip) records matching state and PCM from two processes with a stereo program and a mono detector. Its direct audition replay uses `--external-preset CASE ASSET_ID LOCAL_FILE` to authorize a file for a single case.

For the reference CLAP sidechain, pass the saved graph ID to the native input preparation command with the optional DSP graph flag. Replay resolves the same companion from the source OSTFP and recalculates the active and detector-silent references. In one Windows x64 DAW run at 48 kHz, all 3,000 stereo frames matched byte for byte in each of four stages: active, detached, Undo and reopen. The SDK prepares the OSTFP inputs and the receiving host rebuilds a native project. This run observes the master before device output.

For the distinct-channel VST3 fixture, retain the independent host's stereo program and mono detector observations together with its component and controller state bytes at every checkpoint. The strict replay checks the saved tap position, requires a fresh reopen process and compares the active, Undo and reopened bounces directly with the matching reference host's measured output. The receipt records the exact module tested by both hosts. The comparison uses saved projects and offline bounces.

```sh
python examples/sdk/replay-native-sidechain-host.py CAPTURES --require-vst3-stereo --retain RELOCATED_EVIDENCE
```

Some VST3 hosts request equal widths for the main and auxiliary inputs. The test fixture can accept a stereo auxiliary bus carrying the mono detector on its first channel and silence on its second. Enable this behavior with the padded detector build option and keep the second auxiliary pin unconnected. The fixture refuses nonzero samples on that pin before writing output. The OSTFP source still describes one mono detector, so the program and detector files are the same in both receiver projects. Replay verifies each host against a separately measured reference for its own module, then compares the four stereo captures.

```sh
cmake -S sdk/cpp -B BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_HEADERS -DOSTF_CPP_VST3_SIDECHAIN_PADDED_DETECTOR=ON -DOSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON
python examples/sdk/replay-native-sidechain-host.py MONO_RECEIVER --peer PADDED_RECEIVER --compare-detector-transports
```

For a same-binary test, enable the duplicated detector build option. It accepts an auxiliary second channel that is either silent for the block or exactly equal to its first channel. It rejects an independent second signal before processing. Set OSTF_VST3_SIDECHAIN_INPUT_DIR to a new directory for each run and keep the interleaved program and detector samples with their callback records. Replay checks the input samples against the saved OSTFP and compares all four saved phases across both receivers. The capture runs in an instrumented test build.

For a separate callback resource check, enable `OSTF_CPP_VST3_SIDECHAIN_DUPLICATED_DETECTOR` and `OSTF_CPP_VST3_SIDECHAIN_PROCESS_CHECK`, disable `OSTF_CPP_VST3_SIDECHAIN_HOST_TRACE`, and build with the shared MSVC Debug CRT. Run `ctest -C Debug -R ostf_vst3_sidechain_detector_process --output-on-failure` in the build directory. In the Windows x64 reference host, silent and duplicated detector layouts both matched mono PCM byte for byte. At 44.1 and 48 kHz, each layout registered zero Debug CRT allocations and frees on the callback thread and zero process I/O counter increments. The positive controls registered one allocation, one free and one synchronous read at each rate. Real DAW scheduling, blocking waits and hardware output require separate evidence.

The Windows software-playback acceptance bundle replays two DAWs using the same VST3 binary at 44.1 kHz. Its verifier matches the stereo program input and detector samples to the reference, checks a continuous playing timeline in each trace, and compares the left processor output byte for byte over the shared 28,669 frames. The measured processor body took at most 3.3 microseconds with silent padding and 10.0 microseconds with a duplicated detector. The result covers software audio and the processor body. Device deadlines and hardware output require separate evidence.

The stereo trace adds a right-channel PCM file with the same callback boundaries as the left. The stereo acceptance bundle verifies both channels with software playback at 44.1 kHz and device-backed playback at 48 kHz. At 48 kHz both hosts matched the reference byte for byte across 32,765 frames from the start. The verifier checks the audio device observation and rejects a missing, shortened or changed right-channel capture. The capture point is the plug-in output before the host mixer and audio device.

The Windows process-loopback bundle verifies the callback and WASAPI captures from the same host process and playback. At 48 kHz, Transit matched all 32,765 stereo sample values and the left-channel bytes. In REAPER the master tap matched the processor sample values, while process loopback differed. A later run matched a 512-frame linear start gain followed by unity gain. The comparison reports that shape as a diagnostic and retains the failed full-match verdict. Packet flags, sample values and byte identity are reported separately.

```sh
cmake -S sdk/cpp -B BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_HEADERS -DOSTF_CPP_VST3_SIDECHAIN_DUPLICATED_DETECTOR=ON -DOSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON
python examples/sdk/replay-native-sidechain-host.py FIRST_RECEIVER --peer SECOND_RECEIVER
```

###### Reopen a native VST3 sidechain

The same preparation and replay commands accept the stereo VST3 reference fixture. The host adapter maps the canonical class ID to the host's identifier, restores the component state and verifies the component bytes after saving. A host can wrap the component and controller bytes in its own project representation. Report the original component byte identity in the routing observation.

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE vst3 CLASS_ID PORT --sha256 ARCHIVE_SHA256 --frames 720 --output PREPARED
python examples/sdk/replay-native-sidechain-host.py CAPTURES
```

The VST3 detached reference keeps the saved gain and supplies a silent detector. A Windows x64 host at 48 kHz matched the detached and active references within Float32 tolerance for 720 frames. The same check covered Undo and fresh-process reopening. Each phase retained the VST3 component identity and a separate real-time process capture.

###### Prepare a reference preset and verify a mono VST3 host

For the VST3 reference fixture, request a preset file when the host imports state through its preset API. The prepared inputs retain the original component bytes. The preset wraps the two equal state chunks used by this fixture, and its hash is included in the preparation receipt.

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE vst3 CLASS_ID PORT --sha256 ARCHIVE_SHA256 --frames 720 --channels 1 --reference-vst3-preset --output PREPARED
```

Use a mono source for a mono host layout. To present the mono output on the left side of a stereo capture, declare the mapping below and keep the right side silent. Verify that the saved host pan and routing survive Undo and reopen.

```text
routing.json:
  hostOutputLayout = "mono-to-left"
```

The second external Windows x64 DAW used a mono test OSTFP with the same VST3 component state as the stereo test. Its host adapter saved the imported settings as one undoable edit before disconnecting the detector in a second edit. State readback, master PCM and process PCM were checked after every saved phase.

###### Compare real-time process output with the same OSTFP

Add a process capture and a capture receipt for each phase, plus a playback record identifying the saved routing observation. These files are optional as a group. The start frame is the offset into the captured stream, including any initial silence. It does not change the song clock.

```text
{active,detached,undo,reopened}-process.f32le
{active,detached,undo,reopened}-process.json
playback.json:
  format = "OSTF-NativeSidechainHostPlayback-1"
  routing = {byteLength, sha256} of routing.json
  phases.{active,detached,undo,reopened}:
    project = {byteLength, sha256} of saved native project
    pcm = {byteLength, sha256} of process Float32 PCM
    capture = {byteLength, sha256} of process JSON receipt
    startFrame = index of the first selected song frame in captured PCM
process JSON receipt:
  {processId, sampleRateHz, channels, frames, packets, discontinuities, timestampErrors}
```

Run the same native host replay command. It checks for continuous stereo PCM at the reported sample rate, compares all four aligned windows against the OSTFP references and requires a different process ID for the reopened capture. The Windows x64 loopback test checks real-time output. Callback allocation, blocking I/O and deadline behavior need separately instrumented tests.

When the process receipt includes the WASAPI packet clock, replay also checks that the packet rows cover the captured PCM and maps the two window endpoints to packet timestamps. The returned observation distinguishes unavailable device-frame positions from timestamps that advance. The packet clock and the comparison of actual audio are checked separately. [Packet clock verifier](../../../../examples/sdk/check-wasapi-packet-clock.py)

In a Windows x64 reopening experiment, playback started immediately after capture readiness in three new processes. Two captures contained only zeros and one differed from the reference. Waiting one second after the same readiness signal yielded three matches. All six receipts reported zero discontinuity and timestamp error flags. This timing observation applies to the measured host and capture setup.

###### Replay a second host with a timeline-aligned master capture

A host adapter can collect its master PCM at a known position on the host timeline. Keep the same prepared inputs and four native project saves. Use raw stereo Float32 for the master window, starting at the reported host placement. The process observer still records its own capture and start offset.

```text
{active,detached,undo,reopened}-master.f32le
routing.json:
  format = "OSTF-NativeSidechainLiveRouting-1"
  hostStartFrame = host placement in frames
  phases.*.pcm = {byteLength, sha256} of the timeline-aligned master PCM
```

Use the remaining routing and playback fields from the preceding example. The replay compares the full master window directly with the OSTFP reference and independently verifies the process capture.

```sh
python examples/sdk/replay-native-sidechain-live-import.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-live-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

Two independent Windows x64 DAWs restored the same stereo CLAP sidechain from the same OSTFP with native host operations. In the second host, the saved clip position was frame 4096. Its master and process captures each matched all 3,000 reference frames in every phase. These observations cover audio agreement and the reported host routing for the selected route.

###### Observe CLAP sidechain callback resources

Build the CLAP example and host in MSVC Debug with the shared Debug CRT. Set `PORTABLE_DSP_CLAP_SIDECHAIN_PROCESS_CHECK=ON` when configuring the example, then run the focused tests.

```sh
ctest --test-dir CLAP_BUILD -C Debug -V -R portable_dsp_clap_sidechain_process
```

The reference host verifies that it can observe allocations and frees during activation and deactivation of the loaded module. A synchronous read of the module also verifies the process I/O counter. It then compares 512 consecutive callbacks per case against a direct compressor reference, with a stereo program, a mono detector and parameter changes inside the blocks. Each callback is observed separately. The check covers shared Debug CRT activity on the callback thread and changes in the process I/O counters. Device deadlines, independent DAW callbacks, other allocators and blocking through mechanisms outside those counters require separate evidence.

###### Observe VST3 sidechain callback resources

Build the C++ VST3 fixture and probe in MSVC Debug with the shared Debug CRT. Enable the fixture and process check when configuring CMake.

```sh
cmake -S sdk/cpp -B VST3_BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SIDECHAIN_PROCESS_CHECK=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_SDK
cmake --build VST3_BUILD --config Debug --target ostf_vst3_fixture_probe ostf_vst3_sidechain_fixture
ctest --test-dir VST3_BUILD -C Debug -V -R ostf_vst3_sidechain
```

The probe calibrates the heap counter by creating and releasing the selected audio class. It calibrates the I/O counter with a synchronous read. It then runs the VST3 fixture with stereo program, mono detector and a short final block. At each of 44.1 and 48 kHz it compares all 512 callbacks with the expected gain and detector response, checks that input buffers are preserved and reports resource counts. The fixture exercises the VST3 bus and process contract with a simple gain response. Device deadlines, independent DAW callbacks and resources outside the observed counters require separate measurements.

The additional partition test stops and prepares the same component again at the same rate. The second pass changes only the block size to 127 frames. On Windows x64, 32,765 frames at 44.1 kHz matched byte for byte with blocks of 64 and 127 frames. At 48 kHz, 131,069 frames matched with blocks of 256 and 127 frames. The measured process calls recorded zero shared Debug CRT heap events and zero process I/O increments in both passes. The Windows distribution job keeps both PCM captures and the measured counters at each rate.

```sh
ctest --test-dir VST3_DEBUG_BUILD -C Debug -R '^ostf_vst3_sidechain_partition_' --no-tests=error --verbose
```

###### Verify the Windows callback evidence bundle

The Windows distribution job runs both reference probes at 44.1 and 48 kHz. The receipt records the source commit, platform, build configuration, callback counts, observed resources and SHA-256 identities of both probes, both plug-ins and their results. With `--vst3-partitions`, replay independently computes the expected planar Float32 PCM, compares each saved partition and checks the resource readings and callback counts. The earlier receipt format still verifies without this option.

```sh
python examples/sdk/check-sidechain-process-evidence.py EVIDENCE --clap-bin CLAP_DEBUG --vst3-bin VST3_DEBUG --source-commit COMMIT --vst3-partitions
python examples/sdk/check-sidechain-process-evidence.py EVIDENCE --verify --vst3-partitions
```

###### Compare independent DAW exports against the VST3 partition reference

Prepare the exact left-channel program and mono detector used by the reference probe. Route the program through the mono VST3 instance, send the detector only to the auxiliary input, and pan the mono output hard left to a stereo master. Keep unity gain and use the fixture rate, exact frame range and Float32 WAV without fades, dithering or normalization. Export the project in two separate host processes.

```sh
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100 --exports FIRST.wav REOPENED.wav
```

Pass `--peer` with a separate fixture directory and its two exports to compare decoded PCM across hosts. The checker validates the inputs and all four WAVs against the same reference before comparing the decoded PCM hashes.

```sh
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100 \
  --exports FIRST.wav REOPENED.wav --peer PEER_FIXTURE PEER_FIRST.wav PEER_REOPENED.wav
```

Two independent Windows x64 DAWs used the same VST3 binary and matched the left reference exactly for 32,765 frames at 44.1 kHz and 131,069 frames at 48 kHz. The right channel was silent. Decoded PCM matched byte for byte before and after reopen and across the two hosts at each rate. The second host also saved the disconnected detector route at 48 kHz, undid the edit and rendered the restored route. Those samples matched its reopened active project. These measurements cover offline audio. DAW callback deadlines, allocation counters and physical outputs have their own tests.

Record both host identities, the loaded module identity, the observed routing and the native project and WAV hashes in `capture.json`. The replay example expects separate `first` and `peer` folders, each with the two sample rate folders and their input, project and export files. Keep the verified reference receipt in `probe` and the detached and restored project files and restored WAV in `undo`. The checker binds the host-reported route to the corresponding project bytes. It recomputes audio agreement without launching a DAW.

```sh
python examples/sdk/replay-vst3-sidechain-host-pair.py CAPTURE --retain RETAINED
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-host-pair RETAINED --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

For a build with local changes, pass the base commit and add the flag below. Verification reads the retained logs and binaries and checks them against the receipt without loading the plug-ins. The receipt covers the two reference fixtures and the observed counters.

```text
--local-changes
```

To include this bundle in an SDK adoption matrix, pass its directory when recording the matrix. Relocating the resulting matrix preserves the four observations and their file identities.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --windows-sidechain-process-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The cross-platform distribution comparison downloads the Windows bundle separately and requires its checkout commit and architecture to match the Windows matrix. It records the result under the Windows capture. Portable checks shared by all operating systems and the Windows callback resource measurements remain individually verifiable.

###### Trace the VST3 processor during DAW playback

Build the Windows sidechain fixture with `OSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON`. Set `OSTF_VST3_SIDECHAIN_TRACE_DIR` to an existing empty directory, load that module and play the mono route from project frame zero. Use a software-only audio backend and unload the processor after stopping. The opt-in fixture stores a bounded trace and channel-zero PCM during processing and writes both after deactivation.

```sh
python examples/sdk/check-vst3-sidechain-callback-trace.py EVIDENCE HOST_OBSERVATION TRACE_MODULE TRACE.json TRACE.f32le
```

In a Windows x64 DAW with software-only playback, the traced processor matched every reference PCM byte across 32,765 frames at 44.1 kHz and 131,069 frames at 48 kHz. The trace verified continuous project positions and measured 70 calls of 470 or 471 frames and 256 calls of 512 frames respectively. The longest processor calls lasted 25.0 and 27.6 microseconds. No measured call exceeded its block duration. The trace measures the processor body and reports start-to-start gaps separately from call duration. It leaves the whole host callback, heap and I/O activity, and physical output outside this measurement.

To include both rates in a portable matrix, place the traced module at the capture root and store each rate's original project bytes as `first.project`. Keep the host observation, the two input WAVs and the trace alongside it in this layout. The reference receipt and its original files go under `probe/`.

```text
CAPTURE/
  ostf_vst3_sidechain_fixture.vst3
  probe/
    receipt.json
    ...
  44100/ and 48000/ (same layout)
    first.project
    host-observation.json
    program.wav
    detector.wav
    trace/
      vst3-sidechain-0.json
      vst3-sidechain-0.f32le
```

```sh
python examples/sdk/replay-vst3-sidechain-playback.py CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-playback CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The replay checks the project and module against the recorded identities, both WAVs against the fixture inputs, and timing and PCM against the trace and reference. A measured processor call longer than its block causes the check to fail. The verifier reads the retained files without opening the host or loading the module. Offline export and Undo results remain separate matrix entries.

###### Compare device playback with WASAPI loopback

Capture the same fixture through a real output device at 48 kHz. Start the process-specific WASAPI observer for the DAW's PID with packet-clock recording before playback. Let the transport pass the fixture end before stopping. Retain the processor trace, host observation, native project, process capture receipt and stereo PCM. With an isolated endpoint, the same observer can also record endpoint loopback for a separate comparison.

```sh
portable_dsp_c_wasapi --capture-process PID CAPTURE/process.f32le 48000 --packet-clock --event-wait --announce-ready --duration-ms 5800 > CAPTURE/process.json
python examples/sdk/check-vst3-sidechain-wasapi.py CAPTURE REFERENCE TRACE_MODULE NATIVE_PROJECT
```

```text
CAPTURE/
  host-observation.json
  process.json
  process.f32le
  endpoint.f32le (with --isolated-endpoint-output)
  trace/
    vst3-sidechain-0.json
    vst3-sidechain-0.f32le
```

The comparison aligns the fixture's first nonzero frame after the silent preroll and checks the whole reference window, including the quiet right channel and the output tail. It checks the host PID, sample clock, project identity and the packet flags that overlap the window. The process result passes only with byte-identical left PCM, a silent right channel, a complete fixture and processor calls within their block durations. Endpoint differences are reported separately.

In one Windows x64 DAW capture, the VST3 processor and process-specific loopback both matched all 131,069 reference frames at 48 kHz. The longest measured call was 17.3 microseconds across 274 calls of 480 frames. An earlier capture matched in the processor but the process loopback lost the final 8,544 fixture frames. The endpoint capture in the passing process trial differed from the reference and recorded a packet discontinuity inside the fixture window. These observations cover digital signals and processor timing. Acoustic output and end-to-end host deadlines require separate measurements.

###### Distinguish endpoint level from missing frames

Generate the position-marked WAVs and use them in the same mono program and detector route at 48 kHz. Keep the fixture gain at 0.35. Collect process and isolated endpoint loopback together with the VST3 processor trace and the endpoint and session level observations. Each 128-frame sign sequence identifies a reference position independently of the endpoint level.

```sh
python examples/sdk/check-vst3-sidechain-marked-wasapi.py CAPTURE --prepare
python examples/sdk/check-vst3-sidechain-marked-wasapi.py CAPTURE --verify TRACE_MODULE NATIVE_PROJECT
```

The comparison reports marker positions for both captures. Where the endpoint has a constant offset, it tests every frame against the recorded level with an absolute tolerance of 2⁻²⁴. A passing 48 kHz trial on Windows x64 matched every frame at −21.6058 dB with a maximum absolute error of 1.21 × 10⁻⁹. A repeat matched the VST3 processor reference but measured position shifts of −960 frames in process loopback and −864 frames in endpoint loopback. The endpoint flagged discontinuities in that interval. Keep the process and endpoint results separate. The measurements identify shifts in the digital captures. They leave the cause of the nonrepeatable shifts undetermined.

For a retained comparison, create two capture directories named `intact` and `shifted`. Keep the generated WAVs, the two loopback streams and the capture receipt, the host observation, and the processor trace in each directory. Store each original project as `first.project` alongside its capture. Put the traced module at the pair root.

```sh
python examples/sdk/replay-vst3-sidechain-marked-wasapi.py PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-marked-wasapi PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The replay checks both outcomes. In the shifted run, the process packet timestamp jumped by 960 frames beyond the preceding packet length without a discontinuity flag. The device position jumped by 864 frames with a discontinuity flag. These changes corresponded to the position shifts in the two recordings. VST3 calls around both intervals started about 10 ms apart and the processor PCM matched the reference. Report a passing replay as verification of the retained measurements, including the failed playback trial.

###### Compare the same device fixture in two DAWs

Use the same traced module and fixture WAVs in both DAWs. Record the original native projects and host executable identities. If the transport applies a start fade, add silent project preroll before the first source frame, and record its position in `projectStartFrame` in the host observation. The processor must advance continuously throughout the reference window. Callbacks after that window may reflect a stopped transport.

```sh
python examples/sdk/compare-vst3-sidechain-marked-wasapi-hosts.py TRACE_MODULE \
  --first FIRST_CAPTURE FIRST_PROJECT FIRST_DAW_EXE \
  --peer PEER_CAPTURE PEER_PROJECT PEER_DAW_EXE
```

With the source at frame zero, the second DAW matched the processor reference, but both loopbacks showed a 512-frame linear start fade. With 4,096 frames of silent preroll in that DAW, both Windows x64 DAWs matched all 131,069 processor and process-loopback frames. Their digital endpoint captures matched within the observed-level tolerance. The same-level comparison requires the entire reference and rejects the fade case even when a one-block ramp explains it. The two trials describe the tested transport settings and device, and do not establish general real-time guarantees.

For portable replay, keep the passing captures under `first` and `peer`, and the peer's separate start-fade capture under `start-fade`. Use the same layout as the retained pair above, with each original native project saved as `first.project`. Host executables stay with their owners. The replay reads the host identities recorded during capture.

```sh
python examples/sdk/replay-vst3-sidechain-marked-wasapi.py HOST_CAPTURES --two-hosts
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-marked-wasapi-hosts HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

For this entry to pass, the two passing captures must come from distinct hosts, and the start-fade capture must come from a separate run of the peer. Replay requires both passing results and reproduces the start-fade failure and its one-block ramp fit.

###### Compare marked CLAP sidechain playback

Use the generated stereo program and mono detector at 48 kHz. Mute the detector's direct output and route it to the compressor detector port. Use the fixture's −18 dBFS threshold and 4:1 ratio. Start playback with silent preroll and retain the process and isolated endpoint recordings with the associated native project and capture receipts.

```sh
python examples/sdk/check-clap-sidechain-marked-wasapi.py CAPTURE --prepare
python examples/sdk/check-clap-sidechain-marked-wasapi.py CAPTURE --verify CLAP_MODULE NATIVE_PROJECT
```

Both Windows x64 hosts matched all 131,069 process-loopback frames byte for byte. The digital endpoint matched at its measured level, with a maximum absolute error of 1.94 × 10⁻⁹. All 274 position markers matched on each path. A dry signal can match the marker positions, so the check also compares the complete compressed waveform. These results cover digital loopback. Processor callback timing and resource use require separate measurements.

For portable CLAP replay, place the verified module at the bundle root and the captures under `first` and `peer`. Store each native project as `first.project`. Keep the fixture WAVs, host observation, capture receipt and both loopback streams. Replay matches both process captures byte for byte and checks each digital endpoint at its recorded level.

```sh
python examples/sdk/replay-clap-sidechain-marked-wasapi.py HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --clap-sidechain-marked-wasapi-hosts HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

###### Measure CLAP sidechain processing on a device

Build the CLAP sidechain fixture in MSVC Debug with the shared Debug CRT and these options. Set the trace directory and point the activity calibration at the exact CLAP module that the host loads. Use the marked fixture with silent preroll and record its first project frame in the host observation.

```text
PORTABLE_DSP_CLAP_NOTE_TRACE=ON
PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY=ON
OSTF_CLAP_NOTE_TRACE_DIR=TRACE_DIRECTORY
OSTF_CLAP_CALLBACK_TIMING=1
OSTF_CLAP_CALLBACK_PCM=1
OSTF_CLAP_CALLBACK_ACTIVITY_MODULE=CLAP_MODULE
OSTF_CLAP_CALLBACK_QPC_SPANS=1
```

```sh
python examples/sdk/check-clap-sidechain-device-callback.py CAPTURE CLAP_MODULE NATIVE_PROJECT TRACE_JSON
```

For the **required external CLAP preset** playback test, generate the one-second OSTFP fixture with the reference host and uninstrumented CLAP module. The fixture supplies the stereo program, mono detector, authorized preset, verified state and reference PCM. Read `receipt.json` for the identities and route. In a separate host, import both WAV files at frame zero, restore `device-state.bin`, and connect the detector to `clap-port.2`. Save and reopen the project. Wait for the audio device to start before playing at 48 kHz. Keep the transport running beyond frame 48,000 and shut down playback cleanly so the traced module writes its data.

```sh
python examples/sdk/tools-editing/prepare_restored_sidechain_callback.py CLAP_REFERENCE_HOST CLAP_MODULE FIXTURE_OUTPUT
python examples/sdk/check-restored-sidechain-callback.py TRACE_JSON FIXTURE_OUTPUT/reference.f32le --rate 48000
```

To repeat the offline recovery on a different platform, transfer the prepared `source.ostfp`, `receipt.json`, `reference.f32le` and `authorized-preset.bin` together. Run the command below with that platform's CLAP reference host and module. It checks the missing preset, wrong preset bytes and stale archive identity before replaying with explicit local authorization. The 256- and 509-frame partitions must produce identical PCM on one host. The comparison against the reference platform allows an absolute difference of 2⁻²² and reports byte equality separately. The distribution workflow produces the source on Linux and sends the same archive bytes to Windows and macOS. This is an offline reference-host test.

```sh
python examples/sdk/tools-editing/replay_restored_sidechain_callback.py CLAP_REFERENCE_HOST CLAP_MODULE FIXTURE_OUTPUT FIXTURE_OUTPUT/authorized-preset.bin
```

Append `--verify-reset` to exercise an explicit CLAP reset. The reference host first processes through the strongest sidechain sample and replays the first block without resetting to confirm that detector history affects the output. It then resets and repeats the full capture at both block sizes. The PCM and saved preset bytes must match their pre-check values. This offline check measures processor reset behavior. Live DAW transport and callback safety have separate tests.

A Windows x64 host using WASAPI produced identical PCM over frames 0–47,999. The 334 overlapping callbacks used 144-frame blocks and took at most 305.1 µs each. The calibrated Debug CRT counters showed zero allocations and frees. Host-process counters recorded one write and one other I/O operation. This run measured processor output only. I/O attribution and blocking remain unverified.

Use --peer-trace to check two host traces against one reference PCM. Set --peer-start when the second host places its clips at a different project frame. Each trace must cover the whole comparison window, and a callback over its block duration in either trace fails the command. The pair report contains separate timing and resource measurements. Keep the host build, native project and module identities with each trace.

```sh
python examples/sdk/check-restored-sidechain-callback.py PRIMARY_TRACE REFERENCE_PCM --rate 48000 --start 0 --peer-trace PEER_TRACE --peer-start 4096
```

The detached callback bundle replay checks both hosts before and after reopening against the same stereo Float32 reference. It verifies the archived WAV identities, sample clock and required preset binding. It reports each host's callback window and resource observations.

```sh
python examples/sdk/replay-restored-sidechain-bundle.py CAPTURES_ZIP --expected-sha256 REVIEWED_SHA256
```

The restored-sidechain restart check splits a trace into two playback phases at project frame zero. It requires a stop inside the fixture, silence before the fixture when it starts after frame zero, a full reference match after restart, and completion within each block duration. The Windows x64 Null Audio run stopped after 48 callbacks and restarted for 112 callbacks. All 48000 reference frames matched after restart. The trace reported no CLAP reset call. Blocking I/O and device output were outside this observation.

```sh
python examples/sdk/check-restored-sidechain-restart.py TRACE_JSON REFERENCE_PCM --rate 48000 --start 4096
```

To check a backward seek during playback, put a reviewed 48 kHz project named `reviewed.rpp` in a fresh capture directory. Place the recovered program and detector at project frame zero and keep the verified CLAP preset and sidechain routing. In the isolated 48 kHz WASAPI test host, set `OSTF_SIDECHAIN_PEER` to that directory, `OSTF_CLAP_NOTE_TRACE_DIR` to its trace directory, and set `OSTF_CLAP_CALLBACK_PCM=1` and `OSTF_CLAP_CALLBACK_TIMING=1`. Run the linked Lua driver, then pass its `transport.txt` with the processor trace. The checker requires active playback around the seek, adjacent callbacks on the capture clock, and matching PCM before and after the jump.

[Lua host transport driver](../../../../examples/sdk/tools-editing/reaper-restored-sidechain-live-seek.lua)

```sh
python examples/sdk/check-restored-sidechain-restart.py TRACE_JSON REFERENCE_PCM --rate 48000 --start 0 --live-seek-log TRANSPORT_LOG
```

A second Windows x64 host repeated the live seek with Null Audio and the same recovered preset. Its project places both inputs at frame 4096. The return-to-zero command reported its target while the host position counter continued increasing. The CLAP trace supplied the project-frame jump and the adjacent callback offsets. Run the same checker with `--start 4096` for that layout. Both hosts reproduced all 48,000 reference frames after the seek.

For resource observations, set `OSTF_CLAP_CALLBACK_ACTIVITY_MODULE` to the instrumented CLAP module path and set `OSTF_CLAP_CALLBACK_QPC_SPANS=1`. Add `--require-activity` to reject traces without calibrated counters. The report separates the last callback before the seek and the first callback after it from each full playback phase. The host log can record `seekTarget` separately from the optional `seekAfter` position displayed by the host. The CLAP timeline confirms the actual jump. The QPC gap measures elapsed time between callback calls. I/O counts cover the host process, and scheduler waits and device output require their own capture.

To attribute independent Windows wait-chain samples, run `callback-wct HOST_PID DURATION_MS` during the seek and retain its JSON output. Pass that file as `--wait-samples WCT_JSON` with the live-seek log and callback QPC trace. The report counts only samples wholly inside a callback on the same thread and reports coverage separately for each phase and the two boundary callbacks. In the Null Audio seek test, the calibrated observer captured 35 samples. None fit a selected callback window, so scheduler waits remained unverified.

To sample a particular callback thread, identify it from a rehearsal trace in the same running host and pass its ID as the optional third argument to `callback-wct`. The checker verifies that the target appears in the measured playback. A phase on a different thread has no samples from the observer. With targeted sampling, the shortest query was about 29 ms and the longest measured callback was about 0.30 ms. The report exposes both durations and the number of queries short enough to fit a callback. Scheduler waits still require a finer-grained capture.

A second independent Windows x64 host using WASAPI also matched the entire 48000-frame reference after restarting from zero, with the fixture placed at project frame zero. The trace recorded 164 callbacks before stopping and 374 after restarting. It recorded no CLAP reset call and no measured allocation or I/O counter increments during playback. Blocking and physical output were outside the capture.

For the output comparison, place both clips at project frame 4,096 to leave silence before the signal and record isolated WASAPI process and endpoint loopbacks. Enable `OSTF_CLAP_CALLBACK_QPC_SPANS=1` and capture with packet-clock metadata and playback-level observations. Run the command below once for the initial playback and again after opening the saved project in a fresh host process. The process output must match the reference bytes. The endpoint comparison uses the observed device volume, and the report records QPC anchors at both ends of each capture.

```sh
python examples/sdk/check-restored-sidechain-callback.py TRACE_JSON FIXTURE_OUTPUT/reference.f32le --rate 48000 --start 4096 --wasapi RECEIPT_JSON PROCESS_PCM ENDPOINT_PCM
```

A second independent Windows x64 host matched all 48,000 processor and process-loopback frames in both runs. Both endpoint captures matched at the observed −20.398 dB, with a maximum absolute error of 1.93 × 10⁻⁹ full scale. Each run covered 101 callbacks of 480 frames, peaking at 179.4 µs and 240.8 µs respectively, with zero measured Debug CRT allocations and frees. Host-process I/O attribution, blocking behavior and analog output remain unverified.

To check wait evidence over the same project interval, append `--wait-trace NORMALIZED_QPC_JSON` for a lossless event capture with matched wait and file I/O controls, or `--wait-samples WCT_RECEIPT_JSON` for sampling from a separate process. A WCT query is attributed only if its entire QPC interval is inside a measured callback on the same thread. On the independent host, the mutex control passed before both tests. Of the 48 initial and 50 reopened queries, none fitted in the 101 selected callbacks per run. The recorded status was `no-attributed-samples`. The audio comparisons passed. Wait and file I/O attribution still require an independent event capture with sufficient coverage.

For an event capture, `matchedEvents` and `affectedProjectFrames` cover events on the callback thread. `otherThreadsInHost` lists overlaps on other threads of the same host process. Overlap on another thread does not establish that the callback waited for it. An event spanning callbacks on different threads can appear in both summaries. The Windows file provider returned access denied when this test attempted to enable process-filtered capture. No independent file I/O result was obtained.

At 48 kHz, both independent Windows x64 DAWs produced exact processor PCM over all 131,069 reference frames and matched the digital loopback comparisons. The longest measured calls were 354.2 microseconds across 274 blocks of 480 frames and 184.9 microseconds across 256 blocks of 512 frames. The calibrated callback-thread Debug CRT recorded zero allocations and frees in both trials. Host-process I/O counters recorded 17 other operations in the first trial and no increments in the second. These counters cannot attribute an operation to the plug-in or establish whether it blocked. The timings cover the processor body during the measured window.

To retain both callback runs, use the CLAP playback bundle layout above with the traced module. In each host directory, add `trace/callback.json` and the PCM file named by that JSON in the same directory. Preserve the trace bytes and its PCM basename. Replay checks calibrated resource observations, successful processing within the measured block durations, and the corresponding digital recordings.

```sh
python examples/sdk/replay-clap-sidechain-marked-wasapi.py CALLBACK_CAPTURES --callbacks
python examples/sdk/check-sdk-adoption.py MATRIX --clap-sidechain-device-callback-hosts CALLBACK_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

With both SDKs and the native C ABI library built, compare the same retained captures against a saved Portable DSP graph.

```sh
python -B examples/sdk/replay-clap-sidechain-marked-wasapi.py CALLBACK_CAPTURES --callbacks \
  --native PORTABLE_DSP_C_LIBRARY --save-graph compared-sidechain.ostfp
```

The graph uses the captured fixture's stereo program, direct mono detector, −18 dBFS threshold, 4:1 ratio and 50 ms release. The checker clips the measured block boundaries to the program window and reuses each host's partition for the C ABI. In the retained Windows pair, both SDKs agreed byte for byte after rounding to Float32, and both C ABI partitions matched the 131,069 frames already verified at the CLAP output. The report records exact equality and maximum absolute error separately. This comparison reuses the measured 48 kHz callbacks.

###### Verify stereo routing at 44.1 kHz

Generate the 8,191-frame fixture and compare the saved graph, C ABI and CLAP reference host at 44.1 kHz. The fixture contains two distinct program channels and a mono detector with active and silent intervals. The authoring command writes the input and expected WAV files, the OSTFP graph and their hashes. The reference check reports maximum error for each channel and verifies that changing the block partition preserves the Float32 output.

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --prepare
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE \
  --reference PORTABLE_DSP_C_LIBRARY CLAP_HOST SIDECHAIN_MODULE
```

For a DAW callback capture, place both WAV inputs at project frame 4,096 with fades disabled. Route the stereo program to the main inputs and the detector to the mono sidechain at unity gain. Keep the detector out of the audible mix. Set the compressor to −18 dBFS, 4:1 and a 50 ms release, and play from project frame zero with CLAP timing and PCM tracing enabled. Keep the saved project, module and host identities alongside the capture. Compare the CLAP processor output at 44.1 kHz. If the endpoint uses a different rate, record it separately.

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON
```

Add `--device-capture CAPTURE_DIRECTORY` to compare a paired WASAPI recording from the same playback. Keep `ready.json`, `process.json` with its nested endpoint receipt, `process.f32le` and `endpoint.f32le` together. The verifier binds the three observations to the same process and launch clock. It reports each stream's observed rate, the packet positions at signal onset and end, and the result of aligning the two digital streams on the shared clock. It reports a rate mismatch when comparing a 48 kHz capture with the 44.1 kHz reference. Onset-aligned waveform differences are reported separately from clock alignment.

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --device-capture CAPTURE_DIRECTORY
```

For a playback control, play the fixture's expected WAV at frame 4,096 in a new process with unity gain and no effects. Use the same selected device and the same paired WASAPI capture procedure. In the control directory keep the captured files, a copy of the verified source WAV named `program.wav`, the saved project and `control.json`. The control record identifies the observed process, source rate and range, effect count, selected device, saved project basename and the file hashes. The verifier detects whether the packet timestamp overlap occurs in both runs and compares process with process and endpoint with endpoint at the observed capture rates.

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --device-capture CAPTURE_DIRECTORY --playback-control CONTROL_DIRECTORY
```

In two Windows control runs, the same 48 kHz timestamp overlap occurred without any effect loaded. The onset-aligned active and control recordings had 8,982 frames per stream. Their maximum absolute differences were 1.79 × 10⁻⁷ at the process capture and 2.24 × 10⁻⁸ at the endpoint. The comparison of the 44.1 kHz processor with its reference remained byte exact.

The report also checks the copied signal window against the packet device positions. A continuous window has advancing positions across every contributing packet and no boundary gap, overlap or invalid position inside the window. The reported device range is half-open and uses the stream's capture rate. On Windows, the endpoint positions covered all 8,982 active frames continuously in the effect run and both controls. Process positions did not advance, so those windows remain unverified by device position. The separate shared-clock comparison still reports timestamp overlap.

Use `--peer-callback PEER_TRACE_JSON` to compare a second processor capture at the same project rate and transport range. The verifier requires distinct calibrated processes and reports whether their Float32 output is identical. Two independent Windows hosts matched all 8,191 frames at 44.1 kHz in blocks of 441 and 1,024 frames. The first host used an audio device. The peer used software output. Keep the host and plug-in identities and the playback mode with each capture.

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --peer-callback PEER_TRACE_JSON
```

Replay the processor pair with a local Portable DSP C ABI library to compare against the captured CLAP samples directly. The C ABI uses the exact callback boundaries within each host's fixture window. The check reports the error for each channel, exact Float32 equality and the first difference caused by three routing controls. Those controls swap the program channels, disconnect the detector or delay the detector by one frame. The C ABI renders the controls from the same inputs and resets between runs.

```sh
python -B examples/sdk/replay-clap-stereo-host-pair.py HOST_CAPTURES --native ABI_LIBRARY
python -B examples/sdk/replay-adoption-bundle.py --stereo-sidechain-library ABI_LIBRARY
```

Before reading PCM, call preflightPortableDspSerial or preflight_portable_dsp_serial with the frame count, main width, and sidechain port ID and width. The check uses the same graph, routing and resource validation as the raw offline renderer. It returns the reviewed archive and DSP member identities, requested output frames and whether the detector uses supplied input or silence. A ready report covers the proposed layout and processing budget. Sample values are checked during the render.

```sh
python -B examples/sdk/check-dsp-parameter-contract.py --require-pointers --require-preflight
```

When the library lists compressor-preflight, a native host can check the program and detector widths, clock, block size, curve capacity and scratch budget before creating a handle. The diagnostic names the rejected field. A short budget returns the required scratch size. A valid layout can still fail at allocation or when processing supplied audio.

This query covers a prepared C ABI compressor. The script preflight checks the saved OSTFP graph, its bindings and the proposed offline invocation. The native query takes the processor settings selected by the host.

The published SDK 1.0.0 requires the detector input to have the same channel count as the main input. For this stereo-main and mono-detector fixture, both published 1.0.0 SDKs return SDK.INVALID_ARGUMENT. The same-width stereo control still matches the reference Float32 PCM in both 1.0.0 and 1.1.10. Use a release with mono-detector support, such as 1.1.10, for the original saved fixture.

###### Verify two overlapping instrument voices through device playback

Reopen the authorized two-instance audition with 12,000 frames of silent project preroll. Keep the original project, live note and parameter traces, restored preset bytes, offline mix, and clean second solo. Retain the process and endpoint recordings from the same host run.

```sh
python examples/sdk/check-instrument-pressure-device-playback.py CAPTURE CLAP_MODULE NATIVE_PROJECT \
  PRESET_OSTFP PRESET_BYTES SECOND_SOLO_WAV OFFLINE_MIX_WAV FIRST_TRACE SECOND_TRACE
```

The two Windows x64 DAWs delivered the reviewed gates and changed only the first voice at frame 3,600 relative to the audition. One host delivered native note pressure. The other applied the approved gain mapping to the isolated first instance. The second voice matched its clean solo in both hosts. Each 12,000-frame process capture matched its offline reference byte for byte, and the digital endpoint maximum absolute error was 4.77 × 10⁻¹⁰ at the measured level. The scope is two isolated instrument instances with the reviewed preset and transport settings.

For the retained device comparison, keep the native-pressure run under `first`, the isolated-gain run under `peer`, and a separate unmodified native-pressure attempt from the peer under `loss`. Store the shared required OSTFP, preset bytes and traced module at the bundle root. The loss trial retains a saved pressure observation and the clean offline mix.

```sh
python examples/sdk/replay-instrument-pressure-device-playback.py HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-pressure-device-playback HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The peer's native-pressure control retained the saved event at frame 3,600, received both note gates, and delivered no pressure event to either instance. Its process and digital endpoint output reproduced the clean mix. Replay verifies this loss separately from agreement between the native-pressure and isolated-gain outputs.

###### Verify a master capture at a second sample rate

Prepare the OSTFP and WAV inputs at the rate reported by the receiving host. For a master-only recording, add the following fields to the routing receipt.

```text
routing.json:
  captureScope = "master-only"
  masterClock.audioBackend = observed backend
  masterClock.phases.{active,detached,undo,reopened} = {sampleRateHz, frames, processId}
```

Replay checks each observed rate and frame count against the preparation and requires a fresh process for reopen. The report identifies the master capture scope explicitly. Receipts created before this option continue to require process PCM.

A Windows x64 host reported 44.1 kHz and 256 frames with its Dummy Audio backend. Active, detached, Undo and fresh-process reopen each matched all 720 master frames with a maximum absolute error of `3.725290298461914e-09`. The source fixture retains the same VST3 state as the 48 kHz case and places the clip at the same score Tick. The host master capture started at frame 4096. The 44.1 kHz run covers the host master only. The WASAPI shared endpoint reported 48 kHz, and physical output and callback resource use were outside this run.

###### Compare two observed master block partitions

Add a block observation to each timeline-aligned capture. Record the host-reported block size and each full master block that intersects the selected song window. Replay clips the first and last block to that window, checks for gaps and overlaps, and compares the observed partitions.

```text
first/blocks.json
second/blocks.json
blocks.json:
  format = "OSTF-NativeSidechainHostBlocks-1"
  routing = {byteLength, sha256} of routing.json
  phases.{active,detached,undo,reopened}:
    project = {byteLength, sha256} of the saved project
    master = {byteLength, sha256} of the timeline-aligned master PCM
    nominalBlockFrames = host-reported block size
    rows = [[hostStartFrame, frameCount], ...]
```

Keep both capture folders under the same parent. The comparison requires the exact same OSTFP, prepared inputs, host build and placement. It returns separate master and process PCM results for all four phases.

```sh
python examples/sdk/compare-native-sidechain-live-blocks.py PAIR
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-block-evidence PAIR
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

In one Windows x64 host at 48 kHz, a request for 128 frames yielded 144-frame master blocks. A request for 1,024 yielded 1,024-frame blocks. Both partitions produced the same 3,000 stereo frames in every master and process capture. The block trace describes the master observation point. Timing and allocation inside individual plug-in callbacks require separate instrumentation.

###### Compare the master tap and the process capture

Use a unity master tap to collect stereo Float32 output before the device endpoint. Retain its callback trace and capture the same run with the process observer. The comparison independently aligns each stream at its first nonzero frame relative to the OSTFP reference. It reports missing signal and the exact sample ranges that differ. The alignment measures audio agreement. Measuring absolute latency between observation points would require a shared timebase.

```sh
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 PROCESS.json PROCESS.f32le HOST.project
```

Six fresh-process reopens with the tap produced exact master PCM. The three runs started on observer readiness had all-zero process captures. The three runs started one second later matched at both observation points. The result locates the observed divergence after the tap. The endpoint path and loopback capture remain possible sources. The timing result applies to this setup. [Comparison script](../../../../examples/sdk/check-native-sidechain-master-playback.py)

###### Observe the shared endpoint in the same run

On an isolated Windows test endpoint, the WASAPI probe can write default render endpoint PCM alongside its process-scoped capture. Use a stereo Float32 shared endpoint at the selected rate. The probe checks the active render sessions it observes, requires a session owned by the target process and refuses a capture when it sees an unrelated active session.

```sh
portable_dsp_c_wasapi --capture-process PID PROCESS.f32le --packet-clock --event-wait --announce-ready --isolated-endpoint-output ENDPOINT.f32le
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 PROCESS.json PROCESS.f32le HOST.project --endpoint-receipt ENDPOINT.json --endpoint-pcm ENDPOINT.f32le
```

The probe prints a process receipt with a nested endpoint receipt. Save that nested object separately for the comparison command. Compare the three audio streams and inspect each capture's packet flags. A report can retain a mismatch, an all-zero capture or a packet discontinuity as an observation. Treat the endpoint as an audio-engine observation upstream of the physical output.

###### Run the two observers independently

Use the endpoint-only command to establish an endpoint baseline. Compare that receipt and PCM with the master tap by selecting the endpoint capture kind. The process-only baseline uses the process capture command and the default comparison mode. For a simultaneous comparison in separate observers, start both capture commands for the same host process and wait for both readiness messages before playing.

```sh
portable_dsp_c_wasapi --capture-isolated-endpoint PID ENDPOINT.f32le
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 ENDPOINT.json ENDPOINT.f32le HOST.project --capture-kind endpoint
```

###### Hand the selected sidechain inputs to a DAWproject receiver

Preview the handoff before writing a DAWproject. The two Float32 WAVs carry the program and detector inputs on the same sample clock. The detector track imports muted. The report identifies the original connection and native state and lists what remains in the OSTFP. Approve that exact report to write the file. [DAWproject specification and schemas](https://github.com/bitwig/dawproject#format-specification)

```sh
python examples/sdk/export-sidechain-dawproject.py PROJECT.ostfp ROUTE DEVICE clap PLUGIN PORT --frames 3000 > preview.json
python examples/sdk/export-sidechain-dawproject.py PROJECT.ostfp ROUTE DEVICE clap PLUGIN PORT --frames 3000 --accept preview.json --output HANDOFF.dawproject > export.json
```

In the receiving DAW, take the detector out of the audible mix, unmute it, and connect it only to the effect's auxiliary input. The exported detector WAV already incorporates the saved detector gain. In one Windows x64 DAW the muted import and detached route matched the dry input. After setting the route in the host, the active, Undo-restored and fresh-process reopened WAVs matched the reference across 3,000 frames and were byte-identical to one another.

```sh
python examples/sdk/check-sidechain-dawproject-receiver.py PROJECT.ostfp export.json HANDOFF.dawproject \
  --host-build "Name, version, OS and architecture" --muted-import MUTED.wav --active ACTIVE.wav --detached DETACHED.wav \
  --undo UNDO.wav --reopened REOPENED.wav --saved-project ACTIVE_PROJECT --undo-project UNDO_PROJECT --reopened-project REOPENED_PROJECT
```

###### Replay the saved DAWproject sidechain route

Gather the files below in one directory. Each project file contains the receiving host's saved bytes, paired with a Float32 WAV. Capture the reopened phase from a new host process.

```text
source.ostfp
handoff.dawproject
export.json
routing.json
{muted-import,active,detached,undo,reopened}.project
{muted-import,active,detached,undo,reopened}.wav
```

The routing observation uses the following fields. Use byte length and SHA-256 for each file identity. Take the archive identity, DAWproject identity and sample clock from the export report. Keep both track IDs stable across all five phases.

```text
format = "OSTF-SidechainDawprojectRouting-1"
archive, dawproject = {byteLength, sha256}
clock = {sampleRateHz, startFrame, frames}
host = {name, version, os, architecture}
phases.{mutedImport,active,detached,undo,reopened}:
    project, pcm = {byteLength, sha256}
    tracks = {program, detector}
    detector = {output, muted, faderGainDb, pan, otherDestinations}
    device = {format, pluginId, state: {byteLength, sha256}} | null
    route = {sourceTrackId, destination, tapPoint} | null
```

At import the detector is muted and routed to the main output. After import it is unmuted with its main output disconnected. In all five phases its fader is at 0 dB, its pan is centered, and it has no additional destinations. The device is absent on import. The three connected phases use the same detector track ID, device-sidechain destination and postFader tap. The route is null on import and after disconnecting the sidechain.

```sh
python examples/sdk/replay-sidechain-dawproject-receiver.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --sidechain-dawproject-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

Verification recalculates the dry and active references from the source OSTFP, compares all five WAVs and checks that the receiver's routing observation identifies the exact saved project and WAV for each phase. The native projects are retained as opaque evidence. The observation is reported by the receiver, so a reviewer can independently inspect the native saves with that host. [Replay script](../../../../examples/sdk/replay-sidechain-dawproject-receiver.py)

### Seek, latency-matched bypass and tail

A two-Visit score repeats the same source ticks across a tempo change. At 48 and 96 kHz, check source placement at each rendered frame and reject the first frame outside the plan. The runner schedules gain changes from the returned Visit clocks.

During bypass the dry signal goes through a matching delay while the wet path continues to process. Exact seek reconstruction replays and discards the prefix. The reset test starts at the same frame with cleared delay and gain state. Once the plan ends, the host feeds zeros for the delay tail.

Python calls the existing ABI 1 gain smoother and fixed delay. JavaScript reopens the OSTFP and independently calculates the expected PCM. Compare the continuous render, replayed suffix, reset output and tail separately. This example covers offline PCM and uses a host-selected hard bypass policy. Continuous audio callback timing and independent DAW behavior require separate evidence.

```sh
python sdk/portable-dsp/examples/c-api/check_transport_seek.py PATH_TO_SHARED_LIBRARY examples/sdk --export artifacts/transport-seek
node examples/sdk/check-transport-seek.mjs artifacts/transport-seek
```

[Score](../../../../examples/sdk/transport-seek.ostf) · [Input vectors](../../../../examples/sdk/transport-seek-vectors.json) · [Native seek runner](../../../../sdk/portable-dsp/examples/c-api/check_transport_seek.py) · [JavaScript seek verifier](../../../../examples/sdk/check-transport-seek.mjs)

The prepared C++ heap check also runs gain and two fixed delays together across a bypass transition, a tail block and the first block after an off-callback reset. On Windows x64 the probe counted zero C++ allocations or frees in those processing blocks.

## Tools acceptance

Build the TypeScript SDK and run the companion edit check from the repository root. It creates its fixtures from the published examples and reports preview, save, reopen, Undo, and concurrent-save results. The retained report records the SDK and host fingerprints, project digests, and rejection reasons.

```sh
npm run build --prefix sdk/typescript
python examples/sdk/tools-editing/check_companion_edits.py --artifacts artifacts/tools-companion
python examples/sdk/tools-editing/check_companion_edits.py --verify artifacts/tools-companion
```

The reference cases cover a Production route with a bound attachment, active Expression, and a split requested on a score with lyrics. The acceptance check compares JSON requests by meaning and checks attachments and restored projects byte for byte.

The replay command uses the retained report and project files to recheck the edit results without starting a Tool or a host. The directory can be moved. With `--summary`, replay returns the capture report digest, capture platform, replay platform and verified counts as JSON.

Use the project preflight with the host and Tool descriptions, the captured selection, and the exact project SHA-256 recorded when the user selected the target. The report records the score version, package version when applicable, proposal revision 1 and the identities of the prepared input and request. A changed project, unresolved selection, or withdrawn live capability produces a structured refusal. A successful result covers preparation or eligibility to request a proposal. The host still validates the reply and controls Apply and Undo.

Before requesting a velocity change, scale addition or note split, the reference hosts use the SDK's common package inspection. A simple Production route with a bound attachment passes. Active Expression produces a document path and the reason code `expression-state` before the host contacts the Tool.

For note splits, the host also checks the source score and selected notes with an empty split proposal in memory. For example, the current writer requires review when the score contains lyrics. This check covers source and selection restrictions. Actual strokes, their effects on extensions, and commit freshness are checked when staging the reply. The Python preflight reports the hash of its own request serialization.

With the same Tool and a package containing that Production route, the JavaScript and Python reference hosts issued the prepared request, changed note velocity from 100 to 90, saved and reopened the edited score. Both updated the score and Production bindings, preserved the attachment byte for byte, and restored the original OSTFP bytes with Undo. Both reference hosts also stop before contacting the Tool when the dependency check requires review. They return the same document path and reason as the read-only preflight, with the project bytes and Undo state unchanged.

```sh
python examples/sdk/tools-editing/preflight_project_edit.py SCORE.ostf SELECTION.json HOST.json TOOL.json --project-sha256 PROJECT_SHA256 --host-feature edit-transaction
python examples/sdk/tools-editing/preflight_project_edit.py SCORE.ostfp SELECTION.json HOST.json TOOL.json --project-sha256 PROJECT_SHA256 --host-feature edit-transaction --runtime-description CAPTURED_DESCRIPTION.json
```

Use the existing Editing Profile checker with the same Python Tool against the JavaScript and Python reference hosts. It verifies source selection, accepted or refused edits, capture before Apply, Save, reopen and host-owned Undo for standalone Core and OSTFP. Use the startup checker for descriptor scanning, static-to-live capability negotiation and launch refusals over framed standard I/O. [Editing Profile](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [Two-host instructions](../examples/sdk/tools-editing/README.md) · [Discovery handoff](../examples/sdk/tools-editing/README.md#reproduce-the-reference-reports)

```sh
python examples/sdk/tools-editing/check.py --stdio-tool python --require-preview --require-preview-apply --require-preview-stale --require-undo-conflict --require-capability-refusal --evidence artifacts/adoption-tools.json --artifacts artifacts/adoption-tools
python examples/sdk/tools-editing/check.py --stdio-tool python --require-preview --require-preview-apply --require-preview-stale --require-undo-conflict --require-capability-refusal --verify-evidence artifacts/adoption-tools.json --artifacts artifacts/adoption-tools
```

The stale-preview case captures a valid preview and then saves a competing edit before Apply. The reference file host reports a changed source hash. The SQLite host reports a changed project revision. In both cases the host refuses Apply, preserves the competing project's bytes and leaves Undo depth unchanged. The retained report includes the proposed preview, the working project at preview time and the diagnostic location.

The SQLite revision replay covers two competing saves before Apply. The first changes the project and the second restores its original bytes. The host still refuses the preview captured at revision 1 when the store reaches revision 3. After reopening the store, a fresh preview can apply the same proposal and Undo returns the original bytes at revision 5. This check applies to hosts that provide a durable project revision.

```sh
python examples/sdk/tools-editing/check_sqlite_preview_revision.py artifacts/preview-revision
python examples/sdk/tools-editing/check_sqlite_preview_revision.py artifacts/preview-revision --verify
```

### Check a Tool's velocity proposal in a native project

The bridge binds the Core clip and its two note IDs to a stable native take ID and a snapshot at 960 PPQ. Use the host's native editing and Undo APIs. Before writing, compare the take ID, note positions, channel, pitches and velocities with the preview snapshot. Save after Apply, reopen in a fresh process and observe the take again. Also observe Undo and a competing native edit that changes the selection before Apply. The retained project files are hashed alongside the observed snapshots.

The verifier re-encodes the negotiated Editing Profile request and stages the proposal using the SDK. It checks the native velocity change from 100 to 90, the unchanged second note at 96, the saved and reopened values, Undo and the competing edit's retained value. The bridge covers one bounded note operation. The native host supplies its own project and Undo, and the companion script supplies the OSTF mapping and Tool negotiation.

```text
source.ostf, preview.ostf, preview-working.ostf
description.json, request.json, proposal.json
before.csv, before-apply.csv, applied.csv, reopened.csv, undone.csv, stale.csv, stale-after.csv
before.project, applied.project, undone.project, stale.project, stale-diagnostic.json

CSV line 1: stable native take ID
CSV lines 2–3: start tick,end tick,channel,pitch,velocity
```

```sh
python examples/sdk/tools-editing/check_native_velocity_edit.py CAPTURE_DIRECTORY HOST_EXE
python examples/sdk/tools-editing/check_native_velocity_edit.py CAPTURE_DIRECTORY HOST_EXE --verify-report REPORT.json
python examples/sdk/tools-editing/check_native_velocity_edit.py FIRST_DIRECTORY FIRST_EXE --peer SECOND_DIRECTORY SECOND_EXE
```

Peer comparison requires distinct host binaries and byte-identical source, Tool description, request, proposal and preview. Each host's native project files and observed notes are checked separately. If a capture includes `stale-undone-control.csv`, one native Undo after the refused Apply must reverse the competing edit.

### Verify a native note split as one undoable edit

Prepare the detached proposal and its two note lists. The selected note becomes two strokes at 960 PPQ, with a gap from ticks 480 to 960. Apply both strokes under one native undoable action. Keep the same snapshots as for the velocity exercise, allowing three rows after Apply and reopen. Include the snapshot after undoing the competing length change. The verifier checks the gap, velocity of each stroke, the untouched note, stale refusal and restoration of both original notes.

```sh
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY --prepare
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY HOST_EXE
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY HOST_EXE --atomicity-control CONTROL_DIRECTORY SECOND_HOST_EXE
```

On Windows x64, REAPER 7.86 preserved the split after saving and reopening. A single native Undo restored the original. A competing length edit was preserved when the stale split was refused. The separate note-edit and note-add commands tested in Transit 0.7.6 reached the same notes. Its first Undo left the shortened original note and its second restored it. The control records the intermediate result so separate commands cannot satisfy this one-Undo acceptance case. This example uses a Core preview bridged to native edits.

An independent host can also prepare the edited clip away from the target and use a single native replacement action. Measure the target track, clip, extent, note list and native Undo history before staging, after applying, on reopen and after Undo in the editing session. A replacement may allocate a new native clip ID. An adapter should choose this route only when the clip's native identity and dependent links allow replacement.

```sh
python examples/sdk/tools-editing/check_native_note_split.py IN_PLACE_CAPTURE FIRST_HOST_EXE --replacement-peer REPLACEMENT_CAPTURE SECOND_HOST_EXE
```

The replacement capture includes the same source, preview and wire bytes. Its clip replacement receipt contains host executable identity, phase observations and digests of the saved native projects and host logs. In Transit 0.7.6, a prepared clip on a staging track was pasted over the target with one Paste entry. Reopening in a fresh process preserved the replacement. Undo in the editing session restored the original clip ID and both notes. An independently placed mono WAV retained its clip position, and the imported Float32 samples matched the PCM16 source exactly. This run exercises the native replacement and Undo through a bridge from the OSTF proposal.

```text
clip-replacement.json
  hostExecutable, nativeArtifacts
  phases[before, copy, applied, reopened, undone, stale, stale-after, stale-undone]
    ppq, sampleRateHz, undoHistory, canRedo
    target, staged = {trackId, clipId, name, start, end, notes}
    audio = {trackId, clipId, start, end}
stale-diagnostic.json
native-audio.wav, imported-audio.wav
```

Use the clip replacement preflight with the host's captured project, track and clip IDs and a state token that changes when the target or its dependencies change. Supply the current reference inventory and its coverage. The reference allows the replacement only when the token still matches and a complete inventory finds no dependents. The host must keep that predicate true until the native write, using its own transaction boundary. A host that can update dependent references atomically can verify that richer path separately.

```text
SELECTION_JSON = {projectId, stateToken, trackId, clipId}
CURRENT_JSON = {projectId, stateToken, trackId, clipId, referenceCoverage, references}
referenceCoverage = complete | partial | unavailable
references[] = {kind, id}
```

```sh
python examples/sdk/tools-editing/preflight_clip_replacement.py SELECTION_JSON CURRENT_JSON
python -m unittest discover -s examples/sdk/tools-editing -p test_preflight_clip_replacement.py
```

In the Transit test, an unguarded Paste left the former group member behind while the new clip had no group. The preflight blocked a known group, unavailable dependency coverage and a group added after preview. In each refusal, the observed clips and Undo history stayed as they were immediately before Apply.

To verify an in-place split with a native group, capture the MIDI target and an audio peer in the same group. Retain each item's native ID, its take ID and its group ID at preview, Apply, reopen and Undo. Change only the peer's group after preview for the conflict case. The adapter checks the group before issuing a note edit. Its refusal must preserve the competing membership and leave the Undo stack intact.

```text
group-{before,before-apply,applied,reopened,undone,stale,stale-after,stale-undone}.csv
Each file has two rows: target or peer, item ID, take ID, group ID
group-stale-notes.csv, group-stale-diagnostic.json, group-stale.rpp
audio-{before,applied,reopened,undone}.csv, native-audio.wav
```

```sh
python examples/sdk/tools-editing/check_native_note_split.py GROUPED_CAPTURE HOST_EXE --grouped
```

REAPER 7.86 on Windows x64 preserved the target and peer IDs and group across save, a fresh-process reopen and one Undo in the editing session. The grouped peer retained its 48 kHz audio placement and source crop. A competing group change was refused while the note data still matched the original preview.

The grouped fixture can obtain its proposal from the real Editing Profile VST3 on demand. The DAW adapter captures the native notes, group and project change counter before requesting the proposal. It calls a separate fixture process on the editing path. That process negotiates with the module and returns the validated note projection. The adapter compares the current counter, notes and group with the selection before opening a single Undo block. Verification binds the live snapshots and returned projection to the descriptor, request, proposal and binary digests.

```sh
python examples/sdk/tools-editing/check_native_note_split.py PROPOSAL_DIRECTORY --prepare --vst3 PROFILE_LOADER PROFILE_MODULE --selection-folder HOST_SNAPSHOTS
python examples/sdk/tools-editing/check_native_note_split.py GROUPED_CAPTURE HOST_EXE --grouped --vst3 PROFILE_LOADER PROFILE_MODULE
```

```text
HOST_SNAPSHOTS: selected-notes.csv, selected-group.csv, selected-revision.txt
PROPOSAL_DIRECTORY: source.ostf, preview.ostf, preview-working.ostf, description.json, request.json,
                    proposal.json, split-projection.csv, vst3-selection.json
GROUPED_CAPTURE: all of the above plus the native group evidence,
                 host-transport.txt, before-apply-revision.txt, applied-revision.txt
```

### Project a bounded scale addition onto a native key lane

The bounded key-signature example projects one validated `edit-scale` addition into an existing host key lane. The saved 48 kHz native project has a preceding C-major key and a G-major change at the closing boundary. At 120 BPM and 960 score PPQ, the reference Tool's A-natural-minor range [480, 960) maps to frames [12,000, 24,000). Transit saves the new A-minor key at 12,000 while preserving the closing G-major key and an unrelated note. Its single native Undo and Redo, and a separate-process reopen, reproduce the observed state. The Core candidate is saved as a separate artifact. The adapter refuses a changed saved snapshot, a missing closing key, and a scale outside the measured projection.

```sh
python -B examples/sdk/tools-editing/check_bounded_key_projection.py CAPTURE_DIRECTORY
```

The two-host comparison uses the same request, Tool proposal and saved Core candidate. Transit projects the key into its project key lane. REAPER 7.86 projects it into MIDI key-signature metadata in a dedicated take. Both adapters preserve the earlier C-major key, the G-major key at the range boundary and the unrelated MIDI note across Save, Undo, Redo and a fresh-process reopen. The shared projector accepts the exact tonic, accidental and scale pattern that each adapter declares. It refuses fractional frame boundaries. Concurrent edits still require a host-owned revision check at commit.

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE
```

The REAPER reference also checks the project, native project revision, take ID and MIDI bytes immediately before starting its Undo transaction. A competing D-major change makes the approved A-minor proposal stale. The host refuses it and preserves the competing edit and the existing history. Undoing the competing edit restores the original MIDI bytes and advances the native revision, so the old proposal is still refused. A fresh preview can then be applied and saved as one Undo step. The guard runs on the host thread without yielding between the check and the edit.

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE --require-commit-guard
```

Require a host-owned guarded transaction before applying a reviewed key edit. The helper passes the reviewed project ID, revision, snapshot digest and proposed key to one host callback. The callback compares and commits within the same host transaction. The helper returns the Core candidate for separate storage after a successful commit. A host without the capability gets a machine-readable refusal before any edit is sent. In the Transit 0.7.6 capture, the ordinary key command ignored an extra expected revision and overwrote a competing key. The guarded route preserved that change and its Undo history.

```sh
python -B examples/sdk/tools-editing/check_unguarded_key_host.py CAPTURE_DIRECTORY
```

The Python-to-host reference sends the reviewed key edit to REAPER through an isolated local capture directory. The host rejects the old preview after a native edit and Undo have advanced the revision, even though the key bytes match again. A fresh request commits with one Undo entry and a new revision. The replay checks the Python requests, the native receipts, the refused project's unchanged key and history, and the accepted project's saved MIDI and reopen. This fixture exercises one bounded MIDI key-signature operation.

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE --require-bridge
```

Pass the two capture directories to the SDK acceptance matrix with `--tools-native-key-bridge-evidence`. The matrix keeps the inputs needed for replay and rechecks the native requests and receipts when verifying the output from a different directory. With no pair supplied, this optional check reports `not-run`.

```sh
python -B examples/sdk/check-sdk-adoption.py OUTPUT --omit-tools --released-handoff-contract --python-site PYTHON_SITE --npm NPM_PACKAGE --tools-native-key-bridge-evidence TRANSIT_CAPTURE REAPER_CAPTURE
python -B examples/sdk/check-sdk-adoption.py OUTPUT --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

### Discover an installed Tool from a native selection

The reference velocity fixture accepts a native note snapshot and a host-local configuration containing the portable Tool reference, explicit search roots and a local approval. It scans the descriptors, resolves the saved version range and negotiates the live capability over framed standard I/O. The DAW adapter checks its native selection again before applying the staged change. Only the DAW saves and undoes the native project.

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE
```

```text
LOCAL_CONFIG = {reference, approval, toolDiscovery: {roots, target}}
SELECTED_NOTES_CSV = take ID on the first row, then start, end, channel, pitch, velocity
CAPTURE = native note and project evidence plus tool-preview, native-history.json,
          after-preview.csv, approval-before.csv, approval-after.csv and changed-package
```

Transit 0.7.6 selected the approved Tool from three descriptors for the saved reference, received the proposal, and changed velocity from 100 to 90 with one native edit. A fresh process read back the saved velocity and one Undo in the editing session restored 100. When the installed package bytes changed, the adapter required renewed local approval before launching the Tool. The native notes and Undo history stayed unchanged during that refusal.

The reopened-project exercise reads the portable Tool reference from native project state. The local configuration supplies search roots and approval independently. The same saved project is opened from another directory, and the matching Tool is discovered in a different installation root. The adapter checks the reference after Apply, reopen and Undo. In the no-approval case, the descriptor resolves and the saved reference remains readable while Tool launch and the native edit are refused.

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV --project-reference EXPORTED_REFERENCE_JSON
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --reopened-reference
```

```text
LOCAL_CONFIG = {approval, toolDiscovery: {roots, target}}
CAPTURE also includes relocated.project, discovery-response.txt, approval-response.txt,
  reference-{saved,before-apply,applied,reopened,undone,approval-before,approval-after}.json,
  approval-{notes,undo}-{before,after}.txt and no-approval/tool-preview
```

### Hand off a draft Tool reference in OSTFP

The handoff example reads an optional draft Tool reference document by instance ID. It checks the member digest and the enclosing project ID before resolving the installed package. Two host adapters exercised the handoff on Windows x64. The source reference came from a saved REAPER project. The recipient used the exact packaged Score and its own search roots and approval to obtain a proposal for Transit. With only an incompatible Tool version installed, the recipient retained the unresolved reference, note data and native Undo history.

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV --ostfp-reference PACKAGE INSTANCE_ID
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --ostfp-handoff PACKAGE INSTANCE_ID
```

The draft companion remains optional opaque metadata. The handoff adapter reads the archive and stages a proposal against the selected Score. The DAW applies and saves the native edit. The original OSTFP, bound audio, Production document and reference bytes stay intact in both discovery outcomes.

The draft package writer defaults to staging a velocity edit in a new OSTFP. It checks the input archive identity and declared operation, verifies the project-bound reference document, and uses the scoped SDK writer for the Score and affected Production binding. It retains the exact reference and media bytes. Additional unknown dependencies remain subject to the SDK writer's checks. An edit with no velocity changes returns the original archive bytes.

```sh
python examples/sdk/tools-editing/stage_ostfp_reference_velocity.py SOURCE_OSTFP SELECTION_JSON PROPOSAL_JSON CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --expected-sha256 SOURCE_SHA256
node examples/sdk/tools-editing/stage-ostfp-reference-velocity.mjs SOURCE_OSTFP SELECTION_JSON PROPOSAL_JSON CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --expected-sha256 SOURCE_SHA256
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --ostfp-handoff SOURCE_OSTFP TOOL_INSTANCE --staged-candidate CANDIDATE_OSTFP
```

The independent Python and JavaScript examples produce equivalent Manifests and byte-identical Score, Production, Tool reference and asset members from the same input and proposal. Compare the parsed Manifest and the member bytes separately from ZIP serialization. Check that a stale input digest, an absent instance or an unrelated opaque dependency produces no candidate. Use a new output path for each run.

The reference transaction stores the staged archive against an expected checkpoint revision. A fresh Python process reopened the candidate staged by JavaScript. Undo restored the exact original archive while the committed revision still matched, and a newer accepted edit survived refusal of an older Undo.

Both staging commands also accept `--operation split-notes`. Use the same captured selection and proposal in each command. The host can record its reserved IDs in the selection's `newNoteIds` array, in the order consumed by the existing split writer. The SDK rejects collisions and incorrect counts. With the same IDs, the two results can be compared member by member even when ZIP serialization differs. The native Apply guard still checks the hash of the exact candidate that was staged for that host.

External hosts retain their own confirmation, transaction and Undo implementation. Record the host and Tool builds, SDK build, OS, architecture, transport and profile revision. Preserve the input, proposal, saved output and Undo evidence. Compare musical content separately from exact byte preservation. Use the native adapter tests for format-specific claims and the independent host adapter for third-party evidence.

A host can embed the complete OSTFP as project-owned data and include it in the same Undo entry as the native note edit. A Windows x64 host experiment saved and reopened both the edited and undone native project in separate processes. The edited project contained the exact staged archive. Undo restored the exact original archive and original notes. The adapter also rejected a stale portable preview when only the embedded archive had changed. The verifier can export the reopened archive to a new standalone file on a filesystem that supports hard links.

```sh
python examples/sdk/tools-editing/check_embedded_archive_velocity.py CAPTURE HANDOFF SOURCE_OSTFP CANDIDATE_OSTFP COMPETING_OSTFP --instance-id TOOL_INSTANCE
python examples/sdk/tools-editing/check_embedded_archive_velocity.py CAPTURE HANDOFF SOURCE_OSTFP CANDIDATE_OSTFP COMPETING_OSTFP --instance-id TOOL_INSTANCE --export-reopened EXPORTED_OSTFP
```

Record a CSV and an OSTFP per phase in the capture directory. Use before, applied, reopened-applied, undone, reopened-undone and stale as basenames. Each CSV begins with the stable native take ID on its own line, followed by the note rows as start, end, channel, pitch and velocity. The stale capture must retain the competing archive and the original native notes.

For a DAW whose save drops unrecognized project fields, keep the OSTFP as a standalone file. The receiving adapter reads the saved Tool reference, obtains a new edit proposal, and stages the OSTFP separately. The host applies the native note edit and owns its Undo. The verifier compares the independently reopened notes and the verified candidate before exporting to a new file. The original OSTFP remains available after a native Undo. An export describes the saved revision that was checked.

```sh
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --export-reopened EXPORTED_OSTFP
```

Use the same CSV layout and capture before, preview-native, applied, reopened-applied, undone and reopened-undone. Supply selection.json, the Tool proposal and both preview scores under preview, and receipt.json with the source and staged archive bindings and the before, applied and undone history lists.

If the application requires an export to describe a particular saved native project, record the exact project file that the host opened for the reopen observation. Then supply the current saved project and a fresh native note snapshot before writing the separate OSTFP.

```sh
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP \
  --instance-id TOOL_INSTANCE --record-native-save SAVED_PROJECT > NATIVE_SAVE_JSON
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP \
  --instance-id TOOL_INSTANCE --require-native-save NATIVE_SAVE_JSON CURRENT_PROJECT CURRENT_NOTES_CSV \
  --export-reopened EXPORTED_OSTFP
```

The host supplies the association between the original native save and the captured notes. The optional gate checks the exact saved file and the current note values. Saving the native project again can change its file identity even when Undo restored the same notes. The verifier reports the conflicting identity before publishing and the host remains responsible for coordinating edits during export.

#### Replay independent DAW save and export evidence

Keep the files below in a single evidence directory. The portable selection contains only operation, mode, target, noteIds, startTick and endTick.

| Location | Contents |
| --- | --- |
| Root | source.ostfp, candidate.ostfp, exported.ostfp, native-save.json, and the standalone archiveEditPreflight object as preflight.json |
| capture/ | The six native CSV snapshots, selection.json, receipt.json, and the proposal and two Scores under preview/ |
| accepted/ | The observed saved project as project.bin and the observed notes as notes.csv |
| notes-changed/ and project-changed/ | The corresponding project.bin and notes.csv plus each export refusal as refusal.json |
| origin.json | Version 1 with instanceId, hostBuild, os, architecture and hostExecutableSha256 from the recording host |

```sh
python examples/sdk/tools-editing/replay_native_save_export.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-native-save-evidence EVIDENCE --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

The replay rechecks the Tool proposal, the observed native Undo and reopened notes, and the byte identity of the separate OSTFP export. It also reproduces both stale-save diagnoses and verifies that the refused cases have no retained export. The source identity comes from the recorder. The replay runs without the original DAW and uses the installed Python SDK.

To compare two receivers, pass the second directory with `--peer`, or add `--tools-native-save-peer-evidence PEER` to the matrix. Both captures must replay, record distinct host binaries, and agree on the selection, proposal, note velocities and OSTFP bytes. Each host keeps its own native project and take identities.

A host which exposes only the top Undo and Redo actions can record historyScope as observed-native-undo-head-and-redo, and redoTop as the edit that was undone. In this case before contains at most the observed prior Undo head. The REAPER and Transit captures used these different history views and exported identical OSTFP bytes.

The reference adapter can require a save mode before starting a Tool. List the available capabilities in the local archiveEditFeatures array. Both modes require edit-transaction. The embedded-project mode requires project-owned-ostfp and shared-archive-note-undo. The standalone-export mode requires standalone-ostfp-export. The adapter reports missing features without switching between modes. Base the declaration on behavior verified in the receiving host.

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode standalone-export
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --archive-preflight PREFLIGHT_JSON --export-reopened EXPORTED_OSTFP
```

The preview writes tool-preview/staged.ostfp and tool-preview/archive-edit-preflight.json. The export checker can require a standalone preflight whose source and candidate bindings match the captured edit. The preflight report records the requested mode and byte identities. The host still verifies freshness and performs its own commit and Undo.

#### Replay audited Project Sync captures

Enable native wire exports, storage revisions and the host transaction audit when running the acceptance example. Pass its report, exports directory and original host log to the adoption matrix. [Project Sync host acceptance example](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --tools-project-sync-evidence REPORT EXPORTS HOST_LOG
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The matrix retains the Tool descriptor, request and proposal, the Project Sync trace, all seven OSTFP exports and the host transaction log. Replay checks them against the selected edit, the observer view, saved storage revisions, Undo, Redo and reopen, including the stale, denied and retired proposals. The host executable hash is recorded in the report. Verify the executable and the source of the log separately when qualifying an independent DAW. The matrix replays data and needs no host executable or plug-in binary.

Pass the isolated installation paths with `--python-site` and `--npm` on both matrix commands to exercise the installed SDK. The distribution workflow is configured to capture the audited Windows reference run and reverify its data on Linux. The standalone replay command can require the same source commit and checker used for capture.

```sh
python examples/sdk/tools-editing/replay_project_sync_capture.py REPORT EXPORTS HOST_LOG --source-commit COMMIT
```

#### Publish Project Sync from native DAW transactions

The Python acceptance driver uses the existing Project Sync host and clients for subscriptions. A backend supplies the DAW's own edit, Undo, Redo, save and reopen operations. It returns a native revision, the embedded OSTFP and the pitches and velocities read back from the selected clip. The driver checks the native notes against the matching Score before publishing notices. Each saved checkpoint carries a storage revision taken from the native save, separate from the open project's Project Sync revision.

```mermaid
flowchart LR
  T["VST3 Tool"] -->|"Negotiated velocity proposal"| B["DAW backend"]
  B -->|"Edit, Undo, Redo or reopen"| P["Native notes and embedded OSTFP"]
  P -->|"Observed notes and archive"| H["Project Sync host"]
  H -->|"Revision notice and scoped reply"| E["Editor Tool client"]
  H -->|"Revision notice and scoped reply"| O["Observer Tool client"]
  P -->|"Saved checkpoint"| S["OSTFP export and storage revision"]
```

The Windows x64 REAPER 7.86 capture used a separate VST3 loader for the Tool messages and an isolated DAW process for native operations. The MIDI velocity and embedded archive changed in one native history entry. Undo restored both and Redo restored the edit. A fresh DAW process reopened the saved project. The observer narrowed its view to pitch and continued to receive revision notices. A reply for its old scope and an edit from the prior project instance were refused. This test uses Python Tool clients for the scoped reads and observes one serialized edit, Undo and Redo sequence.

To use the driver from an adapter, call `native_project_sync.capture` with the working OSTFP bytes, the case object and the export directory provided by the checker. Its backend methods are listed in the driver. Use distinct instance IDs when reopening, and check the native revision within the same serialized operation that applies an edit or history change. The checker command above accepts the resulting exports and host transaction log.

#### Replay a native edit made after a Tool preview

The conflict fixture opens at velocity 100. A Tool proposes 90, but the DAW applies and saves an independent edit to 75 before the first proposal is submitted. The native transaction receives the preview revision and refuses it with `SDK.STALE_ARTIFACT`. The recorded note, embedded OSTFP, Undo and Redo heads and storage revision match the state before refusal. A fresh VST3 request reads 75 and proposes 65. Undo returns to 75, Redo restores 65, and a fresh process reads 65 from the saved project.

A separate JavaScript Tool client with no OSTF SDK dependency reads only pitch over standard input and output in this fixture. It receives the DAW-routed notices after the competing edit, refreshed edit, Undo and Redo, even though pitch stays at 77. It rejects a reply older than the requested revision and ignores messages carrying the retired subscription after project reopen. The refused edit sends no update.

Replay the capture with the same SDK and the independent client. The verifier checks both VST3 requests and proposals, the native revisions and checkpoint bytes, and the pitch-only exchanges. This is a separate acceptance scenario. The version 5 Project Sync trace keeps its existing fields.

```sh
python examples/sdk/tools-editing/native_project_conflict.py CAPTURE --observer node examples/sdk/tools-editing/project-sync-pitch-observer.mjs
```

#### Verify two editors working from the same revision

The two-editor fixture connects a VST3 Tool through the loader and a separate JavaScript editor over standard input and output. Both prepare a proposal from project revision 1. The JavaScript editor is granted the first note only, while the VST3 Tool receives the selected clip notes. The adapter binds each subscription to its client channel and checks the operation, note IDs and revision before requesting a native edit.

```mermaid
sequenceDiagram
  participant A as VST3 Tool
  participant H as DAW adapter
  participant B as JavaScript Tool
  H->>A: Revision 1, selected notes
  H->>B: Revision 1, first note
  Note over A,B: Both prepare a proposal for velocity 100
  B->>H: Apply 75 from revision 1
  H-->>B: Committed native edit, revision 2
  A->>H: Apply 90 from revision 1
  H-->>A: SDK.STALE_ARTIFACT
  H->>A: Refresh revision 2, velocity 75
  A->>H: Apply 65 from revision 2
  H-->>B: Revision 3, refresh to velocity 65
```

In the REAPER 7.86 capture, the adapter refused edit requests from the read-only channel, including an attempt to use the editor's subscription ID. It also refused the JavaScript editor's attempt to change the second note. The stale request failed at the Project Sync gate and a simulated already-dispatched copy failed at the native revision guard. Undo returned to the first accepted value, 75. Redo restored 65, and a fresh DAW process reopened the project at that value. The previous subscription could no longer submit edits.

The VST3 Tool also retried with a current revision and a proposal ID already committed by the JavaScript Tool. The adapter returned `SDK.IDEMPOTENCY_CONFLICT` without creating another native history entry.

The standalone replay checks the two proposal envelopes, the authorization refusals and the native checkpoints. With the editor command it also reruns the recorded JavaScript exchanges. The fixture serializes commits on the DAW side while both proposals can remain outstanding.

```sh
python examples/sdk/tools-editing/native_project_two_editors.py CAPTURE --editor node examples/sdk/tools-editing/project-sync-velocity-editor.mjs
```

To retain this case in the adoption matrix, first attach the original native executable's fingerprint and the recorded DAW build. The verifier retains the portable exports, Tool wire messages, editor transcript and native observation log. Its offline replay checks the refused native submission, the Undo and Redo history heads, and the readback from the second DAW process. The summary identifies the recorded host separately from the platform that replays the data.

```sh
python examples/sdk/tools-editing/replay_native_two_editors.py CAPTURE --host-evidence HOST_EXECUTABLE --host-build "DAW name, version, OS and architecture" --retain EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-native-two-editors-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

#### Require a revision check inside native Apply

The draft embedded-edit example can require `native-revision-guard` in the host's `archiveEditFeatures`. This capability means the native host checks the expected project revision inside the same serialized transaction that updates the notes and project-owned OSTFP. A host with shared Undo alone can use the existing serialized example. Enable the guarded option when proposals can outlive the state from which they were prepared.

Pass `--require-native-revision-guard` when preparing a bound embedded-project preview. If the capability is absent, the adapter returns `TOOLS.ARCHIVE_HOST_FEATURE_UNAVAILABLE` with the Tool instance, the capability path and the missing feature before launching the Tool. A prepared binding retains the requirement for Apply. A live revision mismatch returns `SDK.STALE_ARTIFACT` at `/project/revision`. Even an eligible Apply preflight leaves the actual revision comparison and commit to the native transaction.

The bounded Implementation Profile offer can declare the draft feature `org.ostf.draft.archive-edit.native-revision-guard.v1`. A matching declaration allows the adapter to proceed to live checks. Existing offers, standalone exports and unguarded previews keep their current behavior. In the native tests, the REAPER adapter exercised the guarded path and the Transit public-command adapter stopped before preview when the required host capability was absent.

Replay the capture with the published Python SDK 1.0.0 and the independently reviewed SHA-256 of `guarded-apply-capture.json`. The capture contains the original and candidate OSTFPs, the native selection, the revision binding and the Tool's framed stdio conversation. The checker verifies the one-note velocity change, exact preservation of unrelated members, the updated Score and Production bindings, and the host's eligibility and refusal decisions. It also supplies an obsolete revision to confirm that Apply preflight returns `SDK.STALE_ARTIFACT`.

```sh
python examples/sdk/tools-editing/replay_guarded_archive_apply.py CAPTURE --manifest-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --tools-guarded-archive-apply-evidence CAPTURE REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The replay covers a recorded preview and the Apply preflight decision. A native commit, Undo and Redo require the separate host transaction captures. The replay adds a reference check and uses the existing SDK 1.0.0 API.

The two-editor adapter binds its grants to the attached native project instance. If another instance becomes active at the same native revision, Apply, Undo and Redo return a stale-artifact diagnostic before sending a mutation. A proposal whose velocities already match the selected notes leaves the history and Project Sync revision unchanged. The receiving DAW still checks the native revision atomically when it commits.

For the stricter capture, enable require_instance_guard and advertise native-project-instance-guard only when the receiver supports mutate_project. That method accepts the operation, attached instance and expected revision together. It checks both against the active project in the same native execution step as the edit or history action. A switch after the preflight read must leave the replacement project, archive and history intact.

The SQLite reference host demonstrates an atomic Apply without a plug-in format adapter. Stage a candidate with the existing OSTFP writer, then replace one host checkpoint by its expected revision. The checkpoint holds the host notes, OSTFP bytes and both history stacks. Two separate connections race after each has checked the same revision and staged a candidate. Exactly one replacement succeeds. The losing request returns `SDK.STALE_ARTIFACT` and adds no Undo entry.

```sh
python -m unittest discover -s examples/sdk/tools-editing -p test_sqlite_guarded_archive_host.py -v
```

The test also negotiates with a separate standard-I/O Tool, rejects a mismatched candidate, and checks Undo, Redo and fresh-process reopen. The host uses the existing Python SDK 1.0.0 checkpoint and package APIs. A DAW adapter needs its own native transaction with the same observable behavior.

Treat the reference host revision as an opaque token. It binds the checkpoint revision to the project identifier and the local database location. A copied database can reopen and retain its history, but pending proposals from the original database are stale there. A proposal that leaves every selected velocity unchanged preserves the current revision and both history stacks. Existing checkpoints are readable and receive a project identifier on the first successful write.

The SDK adoption matrix runs this reference test under `tools-sqlite-revision-guard`, including when the full Editing Profile suite is delegated to a separate job. The saved matrix records the test script and transcript hashes for relocation checks. To reproduce the live observations, run the test again with the installed SDK and the two-note OSTFP fixture.

The Project Sync examples also replace an editor's grant with a notes-only subscription at the same project revision. The host refuses a queued edit using the retired subscription and refuses writes through the replacement. It preserves the working bytes, sends no change notice, and can still Redo the earlier edit. The acceptance ZIP repeats the comparison with both installed SDKs.

The native adapter also tests grant replacement while a Redo is available. On Windows x64, it checked the DAW's note state and saved checkpoint before and after each refusal, then verified the OSTFP after Redo and reopening. The optional `project-sync-grant-replacement.json` export records the refusal codes and binds them to those checkpoint hashes. The offline checker can still read earlier captures.

A second Windows x64 DAW replayed the same proposal through a serialized edit adapter. Both hosts returned the same refusal codes at the same project revision. Both kept the native notes and saved checkpoint on refusal, and their OSTFP bytes matched after Apply, Undo, Redo and reopening. The second capture used the retained proposal and a single native Undo entry for the notes and archive. Its adapter-level authorization check ran before native writes. Live Tool negotiation and a native transaction against concurrent edits require separate evidence.

```sh
python examples/sdk/tools-editing/compare_project_sync_grants.py REFERENCE_CAPTURE PEER_CAPTURE
```

The native interleaving check uses a separate control process to edit the first note after the adapter has checked its preview. In the unchecked control on Transit, the competing velocity changed from 90 to 103, and the older command overwrote it with 80. One native Undo restored 103. A fresh check before dispatch refused the changed selection. It also refused a selection restored from 103 to 90 because the observed native history had advanced. Both refusals kept the native notes, history and saved checkpoint. The host feature check still refused operations that required an atomic native revision guard.

```sh
python examples/sdk/tools-editing/check_native_apply_interleave.py CAPTURE
```

The acceptance ZIP can replay the interleaving controls and the separately captured host-owned guard together. The replay preserves the scope of each fixture. It checks the unchecked overwrite and both refusals in one capture, and the native stale revision refusal, fresh edit, Undo, Redo and reopening in the other.

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --native-edit-safety INTERLEAVED_CAPTURE GUARDED_CAPTURE
```

The acceptance ZIP can include both native captures and the comparator. Replay checks the inventories, archived transaction log and checkpoints using the bundled SDK. It can run on a machine without either DAW installed.

The peer adapter also exercised a Tool started as a separate process over framed standard I/O. The adapter discovered the compatible package, checked its local approval and negotiated the live operation. The adapter started a fresh Tool process for each proposal, including the edit queued after Undo. A Tool that withdrew the operation during initialization was refused before a proposal request. Offline replay checks this exchange and the resulting native history. The adapter serializes DAW commands, so concurrent edits still need a host-owned revision guard.

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --project-sync-native-pair REFERENCE_CAPTURE PEER_CAPTURE
# From the extracted bundle:
python -B examples/sdk/replay-adoption-bundle.py
```

The native adapter also tests grant replacement while a Redo is available. On Windows x64, it checked the DAW's note state and saved checkpoint before and after each refusal, then verified the OSTFP after Redo and reopening. The optional `project-sync-grant-replacement.json` export records the refusal codes and binds them to those checkpoint hashes. The offline checker can still read earlier captures.

When the framed reference host reopens a SQLite project, it checks the working export against the checkpoint before starting the discovered Tool. It carries that revision through initialization and preview, including when a competing save has identical bytes. A stale export or revision leaves the working file and Undo unchanged. Reopening the current export can then proceed through discovery, preview, Apply, reload and Undo.

#### Replay native history with an embedded OSTFP

For a project-owned archive, capture the edit and its native Undo and Redo in the same host session. Save and reopen the applied, undone and redone states in fresh processes. Then undo the edit and commit an independent native change. Capture that new branch and reopen it. The older Redo entry must be absent, and both the native notes and embedded archive must remain at their undone state.

The replay reads the Tool proposal, selection, preview and exact Apply binding. For each phase retain the native note CSV and the extracted OSTFP. Retain the opaque native project snapshots for before, applied, undone, redone and branched as files with the extension .bin. Record their hashes in origin.json with the recording host identity. The history.tsv columns are phase, Undo head and Redo head. For a host that exposes the Undo stack and only a Boolean for Redo, supply history.json instead. Its version is 1. Each of the six history phases in observations records undo labels from oldest to newest and the canRedo Boolean. The checker recomputes the portable candidate and the Apply result and verifies the recorded history and reopen observations.

```sh
python examples/sdk/tools-editing/replay_embedded_archive_history.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-embedded-history-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

In the Windows x64 REAPER 7.86 capture, the edit changed velocity from 90 to 80. Undo restored 90 and the original OSTFP bytes. Redo restored 80 and the candidate bytes. A subsequent native track rename after Undo removed Redo and preserved velocity 90 and the original archive through reopen.

A second capture on the same host uses the Editing Profile `split-notes` proposal and the Python SDK `write_ostfp_note_splits` writer. At 960 ticks per quarter note, one note spanning ticks 0–1920 becomes notes spanning 0–480 and 960–1920. The unrelated note stays in place. The saved Tool reference must explicitly declare `split-notes` for `note-selection`. The replay checks each note's start, end, channel, pitch and velocity alongside the exact embedded archive. Undo restores the original note and archive, Redo restores the split with its gap, and an independent edit after Undo discards the Redo entry. The reference example also checks that bound audio and the Tool settings survive the archive edit.

Compare two host captures using the same source OSTFP, Tool instance, selection, proposal and reserved note IDs. Each capture must pass the individual Apply and history replay. The comparison checks the note projection at every phase and the contents of the candidate packages. The ZIP hashes may differ between hosts. The report retains both histories and their recorded executable identities. Verify the origins of the recordings separately when assessing independent implementations.

```sh
python examples/sdk/tools-editing/replay_embedded_archive_history.py FIRST --peer SECOND
python examples/sdk/check-sdk-adoption.py MATRIX --tools-embedded-history-evidence FIRST --tools-embedded-history-peer SECOND
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

On Windows x64, Transit 0.7.6 replayed the Tool proposal captured for REAPER 7.86. The two hosts agreed on the note positions, velocities and exact OSTFP bytes. In Transit, a single native Undo restored both the notes and the archive, Redo reapplied the split, and a track rename after Undo cleared Redo. Four fresh Transit processes independently reopened the applied, undone, redone and branched projects and recovered the expected note and archive states.

The first Transit trial lost archive data when a single track comment was truncated to 4,096 characters on reopen. The successful capture stored private test data across 20 comment fields. The test covers replay of the retained proposal and one native history entry in a serialized edit context. Live Tool negotiation and concurrent edits require separate host evidence.

To bind a preview to an Apply attempt, pass the host's current project ID and revision when capturing its notes. Use a project ID scoped to the host session and a revision that advances with project changes. Just before Apply, capture the current selection, source archive, candidate and host capabilities. Compare those values in the same host-controlled transaction or serialized edit context that will apply the proposal.

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode embedded-project --native-project-id PROJECT_ID --native-revision REVISION
python examples/sdk/tools-editing/verify_archive_edit_apply.py OUTPUT/tool-preview/archive-apply-binding.json CURRENT_HOST_CONFIG CURRENT_NOTES_CSV CURRENT_OSTFP STAGED_OSTFP --mode embedded-project --native-project-id CURRENT_PROJECT_ID --native-revision CURRENT_REVISION
```

The check returns the mismatched field and Tool instance ID. Missing host capabilities also block Apply. An eligible result is a read-only check of the supplied snapshot. The host must keep the same context through the write and own the Undo entry.

An adapter can also advertise either save mode in Implementation Profile 1.0. The reference declaration uses a bounded edit claim for the embedded mode and a bounded write claim for standalone export. Both name OSTFP Manifest 2.0.0 and a draft feature ID that identifies the exact mode. The generic SDK returns unknown for the bounded conditions. The adapter checks the declared feature, byte limit and dependencies before starting the Tool, then checks the live host separately.

```sh
python examples/sdk/tools-editing/archive_edit_profile.py declare HOST_CONFIG --implementation-id org.example.host --implementation-name "Example Host" --implementation-version 1.0.0
python examples/sdk/tools-editing/archive_edit_profile.py assess PROFILE_JSON --offer standalone-export --mode standalone-export --package-size OSTFP_BYTES
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode standalone-export --archive-profile-offer PROFILE_JSON standalone-export --native-project-id PROJECT_ID --native-revision REVISION
python examples/sdk/tools-editing/verify_archive_edit_apply.py OUTPUT/tool-preview/archive-apply-binding.json CURRENT_HOST_CONFIG CURRENT_NOTES_CSV CURRENT_OSTFP STAGED_OSTFP --mode standalone-export --native-project-id CURRENT_PROJECT_ID --native-revision CURRENT_REVISION --archive-profile PROFILE_JSON
```

Save the declaration output as PROFILE_JSON. Apply requires the exact profile bytes used to prepare the candidate. The feature IDs belong to the draft reference adapter and the declarations describe a host's selected behavior. They are independent of the installed SDK's own capability snapshot.

Run the archive-edit acceptance vector from the source tree with the installed Python and JavaScript SDKs. The runner builds its own input OSTFP and local Tool fixture. It exercises both save modes, compares the two SDK writers and checks exact retention of the Tool reference, WAV and attachment. The embedded example saves and undoes through a fresh SQLite connection. The standalone example writes a new file and refuses an occupied destination. The replay also refuses a stale profile or revision and rejects the wrong offer or missing capability before Tool startup.

```sh
python examples/sdk/tools-editing/check_archive_edit_acceptance.py NEW_CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_archive_edit_acceptance.py CAPTURE_DIRECTORY --verify
```

Verification checks the retained archive bytes and reruns the reference hosts in a temporary directory. The SDK adoption matrix includes this check when Tools checks are enabled. The fixture uses reference storage and a framed Tool process. Native DAW compatibility still requires a separate capture.

When collecting results on different operating systems, pass the producing Git commit to each capture. The environment receipt records the OS, architecture, runtime versions, both SDK versions and hashes of the vector and report. The comparison checks the retained archives and matches the parsed Manifests and the exact bytes of the other members. It records each source ZIP hash separately to allow platform-specific ZIP headers.

```sh
python examples/sdk/tools-editing/check_archive_edit_acceptance.py NEW_CAPTURE_DIRECTORY --source-commit SOURCE_COMMIT
python examples/sdk/tools-editing/compare_archive_edit_acceptance.py --source-commit SOURCE_COMMIT --capture Windows WINDOWS_DIRECTORY --capture Linux LINUX_DIRECTORY --capture Darwin MACOS_DIRECTORY
```

The cross-runner Tools job compares the three captured directories. The report identifies reference hosts and storage, and each capture retains its local evidence.

### Verify a note split alongside bound OSTFP audio

The reference exercise uses the existing Editing Profile proposal, OSTFP note split writer and native Audio Region placement API. It saves and reopens the split while retaining the WAV, an opaque attachment, and the audio channel and crop. The expected archive changes are limited to the score, its digest in the Production Session and the affected manifest digests. Undo restores the original ZIP byte for byte. When only the bound audio changes after preview, the stale Apply is refused and the newer package stays on disk.

```sh
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE --verify
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE --verify --native NATIVE_CAPTURE HOST_EXE
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript --verify
```

A bridged DAW run checks the same request and proposal, plus separate observations of the MIDI notes and audio clip. Its audio snapshots for before, Apply, reopen and Undo record sample rate, timeline start frame, exclusive end frame and source start frame. In Windows x64 REAPER 7.86, each snapshot recorded 48000, 0, 11250 and 19, and one Undo restored the notes. The DAW exercised native MIDI and audio placement. The reference SDK handled OSTFP I/O.

For the offline render check, use a 48 kHz project and render 11750 frames of mono PCM16 from the timeline origin. Retain the native clip's 10 ms edge fades. Store the before, applied and undone renders and the one-frame source offset control under the capture's audio-renders directory. The verifier checks all three renders for exact PCM identity, compares the samples between the fades to the source, and checks the silent tail and shifted control separately.

```text
NATIVE_CAPTURE/audio-renders/{before,applied,undone,offset-control}.wav
```

```sh
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript --verify --native NATIVE_CAPTURE HOST_EXE --rendered-audio
```

The Windows C++ reference loader can obtain the same split directly from the Editing Profile VST3 fixture. The Python reference host negotiates the declared operation, stages the reply, and stores the transaction in SQLite. Reopening the store after Undo finds the original ZIP at revision 3. If the bound WAV changes after preview, the competing revision 2 remains through a fresh connection and the stale proposal adds no Undo entry. Replay checks the loader and module hashes, the captured proposal, the unchanged peer project, and the archived audio.

```sh
python examples/sdk/tools-editing/check_split_package_audio.py VST3_CAPTURE --javascript --vst3 PROFILE_LOADER PROFILE_MODULE
python examples/sdk/tools-editing/check_split_package_audio.py VST3_CAPTURE --javascript --vst3 PROFILE_LOADER PROFILE_MODULE --verify
```

### Match an independent host transaction log

Enable the host transaction audit for the startup checker with discovery and initialize traces. An adapter supplies the DAW executable, host build, a log emitted by the DAW and the retained artifacts. The checker compares preview, save, reopen and Undo for standalone Core and OSTFP, including discovery followed by editing. It checks the requested edit, proposed edit, preview and saved files, reopened Score, restored project and Undo depth against the exports.

The version 1 JSON log has a host build and one entry per audited case in capture order. Each case lists its format, case name, initialize trace digest and four ordered events. The following field list defines the log. Hashes are SHA-256 of the exact files or wire trace bytes.

```text
format = OSTF-Tools-Editing-Host-Transactions
version = 1
hostBuild
cases[] = {format, case, initializeSha256, events}
events[0] = {stage: preview, requestSha256, proposalSha256, candidateSha256, workingSha256, undoDepth}
events[1] = {stage: save, projectSha256, undoDepth}
events[2] = {stage: reopen, scoreSha256}
events[3] = {stage: undo, workingSha256, undoDepth}
```

```sh
python examples/sdk/tools-editing/check_draft_startup_adapter.py --host-adapter DAW_ADAPTER --host-build DAW_BUILD --require-discovery --require-initialize-trace --require-host-transactions --evidence artifacts/daw-report.json --artifacts artifacts/daw-exports --daw-executable DAW_EXECUTABLE --daw-log DAW_TRANSACTIONS
python examples/sdk/tools-editing/check_draft_startup_adapter.py --verify-evidence artifacts/daw-report.json --artifacts artifacts/daw-exports --daw-executable DAW_EXECUTABLE --daw-log DAW_TRANSACTIONS --require-host-transactions
```

The audit matches what the supplied log records to the checked artifacts. A third-party interoperability result also needs provenance from the independent DAW run. Keep the DAW build, executable identity and native logs with the capture.

## Stacked-note instrument acceptance

The score fixture overlaps two A4 notes on one track. Its pressure event names the first note. Python and JavaScript reopen an OSTFP and compare the exact score bytes, Visit gates, pressure target and Source Tick to frame mapping. The native preview maps each score ID to a separate voice ID, applies a fixture-specific pressure-to-gain rule to the first voice and releases each voice independently. It compares one block with split blocks, checks expected PCM within tolerance and verifies silence after reset.

The preflight refuses the fixture on a fixed MIDI 1.0 channel. It reports the shared channel and key and the targeted pressure separately, with Source Tick and affected IDs. The diagnostic codes belong to the reference example. General conversion, MPE and MIDI 2.0 export require their own capability and routing checks.

[Stacked-note score](../../../../examples/sdk/stacked-notes.ostf) · [Native instrument runner](../../../../sdk/portable-dsp/examples/c-api/check_instrument_adoption.py) · [JavaScript comparison](../../../../examples/sdk/check-instrument-adoption.mjs)

```sh
python sdk/portable-dsp/examples/c-api/check_instrument_adoption.py PATH_TO_SHARED_LIBRARY examples/sdk/stacked-notes.ostf > instrument.json
node examples/sdk/check-instrument-adoption.mjs instrument.json
```

### CLAP note identity and scoped cancellation

The standalone CLAP host reads a bounded audition plan produced from the SDK's Visit and MIDI windows. The example stretches the Source Tick to sample-frame map by a factor of 256. It maps the stored pressure value to a note-specific CLAP Volume ratio and verifies the output against separately rendered Portable DSP voices.

The cancellation check stops the second owned note by CLAP note ID after the first has ended. A separately started note on the same channel and pitch continues until its own stop. The host checks the exact Note End events, silence after the last release and PCM agreement across block partitions.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_native_clap
python examples/sdk/check-clap-note-adoption.py CLAP_HOST NATIVE_CLAP_MODULE --export artifacts/clap-note
```

[Build the native-note CLAP instrument](../sdk/portable-dsp/README.md#address-stacked-notes-by-clap-note-id) · [SDK-to-CLAP acceptance runner](../../../../examples/sdk/check-clap-note-adoption.py)

### Compare MIDI routes before export

Run the reference check on one Score with two overlapping A4 notes. The JSON report gives the event ID, source tick and reason for declining the same-channel MIDI 1.0 route. MPE uses distinct member channels. MIDI 2.0 UMP uses distinct Note Indexes and reports that OSTF note IDs are omitted from the packets.

```sh
python examples/sdk/check-midi-expression-preflight.py
```

If only one channel or index is available for the chosen route, the report identifies the second note and returns an empty output. This offline reference check prepares packets in memory. Actual delivery and sound depend on the receiving host and instrument.

#### Replay both routes from the same Score

Supply a local FluidSynth library and the standalone MIDI 2.0 receiver built from the Portable DSP examples. This command uses the same preflight Score, reopens it from OSTFP and sends the accepted messages to the two receivers at the same 48 kHz frame positions.

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER
```

The MPE check compares PCM with and without the pressure event and checks that the other voice stays byte-identical. The MIDI 2.0 check compares with an independently calculated waveform, rejects an omitted reset and detects a change to the Note Index. Both check that reopening preserves their own PCM. The receivers use distinct sound models. These checks measure offline audio.


#### Compare host delivery and retained captures

Add the CLAP reference host and its MIDI 2.0 module to run the callback comparison. Supply the MPE isolation and UMP contrast capture directories to check the saved host observations against the same preflight Score. A changed UMP packet reports its position, frame, target Note Index and both word sequences as JSON.

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER --clap CLAP_HOST CLAP_MODULE --host-evidence MPE_ISOLATION UMP_CONTRAST
```


#### Check a native DAW export against the same audition

Add the directory containing the source Clip File, both exports, the native project files and the pressure control where supported. The verifier binds the source to the same audition before comparing the two exports. Strict mode returns a failing exit status with the JSON report if an export changes the audition. Callback delivery is measured separately.

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER --host-export-evidence CAPTURE --require-lossless-host-export
```


### MPE note identity and channel reuse

The reference planner takes a host-provided MPE Profile route and maps overlapping A4 notes to separate Member Channels. It translates the saved, note-targeted pressure to Channel Pressure on the active member. The MIDI receiver simulation checks that Note Off releases only its intended note and that a reused member starts with zero pressure before the next Note On.

An unconfirmed Profile, an invalid zone, too few member channels, a saved legacy Upper Zone, an expression with no mapping and pressure on a released note each refuse the complete plan with a target ID. The report gives the Source Tick when the failure concerns a timed event. The legacy Upper Zone needs its own mapping because the MIDI-CI MPE Profile puts the Manager at the lowest channel. [MIDI-CI MPE Profile specification](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-120-UM_v2-0-3_MIDI_Polyphonic_Expression_Profile.pdf)

The export contains the original fixture scores inside OSTFPs and an ordered byte trace. JavaScript reopens the archives and replays the MIDI messages in memory. The example uses a supplied host Profile assertion. Device negotiation, live MIDI I/O and general MPE conversion are outside this check.

```sh
python examples/sdk/check-mpe-adoption.py artifacts/mpe-adoption
node examples/sdk/check-mpe-adoption.mjs artifacts/mpe-adoption
```

[Python MPE planner](../../../../examples/sdk/check-mpe-adoption.py) · [JavaScript MIDI receiver simulation](../../../../examples/sdk/check-mpe-adoption.mjs)

#### Confirm the MPE route before sending notes

The initiator and reference responder exchange MIDI-CI v2 SysEx messages across a local process boundary. Start with a known pair of MUIDs on one link. The initiator checks the channel's profile list and asks about available channels and pressure support. It requests one Manager and two Member Channels, checks the responder's broadcast enable report, and confirms the current allocation with a directed inquiry before allowing the existing planner to emit notes.

```sh
python examples/sdk/check-mpe-profile-negotiation.py MPE_PLAN --midi-output negotiated.mid
```

The example records each request and reply. A wrong peer, unsupported pressure, an active zone, a missing report or an allocation that differs from the request produces a diagnostic with no performance events. The successful exchange produced the exact MIDI bytes used in the measured reactivation example. This fixture exercises the messages after Discovery on an isolated link.

[Negotiation example](../../../../examples/sdk/check-mpe-profile-negotiation.py) · [Reference responder](../../../../examples/sdk/mpe-ci-reference-responder.py) · [MIDI-CI v1.2, Profile Configuration](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-101-UM_v1-2_MIDI-CI_Specification.pdf#page=39) · [MPE Profile configuration](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-120-UM_v2-0-3_MIDI_Polyphonic_Expression_Profile.pdf#page=13)

#### Check Discovery and stop when the route is withdrawn

The local session example generates a new MUID, broadcasts Discovery and checks the reply address and returned Output Path ID before negotiating MPE. A private link must produce exactly one usable reply. The fixture verifies the emitted MIDI packets independently and can withdraw or resize the profile after two notes have started. A lost reply, a profile withdrawal or resize, or invalidation of either MUID stops the remaining events. A report about another channel leaves the planned events in order.

```sh
python examples/sdk/check-mpe-ci-session.py MPE_PLAN
```

The stopped session reports which notes had already been sent and were still held. The host owns recovery of outstanding voices and the decision to discover and negotiate a new route. The local fixture uses a per-packet transport marker to make the withdrawal point reproducible. MIDI transports do not acknowledge performance packets in this way.

[Session check](../../../../examples/sdk/check-mpe-ci-session.py) · [MIDI-CI v1.2, Discovery and MUID handling](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-101-UM_v1-2_MIDI-CI_Specification.pdf#page=27)

#### Re-establish a fresh route after invalidation

Run the same private-link check in recovery mode. When either MUID is invalidated, playback stops. The reference endpoint must confirm that it has cleared both held notes before the initiator tries Discovery again. The invalidated side uses a new MUID and the initiator verifies the new allocation before replaying the score from the beginning. A missing reset confirmation or a reply using the retired peer MUID prevents the restart.

```sh
python examples/sdk/check-mpe-ci-session.py MPE_PLAN --recovery
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN CLAP_HOST MPE_CLAP_MODULE
```

The endpoint reset in this example belongs to the private test transport. MIDI-CI invalidation does not require a receiver to disable its profiles. In a separate audio check, the CLAP reference host played the same interrupted prefix, reset the instrument while both notes were held, and checked silence and rejection of the two old releases. Replaying from the start reproduced the uninterrupted PCM sample for sample.

The SDK distribution workflow reuses the MPE plan from the installed-package acceptance run. It runs the private session and recovery checks on Linux, macOS and Windows, and saves both reports as the MIDI-CI workflow artifact. On Windows it also builds the WinMM probe and runs the `portable_dsp_winmm_ci_parser` CTest. These checks use a reference peer and synthetic SysEx framing, with no MIDI device connection.

The artifact includes the plan, its OSTFP fixture and both reports. Verify the files from the extracted artifact with the Python SDK used for the capture.

```sh
python examples/sdk/check-mpe-ci-session.py CAPTURE/plan --verify CAPTURE/session.json CAPTURE/recovery.json
```

The verifier reopens the OSTFP, replays saved Discovery and profile messages, checks the exact performance events, and verifies which held notes and MUIDs changed. Refusals before a route or restart was established are checked against their recorded outcome codes. The JSON summary gives the Score digest, both report digests and case counts.

The distribution comparison reopens the Linux, macOS and Windows captures. It checks each receipt against its files and source commit, then compares the recovered Score and ordered performance events. Discovery uses fresh MUIDs, so each report keeps its own hash. The comparison summary is included in the distribution matrix artifact.

```sh
python examples/sdk/compare-mpe-ci-captures.py --source-commit COMMIT \
  --capture Linux LINUX_CAPTURE --capture Darwin MACOS_CAPTURE --capture Windows WINDOWS_CAPTURE
```

#### Select a Windows MIDI connection

Build the Windows standalone target `portable_dsp_mpe_winmm_probe`. List the WinMM ports and use their exact names. Dry-run checks the selection without opening the ports. Discovery opens both selected ports and sends MIDI-CI SysEx. Use the separate enable option on a dedicated endpoint when you want to change its MPE profile.

```sh
python examples/sdk/check-mpe-ci-winmm.py PROBE --list
python examples/sdk/check-mpe-ci-winmm.py PROBE --dry-run --input "INPUT PORT" --output "OUTPUT PORT"
python examples/sdk/check-mpe-ci-winmm.py PROBE --discover --input "INPUT PORT" --output "OUTPUT PORT"
python examples/sdk/check-mpe-ci-winmm.py PROBE --enable-profile --input "INPUT PORT" --output "OUTPUT PORT"
```

The native probe verifies the selected names again before opening. It uses bounded SysEx buffers and treats partial messages at timeout, malformed data and overflow as failures. The Windows build, port enumeration, native parser self-test and subprocess protocol passed without opening a selected port. Physical MIDI-CI discovery and profile activation still require a dedicated device run.

[WinMM adapter](../../../../examples/sdk/check-mpe-ci-winmm.py) · [WinMM SysEx input buffers](https://learn.microsoft.com/en-us/windows/win32/api/mmeapi/nf-mmeapi-midiinaddbuffer) · [WinMM SysEx output](https://learn.microsoft.com/en-us/windows/win32/api/mmeapi/nf-mmeapi-midioutlongmsg)

#### Compare an imported MPE MIDI file at the CLAP input

Build the polyphonic MIDI sine module with `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON` and use its CLAP MIDI trace. Import the original MIDI file produced by the independent player example, assign the observing instrument, save, reopen and render. The checker verifies the imported MIDI bytes against the reopened OSTFP plan before comparing message order, MIDI channels and absolute project frames. Its JSON diagnostics use zero-based channels.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_sine_poly_clap
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid TRACE.json
```

In an independent Windows DAW, the save retained MIDI member channels 2 and 3. The internal route delivered all captured note and pressure messages on MIDI channel 1. The second Note On arrived with an early Note Off for the first note. The planned pressure at frame 3072 arrived on channel 1 at frame 3075. The polyphonic observer captures raw pressure and does not render MIDI Channel Pressure. In a separate FluidSynth run with the exact same MIDI bytes, pressure reduced the intended channel's peak while the unaddressed channel and the interval before pressure were unchanged. These results describe the two tested paths. MIDI-CI negotiation was outside this check.

#### Replay the same plan in a CLAP MPE instrument

The scoped CLAP instrument uses Manager 1 and Members 2 and 3. The host supplies a zero-pressure initialization for each new note. This instrument maps later Channel Pressure to linear gain on that member's held note. Reusing a channel starts a new internal voice while the previous voice finishes its release.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_mpe_clap
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN CLAP_HOST MPE_CLAP_MODULE
```

The runner verifies the reopened OSTFP and sends ten planned MIDI packets at exact frame positions. The Windows x64 reference check compares 10,240 stereo frames at 48 kHz against three separately rendered voices. It verifies identical PCM with 257- and 509-frame blocks, silence after resetting an active note and rejection of a collapsed-channel block. This example exercises a host that preserves the supplied MPE channel assignments. It uses a fixed route and does not implement MIDI-CI negotiation.

To observe the MPE processing calls, build Portable DSP, the CLAP module and the reference host with the shared Windows Debug CRT. The observation mode first verifies that it can detect instrument allocations and a synchronous read. It then measures only the process calls, including the rejected MIDI input controls.

```sh
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN DEBUG_CLAP_HOST DEBUG_MPE_MODULE --observe-process
```

The Windows x64 run measured 980 process calls at 48 kHz with 257- and 509-frame partitions. It recorded zero shared Debug CRT allocations or frees and zero process I/O operations during those calls. The calibration detected five allocations, five frees and one synchronous read. The PCM and reset checks still passed. Audio device scheduling, thread waits and unobserved allocators require separate checks.

Use `--midi-output performance.mid` on the playback command to export the same events without the SoundFont pan controllers. Import that file into the DAW with the trace-enabled MPE instrument, save and reopen the project, and render 10,240 stereo frames at 48 kHz. The optional WAV comparison checks the independently calculated waveform for Float32 or undithered PCM24.

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid TRACE.json --without-stereo-pan --reference-instrument-wave RENDER.wav
```

A second Windows x64 DAW preserved both member channels and all ten event positions before and after reopening. At frame 4096 it delivered zero Channel Pressure before the outgoing Note Off. The fixture requires the reverse order so that the outgoing voice retains its release and the next voice receives its own initialization. Both traces reported `mpe-reuse-pressure-before-release`, and the two renders had identical PCM with the first difference from the reference at frame 4096.

Add `--reuse-delay-control` to both the MIDI export and the delivery check for a separate control file. This moves the incoming reset and Note On from frame 4096 to 4097, leaving the outgoing Note Off at 4096. In that same DAW the control matched all ten messages before and after reopening, with identical PCM and peak error below 7e-8 against the control waveform. The one-frame difference is an explicit fixture change for the control.

An explicit MIDI event stage in the second DAW passed the original, unshifted fixture. For this fixture only, the stage held the zero Channel Pressure on Member 2 until the next packet. If that packet was the A4 release on the same member and frame, the stage emitted the release followed by zero pressure. It then forwarded the incoming Note On, preserving every packet and frame offset. The two renders agreed sample for sample, with peak error below 7e-8 against the original waveform.

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid FIRST_TRACE.json --without-stereo-pan --reference-instrument-wave FIRST.wav --after-reopen REOPENED_TRACE.json REOPENED.wav
```

The combined check requires both captures to match the original plan and reference waveform. It also requires identical decoded PCM across the two captures. If the host changes the saved frame or reorders the packets, the check refuses the pair even if the two renders agree with each other. In general use, a host needs explicit knowledge of which pressure packet initializes a new note. A zero-pressure event alone can also be an intentional edit to the currently held note.

With `--state-package STATE.ostfp`, the same checker derives the reference gain from that package. It requires the identical Score, the exact CLAP instrument ID, and the digest-verified state bound through Production Session. The state decoder applies only to the reference instrument. In a local transfer test, a small bridge passed the opaque bytes from the installed SDK into the DAW's native project. The saved gain of 0.5 survived reopening and both renders matched the state-specific expected waveform. The unchanged default gain check refused those same renders.

#### Recover the measured render without the instrument

The track-freeze draft can carry this audition as a pre-mixer replacement. The sender derives a separate linear Score for the audition clock, expanding the fixture's note and pressure ticks by 1024 and using the sole identity Visit as linear playback. The original Score and state package remain intact. The sender checks the captured event sequence and waveform against the bound gain before staging the stereo WAV.

```sh
python examples/sdk/check-mpe-frozen-handoff.py stage MPE_PLAN STATE.ostfp TRACE.json RENDER.wav HANDOFF
python examples/sdk/check-mpe-frozen-handoff.py receive HANDOFF/linear.ostfp HANDOFF/frozen.ostfp AUTHORIZED_FROZEN_SHA256 recovered.wav
node examples/sdk/check-mpe-frozen-handoff.mjs HANDOFF/linear.ostfp HANDOFF/frozen.ostfp recovered.wav AUTHORIZED_FROZEN_SHA256
```

The receiver takes the frozen SHA-256 from an authorized transfer record and checks the exact live snapshot, including the Score and instrument state. It recovers the WAV without instantiating the instrument and keeps the state in the package. The scoped receiver rejects changes to the snapshot or range. Installed Python and JavaScript SDKs agreed byte for byte on the tracked freeze. A DAW loaded the recovered audio on an FX-free track and rendered the same 10,240 PCM frames before and after reopening. This example uses the draft freeze contract and the DAW's audio import path.

[Track Freeze draft](../spec/6.0/TRACK_FREEZE_DRAFT.md) · [Python handoff](../../../../examples/sdk/check-mpe-frozen-handoff.py) · [JavaScript replay](../../../../examples/sdk/check-mpe-frozen-handoff.mjs)

After the host discovers the matching CLAP instrument, stage a draft unfreeze and regenerate the MIDI from the restored linear Score. The sample exports the exact bound instrument state and the regenerated MIDI. It leaves the Score and the retained WAV in the resulting package. A wrong instrument ID prevents staging.

```sh
python examples/sdk/check-mpe-frozen-handoff.py unfreeze HANDOFF/linear.ostfp HANDOFF/frozen.ostfp AUTHORIZED_FROZEN_SHA256 RESTORED --instrument-id org.ostf.portable-dsp.sine-mpe-reference
node examples/sdk/check-mpe-frozen-handoff.mjs HANDOFF/linear.ostfp HANDOFF/frozen.ostfp recovered.wav AUTHORIZED_FROZEN_SHA256 RESTORED/unfrozen.ostfp
```

The JavaScript check reproduces the same unfreeze archive. In the measured handoff, a local bridge imported the regenerated MIDI and supplied the saved state to the DAW's CLAP instrument with the explicit event-ordering stage. Before and after reopening, the ten instrument-input messages matched the original audition and the decoded PCM exactly matched the frozen WAV. The checks use offline renders. Host discovery, project changes and Undo remain implementation responsibilities.

For real-time playback, place the audition at a known project frame. Record CLAP input while capturing the host process's WASAPI loopback at 48 kHz stereo. The checker uses the supplied project placement for MIDI timing and aligns the loopback by its first active sample for waveform comparison. A waveform alignment does not shift the expected MIDI times.

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN replay.mid TRACE.json --without-stereo-pan --project-start-frame 12000 --state-package STATE.ostfp --process-loopback RECEIPT.json CAPTURE.f32le
```

With the ordering stage installed, the Windows DAW delivered the ten unchanged MIDI packets at the expected positions. The loopback reported zero discontinuities and timestamp errors. Its audition signal matched the gain-0.5 waveform with peak error below 6.4e-9. When the stage was unavailable, the receiver observed zero pressure before Note Off and the captured waveform failed comparison. The run measured project-time delivery and output PCM. The separate reference-host callback observation covers heap and I/O.

For callback timing, set `OSTF_CLAP_CALLBACK_TIMING=1` in the host environment with the trace-enabled module and pass `--require-callback-timing` to the same checker. The observer samples the instrument callback's elapsed time, including the enabled event trace, and writes the measurements when deactivating. The checker groups calls by their actual frame counts and detects process errors, incomplete observations and elapsed times above the corresponding block period.

At 48 kHz the same ordered DAW route was measured with actual block sizes of 144 and 1024 frames. The setting requested 128 frames for the first run. Across 1,438 and 181 callbacks respectively, the maximum times were 0.285 ms and 0.154 ms, with no callback exceeding its block period. Both captures matched all ten MIDI packets and produced identical aligned PCM. These measurements cover the instrument callback. They leave whole-host audio deadlines and attribution of thread waits to separate checks.

#### Render MPE member messages with a standalone receiver

Build the C++ example against an installed Portable DSP package. The receiver reads absolute audio-frame positions and MIDI bytes for Member Channels 2 and 3. The driver uses the SDK Source Tick clock and stretches the test events by 256 for an audible preview. The receiver applies Channel Pressure to its addressed voice using a local gain rule. No persistent OSTF note IDs enter the receiver.

```sh
cmake -S sdk/portable-dsp/examples/standalone -B BUILD -DCMAKE_PREFIX_PATH=INSTALL
cmake --build BUILD --config Release --target portable_dsp_mpe_members
node examples/sdk/check-mpe-adoption.mjs artifacts/mpe-adoption PATH_TO_RECEIVER
```

The check compares 2,112 mono samples at 48 kHz with an independently calculated waveform, with a maximum absolute error of 2e-7. It also requires exact agreement across two block layouts and silence after resetting an active voice. Missing pressure initialization on reuse, a wrong Note Off key, and an extra MIDI byte must each produce no audio output. Use `--mpe-receiver PATH_TO_RECEIVER` to record this optional case in the acceptance matrix. This offline receiver uses the same public clock and existing Portable DSP example API. Device negotiation and live MIDI delivery remain separate checks.

[C++ MPE receiver](../../../../sdk/portable-dsp/examples/standalone/play_mpe_members.cpp) · [Acceptance matrix runner](../../../../examples/sdk/check-sdk-adoption.py)

#### Compare MPE playback in an independent synthesizer

Pass a local FluidSynth shared library to the offline check. The runner reopens the OSTFP, verifies the planned bytes and generates an original sine SoundFont. The preset maps Channel Pressure to attenuation and the two logical members use opposite stereo pan positions. Compare pressure on and off, reuse with and without initialization, and an All Sound Off message during overlapping notes.

```sh
python examples/sdk/check-mpe-adoption.py artifacts/mpe-adoption
python examples/sdk/check-mpe-fluidsynth.py artifacts/mpe-adoption PATH_TO_FLUIDSYNTH_LIBRARY artifacts/mpe-fluidsynth
```

The unaffected channel must match exactly. Once the release tail settles, the reused channel must match a fresh note with the same other member playing. The stale pressure control must remain attenuated. The report records the receiver version, host platform, frame positions and hashes. The test uses an explicitly configured offline route. It does not negotiate MIDI-CI or test live transport. FluidSynth is an optional external dependency with its own license.

[Independent receiver check](../../../../examples/sdk/check-mpe-fluidsynth.py) · [FluidSynth downloads and license](https://www.fluidsynth.org/download/) · [SoundFont specification](https://www.synthfont.com/sfspec24.pdf#page=39)

#### Capture MPE timing on a dedicated WinMM loopback

Build the Windows probe and list its ports. Select only the connected input and output of a dedicated test loopback. The runner reopens the same OSTFP and sends the approved note and pressure bytes. It verifies sequence and timing from the WinMM driver timestamps. The default 25 ms budget is a diagnostic threshold, independent of real-time audio processing requirements.

```sh
cmake --build BUILD --config Release --target portable_dsp_mpe_winmm_probe
PATH_TO_PROBE --list
python examples/sdk/check-mpe-winmm.py artifacts/mpe-adoption PATH_TO_PROBE artifacts/winmm-mpe.json --dedicated-loopback INPUT_ID OUTPUT_ID
```

The report separates planned send time, host send time and the driver receipt interval. The interval includes the measured start-call uncertainty and millisecond timestamp resolution. A missing, changed or late packet fails the run. This checks MIDI 1.0 message delivery on the configured MPE route. MIDI-CI negotiation and audio callback timing require separate evidence.

[Capture runner](../../../../examples/sdk/check-mpe-winmm.py) · [WinMM driver timestamp](https://learn.microsoft.com/en-us/windows/win32/multimedia/mim-data)

### MIDI 2.0 Note Index rotation

The host supplies a dedicated MIDI 2.0 Group and Channel with Pitch 7.9, Per-Note Management and Poly Pressure support. The reference planner uses Note Number as a temporary Note Index and carries A4 as the Pitch 7.9 attribute. The later note stops first. Its index is reused while the first note still sounds and keeps its pressure. Before reusing an index, the planner sends Per-Note Management with Detach and Reset. [UMP Note Number Rotation and Pitch 7.9](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=91) · [MIDI bit scaling](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-115-U_v1-0-2_MIDI%202.0%20Bit%20Scaling%20and%20Resolution.pdf#page=12)

An unconfirmed route, exhausted index budget or pressure outside the target note gate refuses the entire plan. The report names each affected item. It records that raw UMP omits persistent OSTF note IDs. Python plans the packets using the saved Core Score and JavaScript checks pitch, pressure and release against the reopened Score. The example covers an in-memory receiver and a host-supplied capability assertion.

```sh
python examples/sdk/check-midi2-note-rotation.py artifacts/ump-note-rotation
node examples/sdk/check-midi2-note-rotation.mjs artifacts/ump-note-rotation
```

#### Render the UMP with the standalone receiver

Build the standalone C++ receiver with an installed Portable DSP package and pass it to the previous check. JavaScript schedules the UMP words using the reopened Score clock, stretching the fixture by a factor of 256 so the three A4 gates are audible. The C++ program receives only the two UMP words and their frame position. It uses the Pitch attribute for frequency and the Note Index to address the current voice. This audition maps Poly Pressure to linear gain for the addressed voice.

```sh
cmake -S sdk/portable-dsp/examples/standalone -B BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL
cmake --build BUILD --config Release --target portable_dsp_ump_rotation
node examples/sdk/check-midi2-note-rotation.mjs artifacts/ump-note-rotation PATH_TO_RECEIVER
```

The check compares one processing block with split blocks and compares every sample with independent sine calculations. It confirms that a reset interrupts an active voice and refuses a misrouted message or a missing Per-Note Management message before producing audio. This example runs offline with a host-supplied route.

The package acceptance workflow builds this receiver against the installed C++ package on each operating system. The comparison checks the recorded SDK, OS, architecture and executable digest, and requires the native PCM, reset and refusal checks to pass on each system.

#### Replay the same two notes through MIDI 2.0

The addressed audition packs the unchanged two-note Core fixture into an OSTFP and opens it again. It uses the same 48 kHz sample clock and audition scale as the MPE check. Both routes start the gates at frames 0 and 2400, apply pressure to the first voice at 3600, and release the voices at 4800 and 7200. MPE uses two member channels. The MIDI 2.0 receiver uses two Note Indexes on one dedicated Group and Channel. The persistent OSTF note IDs remain in the Score.

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER
```

The receiver checks split-block agreement and silence after reset. The runner checks 8,000 mono samples against an independent sine reference with MIDI 2.0 value scaling. It requires identical packet words and PCM bytes after reopening and refuses a missing Per-Note Management packet without PCM output. Moving pressure to the other active index produces a valid stream with the wrong audio, which fails the waveform check. The receiver is an offline example with a configured route. Its reference accounts for the different value encoding from MPE.

#### Exchange the audition as a MIDI 2.0 Clip File

Export the two-note audition and open and save it in another MIDI 2.0 Clip File implementation. The fixture uses 24,000 ticks per quarter at 120 BPM so each clip tick is one frame at 48 kHz. The checker expects the fixture timing header and compares every timed UMP in order. A changed pressure address identifies the packet position, frame and expected Group, Channel and Note Index before playback. The Score retains its OSTF note IDs. [MIDI Clip File specification](https://amei.or.jp/midistandardcommittee/MIDI2.0/MIDI2.0-DOCS/M2-116-U_v1-0_MIDI_Clip_File_Specification.pdf)

Generate a fresh audition file for project-time testing. The corrected Set Tempo value is 50,000,000 units of 10 nanoseconds per quarter note. Early contrast captures retain a clip whose header encoded 1,200 BPM. The reference host processed explicit frame offsets in those captures. The contrast replay can still verify that observation, while the current saved-clip check requires the corrected clock. [UMP Set Tempo](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=63)

For a DAW that imports the clip into its own project representation, export the addressed track before saving. Save the native project and its companion files, reopen them in a fresh process, and export the same track again. Compare the exported performance using each file's own tick resolution and tempo.

```sh
python examples/sdk/check-addressed-ump-file-reopen.py audition.midi2 before.midi2 reopened.midi2
```

The report separates byte equality, stable exported performance across reopen, and lossless exchange with the source. Use the strict lossless option when the original timed channel-voice packets and audition end must survive. The check covers a bounded constant-tempo audition and reads exported files only.

Add the packet loss option to inspect the exported candidate before accepting it. The report identifies omitted Pitch 7.9 attributes, omitted or changed Per-Note Management, and added or omitted channel voice packets. It reports a change to packet order when the same timed packets are reordered. Each entry identifies its packet or gesture position, exact frame and Group and Channel, with a Note Index for addressed note packets and the available source and export words. The adoption matrix includes these diagnostics for new captures and can still verify earlier reports.

```sh
python examples/sdk/check-addressed-ump-file-reopen.py audition.midi2 before.midi2 reopened.midi2 --packet-losses --require-lossless
```

To keep this observation with the SDK adoption evidence, place the input and exports in CAPTURE as `source.midi2`, `before.midi2` and `reopened.midi2`. Put the saved project and its companion files in the `native/` subdirectory. When the export retains the two note addresses and their pressure event, supply `retargeted.midi2`, a copy of the reopened export with only the pressure Note Index switched to the other audition note. The stable pair must pass and the address change must fail. The report records native file identities and whether the exchange preserved the source.

If the exports lack the addresses needed for the control, omit the retargeted file. A stable pair can still document the conversion loss. The report records why the address control was unavailable, and the instrument query includes that finding. Callback delivery has its own check.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --ump-file-reopen-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

In the Windows x64 observation, the independent DAW reopened a relocated copy of the native project and its MIDI companion. Both exports retained 120 BPM and the same performance. The export name changed the bytes. Compared with the input, the exports used Group 0, omitted both Note On pitch attributes and quantized three gesture positions by less than one 48 kHz frame. Both exports ended at the last Note Off. A control that changed the pressure target only after reopen was refused. Use the separate callback procedure to measure CLAP delivery.

The pressure control requires both Note Index addresses to be active on the pressure event's Group and channel. An off-route or late pressure event leaves the control unavailable and identifies the event's address and position.

Run `compare-addressed-ump-boundaries.py` with the file capture, the absent-delivery contrast and the two callback captures. It reports the stable but lossy file export, the seven matched packets and identical PCM from the differently partitioned reference callbacks, and the separate independent host's absent-delivery diagnostics.

Replaying the same files with the packet loss report found two changed Per-Note Management messages and eight added channel voice packets in each export. The changes remained stable across save and reopen.

```sh
python examples/sdk/check-addressed-note-ump-route.py --write-clip audition.midi2
# Open and save audition.midi2 in another implementation as reopened.midi2.
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2
```

The file round trip with JZZ 1.9.6 and JZZ-midi-SMF 1.9.9 retained the exact clip bytes through two processes. The parsed clip drove the offline C++ receiver with the same sample result. A pressure packet retargeted to the other active index remained readable in the external library and produced a mismatch in the OSTF checker. This test covers file exchange and offline rendering. [JZZ-midi-SMF Clip API](https://jazz-soft.net/doc/JZZ/midifile.html)

#### Send the reopened Clip File to a CLAP MIDI 2.0 instrument

The reference host checks the plug-in's MIDI 2.0 note port and delivers the seven UMPs with offsets relative to each callback. At 48 kHz the two output channels agree, and one block and 509-frame blocks produce the same PCM. The example uses an output gain of one eighth and zero-length attack and release so it can compare directly with the standalone receiver. A missing Per-Note Management message is refused, and pressure sent to the other active index changes the measured output.

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL -DCLAP_INCLUDE_DIR=CLAP_INCLUDE
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_ump_clap
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap PATH_TO_HOST PATH_TO_MODULE
```

On Windows, a shared Debug CRT build can add the heap and I/O probe. The calibration observes an allocation and free from the module and a synchronous process read. The measured path returned zero CRT allocations, frees and process I/O operations over 17 callbacks. It covers this reference host and input fixture. Native project reopen and live scheduling in a third-party DAW require separate captures.

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap DEBUG_HOST DEBUG_MODULE --clap-observe
```

#### Check the host declaration and delivered UMP independently

Build the CLAP instrument with `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`. Capture the note-port declaration, callback timing, events and PCM before and after reopening the host project. Set `OSTF_CLAP_NOTE_TRACE_DIR` to a separate capture directory for each run and enable `OSTF_CLAP_CALLBACK_TIMING=1` and `OSTF_CLAP_CALLBACK_PCM=1`.

```sh
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --project PROJECT --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32
```

The checker reports the host declaration separately from the delivered event types. It detects missing UMP delivery even when audio callbacks are running. To confirm delivery, it requires the expected ordered UMP words, transport-relative positions, callback offsets that agree with the recorded block boundaries, matching PCM and identical PCM across both runs. It reports mixed dialects and contradictory project origins. When it observes MIDI 1.0, it identifies each message by its bytes and callback position. Hosts that provide MIDI 1.0 or native note events can use a separately qualified route such as the MPE example.

To bind the two captures to a saved project, supply an OSTF-ClapMidi2ReopenCapture-1 receipt, the host executable, the plug-in binary, and the saved Clip File member. Record the host name, version, operating system, and architecture. Each artifact identity has a byte length and a SHA-256 digest. Record the project, host binary, and module identities at the root. For each observation record a distinct session ID, the action, and the exact project, trace, and PCM identities. Capture session and action are reported by the operator. Replay verifies the supplied bytes and the callback observations.

```sh
python examples/sdk/check-addressed-note-ump-capture.py intent.midi2 --project PROJECT --project-clip-member clips/notes.midi2 --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --capture-receipt capture.json --host-binary HOST --module INSTRUMENT.clap
```

```text
format = OSTF-ClapMidi2ReopenCapture-1
host = {name, version, os, architecture}
project, hostBinary, module = {byteLength, sha256}
observations.before = {sessionId, action: before-save, project, trace, pcm}
observations.reopened = {sessionId, action: opened-saved-project, project, trace, pcm}
```

For a saved ZIP project with an embedded MIDI 2.0 Clip File, supply the clip member path from the host's project structure. The checker compares its ordered packets and timing against the audition and reports whether the clip bytes are identical. Supply both callback pairs to verify delivery in the same run. Running the command below on its own reports stored-clip-only scope.

```sh
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --project PROJECT --project-clip-member clips/notes.midi2
```

A relocatable capture directory contains capture.json, intent.midi2, saved.project and one matching trace and PCM pair in each of the before and reopened folders. Add projectClipMember to the receipt with the exact ZIP member path. Run the same checker with the reopen evidence option or pass the directory to the SDK adoption matrix. The kit contains no executable binaries. Replay reports whether the recorded binary identities were checked against separately supplied local files.

```sh
python examples/sdk/check-addressed-note-ump-capture.py --reopen-evidence CAPTURE --retain RELOCATED
python examples/sdk/check-sdk-adoption.py MATRIX --ump-callback-reopen-evidence RELOCATED
```

```text
CAPTURE/
  capture.json
  intent.midi2
  saved.project
  before/notes-0.json
  before/notes-0.f32
  reopened/notes-0.json
  reopened/notes-0.f32
```

To test the capture procedure end to end, create a pair of traces with the reference host in two fresh processes.

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap PATH_TO_HOST PATH_TO_MODULE --capture-reference CAPTURE
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --before CAPTURE/before/notes-0.json CAPTURE/before/notes-0.f32 --reopened CAPTURE/reopened/notes-0.json CAPTURE/reopened/notes-0.f32
```

In the Windows x64 capture, REAPER 7.86 loaded the MIDI 2.0 instrument before and after opening the saved project. The host declared CLAP notes and MIDI 1.0. The MIDI file control retained both gates, and hundreds of callbacks ran in each phase. Neither phase delivered a UMP to the MIDI 2.0-only instrument. The observation applies to this host version and route.

A separate MIDI 1.0 control used the dual-dialect fixture in a Windows x64 DAW with its Null Audio driver. It recorded a controller reset, a Note On and a Note Off both before and after reopening the native project. The host declaration was unavailable. Both phases produced MIDI 1.0 callback evidence and were refused as MIDI 2.0 delivery. The input was a native MIDI 1.0 clip. Conversion from a MIDI 2.0 Clip File requires its own capture.

Retain this control independently of the absent-delivery test. Store the native project as project.native and the exact callback traces as before.json and reopened.json. In host.json record scope native-midi1-control, the host name, version, OS, architecture and driver, the recorded host and plug-in binary identities, and the exact saved project and trace identities. Replay requires a MIDI 1.0 Note On and Note Off on the same channel and key, verifies the callback offsets, and checks that the observed MIDI 1.0 bytes agree across reopen. The instrument query exposes this as an event-delivery observation, with any process refusal in the capture diagnostics.

```text
host.json
  scope = "native-midi1-control"
  host = {name, version, os, architecture, driver}
  hostBinary, module = {byteLength, sha256}
  savedProject = {byteLength, sha256} of project.native
  observations.before = {byteLength, sha256} of before.json
  observations.reopened = {byteLength, sha256} of reopened.json
```

```sh
python examples/sdk/check-addressed-note-ump-capture.py --midi1-control CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --midi1-callback-control CAPTURE
python examples/sdk/check-instrument-adoption.py MATRIX --operation midi1-independent-callback-control
```

Retain both observations as a contrast in the SDK adoption matrix. Put `intent.midi2` and the independent native project `captured.rpp` at the root of CAPTURE. Place each `notes-0.json` and `notes-0.f32` pair under `reference/before`, `reference/reopened`, `independent/before` and `independent/reopened`. The reference pair comes from two fresh processes using the same clip. The independent pair comes from the before-save and fresh-reopen phases.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --clap-ump-contrast-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Replay requires both reference captures to match the ordered packets and PCM. Both independent captures must report an unadvertised MIDI 2.0 dialect and absent UMP delivery. The matrix also checks the saved project and sidecar file identities. This is a read-only replay of recorded observations. Positive native UMP delivery across an independent DAW's save and reopen remains a separate acceptance case.

#### Check UMP in a host library without a song timeline

A standalone host library can supply the fixture as frame offsets and two UMP words. This check uses an explicitly known render origin, zero by default, and compares the port declaration, callback offsets, ordered packets and PCM. The report identifies its scope as a single callback render. Use the paired project check to assess save and reopen.

An independently developed CLAP host library delivered all seven packets on Windows x64 at 48 kHz. Its 509- and 257-frame partitions produced byte-identical PCM and matched the reference host. With the library's default host handlers, the checker retained that packet and PCM evidence and reported `CLAP_HOST_DIALECT_UNKNOWN`. Leaf applications can advertise the implemented MIDI 2.0 dialect through the CLAP host note-ports extension. Capture that declaration separately from the packet stream.

In a second run, a local correction to the host binding allowed the note-ports extension to return the MIDI 2.0 declaration during activation. Both partitions passed the declaration, event and PCM checks using the same plug-in binary. This is evidence for the tested host-library build. DAW project recall and device output have their own acceptance cases.

```sh
python examples/sdk/check-addressed-note-ump-route.py --write-clip intent.midi2
python examples/sdk/check-addressed-note-ump-route.py --write-packets packets.txt
# Use a trace-enabled CLAP build and set OSTF_CLAP_NOTE_TRACE_DIR to CAPTURE.
# Enable OSTF_CLAP_CALLBACK_TIMING=1 and OSTF_CLAP_CALLBACK_PCM=1.
CLAP_HOST CLAP_MODULE --sine-ump-callback-render < packets.txt
python examples/sdk/check-addressed-note-ump-capture.py intent.midi2 --callback-render CAPTURE/notes-0.json CAPTURE/notes-0.f32
```

#### Use one instrument with configured MIDI 2.0 and MPE routes

The dual-dialect reference instrument declares raw MIDI and MIDI 2.0 on one port and prefers MIDI 2.0. A host selects an available encoding and supplies the corresponding route. For the MPE audition, the host assigns the notes to member channels 2 and 3 and sends the pressure initialization. For MIDI 2.0 it supplies the dedicated Group 4 and Channel 3 and the two Note Indexes. The instrument keeps one configured route until reset. If events address both configured routes in a block, it refuses the block before updating audio or voice state.

Raw MIDI on unassigned channels leaves the configured voices and the processing budget intact. An uninitialized member ignores Note On until it receives the pressure initialization. The MPE capture report identifies raw MIDI seen on unassigned channels and checks the admitted notes against the expected packets and PCM.

Use the plain MIDI 1.0 sine instrument as a sounding control for the same input. In a Windows x64 Null Audio host at 48 kHz and 512 frames per callback, save and reopen a clip with overlapping A4 notes. In this host the callback stream delivered them consecutively on channel 1. In each capture the host sent CC121 at transport start, then note velocities 64 and 96 with a retrigger at frame 2400 and final Note Off at frame 4800. The plain instrument produced identical 6000-frame stereo PCM before and after reopen, including release. The scoped instrument completed every callback and produced silence, as channel 1 on this fixture is outside its MPE member route. These observations concern callback PCM and MIDI 1.0 routing. Device output and native MIDI 2.0 delivery have separate acceptance cases.

Build both sine modules with `PORTABLE_DSP_CLAP_NOTE_TRACE=ON`. Set `OSTF_CLAP_NOTE_TRACE_DIR` to a fresh directory for each run and enable `OSTF_CLAP_CALLBACK_TIMING=1` and `OSTF_CLAP_CALLBACK_PCM=1`. Pass the active instance's JSON trace and keep the same-named `.f32` beside it.

```sh
python examples/sdk/check-clap-midi1-route-control.py --plain PLAIN_BEFORE.json PLAIN_REOPENED.json --scoped SCOPED_BEFORE.json SCOPED_REOPENED.json
```

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_ump_mpe_clap
python examples/sdk/tools-editing/render_stacked_note_reference.py C_ABI_LIBRARY REFERENCE --no-envelope
python examples/sdk/check-addressed-note-mpe-route.py --midi intent.mid --project PROJECT --reference REFERENCE/expressed.wav --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --require-dual
```

In the Windows x64 capture, REAPER 7.86 used the raw MIDI port for the configured MPE path. Seven messages matched before save and after reopen, and all 8,000 stereo frames matched the independent MPE reference exactly. The same module accepted the seven MIDI 2.0 packets from the reference host. Each route uses the reference appropriate to its value encoding.

A second REAPER capture carried a note on MIDI channel 9 from another track through the same port. The before and reopen reports identify both out-of-route events and match the original PCM. The reference host also interleaves 257 unassigned MIDI messages while the MIDI 2.0 voices are sounding and compares the PCM. The independent CLAP validator on Windows reported 33 passes, zero failures and 11 skips.

#### Replay the saved gates and pressure refusal

Keep the original note and audio captures with the native project, the audition MIDI and the independent reference WAV. Save the accepted comparison and a pressure control that changes only the first note's pressure channel from 2 to 9. The control reuses the original PCM. Replay checks the saved gates independently, confirms the separate channel 9 note and release in both phases, and checks that the changed pressure cannot select the MPE route.

```text
CAPTURE/
  intent.mid
  captured.rpp
  expressed.wav
  before-notes.csv
  after-notes.csv
  before/notes-0.json
  before/notes-0.f32
  after/notes-0.json
  after/notes-0.f32
  dual-mpe-route.json
  before-retargeted.json
  retargeted-refusal.json
```

```sh
python examples/sdk/check-addressed-note-mpe-route.py --isolation-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --dual-mpe-isolation-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Matrix verification recomputes both outcomes from the retained inputs. It uses the project bytes to identify the capture and the saved-note rows to check the gates. Replaying the evidence does not launch the DAW.

### Bank and Program at a Visit entry

The fixture starts playback at Source Tick 3840. It associates the latest explicitly ordered Bank Select MSB and LSB before Program Change on the same logical bus and channel. An earlier Tick is reported separately, and a Bank Select ordered after the Program Change does not affect that Program.

The reference host prepares MIDI 1.0 Bank Select and Program Change messages or one MIDI 2.0 Program Change packet with Bank Valid, depending on the configured destination. The UMP Group comes from the host mapping. The checks use separate in-memory outputs for the two protocols. [MIDI 2.0 Program Change specification](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=56)

Incomplete Bank Select, ambiguous ordering and an unresolved channel produce no Program message. A resolved OSTF Program also produces no message for a transport that has no host route. The cases with different host mappings reopen identical OSTFP bytes.

```sh
python examples/sdk/check-midi-entry.py artifacts/midi-entry
node examples/sdk/check-midi-entry.mjs artifacts/midi-entry
```

[Python fixture runner](../../../../examples/sdk/check-midi-entry.py) · [JavaScript comparison](../../../../examples/sdk/check-midi-entry.mjs)

## OSTFP handoff with retained audio

The reference host opens the saved OSTFP with no native plug-in available. It keeps the opaque settings bound, lists the optional external preset as unresolved and checks any preset bytes supplied by the host against the declared digest. The preset declaration is a generic external asset. Its verified bytes are suitable for delivery to the intended consumer.

The reference host can check a required handoff receipt for saved-audio preview. It requires the SHA-256 pins of the OSTFP and the separately reviewed receipt. The private org.example.ostf.handoff-receipt 1.0.0 supplement must contain the reviewed receipt bytes. The host still checks the saved subjects and requested Tick range before writing a new WAV. [Reference host acceptance test](../../../../examples/sdk/test_ostfp_handoff_preview.py)

Reopen the same OSTFP in the JavaScript reference host using the fixture directory that contains report.json. Supply the two reviewed digests and choose a new WAV path. The host reassesses the required supplement, validates the saved audio subjects and derives the frame boundaries from the Score. Its WAV and PCM hashes can be compared directly with the Python result.

```sh
node examples/sdk/check-ostfp-handoff.mjs FIXTURES --reviewed-companion-archive PROJECT.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 RECEIPT_SHA256 --export-reviewed-companion-preview NEW.wav
```

To apply reviewed retained audio to a reference project, supply the archive digest when requesting a playback approval and when applying it. The SQLite host binds the required companion review to the same revision as the audio selection. A fresh host can reopen the saved audio and review. Undo removes the selection and its review together, with the exact OSTFP still available.

The example compares the Score, Production, DSP graph document, input, settings and retained WAV identities with its expected subjects. It checks the authored source channel and Tick range before decoding the retained audio. Changes to the input, graph, settings or requested range produce a refusal before PCM decoding. The relationship remains unassessed because the fixture contains an independently authored waveform.

The Python runner exports the accepted OSTFP, three changed archives and the report. The JavaScript runner reopens each archive and independently checks the retained asset, routing, settings, optional preset and dependency mismatches. The example uses the pinned 5.4 fixture and supported migrations to build an edition 2.0 OSTFP. [Python handoff runner](../../../../examples/sdk/check-ostfp-handoff.py) · [JavaScript archive checker](../../../../examples/sdk/check-ostfp-handoff.mjs)

If a member fails its SHA-256 check, the edition validator reports the member path alongside the error code. A byte-level integrity failure has no JSON Pointer.

If an expected member is missing or a path is declared twice, preflight reports the Manifest path field and the declared asset or document ID when available. This retains the existing invalid-manifest code. The DAWproject handoff refuses before writing and leaves the source archive and any previously exported project intact.

```sh
python tools/bootstrap_baseline.py
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff --with-missing-members
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff
```

### Transfer instrument state between hosts

Resolve the saved instrument by plug-in format and ID, then read its bound Production state through the OSTFP reader. The reference CLAP host saves a gain of 0.5. The runner puts that state in an OSTFP and restores it in a separate process. The receiver checks both stereo channels of a 64-frame A4 audition at 48 kHz against the expected waveform and saves the same state bytes again.

An absent instrument, a different ID and a state version refused by the installed instrument each preserve the original archive. The reference findings identify the instrument, state member and Production field. A mismatched member digest is rejected by the SDK before opening the instrument. An optional external preset can be verified against its digest using host-supplied bytes. The reference host leaves Bank and Program unmapped and never uses the external preset as a substitute for saved native state.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_poly_clap
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/instrument-transfer
node examples/sdk/check-instrument-preset-transfer.mjs artifacts/instrument-transfer
```

[Instrument state runner](../../../../examples/sdk/check-instrument-preset-transfer.py) · [JavaScript transfer verifier](../../../../examples/sdk/check-instrument-preset-transfer.mjs)

The same runner tests a required external preset containing the reference instrument's serialized state. The receiver checks the authorized bytes against the Manifest and requires exact identity with the saved native state before instantiating the instrument. Missing bytes, a wrong digest and a separately hash-pinned preset whose bytes differ from the saved state all refuse before the host call. The authorized case recalls the instrument from the external bytes in a fresh process. Add `--require-external-recall` to the JavaScript verifier to require this evidence.

Keep the archive identity from the earlier assessment before requesting the preset. When the selected OSTFP changes, the reference receiver reports SDK.STALE_ARTIFACT at /originalIdentity/sha256 before starting the instrument. The control changes only the ZIP comment and supplies the correct preset. The JavaScript verifier can require this control with --require-archive-freshness.

For an independent host, save the native project after loading the authorized state. Open it in a fresh process and save a second snapshot. Extract the instrument state bytes from each snapshot using the host's format, and export the same 48 kHz stereo Float32 interval before and after reopening. Also export an alternate-preset control with the same notes and extent. The checker compares the extracted states with the OSTFP preset, verifies exact PCM recall and requires a different control waveform.

```sh
python examples/sdk/check-instrument-recall-capture.py REQUIRED_OSTFP AUTHORIZED_PRESET SAVED_PROJECT REOPENED_PROJECT SAVED_STATE REOPENED_STATE RECALLED_WAV REOPENED_WAV CONTROL_WAV --instrument-id CLAP_ID
```

To retain two independent offline recall captures, place `source.ostfp`, `preset.bin` and `capture.json` at the evidence root. Put the two hosts' files in `primary` and `peer`. Each directory contains `saved-project`, `reopened-project`, `saved-state.bin`, `reopened-state.bin`, `control-state.bin`, `recalled.wav`, `reopened.wav` and `control.wav`. Record the instrument ID, event scope and the host, instrument, project and alternate-state hashes in the capture record. The verifier reads the supplied state and the extracted state bytes with the development SDK's preset authorization check.

```sh
python examples/sdk/check-instrument-recall-capture.py --evidence EVIDENCE --archive-sha256 REVIEWED_SHA256 --retain COPIED_EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-native-recall-evidence EVIDENCE
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-native-state-recall
```

Pass --archive-sha256 with the digest recorded in the earlier OSTFP review to bind the capture replay to that source. Even a change to the ZIP comment is rejected before the verifier reads the native project and PCM. The Transit and REAPER captures passed against their previously recorded archive identity.

The JavaScript verifier runs the same archived preset and offline PCM checks with an independent SDK binding. It checks the reviewed OSTFP before reading the preset or host captures. Each host must reproduce its own recorded PCM on reopen. The report also identifies the first frame that differs between hosts.

```sh
node examples/sdk/check-instrument-recall-capture.mjs EVIDENCE --archive-sha256 REVIEWED_SHA256
```

The JavaScript result covers preset-state recall and offline save and reopen. Separate evidence is required for note-event delivery, real-time execution and physical output.

The distribution tests generate a synthetic two-host capture and replay it with the installed Python wheel and npm package. The report hashes the result and records six refusal controls. To reproduce a real DAW observation, use the recorded capture inputs.


The instrument evidence query also accepts the reviewed OSTFP digest with the preset-native-state-recall operation. A match includes the source archive identity in the result. A mismatch returns SDK.STALE_ARTIFACT before replaying the host capture.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-native-state-recall --archive-sha256 REVIEWED_SHA256
```

Two independent hosts saved and recalled the same 12 authorized CLAP state bytes. In each host, the 24,000-frame stereo Float32 export at 48 kHz matched after a fresh-process reopen, and changing the preset changed the control export. The two hosts' audio first differed at frame 2,400, where their second same-pitch MIDI 1.0 note begins. The query reports the verified recall and the cross-host PCM difference with `REFERENCE.HOST_PCM_DIFFERS`. [Two-host recall verifier](../../../../examples/sdk/check-instrument-recall-capture.py)

For the overlapping-note control, replay the saved and reopened projects with a trace-enabled instrument. Keep each CLAP note trace and Float32 WAV under the delivery directory, for example as same-channel-primary-saved.json and same-channel-primary-saved.wav. The cases are same-channel and separate-channels, the roles are primary and peer, and the phases are saved and reopened. In delivery/capture.json, record the traced instrument's SHA-256 as instrumentExecutableSha256. The verifier uses the CLAP seconds timeline and checks that events and PCM are stable across reopen.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-overlap-delivery
```

The authored notes span frames 0–4,800 and 2,400–7,200. In the same-channel case, one host sent all four events at their intended positions with no note IDs. The other host sent a note-off for the first note at frame 2,400 before starting the second note, and ended the second at 4,800. The events were stable after reopen. In the separate-channel control, the first host preserved both lifetimes and delivered the notes on distinct channels. The second still delivered both notes on the first channel and shortened the lifetimes. The capability query reports these observations separately from preset-state recall.

For the split-instance case, assign one note to each of two copies of the same instrument and recall the authorized preset into both. Render the mix and separate solo controls. Repeat the mix after opening the saved project in a fresh process. Retain the two host captures under split-instances in the recall bundle. Use primary and peer as the host prefixes.

| Files per host | Evidence |
| --- | --- |
| primary-saved-project and primary-reopened-project | Native project bytes pinned by savedProjectSha256 and reopenedProjectSha256 in the primary capture record |
| primary-saved-1.json, primary-saved-1-state.bin and corresponding files for instance 2 and the reopened phase | CLAP trace and extracted preset bytes for each instance |
| primary-saved.wav, primary-reopened.wav, primary-solo-first.wav and primary-solo-second.wav | Stereo Float32 mix and solo exports covering the same 24,000 frames at 48 kHz |

Put the primary and peer capture records and the instrumentExecutableSha256 value in split-instances/capture.json. The checker verifies each instance's state and gate, exact reopen PCM, and the summed solo reference. Both tested hosts reproduced the same 24,000-frame mix byte for byte. In each host the mix differed from the sum of its solos by at most 3.73 × 10⁻⁹ in Float32 amplitude.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-split-instances
```

To test pressure on the first of the isolated notes, use the Score's pressure position and value. Save the pressure audition, reopen it in a fresh process, and capture both CLAP inputs, both instrument states, the full mix and the untargeted solo. Store the captures in split-pressure in the same evidence bundle, using the split-instances filenames and the same capture.json fields, without the solo-first export. The checker uses the clean solos, checks that the second solo is unchanged, locates any delivered pressure, and checks the mix over the remaining note duration and release.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-split-pressure
```

In the measured 48 kHz fixture, the score's pressure value of 32 targets the first A4 at frame 3,600. One host delivered CLAP Pressure there, and its stereo mix matched the expected 32/127 gain on the first voice with maximum absolute error of 3.73 × 10⁻⁹. The other host delivered the note starts and ends, with no CLAP Pressure in the trace and no change from the clean mix. Both hosts retained their own results after reopen, and their untargeted solos matched their clean references. The query records the missing pressure as `REFERENCE.CLAP_PRESSURE_NOT_DELIVERED` for the observed route.

The reference sine instrument also permits an offline gain translation when the target note has its own instance. Apply the pressure ratio to the authorized preset gain. In the 48 kHz fixture, the gain holds at 0.5 before frame 3,600 and then steps to 0.5 × 32/127. Sharing that instance with any other score note returns `REFERENCE.GAIN_TARGET_NOT_ISOLATED` with both note IDs. This is a reference audition policy for this instrument and its state layout.

Generate the offline fixture with the checkout's Python SDK. The command writes the same OSTFP and authorized preset used in the host captures, a frame-based plan and four stereo Float32 WAV references calculated from the sine formula. The plan lists the note gates, velocities, target, gain step and shared-instance refusal. It records the fixture hashes. The generated WAV files are expectations.

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE
```

To check one host independently, apply the plan and save and reopen the project. In the generated directory retain the native snapshots as saved-project and reopened-project. Name the traces saved-first.json and saved-second.json, and use the corresponding names for reopened. Save the state bytes as saved-first-state.bin and similarly for the other instance and phase. Add saved.wav, reopened.wav and solo-second.wav. In capture.json record host, hostVersion, os, architecture, hostExecutableSha256, instrumentExecutableSha256, savedProjectSha256 and reopenedProjectSha256. The checker replays the expected data and compares the received events and decoded PCM. Use the comparison option when an independent capture from another OS is available.

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE --verify-capture
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-hosts OTHER_CAPTURE
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-captures OTHER_CAPTURE
```

The host comparison checks two different host executables and permits the same instrument build on the same operating system. REAPER 7.86 and Transit 0.7.6 on Windows x64 delivered the gain step at frame 3,600 using the same CLAP instrument build. Each host saved and reopened its own project with both authorized instance states. The four decoded stereo exports matched byte for byte over all 24,000 frames. Both untouched solos also matched byte for byte. This verifies the observed Windows offline route across two hosts.

Build the native-note CLAP example with `PORTABLE_DSP_CLAP_NOTE_TRACE=ON` and set `OSTF_CLAP_PARAMETER_TRACE=1` for the capture. Retain the peer's saved and reopened projects, both state files and callback traces per phase, both mixes and the second solo in `split-gain`. Use the split-instance filenames without the host prefix and record the project hashes, instrument executable hash, hostRole, instanceByNote and sharedInstanceByNote in capture.json. Include the clean and native-pressure controls in the same bundle. The verifier checks the received gain step and state, the untouched solo, exact PCM after reopen and tolerance against the native-pressure output.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain
```

In the Windows x64 capture, the alternate route delivered gain 0.12598425 at frame 3,600 in both phases. The rendered output differed from the other host's native-pressure render by at most 3.73 × 10⁻⁹. The native-pressure query still reports the original delivery loss on the peer.

To compare this offline route across operating systems, retain an independently captured matrix from each OS using the same OSTFP, preset and SDK version. The comparison replays both bundles, requires distinct native binaries, and checks the route and the shared-instance refusal. It reports PCM byte equality and maximum sample error separately. Samples outside the absolute tolerance of 2⁻²² produce the first affected frame and channel. This checks offline rendering.

```sh
python examples/sdk/check-instrument-adoption.py FIRST_MATRIX --compare-isolated-gain SECOND_MATRIX
```

To check the same gain change during playback, enable the callback timing and PCM traces with `OSTF_CLAP_CALLBACK_TIMING=1` and `OSTF_CLAP_CALLBACK_PCM=1`. Open the saved and reopened projects in fresh processes at each of two different callback sizes. Capture both instrument outputs upstream of the muted master. Keep the state bytes, trace and interleaved Float32 output for each instrument in `gain-playback`, using prefixes short-saved, short-reopened, long-saved and long-reopened. For each prefix retain the project as PREFIX-project and each instrument's files as PREFIX-N-state.bin, PREFIX-N.json and PREFIX-N.f32, where N is 1 or 2. Record the instrument executable hash and each run's driver, sample rate, reported block size and final playing position in capture.json.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain-playback
```

The verifier aligns each instrument's PCM to the project clock using the received events. It checks the gain step, compares 12,000 frames per instance across playback runs and checks the sum against the offline mix. On Windows x64 with REAPER 7.86 the observed blocks were 144 and 1,024 frames at 48 kHz. The sum differed from the offline mix by at most 3.73 × 10⁻⁹ and every measured callback ran within its block duration. This observation covers the plug-in callback before the master. Allocation, blocking I/O and device output need their own evidence.

To check playback for one host, extend its verified offline capture with a playback directory. Open the same saved and reopened snapshots in fresh processes. Keep saved-first.json and saved-first.f32, and the matching files for the second instance and reopened phase. Record hostExecutableSha256, instrumentExecutableSha256 and each phase's projectSha256, device and observedPositionFrames in playback/capture.json. A transport that advances with empty instrument traces and PCM is reported as observed-unavailable with the phase and instance IDs.

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE --verify-playback
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-playback OTHER_CAPTURE
```

After stopping, unload the instrument or open an empty project and wait for the trace sidecars to finish writing. The initial Transit capture contained only the empty activation records. After explicitly unloading the instrument, Transit 0.7.6 delivered the gain step at frame 3,600 in 480-frame callbacks at 48 kHz. REAPER 7.86 and Transit reproduced identical PCM for both instrument outputs over 12,000 frames, before and after reopening. The comparison covers the instrument callbacks.

The Windows Debug reference host separately measures callback allocations, frees and process I/O for the isolated gain route. Build the runtime, host and CLAP instrument with the shared MSVC Debug CRT. The controls exercise allocation and free in the instrument module and a synchronous read before any measured callback. The test restores the reference preset outside processing, applies the output gain at frame 3,600, and compares against both the unmodified signal scaled by the authored ratio and the native pressure render. It requires identical PCM across block sizes and checks the second instrument against its unaltered control. The observation covers the reference host's instrument callbacks.

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_DEBUG_INSTALL -DCLAP_INCLUDE_DIR=CLAP_INCLUDE -DCMAKE_BUILD_TYPE=Debug -DPORTABLE_DSP_CLAP_ISOLATED_GAIN_PROCESS_CHECK=ON
cmake --build CLAP_BUILD --config Debug --target portable_dsp_clap_test portable_dsp_sine_native_clap
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_sine_isolated_gain_process -V
```

To verify the master and process output, insert a trace-enabled unity CLAP gain on the master and capture the host PID with the WASAPI packet clock. For each playback configuration, run both an immediate start and a start with 12,000 silent frames before the audition. Shift both notes and the gain step together for the latter. Retain the project, state and instrument traces as in the playback bundle. In gain-master, suffix each playback prefix with immediate or preroll and add PREFIX-master.json, PREFIX-master.f32, PREFIX-process.json and PREFIX-process.f32le. Record the instrument, master tap and process observer executable hashes in capture.json.

```sh
portable_dsp_c_wasapi --capture-process PID PROCESS.f32le 48000 --packet-clock --event-wait --announce-ready
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain-master
```

The verifier compares instrument PCM with the master tap, then aligns the process PCM using a unique waveform segment after the gain change and checks packet-clock coverage. In the Windows x64 REAPER 7.86 capture at 48 kHz, the immediate start showed a linear fade confined to the first callback. The 144- and 1,024-frame configurations differed at 143 and 1,023 frames, respectively. With silent preroll, the full 24,000-frame comparison matched byte for byte in both saved and reopened projects. The observation ends at Windows process loopback.

For the stacked-note pressure audition, route the two notes to separate instances of the same restored CLAP instrument. Send the first note's pressure to its instance. The reference sine instrument uses the latest valid Volume or Pressure value as a linear gain ratio. The checker uses the Score clock and the fixture's 1200-fold audition stretch. It checks the received note gates and pressure address before comparing the PCM against the two solo captures.

```text
CAPTURE/
  saved-project.bin           reopened-project.bin
  saved-first-state.bin      reopened-first-state.bin
  saved-second-state.bin     reopened-second-state.bin
  saved-first-trace.json     reopened-first-trace.json
  saved-second-trace.json    reopened-second-trace.json
  first.wav  second.wav  expressed.wav  reopened.wav
```

```sh
python examples/sdk/check-instrument-pressure-capture.py REQUIRED_OSTFP AUTHORIZED_PRESET CAPTURE --instrument-id CLAP_ID
```

For the single-instance MPE audition, supply the required preset to the MIDI delivery checker. The checker reopens the OSTFP with those authorized bytes and compares them with the state extracted from both native project snapshots before checking the two event traces and audio exports. The host adapter keeps the member channels and same-frame release and initialization order. The reference state comparison expects the exact MPE fixture Score.

#### Send events in the exported frame order

The example checker exports an ordered packet schedule from the reopened fixture. It includes the OSTFP and Score digests, sample rate, audition frame scale and each packet's frame, note ID, role and MIDI bytes. A host adapter dispatches the packets at block-relative offsets in array order. At frame 4096 it sends Note Off, initial channel pressure and Note On. The adapter can follow the array directly without guessing the role of zero pressure or matching particular pitches.

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --export-schedule > schedule.json
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json observer.json --ordered-schedule
```

Use a shell that redirects native stdout as UTF-8. Keep the exported schedule intact and use the same frame scale when exporting and verifying. The checker refuses a schedule with reordered same-frame packets, even if it accompanies a valid observer trace. The original Standard MIDI File mode remains available. The schedule is an example format, independent of SDK API and OSTF schema versions.

On Windows x64, an independent DAW used a small scheduling stage before a single CLAP instance, with a silent audio item and no imported MIDI item. Offline renders at 48 kHz delivered all ten packets before and after native project reopen. The required preset state and decoded stereo PCM matched exactly across both renders. Peak absolute error versus the independent reference waveform was below 6.46e-8. This evidence covers one continuous offline pass from frame zero. Seek, loop, device playback and other plug-in formats require their own checks.

To verify a changed block partition, add `--require-repartition` to a run with `--after-reopen TRACE WAV` and `--reference-instrument-wave WAV`. The checker requires identical packets in the same order at the same project frames, identical decoded PCM and a recorded change in at least one packet's offset within its callback block. Two identical offset sequences fail with `mpe-event-block-offsets-unchanged`. Check the receiving plug-in's reported callback lengths separately when verifying a particular block size.

The same independent DAW rendered the schedule with observed 256-frame and 480-frame callbacks after disabling anticipative FX for the test. The three packets at project frame 4096 moved from callback offset 0 to offset 256, in the same order. All four renders (save and reopen for each size) delivered the same ten packets and exactly the same decoded PCM. These are offline results.

#### Rebuild the instrument state before a seek

For a sample-exact seek in the reference host, reset the instrument, replay the ordered packets from the initial state, and discard audio before the target frame. Continue from the same instrument state at the target and send its packets in the first audible block. The fixture seeks to frame 3120 during overlapping notes and pressure, to frame 4096 at channel reuse, and to frame 4301 during a release tail. Each resumed stereo signal must match the continuous render sample for sample. A control that restores only the held notes and current pressure differs because the synthesizer restarts its oscillators and envelopes.

The native cold-seek exercise distinguishes a host that resumes the transport from one that reconstructs the voice. At 48 kHz, play A4 from frame 0 through 47999 and C5 from frame 48000 through 71999. While A4 is sounding past frame 12000, seek backward to that frame. Supply the live CLAP trace and stereo process capture, plus continuous and cold-start Float32 renders ending at frame 96000. The verifier binds the captured onset, release at the seek, and the later C5 on the activation and song clocks. It confirms silence after the release tail and checks that the remaining live samples match the cold-start render. A verified observation identifies the missing held-note reconstruction and does not certify the host for continuous-sound seeking.

```sh
python examples/sdk/check-held-note-seek-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE
```

For muted preparation, place a signal switch after the instrument and start playback at song frame zero. Set the switch to zero at frame zero and one at the requested opening frame. Keep the ungated export as `reference.wav`. Supply the saved project as `gated.project`, the offline exports as `gated-bounce.wav` and `gated-reopened.wav`, and the live trace and process capture from gated playback. The checker identifies the opening of each waveform separately. With exact timing required, it rejects gates that delay output even when the signal matches the reference after the measured opening. On the measured host, a mixer mute opened late for the inside-block case. The CLAP signal switch opened on the requested sample in live and offline playback.

```sh
python examples/sdk/check-held-note-seek-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --muted-prefix-frame 12001 --gate-module SWITCH_MODULE --require-exact-prefix
```

In the two-instance switch exercise, shift the second copy of the note clip by 30025 frames. Keep its output silent while it advances to reference frame 12001. At song frame 42026, close the outgoing gate and open the incoming gate on the same sample. Shorten the outgoing A4 so its Note Off arrives at frame 45000. Both instances use the same local note ID for A4. The incoming A4 continues until frame 78025.

Compare live, offline and reopened stereo PCM with the continuous reference up to the switch and then from the incoming reference frame onward. Retain separate traces for both instances and the two offline exports alongside the native project. A control sending Note Off to the incoming voice at frame 45000 fails both event and PCM checks. This exercise uses a scheduled switch on a running timeline. Loop transport and generation-aware event admission have separate acceptance conditions.

```sh
python examples/sdk/check-instrument-switch-capture.py CAPTURE_DIRECTORY OUTGOING_TRACE.json INCOMING_TRACE.json HOST_EXE CLAP_MODULE SWITCH_MODULE
```

To check the native loop route with the same fixture, enable the half-open loop from song frame 12001 to 60001. Start playback at the loop start and record three complete cycles. Supply the host's loop declaration, live stereo capture and CLAP trace, plus the continuous and cold-start Float32 exports and the input project. The checker verifies each C5 Note On at frame 48000 and Note Off at the wrap, using both the song clock and the activation clock. It reports the loop flag observed on the events. The cold-loop observation requires a short release across each wrap and silence until the next C5, even though the continuous reference has a sounding A4 in that interval.

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE
```

The measured host did not set the CLAP loop flag on these events, even though the song clock returned to the configured loop start. Two captures agreed sample for sample. Another capture passed event verification but failed the second-cycle PCM check. On a PCM mismatch the verifier reports the comparison, cycle and first differing song and capture frame.

For simultaneous instrument output and process capture, enable the trace build and set OSTF_CLAP_CALLBACK_PCM to 1. Give the verifier the PCM sidecar identified by the live event trace using the callback PCM option. The reference instrument preallocates space for 524288 stereo frames at activation and writes the interleaved Float32 file during deactivation. A gap in the recorded frames or the frame limit makes the sidecar incomplete. The checker compares the instrument and process clocks independently before reporting the layer where a mismatch was observed.

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --callback-pcm CALLBACK.f32
```

For a third measurement point, insert the trace-enabled CLAP Gain Preview at unity as the last effect on the master track. With callback PCM recording enabled, the gain example writes its own mix trace and PCM sidecar. Supply both files and the gain module to the verifier. It compares the source instrument, master insert and process capture against the same loop and aligns their frame origins separately. A failure reports the first differing frame in the affected observation. This tap measures the master insert output, upstream of the host's final output and the capture path.

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --callback-pcm CALLBACK.f32 --master-tap MIX_TRACE.json MIX.f32 GAIN_MODULE
```

The WASAPI process capture can also record packet clocks. Each row gives the copied PCM frame, frame count, flags, reported device position and QPC timestamp in 100-nanosecond units. The packet checker compares a recurring audio marker in the concatenated PCM and on the packet clock. With a simultaneously recorded master and an aligned marker, it reports unobserved master ranges and separately counts differences in received PCM. The device position remained constant in the measured process loopback, so this comparison used QPC. [Microsoft GetBuffer reference](https://learn.microsoft.com/windows/win32/api/audioclient/nf-audioclient-iaudiocaptureclient-getbuffer)

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le 48000 --packet-clock > PACKETS.json
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --anchor FIRST --anchor SECOND --anchor-period-frames 48000 --master MIX.f32 --master-alignment MASTER_ANCHOR MASTER_START MASTER_END
```

##### Check master window continuity

Use the strict comparison below to require complete observation of the selected master window. The command returns a failing exit status and reports separate diagnostic codes for unobserved frames, changed PCM, and discontinuity flags on packet boundaries inside the window. Startup and drain outside the comparison window remain visible in the packet diagnostics. This compares the host master tap with Windows process loopback. Physical device delivery and host scheduling deadlines require separate measurements.

```sh
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --anchor FIRST --master MIX.f32 --master-alignment MASTER_ANCHOR MASTER_START MASTER_END --require-continuous-master
```

Pass the event wait option to measure WASAPI buffer notifications instead of periodic polling. Packet-clock version 2 also records the worker's raw QPC counter at acquisition, the QPC frequency and the number of audio notifications received. The checker compares acquisition age and worker spacing at packet-clock jumps. It continues to accept version 1 receipts. Compare observations over the same musical window because the startup and final drain can contribute different spans. [Microsoft SetEventHandle reference](https://learn.microsoft.com/windows/win32/api/audioclient/nf-audioclient-iaudioclient-seteventhandle)

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le 48000 --packet-clock --event-wait > PACKETS.json
```

To run a controlled interruption, wait for the capture-ready JSON line on standard error before sending Play. Record the raw Windows QPC counter immediately before sending the command and after its reply on the same clock as the readiness line. The optional drain pause delays the capture worker once after the stated number of copied frames without holding a packet buffer. The receipt records both ends of the measured pause. Keep the master tap active and compare timed packets around the pause. A gap and a waveform difference after a controlled delay demonstrate that delaying the capture worker can reproduce this pattern in the fixture. The same pattern alone cannot identify the trigger of a previous uninstrumented gap.

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le --packet-clock --event-wait --announce-ready --pause-drain 85000 120 > PACKETS.json
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --launch-clock LAUNCH.json
```

```json
{
  "captureReadyQpc": 2201315103845,
  "qpcFrequencyHz": 10000000,
  "playSentQpc": 2201315606747,
  "playReplyQpc": 2201316088780
}
```

```sh
python examples/sdk/check-mpe-clap-playback.py prepared-plan CLAP_HOST MPE_MODULE
```

The receipt records the seek frames and the different block sizes used before and after each target. For other instruments, an exact resume requires a reproducible initial state and every relevant input during reconstruction. The acceptance run covers the reference instrument's offline behavior. A DAW's interactive seek, device playback, and the cost of replaying longer histories require separate evidence.

The same reference run also restarts the half-open interval from frame 4096 to frame 6500 three times while the CLAP instance stays active. At each restart, the host advances its transport generation and rebuilds the instrument state. An event keeps the generation of the transport that queued it. The host drops an old-generation Note Off before handing the current block to CLAP, and still delivers the current generation's identical MIDI bytes at the correct release frame, 6144. The receipt reports the stale-event code, note ID and frames. All three loop passes must match the continuous PCM for that interval. In the unfiltered control, the stale Note Off succeeds at the MIDI boundary and releases a held note early. This test covers scripted, offline transport restarts in the reference host.

#### Prepare the next instrument instance ahead of a held-note loop

The loaded VST3 module also has a two-instance reference test. The standby instance reconstructs the first 4000 frames in blocks of up to 113. The audible output uses the active instance before the boundary and the standby instance after it. At the switch, the host rejects the old Note Off with `stale-transport-event`. Both channels match continuous playback through the scheduled releases at frames 4800 and 7200. Delivering that same event with the active generation changes both channels in the first block. The test runs offline and records the result under `preparedInstanceSwitch`.

Enable the CMake option below to repeat the waveform comparison with VST3 realtime process mode and the Windows shared Debug CRT observation hooks. The build needs Portable DSP linked with the same Debug CRT. The named CTest verifies the same sample comparison and reports a separate count for this fixture. On Windows x64 the probe recorded 131 processor calls, zero CRT allocations and frees, and zero process I/O counter increments during those calls. Setup allocations and a control read registered as expected. Calls are driven by the reference host. External audio-device deadlines and whole-host scheduling require separate measurements.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build/vst3 -DPORTABLE_DSP_VST3_PROCESS_CHECK=ON -DCMAKE_BUILD_TYPE=Debug \
  -DVST3_SDK_ROOT="PATH_TO_VST3_HEADERS" -DPortableDSP_DIR="PATH_TO_DEBUG_PORTABLE_DSP_CONFIG"
cmake --build build/vst3 --config Debug
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_prepared_switch_process --output-on-failure -V
```

The VST3 restart fixture uses the same bounded inbox across four seek cases. It replays the prefix into one reset instance at frame 4000. A stale release or expression event is filtered, and both output channels match continuous playback. In separate controls, clearing the captured generation changes the first block. This checks a loaded module and the direct instrument on Windows x64.

The ready-seek reference separates the requested transport generation from the position of the currently playing instrument. The control side prepares the standby VST3 instance and offers its route, generation, exact project frame, processor slot and sample rate. At the block boundary the audio owner adopts only the matching registered standby. When preparation is late or the offer differs from the request, the active processor continues from its current frame. The control side waits for the disposition before reusing a slot.

At both 44.1 and 48 kHz, the host compares 512 frames of continuing audio across refused offers, then switches and compares both channels with continuous playback at the target. It verifies that a superseded request leaves the correct queued target available, and that a release from the old generation is refused after the switch. The test exercises a standalone native host and a loaded VST3 instrument.

```sh
ctest --test-dir build/vst3 -R portable_dsp_vst3_ready_seek_handoff --output-on-failure -V
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_ready_seek_process --output-on-failure -V
```

The threaded reference uses one fixed-capacity queue for the control worker's prepared offers and one for the audio owner's receipts. Publishing removes the slot from the worker's writable set until it consumes a receipt. A refusal returns the offered slot to the worker. Acceptance returns the previous active slot, which the worker can then reset and prepare for a later seek. The host pauses the worker halfway through preparation and compares playback on the active instance. It then performs a forward and a backward switch at both sample rates. The test gates run outside the audio-side admission and processor calls.

```sh
ctest --test-dir build/vst3 -R portable_dsp_vst3_threaded_seek_handoff --output-on-failure -V
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_threaded_seek_process --output-on-failure -V
```

The CLAP reference host can also start the next pass on a separately activated instance whose state has been reconstructed ahead of the wrap. It replays the prefix on that instance without routing the prefix audio to the output. At the boundary, the host splits the output block, switches to the prepared instance, and uses the retired instance for the next preparation. Events on the exclusive end are outside the loop. The instrument's preset state and reconstructed playback state have separate roles in this workflow.

The same playback checker reports this test under preparedLoop. The interval runs from frame 3120 through 6143 and starts with two held notes. With 509-frame host blocks, both wraps across three passes occurred inside a block and all three continuations matched the corresponding continuous stereo PCM. A reset instance without the prefix was silent at the loop start and failed the comparison.

A worker prepares the standby instance and hands it back only after reset and prefix processing succeed. The test withholds the worker and checks that a request returns without acquiring a still-pending instance. The offline driver waits for completion before rendering a block that ends at the wrap. At the handoff, the selection checks readiness without waiting. Each receipt reports the slower of the two measured worker preparations. That measurement covers reset and prefix processing after the worker starts. It excludes queue delay, device deadlines and independent DAW scheduling.

If the next instance is late, the reference chooser checks the requested transport route and generation against ready inputs. A matching prepared instance takes priority. Otherwise it selects already decoded PCM that the host authorized for that exact source and interval, or silence when neither input matches. The receiver holds that choice until the next wrap. A late result from the previous generation cannot take over a cycle partway through.

The CLAP reference harness deliberately withheld preparation at a wrap. It used the previously verified continuous PCM as the retained source, reproduced the entire 3024-frame cycle without waiting for the worker, and resumed the instrument at the next wrap with fresh prepared state. A stale preparation paired with stale PCM selected silence. The receipt records these results under lateLoopFallback. For a file-backed fallback, load and verify the media before the wrap. This test exercises selection and PCM in an offline reference host.

The playback receipt also includes `workerPublication`. A successful worker publishes its generation and next event index through a single-use slot after its last access to the standby instrument. The boundary reads that slot once with an acquire load. The offline test driver controls the worker schedule separately. It tests a late publication during the first retained cycle, then changes the source window to `[4096, 6500)` while the old result is still available. The stale result loses to the PCM authorized for the new interval. Once a worker publishes the new generation, the prepared instrument takes priority and reproduces the new interval sample for sample. This example changes neither the Portable DSP ABI nor the OSTFP format. Whole-host real-time behavior and worker publication in an independent DAW require separate checks.

The playback receipt's `preparedLoopAdmission` field follows a delayed Note Off across the switch to the new instance at frame 4096. The producer retains the generation captured when scheduling that event. The bounded single-producer, single-consumer inbox refuses a write when full. The consumer rejects the old event with `stale-transport-event` even though route, channel and pitch still match. Three current events at the same boundary retain their order, and the current Note Off at frame 6144 still releases the note. Stereo Float32 PCM matches uninterrupted playback exactly. In the control, removing the old event's generation changes the first block. The reference host uses an offline coordinator to schedule the producer outside the render call. Callback deadlines and independent DAW integration require separate evidence.

#### Reject events from a previous transport before adapter delivery

The CLAP and VST3 reference hosts use the same event admission example. The host assigns a route identity local to the receiving activation and a transport generation within that route. It records both on each event when queued. On a seek or loop restart the host advances the generation and reconstructs the required audio state before sending new-generation events. Keep the original stamp on delayed work. If a counter cannot advance without reusing a stamp, retire that route identity before accepting more events.

The example appends accepted events in their existing order to a caller-owned fixed-capacity block. A different route, an older generation, a future generation, or insufficient space leaves the block and its count unchanged. The host still owns event timing, thread coordination, reset and reconstruction, and decides how to handle a full block. The reference helper requires one writer for the outgoing block and uses the same admission codes before format-specific conversion or delivery.

```text
wrong-transport-route
stale-transport-event
future-transport-event
transport-event-block-full
```

The native tests check that accepted events retain their order and rejected events leave the block untouched. Both adapter receipts report the shared stale-event code, and both compare resumed PCM against the continuous signal. The example is host-side C++ and introduces no SDK exports or OSTF file fields. [Shared admission example](../../../../sdk/portable-dsp/examples/common/transport_event_admission.hpp)

#### Verify event delivery across actual DAW loop wraps

Capture one CLAP activation over several zero-based loop cycles. The checker uses the playing CLAP seconds timeline with the loop flag for position within the song, and the monotonic activation frames to identify separate cycles. It requires the declared spacing between cycles and checks each complete cycle against the ordered schedule. Diagnostics distinguish cycle count, boundary spacing and packet mismatches. The ordinary continuous-capture check continues to exclude loop transport.

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json loop-trace.json \
  --ordered-schedule --loop-cycles 16384 3
```

In the independent Windows x64 DAW test, the playback loop covered the complete MPE phrase and its release tail. At 48 kHz with observed 1024-frame callbacks, three captured cycles each delivered all ten packets. The host's scheduling stage dropped one artificial old-generation Note Off per cycle. The unfiltered control delivered eleven packets per cycle and failed the check. A gate after the instrument silenced output. This test covers live event delivery across complete-phrase wraps. It leaves sample-exact audio and reconstruction at a wrap through held notes to separate tests.

#### Check whether a loop boundary needs instrument reconstruction

Before sending the ordered schedule, use the preflight with start frame, exclusive end frame and the receiving instrument's release-tail length in audition frames. The reference sine instrument uses 480 release frames at 48 kHz. Use unknown for an undetermined tail. A ready result confirms that the schedule and declared tail leave both boundaries clear of carried voices.

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --preflight-loop 0 16384 480
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --preflight-loop 3120 6144 480
```

The check examines instrument state just before the events on each boundary. A Note Off at the exclusive end is outside the loop. A refusal identifies the boundary, note ID, note-on frame and note-off frame, and distinguishes a held note, a remaining release tail and an unknown tail. When a boundary needs state from earlier frames, move it or use a host path that explicitly reconstructs instrument state. For the reference fixture, ending at frame 8671 still intersects the last release window and ending at 8672 includes it. This preflight reads the verified OSTFP plan and emits diagnostics before invoking an instrument. It covers this MPE schedule and the declared release tail.

#### Recover a rendered loop window when the instrument is unavailable

Use a bound whole-track freeze from the MPE handoff example and the authorized frozen package hash. The receiver checks the live snapshot and freeze binding before writing a WAV with the selected half-open frame interval. It copies the integer PCM without changing sample rate, bit depth or channel layout. The receipt binds the source and output hashes to the exact source interval. The two OSTFP files retain their existing Score, instrument state and complete frozen audio.

```sh
python examples/sdk/check-mpe-frozen-handoff.py receive-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 window.wav --start-frame 3120 --end-frame 6144

node examples/sdk/check-mpe-frozen-handoff.mjs receive-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 window-js.wav --start-frame 3120 --end-frame 6144
```

The measured window starts inside two held notes and contains 3024 stereo frames at 48 kHz. Its PCM matches a render that reconstructs the instrument through frame 3119 before opening the output. An independent DAW placed three adjoining copies on an audio track without plug-ins or fades. Both offline renders, before and after reopening, reproduced the expected 9072 frames exactly. The example uses an audio fallback with explicit source coordinates. It does not exercise a live instrument reset at the loop boundary.

The installed Python and JavaScript SDK examples recovered identical WAV files and receipts for the measured PCM24 window and an independent PCM16 fixture. The JavaScript example uses the repository's draft freeze reader and bounded PCM inspection helper. Both examples refuse an untrusted freeze hash, a changed live snapshot, a range outside the retained render, and an existing output path.

To check a receiving DAW export, declare the placement in its export's frame clock. The verifier reopens and authorizes the source window and compares every sample at that placement, with exact silence required outside it. The sample error limit is explicit and uses units of the receiving WAV's least significant bit. The default requires exact PCM after lossless numeric promotion to a shared scale.

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 host-render.wav --start-frame 3120 --end-frame 6144 \
  --placement-frame 12000 --max-error-lsb 1
```

A second independent DAW retained the source PCM24 WAV byte for byte in a portable project with a relative media reference. The PCM16 exports before saving, after reopening and after relocating the bundle had identical PCM and activity limited to frames 12000 through 15023. The source fidelity check refused each export at the declared placement because the peak error exceeded 121 PCM16 least significant bits. An interior region compared with a one-frame shift had a smaller difference, but the verifier does not shift the declared placement. The saved bundle and rerender repeatability are independently verified.

#### Compare a prepared instrument, retained PCM and a second prepared instrument

An independent DAW rendered three adjacent windows on a common frame clock. The first and third use two separately prepared CLAP instances restored from the same instrument state. The middle uses the authorized frozen PCM. Each instrument processed its prefix before reaching its output window. The first instrument started output at frame 3120, the retained audio at 6144 and the second instrument at 9168. The saved project contains this explicit routing schedule.

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 host-render.wav --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3
```

The verifier checks each repetition separately at its expected frame. Before and after reopening, all 9072 PCM24 frames matched the authorized window repeated three times, with silence before the first window. An injected one-frame substitution at the first sample of the middle window failed the second repetition. This measures a scheduled offline handoff in a DAW. Automatic fallback selection from a late worker during a live callback remains a separate check.

#### Verify readiness-based routing during live playback

In a Windows x64 DAW running at 48 kHz with 1024-frame callbacks, a test signal declared whether the second CLAP instrument was ready. The router selected the first instrument at frame 3120 and the authorized retained PCM at 6144. The readiness signal arrived at 8000, and the router continued using retained PCM until frame 9168, when it switched to the second instrument. The test recorded route selection and pre-mute audio separately. The test signal simulates worker readiness. Worker publication and deadline behavior in this DAW remain unverified.

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 live.f32le --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3 --max-absolute-error 0.0000002384185791015625
```

Capture raw little-endian Float32 with stereo channels interleaved at 48 kHz. The host records the rate separately because the file has no header. The verifier requires silence outside the declared placement and checks full-scale sample error per pass. The retained PCM pass matched exactly. Each instrument pass had a peak absolute error of 5.960464477539063e-8 against the authorized PCM24. Existing integer WAV comparisons use capture LSBs and retain their report fields.

To require the retained pass to match exactly while allowing small rounding differences in the surrounding instrument passes, add the one-based option below. The verifier identifies a failing pass and reports its start frame. This option also works with integer WAV captures.

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 live.f32le --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3 --max-absolute-error 0.0000002384185791015625 \
  --require-exact-pass 2
```

A second live test replaced the test signal with readiness published by a worker after replaying the first 3120 source frames into a standby CLAP sine instrument. At frame 6144 the route switched to retained PCM. Readiness arrived during that pass and the route stayed latched. At frame 9168 the prepared instrument took over. Both 144- and 1024-frame runs had an exact middle pass and a peak instrument sample error of 5.960464477539063e-8 relative to the authorized PCM24. The measured callback maxima for the test instrument were 13.1 and 60.1 microseconds, respectively, with zero measured timeline gaps and no instrument callback exceeding its block period.

In a control run, the worker published after frame 9168. With no authorized fallback for that pass, the route selected silence for the full third pass, and the waveform comparison rejected that pass alone. The route capture is taken before the output mute, and the reported callback timings cover the test instrument. Physical output, whole-host deadlines and another live host remain unverified.

Replay the worker case with the command below. Supply the worker observation as one JSON object and the route observations as an array of objects with integer frame and route name. Record the live route at frame 3120, the retained route at 6144 and 9000, and the prepared route at 9168. Supply the complete pre-mute stereo Float32 capture from frame 0 through frame 12191. For the late control, record silence at frame 9168 and add the late-control option. The replay checks the authorized OSTFP audio, the observed readiness and routes, and the PCM together. The reported input hashes identify the replayed files. Route observations cover the recorded frames, and callback counters cover the instrument.

```json
[
  {"frame": 3120, "route": "live"},
  {"frame": 6144, "route": "retained"},
  {"frame": 9000, "route": "retained"},
  {"frame": 9168, "route": "prepared"}
]
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256
```

For the stale Note Off comparison, build the optional CLAP target and use a host that can route both stereo outputs. The first output carries the prepared instrument and the second carries its readiness marker. Use the first live pass and retained middle pass above, and select the prepared output at frame 9168 if ready. Capture two runs with the same host settings, first with ordinary generation checking and then with the test-only override below. Set the receipt variable to a fresh JSON file for each run. The checker verifies the old and active generations, unchanged routing and the first PCM difference on each channel. On Windows x64 the first difference in the unfiltered control occurred at the admission frame, 9168, on both channels.

```sh
cmake -S sdk/portable-dsp/examples/clap -B build/clap -DPORTABLE_DSP_CLAP_WORKER_HANDOFF_TEST=ON \
  -DCLAP_INCLUDE_DIR="PATH_TO_CLAP_HEADERS" -DPortableDSP_DIR="PATH_TO_PORTABLE_DSP_CONFIG"
cmake --build build/clap --config Release --target portable_dsp_worker_handoff_clap
```

```text
OSTF_WORKER_RECEIPT=worker.json
OSTF_WORKER_UNFILTERED_RELEASE=1
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256 --unfiltered-control control.json control-routes.json control.f32le
```

To exercise admission outside the instrument, set the external release mode below and place a host-side MIDI stage before the fixture. The stage captures generation 1 and compares it with active generation 3 at frame 9168. The filtered run sends nothing. The control sends MIDI Note Off bytes 129, 69, 0 at the same frame. Save the stage setting and routing in each host project. Collect its decision separately from the plug-in receipt. The receiver records the MIDI it actually receives. An independent Windows x64 host recorded zero releases in the filtered run and one at frame 9168 in the control. Both projects reproduced their original PCM byte for byte when reopened in a new process. This checks a host-side test stage and a fixture-specific schedule.

```text
OSTF_WORKER_EXTERNAL_RELEASE=1
```

```json
{"admissionFrame":9168,"blockStartFrame":8192,"sampleOffset":976,"queuedGeneration":1,"activeGeneration":3,"forwarded":false}
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256 --unfiltered-control control.json control-routes.json control.f32le \
  --host-decisions decision.json control-decision.json
```

#### Verify a muted reconstruction in a DAW

Render two copies of the same ordered schedule from frame zero. In the second copy, silence the output after the instrument until the target frame, leaving input events and instrument processing active. Keep the target frame in the audible part. The checker compares both complete event traces, requires exact digital silence before the target in the second WAV, and compares decoded PCM from the target onward. Use the test below for frame 3120 and repeat it with the target used in the second render.

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json continuous-trace.json \
  --ordered-schedule --without-stereo-pan --reference-instrument-wave continuous.wav \
  --after-reopen muted-trace.json muted.wav --muted-prefix-frames 3120
```

For the required-preset case, also supply the OSTFP, the authorized external preset, and the native state from each project snapshot using the options below. In the Windows x64 independent DAW test, the restored single CLAP instance received all ten packets without importing a MIDI item. Targets 3120, 4096 and 4301 each had a silent prefix and a continuation identical to the continuous render. An ungated control and a one-frame late gate were rejected. This procedure uses offline renders starting at frame zero.

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN IMPORTED_MIDI SAVED_TRACE --without-stereo-pan --reference-instrument-wave SAVED_WAV --after-reopen REOPENED_TRACE REOPENED_WAV --state-package REQUIRED_OSTFP --external-preset PRESET --host-states SAVED_STATE REOPENED_STATE
```

Use the native-note mode to transfer a score with overlapping A4 notes and pressure targeting one note. The receiver reconstructs the events from the saved score and restores the bound gain preset before replay. The two reference processes compare a digest of 2,080 rendered frames at 48 kHz, and each checks that both channels agree and that note releases and expression follow their individual IDs. The alternate MIDI sine module has a different ID and is refused even when the state bytes are identical. This procedure exercises a standalone host and retains the existing package and SDK contracts.

The capture retains the native note plan, the PCM from both processes and the supplied external preset. The JavaScript verifier derives the plan from the reopened OSTFP and checks both PCM files byte for byte. A separate reference decision refuses the single-channel MIDI 1.0 projection of the addressed pressure event and identifies the two notes active at that tick.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_native_clap
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST NATIVE_CLAP_MODULE artifacts/native-note-handoff --native-notes
node examples/sdk/check-instrument-preset-transfer.mjs artifacts/native-note-handoff --native-notes --require-native-pcm
```

### Resolve a MIDI patch in the receiving host

At a fixed Visit, read the logical bus, channel, Bank Select MSB and LSB, and Program Change with the public playback inspection. In this example the receiver keeps an explicit map from that tuple to a local instrument format, ID and state digest. Bank 0:5 and Program 17 on channel 3 of the voice bus select the receiver's test instrument state.

The runner opens the instrument in a separate process only after finding one exact map entry, an available instrument and matching state bytes. It checks the receiver's test tone. An absent or ambiguous map, an unavailable instrument, missing or changed state, or an unresolved source selection produces a diagnostic before audition. The diagnostic carries the score member, Track, Clip, event, Visit and Source Tick. The score and the receiver's state archive remain byte-identical.

The map is a reference host policy for a single Program Change at a Visit entry. The test verifies which local state is applied. Acoustic equivalence with the sender's instrument, live MIDI delivery and a portable preset map format remain open. Native state from an OSTFP and a separately declared external preset still follow their own binding and verification rules.

```sh
python examples/sdk/check-midi-entry.py artifacts/midi-entry
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/instrument-transfer
python examples/sdk/check-midi-patch-map.py artifacts/midi-entry artifacts/instrument-transfer/matching.ostfp CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/patch-report.json
node examples/sdk/check-midi-patch-map.mjs artifacts/midi-entry artifacts/instrument-transfer/matching.ostfp artifacts/patch-report.json
```

[Patch map test vectors](../../../../examples/sdk/midi-patch-vectors.json) · [Python patch map runner](../../../../examples/sdk/check-midi-patch-map.py) · [JavaScript patch map verifier](../../../../examples/sdk/check-midi-patch-map.mjs)

<a name="instrument-preset-map-draft-v1"></a>

#### Instrument Preset Map draft

The example patch maps used separate local conventions for a plug-in state and a sound bank. Draft 1 defines one optional JSON sidecar. Running the preflight does not amend the Core or OSTFP schemas or the SDK 1.0 interfaces. Existing projects can keep their local mapping and opt in by explicitly selecting a Program Change and supplying the corresponding receiver and binding. [Draft JSON Schema](../../../../spec/6.0/instrument-preset-map.draft-1.schema.json)

The source identifies exact Score bytes, a fixed Visit and one Program Change in a Track and Clip at the Visit entry. Resolve the logical bus, channel and both Bank Select values from the Score. Reject a missing or ambiguous Program Change, an unresolved route or an incomplete Bank before preparing a destination.

The destination identifies the receiving OSTFP by its exact SHA-256 and names an explicitly offered renderer. A bound-state destination identifies the Production channel, instrument device and state asset, and checks the saved state digest. An external-bank-program destination names an external Manifest asset and its digest, together with the receiving Bank and Program. The host supplies authorized asset bytes. The reference opens no URI and never chooses a substitute renderer. A changed Score, package or state requires a fresh map review.

```sh
python examples/sdk/check-instrument-preset-map.py SOURCE.ostfp RECEIVER.ostfp MAP.json --renderer KIND ID
python examples/sdk/check-instrument-preset-map.py SOURCE.ostfp RECEIVER.ostfp MAP.json --renderer KIND ID --asset AUTHORIZED_ASSET
python examples/sdk/test_instrument_preset_map.py
```

The Windows reference preflight resolved the same Voice Bus, channel 3, Bank 0:5 and Program 17 to either bound native state or an external sound bank's Bank 3 and Program 42. The prepared receipt confirms the binding and asset identity. Preset availability inside the asset, state application and the rendered sound require the receiving engine's own checks.

Generate the fixture with the installed Python SDK, then independently compare the prepared receipts with the installed JavaScript SDK. The samples expose the same existing package, Visit and asset APIs in both bindings.

```sh
python examples/sdk/check-midi-entry.py MIDI_ENTRY
python examples/sdk/build-instrument-preset-map-fixture.py MIDI_ENTRY/explicit.ostfp PRESET
node examples/sdk/check-instrument-preset-map.mjs PRESET/source.ostfp PRESET/native.ostfp PRESET/native.map.json PRESET/native.receipt.json --kind clap --renderer org.ostf.portable-dsp.sine-poly-preview
node examples/sdk/check-instrument-preset-map.mjs PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --kind soundfont2 --renderer local-soundfont-receiver --asset PRESET/instrument.sf2
```

Before auditioning, Python recomputes the receipt and passes the checked bytes to the selected local receiver. The Windows x64 reference host restored the CLAP state at gain 0.5 and verified its test render. FluidSynth 2.6.3 played Bank 3 and Program 42, released the note and reproduced the existing reference Float32 PCM hash. Use trusted local host and library binaries for these offline checks.

```sh
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/native.ostfp PRESET/native.map.json PRESET/native.receipt.json --clap CLAP_HOST SINE_CLAP_MODULE > PRESET/native.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --fluidsynth FLUIDSYNTH_LIBRARY --asset PRESET/instrument.sf2 --pcm-output PRESET/external.channel-major.f32le > PRESET/external.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.stale-receipt.json --fluidsynth FLUIDSYNTH_LIBRARY --asset PRESET/instrument.sf2 > PRESET/stale.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --fluidsynth FLUIDSYNTH_LIBRARY > PRESET/missing.playback.json
```

Run the external playback command with external.stale-receipt.json to check SDK.STALE_ARTIFACT. Run it without --asset to check SDK.UNRESOLVED_RESOURCE. Both commands exit with status 1 before loading the receiver. DAW application and live plug-in delivery require their own acceptance evidence.

Use the saved-evidence check after capturing the four results. It rebuilds the package and receipt inputs, checks the captured PCM length, hash, release and channel isolation, and verifies both refusals. The optional adoption matrix entry retains these files for later inspection on another machine. Evidence inspection does not require a plug-in or FluidSynth library.

```sh
python examples/sdk/check-instrument-preset-map-evidence.py --evidence PRESET
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence PRESET
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

In a separate Windows x64 DAW probe, an external projection copied the checked 12-byte CLAP state into a test project. The DAW reopened and saved the projected project with gain 0.5 and identical state bytes. With an empty CLAP search directory, the instrument was unavailable and the saved project retained the same state bytes. Automatic map import remains unverified.

For the offline audio check, use the projected instrument in a single-track project. Place MIDI note 69 at velocity 80 with Note On at frame 1000 and Note Off at frame 4075. Render 10240 frames from frame zero in stereo PCM24 at 48 kHz, with unity track and master gain and no fades, dither or normalization. Capture the project before and after a fresh reopen, then capture a unity plug-in gain control and an unavailable-instrument control.

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav PRESET/unity-render.wav PRESET/missing-render.wav
```

When an independent host supplies only the two restored-preset captures, check the reopen with the following command. The same 10,240 stereo PCM24 frames must match exactly after reopening and differ from the reference by at most one PCM24 code. Use the full check above to verify unity gain and the unavailable-instrument control.

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav --reopened-only
```

The verifier compares before and after PCM exactly, checks the waveform and release against a calculated sine reference, and checks the gain ratio and silence of the unavailable instrument. The Windows x64 capture matched the reference within one PCM24 code. Put all four WAVs in the evidence directory to include the check in adoption-matrix replay. This is an offline test with one acceptance note. Live event delivery needs its own evidence.

Run the same test in a second host with the same checked state. The peer check requires exact PCM on reopen within each host and allows at most one PCM24 code of difference between corresponding host captures. On Windows x64, both independent hosts retained the 12 state bytes after resaving, including when the instrument was unavailable. Their half-gain and unity renders differed by one code at most, and both missing-instrument renders were silent.

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav PRESET/unity-render.wav PRESET/missing-render.wav --peer PEER/before.wav PEER/after.wav PEER/unity-render.wav PEER/missing-render.wav
```

To replay the comparison from the adoption matrix, copy the four peer WAVs into the evidence directory with the peer- prefix while keeping the original four filenames. The comparison checks the submitted audio. Record the host build, plug-in identity, checked state digest and saved native project separately to identify how each capture was produced.

##### Use retained audio if the mapped instrument is unavailable

With both verified host captures present, stage the audition using the existing draft track freeze API. The derived Score places the measured note in a linear interval with one tick per 48 kHz frame. It carries the checked instrument state and covers only the 10240-frame audition. The handoff records the original Visit and preset binding, the derived input package and exact WAV and PCM identities. Preserve the original mapped project alongside this audition.

```sh
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --receive retained.wav
```

Use the receipt digest recorded during review as REVIEWED_SHA256. The receiving example rechecks the current mapping, the linear Score, exact instrument state and the draft freeze before providing the WAV. Use --native-available when the host can use the native instrument. In that case the example leaves the WAV output path untouched. Missing or changed render bytes and changed instrument state cause refusal. Explicit unfreeze preserves the instrument state and the retained media.

In the Windows x64 receiver test, an independent DAW with the CLAP instrument absent imported the verified stereo WAV at frame zero. Its offline exports before and after reopening the saved DAW project matched all 10240 source PCM24 frames. Selection and export of the retained audio were performed by the reference workflow. Automatic fallback selection by a DAW and real-time switching require separate evidence.

###### Select the retained audition from a receiver scan

An adapter can pass the completed scan for the mapped renderer format to the receiver. The inventory uses stable renderer IDs. A matching ID selects the native branch and leaves the WAV destination untouched. An absent ID selects the verified retained WAV and keeps the source archives. An inventory for a different format is refused. A discovery match records availability only. The host still owns state recall, project restoration and playback.

```json
{
  "format": "OSTF-PresetFallbackRendererInventory-1",
  "rendererKind": "clap",
  "rendererIds": ["org.example.unrelated-instrument"]
}
```

```sh
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --native-inventory INVENTORY.json --receive retained.wav
```

The receiving adapter used a Windows x64 DAW's isolated CLAP scan for both branches. It imported the selected fallback audio when the mapped ID was absent, and reopened the saved native session in a fresh process. Both exports matched all 10,240 PCM24 frames. When the mapped ID was present, it recalled the checked state using an existing native test session. Its render differed from retained audio by at most one PCM24 code. The adapter makes the selection outside the DAW. Opening an OSTFP directly in the DAW remains a separate test.

To replay the receiving test, save the two DAW exports in HANDOFF as import-fallback.wav and reopen-fallback.wav. The JavaScript verifier independently checks the preset mapping, restages the freeze from the linear Score, and compares both exports with the PCM in the bound OSTFP asset. The adoption matrix retains the checked files and can replay the comparison without a DAW or plug-in.

```sh
node examples/sdk/check-instrument-preset-map-fallback.mjs --evidence EVIDENCE --handoff HANDOFF --receipt-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

###### Replay the receiver scan with the adoption matrix

Add the optional discovery capture to retain all three observed selections. Store the two fallback exports and the native export under the phase names below. Capture the state bytes exposed by the native receiver after reopening. The native project files are retained as opaque bytes. The replay checks their identities, the extracted state digest, the inventory selection and both audio paths. It does not require the original DAW or plug-in binaries.

```text
DISCOVERY/
  report.json
  native-state.bin
  fallback-inventory.json, fallback.project, fallback.wav
  reopen-inventory.json,   reopen.project,   reopen.wav
  native-inventory.json,   native.project,   native.wav
```

The report identifies the declared host and the captured observations below. Set the optional nativeAudition field to primary or peer to identify which previously verified host audition the native render must match exactly. Omit it for existing evidence that uses the peer audition. Each fallback render must match the retained OSTFP asset exactly.

```text
format = OSTF-PresetFallbackDiscoveryEvidence-1
host, sampleRateHz, frozenSha256, nativeStateSha256
nativeAudition (optional) = primary | peer
runs.{fallback,reopen,native}:
  selection = retained-audio | native-available
  nativeDiscovery: status = not-listed | listed
                   renderer: kind, id
                   inventorySha256
  nativeStateRestored, pcmSha256, frames, projectSha256
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256 --instrument-preset-map-discovery DISCOVERY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-inventory-fallback
```

On Windows x64, the same adapter was exercised with a second DAW. Its isolated CLAP scan returned stable IDs through EnumInstalledFX. In both DAWs, the fallback import and fresh-process reopen matched all 10,240 stereo PCM24 frames. Each native render matched that DAW's own verified audition and restored the original state. The two native PCM captures differed by at most one PCM24 code. [REAPER ReaScript function reference](https://www.reaper.fm/sdk/reascript/reascripthelp.html#EnumInstalledFX)

###### Open the frozen audition directly from OSTFP

The SDK-backed entry point accepts the frozen OSTFP, the reviewed receipt and a current receiving-host inventory. Pass the receipt digest obtained at review. The receiver checks the archive identity, freeze extent, instrument binding, state bytes and retained WAV. A temporary in-memory unfreeze allows inspection of the instrument while leaving the saved input intact. The optional output writes one new file. Its contents are the retained WAV for an absent instrument or the exact native state for an available instrument. For the native route the JSON result also gives the pitch, velocity and audition frame range.

```sh
python examples/sdk/open-preset-fallback.py FROZEN.ostfp HANDOFF.json INVENTORY.json --receipt-sha256 REVIEWED_SHA256 --output ROUTE_BYTES
```

This receiver handles the bounded single-note audition in this fixture. It trusts the reviewed handoff for the original Visit and preset mapping. Rechecking that mapping from the upstream Score and preset requires the full handoff verifier. In the Windows x64 DAW test, the adapter assembled a new native session from the checked state and audition note. The fallback import, fallback reopen and native output matched all 10,240 PCM24 frames. The DAW received its own saved project through the adapter.

###### Choose a route for each frozen track

For a reviewed linear project with multiple frozen Score tracks, the receiver checks each saved instrument and render separately. Supply one completed inventory per renderer format. A confirmed ID selects the bound native state for that track. An absent ID selects its verified render. A missing inventory for the renderer format refuses the handoff. The optional output ZIP contains the exact Score, the route plan and one selected payload per track. The original OSTFP remains the project of record.

```text
format = OSTF-FrozenTrackReceiveReview-1
archiveSha256
tracks[]:
  channelId, renderId, endTick, inputSha256
  renderer: kind, id
  stateSha256, waveSha256
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --output routes.zip
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --retain-channel lead-channel --output retained-routes.zip
```

Use the explicit retained selection when a receiver needs to reproduce the approved WAV for a particular channel. The plan records the unchanged discovery result and the saved native state's asset ID and digest. This allows a host to use the reviewed render even when its scan lists the native instrument. The source OSTFP and its editable state remain available for a later reopen. The same review, asset and frame-range checks apply.

A receiver can use the reviewed WAV without scanning a plug-in when the user explicitly selects the retained source for that track. Supply a retain-channel argument for every track whose renderer has no scan, or the command refuses with the affected channel and renderer. The plan records not-scanned separately from not-listed. The optional include-original-ostfp flag puts an exact source.ostfp in the handoff ZIP so the original state and references travel with the approved audio. Include the source only when its assets can be redistributed.

```sh
python examples/sdk/open-frozen-tracks.py SONG.ostfp REVIEW.json --review-sha256 REVIEW_SHA256 --retain-channel lead-channel --retain-channel peer-channel --include-original-ostfp --output HANDOFF.zip
```

The development Python and TypeScript freeze APIs accept authorized external asset bytes by Manifest ID for inspection, freeze, rerender and unfreeze. These bytes are checked against the declared digest and kept outside the staged package. The saved external declaration is preserved. The frozen-track receiver accepts external-asset options for local snapshots and lists the verified asset IDs. Missing required bytes or a SHA-256 mismatch blocks the handoff before output is written.

After opening an OSTFP with caller-authorized external bytes, use the inspection’s resolveExternalAsset (TypeScript) or resolve_external_asset (Python) method to read the verified snapshot by Manifest ID. The snapshot stays separate from ZIP members and resource bindings. Required missing bytes or bytes with a different SHA-256 are rejected before staging. The receiving example prints each verified snapshot’s SHA-256 and byte length so a host can compare it with the reviewed preset before loading it.

The SDK edition reader always exposes the external snapshot method. In TypeScript, the existing inspection interface also accepts caller-provided implementations that do not offer external snapshot access.

For a native restore, pass the local preset with `--external-asset ID=FILE` and require it on a reviewed channel with `--external-preset CHANNEL=ID`. The receiver checks the declared preset purpose and exact equality with the reviewed instrument state. The result records the confirmed Manifest ID as `verifiedExternalPresetId`. A digest-valid preset for a different state, a different renderer or a retained-audio channel is refused before the output is written.

In the Windows x64 handoff example, a DAW loads the verified preset into the reviewed CLAP instrument and saves its native project. After reopening in a fresh process, it reads the same state bytes from the instrument. The other track uses the retained WAV, and both renders match the reviewed 48 kHz stereo PCM24 mix byte for byte.

```sh
python examples/sdk/open-frozen-tracks.py SONG.ostfp REVIEW.json --review-sha256 REVIEW_SHA256 --retain-channel lead-channel --retain-channel peer-channel --external-asset preset=PRESET.bin --output HANDOFF.zip
```

If a listed renderer refuses to restore the saved state, the receiver can submit the result as a pinned native restore receipt. The receipt binds the refusal to the reviewed archive, channel, renderer, completed inventory and exact state bytes. A valid refusal selects that channel's reviewed WAV while retaining the original instrument state and recording the reason. The adapter refuses evidence from a different project, scan or state.

```text
format = OSTF-FrozenTrackNativeRestore-1
status = state-refused
channelId, archiveSha256, reviewSha256, inventorySha256
renderer: kind, id
state: assetId, sha256, byteLength
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-receipt RESTORE.json --native-restore-receipt-sha256 RESTORE_SHA256 --output retained-routes.zip
```

When a host acknowledges the request but an independent state readback differs, it can report `state-readback-mismatch` with the observed `readbackState` digest and length. Use this pathway when exact native state restoration is required. The receiver preserves both state identities and selects the reviewed WAV. A same-state digest is refused for this outcome. A matching readback alone cannot prove the plug-in applied the state to its audio.

For a matching readback with different audio, record `audition-mismatch` and supply the isolated native WAV. Record its digest with a pre-fader tap and start frame zero. The receiver compares stereo PCM24 at the reviewed sample rate and duration. A difference greater than one PCM24 code qualifies for the reviewed WAV route. The plan identifies the first differing frame and channel as well as the largest sample difference.

```text
status = audition-mismatch
readbackState: sha256, byteLength
audition: waveSha256, tap = preFader, startFrame = 0
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-receipt RESTORE.json --native-restore-receipt-sha256 RESTORE_SHA256 --native-audition NATIVE.wav --output retained-routes.zip
```

Repeat the native restore attempt option when more than one channel fails. Each attempt takes an independently pinned receipt and, for an audition mismatch, its own WAV. The receiver checks the channel, reviewed archive, inventory and saved state for every attempt before writing a route ZIP. A refused channel receives its reviewed WAV. Channels without a refusal keep their own selection. A duplicate refusal or a receipt with another channel's state stops export and identifies the failing attempt.

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-attempt LEAD.json LEAD_SHA256 --native-restore-attempt PEER.json PEER_SHA256 PEER_AUDITION.wav --output retained-routes.zip
```

The two-DAW acceptance capture uses an audition mismatch for one track and a state refusal for the other. Moving the audition evidence to the two-track package requires identical saved preset, reviewed WAV, notes and clock for that track. The replay checks those inputs and the DAWs' saved media selections, then compares both offline bounces before and after reopen. REAPER and Transit matched the reviewed stereo sum for all 10,240 frames.

```sh
python examples/sdk/check-frozen-multi-preset-receive.py CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

The direct-route live capture starts with both approved WAVs from the mixed-reason plan. REAPER keeps the peer WAV active while its lead gate admits the exact restored state only at the armed boundary. The saved project, transport generation and observed readiness are checked against the reviewed archive. A late, withheld, stale or foreign preparation leaves the lead WAV selected. The verifier compares the master samples over all three playback cycles for each case, including the capture after reopening the saved project.

```sh
python examples/sdk/check-frozen-mixed-live.py OFFLINE_CAPTURE LIVE_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Transit 0.7.6 exercises the same reviewed two-track case on Windows x64 with its null audio backend at 48 kHz and 512-frame callbacks. A reference adapter verifies the saved instrument state and evaluates the shared readiness receipt before requesting a selector change in the silent gap. The checker verifies the saved route and compares the lead and master callback streams against the two approved WAVs. Late, withheld, stale and foreign readiness preserve both WAVs exactly. On fresh playback and after reopening the prepared session, the native lead starts one frame early. After accounting for that measured shift, the maximum difference is one PCM24 code and the peer remains aligned. This capture does not establish sample-aligned handoff or physical output timing.

```sh
python examples/sdk/check-frozen-transit-mixed-live.py OFFLINE_CAPTURE TRANSIT_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

The optional `--note-origin` replay uses an instrument trace taken before the selector. The score places Note On and Note Off at frames 25,576 and 28,651. The host delivers them at 25,575 and 28,650 in all three captures. This includes a late-readiness run in which the master still plays the WAVs. The instrument output itself is identical across the three runs. The observed difference is already present at MIDI input, so the audio-source selector cannot explain it.

Hosts that require sample-aligned playback can provide expected_frames to the reference gate. Native playback then requires a timing observation bound to the same route, state and generation before the boundary. A timing mismatch reports the first differing frame with the expected and observed values. --strict-timing replays the Transit control with a valid instrument state and no qualifying advance timing observation. Both retained WAVs match exactly and the gate reports source-timing-unavailable. The existing readiness-only behavior remains the default for this reference example.

A Windows WASAPI device run requested a 128-frame buffer and delivered 480-frame callbacks. It reproduced the one-frame early MIDI onset and release, plus exact playback of both retained WAVs over the checked 36,864 stereo frames. Timing was measured inside the host callback. The physical output was outside this capture.

A 44.1 kHz replay requires both the device configuration and the saved project to request that rate. The plug-in traces confirmed 441-frame callbacks. Using the saved clip frame as the origin, the score placed the MIDI gates at frames 25,495 and 28,320 after converting the note-relative durations to the active rate. The instrument received both events at those exact frames before and after reopen. The timing proof was still unavailable at the earlier switch boundary, so the adapter retained both WAVs. The selector and master callback PCM each reproduced bit for bit after reopen. In this mode the comparison measures repeatability of host resampling and event timing.

```sh
python examples/sdk/check-frozen-transit-mixed-live.py OFFLINE_CAPTURE TRANSIT_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --resampled-rate 44100 --device-label DEVICE_LABEL
```

The 44.1 kHz reference adapter can qualify a native source before the playback boundary using a measured rehearsal. It compares the saved rehearsal project with the current project, allowing only the file title to change, then binds the observed event frames to the current route. The Windows WASAPI captures use 441-frame callbacks. In the first run and after a fresh-process reopen, the selector matches the instrument callback after the boundary, the peer remains within one PCM24 code, and all three callback streams reproduce bit for bit across runs. The stored receipts are evidence from the reference adapter. The measurements end at the host callback.

```sh
python examples/sdk/check-frozen-transit-qualified-live.py OFFLINE_CAPTURE REHEARSAL_CAPTURE SWITCH_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --device-label DEVICE_LABEL
```

The Windows process-loopback replay checks the two audible windows on either side of the qualified switch. It compares the 44.1 kHz host callback with separate 44.1 and 48 kHz loopback recordings after a capture-ready notification. For 48 kHz it uses a linear rate-converted reference and reports waveform residuals. The two windows had the same measured frame offset within each accepted recording. The verifier also rejected a recording with a changed window spacing even though WASAPI reported no discontinuity. The comparison covers process loopback and uses relative frame positions.

```sh
python examples/sdk/check-frozen-transit-qualified-loopback.py OFFLINE_CAPTURE REHEARSAL_CAPTURE CAPTURE_44100 --separate-48000 CAPTURE_48000 --suite-sha256 REVIEWED_SUITE_SHA256 --device-label DEVICE_LABEL
```

A second reference adapter applies the same timing condition in REAPER at 48 kHz. The rehearsal and current session produce MIDI Note On at project frame 25,576 and Note Off at 28,651. Valid timing enables the native source at frame 24,576 on first playback and after reopening in a separate process. A rehearsal receipt with a one-frame difference and a missing receipt each preserve both WAVs. The capture covers the instrument and host callbacks.

```sh
python examples/sdk/check-frozen-reaper-qualified-live.py OFFLINE_CAPTURE REHEARSAL_CAPTURE SWITCH_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

The REAPER master tap mutes its output by default. The endpoint acceptance run explicitly enables pass-through and captures the isolated Windows render endpoint. At 48 kHz, the three playback windows and the silence between them share a continuous device clock. The guarded span covers 24,289 stereo frames. The separately recorded process loopback matches those host samples bit for bit. Applying the measured Windows playback level to the same host PCM explains the endpoint capture within 8.36e-10 peak absolute error. This tests digital endpoint output.

```sh
python examples/sdk/check-frozen-reaper-qualified-endpoint.py OFFLINE_CAPTURE REHEARSAL_CAPTURE ENDPOINT_CAPTURE --process-capture PROCESS_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

The combined source-switch replay takes four original ZIPs and recomputes the recorded reports using SDK 1.0.0. The acceptance profile identifies each archive by SHA-256, compressed length and member count, and names the captured host, adapter and output boundary. The runner checks scope-specific results separately and records the local replay environment. It expands one capture ZIP at a time in temporary storage and removes the extracted files when the replay ends. These inputs are local test captures and may contain paths from the recording machine.

```sh
python examples/sdk/replay-frozen-source-switch-acceptance.py REVIEW_ZIP REAPER_TIMING_ZIP REAPER_OUTPUT_ZIP TRANSIT_OUTPUT_ZIP
```

The relocated replay package includes the same validators and four capture archives with relative media references. It records the original and relocated project hashes, keeps the OSTFP and PCM bytes exact, and includes the WAVs at the paths referenced by the saved projects. Extract the outer ZIP and use its README with an installed Python SDK 1.0.0. The detached run verifies the historical Windows captures without a DAW or an original repository checkout.

Replay the four retained-audio cases together after moving the capture folder. The suite pins the source OSTFP and review, and each case records its inventory, selected plan, saved-project digests, imported media and WAV bounces. The verifier rebuilds each selection and compares every materialized PCM source and both bounces against the approved tracks. It checks the unity-mix fixture and treats the saved host projects as opaque evidence.

The suite can also retain a second host's capture for a particular case. Its own inventory, restore decision and projects are checked separately. When the peer includes a native restore probe, replay compares the rejected attempt and compatible control with the captured WAVs. The two hosts' retained mixes must agree within one PCM24 code.

Use `OSTF-FrozenRoutedRestoreCapture-1` for the RPP example that saves a static bus mix after the native state is refused. Its two approved pre-fader WAVs feed the original channel routes. The example sends one track to the bus after its fader and the other before its fader. Replay checks the saved send taps and gains, recalculates the PCM24 mix from the approved WAVs and compares both bounces within one PCM24 code. The initial and reopened bounces must have identical samples. This acceptance example covers offline rendering of the saved stereo routes.

The same routed capture can include a Transit peer. In this case the host acknowledged the preset request and echoed its bytes, but its saved instrument state and isolated audition stayed at their initial values. The readback receipt binds the requested and observed state to the original OSTFP. Replay checks the saved state and the audition in the unchanged test context, then inspects both hosts' own media references, bus and send settings. The rendered mixes must agree within one PCM24 code across the two hosts.

The optional live CLAP fixture uses both reviewed pre-fader WAVs and the static gains derived from the same bus and sends. It plays the retained lead on the first pass. On the next pass it rejects a stale prepared lead and continues the other track. On the final pass it plays the fresh instrument when ready, or keeps playing just the other track in the withheld control. The test compares every sample at the fixture output. Each host must reproduce that output after reopening its own saved session.

Follow the live capture instructions below to build and run the opt-in fixture. Set `OSTF_PRESET_AUDITION_INPUT` to `approved.bin` and `OSTF_PRESET_AUDITION_ROUTED_PEER` to `peer.bin`. Add the SHA-256 of the prepared peer file to each host's capture metadata as `peerSha256`. Verify both hosts' captures with the same reviewed suite digest. The live example measures the CLAP fixture output. The offline test separately inspects each DAW's saved mixer.

```sh
python examples/sdk/check-frozen-routed-live.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256 --prepare INPUT_DIRECTORY
python examples/sdk/check-frozen-routed-live.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256 --verify PRIMARY PEER
```

Package a reviewed capture for offline replay by another developer. The capture folder has `evidence`, `reaper` and `transit` subdirectories. The ZIP contains the tested files, expected results and the published Python wheel checked against its release receipt. Follow the README inside the ZIP to replay the saved observations in an empty Python environment and confirm that muting the second track is rejected.

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256
```

The REAPER example uses separate retained-audio and restored-instrument tracks that feed the same lead channel. The saved items schedule the retained lead, a lead gap, and the restored instrument in that order. The peer track plays through all three windows. REAPER applies the original channel gains and pre-fader and post-fader sends. The JSFX tap records the stereo master and silences the signal after capture. This measures a saved source schedule during playback. A host reacting to restoration readiness during playback needs a separate test.

Use an isolated REAPER profile at 48 kHz with the compatible polyphonic sine CLAP and the supplied JSFX in its Effects folder. Prepare the capture directory, set `OSTF_FROZEN_RUN` to its absolute path, and run the Lua example in three fresh processes with `OSTF_FROZEN_PHASE` set to `first`, `reopen` and `withheld`. The last run leaves the instrument window empty. Replay checks the saved routes and all master samples against the reviewed OSTFP.

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --prepare
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

[REAPER capture script](../../../../examples/sdk/frozen-track-live/reaper-capture.lua) · [Master tap](../../../../examples/sdk/frozen-track-live/reaper-master-tap.jsfx)

The optional restore gate makes the decision while playback is running. The host starts with the retained WAV selected and publishes readiness only after reading back the approved native state. At the next scheduled boundary the four-input lead channel chooses the restored instrument if readiness arrived in time. The late control loads the same state after that boundary and retains the WAV for the rest of the measured window. The peer track and saved mixer routes continue throughout.

Install the restore gate alongside the master tap. Run the same capture script with `OSTF_FROZEN_DYNAMIC=1` and add the `late` phase. The verifier compares the initial and completed project states, the gate's observed selection and the master audio. It requires identical audio for the late and withheld controls.

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --dynamic
```

[Four-input restore gate](../../../../examples/sdk/frozen-track-live/reaper-restore-gate.jsfx)

In the reference boundary contract, the host assigns a fresh `routeId` on activation and advances `generation` when prior work becomes invalid. A readiness receipt binds the archive and review, channel, renderer, approved state and WAV, and the target frame and sample rate. It carries the observed state hash and `readyFrame` in the same project-frame clock as `boundaryFrame`. Readiness at the boundary is late. A retained receipt independently binds verified WAV bytes to the same context.

The reference selector returns a source plus machine-readable diagnostics with the channel ID, JSON Pointer and cause. It selects validated native state before the boundary, otherwise the validated retained WAV, otherwise silence for that channel. The audio callback may use an opaque ticket allocated by the control side after validating the binding. It latches the choice at the boundary for the measured window.

```text
OSTF-FrozenRestoreBoundary-1
  archiveSha256, reviewSha256, channelId, rendererKind, rendererId
  stateSha256, waveSha256, routeId, generation, sampleRateHz, boundaryFrame
OSTF-FrozenNativeReady-1
  binding, readyFrame, readbackSha256
OSTF-FrozenRetainedSource-1
  binding, verifiedWaveSha256
```

Set `OSTF_FROZEN_TICKETS=1` together with the dynamic capture option and add the `stale` and `foreign` phases. The test injects a previous generation's ticket and another activation's ticket after reading back the same approved state. Replay checks both decisions against the reference selector and requires their master audio to match the withheld control.

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --tickets
```

The forward-seek example advances the ticket in the lead gate when the next audio block starts at a different project frame. REAPER makes an actual seek while transport is playing. A previously published ticket cannot select the native instrument after the jump. In the second capture the host reads back the same approved state again and publishes readiness for the new generation before the next boundary.

Set `OSTF_FROZEN_SEEK=1` in addition to the dynamic and ticket capture options and capture `seek-stale` and `seek-current`. Replay requires the gate and the master tap to identify the same skipped range. The skipped positions in the capture file are zero-filled placeholders. The frame count and sample comparisons distinguish those positions from audio that was played.

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --seek
```

Include the verified seek captures in the detachable acceptance ZIP by passing their folder and the reviewed digest of the seek report. Packaging checks the original reports before rewriting local REAPER media references. The ZIP records the original and portable project hashes, clears local render destinations and verifies the same master audio and decisions from the portable copies.

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --daw-seek SEEK_CAPTURE REVIEWED_SEEK_REPORT_SHA256
```

JavaScript hosts can evaluate the same readiness receipts on their control side. The independent selector checks the source choice and the complete diagnostics against the saved REAPER observations. Parse incoming receipts with `parseFrozenBoundaryJson` so counters written with a fractional part or an exponent are rejected before rounding. Node.js 24 was used to replay the measured seek and ticket observations.

```sh
node examples/sdk/replay-frozen-boundary.mjs VERIFIED_RESULT.json
```

#### Replay a retained mix across a seek in Transit

The Transit example starts from the reviewed state-readback mismatch case and keeps both retained WAVs, their different track gains, the pre- and post-fader sends, and the bus. Prepare a native session from the reviewed suite with the first command below. It places copies of the same two WAVs before, within and after the range to be skipped.

```sh
python examples/sdk/check-frozen-transit-seek.py EVIDENCE SETUP_DIR --suite-sha256 REVIEWED_SUITE_SHA256 --prepare
python examples/sdk/check-frozen-transit-seek.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

In Transit, open `setup.transit` with null audio at 48 kHz and add the repository's CLAP gain example at unity to the master. Enable `OSTF_CLAP_NOTE_TRACE_DIR`, `OSTF_CLAP_CALLBACK_TIMING=1` and `OSTF_CLAP_CALLBACK_PCM=1` before launching the host. Play from frame 0, wait until transport reports active playback at or beyond 18432, then locate to 61440 before reaching 32768. Continue through frame 100800. Save as `first.transit`, then reopen in a fresh host instance and repeat, saving as `reopen.transit`. Keep both saves beside the unchanged `Audio Files` directory. For each run, store the tap's `mix-*.json` and `mix-*.f32` in `first/` or `reopen/` with `before-locate.json`, `after-locate.json` and `before-stop.json` from `transport.status`, `locate.json` from `transport.locate`, and `device.json` containing the reported audio device string.

On Windows x64, Transit 0.7.6 jumped from frame 20480 to 61440 in both runs. All playing stereo callbacks matched the expected retained mix within one PCM24 code, including the cues after the jump. The checker also refused a saved session with a changed send tap. This is evidence for retained playback with host-owned routing across a forward seek in the null audio engine. Live native instrument restoration after the seek and physical audio output remain separate acceptance cases.

#### Select a preloaded instrument after a seek

In the second Transit test, the adapter prepared two separate sessions. Each held the same two retained WAVs and a muted instrument routed like the first WAV. One instrument instance started with the reviewed state. The other started with its default state. After the seek, the adapter saved and read back the instrument state while playback continued. It switched the first channel to the instrument only on an exact byte match, before the next cue. The second channel kept its WAV and mixer route in both cases.

The verifier checks the reviewed state, the saved source routing, the readback and the captured master callbacks against the two WAVs and a synthesized oscillator reference. The instrument note starts eight frames after the same-position WAV reference in this example, consistent with rounding the clip start to the nearest tick at 120 BPM and 48 kHz. Both runs matched their expected mixes within one PCM24 code. A separate probe found that the preset-load command returned the requested state while readback still showed the previous state. This test covers selection of a preloaded source before a later cue. Live preset application, atomic switching within a playing cue, and physical output require separate evidence.

```sh
python examples/sdk/check-frozen-transit-native-selection.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Keep the fresh and stale readback and final session saves beside Audio Files. Each phase directory holds its full master tap trace and PCM plus a selection report with transport positions, approved and read-back state bytes, and the selected source.

#### Switch audible sources at a callback boundary

The optional CLAP source-selector fixture takes two stereo inputs. The main input repeats a slice of the reviewed retained WAV. The alternate input carries a sustained note from the preloaded instrument. The adapter asks for the alternate input after the instrument state matches the review. The fixture applies a frame-zero parameter event to the whole callback and defers later events to the next callback. The verifier checks both the selector output and the master against independent WAV and oscillator references. Each callback in the active comparison window contains exactly one source.

```sh
cmake -S sdk/portable-dsp/examples/clap -B BUILD -DPortableDSP_DIR=PORTABLE_DSP_CONFIG -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DPORTABLE_DSP_CLAP_NOTE_TRACE=ON
cmake --build BUILD --target portable_dsp_source_selector_clap
python examples/sdk/check-frozen-transit-active-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

On Windows x64, Transit 0.7.6 switched at frames 52224 and 77824 on first playback and after reopening. Both source inputs were active in each switching callback. A mismatched instrument readback kept the WAV for the whole run. All three master captures matched their references within one PCM24 code. These are null-device observations of hard source selection. A click-free transition, live preset replacement and real-time behavior under device load require separate verification.

Add the three measured Transit cases to the acceptance ZIP with the reviewed switch report digest. The archive keeps the native project saves with relative media paths and the traces from the actual playback runs. An offline replay with the bundled SDK wheel verifies the source decisions and rejects a sample that matches neither complete source, even when the same modification appears at both taps.

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --transit-switch SWITCH_CAPTURE REVIEWED_SWITCH_REPORT_SHA256
python -B examples/sdk/replay-frozen-acceptance.py EXTRACTED_BUNDLE
```

#### Check the switch on a Windows audio device

Capture the master and selector traces alongside event-driven WASAPI process loopback. Use a fixed observation window so that saving or closing the DAW cannot truncate the capture. To observe the default endpoint in the same run, add the isolated endpoint output option. The verifier locates a unique stereo signature across the switch, then maps every packet across the entire active window. For the shared endpoint, it compares the PCM at the recorded playback level and checks the device frame positions, independently of the process loopback clock.

```sh
portable_dsp_c_wasapi --capture-process PID CAPTURE/switch/process.f32le 48000 --packet-clock --event-wait --announce-ready --duration-ms 5500 --isolated-endpoint-output CAPTURE/switch/endpoint.f32le
python examples/sdk/check-frozen-transit-wasapi.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Keep the observer's readiness record and final receipt in the switch directory as ready.json and process.json. At 48 kHz with a MiniFuse 4, two event-driven captures matched all 55,232 process-loopback frames in the active window. The shared endpoint followed its measured output level, with an absolute Float32 error of at most 2.4 × 10⁻¹⁰. Its device clock had a 384-frame step before the active window. The hardware-backed run used 480-frame callbacks. These observations cover one device and one hardware partition.

#### Audit source selection inside the reference callback

Build the WASAPI probe with CLAP support and build the source selector with the same MSVC Debug CRT. The probe exercises both stereo inputs, a frame-zero switch and a mid-block event that takes effect on the next callback. It checks every prepared sample against a reference before using silent render submission to drive the hardware schedule. The heap hook observes the shared Debug CRT on the callback thread. Windows process I/O counters cover the interval around the callback. Module activation and a synchronous file read provide positive controls outside the measured intervals.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_SELECTOR REPORT.json --fixture clap-stereo-source-selector --sample-rate 48000 --blocks 384 --observe-heap --observe-io --trace-windows --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_SELECTOR REPORT.json --verify
```

At client rates of 44.1, 48 and 96 kHz, the 48 kHz hardware endpoint drove 384 callbacks per rate. The measured callback sizes ranged from 216 to 1,920 frames across the runs. The calibrated counters recorded no allocations, frees or process I/O increments in the 1,152 measured windows. All callbacks finished within their block durations. Six render wakes saw zero padding, which is a separate scheduling observation. The Debug reference probe leaves kernel waits, other allocators and commercial-host behavior outside its measured scope.

#### Replay a second DAW at two callback sizes

REAPER 7.86 on Windows x64 used the same CLAP selector and received two independent stereo inputs. After a forward seek, the controller read back the approved instrument state and requested a switch while both sources were active. At the 128-frame device setting, the observed processing blocks were 144 frames. At the 1,024-frame setting, the blocks were 1,024 frames. The two master captures agreed with their source references within one PCM24 code, and each switch appeared on a callback boundary.

Run the REAPER selector capture from an empty project on a 48 kHz WASAPI endpoint. Install the gain, source selector and polyphonic sine CLAP fixtures. Set the trace directory and the selector directory to the capture folder, enable callback timing and PCM, and place the reviewed lead WAV and base64 instrument state there before running the script. Use separate folders named 128 and 1024 under one capture directory.

```text
OSTF_SELECTOR_DIR=CAPTURE/128
OSTF_CLAP_NOTE_TRACE_DIR=CAPTURE/128
OSTF_CLAP_CALLBACK_TIMING=1
OSTF_CLAP_CALLBACK_PCM=1
CAPTURE/128/lead.wav
CAPTURE/128/native-state.b64
examples/sdk/frozen-track-live/reaper-source-selector.lua
```

```sh
python examples/sdk/check-frozen-reaper-clap-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

The checker verifies the saved routing and instrument state, distinguishes the requested device setting from the observed partition, and compares the master with the measured selector output. This host capture establishes signal and callback timing for the two partitions. An independent kernel wait and file I/O trace was unavailable under the current Windows profiling policy.

Bundle the two REAPER runs using the reviewed report digest. The packager checks the original captures, rewrites the WAV references to relative paths and records the hashes before and after relocation. Replay from the extracted directory verifies the same source transitions and rejects a project that merges the two inputs onto one channel pair. The REAPER and Transit switch options can be included together.

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --reaper-switch REAPER_CAPTURE REVIEWED_REAPER_REPORT_SHA256
```

#### Check the same source selection through VST3

Build the optional VST3 selector with the same whole-block rule as the CLAP fixture. An independent host supplies a stereo main input and a stereo auxiliary input, with 13- and 257-frame device-free callbacks at 44.1 and 48 kHz. It compares the entire stereo output in offline and real-time process modes, checks that a frame-zero command applies immediately and a mid-block command applies on the next block, and checks the saved selector value on restore. An invalid offset, an unavailable selected bus or an unsupported selector state leaves the previously selected source intact.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B BUILD -DVST3_SDK_ROOT=VST3_SDK -DPortableDSP_DIR=PORTABLE_DSP_CONFIG -DPORTABLE_DSP_VST3_SOURCE_SELECTOR=ON
cmake --build BUILD
ctest --test-dir BUILD -R portable_dsp_vst3_source_selector_host --output-on-failure
portable_dsp_vst3_note_example portable_dsp_vst3_source_selector.vst3 --observe-source-selector
```

Build the module and reference host with the shared MSVC Debug CRT for the optional observation command. The independent host checks allocations and releases on its callback thread and Windows process I/O around the callback, with positive controls outside those windows.

In the Windows x64 Transit 0.7.6 run, the host scanner found the VST3 fixture. An isolated profile loaded the scanned plug-in by its class ID. The retained WAV fed its main stereo input, and the instrument fed the stereo auxiliary input with its direct mixer output disabled. With the silent device at 48 kHz, the same procedure as the CLAP run sought to frame 24,576 and checked the instrument state before requesting a switch. The master matched one complete source per callback within one PCM24 code. The changed instrument state kept the WAV active. A fresh host process opened the project saved after switching and used the saved instrument selection from the first audible block without a switch command.

Replay the four captures with the same pinned source suite. Store the master callback trace and command observations under `switch/`, `retained/`, `reopened/` and `restored/`, with the corresponding `PHASE-readback.transit` and `PHASE-saved.transit` project files at the capture root. The VST3 replay checks the host's saved component and controller state and compares the master with both independent source references.

```sh
python examples/sdk/check-frozen-transit-active-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
```

The WASAPI run on a MiniFuse 4 at 48 kHz used observed 480-frame callbacks. The process loopback matched the master exactly across 55,232 frames that included the switch. After applying the measured output level, the endpoint loopback matched within 2.4 × 10⁻¹⁰ absolute sample error. The observed device position step occurred before the comparison window. To replay the hardware run, use the same source suite and the hardware capture with its process and endpoint packet receipts.

```sh
python examples/sdk/check-frozen-transit-wasapi.py EVIDENCE HARDWARE_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
```

REAPER 7.86 scanned the same VST3 module in an isolated Windows x64 profile. At 48 kHz, its measured callback sizes were 144 and 1,024 frames. At each size, the master output matched the reference sources within one PCM24 code during switching and after reopening the saved project in a new REAPER process. Each reopened capture used the saved instrument source from its first audible block. The replay checks the saved VST3 class and both state records. Timing measurements inside the plug-in remain covered by the separate reference host.

```sh
python examples/sdk/check-frozen-reaper-clap-switch.py EVIDENCE REAPER_VST3_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --reaper-vst3-switch REAPER_VST3_CAPTURE REVIEWED_REAPER_VST3_REPORT_SHA256
```

The ZIP option copies the master traces and project saves, relocates media references and replays the two block sizes using the bundled SDK wheel. The replay rejects both merged stereo inputs and a corrupted VST3 controller state. The default REAPER capture and replay still use CLAP.

```sh
python examples/sdk/check-frozen-restore-routes.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --frozen-restore-routes-evidence EVIDENCE REVIEWED_SUITE_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

This reference plans one bound instrument per frozen Score track. The host uses the Score and the reported Tick ranges when assembling playback. It retains the original project for settings, routing and untouched resources. An absent optional external preset is reported with its manifest location. A missing required external asset refuses the operation without replacing an existing output.

The two-track test selected a native instrument for the first track and retained PCM for the second. The receiving DAW rebuilt the arrangement from the selected payloads and the Score. Its initial and reopened stereo PCM24 mixes both matched the sum of the two checked stems for all 10,240 frames.

Replay the saved test without launching the DAW. The evidence folder holds the original OSTFP, review, inventory, selected ZIP, two native project saves, the two rendered mixes, the separate native stem, the retained WAV and the host observation report. The checker rebuilds the selection, checks the saved CLAP state and the two unity routes, and compares each REAPER mix with the exact PCM sum.

The optional Transit captures add a second DAW for the same reviewed OSTFP. Each adapter uses its own DAW's plug-in inventory and saves a native project. The checker compares the selected assets, note timing, saved CLAP state, output routing and the DAW's imported Float32 media. Within each host, the initial and reopened renders have identical PCM. Across REAPER and Transit on Windows x64, all 10,240 frames at 48 kHz are within one PCM24 code. This covers the two-track unity mix and offline rendering.

To include the second DAW in the same report, supply the following extra files in the evidence folder.

| File | Contents |
| --- | --- |
| `transit-inventory.json`, `transit-plan.json`, `transit-report.json` | Receiving scan, selection and save/render observations |
| `transit-mixed.transit`, `transit-reopen.transit` | Initial and reopened native saves |
| `transit-mixed.wav`, `transit-reopen.wav` | Stereo PCM24 mix renders |
| `transit-native-stem.wav`, `transit-media.wav` | Native instrument stem and the Float32 copy of the retained WAV imported by the DAW |

For a mixer with a bus or non-unity gain, the receiver emits `OSTF-FrozenTrackReceivePlan-2`. Its `mixer.channels` records the Production Session channel IDs, `gainDb` and `outputChannelId`. The native instrument and the retained WAV both feed the channel before its fader. A receiving adapter must apply the channel and bus gains to that source. The reference projects stereo static gain for frozen Score tracks and at most one bus before the master. Unsupported routing produces a diagnostic before any output ZIP is written. A unity mix with direct routes keeps the original plan shape.

```mermaid
flowchart LR
  lead["lead-channel · CLAP"] --> bus["submix · ×0.5"]
  bus --> master["master · ×1"]
  peer["peer-channel · WAV · ×0.25"] --> master
```

The saved-gain fixture uses the same pre-fader audio as the unity fixture. REAPER and Transit preserved the bus route and gains on save and reopen. Each host reproduced its own PCM exactly, and the renderers remained within one PCM24 code of each other over 10,240 frames. The replay reads the same evidence filenames and checks the routing and gain against the plan.

The receiver emits `OSTF-FrozenTrackReceivePlan-3` when a track has a static send. A frozen track can send to the same saved bus whilst keeping its main output. Each send records its ID, bus ID, gain, tap and enabled state. A pre-fader send receives the channel input at its own send gain. A post-fader send also follows the channel fader. The bus applies its gain after summing its inputs. A disabled send preserves its settings and contributes no signal.

```mermaid
flowchart LR
  peer["peer-channel · WAV"] --> pf["pre-fader send · ×0.5"] --> bus["submix · ×0.5"]
  peer --> pvol["peer fader · ×0.25"] --> master["master · ×1"]
  lead["lead-channel · CLAP"] --> lvol["lead fader · ×0.5"] --> master
  lvol --> post["post-fader send · ×0.25"] --> bus
  bus --> master
```

The send fixture and its quieter fader control use identical source audio and send gains. Moving both channel faders changes the two direct signals and the post-fader contribution. The pre-fader contribution stays at the same level. The replay checks the saved tap, target and gain in both hosts, as well as the resulting mixes. This sample projects one send per track to its single stereo bus.

```sh
python examples/sdk/check-frozen-track-replay.py EVIDENCE --review-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --frozen-track-receive-evidence EVIDENCE REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

##### Check the same fallback in the reference audio callback

Build the CLAP reference host and polyphonic sine module. The Python driver checks the handoff and supplies the authorized state and PCM to the host before processing starts. At each boundary the host selects one source for the cycle. A delayed native publication leaves the checked PCM selected until the next boundary. When both candidates are stale the host emits silence. A matching publication at the following boundary selects the native instrument.

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF CLAP_HOST SINE_POLY_CLAP --receipt-sha256 REVIEWED_SHA256
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF CLAP_HOST SINE_POLY_CLAP --receipt-sha256 REVIEWED_SHA256 --observe
```

On Windows x64, the reference host split four cycle boundaries across block sizes of 257 and 509 at 48 kHz. Retained PCM matched exactly, the stale cycle was silent, and the restored native waveform was within one PCM24 code. In the shared Debug CRT build the calibrated observation detected no heap allocations, frees or process I/O during 185 callback invocations. This exercises the reference host callbacks in a simulated schedule. Hardware deadlines and an independent DAW's live switching require separate measurements.

##### Capture the same transition in a DAW

Build the optional portable_dsp_preset_handoff_clap target with PORTABLE_DSP_CLAP_WORKER_HANDOFF_TEST enabled. Create the verified input outside the DAW, then set OSTF_PRESET_AUDITION_INPUT to its path. Set OSTF_PRESET_AUDITION_REPORT and OSTF_PRESET_AUDITION_PCM to new output paths. The fixture reads the input at activation and writes the captured stereo Float32 PCM and route report after deactivation. Insert OSTF Test Preset Handoff on a stereo track, use 48 kHz, disable anticipative processing for that track, and play continuously from frame zero through frame 30719. Mute the audio downstream of the fixture to keep playback silent during capture.

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --prepare INPUT.bin
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --capture CALLBACK.json CALLBACK.f32le
```

The verifier checks the retained cycle exactly, the silent stale cycle and the restored native cycle. For a withheld-restoration control, set OSTF_PRESET_AUDITION_WITHHOLD_NATIVE in the host environment and pass --withhold-native to the verifier. The final cycle must then be silent.

REAPER 7.86 on Windows x64 delivered 214 WASAPI callbacks at 48 kHz with a reported block size of 144 frames. Two cycle boundaries fell inside callbacks. The capture matched exactly after reopening the saved project in a fresh process. Restoration was within one PCM24 code of the authorized audio, and the withheld control ended in silence. The measurement covers the opt-in fixture's output and callback duration. General DAW routing, physical output and native OSTFP fallback support need separate evidence.

Repeat the live capture in another DAW with the same fixture binary and reviewed input. For each host, save callback.json and callback.f32le in the restore, fresh and withheld directories. In each host directory include host.json with the host name and version, OS, architecture, audio driver, host binary SHA-256, module SHA-256 and prepared input SHA-256. Transit 0.7.6's null audio live engine delivered 60 callbacks at 48 kHz. All three captures matched the corresponding REAPER captures byte for byte.

```json
{
  "host": "Host name",
  "version": "Host version",
  "os": "Host operating system",
  "architecture": "x64",
  "audioDriver": "Observed audio driver and sample rate",
  "hostSha256": "64 lowercase hexadecimal characters",
  "moduleSha256": "64 lowercase hexadecimal characters",
  "inputSha256": "64 lowercase hexadecimal characters"
}
```

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --suite PRIMARY PEER
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256 --instrument-preset-map-live PRIMARY PEER
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The matrix rechecks the saved receipt and all six captures. It requires exact Float32 identity after reopening within each DAW and allows at most one PCM24 code of difference across the two hosts. The host identities are supplied with the observations. Replay verifies the stored evidence without starting either DAW.

##### Query instrument evidence by operation

Use the instrument evidence query to replay a saved adoption matrix and receive JSON for each measured operation. The result includes the SDK version, environment, scope and identity of the evidence file. Use the reported scope when deciding which operations your application can offer. For example, message preparation, native file export and live delivery are separate operations.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation midi2-independent-ump-delivery
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-saved-readback
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-addressed-playback
```

In the combined Windows x64 matrix, MIDI 1.0 entry preparation, addressed MPE delivery and fixture-based live fallback each have verified observations. The MIDI 2.0 file was stable on reopen with reported data loss relative to the source. The reference CLAP harness delivered UMP, while the independent host under the tested route delivered no UMP. The query reports the latter as observed-unavailable and includes the port and event diagnostics. DAW-native OSTFP fallback selection and physical output remain unverified.

The bend operations report three separate observations. The host-authored MIDI 1.0 channel bend survived reopening in its tested CLAP route. The second host preserved the imported note and bend data in its file, and its native note route changed note lifetimes and omitted Tuning. The playback query supplies the expected and delivered Note Off frames and the recorded route diagnostics. Matrices that lack these captures report the operations as unverified.

##### Compare a profile offer with its observed operation

Pass an Implementation Profile 1.0 document, the offer ID and the exact operation to compare. The query uses the SDK offer preflight for the declaration and the matrix replay for the observation. The example profile declares bounded local features. The SDK reports unknown semantics for these feature IDs, while the query can still identify the exact claim text and its cited report. [Example profile](../../../../examples/sdk/instrument-adoption-profile.example.json)

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation midi2-independent-ump-delivery --profile examples/sdk/instrument-adoption-profile.example.json --offer ump-offer
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-addressed-playback --profile examples/sdk/instrument-adoption-profile.example.json --offer addressed-bend-offer
```

To link the declaration to the measured operation, add an external-report evidence entry to the matching claim. Set recordId to the exact operation ID and copy sha256 and byteLength from its replayed evidence, with mediaType application/json. The query checks both the operation ID and the artifact bytes. A different operation in the same report remains unlinked, and a stale digest produces SDK.STALE_ARTIFACT. A linked report can show unavailable delivery, as in the independent UMP test, or verified fallback, as in the two-host CLAP fixture test.

Use the same instrument evidence query with an extracted DAWproject acceptance bundle. The query checks the inventory and replays the retained captures before returning five scoped operations. It reports verified CLAP gates and PCM separately from omitted native note IDs, inexact VST3 onsets, and the missing VST3 offline mode. The cited report can substantiate the recorded refusal. A profile citation only links evidence for its exact operation and digest.

```sh
python examples/sdk/check-instrument-adoption.py EXTRACTED_BUNDLE --dawproject-acceptance-bundle --operation dawproject-vst3-offline-mode
```

#### Map the same program to an external instrument preset

The receiving host can map a Source Bank and Program to different numbers in its own instrument. The reference JSON records the Visit, source bus and channel, both Bank Select values and Program Change. The destination records the host's renderer ID, the Manifest asset ID and digest, and the bank and preset numbers the renderer will open. The host supplies authorized bytes and checks the destination before playing. The map is a reference example for a single Visit. It is outside the published OSTF and OSTFP schemas.

| Recorded selection | Receiving instrument | Bound state or asset |
| --- | --- | --- |
| Voice bus, channel 3, Bank 0:5, Program 17 | CLAP reference instrument | Package-bound state bytes |
| Voice bus, channel 3, Bank 0:5, Program 17 | SoundFont bank 3, preset 42 | Required external asset with a pinned SHA-256 |

The SoundFont receiver demonstrates both the mapped playback and the refusal when given the source bank and program directly. A missing map produces a score-event diagnostic. Missing or mismatched bytes produce Manifest diagnostics. The TypeScript check independently reopens the same project, reads the Visit and verifies the map and captured PCM identities. The example records each receiver's behavior separately. It offers no acoustic equivalence guarantee.

```sh
python examples/sdk/check-soundfont-patch-handoff.py MIDI_ENTRY/explicit.ostfp FLUIDSYNTH_LIBRARY OUTPUT
node examples/sdk/check-soundfont-patch-handoff.mjs OUTPUT
```

Reopen the saved reference receiver in a separate process to check its selection and playback. The replay compares the saved archive, map, sound bank and receiver library to the first run's recorded hashes. It resolves the Visit again and compares the rendered Float32 PCM. Changed or missing input is refused before audition and leaves the requested output directory untouched. Keep the original report with the saved inputs for the comparison.

To check native project persistence in an independent DAW, map the saved Bank and Program using the report, load the hash-verified sound bank, and add a separate A4 test note. Save the host project and reopen it in a new process. Record the native project and asset hashes, then compare decoded PCM from before and after reopening. Also render a control using the unmapped source numbers, and test asset relocation separately. Record whether the host copied the asset, used a relative reference, or required an explicit relink. This acceptance case checks preset recall through the host's own project file. Direct OSTFP import, Undo and real-time behavior require their own evidence.

```sh
python examples/sdk/check-soundfont-patch-handoff.py SAVED FLUIDSYNTH_LIBRARY REOPENED --replay-saved
node examples/sdk/check-soundfont-patch-handoff.mjs SAVED REOPENED
python examples/sdk/check-sdk-adoption.py MATRIX --soundfont-library FLUIDSYNTH_LIBRARY
```

### Export the checked retained WAV

Pass the trusted handoff report and an explicit source channel and Tick range to the preview command. It starts with the opening preflight, then checks the saved route, the complete set of expected subjects and the PCM. On success it exports the original retained WAV bytes and reports both the WAV and PCM digests.

A changed input, graph, settings or requested range prevents export. An unreadable archive keeps its structured diagnostics. A destination that already exists is left intact. Concurrent attempts can publish one complete output.

Run the export and its acceptance tests with the development SDK that includes the opening preflight API.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained.wav --channel source --start-tick 0 --duration-ticks 960
python examples/sdk/test_ostfp_handoff_preview.py
```

Use the optional receipt SHA-256 argument when the exact handoff report digest has been supplied through a trusted channel. A mismatch refuses the export before reading the project or creating a WAV. Even a whitespace-only change produces a different digest.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained.wav --channel source --start-tick 0 --duration-ticks 960 --receipt-sha256 EXPECTED_RECEIPT_SHA256
```

Both retained WAV commands accept repeated external-asset options for caller-selected files. They check each supplied Manifest ID, the combined byte budget and the asset identities before creating output. A confirmed external asset and an unresolved document binding are reported separately. For the optional-audio example, supplying both files leaves the reviewed WAV interval byte-identical.

```sh
python examples/sdk/ostfp_handoff_preview.py PROJECT RECEIPT OUTPUT --channel source --start-tick START --duration-ticks DURATION --external-asset optional-audio AUDIO_FILE --external-asset optional-preset PRESET_FILE --check-portable-render
```

The adoption replay compares the standalone export and the wrong-file refusal with the TypeScript SDK. The wrong-file request uses the same destination as the successful export. Replay checks that the retained WAV still matches, and verifies the refusal code, asset ID, Manifest pointer, receipt and project identities.

[Retained WAV export example](../../../../examples/sdk/ostfp_handoff_preview.py) · [Export acceptance tests](../../../../examples/sdk/test_ostfp_handoff_preview.py)

#### Verify a locally supplied preset during handoff

For the optional external preset, pass the local file after the host has authorized access. The receiver checks the bytes against the declared digest and records the verified identity while leaving the package and the retained WAV unchanged. The original inventory still records the preset as external. A missing digest, wrong bytes or oversized file stops the export. Native device restoration remains a separate operation.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained-local.wav --channel source --start-tick 0 --duration-ticks 960 --external-preset artifacts/handoff/external-preset.bin > artifacts/handoff/preview-report.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff artifacts/retained-local.wav --preview-report artifacts/handoff/preview-report.json --supplied-preset artifacts/handoff/external-preset.bin
```

The JavaScript receiver can check the preview report against the original handoff report bytes, the opened OSTFP, the copied WAV, and the independently decoded PCM. When the preview report claims preset verification, pass the same locally authorized preset bytes to the receiver. These checks bind the artifacts to one transfer and leave native device execution unverified.

For a required preset, supply its authorized bytes when opening the OSTFP. A missing file or a digest mismatch leaves the preview blocked and produces no WAV. The Python fixture exporter writes the required-preset handoff report and WAV, and the JavaScript receiver reopens the same required-preset package with the supplied bytes. It checks the original archive, the copied WAV and PCM, and the declared preset digest.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/required-preset.ostfp artifacts/handoff/required-preset-report.json artifacts/retained-required.wav --channel source --start-tick 0 --duration-ticks 960 --external-preset artifacts/handoff/external-preset.bin
```

The retained-audio check also calculates the written Source Tick boundaries from the reopened Score. This applies when the host copies the saved audio without running the graph. Both coverage endpoints must map to whole 48 kHz frames in this fixture, and the selected WAV crop must span that exact interval. The receipt records the Score clock boundaries and the asset's frame range. On a mismatch it identifies the alternative and coverage field before writing any WAV. The JavaScript verifier recomputes the clock, including for older receipts that omit the clock observations.

Add the retained-preview option to the adoption matrix to run the Python export and JavaScript verification together. Use a Python SDK that exposes the opening preflight API.

The matrix also reproduces the saved 960-tick audio using Portable DSP and checks the WAV and PCM identities across the two installed SDKs. It requires the 961-tick request to return a coverage diagnostic before writing a WAV. Distribution checks retain both reports and compare their observations across platforms.

The same matrix runs the fixed delay, tempo change and media offset fixtures. Each receipt records the source clock boundaries and the input, retained asset and compensated graph frame ranges. The distribution comparison requires all four cases.

```sh
python examples/sdk/check-sdk-adoption.py artifacts/adoption-preview --retained-preview
```

A supplied preset whose bytes differ from the declared SHA-256 reports the Manifest digest field's JSON Pointer. An undeclared asset ID points to the external asset list. The caller already knows the asset ID it submitted.

#### Compare a retained WAV with a Portable DSP render

The replay fixture uses one second of mono audio at 48 kHz and a gain of three quarters. The expected WAV is authored with integer arithmetic. The receiver checks the original subjects and requested Tick range, runs the bound Portable DSP graph and compares exact PCM16 after rounding to nearest with ties to even. A mismatch identifies the first differing frame and prevents export. The JavaScript receiver repeats the Float64 render and verifies the exported WAV against its package member. The native plug-in relationship remains unassessed.

The gain, filter and delay example generates a second retained WAV from the reviewed DSP graph using the development SDK. It verifies 30,000 frames of PCM16 across a tempo change, with an input crop, an output crop and a three-frame compensation offset. A completed receiving scan for the saved CLAP effect selects the retained route when that ID is absent. The report locates the missing effect in Production Session and identifies the original opaque state bytes. The original archive is retained for later restoration. The measured equivalence covers the Portable DSP graph and the retained WAV.

The receiver can also verify one normalized step or linear lane that targets the fallback graph's exported input gain. It applies that gain before the graph's filter and delay, starting with the saved value at the first Source Tick. Unsupported lanes report their ID and JSON Pointer before export. The source archive and any existing output remain intact when validation fails.

Generate the automation fixture with `check-ostfp-handoff.py --with-portable-replay`. Pass the resulting `portable-automated-replay.ostfp` and `portable-automated-replay-report.json` to the receiver with a fresh output path. The gain changes at Source Ticks 480 and 720 map to frames 12,000 and 18,000 relative to the crop. The point at the end of the half-open interval contributes no samples. Changing the second step to 0.5 while retaining the old WAV is refused at output frame 18,005 after delay and compensation. The source sample at the second step is zero.

The JavaScript verifier independently reads the saved lane, computes the gain steps, and matches the raw Float64 and aligned PCM16 outputs. Supply the automated capture pair to keep its native save and reopen results in the adoption matrix alongside that numerical check.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --automated-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The linear fixture uses Source Tick interpolation. At the tempo change, the gain stays continuous and its per-sample slope doubles. The endpoint's value determines the approach to the end of the crop. Editing that endpoint and retaining the old WAV produces the first difference at output frame 18,010. Generate the fixture with the same command and use the resulting `portable-linear-replay.ostfp` and `portable-linear-replay-report.json`.

The same fixture command generates `portable-linear-replay-96000.ostfp` and `portable-linear-refused-44100.ostfp` with their receipts. The receiver checks the bound media rate and uses that rate to derive the frame positions. The 96 kHz fixture maps the same coverage and gain boundaries to frames 24,000, 48,000, 60,000 and 84,000. It verifies 60,000 samples of retained PCM16 and prepares 60,000 gain values for a native adapter with that declared event budget. The 44.1 kHz fixture ends at frame 38,587.5. The receiver reports `HANDOFF_FRAME_COVERAGE_MISMATCH` and preserves any existing output.

In an independent Windows x64 DAW at 96 kHz, saving all gain values and reopening in a fresh process produced byte-identical stereo Float32 exports of 84,128 frames, including the silence outside the active region. The reviewed active window matched the expected Float32 gain exactly. This observation covers offline exports. The DAWproject handoff example still accepts 48 kHz.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --linear-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

##### Observe dense gain in the CLAP reference callback

In the CLAP example build, use MSVC Debug with the shared Debug CRT in Portable DSP, the gain module and the reference host. Set `PORTABLE_DSP_CLAP_NOTE_TRACE=OFF` and enable the following test option. `CLAP_BUILD` is the configured CLAP example build directory. Run the tests without parallelism so process I/O can be attributed to each test.

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DPORTABLE_DSP_CLAP_DENSE_GAIN_PROCESS_CHECK=ON -DPORTABLE_DSP_CLAP_NOTE_TRACE=OFF
cmake --build CLAP_BUILD --config Debug --target portable_dsp_gain_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_dense_gain_process -V
```

The host sends 30,000 gain events, one per frame, to the stand-alone gain example. It checks both Float32 channels against the exact product of the input sample and each frame's gain. At 48 and 96 kHz, the 256-frame partitions produced 118 callbacks each and the 480-frame partitions produced 63 each, including the shorter final blocks. All samples matched. During the measured calls, the shared Debug CRT recorded zero allocations and frees, and process I/O counters did not increase. Each calibration recorded two allocations, two frees and one synchronous read.

The test exercises the existing CLAP process entry point in a Windows x64 reference host. Operating-system audio scheduling, deadlines, blocking outside the observed I/O counters and allocators outside the shared Debug CRT require separate measurements. [Runnable reference host](../../../../sdk/portable-dsp/examples/clap/host_test.cpp)

##### Compare live gain playback with the offline reference

Reopen the frame-held linear gain project in a native DAW. Enable the gain fixture's CLAP callback timing and PCM traces, then start a 48 kHz stereo WASAPI process capture with packet clocks before playing from project frame zero. Use the copied capture frame that aligns to the start of the reviewed audio window. The verifier checks the project positions of the playing callbacks, the offline fingerprint from the verified block report and each captured frame on the WASAPI packet clock.

```sh
python examples/sdk/check-native-linear-gain-playback.py OFFLINE_REPORT.json TRACE.json CALLBACK.f32 PACKETS.json LOOPBACK.f32le CAPTURE_START_FRAME
```

REAPER 7.86 on Windows x64 at 48 kHz delivered 119 callbacks of 256 frames and 63 callbacks of 480 frames overlapping the reviewed window in separate runs. In both runs all 30,000 stereo frames matched the offline reference and the digital capture, with no packet-clock gaps in that window. The trace measured maximum active-call durations of 50.3 and 81.9 microseconds respectively. These durations describe the traced module and the measured runs. The CLAP trace and digital capture provide separate evidence from the shared Debug CRT observation. [Playback verifier](../../../../examples/sdk/check-native-linear-gain-playback.py)

Supply the 48 kHz stereo Float32 exports from before and after a fresh process reopens the project to check native save and recall along with playback. Export from project frame zero through the silence after the rendered span. The verifier compares the reviewed interval in both WAV files to the offline fingerprint and checks silence outside it.

```sh
python examples/sdk/check-native-linear-gain-playback.py OFFLINE_REPORT.json TRACE.json CALLBACK.f32 PACKETS.json LOOPBACK.f32le CAPTURE_START_FRAME --exports BEFORE.wav REOPENED.wav
```

A second independent Windows x64 DAW saved all 30,000 frame-held values for the same CLAP parameter. Both 42,128-frame Float32 exports matched after a fresh-process reopen. Its live playback delivered 63 callbacks of 480 frames overlapping the reviewed span, with exact digital PCM and no packet-clock gaps in the span. A control project saved and restored only four boundary points. Its maximum absolute difference from the verified reference was 0.007804, and the verifier refused the reopened sparse export.

###### Match kernel events to reviewed native gain playback

Start the Windows kernel recording before activating the gain plug-in. The activation supplies the positive wait and read controls. In the same recording, reopen and play the prepared OSTFP project in the host. Review the preserved callback PCM and save the report from the two-region native verifier. Keep the original OSTFP and an approved SHA-256 of that report.

```cmd
wpr -start examples/sdk/tools-editing/windows_callback_kernel.wprp!OSTFKernel -instancename OSTFLive
```

To launch the host inside the recording, use the recorder with an existing scratch directory and the arguments that make the host play the prepared project and exit. Pass the actual playback executable. The output includes the capture ID, PID, executable SHA-256 and QPC bounds. The comparison rejects a mismatched launch or interval. The recorder requires Windows kernel recording permission.

```cmd
python examples/sdk/tools-editing/record_windows_kernel_playback.py --scratch SCRATCH windows-kernel-etl.exe HOST.exe HOST_ARGUMENTS > RAW_KERNEL.json
```

The named recorder uses the same capture path for the controlled Windows test and a foreground host. When the host times out or fails, the recorder cancels its own session. External capture and continuous real-time qualification remain separate checks.

The command without raw kernel facts reports the required threads and QPC intervals for the two controls and the playing callbacks. With raw facts, select a bounded interval containing those controls and all playback windows, with room for complete overlapping waits or reads. Use the capture ID from the recording. An optional thread ID adds a known background thread from the same host process. Select saved or reopened for the independent host, or 256 or 1024 for the reference playback block size.

```cmd
wpr -stop CAPTURE.etl "OSTF gain playback" -skipPdbGen -instancename OSTFLive
windows-kernel-etl.exe CAPTURE.etl > RAW_KERNEL.json
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json --report-sha256 APPROVED_SHA256 --run reopened
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json RAW_KERNEL.json --report-sha256 APPROVED_SHA256 --run reopened --capture-id CAPTURE_ID --from-qpc START --to-qpc END
```

Keep the reviewed report as the reference. To check a new capture directly, supply the project snapshot, trace-enabled CLAP binary, callback JSON and raw PCM from the new playback. The verifier checks the project, media and binary hashes, complete playback windows, exact insertion PCM and silence outside the insertion.

```cmd
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json RAW_KERNEL.json --report-sha256 APPROVED_SHA256 --run 256 --live-project PLAYBACK_PROJECT --live-plugin TRACED_PLUGIN.clap --live-trace CALLBACK.json --live-pcm CALLBACK.f32
```

When raw kernel facts are supplied with new playback files, the recorder metadata binds the process, executable and QPC range to the playback. The default interval is the intersection of the recorder bounds and the observed raw timestamps. Leave out the raw events to verify just the new PCM and obtain the time range required for kernel matching.

The comparison binds the reviewed report to the original archive and keeps callback-thread activity separate from selected same-process background activity. Existing recordings from two independent DAWs verified selection and PCM identity. The kernel attribution checks used authored controls on those recordings. Same-run system events from a live DAW and continuous real-time safety still need verification.

At 96 kHz the fixture generator writes an authored stereo Float32 gain reference. Use that reference to compare the DAW callback and the before-and-after exports. The authored reference covers the native gain alone. The retained PCM16 fixture separately covers the gain, filter and delay graph.

```sh
python examples/sdk/check-native-linear-gain-playback.py portable-linear-replay-96000-native-reference.json TRACE.json CALLBACK.f32 --callback-only --exports BEFORE.wav REOPENED.wav
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le 96000 --packet-clock > PACKETS.json
```

The 96 kHz run on the second DAW matched all 60,000 reference frames across 125 active callbacks of 448 or 512 frames. The 96 kHz process capture covered the same frames without packet-clock gaps. The captured PCM differed, so the exact comparison refused it. A separate device measurement showed a 48 kHz shared endpoint with rate conversion enabled for a 96 kHz stream.

To retain this acceptance case, put the original OSTFP, reviewed receipt, adapter mapping, scan, native gain plan and authored reference in one directory. Add the saved native project as opaque bytes, both offline WAV exports, the callback trace and PCM, and the packet clock and loopback PCM. Keep the separate endpoint measurement alongside the capture record. The replay reads retained files and recomputes the plan, reference waveform and comparison without re-running either DAW.

| Files | Evidence |
| --- | --- |
| `source.ostfp`, `receipt.json`, `automation-map.json`, `scan.json`, `plan.json`, `native-reference.json` | Reviewed input and rebuilt gain plan |
| `native-project`, `before.wav`, `reopened.wav`, `trace.json`, `callback.f32le` | Saved-project identity, offline exports and live callback PCM |
| `packet-clock.json`, `loopback.f32le`, `endpoint-control.json`, `capture.json` | Capture comparison, separate device observation, and recorded host, capture start frame and SHA-256 pins for the receipt and native project |

```sh
python examples/sdk/check-native-linear-playback-evidence.py EVIDENCE --retain COPIED_EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --native-linear-playback-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The reported capture refusal is part of the expected result. The check requires every active frame to be covered on the packet clock and requires the captured PCM to differ at the recorded alignment. The replay also requires the exports and callback to match the authored waveform. [Evidence verifier](../../../../examples/sdk/check-native-linear-playback-evidence.py)

Use the development SDK build for this evidence group. The published SDK 1.0.0 reader retains its separate handoff compatibility check.

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --output retained.wav
python examples/sdk/check-retained-effect-reopen.py FILTER.ostfp RECEIPT.json REAPER_CAPTURE TRANSIT_CAPTURE --receipt-sha256 SHA256
```

To replay recovery against saved DAW evidence, generate the linear fixture pair with the handoff builder's portable replay option. Use the optional-preset fixture for the captured DAW sessions and the required-preset fixture for recovery. Pin the recovery archive with the SHA-256 from its opening assessment, and supply the hash of the matching receipt and the local preset chosen by the user.

```sh
python examples/sdk/check-retained-effect-reopen.py portable-linear-replay.ostfp portable-linear-replay-report.json REAPER_CAPTURE TRANSIT_CAPTURE \
  --receipt-sha256 CAPTURE_RECEIPT_SHA256 \
  --required-preset-recovery portable-linear-required-preset.ostfp ARCHIVE_SHA256 portable-linear-required-preset-report.json RECOVERY_RECEIPT_SHA256 external-preset.bin \
  --native-recovery-report PACKAGE_C_REPORT.json PACKAGE_C_REPORT_SHA256
```

The replay refuses missing and changed preset bytes before preview. After recovery it compares the render's source identities, frame range and WAV bytes with each checked capture. The supplied preset stays outside the capture directory. The report measures replay against recordings from both DAWs.

Pass the reviewed native recovery report and its SHA-256 to tie Package C opening and the script DSP preflight to the recorded DAW sessions. The replay checks the same archive, receipt, preset, placement and WAV identity. It also checks the blocked decision after withdrawal and the restored WAV before comparing the saved projects.

The DAW recovery acceptance ZIP carries the released Python wheel, the reviewed Package C report and both saved DAW captures. Before packaging, the builder checks the original sessions, makes only the REAPER media and render paths portable, and checks the relocated sessions again. From the extracted bundle, verify the inventory and repeat the offline comparison without the repository or either DAW.

```sh
python -B examples/sdk/replay-daw-recovery-acceptance.py --archive ../OSTF-DAW-Recovery-Acceptance.zip --archive-sha256 REVIEWED_SHA256
```

###### Check recovered preset playback at the host master

Use the same reviewed OSTFP, receipt, inventory and locally supplied preset. Capture timeline-aligned stereo Float32 from the host master for restoration, withdrawal and reopen in separate processes. Record the frame where readiness reached the selector, its decision, host-reported rate and block size, discontinuities and the saved project identity. Keep captured PCM and the report SHA-256 together.

```text
capture.json: format = OSTF-RetainedPresetMaster-1
source: archive, review, preset, wave (byte length and SHA-256), targetId, range [first, end)
host, audioBackend, sampleRateHz, channels = 2, frames
phases.restored / withdrawn / reopened:
  processId, readyFrame (-1 if withheld), admitted, sampleRateHz, blockFrames,
  frames, discontinuities, project and pcm (byte length and SHA-256)
recovered.project plus restored.f32le, withdrawn.f32le and reopened.f32le
```

```sh
python -B examples/sdk/replay-retained-preset-live.py CAPTURES \
  --archive-sha256 OSTFP_SHA256 --receipt-sha256 REVIEW_SHA256 --capture-sha256 CAPTURE_SHA256 \
  --callback-sha256 CALLBACK_SHA256
```

The replay reruns SDK preparation and requires exact agreement at every nonzero Float32 sample on the same project frame. Where silence is expected, the absolute amplitude limit is 1e-15. The report includes the observed silence peak.

A Windows x64 reference run used REAPER 7.86 with WASAPI at 48 kHz and reported 144-frame blocks. Restoration, withdrawal and reopen each contributed a 43,000-frame stereo master capture from a separate process. Restoration and reopen reproduced the selected WAV within the 30,000-frame interval, with a silence peak of about 1.5e-16. Withdrawal stayed below that same peak throughout. The host adapter forwarded the SDK's preparation result to its playback selector. Host-owned OSTFP import, physical output and callback resource use require separate verification.

Transit 0.7.6 on Windows x64 rejected direct loading of the same OSTFP and preserved the open session. It accepted the SDK-prepared DAWproject and exported 43,000 stereo frames. The recovered waveform begins at the same project position, with a maximum Float32 error of about 1.09e-8 after applying the host's measured -3 dB center pan. This was an offline export.

The same Transit project was then played on its silent audio device at 48 kHz. Four independent processes captured restoration, withdrawal, reopen and a deliberately late enable. The trace located gain-enable events at project frames 4,096 and 6,656 for restoration and reopen. The late run remained silent through frame 18,431 and matched the independent offline master from frame 18,432. The withdrawn run recorded no enable event and remained silent. The replay checks that the host callback clock is continuous and that all four 43,000-frame stereo windows match the corresponding reference. [Recorded master capture](../../../../examples/sdk/fixtures/retained-preset-host-acceptance.zip) · [Capture regression](../../../../examples/sdk/test_retained_preset_live.py)

The optional activity capture uses a separately instrumented gain binary during the late enable. Windows reported one allocation, one free and one read in calibration. The replay verifies all 43,000 stereo frames again and checks 88 playing callbacks out of 97 recorded callbacks. The callback-thread Debug CRT allocation and free counters and the host-process I/O counters showed no increases in the playing windows. The report leaves blocking waits, allocations outside the instrumented CRT and physical output unmeasured.

Use assessment-only mode to check a retained WAV before choosing an output path. The report identifies the original archive, source audio, DSP graph document, saved settings, frame range, verified WAV digest and any missing optional external asset. When the scan omits the effect and the receipt and PCM checks pass, a missing optional preset still allows the retained WAV. A missing required preset or a supplied preset with the wrong digest refuses the assessment. The assessment writes no files and leaves the saved project available for reopening.

###### Bind the reviewed delivery to its current inputs

Assessment-only returns a delivery assessment SHA-256 after validation. Pass it with --expected-assessment-sha256 when exporting. The reference receiver binds the OSTFP archive, receipt, receiver inventory, supplied preset and asset bytes, optional native automation mapping, operation, SDK version and delivered payload. Moving a verified file to another local path preserves the assessment. A missing required asset still has its own refusal. A changed eligible delivery returns SDK.STALE_ARTIFACT before creating the destination.

```sh
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --receipt-sha256 REVIEW_SHA256 --inventory SCAN.json \
  --external-preset PRESET.bin --assess-only
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --receipt-sha256 REVIEW_SHA256 --inventory SCAN.json \
  --external-preset PRESET.bin --expected-assessment-sha256 ASSESSMENT_SHA256 --output RECOVERED.wav
```

Use --assess-only --assess-native to review native plug-in state without writing it. The subsequent native-state export checks the same assessment SHA-256. The host must still load and route the native state itself.

###### Assess native state and retained audio from the same reviewed project

The development receiver offers `--assess-routes` to report `nativeState` and `retainedAudio` from the same archive, receipt, inventory and supplied assets. The command creates no output file. A missing required preset blocks both routes. After supplying the authorized bytes, an unavailable effect can use the approved retained WAV, while a listed and mapped effect can deliver its saved state. The receiving host still loads and routes that state. An unreadable native automation map produces a finding only for the native-state route.

The native-state route checks the reviewed source audio, saved state and host automation mapping independently of the retained-render comparison. If a reviewed automation edit makes the old retained WAV differ from a fresh Portable DSP render, `retainedAudio` refuses it with `HANDOFF_PORTABLE_RENDER_MISMATCH`. After the required preset is recovered, a listed native effect can still report `native-state-ready` with its checked input interval and updated gain plan. The host must load the state, apply the plan and verify playback.

```sh
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 REVIEW_SHA256 \
  --inventory SCAN.json --external-preset PRESET.bin --assess-routes
```

Keep the ready route's `assessment.sha256` and pass it as `--expected-assessment-sha256` when confirming that specific delivery. The report's `assessed` status means both checks completed. Inspect each route for its own result.

If the receiving host finds the effect but cannot load it, restore its state, or route it, it can add a `nativeEffectFailure` object to its local inventory. Set `archiveSha256` to the reviewed OSTFP hash, `deviceId` to the saved device ID, and `reason` to `load-failed`, `state-restore-failed`, or `routing-unsupported`. Use the host's actual result. With matching inputs, the receiver reports `HANDOFF_NATIVE_EFFECT_UNUSABLE` and allows the separately verified retained WAV. A mismatch returns `SDK.STALE_ARTIFACT`. Use the same inventory for assessment and delivery in either host.

Use `examples/sdk/assess-retained-clap-state.py` with the reviewed OSTFP, receipt and scan, the two approved hashes, and `--host` and `--module` pointing to your locally built CLAP reference binaries. The probe calls state load on the reference gain effect. On actual refusal it writes a new `--observed-inventory` and reports the retained route's approval digest. Pass that inventory and digest to the receiver to confirm the WAV. If state load succeeds, the report records that result without creating an inventory. A probe that cannot run gives no restore result. This check covers state restoration only.

Add `--check-offline` to assess a static native gain separately from state restoration. The probe resolves the reviewed input WAV, crops it to the approved source frames, and feeds the same signal to both channels of the CLAP gain. It runs the crop with blocks of 127 and 256 frames, then compares both channels against the gain applied to the source samples. `offlineObservation` reports the outcome, frame count, sample rate and PCM identities when verified. An automated gain returns `unsupported` for this check and can still report a successful state restore. The observation covers the native gain on this crop. The receiving DAW still supplies full project routing and playback.

To check a different host, place the same reviewed source crop and saved native state at the reported target frame range and export stereo Float32 WAV from project frame zero at the reported sample rate. Pass the export as `--peer-wav`. The probe compares both channels in the active range and checks silence on each side. Repeat after saving and reopening the host project. A mismatch reports the first differing frame and channel (0 for left and 1 for right). `peerObservation` is separate from the reference host's `offlineObservation`.

For multiple instances of the reference CLAP gain, use `examples/sdk/assess-ostfp-clap-chain.py` with `--expected-archive-sha256`, `--region`, `--host` and `--module`. The receiver checks each active slot by device ID and state in the saved channel order. Disabled and bypassed slots are recorded without running them. A state failure identifies its slot and stops the chain. For an independent check, pass a stereo Float32 export starting at project frame zero as `--peer-wav`. This example checks up to eight slots for one unity-gain native region at 48 or 96 kHz, before the mixer. Automation, sidechains and take selection require a receiver that supports those operations.

If the selected Audio Region is missing, the reference receiver reports the region ID, the Production member path and `/audioRegions`. If the project has no Production document, it reports `manifest.json` and `/documents`. The receiver retains the reviewed archive identity in both reports and stops before loading a native device.

For a reviewed external CLAP preset, pass `--external-asset ASSET_ID FILE` and `--match-preset DEVICE_ID ASSET_ID`. The external declaration checks the authorized file against its SHA-256. The device check also requires the same bytes as its embedded saved state. Use `--assess-only` to check missing files, wrong hashes and wrong device assignments before starting the host. Supply the correct file and repeat against the same archive hash. The archive keeps its embedded state and external declaration.

###### Commit the reviewed payload from a JavaScript host

Use the Python receiver to assess and prepare a staged file. A JavaScript host can then copy those prepared bytes into its chosen destination after recomputing the same assessment independently. Keep the approved digest in trusted host state. The host captures fresh inputs and the staged bytes, checks the digest before publishing, and creates only a new destination. The destination filesystem must support hard links.

Pass the reviewed archive SHA-256 as `--expected-archive-sha256` in the JavaScript host. If the OSTFP changed, the host returns `SDK.STALE_ARTIFACT` for `archive` at `/originalIdentity/sha256` before reading the staged payload or other delivery inputs. For an unchanged archive, the assessment digest still binds the authorized assets and prepared payload. The same archive diagnostic is available in the Python receiver.

The JavaScript CLI creates new output without overwriting an existing path by publishing a staged file through a hard link. Choose a destination on a filesystem that supports hard links, such as NTFS on Windows. With the SDK 1.1.15 CI packages on Windows, the exFAT destination refused the link and the same save succeeded on NTFS. The packages and input files can stay on the external drive.

The development JavaScript CLI explains how to choose a writable destination with hard-link support when hard-link publication fails. Windows checks covered new output on exFAT, a missing input, and an existing NTFS output. The input diagnostic and overwrite refusal were verified.

In the development SDK, the Python ostf-convert CLI can also create new output on exFAT on Windows. It stages the complete file in the destination directory and uses Windows rename, which refuses an existing destination. The Windows test saved and reopened an OSTF score, preserved an existing file byte for byte and allowed only one of two processes to save to the same path. The JavaScript CLI filesystem requirement still applies.

Before publishing the approved payload, the JavaScript receiver checks the captured OSTFP and supplied assets again with the opening API. A missing or mismatched preset returns the Manifest diagnostic before the receiver writes a file. When the SDK exposes verifiedExternalAssets, the delivery result reports the checked asset identities alongside the unchanged delivery assessment. The host still uses the previously reviewed render or native-state payload.

```sh
node examples/sdk/commit-retained-delivery.mjs SONG.ostfp REVIEW.json STAGED.wav \
  --inventory SCAN.json --external-preset PRESET.bin \
  --expected-archive-sha256 ARCHIVE_SHA256 \
  --expected-assessment-sha256 ASSESSMENT_SHA256 --output RECOVERED.wav
```

On Windows, use `--python-publisher PYTHON_EXE` on the delivery command or `--python-reader PYTHON_EXE` on the preview command to publish on a volume such as exFAT. The selected Python moves the completed file within the destination directory without replacing an existing file. Without this option, the JavaScript examples use a hard link.

Both commands report `HANDOFF_OUTPUT_EXISTS` for an occupied destination and `HANDOFF_OUTPUT_UNAVAILABLE` when the destination cannot accept an atomic save. If a publisher reply is lost after the staged file moves, `HANDOFF_OUTPUT_UNCERTAIN` asks the host to compare the destination with the approved bytes before retrying.

This example uses the same SDK version as the assessment. It checks file delivery. A host that imports the bytes into a project must enforce its own approval, current project revision and Undo. For native state, set --operation native-state and supply the same automation map when one was used.

###### Apply retained playback to a host revision and Undo it

The SQLite reference host keeps the original OSTFP and its own retained playback selection in one checkpoint. Review yields an approval tied to the receiving project revision, render target, and assessment digest. Apply rechecks the current inputs, then saves the selected frame range, exact WAV, and Undo entry in one compare-and-swap. A competing apply or an earlier approval after Undo yields SDK.STALE_ARTIFACT. Open the checkpoint in a new process to inspect the saved selection.

Run the acceptance test with the installed Python SDK and the bootstrapped baseline. It uses a required-preset fixture and checks missing bytes, changed inventory, two competing writers, reopening, and Undo. The reference manages one retained playback selection and exposes its WAV to the host. The consuming application owns playback scheduling and connection to the audio device.

```sh
python -B examples/sdk/test_ostfp_handoff_preview.py \
  RetainedPreviewTests.test_retained_playback_approval_is_guarded_by_host_revision_and_undo
```

###### Render the saved playback selection on the project timeline

Prepare the timeline from the current host revision and matching sample rate. The reference adapter reads the selected route and WAV together, places mono PCM16 at the saved half-open frame range, and returns silence outside the selected route. It accepts bounded offline windows in any order. After Undo, prepare a fresh timeline to render the new state. An attempt to prepare from the earlier revision is refused.

The test checks exact PCM at 48 and 96 kHz, uses three block sizes, and verifies silence after Undo. A different destination rate requires a separate conversion. A prepared timeline is an immutable snapshot. A live host owns invalidation, callback safety and device output.

```sh
python -B examples/sdk/test_ostfp_handoff_preview.py \
  RetainedPreviewTests.test_guarded_retained_timeline_renders_absolute_pcm_and_removes_it_after_undo
```

###### Replay an independent host capture after Apply, reopening and Undo

The measured Windows fixture captures 43000 stereo frames at the receiving DAW master callback at 48 kHz. The project placed the approved retained clip at frames 12000 through 41999. Apply and the separate-process reopen produced identical bytes. The DAW Undo removed the clip and the remaining signal stayed within the silence tolerance.

The replay reconstructs the approved OSTFP route with the installed SDK and compares nonzero samples exactly. The tolerance of 1e-12 applies only to expected silence. This fixture covers the master callback and one channel layout. Device output and timing guarantees require separate observations.

When the reference host saves a retained playback selection, it records the OSTFP and approved delivery identities with the score, production, DSP, input, settings and retained WAV identities. Reopening checks that the current archive, selected route and playback bytes still match the saved review. Existing checkpoints without this information can still play using their earlier checks.

The checkpoint also preserves the opening API identities of checked external assets. To recheck the source after reopening or Undo, supply the authorized local assets under their Manifest IDs. This read-only check compares the latest opening result with the saved review. A missing or changed asset leaves the saved selection, PCM and revision intact. A checkpoint without the saved asset identities needs a new review for source rechecks.

```sh
python -B examples/sdk/retained_playback_host.py PLAYBACK.sqlite --recheck-assets --external-asset required-preset PRESET.bin
```

The JavaScript reference reader rechecks a Python playback checkpoint through a read-only SQLite connection. It verifies the saved archive and WAV, reports the clip range, and compares the newly verified external asset identities with the saved review. Pass --expected-checkpoint-revision with the previously read revision to reject a later save or Undo.

```sh
node examples/sdk/check-retained-playback.mjs PLAYBACK.sqlite --external-asset required-preset=PRESET.bin
```

For a later handoff check, persist checkpointIdentity.sha256 from the successful read and pass it as --expected-checkpoint-sha256. Pass the saved checkpointRevision as --expected-checkpoint-revision to identify a later save or Undo. The digest binds the exact checkpoint payload, including its project ID, source archive and selected WAV. The reader checks it before reading the external asset files. A separately reviewed, repacked OSTFP can use the same assets and PCM while having a different checkpoint identity.

Both checkpoint readers report playbackAudio with the sample rate, frame count and SHA-256 of the mono PCM16 bytes. The readers reject a saved frame range whose length differs from the verified WAV, even when the saved route digest matches. The reference host uses the same check when preparing that clip on a timeline.

The Python and JavaScript checkpoint readers open SQLite in read-only mode. A missing database or missing retained playback row returns SDK.UNRESOLVED_RESOURCE at /project. An unrelated or invalid SQLite database or invalid checkpoint payload returns SDK.INVALID_STRUCTURE at the same location. Neither reader initializes a database during a recheck.

To reproduce a window from the verified checkpoint, add --pcm-window FIRST:COUNT and --sample-rate-hz HZ. pcmWindow contains the half-open frame range, a byte identity and mono little-endian PCM16 as Base64. It fills frames outside the retained clip with silence and accepts up to 96,000 frames. The requested sample rate must match the clip.

```sh
node examples/sdk/check-retained-playback.mjs PLAYBACK.sqlite --external-asset required-preset=PRESET.bin --pcm-window 11998:7 --sample-rate-hz 48000
```

To check a receiving application's render, save the verified checkpoint window report and provide an offline mono PCM16 WAV rendered from frame zero. Use the previously recorded checkpoint SHA-256 as the expected identity. The comparison reports the first differing absolute frame and whether it falls inside the retained clip. Exact PCM comparison needs the same sample rate and a mixdown that covers the requested interval.

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 SHA256
```

When sending the window report to another host, record its file SHA-256 at approval time and supply it with --expected-window-report-sha256. The comparator checks the report before reading the mixdown or the converted media and returns windowReportIdentity when the comparison succeeds. This binds the exact report bytes as well as the reviewed checkpoint.

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 CHECKPOINT_SHA256 --expected-window-report-sha256 REPORT_SHA256
```

For a receiver that changes the sample rate, provide its separately rendered converted clip as --converted-media, pin its SHA-256 with --expected-converted-sha256, and declare --end-rounding up or down. Start positions must map to whole frames. If the receiver emits audio beyond the rounded clip end, include those samples in the converted WAV and give the exact count with --tail-frames. The check compares the declared clip and tail against the receiving mixdown, including silence outside that extent.

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 SHA256 --converted-media CLIP_AND_TAIL.wav --expected-converted-sha256 SHA256 --end-rounding up --tail-frames 41
```

The native Package C acceptance replay can use the same retained playback receipt. Add --playback-receipt with the receipt JSON to the reviewed-opening test command. It compares the C ABI findings and operation decisions with the Python checkpoint after reopening and after Undo. It checks the saved WAV bytes at both stages.

For an OSTFP with both a required preset and required audio, add --required-assets-project and --required-audio to the same acceptance command. The fixture covers both missing, either supplied alone, wrong audio, and both recovered. A partial recovery preserves the original and keeps preview and offline render blocked. When both assets match, preview still needs its retained-audio checks and offline render needs its invocation and resources. The C preflight additionally requires companion document validation for full reading.

```sh
python -B examples/sdk/replay-retained-revision-host.py
```

###### Check a reviewed archive from Package C

The native Package C host can check the reviewed SHA-256 and obtain the opening result in one call. A changed archive keeps its actual byte identity and returns a stale finding before ZIP parsing or reading the supplied asset contents.

When continuing from an opening assessment, pass its `originalIdentity.sha256` as `--expected-archive-sha256`. The receiver checks the selected archive before opening the authorized files, the receipt or the inventory. It still checks the current dependencies and PCM for the requested render.

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 RECEIPT_SHA256 --inventory SCAN.json --assess-only
```

The portable-optional-audio.ostfp acceptance fixture includes an optional external WAV on a separate track after the retained interval. Generate it with the handoff builder's portable replay option and pass its matching receipt to the assessment command. The report locates the missing WAV in the manifest and still verifies the retained PCM. If that WAV is marked required, opening is blocked. The reference receiver also blocks another Audio Region that overlaps the retained interval, even if that region begins after the first tick.

Pass one locally authorized file per Manifest asset ID with repeated external-asset options. The report lists verified byte identities separately from missing assets and unresolved document bindings. The external WAV in this fixture can match its digest while its Production resource still awaits a host binding. Supplying the WAV leaves the verified fallback interval and PCM unchanged.

```sh
python examples/sdk/receive-retained-effect.py portable-optional-audio.ostfp portable-optional-audio-report.json \
  --receipt-sha256 SHA256 --inventory SCAN.json --assess-only \
  --external-asset optional-audio external-audio.wav --external-asset optional-preset external-preset.bin
```

With a completed scan that lists the saved effect, request the bound opaque state explicitly. The report identifies the source audio, its crop and destination range. The receiving host must load the state and establish its channel routing. A missing plug-in or a saved automation lane or sidechain that the receiver cannot map refuses the native request. The retained WAV remains a separate, verified render.

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --native-state-output state.bin
```

For the reference CLAP gain effect, supply a checked native parameter map to prepare the step automation. Map the saved input gain to parameter 0 with a physical linear gain range of 0 to 2. The report provides absolute audio frame positions and both physical and normalized values. A host verifies its live parameter before saving the envelope. The reference REAPER capture switched gain at project frames 24,000 and 30,000 and reproduced the same stereo PCM24 after reopening. This example supports step automation.

```json
{"renderer":{"kind":"clap","id":"org.ostf.portable-dsp.gain-preview"},"sourceParameterId":"input-level","parameterId":0,"unit":"linearGain","minimum":0,"maximum":2,"interpolation":"step"}
```

```text
EVIDENCE/
  source.ostfp  receipt.json  scan.json  dry.wav
  automation-map.json        plan.json
  before.project  before-observation.json  before.wav
  after.project   after-observation.json   after.wav
```

```sh
python examples/sdk/receive-retained-effect.py STEPS.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --native-automation-map automation-map.json --native-state-output state.bin
python examples/sdk/check-retained-native-automation-recall.py EVIDENCE
```

For linear gain across a tempo change, declare linear interpolation with sample-hold-per-frame delivery and a maximum event count. The plan retains compact frame segments, and the receiving adapter emits one value per frame up to its declared limit. The REAPER test required 30,000 events. Its reopened PCM24 differed from the reference by at most one code. Applying the same control points as an ordinary native linear envelope produced a larger difference, so that delivery does not qualify for this reference.

To replay a re-saved OSTFP, add --saved-archive and --expected-saved-sha256. The reference verifies the new archive identity and every member against the reviewed source before starting the native host. The preset must still be supplied locally and must match the saved state. The offline replay checks PCM at 256 and 509 frames per block. Measure live callbacks separately with a real host.

For a recall capture with a required external preset, include the authorized bytes as `preset.bin`. Export the initial saved project as `restored.project` and the native state it contains as `restored-state.bin`. Record their SHA-256 digests in `restored-observation.json` under `projectSha256` and `stateSha256`. For the other two phases, export `before-state.bin` and `after-state.bin` and include `stateSha256` in their observations. The initial state must match the approved input. Automation may update the plug-in's saved state. The two post-automation states must match each other, and the saved gain points and decoded PCM are still checked.

Use `--peer` to compare a separately reopened Float32 capture with the PCM24 capture for the same OSTFP, receipt, required preset and automation plan. Each directory provides `host.json` with its host `name` and `binarySha256`. For a host that saves Float32 gain values, use `audio-profile.json` with `mixdownEncoding` and `automationValueEncoding` both set to `float32`. Replay checks each host's saved state, gain points and PCM first. The host renders may differ by at most one PCM24 code after quantizing the Float32 output. Each host's own before and after render bytes must match.

```sh
python examples/sdk/check-retained-native-automation-recall.py PCM24_EVIDENCE --peer FLOAT32_EVIDENCE
```

Include two offline block captures to check that the linear automation survives a different callback partition. In each capture, retain the playing callback trace, interleaved Float32 output and PCM24 render. The verifier checks the observed project clock and callback sizes, exact equality between the two renders, and the reference gain. The reference capture observed 256- and 480-frame callbacks. Real-time safety has its own acceptance tests.

```text
EVIDENCE/blocks/primary/  trace.json  callback.f32le  render.wav
EVIDENCE/blocks/peer/     trace.json  callback.f32le  render.wav
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native-automation-recall-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

```json
{"renderer":{"kind":"clap","id":"org.ostf.portable-dsp.gain-preview"},"sourceParameterId":"input-level","parameterId":0,"unit":"linearGain","minimum":0,"maximum":2,"interpolation":"linear","delivery":"sample-hold-per-frame","maxEvents":30000}
```

The fixed-gain recall fixture checks two hosts against the same dry crop and saved gain. Put the original archive, receipt and dry WAV in the evidence root. Put each scan, selected state report and host observation under primary or peer with both saved projects, extracted state files and renders. The checker verifies PCM24 and Float32 against the same gain and compares each host before and after reopen.

```text
source.ostfp  receipt.json  dry.wav
primary/ and peer/:
  scan.json     selection.json    host.json
  before.project  before-state.bin  before.wav
  after.project   after-state.bin   after.wav
```

```sh
python examples/sdk/check-retained-native-recall.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --retained-native-recall-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

To verify a required external preset and linear gain in the same handoff, generate the `portable-linear-required-preset.ostfp` fixture with `--with-portable-replay`. Use its matching receipt and pass `--external-preset` to the Python receiver and `--supplied-preset` to the JavaScript checker. A missing preset blocks preview with `SDK.UNRESOLVED_RESOURCE`, and a changed preset triggers `SDK.STALE_ARTIFACT`. With the correct bytes, both SDKs verify 30,000 frames of retained PCM. The receiving scan still determines whether to offer the WAV. The preset is checked as a project dependency and preserved for native recall.

The adoption matrix retains both preset refusal reports. On replay, the checker recalculates the diagnostics, verifies the archive and receipt identities, and confirms that neither refusal produced a WAV.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --retained-preview
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The saved-capture check uses the missing and installed scan controls, selection reports, retained WAV, host report, initial and reopened projects, and both WAV exports. For Transit it also reads the copied media from the saved project directory. The Windows x64 reference run placed the same retained interval in REAPER and Transit at frames 12,000 through 41,999 at 48 kHz. Both hosts preserved their own render across reopening. REAPER reproduced the PCM exactly. Transit reproduced the expected stereo Float32 output within the tolerance after accounting for its measured mono pan gain.

To retain the two native captures in the acceptance matrix, supply both capture directories. The runner first recreates the portable fixture and checks its numerical render in Python and JavaScript. It then checks and retains the exact input files for the two native captures as a separate result. Verification can replay a relocated matrix using only those files and the saved synthetic fixture, without launching either DAW. Keep captures containing absolute project paths local.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --retained-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff-replay --with-portable-replay
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-replay.ostfp artifacts/handoff-replay/portable-replay-report.json artifacts/handoff-replay/measurement.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/measurement.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/measurement.wav artifacts/handoff-replay/measurement.json
```

The offline replay report records a preflight before converting the source crop to floating-point input. It identifies the reviewed archive, Production and DSP documents, source WAV and supplied assets by SHA-256 and byte length. Python and JavaScript compare the frame layout, delay compensation and tail against the same declared graph. When the receiver prepares a static copy for automation, the report marks that copy and retains the identities of the original documents.

The distribution check repeats the required-preset export after withdrawing the supplied bytes. The new assessment blocks the offline invocation and confirms the same archive identity. It keeps the earlier WAV, and the independent JavaScript replay checks the blocked decisions and both byte identities.

A second fixture adds a seven-frame delay, a three-frame compensation offset and a seven-frame zero-input tail. It renders 48,007 raw frames and compares exactly 48,000 from raw frame 3 through 48,002. The remaining tail falls outside the saved Tick range. The preview refuses an invocation whose declared tail is too short to cover the aligned interval.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-delay-replay.ostfp artifacts/handoff-replay/portable-delay-replay-report.json artifacts/handoff-replay/delay.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/delay.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/delay.wav artifacts/handoff-replay/delay.json artifacts/handoff-replay/portable-delay-replay.ostfp
```

The tempo-change fixture uses 120 BPM up to Source Tick 480 and 240 BPM after it. At 48 kHz, Source Ticks 0, 480 and 960 map to frames 0, 24,000 and 36,000. The receivers calculate these positions from the Score, then compare both saved WAV crops against the 36,000-frame interval. An archive with a changed Score tempo and valid document digests still fails if the saved frame coverage no longer matches.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-tempo-replay.ostfp artifacts/handoff-replay/portable-tempo-replay-report.json artifacts/handoff-replay/tempo.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/tempo.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/tempo.wav artifacts/handoff-replay/tempo.json artifacts/handoff-replay/portable-tempo-replay.ostfp
```

#### Receive the fallback WAV and an authorized external WAV together

The two-region DAWproject example places the verified retained clip at frames 12000 through 41999 at 48 kHz. It cuts source frames 17 through 6016 from the authorized external WAV and places that clip at frames 48000 through 53999. The receive report identifies both embedded files and the silence between clips. Keep the OSTFP for the original device, settings and editable tracks.

```sh
python examples/sdk/receive-two-region-dawproject.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav \
  --receipt-sha256 SHA256 --asset-id optional-audio --region-id external-region \
  --output two-region.dawproject
```

Use the browser option with a local Chromium executable to check the saved ZIP in two fresh Web Audio offline renders. Use the renders option with a pair of mono PCM16 WAVs exported from frame zero to check a receiving application's saved and reopened sessions. The latter comparison reports the first differing frame and the clip or silence interval that contains it.

To review a previously exported DAWproject, pass its path with `--verify-project` and provide the current OSTFP, pinned receipt and authorized external WAV. The receiver derives the expected interchange ZIP again and compares its bytes before opening a browser or assessing any supplied render. A mismatch reports `SDK.STALE_ARTIFACT` at `/receivingProject` with both digests. This check covers the exact exported interchange ZIP. Use the host capture procedure below to compare a DAW's native session and rendered audio.

```sh
python examples/sdk/receive-two-region-dawproject.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav \
  --receipt-sha256 SHA256 --asset-id optional-audio --region-id external-region \
  --verify-project two-region.dawproject --browser PATH_TO_CHROMIUM
```

On Windows x64, Transit 0.7.6 opened the DAWproject directly, moved the external clip, undid the move, and reopened its native session in a fresh process. REAPER 7.86 received the two embedded WAVs and their placements through a local placement adapter. Both DAWs rendered 54128 frames at 48 kHz before and after reopening. Each DAW's two renders were identical at its capture precision. The replay verifies the saved clip boundaries, both media copies and the 6000 silent frames between clips.

```sh
python examples/sdk/check-two-region-native.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav TRANSIT_CAPTURE \
  --receipt-sha256 SHA256 --reaper REAPER_CAPTURE
```

For Transit, retain the native initial and reopened saves under native, beside their relative media. The capture root holds host metadata, four timeline observations and two stereo Float32 WAVs. For REAPER, retain the saved and reopened RPP files, their referenced media and two stereo PCM24 WAVs. Use frame-zero renders at 48 kHz with dither disabled. The native device stays in the original OSTFP.

For a subsequent replay, save the verified native capture report and retain its SHA-256 with the host's review. Supply `--reviewed-native-report` and `--reviewed-native-report-sha256` to check that report against the current OSTFP and handoff receipt before reading the captured DAW files. The checker then compares the saved and reopened project, media and render identities against the review. A stale review returns `SDK.STALE_ARTIFACT` and leaves any retained output in place. The adoption matrix applies the same check when replaying its saved report.

Before launching a receiving host, run the checker with `--assess-only` and the current archive, receipt, scan and authorized WAV. A ready result includes the pinned review, current archive and derived DAWproject hashes. The host still checks its native session's clips and media before rendering.

Add `--host-slot primary` or `--host-slot secondary` together with `--host-executable PATH` to check the local host executable against the selected record before launch. The primary slot points to the Transit record and the secondary slot points to the REAPER record in this sample. The checker hashes the executable without running it. A missing file produces `SDK.UNRESOLVED_RESOURCE` and changed bytes produce `SDK.STALE_ARTIFACT`.

Include the retained launch evidence with `--native-launch-evidence` when staging the acceptance ZIP. The extracted bundle checks the OSTFP, receipt and native review identities before accepting the launch, then compares the saved and reopened projects, both 54,128-frame stereo Float32 renders and the exact silence between clips. It also reproduces `SDK.STALE_ARTIFACT` for a repacked OSTFP with equivalent export and PCM bytes and checks that both WAVs retain their hashes. The recorded renders came from Transit on Windows x64 using its null audio device. Detached replay runs without a DAW or audio device.

For a receiving application that exports unity stereo PCM16 at 48 kHz, pass the two WAVs to `receive-two-region-dawproject.py` with `--stereo-renders`. It checks both channels against the original placement and reports the first differing frame and channels. Silence may extend past the last clip.

In a separate Windows x64 test, LMMS bundled both verified WAVs as native sample tracks. Its native project used relative media references and produced identical 96,000-frame stereo PCM from the unbundled project, the reopened bundle and the relocated bundle. All three silence intervals matched. Both clips differed from the reference at their expected frame positions. The best alignment of each clip's interior was one frame late, with a maximum difference of one PCM16 unit after alignment. The strict placement check still refused these exports.

Stage an independent recording with `--independent-receiver-evidence` alongside the launch inputs. The acceptance ZIP includes the native project with its relative media, the three WAVs and the strict comparison report. Replay checks the media against the OSTFP-derived export and recalculates both the cross-render equality and the placement refusal without launching the receiver.

With the Package C consumer and the native launch fixture, `--live-package-c` also compares external asset decisions with the Python receiving example. An omitted optional WAV leaves its separate region unresolved while the retained render stays usable. Supplying the reviewed WAV resolves that region. A changed WAV is refused at the Manifest digest pointer. A repacked archive can pass the asset checks while requiring a fresh review of its archive identity.

Use `--instrument-pressure-evidence` to include the retained instrument device matrix. Replay verifies the authorized preset, same-pitch note gates, first-voice pressure, the unchanged second voice and the digital PCM of three observed routes. The isolated-instance gain route must match the native pressure route within tolerance. The missing-delivery control must retain its measured PCM difference. The native project contains the pressure event. Replay uses the recorded Windows digital captures.

Use `--vst3-native-id-evidence` to include the observed same-instance VST3 route. Replay checks both note lifetimes, Volume on ID 17, the unchanged second note, and the recorded process and endpoint PCM after native project reopen. The fixture sends IDs 17 and 23 through a host-clock adapter. A different reported byte length cannot make the same executable digest count as a different host.

```sh
python examples/sdk/check-two-region-native.py PROJECT.ostfp RECEIPT.json SCAN.json EXTERNAL.wav \
  --receipt-sha256 RECEIPT_SHA256 --reviewed-native-report NATIVE_REVIEW.json \
  --reviewed-native-report-sha256 NATIVE_REVIEW_SHA256 --assess-only
```

On Windows x64, a driver used this check before opening the saved and reopened Transit projects in separate processes. Both offline renders on the null audio device matched 54,128 stereo Float32 frames. A repacked OSTFP that produced the same DAWproject and PCM was refused before a third launch. The previously rendered WAV kept the same hash.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --two-region-native-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

##### Verify the installed CLAP gain separately from the retained render

The optional restored-gain capture exercises the same two regions with the saved CLAP gain installed in REAPER. The replay reads the effect ID, enabled state and state bytes from both native saves. It reconstructs the first clip from the original dry WAV at a linear gain of 0.75 and checks the external clip at unity. Both native renders must match the resulting stereo PCM24 reference, including the silent gap. The retained gain, filter and delay WAV has its own separate comparison.

To replay this capture directly, add the restored-gain option to the native checker and supply the directory with the installed-effect scan, host metadata, saved and reopened RPP and WAV files, and referenced media. The adoption matrix includes this check when its capture directory contains a restored-gain folder with relative media paths.

```sh
python examples/sdk/check-two-region-native.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav TRANSIT_CAPTURE \
  --receipt-sha256 SHA256 --reaper REAPER_CAPTURE --restored-gain RESTORED_GAIN_CAPTURE
```

###### Verify the restored gain during playback

Place the callback receipt and both traces in a callbacks subfolder of the restored-gain capture. The replay binds them to the same reopened project and CLAP state, reads the reported project frame for every playing block, and compares the insertion output against the original WAV scaled by 0.75. It checks silence outside that clip and compares each callback duration with its own frame period. On Windows x64, REAPER's dummy audio device delivered matching PCM at both 256 and 1024 frames per callback. The record covers the effect insertion. The master output, callback allocations and blocking I/O have separate evidence requirements.

The callbacks folder contains host.json and the subfolders 256 and 1024. Each subfolder contains the original trace as trace.json and its stereo Float32 samples as callback.f32le. The adoption matrix retains and replays these inputs with the offline state verification.

The optional Windows gain fixture records resource activity during reopened playback. Build the CLAP examples with a shared MSVC Debug CRT, `PORTABLE_DSP_CLAP_NOTE_TRACE=ON` and `PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY=ON`. Set `OSTF_CLAP_CALLBACK_ACTIVITY_MODULE` to the loaded fixture binary, enable timing and PCM tracing, and run one observed gain instance. The fixture calibrates allocation, free and synchronous read detection before processing. Older traces still replay without resource figures.

The report counts Debug CRT allocations and frees on the callback thread and I/O counter increments across the host process during each measured callback. Other host threads can contribute to the I/O counts. The report leaves blocking waits, hardware scheduling, and allocations outside the Debug CRT unmeasured.

Set `OSTF_CLAP_CALLBACK_QPC_SPANS=1` to record Windows QPC bounds and thread IDs for the same playing callbacks. The instrumented plug-in performs a synchronous read and a short wait before processing and records their QPC intervals on the activation thread. An independent system trace must include both controls and cover the playback interval without lost events. The checker accepts normalized Windows QPC spans and reports the affected project frames. It does not collect or decode ETW itself.

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py gain-replay.json external-qpc.json --gain-block-frames 256
```

###### Correlate independent observations with a recorded playback callback

Pass the recorded CLAP callback JSON and its stereo Float32 PCM with a normalized external Windows event trace. The replay uses the actual callback frame spans, including changes in block size. It checks the QPC frequency, process, thread, continuous coverage, event loss and both calibration controls before attributing file I/O or waits.

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json --playback-pcm CALLBACK.f32
```

An independent Wait Chain Traversal sampler can be built with MSVC and Advapi32. Give it the process ID of the dedicated test host and a duration in milliseconds. The replay attributes a state only when the entire sampling query fits within a recorded callback on the same thread. Use the external events mode to check continuous event coverage.

Pass `THREAD_ID` after the process ID and duration to sample only the callback thread identified in that same running host. The observer checks thread ownership and liveness. Replay checks `targetThreadId` against the selected callbacks and refuses sample rows from a different thread. The native control below creates a real blocked thread in a dedicated process and checks both observer modes.

```text
cl /std:c++17 /EHsc examples/sdk/tools-editing/windows_callback_wct.cpp /Fe:callback-wct.exe advapi32.lib
python examples/sdk/tools-editing/check_windows_callback_wct.py callback-wct.exe
callback-wct.exe PROCESS_ID DURATION_MS THREAD_ID
callback-wct.exe PROCESS_ID 1850
```

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py callback.json samples.json --playback-pcm callback.f32 --wait-samples
```

In the Windows x64 acceptance run, the external sampler calibrated a blocked mutex and returned 44 queries across the host process. None fit wholly inside the 89 recorded playback callbacks. The replay reports no attributed samples and keeps real-time qualification pending. Windows Performance Recorder denied kernel profiling for that account; the run contains no independent kernel events. [Independent sampling fixture](../../../../examples/sdk/fixtures/retained-preset-independent-wct.zip)

The sampled report groups unattributed queries in `unattributedByReason`. `other-thread` means the thread has no selected callbacks. For callback threads, `outside-playback` means the query was wholly outside the selected time range, `crosses-callback-boundary` means it overlapped a callback without fitting inside it, and `between-callbacks` means it missed every callback on that thread within the selected range. Replaying the retained fixture gives 43 other-thread queries and one query outside playback. The original wait status and real-time requirement are unchanged.

###### Compare restored gain across two native hosts

Pass a second host's native saves, separate offline WAV exports and continuous playback traces with `--restored-gain-peer`. Place these files in `restored-gain-peer/` when running the adoption matrix. Use one playback process per phase and perform the offline export separately so its callbacks cannot be mistaken for playback. The checker binds both hosts to the same gain binary and saved state. It verifies project routing and media paths, compares the effect insertion with the reference host sample for sample, and checks the offline master against both placed regions.

The Transit playback ran at 48 kHz in 480-frame blocks using the host-reported hardware device. Both phases matched the reference insertion PCM, and their offline masters matched each other. The reopened run recorded two increments in the host process's other-I/O counter. The source of those operations and blocking waits remain unverified. Physical output and master playback were outside this capture.

###### Compare sustained playback with the Windows process mix

The optional master-loopback capture reopens the verified peer project. WASAPI records its process mix while a separate trace records the gain insertion. Run the polling and event-driven captures separately. Preserve the capture receipt and the original per-mode CLAP trace, Float32 samples, packet clock and process-mix samples in the peer's master-loopback directory. The replay checks that each probe and plug-in trace identify the same process and clock. It aligns the first audible frame, then compares the full 216,000-frame window using packet timestamps, including the two clips and all silence between and after them.

On Windows x64, Transit matched every frame in both captures. Both modes recorded 680 packets with no discontinuity or timestamp-error flags, and the packet timestamps covered the full comparison window without gaps. The insertion remained sample-exact and stayed within its measured callback periods. This evidence covers the Windows process mix. Physical output and the source of process-level I/O activity remain unverified.

###### Diagnose shared-endpoint differences with the same PCM

An independent native player sends the exact Float32 offline master to Windows. Capture the player's process mix and the shared endpoint in separate runs, then compare the endpoint with the DAW's separate isolated capture. The optional endpoint-diagnostics directory under master-loopback holds these three recordings and their receipts. The replay first requires the independent process mix to match the offline master. It then reports endpoint waveform agreement, endpoint and session levels, device positions and QPC continuity independently.

```text
Player: portable_dsp_c_wasapi --sample-rate 48000 --play-reference-pcm MASTER.f32le START_FILE --blocks 520
Process observer: portable_dsp_c_wasapi --capture-process PLAYER_PID capture.f32le 48000 --packet-clock --event-wait --announce-ready
Endpoint observer: portable_dsp_c_wasapi --capture-isolated-endpoint PLAYER_PID capture.f32le 48000
```

In the Windows x64 record, the two endpoint signals had identical active PCM. Both reflected the measured endpoint master level of approximately −21.61 dB with unity session gain. After applying the measured scalar, the maximum sample error was 3.42e-9 full scale. Device positions were continuous during the active signal in both runs, but the strict packet timestamp mapping found overlapping frames. Exact endpoint reproduction and physical output remain unverified.

###### Replay with installed SDK packages

Use a consumer directory containing the replay scripts and fixtures, with no SDK source tree. Install both SDK packages and their dependencies in isolated locations, then pass the installation paths to the verifier. The capability and offline graphs can also be replayed in this directory with the packaged TypeScript and Python SDKs.

```sh
python -B examples/sdk/check-sdk-adoption.py evidence --verify --npm NODE_INSTALL/node_modules/ostf-sdk-development --python-site PYTHON_INSTALL
```

The three missing-member fixtures preserve the archive bytes and return SDK.INVALID_MANIFEST. Preview remains blocked. An earlier local TypeScript package returned a generic cause. The current TypeScript and Python packages agree on the missing path, JSON Pointer and affected asset ID. The diagnostic comparison records the package inputs and fixture identities separately from the public release.

###### Replay the detached adoption bundle

The adoption ZIP contains the verified SDK archives with their offline dependencies, the reference Tools and hosts, and the retained evidence. Extract the ZIP into a clean directory. The bundled command checks the file hashes, installs the SDKs temporarily and runs the capability and DSP fixtures, the retained Tools transactions and the saved cross-host audio comparisons. Add the live-tools option to run both reference hosts again. From the repository, use the packaging command to build the ZIP from a completed isolated replay directory.

```sh
python -B examples/sdk/replay-adoption-bundle.py
python -B examples/sdk/replay-adoption-bundle.py --live-tools
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip
```

To include the retained VST3 transport and master recordings, pass the relocated matrix directory that contains both successful host-seek checks. The bundle includes their reports, recorded host data and the Python replayers. On another machine, the same bundle command independently checks the note, waveform and packet observations from the saved files.

```sh
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip --host-seek-evidence HOST_SEEK_MATRIX
```

To include the 44.1 kHz stereo processor pair, place the generated fixture in `fixture/`, the recorded identities in `hosts.json`, and each trace and its sibling PCM in `first/` or `peer/`. Use `callback.json` as the trace filename. The host record identifies each host build, saved project, trace and playback mode, plus the shared CLAP module. Run the matrix with the installed Python and npm SDKs, then include its verified pair in the ZIP.

```sh
python -B examples/sdk/check-sdk-adoption.py STEREO_MATRIX \
  --python-site PYTHON_SITE --npm NPM_PACKAGE --clap-stereo-processor-host-pair HOST_PAIR
python -B examples/sdk/check-sdk-adoption.py STEREO_MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip \
  --stereo-sidechain-evidence STEREO_MATRIX
```

When the ZIP includes this evidence, the regular bundle replay checks the two captured processor windows and runs the saved graph through both bundled SDKs. It retains the Windows audio-device and software-output modes in the host record.

To include the Windows x64 Package C ABI preview, stage the installed DLL, independent C consumer, import library and header with the shared OSTFP handoff fixtures and third-party notices. The bundle verifies their hashes by default. Run the native consumer explicitly on Windows x64 to compare the five external asset cases and the optional and duplicate-asset controls.

```sh
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip --package-c-evidence PACKAGE_C_STAGE
python -B examples/sdk/replay-adoption-bundle.py --live-package-c
```

The native reader CI also builds the independent C consumer against a relocated installed package on Windows, Linux and macOS. It runs the same five external asset cases and two controls on each runner. The matrix compares fixture SHA-256 identities and retains the ABI revision, platform, architecture and consumer identity from each run.

To check the transition from asset recovery to edit review, pass that installed consumer to the Python reference test from the repository root.

```sh
python -B examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_CHECK_OSTFP_PACKAGE_C
```

The test creates a temporary copy of the demo score package with a required preset. Missing and mismatched inputs must agree on the diagnostic code, target, pointer and cause. A verified preset makes reading ready, while dependency review still gates editing. No Tool request or Undo entry is created, and the archive bytes stay intact. The native reader matrix compares these results across all three operating systems.

With a JavaScript reference executable supplied, the combined native acceptance test also opens the original OSTFP in JavaScript, repeats the required-asset checks and compares the saved WAV with the Python export byte for byte. Existing version 1 handoff reports that lack the declared version pair still receive the original identity and decision checks. A report that records the pair must match it.

Use the same command with the exported handoff fixture and the reviewed SHA-256 of its report to test retained preview after preset recovery. The C consumer and Python host compare missing, mismatched and verified preset findings for the same archive. The preview must be refused for unresolved inputs. After verification, the selected WAV must match its reviewed digest. A stale receipt must leave an existing WAV intact. The JavaScript replay checks the same handoff fixture independently.

```sh
python -B examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_CHECK_OSTFP_PACKAGE_C --retained-handoff HANDOFF_DIR --handoff-report-sha256 REPORT_SHA256
node examples/sdk/check-ostfp-handoff.mjs HANDOFF_DIR
```

To export after recovery, pass the exact archive SHA-256 from the previous assessment as the expected archive digest. The receiver checks it before opening any host-supplied asset. A changed ZIP or a withdrawn required preset blocks export and preserves the previous WAV.

```sh
python -B examples/sdk/ostfp_handoff_preview.py SONG.ostfp RECEIPT.json NEW.wav --channel source --start-tick 0 --duration-ticks 960 --receipt-sha256 RECEIPT_SHA256 --expected-archive-sha256 ARCHIVE_SHA256 --external-preset PRESET.bin
```

With the portable replay fixtures, the native reader matrix checks a linear automation project before withdrawal, after withdrawal and after restoring the same preset. Package C reports that the archive is ready for operation-specific checks once the asset is verified. The script hosts perform the offline check, and the new export after recovery must match the original 30,000-frame WAV byte for byte.

For a reviewed direct Note velocity edit, preview the exact Core output and retain its identity along with the original archive identity. After the host approves the scope and the preview, pass the authorized external bytes and the reviewed Score identity to the edition writer.

```ts
const staged = await writeOstfpNoteVelocities(archive, archiveIdentity, limits, target, selection, changes, {
  candidate: true, externalAssets: assets, reviewedScore,
});
```

```python
staged = write_ostfp_note_velocities(
    archive, archive_identity, limits, track_id=track_id, clip_id=clip_id, selected_note_ids=selection,
    changes=changes, candidate=True, external_assets=assets, reviewed_score=reviewed_score,
)
```

The caller supplies every declared external asset for this path. The writer verifies the archive, assets and resulting Score, then returns staged bytes for the host's save transaction. External references and untouched member bytes are retained. Routing-only Production references are rebound, and opaque Manifest fields or companions that require further review are refused. The reference host's default pre-proposal review remains in effect.

Both reference hosts offer a two-step transaction. Set the mode to preview in the first selection file. The host records the preview Score and its SHA-256 without writing a checkpoint. After reviewing the Score, reuse the selection with mode preview-apply and supply the approved hash and proposal file. Use separate, existing output directories for the two commands.

```sh
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp PREVIEW.json PREVIEW_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp APPLY.json APPLY_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies --reviewed-score-sha256 SCORE_HASH --reviewed-proposal PREVIEW_OUTPUT/proposal.json
```

```sh
node examples/sdk/tools-editing/host.mjs SONG.ostfp PREVIEW.json PREVIEW_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies
node examples/sdk/tools-editing/host.mjs SONG.ostfp APPLY.json APPLY_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies --reviewed-score-sha256 SCORE_HASH --reviewed-proposal PREVIEW_OUTPUT/proposal.json
```

The apply command uses the retained proposal and matches the resulting Score to the approved hash. The Python host guards Save and Undo with the SQLite revision. The JavaScript host compares the exact working file under its exclusive staging file before replacing it. Use one writer protocol for that file and a DAW's own revision transaction to integrate its project. The acceptance test exchanges proposals between the hosts, compares saved OSTFP bytes, reopens the Score and executes Undo. A changed preview or competing save leaves the newer state in place. [Acceptance test](../../../../examples/sdk/tools-editing/test_preflight_project_edit.py)

A Windows x64 DAW test used the recovered Python host output to apply the approved velocity to a native MIDI take. Preview left the take unchanged. Applying the edit changed the selected note's velocity and preserved the other notes. MIDI bytes from the saved edited project matched after reopening. Native Undo restored the original MIDI bytes, and the restored project also matched after reopening. The fixture refused a stale native Undo after a competing edit. The SQLite OSTFP transaction and the native MIDI edit were verified independently through a local bridge.

For candidate distribution verification, run the bundle from an extracted copy on Linux with the original ZIP and the candidate's `verification.json`. The command compares the exact archive against the extracted files and binds the replay to the candidate's npm and Python package digests. An installed package with the same version and different bytes is refused.

```sh
python -B examples/sdk/replay-adoption-bundle.py --bind-distribution ACCEPTANCE_ZIP VERIFICATION_JSON > bundle-replay.json
```

Append `--adoption-bundle ACCEPTANCE_ZIP bundle-replay.json` after the edition arguments of `verify_sdk_distribution_matrix.mjs` to retain the bound result alongside the edition replay. This optional verification requires both host-seek comparisons from the saved evidence, plus the regular detached capability, offline DSP and retained Tools replay. The edition build checks that the source ZIP contains the replayers, packager and their inputs.

###### Replay a detached Portable DSP installation

The Portable DSP acceptance ZIP contains the platform-specific installation, C header, CMake metadata, consumer sample and the same graph fixtures used by the SDK checks. Its replay loads the included library, checks the ABI and exports, and compares the gain, filter, delay and sidechain PCM at 44.1 and 48 kHz. The CMake consumer can also build refusal controls for old and new ABI versions, a missing capability, a missing export and duplicate capability IDs. These are offline checks and load-time preflight checks.

```sh
# Run from the extracted Portable DSP acceptance ZIP.
python -B examples/sdk/replay-portable-dsp-acceptance.py
# Build the ZIP from an installed prefix, from the repository.
python -B tools/package_portable_dsp_acceptance.py INSTALL_PREFIX INSTALLED_LIBRARY Portable-DSP-C-ABI-Acceptance.zip
# Replay the ZIP from a fresh extraction, including both CMake consumer checks.
python -B tools/verify_portable_dsp_acceptance.py Portable-DSP-C-ABI-Acceptance.zip
```

The detached C ABI acceptance bundle also includes the compressor timing test. With its installed shared library, the test checks stereo output at 44.1, 48 and 96 kHz. The host converts the 10 ms attack and 20 ms release to integer frames at each rate and sends the curve change at 20 ms. One block and uneven blocks must produce identical Float32 bytes at each rate. An analytic envelope checks every frame. This is a prepared offline C ABI test.

```sh
python -B consumer/test_portable_dsp_compressor.py INSTALLED_LIBRARY
```

The CLAP sidechain preview has zero attack and a 50 ms release. This reference-host check schedules a threshold change at 20 ms and removes the detector input at 30 ms. At 44.1, 48 and 96 kHz it compares a single callback with uneven callbacks and verifies every stereo frame against an analytic envelope. A separate Windows Debug command measures heap and I/O activity in the callback with positive controls.

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_timing.py CLAP_HOST SIDECHAIN_MODULE
CLAP_HOST SIDECHAIN_MODULE --sidechain-process-check 48000 256
```

To reproduce the independent host check, import the generated stereo program and mono detector WAVs from project frame zero at 48 kHz. Route the detector to the sidechain input only. Set ratio 3:1 and a hold-style threshold step from -12 to -24 dBFS at frame 10560. Enable OSTF_CLAP_CALLBACK_TIMING, OSTF_CLAP_CALLBACK_PCM and OSTF_CLAP_PARAMETER_TRACE with OSTF_CLAP_NOTE_TRACE_DIR set. Play through frame 14400, reopen the saved session in another process and capture again. The verifier reads the host transport and parameter event and checks the resulting Float32 PCM against the analytic release after detector silence at frame 11040.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare FIXTURE_DIRECTORY
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace FIRST_TRACE.json --reopened REOPENED_TRACE.json
```

Use --rate 44100 or --rate 96000 when preparing and verifying an alternate-rate fixture. Keep the same times in seconds. The comparison runs from 150 to 300 ms, the threshold changes at 220 ms and the detector falls silent at 230 ms. For an offline render from frame zero, pass --rendered-wav with the stereo Float32 WAV to compare that window byte for byte with the callback. The tool requires the measured callback rate and rejects a trace at a different rate.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare FIXTURE_44100 --rate 44100
python -B examples/sdk/check-clap-sidechain-automation-capture.py --rate 44100 --trace RENDER_TRACE.json --reopened REOPENED_RENDER_TRACE.json --rendered-wav RENDER.wav
```

Use --peer-trace to compare a second receiver at the same observed rate. The threshold values delivered to CLAP must be in dBFS. For a host that uses normalized controls, check the mapped value at the plug-in. At 96 kHz the two measured offline hosts used blocks of 144 and 1024 frames and delivered the step at project frame 21120. The 14,400-frame stereo windows matched byte for byte. A separate silent-device playback in the second host used 512-frame blocks and matched the same PCM.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --rate 96000 --trace FIRST_HOST.json --reopened REOPENED_TRACE.json --peer-trace SECOND_HOST.json
```

Use --cycles 8 with --rate 48000 to exercise eight seconds of continuous playback. Repeat the threshold step 220 ms after each second boundary and restore -12 dBFS at the next boundary. The generated detector falls silent 230 ms after each boundary. Compare the complete callback interval from project frame zero, including the release and the next attack. The report lists event offsets, maximum measured callback duration, and the number of measured callbacks longer than their block period.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare SUSTAINED_FIXTURE --rate 48000 --cycles 8
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace FIRST_TRACE.json --reopened REOPENED_TRACE.json --rate 48000 --cycles 8
```

Supply --wait-samples with an independently captured Windows wait-chain JSON from the same run. The verifier uses the same selected PCM callbacks, matches process and QPC frequency, and attributes only samples wholly contained in a callback on its recorded thread. If the PCM recording reaches its limit after playback stopped, the complete playing interval can still be checked. A gap or a partial playing callback causes refusal.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --wait-samples WINDOWS_WAIT_SAMPLES.json
```

For event-based verification of the same playback, pass --kernel-events with normalized Windows kernel scheduler wait and file-read events. The verifier requires both positive controls, full coverage of every selected callback thread and zero recorded event loss. It reports affected project frames and the SHA-256 of the event input. The observed event scope does not qualify general real-time execution.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --kernel-events NORMALIZED_KERNEL.json
```

For a fresh recording, pass --raw-kernel with the JSON emitted by record_windows_kernel_playback.py. The verifier derives the selection from the process and time bounds of that recording and the callback and control threads. Use --observe-thread for a proven background thread in the same process. The raw input hash is retained. Starting a kernel recording requires a Windows account authorized to collect WPR system events.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --raw-kernel RAW_KERNEL.json
```

In two Windows x64 silent-device runs, 750 callbacks per run were within their block periods and all 384,000 stereo PCM frames matched after reopening. The Debug CRT observed zero allocations and frees on the callback thread. The host process recorded 19 and 45 other I/O operations during the measured spans. Those counters cover the whole process. Thread attribution and blocking require separate measurement.

Replay the retained 96 kHz measurements from the capture ZIP. It contains five callback recordings and four Float32 mixdowns. The command checks the independently supplied archive digest, event positions and exact PCM windows. The receipt records the identities of the original host builds, plug-in and projects. Replay uses the observations included in the ZIP.

```sh
python -B examples/sdk/replay-clap-sidechain-automation-bundle.py examples/sdk/fixtures/clap-sidechain-automation-captures.zip --expected-sha256 973a44bc2821b0f0e0c1afb248221f06721d2b6db5fc56976a987314b44a995f
```

[Capture ZIP](../../../../examples/sdk/fixtures/clap-sidechain-automation-captures.zip)

The independent Windows host delivered the step at callback offset 48 of a 144-frame block before and after reopening. The compared 7200 stereo frames matched byte for byte. The reopened capture observed zero Debug CRT allocations or frees on the callback thread and zero process I/O operations during the measured DSP spans. Trace collection, kernel waits and longer playback runs require separate observations.

The SDK distribution workflow builds and checks this ZIP independently on Linux, macOS and Windows. Each successful job uploads the ZIP and reports its SHA-256, selected runtime inventory and CTest results. The receipt covers the relocated C ABI installation, offline PCM and refusal controls. Real-time host evidence is recorded separately.

The comparison job requires receipts from all three operating systems for the same checkout. It checks that their archives match the replay receipts and that the fixture hash, public C symbol names, capability IDs, ABI revision, offline PCM and refusal results agree. Each platform retains its own architecture and library hash.

The separate Windows reference host also exercises dense gain changes with a shared Debug CRT. At 48 kHz it checked 30,000 frames at each of the 256- and 480-frame block sizes. The allocation and read controls registered activity, and the measured processing windows registered zero Debug CRT allocations, frees and process I/O counter increments.

```sh
portable_dsp_clap_test portable_dsp_gain_clap.clap --gain-dense-process-check 48000 256
portable_dsp_clap_test portable_dsp_gain_clap.clap --gain-dense-process-check 48000 480
```

#### Export a retained window placed later in the score

The offset fixture places the alternative at Source Tick 240 and preserves the tempo change at Tick 480. It uses distinct nonzero frame offsets in the dry and retained assets. The receiver reads the saved region windows before rendering and compares the captured output against the retained region only. A whole-member export keeps the original WAV bytes. A cropped export writes a new PCM16 WAV with the selected samples, leaving the OSTFP member unchanged.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-offset-replay.ostfp artifacts/handoff-replay/portable-offset-replay-report.json artifacts/handoff-replay/offset.wav --channel source --start-tick 240 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/offset.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/offset.wav artifacts/handoff-replay/offset.json artifacts/handoff-replay/portable-offset-replay.ostfp
```

#### Check the retained waveform with an independent Windows media reader

The optional Windows probe reads the exported WAV through the Media Foundation Source Reader. It requires native mono 48 kHz PCM16, disables format converters and returns the PCM from media time zero through end of stream. The acceptance runner checks the supplied WAV against its bound OSTFP alternative, compares the OS reader's PCM to the expected bytes and records the written Tick boundaries, retained frame range and latency-aligned raw graph range. This measures offline file decoding without opening an audio device. [Media Foundation Source Reader](https://learn.microsoft.com/en-us/windows/win32/medfound/processing-media-data-with-the-source-reader)

```bat
cl /nologo /std:c++17 /EHsc /W4 /WX /O2 examples\sdk\windows-media-foundation-wav.cpp /Foartifacts\media-reader.obj /Feartifacts\media-reader.exe mfplat.lib mfreadwrite.lib mfuuid.lib ole32.lib
python examples/sdk/check-retained-wav-native-reader.py artifacts/media-reader.exe artifacts/handoff-replay/portable-tempo-replay.ostfp artifacts/handoff-replay/portable-tempo-replay-report.json artifacts/handoff-replay/tempo.wav artifacts/tempo-media-observation
```

For a required receipt companion, pass --expected-archive-sha256 and --receipt-sha256 to the native reader check. The reference host checks the companion and intended audio before passing the verified WAV to the native decoder. The reader observation records the reviewed companion identity. A receiving capture must identify the same companion in its DAWproject export report, even when the PCM matches.

A retained render whose saved Production audio regions are all muted offers no preview candidate, including when they belong to an inactive Comp. An unmuted active Comp can remain a candidate that needs additional checks. Package C, Python and JavaScript agree on the tested cases. Full Take Group selection still belongs to the edition reader.

Package C ABI 1 can include retainedAudioCandidates in its opening report when the bounded reader can identify all alternatives in the verified Production Session and Portable DSP documents. The entries identify the alternative, device, graph, bound audio asset and saved Region IDs. Saved Region IDs include the materialized output of the saved active Comp when Take Group membership and mute flags agree. Unresolved membership or an unknown profile can leave the field absent. Comp segment timing and Visit overrides require edition-level checks. The operation status continues to govern whether preview can proceed.

Opening preflight can explain why saved Take Group membership prevents a retained candidate list. A repeated reference reports conflicting-region, and a missing referenced Region reports missing-region. A missing saved active Comp reports missing-active-comp. A channel that cannot own the group reports invalid-take-group-channel. The finding names the verified Production member, the reference's JSON Pointer and the Region or Take Group ID. Full edition reading and rendering keep their own checks.

A repeated Region reference, a Region on another channel, or a mute flag that contradicts the saved selection reports conflicting-region. The finding points to the saved reference or to the Region's mute flag.

A retained-render Region with a missing or non-boolean mute flag yields SDK.INVALID_MANIFEST at that Production Region's mute field. C, Python and JavaScript report the same member, field and Region ID. Edition reading, editing, preview and rendering are blocked. The verified Score overview and exact archive remain available.

On Windows, the Python reference host stages a new OSTFP on the destination volume and publishes it with a rename that refuses an existing file. The JavaScript handoff example can use its explicitly selected Python reader to publish a WAV the same way. Both paths work on exFAT. JavaScript launched without a Python reader uses a hard link.

#### Hand the retained region to a DAWproject timeline

A separate Windows x64 run opened this export directly in Transit 0.7.6 with null audio. The clip moved from frames [12000, 42000) to [0, 30000), Undo restored its original placement, and a fresh process reopened the saved project. At 48 kHz the saved mono media matched the reference PCM exactly. The stereo bounce differed by at most 1.12e-8 per channel after the expected -3 dB gain.

The current export with a required receipt was compared with the DAWproject used in two archived Windows receiving-host captures. The WAV, arrangement and routing matched after removing only the Application version attribute. The original captures were replayed and still match at frames 12000 through 42000 at 48 kHz.

For an OSTFP with the required reference receipt companion, pass both --expected-archive-sha256 and --receipt-sha256 to the DAWproject preview and export. The review locates the companion and records that its document remains in the source OSTFP. The checked DAWproject carries the same audio member and absolute frame range.

The example writes one checked retained-audio clip to a DAWproject ZIP. It places the clip in seconds at the exact Source Tick-derived frame and embeds the already verified PCM16 WAV. The source OSTFP is kept separately. The export report lists the omitted muted source route, native devices and presets, and Score and tempo map. The projected clip uses its absolute audio placement across the tempo change.

```sh
python examples/sdk/export-retained-dawproject.py artifacts/handoff-replay/portable-offset-replay.ostfp artifacts/handoff-replay/portable-offset-replay-report.json artifacts/retained-offset.dawproject
```

The offset fixture with a required preset uses the same timing. Supply the authorized preset and the trusted receipt hash. Missing or mismatched preset bytes stop the export. The report identifies the checked preset, and the DAWproject contains only the retained clip and its WAV. A second export to the same path preserves the existing file.

The required-preset linear gain fixture can use the same export and receiving checks. The exporter verifies the PCM after applying the saved automation, then records the baked lane ID and the omission of editable source automation. Keep the OSTFP to recover the original lane and preset reference. The native reader and the receiving verifier check the baked lane identity alongside the preset.

Review the conversion before saving. The preview identifies the destination clip and its audio, the source properties that stay in OSTFP, and any automation already applied to the rendered audio. It reports each loss with a member path and JSON Pointer. Pass the reported review digest when exporting to reject changes to the reviewed inputs or output. Save the preview as conversion-review.json to verify it again with the receiving evidence.

```sh
python examples/sdk/export-retained-dawproject.py SOURCE.ostfp RECEIPT.json --external-preset PRESET --preview > conversion-review.json
python examples/sdk/export-retained-dawproject.py SOURCE.ostfp RECEIPT.json OUTPUT.dawproject --external-preset PRESET --review-sha256 REVIEW_SHA256
```

```sh
python examples/sdk/export-retained-dawproject.py artifacts/handoff-replay/portable-offset-required-preset.ostfp artifacts/handoff-replay/portable-offset-required-preset-report.json artifacts/required-offset.dawproject --external-preset artifacts/handoff-replay/external-preset.bin --receipt-sha256 EXPECTED_RECEIPT_SHA256
```

For a receiving DAW test, supply the required preset to the native WAV reader check as well. Pass the DAWproject export report to the receiving checker. It compares the original OSTFP, handoff receipt, WAV, PCM and preset identities, so a different OSTFP producing the same audible clip cannot supply the source observation for this capture.

```sh
python examples/sdk/check-retained-wav-native-reader.py READER REQUIRED_OSTFP HANDOFF_RECEIPT WAV SOURCE_OBSERVATION_DIR --external-preset PRESET
python examples/sdk/check-retained-dawproject-capture.py DAWPROJECT TIMELINE_JSON SOURCE_OBSERVATION_DIR/report.json SAVED_PROJECT EXPORT_WAV --export-start-frame 0 --host-build HOST --receiving-timeline RECEIVING_TIMELINE --handoff-report DAWPROJECT_EXPORT_REPORT --float-render-gain-db -3 --float-render-channel left
```

To replay the direct import exercise offline, arrange the local evidence using the names below. The source reader describes the WAV before import. The receiving timeline records import, move, Undo and reopen. The saved media is the mono Float32 file copied by the host, and the reopened WAV is the stereo Float32 mixdown from frame zero with a declared −3 dB gain per channel. The checker regenerates the DAWproject and verifies these saved observations without launching a host.

For a different recording layout, supply an audio profile. The list of gains specifies the expected gain of each Float32 output channel before comparison. Use an empty list with PCM16 mixdown to require exact mono PCM. The original DAWproject digest still identifies what the host opened if the old track binding needs normalization during replay.

```json
{"mediaEncoding":"pcm16","mixdownEncoding":"float32","gainsDb":[-3]}
```

```text
source.ostfp              preset.bin
receipt.json              handoff.dawproject
export.json               project-timeline.json
source-reader.json        receiving-timeline.json
saved.project             saved-media.wav
reopened.wav              audio-profile.json (optional)
```

```sh
python examples/sdk/check-retained-dawproject-evidence.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --retained-dawproject-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

To replay receiving evidence directly from a reviewed OSTFP, pass both --expected-archive-sha256 and --receipt-sha256 with the previously checked digests. The verifier regenerates the DAWproject from the source and compares the saved host media, Undo and reopen observations, and mixdown. In this mode source-reader.json is optional. The report identifies reviewed OSTFP and receipt replay as the verification basis.

To include reviewed receiving evidence in an adoption matrix, give --retained-dawproject-review ARCHIVE_SHA256 RECEIPT_SHA256 with --retained-dawproject-evidence. The matrix keeps the two digests with the result and uses them again during --verify. Existing evidence containing a native reader observation can be recorded and replayed with the original command.

Pass a second receiving capture to compare two hosts. Both must identify the same OSTFP, receipt, embedded WAV and normalized arrangement. The result lists the exact DAWproject digest each host opened, including when one used the older track binding. Keep any import refusal from the older layout alongside the successful capture.

```sh
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --peer PEER
python examples/sdk/check-sdk-adoption.py MATRIX --retained-dawproject-evidence PRIMARY --retained-dawproject-peer PEER
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

The export report records the SHA-256 and byte length of the score, production document, DSP graph, original input, effect settings and retained WAV. The receiving evidence checker reconstructs those identities from the original OSTFP and receipt and checks the saved project and captured PCM. A native reader report alone leaves the render subjects awaiting source review. Replay uses the exporter version recorded in the archived DAWproject.

Use the saved binding to reopen the receiving project evidence in a new process. Supply the archive and receipt SHA-256 values you reviewed separately. The binding identifies the exact native save, retained media, mixdown, and source. Keep it alongside the project. A different native save requires its own review.

```sh
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --save-binding BINDING.json
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --reopen-binding BINDING.json
```

When replacing a native save, supply the previous capture directory and binding with the new capture. The receiver checks both saved projects and the previous binding. The source, retained render subjects, sample rate and clip frame range must agree. Each saved mixdown is checked against its own declared audio profile, so native file and mixdown bytes may differ.

```sh
python examples/sdk/check-retained-dawproject-evidence.py NEW --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --save-binding NEW-BINDING.json --previous-save PRIMARY BINDING.json
```

For a native edit and resave, capture the retained clip when opening the previous project, after the edit, and after reopening the new save. Set the receiving timeline inputMode to native-resave and include previousSavedHostProjectSha256 with the previous native save digest. Record the open, edit and reopen stages in that order. Supply the previous evidence and binding with the same replacement command. The receiver checks the previous save before writing a new binding.

If a native resave moves the retained clip, HANDOFF_CLIP_RANGE_CHANGED identifies the stage and frame-range field. When the declared range matches but the reopened mix differs, HANDOFF_RENDER_CHANGED identifies the first different timeline frame. Keep the previous binding, restore the approved clip placement with Undo, then resave and reopen. Supply the previous binding again to verify the new save and compared audio.

For a DAW that receives the extracted WAV, set inputMode to audio-media and record the SHA-256 of the WAV actually imported in inputWaveSha256. Record import, place, undo, redo and reopen in that order. The verifier checks the imported WAV against the exact DAWproject member before checking placement and mixdown. Use the verified initial binding for subsequent native edits and resaves.

Run the acceptance test with an installed Python SDK and the repository baseline. The test creates the receiving project controls in a temporary directory. It checks missing and incorrect required presets, recovery, a moved clip, Undo, and reopening a new binding using the original OSTFP and PCM. The receiving project controls are authored fixtures. The SDK preflight, DSP replay and comparisons are executed.

```sh
python tools/bootstrap_baseline.py
python -B examples/sdk/test_ostfp_handoff_preview.py RetainedPreviewTests.test_retained_binding_replay_recovers_required_preset_and_undo
```

The exporter puts the retained track reference on its arrangement Lanes node and nests the clip list inside it. The schema and browser checks also read earlier archives with the reference on Clips. The embedded WAV and absolute clip range are identical across the two layouts.

If a receiver omits a clip from an earlier single-region handoff, the upgrade example moves the track reference from Clips to a containing Lanes element. It verifies the input against the saved timeline and OSTFP audio observation first, then writes a new archive. The embedded WAV, metadata and clip placement are preserved. The already-current layout passes through byte for byte. The Windows receiving DAW opened the upgraded layout, restored the clip position after Undo, and reproduced the checked waveform after native save and reopen. Its direct importer chooses 48 kHz even when the previous session ran at 44.1 kHz.

```sh
python examples/sdk/upgrade-retained-dawproject.py LEGACY.dawproject REOPENED.json NATIVE_READER.json UPGRADED.dawproject
```

Reopen the archive with the example validator and the upstream Project and MetaData schemas. It verifies the clip boundary, the single retained route to master and the identity of the embedded WAV. Import and playback in a compatible DAW require a separate capture. [DAWproject format and schemas](https://github.com/bitwig/dawproject#format-specification)

```powershell
./examples/sdk/check-retained-dawproject.ps1 -Project artifacts/retained-offset.dawproject -ProjectSchema Project.xsd -MetadataSchema MetaData.xsd -ReferenceWave artifacts/handoff-replay/offset.wav -FirstFrame 12000 -EndFrame 42000
```

#### Render the saved DAWproject clip in a browser

The optional headless Chromium check reopens the DAWproject XML and embedded WAV. Web Audio decodes the media and schedules it through the saved retained route at the clip time. The check compares every rendered sample in the clip after round-to-nearest PCM16 quantization and requires silence before and after the clip. It records the maximum Float32 difference before quantization. The local test server listens only on the loopback interface. [Web Audio offline rendering](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/startRendering)

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE artifacts/retained-offset.dawproject artifacts/offset-media-observation/report.json artifacts/offset-web-audio
```

Use the optional output rate to test resampling in the receiving browser. Verify the original 48 kHz WAV and its PCM digest before starting the receiver. This example requires the clip start to land on a whole output frame and rounds the end down to include only full frames. It compares the resampled Float32 buffer with the scheduled clip and checks for silence on both sides. On Windows, Chromium placed the source range from frame 12000 to 42000 at output frames 11025 to 38587 at 44.1 kHz. The end moved earlier by half an output frame. This is an offline receiving-host policy, and the saved archive and embedded WAV retain their source rate.

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE artifacts/retained-offset.dawproject artifacts/offset-media-observation/report.json artifacts/offset-web-audio-44100 --output-rate 44100
```

To compare a second receiving path, run the Web Audio example with --pcm16-window. It renders two seconds from frame zero and writes mixdown.wav and clip.wav using round-to-nearest-even PCM16 quantization. With --output-rate 44100, use --end-rounding down against the original checkpoint window. In the observed Windows x64 run, [12000,42000) at 48 kHz mapped to [11025,38587) with no tail. The DAW exercise used [11025,38588) and a 41-frame tail. Each comparison verifies playback against that receiver's converted audio.

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE PROJECT.dawproject SOURCE_OBSERVATION.json WEB_CAPTURE --output-rate 44100 --pcm16-window
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json WEB_CAPTURE/mixdown.wav --expected-checkpoint-sha256 CHECKPOINT_SHA256 --converted-media WEB_CAPTURE/clip.wav --expected-converted-sha256 CLIP_SHA256 --end-rounding down
```

To verify a saved DAWproject on another machine, pass the trusted SHA-256 digests of the project, the PCM window report and the checkpoint. The receiver checks the project before opening it and compares the offline PCM against the reviewed window from the same OSTFP archive. The report records the result in reviewedWindow.

Before launching the browser, the receiver checks the report and checkpoint digests, the original OSTFP archive identity, the source sample rate and the clip boundaries. A mismatch returns a diagnostic with the affected field and leaves the capture directory absent. The receiver checks the pinned report again when comparing the rendered PCM.

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE PROJECT.dawproject SOURCE_OBSERVATION.json VERIFIED_CAPTURE --output-rate 44100 --pcm16-window --reviewed-window WINDOW.json --expected-project-sha256 PROJECT_SHA256 --expected-window-report-sha256 WINDOW_SHA256 --expected-checkpoint-sha256 CHECKPOINT_SHA256
```

The reference saver checks the source archive and the explicitly supplied files before writing a new OSTFP. It keeps every ZIP member byte-for-byte and leaves external references in the Manifest. Share the new opening.originalIdentity.sha256 with the receiving host for a fresh review. The receiving host supplies its own approved local files and reruns preflight. A mismatched preset or an occupied destination leaves the source and any prior save intact.

```sh
python examples/sdk/repack-reviewed-ostfp.py SOURCE.ostfp SAVED.ostfp --expected-archive-sha256 SOURCE_SHA256 --external-asset required-preset PRESET.bin
```

Add --native-reader PACKAGE_C_CONSUMER to check the same saved bytes and authorized files with the native Package C reference consumer. The report keeps the native and full edition decisions visible. The saver accepts the native requirement for companion validation only after the scripting reader has completed the bounded edition check for the same archive and assets. Preview, render and real-time readiness require their own checks.

Use --dawproject to export the checked external audio region as a new receiving project. The archive includes only the authorized crop at its saved timeline position. The report includes the new DAWproject SHA-256 and cropped WAV SHA-256. Reopen the saved session in a fresh host process and use --render on each WAV export to check the placement and silence. Keep the source OSTFP for the remaining tracks, devices and settings.

```sh
python examples/sdk/place-external-ostfp-audio.py SAVED.ostfp ARCHIVE_SHA256 SOURCE.wav PRESET.bin --dawproject RECEIVED.dawproject
```

In Transit 0.7.6 on Windows x64, the same DAWproject opened directly. Move and Undo restored frames 12000 through 23999. The first and fresh-process reopened Float32 mixes matched across all 36000 frames. The maximum per-channel error against the expected mix with the host pan law was 2.5e-8.

Before reopening a relocated session, pass its saved pre-mix WAV with --native-media. The reference compares its 48 kHz mono PCM16 or Float32 samples with the exact crop of the authorized OSTFP audio. A missing file, changed sample or changed frame count returns a diagnostic before any new DAWproject is written.

```sh
python examples/sdk/place-external-ostfp-audio.py SAVED.ostfp ARCHIVE_SHA256 SOURCE.wav PRESET.bin --native-media SAVED_REGION.wav
```

#### Compare a WAV export from a receiving DAW

Save and reopen the receiving DAW project, then export the timeline as mono PCM16 at 48 kHz, with silence on both sides of the clip. Provide the absolute frame at which the export starts. The checker binds the DAWproject archive to the reopened timeline report and the original OSTFP observation, then reports the first differing absolute frame. It records the saved project hash and the operator's host declaration.

```sh
python examples/sdk/check-retained-dawproject-capture.py artifacts/retained-offset.dawproject REOPENED_TIMELINE.json OSTFP_MEDIA_OBSERVATION.json SAVED_DAW_PROJECT EXPORT.wav --export-start-frame 0 --host-build "Host version, OS and architecture"
```

For a floating-point mix or stem, export mono IEEE Float32 WAV at 48 kHz. Pass the expected route gain in dB using --float-render-gain-db. Use a gain established from the route before comparing the waveform. This compares the scaled reference at its original timeline position within 1e-7 of full scale and requires zero outside the clip. The JSON reports the gain, maximum error, tolerance, and first failing frame. Keep the default PCM16 exercise for exact sample comparison.

A stereo Float32 mix can be checked with --float-render-channel left or --float-render-channel right. Run both comparisons to check both channels. The report binds each result to the original interleaved WAV and names the channel compared.

For a continuous digital playback check, use the WASAPI process capture probe with the saved receiving project open. Render the same extent as a stereo Float32 WAV, and locate the export's start in the capture using prerolled silence or an identifiable onset. Pass that capture frame as the third argument to the playback option. Both export channels are first checked against the retained source and declared route gain. The captured window is then compared with the stereo export. This scope covers the receiving process routed to the selected endpoint. Analog output and plug-in callback safety require separate measurements.

```sh
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le > CAPTURE.json
python examples/sdk/check-retained-dawproject-capture.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT EXPORT.wav --export-start-frame 0 --host-build "Host version, OS and architecture" --float-render-gain-db -3 --process-playback LOOPBACK.f32le CAPTURE.json CAPTURE_START_FRAME
```

For the cross-rate DAW exercise, request 44100 as the final process probe argument and pass the capture to the cross-rate checker. It requires the capture format to match the project export's rate. A continuous 44.1 kHz capture can still differ from the offline render. In the Windows observation the closest inspected integer alignment left a maximum absolute error of about 0.00116. The comparison reports the first differing frame, and the offline save, Undo and reopen result remains independently verifiable.

Run the marker with the same requested render and capture rate to separate the Windows audio path from the DAW. On the tested machine the default endpoint mixed at 48 kHz. The 48 kHz marker matched all 96,000 frames. With a 44.1 kHz client, WASAPI reported shared-mode rate conversion and the marker differed during capture, even though the submitted samples matched. A mismatch keeps the capture, identifies the first differing sample and exits with failure. This control establishes that the system path alone can change PCM. The DAW's negotiated render format still needs its own observation.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_PROBE DSP_DLL MARKER_OUTPUT --sample-rate 44100
```

```sh
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le 44100 > CAPTURE.json
python examples/sdk/check-retained-rate-conversion.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT CONVERTED.wav BEFORE.wav UNDONE.wav REOPENED.wav --output-rate 44100 --end-rounding up --export-origin 0 --stereo-gain 0.7079457843841379 --host-build "Host version, OS and architecture" --converter "Receiver import" --process-playback LOOPBACK.f32le CAPTURE.json CAPTURE_START_FRAME
```

#### Check the receiving application's placement and Undo

For cross-rate DAW verification, import the verified source WAV into a project at the receiving rate. Retain the DAW's converted mono Float32 media, save the native project, and collect stereo Float32 exports before save, after Undo and after reopening. Use the routing gain established by the receiving host. The example compares each export against the converted media on both channels, checks silence around the clip, and requires identical PCM across all three stages. The selected end rounding is the receiver's declared policy. This comparison measures placement and replay of the converted audio. Resampling quality and equivalence between different converters require separate measurements.

```sh
python examples/sdk/check-retained-rate-conversion.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT CONVERTED.wav BEFORE.wav UNDONE.wav REOPENED.wav --output-rate 44100 --end-rounding up --export-origin 0 --stereo-gain 0.7079457843841379 --host-build "Host version, OS and architecture" --converter "Native rate conversion on import"
```

For an audio editor without a DAWproject importer, prepare the original embedded WAV, a separate silent export extent, and the expected positions. This step compares the DAWproject and both source receipts before writing any files. Import the audio clip at zero and apply the placement in the receiving application. The placement JSON describes the exercise. Use observations from the application for the receiving timeline receipt.

```sh
python examples/sdk/check-retained-dawproject-capture.py --prepare-receiving-media RECEIVING_MEDIA PROJECT.dawproject REOPENED.json NATIVE_READER.json
```

Receiving media preparation checks the DAWproject identity before reading the embedded WAV. An outdated timeline report yields a stale-artifact finding. When the report identifies the supplied archive, a missing WAV yields an unresolved-resource finding with the member path. Both refusals exit with status 2, print a JSON report to standard error and leave the input and previously prepared media intact.

Use `--receiving-timeline RECEIPT.json` to check observations from the receiving application along with its WAV export. Start with the retained clip at zero. Record the position after placing it at the target frame, then after Undo, Redo and reopening the saved project. Record each range as a half-open interval in 48 kHz frames. Use the exact hashes and host build from the WAV check.

```json
{
  "format": "OSTF-RetainedReceivingTimeline-1",
  "hostBuildDeclared": "Host version, OS and architecture",
  "dawprojectSha256": "DAWPROJECT_SHA256",
  "savedHostProjectSha256": "SAVED_PROJECT_SHA256",
  "exportWaveSha256": "EXPORT_WAVE_SHA256",
  "sampleRateHz": 48000,
  "exportFrameRange": [0, 43200],
  "stages": [
    {"stage": "import", "clipFrameRange": [0, 30000]},
    {"stage": "place", "clipFrameRange": [12000, 42000]},
    {"stage": "undo", "clipFrameRange": [0, 30000]},
    {"stage": "redo", "clipFrameRange": [12000, 42000]},
    {"stage": "reopen", "clipFrameRange": [12000, 42000]}
  ]
}
```

The checker identifies mismatched stages and independently compares the exported PCM. The receipt describes the host or operator's observations. Retain the host transcript or capture separately when claiming an independent run.

For a host that opens the DAWproject archive directly, set inputMode to dawproject in the receipt. Record the clip at the imported target range, move it to frame zero, then undo the move. Save and reopen the restored session. Supply import, move, undo and reopen in that order. For this fixture the observed ranges should be [12000, 42000], [0, 30000], [12000, 42000] and [12000, 42000]. A receipt without inputMode continues to use the audio-media exercise.

## Coverage and open work

- Capability inquiry. The shared profile separates reading, preservation and editing. The installed TypeScript and Python packages agree on four negotiation workflows, three version or operation refusals, and diagnostic locations. A unified report of live host dependencies and real-time qualification is open.
- Portable DSP. The common offline fixtures cover gain, biquad, fixed delay and a bounded sidechain. The C ABI also checks reset, seek, delay compensation and tail. Windows CLAP captures confirm PCM and callback periods for the tested host routes. Graph-wide real-time qualification across formats and operating systems is open.
- Tools and instruments. Draft Tools reference hosts verify discovery, proposals, saved edits, Undo and reopening. The instrument preview preserves IDs for stacked notes. Native VST3 and CLAP observations are scoped to their recorded host paths. The strict AU replay awaits new macOS captures. General preset equivalence and conversion-loss coverage across MIDI 1.0, MPE and MIDI 2.0 remain open.
- OSTFP transfer. The receiver preserves original bytes and checks resources and hashes. The frozen-track example checks that a supplied preset matches the reviewed native state and can retain a reviewed WAV for the other track. Independent Windows captures and a C-only consumer cover their documented inputs. General plug-in state migration and fallback outside these cases remain open.
- Reproducible acceptance. The published SDK 1.0.0 has distribution evidence for Windows, Ubuntu and macOS. Development evidence includes replayable files for byte identity, musical state, offline PCM and separately measured callback behavior. The next release needs evidence for its exact candidate commit, and the complete multi-vendor qualification remains open.

[SDK coverage and evidence](SDK_COVERAGE_PLAN.md) · [Development status](../../../../STATUS.json)

## Audition and adopt MIDI takes

[Run the two Tools consumers](../examples/sdk/tool-session/README.md). Check discovery separately from execution, route temporary MIDI to the selected instrument and verify a saved Comp switch with one Undo. The optional revision 1 examples use the SDK 1.1.27 packages.
