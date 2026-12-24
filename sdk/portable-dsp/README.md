# Portable DSP for C++

[![English](../../docs/images/nav/lang-en.svg)](../../docs/read/en/sdk/portable-dsp/README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](../../docs/read/ja/sdk/portable-dsp/README.md) [![Español](../../docs/images/nav/lang-es.svg)](../../docs/read/es/sdk/portable-dsp/README.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](../../docs/read/zh/sdk/portable-dsp/README.md)

Use the standalone Portable DSP library for signal processing and sine instruments in a C++ application. It builds with CMake 3.20 or later and a C++17 compiler. The installed library provides `PortableDSP::portable_dsp`. The C ABI and CLAP examples are optional.

From the OSTF checkout, `python tools/package_source.py --portable-dsp` stages the committed Portable DSP sources as a separate ZIP. Extract it, enter its enclosing directory, and use the build instructions below. `SOURCE.json` identifies the source commit. `SHA256SUMS.txt` records the member checksums.

<a id="reverb-c"></a>
**Offline plans through C ABI 1**

Use the extracted Portable DSP source, Ninja and a fresh prefix. The independent C99 client links only the installed shared C target. Check offline-reverb-v1 before resolving the new symbols dynamically. Older libraries lack this capability. The six original v1 plans need no migration. The optional REVERB_WINDOWS_GOLDEN=ON comparison is specific to Windows x64 Clang 23.1.6 Release (641dae018).

[c_api.h](include/portable_dsp/c_api.h) · [main.c](examples/reverb-c/main.c)

```sh
cmake -G Ninja -S . -B build-c -DCMAKE_BUILD_TYPE=Release -DPORTABLE_DSP_BUILD_C_API=ON -DPORTABLE_DSP_BUILD_TESTS=ON
cmake --build build-c --target portable_dsp_c portable_dsp_prepared_heap_tests portable_dsp_loudness_tests
cmake --install build-c --prefix "$PWD/install-c"
cmake -G Ninja -S examples/reverb-c -B replay -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$PWD/install-c"
cmake --build replay
ctest --test-dir replay -V
```

Pass exact ASCII bytes without a terminator. Inspect to read parameters and size the destination. Render into 2 × output_frames floats. The input and optional key each provide the full sample count, channel count and rate. The diagram shows 48 kHz interleaved layouts. Omit the key unless duck_wet is set. On failure the destination stays unchanged. Invalid data or capacity returns INVALID_ARGUMENT, oversized results RESOURCE_LIMIT, allocation failure OUT_OF_MEMORY. No callback use.

```text
int32_t portable_dsp_c_reverb_inspect(const char*, size_t, portable_dsp_c_reverb_info*)
int32_t portable_dsp_c_reverb_render(const char*, size_t, const portable_dsp_c_reverb_input*, const portable_dsp_c_reverb_input*, float*, size_t)
M0 M1 ... / L0 R0 L1 R1 ... -> wet <- key M / L R
dry + wet -> L0 R0 L1 R1 ...
```

<a id="playback-probes"></a>
**Playback probes and loudness**

Prepare and reset off the callback. After seeking, reset and replay events. Tests compare interleaved GainSmoother steps and ramps across 1/0/3/3/5/17/3 frames, including rejected updates. The meter uses 1/7/64/127/512/3/257. The heap test observes C++ new/delete. On Windows x64 LLVM-MinGW the object check rejects unknown external calls and indirect transfers. It cannot rule out waits inside runtimes or scheduler stalls. No DAW or deadline guarantee.

Both paths use portable-dsp.loudness/1 at 44100 and 48000 Hz, mono and stereo. Fixed selection resets at the first frame and consumes [start,end). read scans integrated loudness and read_range allocates and sorts for LRA. Live push and read_live cover only the accepted prefix since reset, including peak history and 10 ms maxima. Momentary and short-term use complete 400 ms and 3 s windows on a 100 ms grid. No live integrated value or LRA. Capacity overflow rejects the whole block. Reset clears history.

After a hit, the K-weighting filters can keep processing tiny residuals throughout silence. With zero filter input and both states below 1e−200 in magnitude, we clear just that filter. The host floating-point mode and measurement windows stay unchanged. Rebuild C++ clients. No API or plan change.

Windows x64 Clang 23.1.6, 44100/48000 Hz, mono/stereo, 64/256 frames. After four seconds of warm-up, each case measures 2048 calls to push and read_live. Median thread cycles after a hit fell by 74–81% across eight cases. All 24 aggregate reading checksums matched rc.3. The two runs exceeded the block interval 92 and 46 times in 49152 calls each. Cycles include timing overhead and do not measure wait time. No DAW or deadline guarantee.

[probe_meter_cost.cpp](examples/probe_meter_cost.cpp) · [rc.3 CSV](examples/meter-tail-before.csv) · [CSV](examples/meter-tail-after.csv)

```text
48 kHz L/R 256     median thread cycles after hit
rc.3               ###################### 340316
updated            ####                    63040
```

```sh
clang++ -std=c++17 -O2 -Iinclude examples/probe_meter_cost.cpp -o probe.exe
./probe.exe > meter.csv
```

[loudness-v1.json](loudness-v1.json) · [playback_callbacks.cpp](tests/playback_callbacks.cpp)

```sh
ctest --test-dir build-c -R "contract_|prepared_heap|^portable_dsp_loudness$" -V
# Windows x64 LLVM-MinGW
python tests/check_callback_objects.py build-c
```

<a id="offline-reverb"></a>
## Reproduce Hall and Reverse Reverb offline

For closer drum reflections set plan.space = ReverbSpace::room. For a diffuse stereo wash use ReverbSpace::plate. ReverbSpace::hall remains the default. Rebuild C++ clients because ReverbPlan has grown. Existing Hall plans retain identical bytes. Room and Plate use portable-dsp.offline-room/1 and portable-dsp.offline-plate/1 with the same fields. Older readers reject these IDs. Unknown spaces fail without changing output. All three support both directions offline.

The listening example also writes room.wav, plate.wav, reverse-room.wav and reverse-plate.wav. The impulse check below shows distances in frames from the first wet sample, towards the tail or towards the start in reverse. Room has a distinct second reflection. Plate spreads the attack differently across channels.

```text
48 kHz       0       17    19                          146
Room L/R     |------------------------------------------|
Plate L      |--------|
Plate R      |----------|
```

From the extracted development ZIP, use a fresh prefix and Ninja. The independent consumer links only the installed Core. The optional final command writes dry.wav, hall.wav and reverse.wav to a new directory with Python 3. On Windows append .exe to reverb_check.

[offline_reverb.hpp](include/portable_dsp/offline_reverb.hpp) · [main.cpp](examples/reverb-consumer/main.cpp) · [listen.py](examples/reverb-consumer/listen.py)

```sh
cmake -G Ninja -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build
cmake --install build --prefix "$PWD/install"
cmake -G Ninja -S examples/reverb-consumer -B check -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$PWD/install"
cmake --build check
ctest --test-dir check -V
python examples/reverb-consumer/listen.py check/reverb_check listen
```

```cpp
#include <portable_dsp/offline_reverb.hpp>
// namespace portable_dsp
bool render_offline_reverb(const ReverbPlan&, ReverbInput, ReverbOutput&, ReverbInput key = {});
bool save_reverb_plan(const ReverbPlan&, std::string&);
bool restore_reverb_plan(std::string_view, ReverbPlan&);
```

### Input and output

Supply complete interleaved 48 kHz mono or stereo float buffers in [−1,1]. Only the preloaded selection [first, first+count) participates. Mono feeds both channels. Output is unclipped stereo. Invalid or empty ranges, invalid samples or mismatched routing return false without replacing the destination. Allocation exceptions propagate.

### Sidechain

With duck_wet provide a mono or stereo key with the same rate and full frame count. Otherwise omit it. Key time runs forward even in reverse. Only selected wet audio is ducked (−24 dBFS, 4:1, zero attack and release). A full-scale key cuts wet by 18 dB and leaves dry at 0.0875.

### Latency and dry placement

Both renders require the entire interval in advance. Reverse flips only the wet path. Place output at first − dry_offset_frames using signed time. Allow negative starts or use keep_length to crop to the selection. Aligned latency is zero. The 25 ms reflection gap is separate. Measurements use [97,9698) with a hit at 4897.

```text
48 kHz        dry_offset_frames   dry    nearest wet   tail_frames
Hall                          0    4800         6000         78030
Reverse                   78030   82830        81630             0
Reverse keep_length           0    4800         3600             0
```

### Tail length

B = decay_cs × 480 + pre_ms × 48 + 4830 frames. Append B for Hall or prepend B for Reverse. B is zero with keep_length or zero mix. At 150/25/650 the output has 87631 frames. Left wet RMS in 100 ms windows falls from 0.00354002 to 0.000000505 towards the far edge. The export limit does not imply silence or exact RT60.

### Save and restore

ASCII portable-dsp.offline-hall/1 stores first, count, reverse, keep, duck, decay_cs (20–600), pre_ms (0–200), mix_permille (0–1000) as space-separated integers. Resupply the same audio and key. No live state is stored. Separate processes reproduced 701048 identical bytes per direction in the same build.

**Offline only. Real-time support would require separate actual host tests for block partitions, automation, reset, seek and deadlines. None were run.**

## Shift a steady note in a WAV

The offline Python example shifts a steady mono PCM16 selection by up to ±600 cents at 16–48 kHz. Select 50 ms to one second with a stable 80–1000 Hz fundamental. It rejects unreliable windows and variation above 15 cents from the median. It preserves frame count and unselected PCM samples. It does not copy ancillary chunks, preserve formants or execute Audio Model plans.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_shift_wav.py examples/sdk/anchored-sustain/source.wav shifted.wav --start-frame 4800 --frame-count 14400 --cents 300
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py shifted.wav --start-frame 10000 --frame-count 4096
```

In the 48 kHz example the middle 300 ms rose from 440.02 Hz to 523.28 Hz. The first and last 100 ms remained sample-identical. The JSON target is a prediction. Measure the output separately.

<a id="pitch-range-v1"></a>
### pitch-shift v1 — Preview and apply a vocal range

Use `pitch_range.py` as an offline subprocess. Send one UTF-8 JSON object (≤4096 bytes, unique keys) on stdin. Supply the original WAV path for preview. For apply, add a new destination path, change `action` to `apply` and add the returned `previewId`. Keep all other fields unchanged. `sourceSha256` is lowercase SHA-256 of the entire original file. Each call hashes and reads the same private snapshot. Check the current clip binding before adopting the result. The ID binds the measurements, edit and rendered PCM. It is not authorization.

Source coordinates are zero-based frames `[startFrame, startFrame + frameCount)`. Both integers are required. For mono PCM16 at rate R = 16000–48000 Hz, select W = 4 × ceil(R/80) through R frames inside the file. Signed finite `cents` in [−600,600] gives ratio 2^(cents/1200). Zero still validates pitch. Rate, total frames, exterior PCM and both endpoint samples stay exact. Linear dry/wet weight is min(1, distance to nearest selected endpoint / (2P)), with P the median period in frames. No ancillary chunk or formant preservation.

Shared `analyze_pcm_window` measures channel 0 over W-frame windows evenly spaced from first to last with hop ≤ W/2. Reject any centered RMS < 0.001, missing periodic candidate, F0 outside 80–1000 Hz, periodicity < 0.95 or deviation > 15 cents from R/P. `windows` contains unchanged measurements. `targetPitchHz` is predicted. Preview returns only the edited interval as `pcm16leBase64` alongside metadata on stdout. Apply recomputes it, checks the ID and writes a fresh full WAV. Errors return exit 2 and JSON on stderr, including `stale-source`, `stale-preview`, `destination-exists` or an analysis reason with `window`.

```python
import hashlib, json, pathlib, subprocess, sys
source = pathlib.Path("examples/sdk/anchored-sustain/source.wav")
command = [sys.executable, "sdk/portable-dsp/examples/c-api/pitch_range.py", str(source)]
request = dict(operation="pitch-shift", version=1, action="preview",
               sourceSha256=hashlib.sha256(source.read_bytes()).hexdigest(),
               startFrame=4800, frameCount=14400, cents=300)
preview = json.loads(subprocess.check_output(command, input=json.dumps(request).encode()))
print(preview["sourcePitchHz"], preview["targetPitchHz"])
if input("Apply? [y/N] ") == "y":
    request.update(action="apply", previewId=preview["previewId"])
    subprocess.run(command + ["reviewed.wav"], input=json.dumps(request).encode(), check=True)
```

Four selected 7,728-frame passages from one singer at 44.1 kHz, ±200 cents. Across 16 interior windows the mean absolute shift error was 0.792 cents and the maximum 3.489. All eight seam steps were unchanged. The largest fade peak step ratio was 1.08. Waveform checks cannot establish inaudibility. Run the replay with the four files from `sourceDirectory` in the evidence JSON.

[PCM / JSON](examples/c-api/pitch_range_voice.json) · [Human Voice Dataset](https://github.com/vocobox/human-voice-dataset/tree/77248fc69fd93c40a69d49c0cade4144c5d7a9f4)

```sh
python sdk/portable-dsp/examples/c-api/measure_pitch_range.py artifacts/pitch-voice-v1
```

<a id="pitch-listen"></a>

Prepare eight randomized A/B pairs from four VocalSet singers. Download the four WAV files named in the measurement JSON from its `sourceDirectory` into a local folder. Only selected steady passages qualified. Across 32 interior windows the mean absolute shift error was 0.713 cents and the maximum 2.767. All 16 seam steps and all exterior samples were unchanged. Give listeners only `listen/`. Open `index.html` and rate clicks at 250 and 425 ms before consulting `key.json`. Pitch can reveal the edit. The page exports CSV and records no automatic listening judgment.

[VocalSet](https://zenodo.org/records/1442513) · [JSON](examples/c-api/pitch_listen.json)

```sh
python sdk/portable-dsp/examples/c-api/pitch_listen.py artifacts/pitch-listen-v1 artifacts/pitch-listen-v1/review
```

<a id="pitch-session-v1"></a>

**Save one analysis and render several curves**

Offline Python 3.12 reference. Analyze one declared monophonic PCM16 WAV (16–48 kHz). Up to 64 adjacent source-frame regions span at most two seconds. The half-open triples `[start,end,kind]` use zero-based original frames. `mono` uses shared `analyze_pcm_window` observations over W = 4 × ceil(rate/80) frames every W/4 frames plus the final full window. `unvoiced` is a host label and stays dry. Missing F0, periodicity below 0.95 and spans shorter than W stay dry as `undetected`. Gaps between declarations, overlapping ranges and declared polyphony fail. Undeclared mixtures cannot be reliably recognized.

`analysis.json` binds the complete WAV SHA-256, sample rate and frames. Each separate `pitch-curve-v1` document binds the exact analysis bytes by `analysisSha256`. Supply 2–256 increasing `[sourceFrame,integerCents]` points from the first start to the exclusive end, linearly interpolated within ±600 cents. Edit a copy of the curve to render again. Only render from the original. Displacement follows local periods, resets at each voiced run and never reads across a boundary. The outer period stays dry with a two-period blend inside. No voiced span means no output. Output rate and length are unchanged, with zero alignment delay and tail. Processing is offline. WAV metadata and formants are not preserved.

Reopen in a separate Node host using the same Python renderer. Require matching source, analysis, curve, range, selection and complete WAV digest. Keep the receipt trusted separately. Rejection must publish no output. For listening, put the two demo folders beside a copy of `pitch_session.html`. Compare transposition, vibrato, noise and joins. Muted playback is not a listening score.

`examples/c-api/` · [VocalSet WAV](https://raw.githubusercontent.com/mblackman/vocalset-vowel-voicebanks/c48ab544e94e9788fec11be52b365026bb4a017c/source/vocalset/f1_long_straight_a.wav) · [JSON](examples/c-api/pitch_session_results.json)

```sh
python pitch_session_demo.py controlled
python verify_pitch_reopen.py controlled
python pitch_session_demo.py vocal --vocal f1_long_straight_a.wav
python verify_pitch_reopen.py vocal
python pitch_session.py render controlled/source.wav controlled/analysis.json controlled/ramp.curve.json changed.wav
python pitch_session.py analyze controlled/source.wav repeated.json '[[1600,17600,"mono"],[17600,20800,"unvoiced"],[20800,24000,"mono"],[24000,30400,"mono"]]'
python pitch_session.py render controlled/source.wav repeated.json controlled/up.curve.json repeated.wav
```

`controlled/ramp.curve.json` · `analysisSha256` = SHA-256(`controlled/analysis.json`)

```json
{"format":"pitch-curve-v1","analysisSha256":"260ba7604480208e6c013d51682df941ef85c5ab27ed504b4455ad1778ea7ab3","points":[[1600,-100],[16000,100],[30400,0]]}
```

<a id="pitch-node"></a>

**2026.12.20-rc.6 · Independent Node pitch renderer**

Use Node 24 to reopen a Python edit without starting Python or installing an SDK. From `examples/c-api/`, use the controlled session above. `reopen` requires a trusted separate receipt and compares all fields including source, spans, selection and WAV digests before creating a new file. `render` accepts a new curve and prints the new receipt as JSON on stdout. Preserve that receipt separately. Neither operation overwrites a path. Errors return JSON on stderr and exit 2. The original Python host remains available.

This example accepts canonical 44-byte RIFF headers with one mono PCM16 data chunk, 16–48 kHz, at most 64 MiB per WAV and 1 MiB per JSON file. Extra chunks are rejected. A hard-link capable destination is required. The v1 frame clock, dry spans and curve limits are unchanged. The optional Python verification command tests the saved sessions and a 48 kHz dropout. Exact replay is required for these fixtures only. No independent pitch detection, DAW, real-time or listening qualification.

```sh
node pitch_render.cjs reopen controlled/source.wav controlled/analysis.json controlled/up.curve.json recalled.wav controlled/up.receipt.json
node pitch_render.cjs render controlled/source.wav controlled/analysis.json controlled/ramp.curve.json new.wav
python verify_pitch_node.py controlled vocal
```

Development example · Node 24. Open a pitch-history/1 version from the source WAV and history. Supply the independently retained history digest. Omit the zero-based index for the current version. Only the chosen version is rendered and checked against its receipt. The history stays unchanged.

```sh
node pitch_render.cjs history source.wav history.json HISTORY_SHA256 preview.wav 0
```

For C++ replay, add --native followed by the absolute path of a trusted pitch_pcm executable before history. The host selects the worker. A failed native render stops without fallback.

<a id="pitch-cpp"></a>

**2026.12.20-rc.7 · Offline C++17 pitch editing**

A host can transpose a selected mono PCM16 vocal while retaining the consonants. Include `portable_dsp/offline_pitch.hpp`. Pass just the selection, starting at absolute source frame `first` and sampled at `rate_hz` (16000–48000). The maximum is two seconds. `curve` has 2–256 strictly increasing integer-cent points (±600) from `first` to the exclusive end. List only ordered disjoint `voiced` spans with increasing absolute frame positions and measured 80–1000 Hz values. Each span must cover at least 4 × ceil(rate_hz/80) frames. Pitch is interpolated between measurements and held at the edges. The host verifies the source and excludes unvoiced, undetected or overlapping material. Omitted samples are copied. Each span resets phase, stays dry for one period at both ends and blends over the next two. The result has the same number of frames, zero alignment delay and no tail. Invalid plans return false without changing output. Allocation can throw. Offline only, no formant guarantee.

Run from the Portable DSP root with the controlled session above. Only pass an absolute path to a trusted local worker. The optional `--native` flag selects C++ for PCM. Node verifies the session and receipt and publishes the WAV. Existing commands still use JavaScript. The private worker stream is not a public ABI. No SDK packages or extensions are required. Windows fixtures only, no DAW, real-time or listener acceptance.

[portable_dsp::render_offline_pitch](include/portable_dsp/offline_pitch.hpp) · [C++17](tests/offline_pitch.cpp)

```cpp
#include <portable_dsp/offline_pitch.hpp>

// bool portable_dsp::render_offline_pitch(const OfflinePitchPlan& plan,
//     const std::vector<std::int16_t>& input, std::vector<std::int16_t>& output);
bool transpose(const std::vector<std::int16_t>& selection, std::vector<std::int16_t>& edited) {
    // [4800,14400) at 48 kHz. Keep [8400,10800) dry.
    portable_dsp::OfflinePitchPlan plan{48000, 4800, {{4800, 200}, {14400, 200}},
        {{4800, 8400, {{6000, 220.0}}}, {10800, 14400, {{12000, 330.0}}}}};
    return portable_dsp::render_offline_pitch(plan, selection, edited);
}
```

```sh
clang++ -std=c++17 -O2 -ffp-contract=off -fno-fast-math -Iinclude examples/pitch_pcm.cpp -o pitch_pcm.exe
node examples/c-api/pitch_render.cjs --native "$PWD/pitch_pcm.exe" reopen examples/c-api/controlled/source.wav examples/c-api/controlled/analysis.json examples/c-api/controlled/up.curve.json native.wav examples/c-api/controlled/up.receipt.json
python examples/c-api/verify_pitch_node.py --native ./pitch_pcm.exe examples/c-api/controlled examples/c-api/vocal
```

<a id="pitch-c-abi"></a>

### C99 · offline-pitch-v1 · 2026.12.20-rc.8

Use a separate preview buffer to audition a saved edit. Apply only after the host rechecks the original source digest. ABI 1 adds `offline-pitch-v1` without changing earlier functions. When loading dynamically, check both the ID and the symbol before use. The C99 example links the new library directly. The C++ rules and diagram above apply. Supply 1–40 voiced spans and keep the original for every render. Capacity is in samples. Exact in-place rendering is allowed on a working copy. Success (0) writes exactly `frames` samples. Invalid arguments (1), allocation failure (2), internal error (3) and resource limits (5) leave output untouched. Windows x64 offline tests only. No DAW or listening acceptance.

[portable_dsp_c_pitch_render](include/portable_dsp/c_api.h) · [C99](examples/c-api/pitch_worker.c) · [CTest](examples/c-api/test_pitch_c.c)

```c
#include <portable_dsp/c_api.h>

// int32_t portable_dsp_c_pitch_render(const portable_dsp_c_pitch_plan* plan,
//     const int16_t* source, size_t frames, int16_t* destination, size_t capacity);
int32_t preview(const int16_t source[9600], int16_t output[9600]) {
    const portable_dsp_c_pitch_cent curve[] = {{4800, 200}, {14400, 200}};
    const portable_dsp_c_pitch_hz hz[] = {{6000, 220.0}, {12000, 330.0}};
    const portable_dsp_c_pitch_span spans[] = {{4800, 8400, hz, 1}, {10800, 14400, hz+1, 1}};
    const portable_dsp_c_pitch_plan plan = {48000, 4800, curve, 2, spans, 2};
    return portable_dsp_c_pitch_render(&plan, source, 9600, output, 9600);
}
```

```sh
cmake -S . -B pitch-build -G Ninja -DPORTABLE_DSP_BUILD_C_API=ON -DPORTABLE_DSP_BUILD_TESTS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build pitch-build --target pitch_worker test_pitch_c
ctest --test-dir pitch-build -R "^portable_dsp_c_pitch$" --no-tests=error
python examples/c-api/verify_pitch_node.py --native ./pitch-build/examples/c-api/pitch_worker.exe examples/c-api/controlled examples/c-api/vocal
```

## Build and run

Use this directory as the working directory. Build, run the unit test, and install to a local prefix.

```sh
cmake -S . -B build -DPORTABLE_DSP_BUILD_TESTS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
cmake --install build --config Release --prefix ./install
```

With MSVC, use a different installation prefix for each build configuration and configure the consuming project with the prefix for its own configuration. Debug and Release use the same installed library filenames by default, so installing both to one prefix replaces its binaries with the last configuration installed.

Run `ctest --test-dir build -C Release -R portable_dsp_prepared_heap --output-on-failure` to check C++ allocation and deallocation during prepared processing. The test first observes Delay replacing its history, then checks gain ramps, Delay, biquad and FIR filtering, sidechain compression, lookahead limiting and its tail, and sine voice pooling. It measures the current thread in the statically linked test, using interleaved and planar blocks. Host callback timings and shared-library or plug-in boundaries require separate measurements.

The prepared gain, one-pole low-pass and fixed-delay chain compares stereo output against a calculated reference at 44.1, 48 and 96 kHz with blocks of 1, 3, 7 and 16 frames. It checks gain steps at frames 2 and 9, three frames of delay, and silence after reset. The probe measures C++ allocations and frees on the calling thread. Host scheduling and blocking I/O require separate evidence.

The independent example finds the installed package and checks two interleaved stereo frames. The expected samples are `0.25`, `-0.25`, `0.5`, `-0.5`.

```sh
cmake -S examples/standalone -B example-build -DCMAKE_PREFIX_PATH="$PWD/install" -DCMAKE_BUILD_TYPE=Release
cmake --build example-build --config Release
ctest --test-dir example-build -C Release --output-on-failure
```

The standalone C sample also runs the same gain, low-pass and delay fixture through the installed shared library. It checks every stereo sample, the gain event boundaries and the first frames after reset. Run the external consumer against the installed prefix to verify the public C ABI path.

Applications can declare which parts of the installed package they need. `Core` provides `PortableDSP::portable_dsp`. `C` adds `PortableDSP::portable_dsp_c` when the library was built with `PORTABLE_DSP_BUILD_C_API=ON`. A required component missing from the installation stops CMake during configuration.

```cmake
find_package(PortableDSP CONFIG REQUIRED COMPONENTS Core OPTIONAL_COMPONENTS C)
```

Use `find_package(PortableDSP CONFIG REQUIRED COMPONENTS C)` if your application requires the shared C ABI. The existing `find_package(PortableDSP CONFIG REQUIRED)` form also continues to load the installed targets.

When using a custom installation layout, set `PortableDSP_DIR` to the directory containing `PortableDSPConfig.cmake`. The package probe in `tests/cmake-package` can verify that headers and binaries resolve inside the relocated installation. Pass its root as `EXPECTED_INSTALL_PREFIX`.

## Call fixed gain through the C ABI preview

Build the optional shared library to call Portable DSP from C or a language that can load C libraries. The example uses a C99 compiler and links the installed PortableDSP::portable_dsp_c target. Run the following commands from this directory.

```sh
cmake -S . -B c-abi-build -DPORTABLE_DSP_BUILD_C_API=ON -DCMAKE_BUILD_TYPE=Release
cmake --build c-abi-build --config Release
cmake --install c-abi-build --config Release --prefix ./c-abi-install
cmake -S examples/c-api -B c-example-build -DCMAKE_PREFIX_PATH="$PWD/c-abi-install" -DCMAKE_BUILD_TYPE=Release
cmake --build c-example-build --config Release
ctest --test-dir c-example-build -C Release --output-on-failure
```

The C ABI installation also includes a `portable-dsp-c` pkg-config module. Point `PKG_CONFIG_PATH` at the installed library directory's `pkgconfig` subdirectory if the prefix is outside the tool's search path. Query `pkg-config --cflags --libs portable-dsp-c` to obtain the header and linker options. Its `--modversion` reports the C ABI version. With prefix-relative install directories, the metadata follows a relocated installation. Use an installation path without whitespace for pkg-config, or use the CMake package for paths with spaces.

Compare the loaded ABI version with PORTABLE_DSP_C_ABI_VERSION before calling the processor. The ABI version describes this native interface and is separate from the SDK edition.

Pass a C executable linked against an earlier ABI 1 library, that library and the replacement to `check_abi_replacement.py`. Build the historical client with a lookup path next to the executable (`$ORIGIN` on Linux or `@loader_path` on macOS). The check requires the isolated executable to fail without the shared library, then compares output from the same binary with each library and records their SHA-256 hashes.

On Windows, pass `--stage-replacement-as-imported` when comparing MSVC and MinGW DLLs with different file names. The check copies the replacement under the original imported name only in its temporary test directory and records both names.

The distribution workflow replays the C example from the published SDK pinned in the workflow and the snapshots before GainSmoother and sample-accurate sidechain curves. For the release baseline, `--allow-identical-library` keeps the isolated loader and output checks when both libraries have identical bytes. The report records that case as `sameLibraryBytes: true`.

On Apple platforms, CMake derives the shared library exports from the public declarations in `c_api.h` at configuration time.

```c
#include <portable_dsp/c_api.h>

uint32_t portable_dsp_c_abi_version(void);
int32_t portable_dsp_c_process_gain(float* samples, size_t sample_count, float linear_gain);
```

Pass a writable buffer of native IEEE 754 Float32 samples. sample_count counts individual samples, so two interleaved stereo frames have a count of four. For example, gain 0.5 transforms [0.5, −0.5, 1, −0.25] into [0.25, −0.25, 0.5, −0.125] in the same buffer.

PORTABLE_DSP_C_OK is 0. PORTABLE_DSP_C_INVALID_ARGUMENT is 1 and leaves the input buffer untouched. The latter covers a null pointer with nonzero count or a non-finite gain. A null pointer with zero count is valid when gain is finite. Supply finite samples and a gain that keeps the result finite. The call performs no allocation, clipping or file I/O.

The library is a preview. Build and test the header and library together for your target architecture. Load the shared library's C entry points using the C calling convention and native size_t. The core C++ target remains available with the default build.

A host can process separate C handles on separate threads with independent writable buffers. Finish work on a handle before resetting it, changing settings, or destroying it. The installed delay test runs three streams on separate threads, alternates interleaved and planar blocks, and checks each stream's delayed samples.

On Windows with LLVM-MinGW, make the toolchain runtime DLLs available on PATH when running the producer tests. The installed shared C library links its toolchain C++ runtime statically.

To check prepared calls across the installed Windows DLL, build and install the DLL in Debug with MSVC's dynamic debug CRT. Build the C example in Debug as well. Add `-DPORTABLE_DSP_CHECK_DEBUG_HEAP=ON` when configuring the example, then run `ctest --test-dir c-example-build -C Debug -R portable_dsp_c_prepared_heap --output-on-failure`. The probe first observes the DLL allocating and releasing delay storage. It checks CRT allocation and release during a delay block, a gain ramp, planar FIR, an automated sidechain compressor, and lookahead limiter processing and drain. This measures heap calls on the test thread. Audio callback duration and the release runtime require separate measurement.

The installed Debug DLL test also runs the shared planar gain, low-pass and delay fixture at 44.1, 48 and 96 kHz with blocks of 1, 3, 7 and 16 frames. It checks the same output and reset behavior as the Release C example while observing Debug CRT allocation calls and process I/O counters around each processing block. The probe calibrates both counters and runs on its calling thread.

The probe also renders a prepared sine voice pool in planar and interleaved buffers. The interleaved block checks voice slot reuse after a choke and gain and frequency updates on active voices.

The installed DLL probe also runs a prepared gain, biquad and delay in series. It compares the stereo result against an independently computed reference at 48 and 96 kHz with four-frame and seven-frame partitions. The gain ramp crosses a block boundary, and the last blocks include the delayed filter tail and a short final callback. The probe calibrates synchronous read detection and checks Windows process I/O counters around each serial callback, along with heap operations on the callback thread. Thread waits and audio device deadlines require separate measurements.

The same Debug consumer registers a separate wait-chain test. An observer samples the worker thread only while it processes a continuous series of 128-frame blocks at 48 kHz. The observer first verifies that Windows reports a known contended mutex and its owner. This samples wait chains supported by Windows. Short waits between snapshots, unsupported waits and device deadlines require separate evidence.

```sh
ctest --test-dir c-example-build -C Debug -R portable_dsp_c_wait_chain --verbose
```

#### Run the planar chain in WASAPI

The Windows WASAPI reference host can run the same stereo gain, one-pole low-pass and delay through the installed planar C ABI. It repeats the input and gain events while carrying filter and delay state across device callbacks. The host checks the computed PCM before submitting silence to the endpoint. The three client rates were measured on one shared-mode endpoint with a 48 kHz mix rate. The measurement covers the host buffer before submission. Physical output, other hosts and waits outside the measured counters need separate evidence.

Configure the installed Debug C example with `-DPORTABLE_DSP_BUILD_WASAPI_EXAMPLE=ON`. Run the endpoint-free regression, then use the observation script on Windows with a stereo Float32 shared-mode endpoint. Replace the placeholders with the executable and DLL from that build. Use a different report path for each rate.

```sh
ctest --test-dir c-example-build -C Debug -R portable_dsp_c_wasapi_planar_chain_samples --output-on-failure
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL report-48000.json --fixture planar-gain-filter-delay --sample-rate 48000 --blocks 64 --observe-heap --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL report-48000.json --verify
```

To measure block processing with the installed Release library, configure the C example with `-DPORTABLE_DSP_BUILD_TIMING_EXAMPLE=ON` and run `ctest --test-dir c-example-build -C Release -R portable_dsp_c_timing -V`. It measures a planar stereo FIR, automated sidechain compressor and lookahead limiter at 48 kHz, with a separate mono detector. For each of 64, 256 and 1024 frames, it warms up for 128 blocks, measures 20,000 blocks, and reports the median, p95, p99, maximum and count exceeding the block period. The measurement includes caller-thread scheduling. It excludes construction, buffer filling and device I/O. The block period is reported for comparison.

If you distribute the shared library, include the Portable DSP MIT notice and the notices required by the toolchain runtimes in your binary.

### Discover processing in the loaded C library

An offline editor can offer the lookahead limiter when the library lists `sample-peak-limiter-lookahead`. Check the ABI version first. `portable_dsp_c_capability_id(size_t index)` returns the ID at a zero-based index, or `NULL` at the end or for any out-of-range index. The returned ASCII string belongs to the library and is valid until unload. Compare or store IDs by text. The order may change.

Older ABI 1 libraries can lack the enumeration function. A dynamic loader should look it up first. If it is absent, keep checking the symbols for the functions you need. For event kinds added to an existing render function, omit the controls when support is unknown.

```c
#include <portable_dsp/c_api.h>
#include <stdio.h>

int main(void) {
    if (portable_dsp_c_abi_version() != PORTABLE_DSP_C_ABI_VERSION) {
        return 1;
    }
    for (size_t index = 0; ; ++index) {
        const char* id = portable_dsp_c_capability_id(index);
        if (id == NULL) {
            return 0;
        }
        puts(id);
    }
}
```

Current IDs and the functions they describe are listed with the declarations in [the C header](include/portable_dsp/c_api.h). The [installed-library check](examples/c-api/test_portable_dsp_exports.py) verifies the exports and enumerates the IDs.

### Preflight a native sidechain compressor

When the library lists compressor-preflight, a native host can check the program and detector widths, clock, block size, curve capacity and scratch budget before creating a handle. The diagnostic names the rejected field. A short budget returns the required scratch size. A valid layout can still fail at allocation or when processing supplied audio.

The [C ABI declaration and diagnostic fields](include/portable_dsp/c_api.h) and [C99 processor example](examples/c-api/compressor_preflight.c) show the callable contract.

The installed example checks a stereo program with a mono detector and a stereo detector with curve events. It verifies the scratch limit and rejected fields, then processes a planar block.

```sh
ctest --test-dir c-example-build -C Release -R portable_dsp_c_compressor_preflight -V
```

### Carry a gain ramp across C audio blocks

Create one `portable_dsp_c_gain_smoother` per stream. The maximum block size and event count set the processing limits and scratch capacity. `portable_dsp_c_gain_smoother_process` applies block-relative events to interleaved Float32 samples. A ramp takes its first step on the event frame and reaches the target on its last frame.

```c
#include <portable_dsp/c_api.h>

int main(void) {
    portable_dsp_c_gain_smoother* gain = NULL;
    if (portable_dsp_c_gain_smoother_create(3, 2, 1, .75f, &gain) != PORTABLE_DSP_C_OK) return 1;
    float first[] = {1, -1, 1, -1};
    float next[] = {1, -1, 1, -1, 1, -1};
    const portable_dsp_c_gain_event ramp = {1, .25f, 4};
    int32_t status = portable_dsp_c_gain_smoother_process(gain, first, 2, 4, &ramp, 1);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_gain_smoother_process(gain, next, 3, 6, NULL, 0);
    }
    portable_dsp_c_gain_smoother_destroy(gain);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

The first block uses gains 0.75 and 0.625. The next block continues at 0.5, 0.375 and 0.25 without sending the event again. Invalid requests preserve the samples and the active ramp. `portable_dsp_c_gain_smoother_reset` cancels the ramp and sets the initial gain for the next frame. Allocate, reset and destroy outside the audio callback. Dynamic clients can check for the four smoother symbols after verifying ABI 1. [C declarations](include/portable_dsp/c_api.h)

Use `portable_dsp_c_gain_smoother_process_planar` with input and output pointers for each channel. A channel can write back into its own input, or into a separate buffer. Partial overlap and cross-channel aliasing are rejected before changing samples or ramp state. Interleaved and planar calls can share a handle. For example, start a four-frame ramp in an interleaved block, then finish it using two channel-separated output buffers. The planar symbol is optional on ABI 1. [C consumer](examples/c-api/main.c)

### Carry a gain ramp across Python audio blocks

The standalone ctypes example loads an ABI 1 shared library. Use `supports_gain_smoother` to check for the optional symbols when you support earlier distributions. Use `GainSmoother` as a context manager and pass writable interleaved Float32 samples with ordered `GainEvent` objects. [Python example](examples/c-api/portable_dsp_gain_smoother.py)

```python
from array import array
from portable_dsp_gain_smoother import GainEvent, GainSmoother

with GainSmoother(library_path, max_block_frames=3, channels=2, max_events=1, initial_gain=.75) as gain:
    first = array("f", [1, -1] * 2)
    next_block = array("f", [1, -1] * 3)
    gain.process(first, [GainEvent(1, .25, 4)])
    gain.process(next_block)
    assert list(next_block) == [.5, -.5, .375, -.375, .25, -.25]
```

Run the example from the directory containing the ctypes modules and set `library_path` to the installed shared library. The wrapper and native processor validate sizes and events before changing the audio. Serialize calls on each handle and run the Python wrapper outside a realtime audio callback.

For channel-separated Python audio, check `gain.supports_planar` and call `gain.process_planar(inputs, outputs, events=events)`. Supply one contiguous native Float32 buffer per channel, all with the same frame count. Omit `outputs` to write into the input planes. Python borrows writable buffers and the C processor checks overlap. Interleaved and planar calls can share the same handle and ramp state. [Planar tests](examples/c-api/test_portable_dsp_gain_smoother.py)

The Python planar adapters accept read-only native Float32 input planes when you supply writable output planes. Each read-only input is copied after its frame count passes the prepared block limit. Writable planes still use borrowed buffers. In-place processing requires writable inputs. The Python adapter performs the copy before calling the C ABI.

### Process a fixed delay across C audio blocks

Create one delay handle for each stream. The preparation arguments are sample rate in hertz, maximum block frames, channel count and delay length in frames. Preparation allocates cleared history. Run creation, reset and destruction outside the audio callback, and serialize calls on the same handle.

```c
#include <portable_dsp/c_api.h>

int main(void) {
    portable_dsp_c_delay* delay = NULL;
    int32_t status = portable_dsp_c_delay_create(48000, 3, 2, 2, &delay);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }

    float first[] = {1, -1};
    float next[] = {2, -2, 3, -3, 4, -4};
    status = portable_dsp_c_delay_process(delay, first, 1, 2);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_delay_process(delay, next, 3, 6);
    }
    portable_dsp_c_delay_destroy(delay);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

The first block returns [0, 0]. The next returns [0, 0, 1, −1, 2, −2] because its output uses the same history. Processing takes a writable Float32 buffer in interleaved channel order, the number of frames and the number of samples, which must equal frames multiplied by channels.

The process call allocates no memory. Invalid arguments return PORTABLE_DSP_C_INVALID_ARGUMENT before changing the samples or the delay history. Reset clears the history and keeps the settings, and destroy releases the handle. Creation also reports PORTABLE_DSP_C_OUT_OF_MEMORY (2) or PORTABLE_DSP_C_INTERNAL_ERROR (3) if preparation fails with an allocation error or another exception. A failed create leaves the result pointer unchanged.

#### Use separate C delay input and output channels

Call `portable_dsp_c_delay_process_planar` when a C host receives one Float32 buffer per channel. Pass the prepared channel count and one input and output buffer per channel. Each buffer must hold `frames` samples. An output can be the same buffer as its own input. Cross-channel and partial output overlaps return `PORTABLE_DSP_C_INVALID_ARGUMENT` before changing samples or history.

```c
#include <portable_dsp/c_api.h>

int32_t delay_stereo(portable_dsp_c_delay* delay, const float* left, const float* right,
                     float* delayed_left, float* delayed_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {delayed_left, delayed_right};
    return portable_dsp_c_delay_process_planar(delay, inputs, outputs, frames, 2);
}
```

A two-frame stereo delay can read two interleaved frames, continue into two separate channels, and then return to interleaved processing with the same handle. Dynamic loaders can look for `delay-planar` or resolve the optional function. For older ABI 1 libraries, the host can call interleaved processing with its own scratch buffer. [Installed C example](examples/c-api/main.c)

### Process a one-pole low-pass through the C ABI

Create a low-pass handle with a sample rate in hertz, a maximum block size in frames, a channel count and a cutoff in hertz. Use it for successive interleaved Float32 blocks to retain each channel's history.

```c
#include <portable_dsp/c_api.h>

int main(void) {
    portable_dsp_c_low_pass* filter = NULL;
    int32_t status = portable_dsp_c_low_pass_create(48000, 2, 2, 12000, &filter);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float first[] = {1, 0};
    float next[] = {0, 0, 0, 0};
    status = portable_dsp_c_low_pass_process(filter, first, 1, 2);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_low_pass_process(filter, next, 2, 4);
    }
    portable_dsp_c_low_pass_destroy(filter);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

Creation follows the C delay status and ownership rules. Pass the frame and sample counts to process. Reset clears the filter's history, and destroy releases the handle. In this example the left-channel output across the two blocks is approximately [0.732051, 0.196152, 0.052559]. The right-channel output is zero.

### Process a normalized biquad through the C ABI

Pass a normalized coefficient record to portable_dsp_c_biquad_create. The function copies it into a prepared handle. Process successive interleaved Float32 blocks with that handle and release it when the stream ends.

```c
#include <portable_dsp/c_api.h>

int main(void) {
    const portable_dsp_c_biquad_coefficients coefficients = {0.25, 0.5, 0.25, -0.5, 0.25};
    portable_dsp_c_biquad* filter = NULL;
    int32_t status = portable_dsp_c_biquad_create(48000, 4, 1, &coefficients, &filter);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float first[] = {1, 0};
    float next[] = {0, 0, 0, 0};
    status = portable_dsp_c_biquad_process(filter, first, 2, 2);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_biquad_process(filter, next, 4, 4);
    }
    portable_dsp_c_biquad_destroy(filter);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

In the example the two output blocks are [0.25, 0.625] and [0.5, 0.09375, −0.078125, −0.0625]. A non-finite input or a result outside the finite Float32 range returns PORTABLE_DSP_C_NUMERIC_ERROR (4). Invalid block dimensions return PORTABLE_DSP_C_INVALID_ARGUMENT (1). Both errors preserve the block and filter history. Reset clears the history.

### Shape the low end with a shelf

Call the low-shelf designer at 48 kHz with center frequency 1200 Hz and gain 6 dB to boost the low end. The response is 6 dB at DC, 3 dB at 1200 Hz and unity at Nyquist. Prepare the existing Biquad at the same sample rate. The C ABI capability is biquad-design-low-shelf. Invalid settings preserve the C output record.

[Designer declarations](include/portable_dsp/biquad.hpp) · [C ABI](include/portable_dsp/c_api.h) · [Python](examples/c-api/portable_dsp_biquad.py)

`portable_dsp::design_low_shelf(48000, 1200, 6)` · `portable_dsp_c_design_low_shelf(48000, 1200, 6, &coefficients)` · `portable_dsp_biquad.design_low_shelf(library_path, sample_rate_hz=48000, center_hz=1200, gain_db=6)`

To filter a WAV, run the command below from the standalone Portable DSP directory. Use the same arguments with `--preview` and omit the output path to measure peaks and RMS without writing a file. The local MCP tools are `portable_dsp_wav_low_shelf` and `portable_dsp_wav_preview_low_shelf`. They appear when the library exports the shelf designer.

```sh
python examples/c-api/portable_dsp_low_shelf_wav.py SHARED_LIBRARY input.wav output.wav --center-hz 1200 --gain-db 6
```

### Shape the high end with a shelf

Use `portable_dsp::design_high_shelf(48000, 1200, 6)` to boost the high end. This design has unity gain at DC, +3 dB at 1200 Hz, and +6 dB at Nyquist. Pass the returned coefficients to the existing Biquad. C consumers can call `portable_dsp_c_design_high_shelf` and check `biquad-design-high-shelf` in the library capabilities. Python provides `portable_dsp_biquad.design_high_shelf`. The local MCP tool names are `portable_dsp_wav_high_shelf` and `portable_dsp_wav_preview_high_shelf`.

```sh
python examples/c-api/portable_dsp_high_shelf_wav.py SHARED_LIBRARY input.wav output.wav --center-hz 1200 --gain-db 6
```

### Isolate a frequency band

Use `portable_dsp::design_band_pass(sample_rate_hz, center_hz, quality_factor)` when measuring or auditioning a selected band. The filter has unity gain at the center and zeros at DC and Nyquist. Higher Q narrows the band. Prepare the existing `Biquad` at the design sample rate and retain it across blocks. The optional C ABI export `portable_dsp_c_design_band_pass` fills the existing coefficient record. Invalid settings preserve that record. The Python example `portable_dsp_biquad.design_band_pass` reports `ValueError` for invalid settings and `RuntimeError` when the installed library lacks the export. [Audio EQ Cookbook](https://www.w3.org/TR/audio-eq-cookbook/#Biquad_Filter_Formulae)

```python
from portable_dsp_biquad import Biquad, design_band_pass

coefficients = design_band_pass(library_path, sample_rate_hz=48000, center_hz=1200, quality_factor=5)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=2,
            coefficients=coefficients) as band:
    band.process(block)
```

#### Apply the band-pass to a WAV or over local MCP

From the standalone Portable DSP directory, run:

```console
python examples/c-api/portable_dsp_band_pass_wav.py SHARED_LIBRARY voice.wav voice-band.wav --center-hz 1200 --quality-factor 5
```

Use `--describe` to read the input and result schemas without loading the library. Call `portable_dsp_wav_band_pass` on the [local MCP adapter](#apply-high-pass-over-local-mcp) with the same settings:

```json
{"source":"voice.wav","destination":"voice-band.wav","centerHz":1200,"qualityFactor":5}
```

The adapter advertises the operation when the library exposes the band-pass designer and Biquad functions. The CLI and MCP accept mono or stereo PCM16 and packed PCM24 and keep the source sample width, sample rate and frame count. Results for packed PCM24 include `sampleBits: 24`.

Band-pass, notch and peaking EQ also support writing a selected source-frame range. In the CLI, pass `--start-frame` and `--frame-count`. Python uses `start_frame` and `frame_count`, and MCP uses `startFrame` and `frameCount`. The filter processes the preceding frames so the excerpt matches the same range from a full render. Use `--include-clipping` to report clamped samples or `--reject-clipping` to stop export. The equivalent options are `include_clipping` and `reject_clipping` in Python and `includeClipping` and `rejectClipping` in MCP.

For a read-only preview, add `--preview` instead of the destination. Use `--frames-per-window` for per-window measurements and `--describe-preview` for the JSON contract. Python exposes `preview_band_pass_wav`, `preview_notch_wav` and `preview_peaking_eq_wav`. Local MCP exposes `portable_dsp_wav_preview_band_pass`, `portable_dsp_wav_preview_notch` and `portable_dsp_wav_preview_peaking_eq`. The results report input and output peak and RMS, plus optional counts of samples that would clip at export.

Add `--include-input-identities` when previewing to include the WAV digest, filter, center frequency, Q, applicable gain and selection. Save the `inputIdentities` object as JSON and pass it to the export with `--expected-input-identities`. In Python use `include_input_identities` and `expected_input_identities`, or `includeInputIdentities` and `expectedInputIdentities` in local MCP. The export refuses mismatches and checks for a source change again before publishing the output.

#### Filter 24-bit recordings stored in a 32-bit WAV

With Python 3.12 or later, the band-pass, notch, bell EQ, high-pass and low-pass file examples also accept WAVE_FORMAT_EXTENSIBLE PCM with 24 valid bits in a 32-bit container. The same commands and MCP requests write packed PCM24 with the original channel count, sample rate and frame count. The result reports `sampleBits: 24` and `sourceContainerBits: 32`. Each input sample must have zero padding in its lowest eight bits. A full-width 32-bit PCM source is outside this input profile.

#### Discover input and output WAV formats

The filter CLI's `--describe` lists its WAV input formats in `audio` and its output formats in `outputAudio`. The filter MCP adapter and standalone WAV adapter expose the same encoding identifiers in `tools/list` under `_meta["io.github.yoh-nak/portable-dsp-audio"]`. This is optional tool metadata that a client can use before submitting a file.

| Field | How to use it |
|---|---|
| `input.container` and `input.channels` | Match the file container and channel count. |
| `input.encodings` | Match file encodings such as `pcm-s16le` and `pcm-s24le`. A descriptor with one encoding may use `input.encoding`. |
| `input.inputOnlyEncodings` | Match additional input encodings such as `pcm-s24-in-s32le`. |
| `output` | Read the written format bounds. Inspection tools report input capabilities and omit this field. |

The filter descriptor advertises extensible PCM on Python 3.12 and later. [MCP extension metadata](https://modelcontextprotocol.io/specification/2025-11-25/basic/index#_meta)

The C ABI file effects report the same WAV metadata names. In Python 3.12 and later, input.extensibleValidBitsByContainerBits lists 16 in 16, 24 in 24 and 24 in 32. On older Python versions, the descriptors advertise classic PCM16 and packed PCM24. The output.waveFormatTag is 1 and output.encodingByInputEncoding identifies the resulting encoding. The C ABI examples process the stored channel order. The standalone C++ WAV tools publish their own channel-mask restrictions.

### Remove a narrow tone with a notch filter

Use `portable_dsp::design_notch(sample_rate_hz, center_hz, quality_factor)` to suppress a known hum or whistle while preserving nearby material. The center must be strictly between DC and Nyquist. Higher Q makes a narrower notch. Prepare a `Biquad` at the same sample rate and retain it across consecutive blocks. The filter rejects a design whose normalized poles round outside the stable interval. [Audio EQ Cookbook](https://www.w3.org/TR/audio-eq-cookbook/#Biquad_Filter_Formulae)

The optional C ABI symbol `portable_dsp_c_design_notch(48000, 60, 5, &coefficients)` fills the same five-coefficient record used by `portable_dsp_c_biquad_create`. On invalid settings it returns `PORTABLE_DSP_C_INVALID_ARGUMENT` and preserves a supplied record. In a standalone Python application, use the installed shared library as follows.

```python
from portable_dsp_biquad import Biquad, design_notch

coefficients = design_notch(library_path, sample_rate_hz=48000, center_hz=60, quality_factor=5)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=2,
            coefficients=coefficients) as notch:
    notch.process(block)
```

The stereo test `test_portable_dsp_biquad.py SHARED_LIBRARY` passes a 60 Hz tone on one channel and a 120 Hz tone on the other. It measures the last tenth of a second after the filter has settled and compares the output at two block sizes. Choose the notch frequency from the measured source. A single notch targets one frequency.

#### Apply the notch to a WAV or over local MCP

The WAV tool reads the input's sample rate and writes a new PCM16 or packed PCM24 WAV with the same sample width, channels and frame count. This example targets a 60 Hz hum.

```console
python examples/c-api/portable_dsp_notch_wav.py SHARED_LIBRARY voice.wav voice-notch.wav --center-hz 60 --quality-factor 5
```

Use `--describe` for the JSON input and result schemas. In the [local MCP WAV adapter](#apply-high-pass-over-local-mcp), the equivalent request to `portable_dsp_wav_notch` is:

```json
{"source":"voice.wav","destination":"voice-notch.wav","centerHz":60,"qualityFactor":5}
```

The adapter advertises the tool when the installed library exports the notch designer and Biquad processing functions. It uses names in the configured audio directory and creates a new file on success.

### Boost or cut one frequency band

Design a bell EQ for a microphone or instrument track with `portable_dsp::design_peaking_eq(sample_rate_hz, center_hz, quality_factor, gain_db)`. The center is in Hz strictly between DC and Nyquist. The positive quality factor uses the Audio EQ Cookbook's peaking Q; a higher Q makes a narrower bell. Positive gain boosts and negative gain cuts. A zero gain gives exact bypass coefficients. Design and prepare outside the audio callback, at the same sample rate. Nonfinite inputs and settings whose normalized coefficients cannot represent a stable filter are rejected. [Audio EQ Cookbook](https://www.w3.org/TR/audio-eq-cookbook/#Biquad_Filter_Formulae)

```cpp
const auto coefficients = portable_dsp::design_peaking_eq(48000, 1200, 1, 6);
portable_dsp::Biquad filter;
if (!coefficients || !filter.prepare({48000, 1024, 1}, *coefficients)) return 1;
```

The C ABI preview exposes `portable_dsp_c_design_peaking_eq(48000, 1200, 1, 6, &coefficients)` using the existing `portable_dsp_c_biquad_coefficients` type. Use its successful result with `portable_dsp_c_biquad_create`. An invalid argument returns `PORTABLE_DSP_C_INVALID_ARGUMENT` and preserves a supplied output record. In the standalone Python example, design and apply the same band as follows.

```python
from portable_dsp_biquad import Biquad, design_peaking_eq

coefficients = design_peaking_eq(library_path, sample_rate_hz=48000, center_hz=1200,
                                 quality_factor=1, gain_db=6)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=1,
            coefficients=coefficients) as eq:
    eq.process(block)
```

The example `test_portable_dsp_biquad.py SHARED_LIBRARY` measures a steady 1,200 Hz tone at about 1.995 times its source amplitude and compares the Float32 output from two block sizes. Use the new symbol only when the installed preview exports it.

### Apply a bell EQ to a PCM16 or PCM24 WAV

<a name="apply-a-bell-eq-to-a-pcm16-wav"></a>

The WAV tool uses the input file's sample rate to design the filter. It writes mono or stereo PCM16 or packed PCM24 at the original sample width and duration. For example, cut a resonance centered at 1,200 Hz by 6 dB.

```console
python examples/c-api/portable_dsp_peaking_eq_wav.py SHARED_LIBRARY voice.wav voice-eq.wav --center-hz 1200 --quality-factor 2 --gain-db -6
```

Run the same script with `--describe` to obtain the parameter and result schemas without loading the native library. In the [local MCP WAV adapter](#apply-high-pass-over-local-mcp), call `portable_dsp_wav_peaking_eq` with the same settings. Use file names within the configured audio directory.

```json
{"source":"voice.wav","destination":"voice-eq.wav","centerHz":1200,"qualityFactor":2,"gainDb":-6}
```

The adapter advertises the tool when the library exports the EQ designer and the Biquad processing functions. The result reports the input sample rate, channels, frame count and the requested EQ settings. An invalid center for the input rate produces no output. An existing file is preserved.

<a name="c-abi-fir"></a>

### Apply a fixed impulse response through the C ABI

Create a FIR handle with the number of channels, maximum block length and a finite array of coefficients in ascending lag order. The handle copies the coefficients. The caller supplies interleaved Float32, including any trailing silence.

```c
#include <portable_dsp/c_api.h>

int main(void) {
    const double kernel[] = {0.5, 0.25, -0.125};
    portable_dsp_c_fir* filter = 0;
    if (portable_dsp_c_fir_create(48000, 3, 1, kernel, 3, &filter) != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float impulse[] = {1, 0, 0};
    int32_t status = portable_dsp_c_fir_process(filter, impulse, 3, 3);
    portable_dsp_c_fir_destroy(filter);
    return status == PORTABLE_DSP_C_OK &&
           impulse[0] == 0.5f && impulse[1] == 0.25f && impulse[2] == -0.125f ? 0 : 1;
}
```

An invalid size returns INVALID_ARGUMENT. A non-finite input or output outside finite Float32 range returns NUMERIC_ERROR. Either failure preserves the buffer and the filter's history. Use reset to replay from zero history. The FIR symbols are an additive extension to ABI version 1.

#### Filter separate channels through the C ABI

Use `portable_dsp_c_low_pass_process_planar`, `portable_dsp_c_biquad_process_planar` or `portable_dsp_c_fir_process_planar` with one input and output plane per prepared channel. Each plane holds `frames` Float32 samples. A channel may write to its own input plane. Other output overlaps are rejected. All three filters keep separate channel histories when the host switches layouts.

```c
#include <portable_dsp/c_api.h>

int32_t filter_stereo(portable_dsp_c_fir* filter, const float* left, const float* right,
                      float* output_left, float* output_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {output_left, output_right};
    return portable_dsp_c_fir_process_planar(filter, inputs, outputs, frames, 2);
}
```

A dynamic loader can query `low-pass-planar`, `biquad-planar` or `fir-planar`. Supply finite samples to the one-pole low-pass. The biquad and FIR return `PORTABLE_DSP_C_NUMERIC_ERROR` for non-finite input or an out-of-range result and preserve the output and history. The C example measures the impulse response in both channels across layout changes. [Installed C example](examples/c-api/main.c)

<a name="c-abi-compressor"></a>

### Compress a stereo block through the C ABI

Prepare an opaque compressor with the sample rate, maximum block size, channel count and static settings. The library copies the settings. Each Float32 frame uses the same gain for its left and right samples. The detector follows the audio input and retains its envelope across calls.

```c
#include <portable_dsp/c_api.h>
#include <stdio.h>

int main(void) {
    const portable_dsp_c_compressor_settings settings = {0, 2, 0, 0, 0, 0};
    portable_dsp_c_compressor* compressor = 0;
    if (portable_dsp_c_compressor_create(48000, 1, 2, &settings, &compressor) != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float stereo[] = {4, -2};
    int32_t status = portable_dsp_c_compressor_process(compressor, stereo, 1, 2);
    portable_dsp_c_compressor_destroy(compressor);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    printf("%g %g\n", stereo[0], stereo[1]);
    return 0;
}
```

The example prints 2 and −1. Pass the frame count and the exact interleaved sample count. Invalid dimensions return INVALID_ARGUMENT. Non-finite input or output outside finite Float32 range returns NUMERIC_ERROR. Both errors preserve the buffer and envelope. Reset clears the envelope. Serialize calls on a handle and destroy it when finished.

The compressor functions extend ABI version 1. Check that the four symbols exist when dynamically loading an older library. [Settings and diagram](#stereo-compression) · [Installed C example](examples/c-api/main.c)

#### Compress separate stereo channels through the C ABI

Call `portable_dsp_c_compressor_process_planar` with one input and output plane per prepared channel. Provide at least `frames` Float32 samples per plane. An output may share its exact input buffer. Cross-channel or partial overlaps return `PORTABLE_DSP_C_INVALID_ARGUMENT`. A non-finite input or output outside finite Float32 range returns `PORTABLE_DSP_C_NUMERIC_ERROR`. Both failures preserve the output and envelope.

```c
#include <portable_dsp/c_api.h>

int32_t compress_stereo(portable_dsp_c_compressor* compressor,
                        const float* left, const float* right,
                        float* output_left, float* output_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {output_left, output_right};
    return portable_dsp_c_compressor_process_planar(compressor, inputs, outputs, frames, 2);
}
```

The same detector and release history carry over if the host switches between separate channels and interleaved samples. With a threshold of 0 dBFS, ratio 2:1 and immediate attack, one left/right frame of `4, −2` becomes `2, −1`. Dynamic consumers can query `compressor-planar` or look up the optional symbol. [Installed C example](examples/c-api/main.c)

<a id="c-abi-compressor-sidechain"></a>

#### Use a separate detector through the C ABI

Use the same compressor handle and prepare it for the program channel count. The interleaved call takes exact Float32 sample counts for the program and detector. The planar call takes one pointer per channel. The mono or stereo detector and the program share the frame clock, and their buffers stay separate wherever the program is written.

```c
int32_t portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count);
int32_t portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels);
```

A dynamic loader can check `compressor-sidechain` or `compressor-sidechain-planar` and resolve the corresponding symbol. Both calls extend ABI 1. You can switch layouts on the same handle and keep its envelope. Invalid counts or routing return `PORTABLE_DSP_C_INVALID_ARGUMENT`. Invalid sample values or results return `PORTABLE_DSP_C_NUMERIC_ERROR`. Both preserve the output and envelope.

With a threshold of 0 dBFS and a 2:1 ratio, a mono detector sample of −4 gives gain 0.5 and maps a stereo program frame (0.5, −0.25) to (0.25, −0.125). [C](examples/c-api/main.c) · [API](include/portable_dsp/c_api.h)

For per-sample Threshold and Ratio changes, prepare a handle with `portable_dsp_c_compressor_create_with_curve` and an event capacity. Pass ordered `portable_dsp_c_compressor_curve_event` values to `portable_dsp_c_compressor_process_sidechain_curve_planar`. Offsets are relative to each block, and the last successful curve carries into the next call. Event storage is reserved at creation. A dynamic loader can check `compressor-sidechain-curve-planar` and resolve both symbols. [C example](examples/c-api/main.c)

<a name="c-abi-sample-peak-limiter"></a>

### Limit sample peaks through the C ABI

Create a limiter handle with a ceiling in dBFS and release in sample frames. Pass the same handle for successive blocks so the gain can recover across calls. The four functions extend ABI version 1. A dynamic loader can check these symbols when it opens an older library.

```c
#include <portable_dsp/c_api.h>
#include <stdio.h>

int main(void) {
    portable_dsp_c_sample_peak_limiter* limiter = 0;
    if (portable_dsp_c_sample_peak_limiter_create(48000, 1, 2, 0, 2, &limiter) != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float stereo[] = {2, -4};
    int32_t status = portable_dsp_c_sample_peak_limiter_process(limiter, stereo, 1, 2);
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    printf("%g %g\n", stereo[0], stereo[1]);
    return 0;
}
```

The example prints 0.5 and −1. Pass the frame count and the exact number of interleaved Float32 samples. A layout error returns `PORTABLE_DSP_C_INVALID_ARGUMENT`. Non-finite input returns `PORTABLE_DSP_C_NUMERIC_ERROR`. Both preserve the buffer and gain. `reset` restores unity gain. Serialize calls on each handle. [Settings and installed C example](examples/c-api/main.c)

<a name="query-the-lookahead-budget-from-c"></a>

#### Query the lookahead budget from C

An application can query the largest usable lookahead for its stream and history budget with `portable_dsp_c_sample_peak_limiter_max_lookahead_frames`. The query allocates no limiter. `PORTABLE_DSP_C_OK` with a zero result means the stream or budget cannot support positive lookahead. A null result pointer returns `PORTABLE_DSP_C_INVALID_ARGUMENT`.

```c
size_t maximum = 0;
int32_t status = portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    48000, 64, 2, 1024, &maximum);
```

Dynamically loaded hosts can check the `sample-peak-limiter-lookahead-budget` capability before resolving the symbol. This query is additive to ABI 1.

<a name="c-abi-limiter-lookahead"></a>

#### Use a C lookahead limiter

Create the limiter with `portable_dsp_c_sample_peak_limiter_create_lookahead` and a byte budget. Read the startup latency with `portable_dsp_c_sample_peak_limiter_latency_frames`. After the final input, call `portable_dsp_c_sample_peak_limiter_drain` with a positive frame capacity and exactly `capacity_frames * channels` samples until `written` is zero. Only the written frames change. To process another stream after draining starts, reset the handle. Dynamic callers can check the three added symbols. ABI version 1 is unchanged. [Installed C example](examples/c-api/main.c)

##### Drain a C lookahead limiter into separate channels

Use `portable_dsp_c_sample_peak_limiter_process_planar` for separate Float32 inputs and outputs. After the final input, call `portable_dsp_c_sample_peak_limiter_drain_planar`. Allocate room for `capacity_frames` samples in every output plane and keep the planes disjoint. You can drain part of the pending audio as interleaved samples and continue in separate channels.

```c
#include <portable_dsp/c_api.h>

int32_t read_stereo_tail(portable_dsp_c_sample_peak_limiter* limiter,
                         float* left, float* right, size_t capacity, size_t* written) {
    float* outputs[] = {left, right};
    return portable_dsp_c_sample_peak_limiter_drain_planar(limiter, outputs, capacity, 2, written);
}
```

Only the first `written` samples of each plane change. Drain with positive capacity until `written` is zero. Reset the handle before supplying more input after a nonempty drain. Query `sample-peak-limiter-planar` for separated channels and `sample-peak-limiter-lookahead-planar` for the separated tail. The C++ tail method is `SamplePeakLimiter::drain_planar`. [Installed C example](examples/c-api/main.c)

<a name="c-abi-sine-voice"></a>

#### Render an instrument voice from C

Call `portable_dsp_c_sine_voice_create` with sample rate, maximum block frames, channels, attack, release and event capacity. Attack and release are whole frames. Event capacity is 0–65,536 and is allocated at creation. Pass the note events in frame order to `portable_dsp_c_sine_voice_render`, with exactly `frames * channels` writable Float32 samples. The voice overwrites the supplied output and preserves it if any event is invalid.

Use `portable_dsp_c_sine_voice_reset` to clear the sounding note and `portable_dsp_c_sine_voice_destroy` to free the handle. Dynamic callers can check for the four added symbols on ABI 1 libraries. [Installed C example](examples/c-api/main.c)

### Call the installed C library from Python

The Python example loads a library path you supply using ctypes and checks the ABI version before processing. It uses the standard library. Pass the shared library from your installation's lib directory on Linux or macOS, or the DLL from its bin directory on Windows.

```sh
python examples/c-api/portable_dsp_gain.py ./c-abi-install/lib/libportable_dsp_c.so
```

```text
[0.25, -0.25, 0.5, -0.125]
```

To reuse the example in your program, put examples/c-api on its module search path and import FixedGain. Keep the caller's buffer exclusively available during the call.

```python
from array import array
from portable_dsp_gain import FixedGain

gain = FixedGain("./c-abi-install/lib/libportable_dsp_c.so")
samples = array("f", [0.5, -0.5, 1.0, -0.25])
gain.apply(samples, 0.5)
```

FixedGain.apply changes the writable, contiguous, aligned native Float32 buffer in place and returns None. The sample count comes from the buffer. A layout mismatch raises TypeError, a gain rejected by the C function raises ValueError, and an incompatible ABI version raises RuntimeError when the library loads.

#### Keep delay state across Python blocks

Use FixedDelay when consecutive blocks belong to the same stream. It uses the installed C delay interface and the same writable native Float32 buffer layout as FixedGain. The context manager releases the delay handle when the block of Python code ends, including on an exception.

```python
from array import array
from portable_dsp_delay import FixedDelay

with FixedDelay("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
                max_block_frames=3, channels=2, delay_frames=2) as delay:
    first = array("f", [1, -1])
    next_block = array("f", [2, -2, 3, -3, 4, -4])
    delay.process(first)
    delay.process(next_block)
    print(list(first), list(next_block))
```

```text
[0.0, 0.0] [0.0, 0.0, 1.0, -1.0, 2.0, -2.0]
```

FixedDelay.process updates the block in place and returns None. It counts frames from the number of samples and the configured channel count. A partial frame or oversized block raises ValueError and preserves the samples and delay history. Use reset to clear the history, and close to release a handle that was created without a context manager.

##### Use separate delay channels from Python

Check `delay.supports_planar` for the loaded library. `delay.process_planar(inputs, outputs=None)` takes one contiguous native Float32 buffer per channel, with the same frame count in every buffer. Omit `outputs` to update the input buffers. The method returns `None`, shares history with `process`, and raises `ValueError` for invalid routing. Older ABI 1 libraries support the interleaved `process` call.

```python
from array import array
from portable_dsp_delay import FixedDelay

with FixedDelay("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
                channels=2, delay_frames=2) as delay:
    if delay.supports_planar:
        delay.process(array("f", [1, -1, 2, -2]))
        left, right = array("f", [3, 4]), array("f", [-3, -4])
        delay.process_planar((left, right))
        print(list(left), list(right))  # [1.0, 2.0] [-1.0, -2.0]
```

#### Filter consecutive Float32 blocks from Python

The OnePoleLowPass example loads the installed shared library and prepares the same filter as the C example. The cutoff is in hertz. Use one context manager per stream so the history carries through consecutive blocks and the handle is released at the end.

```python
from array import array
from portable_dsp_low_pass import OnePoleLowPass

with OnePoleLowPass("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
                    max_block_frames=2, channels=2, cutoff_hz=12000) as low_pass:
    for block in (array("f", [1, 0]), array("f", [0, 0, 0, 0])):
        low_pass.process(block)
        print([round(value, 6) for value in block])
```

```text
[0.732051, 0.0]
[0.196152, 0.0, 0.052559, 0.0]
```

The filter uses the same writable interleaved Float32 buffer rules and process, reset and close methods as FixedDelay. Invalid cutoff frequencies or block sizes produce ValueError.

#### Process normalized biquad coefficients from Python

The Biquad example accepts five normalized coefficients in the order b0, b1, b2, a1 and a2. It uses the installed C biquad and the same stream ownership rules as the delay and low-pass examples.

```python
from array import array
from portable_dsp_biquad import Biquad

with Biquad("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
            max_block_frames=4, channels=1,
            coefficients=(0.25, 0.5, 0.25, -0.5, 0.25)) as biquad:
    for block in (array("f", [1, 0]), array("f", [0, 0, 0, 0])):
        biquad.process(block)
        print(list(block))
```

```text
[0.25, 0.625]
[0.5, 0.09375, -0.078125, -0.0625]
```

A block with a non-finite sample or a result outside the finite Float32 range raises ArithmeticError. An invalid block size raises ValueError. Both leave the supplied audio and filter history intact.

<a name="python-fir"></a>

#### Filter separate channels from Python

The standalone `OnePoleLowPass`, `Biquad` and `Fir` classes expose `supports_planar` and `process_planar(inputs, outputs=None)`. Pass one contiguous native Float32 buffer per channel, with the same number of frames in each buffer. Omit `outputs` to update the input planes. Each channel keeps its history when switching to or from `process`.

```python
from array import array
from portable_dsp_fir import Fir

with Fir("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
         channels=2, coefficients=(.5, .25, -.125)) as fir:
    if fir.supports_planar:
        impulse = array("f", [1, -2])
        fir.process(impulse)
        left, right = array("f", [0, 0]), array("f", [0, 0])
        fir.process_planar((left, right))
        print(list(left), list(right))  # [0.25, -0.125] [-0.5, 0.25]
```

With an older ABI 1 library, use interleaved `process` when `supports_planar` is false. For biquad and FIR, invalid routing raises `ValueError` and numerical failure raises `ArithmeticError`. A low-pass expects finite input. [Current and old-library tests](examples/c-api/test_portable_dsp_planar_filters.py)

<a name="python-compressor"></a>

#### Compress a stereo buffer from Python

The standalone Compressor context manager uses the installed C ABI. It takes a writable native interleaved Float32 buffer, modifies it in place and releases the handle when the context ends. A block failure preserves both the buffer and the detector envelope.

```sh
python examples/c-api/portable_dsp_compressor.py ./c-abi-install/lib/libportable_dsp_c.so
```

```python
from array import array
from portable_dsp_compressor import Compressor

with Compressor("./c-abi-install/lib/libportable_dsp_c.so",
                sample_rate_hz=48000, max_block_frames=2, channels=2, ratio=2) as compressor:
    frames = array("f", [4, -2, 0.5, -2])
    compressor.process(frames)
    print(list(frames))
```

The first pair becomes (2, −1). The second becomes approximately (0.3535534, −1.4142135). Invalid settings or block sizes raise ValueError. A non-writable or incompatible buffer raises TypeError. A numerical failure raises ArithmeticError. The loader reports a missing compressor API if an older version 1 library lacks its symbols.

[Python client](examples/c-api/portable_dsp_compressor.py) · [C API and settings](#c-abi-compressor)

##### Compress separate channels from Python

Check `compressor.supports_planar` for the loaded library. `compressor.process_planar(inputs, outputs=None)` takes one contiguous native Float32 buffer per channel. All planes must have the same frame count. Omit `outputs` to update the input buffers. The same detector and release envelope carry over to `process`.

```python
from array import array
from portable_dsp_compressor import Compressor

with Compressor("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
                channels=2, ratio=2, release_frames=3) as compressor:
    if compressor.supports_planar:
        left, right = array("f", [4]), array("f", [-2])
        compressor.process_planar((left, right))
        print(list(left), list(right))  # [2.0] [-1.0]
```

Invalid routing raises `ValueError`. Non-finite input or a result outside the finite Float32 range raises `ArithmeticError`. Both leave the output and envelope intact. Older ABI 1 compressor libraries can still use `process` on an interleaved block.

<a id="python-compressor-sidechain"></a>

##### Duck audio with a separate detector from Python

Check `supports_sidechain` for `process_sidechain(samples, detector, detector_channels=1)` and `supports_sidechain_planar` for `process_sidechain_planar(inputs, detector, outputs=None)`. A mono or stereo detector must contain the same number of frames as the program audio.

```python
from array import array
from portable_dsp_compressor import Compressor

with Compressor("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
                channels=2, ratio=2) as compressor:
    music = array("f", [0.5, -0.25, 0.5, -0.25])
    if compressor.supports_sidechain:
        compressor.process_sidechain(music, array("f", [0, -4]))
    else:
        compressor.process(music)
```

All buffers use contiguous native Float32. Writable detector buffers are borrowed without changing their samples. Read-only detector buffers are copied for the duration of the call. Program outputs must be writable and cannot overlap borrowed detector memory. Both layouts share the same envelope on one handle. On older libraries, use the support properties to select ordinary compression.

```sh
python examples/c-api/portable_dsp_compressor.py SHARED_LIBRARY --sidechain
```

Pass `max_events` when creating `Compressor` to reserve space for curve events. Use `CompressorCurveEvent(frame_offset, threshold_db, ratio)` in `process_sidechain_planar(..., events=...)`. Each offset is relative to the current block. `supports_sidechain_curve` reports whether this handle was prepared for events. A handle created without `max_events` can use the older planar sidechain entry point.

```sh
python examples/c-api/portable_dsp_compressor.py SHARED_LIBRARY --curve
```

<a name="python-sample-peak-limiter"></a>

#### Limit sample peaks from standalone Python

Load the installed Portable DSP C library and pass writable interleaved Float32 samples. Keep the same limiter across blocks to preserve release and use the context manager to close it.

```python
from array import array
from portable_dsp_sample_peak_limiter import SamplePeakLimiter

with SamplePeakLimiter("./c-abi-install/lib/libportable_dsp_c.so",
                       sample_rate_hz=48000, max_block_frames=2, channels=2, release_frames=2) as limiter:
    stereo = array("f", [2, -4, 0.25, -0.5])
    limiter.process(stereo)
    print(list(stereo))
```

The first stereo pair becomes (0.5, −1). The second becomes approximately (0.136276, −0.272551). A layout or setting error raises `ValueError`, an incompatible buffer raises `TypeError`, and non-finite input raises `ArithmeticError` while preserving the block and gain. The loader raises `RuntimeError` if the ABI version 1 library lacks limiter symbols. [Python example](examples/c-api/portable_dsp_sample_peak_limiter.py) · [SamplePeakLimiter](#sample-peak-limiter)

<a name="python-limiter-lookahead"></a>

#### Use lookahead from standalone Python

Run `python portable_dsp_sample_peak_limiter.py SHARED_LIBRARY --lookahead` in the C example directory. `LookaheadSamplePeakLimiter` requires a positive `lookahead_frames` and an explicit `max_history_bytes`. Read the delay from `latency_frames`, call `process(samples)` for input, then call `drain(samples)` with writable interleaved Float32 buffers. Each drain returns the number of frames written. After a drain writes audio, reset the limiter before supplying more input. The example reports two frames of latency and two frames of tail. Older ABI 1 libraries can still use `SamplePeakLimiter` when the zero-lookahead symbols are present. [Standalone Python code](examples/c-api/portable_dsp_sample_peak_limiter.py)

##### Process and drain separate limiter channels from Python

Both Python limiter classes provide `supports_planar` and `process_planar(inputs, outputs=None)`. Pass one contiguous native Float32 buffer per channel, all with the same frame count. Omit `outputs` to update the input planes in place. Planar and interleaved calls share the same release state and latency.

```python
from array import array
from portable_dsp_sample_peak_limiter import LookaheadSamplePeakLimiter

with LookaheadSamplePeakLimiter("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=3,
                                channels=2, lookahead_frames=2, max_history_bytes=1024) as limiter:
    if limiter.supports_planar and limiter.supports_planar_drain:
        left, right = array("f", [.5, .5, 4]), array("f", [.25, -.25, 2])
        limiter.process_planar((left, right))
        tail_left, tail_right = array("f", [0, 0]), array("f", [0, 0])
        written = limiter.drain_planar((tail_left, tail_right))
        print(list(tail_left[:written]), list(tail_right[:written]))
```

With `LookaheadSamplePeakLimiter`, check `supports_planar_drain` before calling `drain_planar(outputs)`. It returns frames written and changes only that many samples per channel. Keep the output buffers disjoint. Continue until it returns zero. `drain` and `drain_planar` read the same pending frames, so either can continue after the other. Reset the limiter before new input once a drain writes frames. Older ABI 1 libraries can still use `process` and, when lookahead is available, `drain`.

##### Run a standalone stereo filter and limiter chain

The example applies a 12 kHz one-pole low-pass and a two-frame lookahead limiter to a 48 kHz stereo clip. It borrows the same left and right buffer views for both stages. After input ends, it collects the limiter's pending frames and removes the startup latency from the front. The offline result keeps the input clip's frame count, even when it is shorter than the lookahead.

```sh
python examples/c-api/portable_dsp_planar_chain.py SHARED_LIBRARY --block-frames 3
```

The command prints seven output frames per channel and a linear peak of 1.0. Blocks of 1, 2, 3, 5 and 8 frames produce identical Float32 output with the tested library. The tests compare both channels with a single interleaved render using the same settings. [Standalone Python example](examples/c-api/portable_dsp_planar_chain.py) · [Tests](examples/c-api/test_portable_dsp_planar_chain.py)

<a name="query-the-limiters-memory-budget-from-python"></a>

##### Query the limiter’s memory budget from Python

Call `max_lookahead_frames` before deciding how many frames to pass to `LookaheadSamplePeakLimiter`. A positive result is the native limit in frames. Zero means the stream or budget allows no positive lookahead. `None` means the loaded ABI 1 library lacks the query. Applications can handle that case while continuing to use their existing lookahead settings. Negative integers and values larger than native `size_t` raise `ValueError`.

```python
from portable_dsp_sample_peak_limiter import max_lookahead_frames

maximum = max_lookahead_frames(
    "./c-abi-install/lib/libportable_dsp_c.so",
    sample_rate_hz=48000, max_block_frames=64, channels=2, max_history_bytes=256,
)
```

<a name="run-the-planar-chain-on-a-wav-file"></a>

##### Run the planar chain on a WAV file

```bash
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --ceiling-db -12 --lookahead-frames 6 --max-history-bytes 256 --block-frames 1024
```

Use `--low-shelf HZ DB` and `--high-shelf HZ DB` independently or together. The order is low-pass → low shelf → high shelf → limiter. The center frequency must be above zero and below the input WAV's Nyquist frequency. Python accepts `low_shelf` and `high_shelf` dictionaries with `centerHz` and `gainDb`. MCP accepts the same objects as `lowShelf` and `highShelf` when the loaded library offers the corresponding planar processing. The render report records the requested shelf settings.

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9
```

Add `--preview` and omit the destination to measure the output before writing. The preview uses the same lookahead compensation, rounding and PCM ceiling as the writer. It returns the expected `outputPeakLinear` by channel, output frame count and requested settings. Python provides `preview_planar_chain_wav(library_path, source, **settings)`. The read-only MCP tool `portable_dsp_wav_preview_planar_chain` accepts the same processing settings and returns the report directly. Use `--describe-preview` to inspect its schema.

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --preview --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9
```

To bind the export to the preview, add `--include-input-identities` to the preview and pass the saved JSON to `--expected-input-identities` when exporting. This checks the WAV bytes, shelf settings, ceiling, lookahead and history budget. You can change the block size. Python uses `include_input_identities=True` and `expected_input_identities`. Over MCP, request `includeInputIdentities: true` and pass the returned `inputIdentities` object as `expectedInputIdentities` to the render tool.

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --preview --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9 --include-input-identities > preview.json
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9 --expected-input-identities preview.json
```

This standalone example reads mono or stereo PCM16 and packed PCM24. It uses a cutoff at one quarter of the sample rate. Set a sample ceiling from −120 to 0 dBFS with `--ceiling-db` or the Python `ceiling_db` keyword. The default is −6 dBFS. The WAV writer rounds the limit down to a whole PCM magnitude so the written samples stay within the requested ceiling. Set `--lookahead-frames` and `--max-history-bytes` on the CLI, `lookahead_frames` and `max_history_bytes` in Python, or `lookaheadFrames` and `maxHistoryBytes` over MCP. The defaults are two frames and 1,024 bytes. Latency compensation preserves the input sample rate, channel count and frame count. The receipt includes `latencyFrames` when the lookahead differs from the default. With the native budget query available, CLI and Python errors include the maximum. The MCP adapter reports `invalid_input`. Libraries without the query still check the budget when creating the limiter. Python 3.12 or later can also read extensible 24-in-32 PCM with zero padding bits and write it as packed PCM24. The command prints a JSON report and requires a new output path.

The JSON report includes `outputPeakLinear` in stored channel order. Each value is the largest absolute sample actually written after rounding and limiting, divided by the PCM full scale. An empty file reports zero for every channel.

The Python WAV writer stages output in the destination directory and checks the exact PCM byte count before writing any RIFF pad byte. It publishes the WAV only after that check succeeds. If another process has already created the destination, the writer leaves that file intact.

Run `python examples/c-api/portable_dsp_planar_chain_wav.py --describe` to read the request and result schemas without loading a library. The [local MCP WAV adapter](#run-the-wav-delay-as-a-local-mcp-tool) lists the chain when the library supports planar low-pass processing and lookahead limiting with planar draining. Send WAV names from the configured audio directory. The response includes the new file name and `audioResult.outputPeakLinear`.

```json
{"name":"portable_dsp_wav_planar_chain","arguments":{"source":"input.wav","destination":"filtered.wav","ceilingDb":-12}}
```

To compare the WAV before and after processing, use the example client to connect to a second local MCP server for inspection. The client measures the new file in windows and checks the maximum per channel against the processor receipt. `comparison` contains the before and after peak and RMS values for each window. `inspectionPeakLinear` lists the independently measured output peaks. The client reports an error if the peaks disagree.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio input.wav inspected.wav --planar-chain-ceiling-db -12 --lookahead-frames 6 --max-history-bytes 256 --frames-per-window 1024
```

The client reads the inspector’s advertised window limit and requests successive ranges for longer WAV files. The combined `comparison.windows` keeps the requested window size and absolute frame positions, including the shorter final window.

Add `--summary-only` to get `comparisonSummary` with whole-file peak and RMS before and after processing and their deltas. The client uses the range-summary tool when the inspector advertises it. Older inspectors provide the same totals from a single window. An empty file reports zero for each channel.

Pass `--lookahead-frames` and `--max-history-bytes` alongside `--planar-chain-ceiling-db` to compare the WAV written with a particular lookahead. The comparison works in both windowed and `--summary-only` modes. For a non-default lookahead, `audioResult.latencyFrames` reports the number of compensated startup frames.

When either option is supplied, the comparison client queries the WAV budget before asking the renderer to write a file. If the selected lookahead exceeds the limit, the CLI reports the maximum. If the library cannot report a limit, the renderer checks whether it can prepare the limiter.

The planar comparison checks the local source file’s identity, size and timestamps around rendering and inspection. If those details change, the client stops without reporting comparison measurements. If a change is detected after rendering, the output WAV is already on disk.

<a name="check-the-wavs-lookahead-budget-before-rendering"></a>

##### Check the WAV’s lookahead budget before rendering

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --inspect-budget --max-history-bytes 256 --block-frames 1024
```

Use the same block size and history budget you plan to render with. The command checks the source WAV in bounded blocks and reports its format, frame count and `maxLookaheadFrames` as JSON. A result of `0` means the budget cannot fit any positive lookahead. `null` means the loaded library does not offer the native query. The command takes no output path and creates no file. Python callers can use `inspect_planar_chain_wav_budget(library_path, source, *, block_frames=4096, max_history_bytes=1024) -> dict` from the example module. Preflight checks the declared frame count against the PCM payload and checks the zero padding bits in 24-in-32 PCM. It reads raw PCM in bounded blocks.

For the same preflight over local MCP, call `portable_dsp_inspect_planar_wav_budget` with the WAV name in the server’s audio directory. Its structured response contains the same JSON fields as the CLI. The catalog advertises the tool as read-only alongside the planar renderer.

```json
{"name":"portable_dsp_inspect_planar_wav_budget","arguments":{"source":"input.wav","maxHistoryBytes":256,"blockFrames":1024}}
```

<a name="python-sine-voice"></a>

#### Render the instrument from standalone Python

Run `python portable_dsp_sine_voice.py SHARED_LIBRARY` from the C examples directory. `SineVoice` accepts writable interleaved Float32 storage and a sequence of `SineEvent` values. A note-on contains a block-relative frame, `note-on`, unsigned note ID, frequency in Hz and gain. A note-off uses `note-off`, the same note ID and zero frequency and gain. The context manager releases the native handle.

The example creates two channels, sets a four-frame attack and release, and prints eight left-channel samples using the installed C library. Older ABI 1 libraries report missing sine-voice support when this class is opened. [Standalone Python source](examples/c-api/portable_dsp_sine_voice.py)

Pass `SineEvent(frame, "note-choke", note_id)` to cut the sound at that frame, including during a release. A voice pool can reuse the slot for a later event at the same frame. A library that predates the event raises `ValueError` on render and preserves the samples and instrument state.

Pass `SineEvent(frame, "note-gain", note_id, linear_gain=.25)` to change the held note at the given frame in either `SineVoice` or `SineVoicePool`. The other notes retain their levels. Older ABI 1 libraries reject the event without writing samples.

Pass `SineEvent(frame, "note-frequency", note_id, frequency_hz=6000)` to retune either a single voice or a held voice in a pool. The active phase and envelope continue. A rejected event leaves the buffer and instrument intact, including when the loaded ABI 1 library predates this event.

<a name="c-abi-sine-voice-pool"></a>

#### Use the voice pool from C

The optional C ABI 1 library adds `portable_dsp_c_sine_voice_pool_create`, `render`, `reset` and `destroy`. Pass a `portable_dsp_c_sine_voice_pool_settings` and the same `portable_dsp_c_sine_event` array used by the single voice. The byte budget covers both the pool and C event conversion storage. A rejected render leaves the interleaved output and note state intact. The installed C example tests two simultaneous notes and admits a third once a release ends. [C declaration](include/portable_dsp/c_api.h)

Set `portable_dsp_c_sine_event.kind` to `PORTABLE_DSP_C_SINE_NOTE_CHOKE` to stop the matching note at its frame. Use zero frequency and gain. The C example also checks same-frame reuse of the freed slot. Earlier ABI 1 libraries return `PORTABLE_DSP_C_INVALID_ARGUMENT` for this event and preserve the output.

Use `PORTABLE_DSP_C_SINE_NOTE_GAIN` with zero frequency and `linear_gain` in [0, 1] to set a held note's amplitude at the event frame. The installed C example checks frame 1 at 0.250 after gain and frame 5 at 0.125 during release. The pool example changes only the addressed voice. ABI 1 libraries predating this event reject it with `PORTABLE_DSP_C_INVALID_ARGUMENT` and leave output intact.

Use `PORTABLE_DSP_C_SINE_NOTE_FREQUENCY` with a frequency above zero and below Nyquist, and zero gain. It retunes the held note at its event frame while continuing phase and the envelope. The installed C example uses 6000 Hz and verifies 0.5303301 at frame 2. Earlier ABI 1 libraries reject kind 4 while preserving the output.

#### Render directly into separate C audio channels

A host with separate left and right Float32 buffers can render directly into them. Supply one writable buffer of at least `frames` samples per prepared channel. Keep the buffers, pointer table and events in separate storage. The prepared instrument keeps its note state across blocks, including when a host switches between interleaved and planar output.

Use `portable_dsp_c_sine_voice_render_planar` for a single voice and the code below for a voice pool. Dynamic loaders can check `sine-voice-planar` or `sine-voice-pool-planar` in the C capability list and use the existing interleaved render with a host scratch buffer on older ABI 1 libraries.

```c
#include <portable_dsp/c_api.h>

int32_t render_pool_stereo(portable_dsp_c_sine_voice_pool* pool,
                          float* left, float* right, size_t frames,
                          const portable_dsp_c_sine_event* events, size_t event_count) {
    float* outputs[] = {left, right};
    return portable_dsp_c_sine_voice_pool_render_planar(pool, outputs, frames, 2, events, event_count);
}
```

The C consumer checks two sounding notes across an interleaved-to-planar switch. It also verifies that a rejected buffer overlap or unknown event leaves the output and note state intact. [C consumer](examples/c-api/main.c)

<a name="python-sine-voice-pool"></a>

#### Use multiple voices from standalone Python

`SineVoicePool` takes writable interleaved Float32 and the same `SineEvent` type as `SineVoice`. Set `max_voices`, `max_events` and `max_storage_bytes` before rendering. Older ABI 1 libraries with single-voice support report that the pool API is unavailable.

```python
from array import array
from portable_dsp_sine_voice import SineEvent, SineVoicePool

samples = array("f", [0]) * 16
with SineVoicePool("libportable_dsp_c.so", sample_rate_hz=48000, max_block_frames=8,
                   channels=2, max_voices=2, max_events=2, max_storage_bytes=4096) as instrument:
    instrument.render(samples, (
        SineEvent(0, "note-on", 1, 440, .25),
        SineEvent(0, "note-on", 2, 660, .25),
    ))
```

<a name="sine-voice-program-wav"></a>

#### Render a JSON note program to PCM16 WAV

Use integer sample-frame positions starting at zero. `programVersion` identifies this instrument example’s program contract. Give the sample rate, channels, full output duration in `frames`, attack and release lengths, and an ordered `events` list. Each note-on has a note ID, frequency and linear gain. A note-off uses the same ID. The declared duration includes the time you want to reserve for release.

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_voice_program.json voice.wav
```

The supplied program renders a 48 kHz stereo file with 48,000 frames and four events. Both tested block widths produced the same WAV. The command returns audio dimensions and the event count, and publishes the file only after rendering succeeds. [Program example](examples/c-api/sine_voice_program.json)

Pass the installed shared library to `--describe` to discover whether the JSON program can contain `{"frame": 3, "kind": "note-choke", "noteId": 7}`. The command reads the instrument family and event IDs from the C ABI without rendering audio. An older ABI 1 library without the list uses an isolated audio probe. Use the same library for rendering. `--describe-voice-pool LIBRARY` checks the pool, and `--describe-delay-send LIBRARY` checks the voice used in the send. The library-free descriptors list the common note-on and note-off events.

The descriptor also includes `{"frame": 1, "kind": "note-gain", "noteId": 7, "linearGain": 0.25}` when the selected instrument supports per-note gain. Insert that event between note-on and note-off to change the level of the held note. The PCM16 example produces 8192 at frame 1 and 4096 during release at frame 5. Rendering with one-frame or eight-frame blocks gives identical WAV bytes.

A library with per-note retuning support also lists `{"frame": 1, "kind": "note-frequency", "noteId": 7, "frequencyHz": 6000}`. The event uses absolute Hz below Nyquist and the same sample clock as the other note events. In the example, changing from 12000 Hz at frame 1 preserves phase and gives PCM16 value 17378 at frame 2.

PCM16 is the default for the single voice, delay send and voice pool. Add `--sample-bits 24` to the CLI command or `"sampleBits": 24` to the MCP request to write packed PCM24. The selected width applies to the output file and leaves the note program and frame counts unchanged. A PCM24 result includes `sampleBits: 24`. At 48 kHz, a 12 kHz note at linear gain 2⁻¹⁸ reaches a peak of 32 PCM24 steps. The PCM24 WAV can go directly to the delay, FIR or other PCM24 file processors.

To discover the WAV a sine voice, delay send or voice pool will write, read outputAudio in the CLI descriptor or output in the MCP audio metadata. The waveFormatTag is 1 for classic integer PCM. Select the encoding from encodingBySampleBits with the requested sampleBits, or with the default 16 from the request schema. The program supplies the channel count and sample rate.

<a name="render-sine-voice-pool-wav"></a>

#### Render overlapping notes to PCM16 WAV

Use `--voice-pool` to set the maximum number of voices and native storage budget. The program keeps its absolute sample-frame events and note IDs. Each note can release independently. The renderer rejects a program that exceeds its voice capacity even if the conflict occurs after earlier blocks. It publishes a WAV only after the complete render succeeds. [Three-note program](examples/c-api/sine_chord_program.json)

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe-voice-pool
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_chord_program.json chord.wav --voice-pool 3 4096
```

Native event storage is sized for the block with the most note events. The program still observes the total JSON event limit. A smaller `--block-frames` value can fit a sparse program into the same voice-pool memory budget. Events at the same frame stay together.

<a name="render-sine-delay-send-wav"></a>

#### Write the voice and its delayed send to WAV

Add `--delay-send` with a delay in whole audio frames and two linear gains from 0 to 1. The command sums the generated and delayed branches before converting to PCM16. It writes exactly the program’s requested duration. Include time for both the note release and the delayed signal in `frames`.

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe-delay-send
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_voice_program.json voice-send.wav --delay-send 1920 0.5 0.25
```

<a name="sine-voice-program-over-mcp"></a>

#### Render the note program through local MCP

Call `portable_dsp_wav_sine_voice` with `destination` set to an unused WAV basename in the configured audio directory and `program` set to the JSON object from the linked example. The optional `blockFrames` is a processing size. The tool is listed when the loaded C library exports the sine-voice API. The structured result returns the artifact name and `audioResult.outputFrames` and `audioResult.eventCount`. The Windows stdio test compared the output byte for byte with the direct WAV command using different block sizes. [Program example](examples/c-api/sine_voice_program.json)

At startup the adapter reads the installed C ABI capability list. For older ABI 1 libraries without the list, it runs the same isolated audio probes as the CLI. The sine voice, delay send and voice-pool tool schemas advertise `note-choke` when their respective instruments support it. Check `tools/list` before sending the event. A server whose library does not support it returns `invalid_request` and creates no WAV.

The three sine tools also list `note-gain` when their instruments support per-note gain. Send `linearGain` with the event frame and note ID. A successful call returns the WAV artifact name and its audio metadata. A library that predates this event returns `invalid_request` and leaves the destination unused.

The same tools advertise `note-frequency` when their instruments support per-note retuning. Supply the note ID, event frame and absolute `frequencyHz`. In the MCP test, the frame 3 change from 12 kHz to 6 kHz keeps phase and yields −11585 in PCM16 at frame 4. The older library keeps the earlier operations available.

<a name="render-sine-voice-pool-over-mcp"></a>

#### Render a chord through local MCP

The `portable_dsp_wav_sine_voice_pool` tool accepts an inline `program`, an unused WAV `destination`, `maxVoices` and `maxStorageBytes`. It appears in tool discovery when the installed C library exposes the pool functions. The Windows stdio test confirmed that the one-second chord matched the direct WAV command byte for byte.

<a name="mix-sine-delay-send-over-mcp"></a>

#### Mix a delayed send through local MCP

Choose `portable_dsp_wav_sine_delay_send` to generate and mix in a single call. Supply the same inline `program` and an unused WAV `destination`, plus `delayFrames`, `dryGain` and `sendGain`. The result gives the output basename, frame count and the three mix settings. The Windows stdio test confirmed that this output matched the standalone WAV command byte for byte.

<a name="inspect-sine-voice-over-mcp"></a>

#### Measure the rendered note program

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  ./example-build/portable_dsp_wav_gain ./audio examples/c-api/sine_voice_program.json \
  measured-voice.wav --sine-program --frames-per-window 2400
```

The client passes the WAV basename from the renderer to an independent local inspection server. The JSON report includes per-channel peaks, peak frame positions and RMS for each window. The supplied program has zero peak and RMS in frames 21,600–23,999 and 45,600–47,999. The measured peak reaches 0.25 in both notes.

![Measured left-channel peak and RMS in twenty 50 ms windows](examples/c-api/sine-mcp-measurement.svg)

Add `--sample-bits 24` with `--sine-program` to render and inspect packed PCM24. Both `audioResult` and `inspection` report `sampleBits: 24`. A quiet 48 kHz test note with a peak of 32 PCM24 steps remained measurable in the separate inspector, which reported the same peak frames and RMS as the PCM samples.

<a name="compress-pcm16-wav"></a>

#### Write a compressed PCM16 WAV

Pass the installed library and an unused output path. The tool reads mono or stereo PCM16 in blocks. It retains the detector envelope across blocks and preserves the input sample rate and frame count. PCM16 conversion rounds to the nearest integer and saturates at the PCM16 endpoints. The output becomes visible after all frames succeed.

```sh
python examples/c-api/portable_dsp_compressor_wav.py --describe
python examples/c-api/portable_dsp_compressor_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav compressed.wav --threshold-db=-12.041199826559248 --ratio 2 --release-frames 3
```

The descriptor exposes threshold, ratio, knee, attack, release and makeup as machine-readable fields. The result reports the applied settings, channel count, sample rate and frame counts. The example uses an internal peak detector and writes zero tail frames.

![Three stereo PCM16 frames show the gain reduction persisting during release.](examples/c-api/compressor-wav.svg)

With the example settings, the first stereo pair (16384, −8192) becomes (11585, −5793). The next pair (4096, 2048) becomes (3264, 1632) while the detector envelope falls. Processing one or several frames per block yields identical PCM. [Command source](examples/c-api/portable_dsp_compressor_wav.py)

The CLI and MCP also accept packed PCM24. With Python 3.12 or later, they can read WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container and zero low padding bits. Both inputs produce packed PCM24 at the original sample rate and frame count. The result includes `sampleBits: 24` and adds `sourceContainerBits: 32` for the extensible input.

<a id="compress-wav-with-sidechain"></a>

#### Duck one WAV with another WAV as the detector

Pass an aligned mono or stereo detector WAV with `--sidechain`. Both files need the same sample rate and number of frames. The compressor reads them in matching blocks and uses the detector's linked peak. The result contains the processed program audio.

With a stereo detector, each frame uses the larger absolute sample of its two channels. The resulting gain applies to both program channels. The WAV test switches a full-scale pulse from the right detector channel to the left and verifies the same result as a mono detector with those peaks.

The automated case changes the threshold and ratio on the same frame as the handoff. Both detector layouts produce the same four output frames and replay identically with block lengths of one, two and three frames.

Set `--detector-gain-db=-6.020599913279624` with `--sidechain` to halve the detector amplitude before the linked peak is measured. MCP uses `detectorGainDb` on either sidechain tool. The range is −120 to +24 dB, with 0 dB as the default. Gain is applied to Float32 detector samples without PCM clipping. Both input WAVs remain intact. A nonzero value is saved in `audioResult.detectorGainDb` for replay. Omitting the starting gain or setting it to 0 dB uses unity gain.

Each `curvePlan.events` entry requires an absolute `frame` and at least one of `thresholdDb`, `ratio` or `detectorGainDb`. The selected controls change before that frame is processed. Omitted controls retain their previous values or the initial settings. For example, `{"frame":12000,"detectorGainDb":0}` restores unity detector gain without changing the threshold or ratio.

The distribution capture keeps both detector WAVs, the fixed and automated reports, and native replay receipts. Run `portable_dsp_compare_sidechain_measurements.py --require-detector-handoff CAPTURE` to check the four-frame samples and verify the saved evidence.

Add `--replay-handoff-library LIBRARY` to render all four combinations from their saved settings at block lengths 1, 2 and 3. The summary records the binary used for this replay separately from the binary that originally produced each capture.

Use `--replay-library LIBRARY` to render all retained reports. The short PCM16 cases use blocks of 1 and 2 frames and the 8,201-frame PCM24 case uses 257 and 4,096. `--require-detector-gain` requires the attenuation and boost cases, replayed at 1 and 3 frames. `--require-detector-gain-curve` requires the five-frame capture that switches, holds and returns to unity, replayed at 1, 2 and 5 frames. Add `--require-sparse-detector-curve` to check that a curve containing only the changed controls renders the same WAV as the explicit curve. The sparse report is replayed at 1 and 5 frames. Add `--require-split-detector-curve` to also verify the report that keeps separate input entries at the same frame. It must reproduce the explicit WAV at both block lengths. A complete capture has 29 fresh renders. See `freshReplayBlocks` for the block lengths used per report.

```sh
python examples/c-api/portable_dsp_compressor_wav.py SHARED_LIBRARY music.wav ducked.wav --sidechain key.wav --threshold-db=-18 --ratio 4 --release-frames 2400
python examples/c-api/portable_dsp_compressor_wav.py --describe-sidechain
```

PCM16, packed PCM24 and, with Python 3.12 or later, 24 valid bits in a 32-bit PCM container can be mixed between inputs. The output keeps the program's sample rate, channel count and frame count, and packs 24-bit PCM into three bytes. The result reports detector channels and sample depth. The sidechain descriptor requires the `compressor-sidechain` capability. A mismatched clock, unsupported library or malformed input leaves the destination unpublished.

<a id="compress-wav-with-sidechain-curve"></a>

#### Apply a sidechain curve to a WAV

Pass `--curve-plan` with absolute input frame numbers in ascending order. Separate events may share a frame when they update different controls. For example, `{"frame":2,"thresholdDb":-18}` and `{"frame":2,"detectorGainDb":-6}` are applied together before frame 2. Repeated assignments to the same control in a frame are rejected. The descriptor lists the required C ABI capability. `eventCount` counts the input entries before merging.

Check the inputs and plan before rendering with `python portable_dsp_compressor_wav.py --check-sidechain-curve program.wav key.wav plan.json`. The command needs no DSP library or output path. The MCP tool `portable_dsp_wav_check_sidechain_curve` accepts `source`, `sidechain` and `curvePlan` and returns the same JSON. Both check PCM input, synchronized sample rates and lengths, and the curve bounds. The result includes the original `eventCount`, the distinct `changeFrameCount`, and the first and last change frames.

Use CLI `--include-merged-events` or MCP `includeMergedEvents: true` to return `mergedCurvePlan`. It contains one event per changed frame and preserves the supplied dB values and omitted controls. Pass it directly to `curvePlan` or save it as the JSON for `--curve-plan`.

Use CLI `--include-input-identities` or MCP `includeInputIdentities: true` to return each input WAV's name, byte length and SHA-256. The result also gives `curvePlanSha256` for the original event list encoded as compact UTF-8 JSON with sorted object keys. Formatting differences produce the same digest. Changing an input WAV or the event values changes the corresponding digest.

To render the checked inputs, save the returned `inputIdentities` object to a JSON file and pass it with `--expected-input-identities`. For MCP, pass that object as `expectedInputIdentities` to `portable_dsp_wav_sidechain_curve`. A different curve or WAV is rejected before rendering. The writer checks again before publishing the output. If you substitute `mergedCurvePlan`, check that plan to obtain its own identity first.

For fixed sidechain compression, run `portable_dsp_compressor_wav.py --check-sidechain PROGRAM.wav DETECTOR.wav` with Python or call the MCP tool `portable_dsp_wav_check_sidechain` with `source` and `sidechain`. Both check PCM, sample rate and frame count without producing a WAV. Save the returned `inputIdentities` object for `--expected-input-identities`, or pass it as `expectedInputIdentities` to `portable_dsp_wav_sidechain_compressor`. It contains only `program` and `detector`, which can also come from a measurement report.

```json
{"events":[{"frame":2,"thresholdDb":-24,"ratio":6}]}
```

```sh
python examples/c-api/portable_dsp_compressor_wav.py SHARED_LIBRARY music.wav ducked.wav --sidechain key.wav --curve-plan plan.json --threshold-db=-18 --ratio 4
python examples/c-api/portable_dsp_compressor_wav.py --describe-sidechain-curve
```

<a name="compress-wav-over-mcp"></a>

#### Compress PCM16 WAV over local MCP

The optional PCM16 server lists `portable_dsp_wav_compressor` when the installed C library exports the compressor API. Start it with the library and a trusted audio directory. The server uses the same WAV processor as the command-line example.

```sh
python -B examples/c-api/portable_dsp_delay_wav_mcp.py ./c-abi-install/lib/libportable_dsp_c.so ./audio
```

Call `tools/list` to see the units, limits and defaults. With `dry.wav` in the audio directory, send this `tools/call` request.

```json
{
  "name": "portable_dsp_wav_compressor",
  "arguments": {
    "source": "dry.wav",
    "destination": "compressed.wav",
    "thresholdDb": -12.041199826559248,
    "ratio": 2,
    "releaseFrames": 3
  }
}
```

`artifact.name` gives the new file name. `audioResult` reports the applied settings, rate, channels and frame counts. The test below compares the whole WAV with the direct CLI using different block sizes. An occupied name returns `output_open`. A rejected request leaves the existing files intact. [MCP test](examples/c-api/test_portable_dsp_delay_wav_mcp.py)

When the library supports external detection, `tools/list` includes `portable_dsp_wav_sidechain_compressor`. With the curve extension it also lists `portable_dsp_wav_sidechain_curve`. Supply the program and detector WAV names from the configured audio directory. Send the curve inline as `curvePlan`. Its frame numbers count from the start of the input WAV.

```json
{
  "name": "portable_dsp_wav_sidechain_curve",
  "arguments": {
    "source": "dry.wav",
    "sidechain": "key.wav",
    "destination": "ducked.wav",
    "thresholdDb": -18,
    "ratio": 4,
    "curvePlan": {"events": [{"frame": 2, "thresholdDb": -24, "ratio": 6}]}
  }
}
```

<a name="measure-wav-compression"></a>

#### Measure compression with a second MCP connection

This workflow calls the compressor first, then sends the input file name and returned artifact name to the existing WAV inspector. Its JSON report includes per-channel peak and RMS values for aligned windows. Both sessions use the same audio directory.

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./audio dry.wav compressed.wav \
  --threshold-db=-12.041199826559248 --ratio 2 --release-frames 3 --frames-per-window 2
```

The sidechain report also includes `fileIdentities` for the program, detector and output. Each entry records the WAV name, byte length and SHA-256 digest of the complete file. The client passes the input identities to the renderer and rechecks all three files after measuring. The renderer checks the input digests before processing and checks for file changes again before publishing the WAV. A detected change prevents the report from being returned.

Automated reports also carry `curvePlanSha256`. It covers the ordered events in `sidechain.curvePlan` with sorted JSON keys and compact UTF-8 encoding, so reformatting the report preserves the checksum. The verifier checks it before replay. Older reports without this field can still be verified against their WAVs.

Use `--require-curve-digest` with `portable_dsp_compare_sidechain_measurements.py` to require this field in every automated report in a capture. The distribution workflow uses it for new captures.

Use `--require-producer-binaries` to check the retained library and WAV inspector against the lengths and SHA-256 hashes in `producer.json`. The comparison reads those files as bytes. A fresh render uses the local C ABI library selected with `--replay-library`.

Verify a saved report and the three WAVs using only Python's standard library. Pass the directory holding the WAVs as the second argument. The check confirms their byte identities. The result does not attest to the measured amplitudes or the report's authorship.

```sh
python examples/c-api/portable_dsp_wav_identity.py report.json ./audio
```

Add `--verify-levels` to recompute the saved peak and RMS windows and their differences directly from the program and output WAVs. This works with PCM16, packed PCM24, and 24-in-32 PCM where the Python WAV reader supports it.

The same check confirms that the detector matches the program's sample rate and frame count, that the output uses the expected packed PCM width, and that the reported stream metadata matches the files.

Use `--replay-library` to render again from the saved compressor settings and curve plan with an installed Portable DSP library. This checks the saved levels first, then compares the recreated WAV byte for byte. It renders into a temporary directory.

```sh
python -S examples/c-api/portable_dsp_wav_identity.py report.json ./audio --replay-library LIBRARY
```

Repeat `--replay-block-frames` to check the same saved render at several processing block lengths. A change at a block boundary must land on the same sample.

```sh
python -S examples/c-api/portable_dsp_wav_identity.py report.json ./audio --replay-library LIBRARY \
  --replay-block-frames 257 --replay-block-frames 4096
```

The WAV distribution test replays 8,201 mono frames from both PCM24 source containers in two 4,100-frame windows and a one-frame tail. The rendered packed PCM24 must match byte for byte, and the verifier must reject a modified RMS or an omitted final frame.

To reproduce the one-frame change with a known input, create a new fixture directory and measure its three-frame program against the mono detector. Frame 1 is the second frame. At that frame the left peak and RMS fall from 0.5 to 0.0625.

```sh
python -S examples/c-api/portable_dsp_sidechain_fixture.py ./sidechain-fixture
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./sidechain-fixture program.wav ducked.wav \
  --threshold-db=-12.041199826559248 --ratio 2 --frames-per-window 1 \
  --sidechain detector.wav --curve-plan ./sidechain-fixture/curve.json > ./sidechain-fixture/report.json
python -S examples/c-api/portable_dsp_wav_identity.py ./sidechain-fixture/report.json ./sidechain-fixture
```

The SDK distribution workflow verifies the retained WAVs again and uploads them with `curve.json`, `fixed.json` and `automated.json` in the `portable-dsp-sidechain-measurement-*` artifacts for Linux, Windows and macOS.

The `portable-dsp-sidechain-comparison` job reads the three platform artifacts, recomputes each one-frame peak and RMS directly from PCM16, and compares the rendered samples across platforms. Run the same verifier offline by passing the extracted artifact directories.

```sh
python -S examples/c-api/portable_dsp_compare_sidechain_measurements.py ./linux ./windows ./macos
```

Current CI artifacts also contain `pcm24-automation/`. Use `--require-pcm24-automation` to compare the 8,201-frame input, detector and output WAVs, the six-event curve, and the recorded replays at 257 and 4,096 frames per block.

The `producer.json` record includes the Git commit, platform, architecture and SHA-256 of the installed DSP library and WAV inspector. The CI comparison checks that every capture reports the checkout commit and that Linux, Windows and macOS are each represented.

Add `--require-producer-library` with the path to `producer.json` to check the replay library's byte length and SHA-256 before loading it. The library can be renamed or moved.

The CI artifact includes the three replay results in `library-replays/`. The comparison checks each result's library hash, block lengths and output identity against the producer record and the saved measurement.

```sh
python -S examples/c-api/portable_dsp_wav_identity.py ./capture/fixed.json ./capture \
  --replay-library LIBRARY --require-producer-library ./capture/producer.json
```

For a sidechain measurement, add `--sidechain key.wav`. Add `--curve-plan plan.json` to measure a frame-addressed curve. Use `--frames-per-window 1` to see the exact sample where the threshold and ratio change. The report records the detector name and the submitted curve plan alongside the program's before-and-after peaks and RMS.

The comparison uses the same source frame range on the two files. Export completes before measurement. If measurement fails, the exported WAV is available by its requested output name.

On the verification fixture, the first two frames on the left channel peak at 1 before processing and 0.5 afterward.

![Left-channel peak and RMS before and after compression](examples/c-api/compressor-mcp-measurement.svg)

<a name="limit-peak-in-pcm16-wav"></a>

#### Limit peaks in a PCM16 WAV

Pass a mono or stereo PCM16 WAV and an unused output path. The output keeps the sample rate and frame count. The result includes the requested ceiling and the actual integer limit in `ceilingPcm16`.

```sh
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py --describe
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav limited.wav --ceiling-db=-1 --release-frames 3
```

At −1 dBFS the integer amplitude limit is 29,204. A full-scale pair (32767, −32768) becomes (29204, −29204). The limiter bounds the rounded samples so the file stays within the ceiling. At 0 dBFS it preserves the PCM16 endpoints, and at −120 dBFS the output samples are zero. The file becomes visible after successful processing. [WAV limiter source](examples/c-api/portable_dsp_sample_peak_limiter_wav.py)

Both limiter modes support packed PCM24 in the CLI and MCP. With Python 3.12 or later they also accept WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container and zero low padding bits. Both inputs produce packed PCM24 at the original sample rate and frame count. For PCM24, the result reports `sampleBits: 24` and the integer ceiling as `ceilingPcm24`. The extensible input also reports `sourceContainerBits: 32`. At half scale the ceiling is 4,194,304. A requested ceiling between integer steps is rounded down in magnitude so output samples stay within it.

<a name="limit-wav-lookahead"></a>

#### Compensate lookahead in a PCM16 WAV

With two frames of lookahead, the processor emits two silent frames at startup. The WAV command skips them and moves the two drained frames into the end of the file. Input and output keep the same sample rate and frame count. `latencyFrames` reports the compensated delay, and `tailFrames` is 0 because the output has no appended frames.

```sh
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py --describe-lookahead
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav limited.wav --ceiling-db=-1 --lookahead-frames 2 --max-history-bytes 1024
```

For a three-frame stereo input at a ceiling of half scale, the measured output was `(4096, −2048)`, `(2048, −2048)`, `(-16384, 8192)` across all tested block sizes. [WAV limiter source](examples/c-api/portable_dsp_sample_peak_limiter_wav.py)

<a name="limit-wav-over-mcp"></a>

#### Limit PCM16 sample peaks over local MCP

Run the existing PCM16 stdio server with the installed shared library and the audio directory. When the library exports the limiter functions, `tools/list` returns `portable_dsp_wav_sample_peak_limiter`. Its input uses file names in the configured directory.

```json
{
  "name": "portable_dsp_wav_sample_peak_limiter",
  "arguments": {
    "source": "dry.wav",
    "destination": "limited.wav",
    "ceilingDb": -1,
    "releaseFrames": 3
  }
}
```

The result gives `artifact.name` and an `audioResult` with `ceilingPcm16`, frame counts and settings. This call uses the same renderer as the CLI and preserves existing files.

<a name="limit-wav-lookahead-over-mcp"></a>

#### Limit a WAV with lookahead over local MCP

The local PCM16 server lists `portable_dsp_wav_sample_peak_limiter_lookahead` when its library provides positive-lookahead creation, latency and draining. The earlier zero-lookahead tool is still available on libraries that support it.

```json
{
  "name": "portable_dsp_wav_sample_peak_limiter_lookahead",
  "arguments": {
    "source": "dry.wav",
    "destination": "limited.wav",
    "ceilingDb": -1,
    "lookaheadFrames": 2,
    "maxHistoryBytes": 1024
  }
}
```

The artifact names the WAV written in the configured audio directory. In `audioResult`, `latencyFrames` reports the compensated delay, `sourceFrames` equals `outputFrames`, and `tailFrames` is 0. The same settings produce exactly the same WAV bytes as the CLI in the test. [MCP server](examples/c-api/portable_dsp_delay_wav_mcp.py)

#### Apply a fixed impulse response from Python

Fir loads the installed shared library, copies the coefficient sequence into a prepared processor and applies the kernel to writable native Float32 buffers. The Python example keeps one processor across both blocks.

```python
from array import array
from portable_dsp_fir import Fir

with Fir("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
         max_block_frames=2, channels=1, coefficients=(0.5, 0.25, -0.125)) as fir:
    impulse = array("f", [1])
    tail = array("f", [0, 0])
    fir.process(impulse)
    fir.process(tail)
    print([*impulse, *tail])
```

```text
[0.5, 0.25, -0.125]
```

An older ABI version 1 library may lack the FIR symbols. In that case construction raises RuntimeError. A block with an invalid size raises ValueError. Non-finite input or output outside the finite Float32 range raises ArithmeticError. Either block failure preserves the samples and the prepared history.

<a name="fir-wav"></a>

#### Apply a fixed impulse response to a PCM16 WAV

Pass a JSON array of finite coefficients in increasing tap order. The CLI reads a mono or stereo PCM16 WAV and writes a new file at the same sample rate. Use the tail option to include the last kernel response. A nonempty input gains one fewer frame than the number of coefficients. An empty input stays empty.

```sh
python -B examples/c-api/portable_dsp_fir_wav.py --describe
python -B examples/c-api/portable_dsp_fir_wav.py c-abi-install/lib/libportable_dsp_c.so \
  input.wav filtered.wav --coefficients-json '[0.5, 0.25, -0.125]' --include-tail
```

The descriptor exposes the coefficient array, tail option and result fields without opening a file or loading the shared library. For one mono PCM16 input sample of 16384, the output is 8192, 4096 and −2048. The JSON result reports one input frame, three output frames, two tail frames and three coefficients.

The tool rejects an occupied destination. A failed input decode or numeric error removes the staged output and leaves the input intact.

The CLI and MCP also accept packed PCM24 and, with Python 3.12 or later, WAVE_FORMAT_EXTENSIBLE with 24 valid bits and zero low padding bits in a 32-bit container. Both inputs yield packed PCM24, including the optional FIR tail. The result adds `sampleBits: 24` and reports `sourceContainerBits: 32` for the extensible input.

#### Discover and apply WAV FIR over MCP

The PCM16 stdio adapter offers portable_dsp_wav_fir when the installed library exports the FIR functions. A client calls tools/list to get the coefficient and tail schema, then passes WAV file names in the configured audio directory.

```json
{
  "name": "portable_dsp_wav_fir",
  "arguments": {
    "source": "input.wav",
    "destination": "filtered.wav",
    "coefficients": [0.5, 0.25, -0.125],
    "includeTail": true
  }
}
```

The reply contains the new artifact name and the frame and coefficient counts. A numerical failure returns processing_failed and leaves no output artifact. A library that lacks FIR leaves this operation out of discovery.

<a name="fir-mcp-analysis"></a>

#### Measure the original range and the FIR tail

The workflow client uses two MCP sessions. The processor returns the new WAV name. The inspection session compares peak and RMS over the original frame range, then measures the appended tail separately. With no tail, tailInspection is null.

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./audio input.wav filtered.wav \
  --coefficients-json '[0.5, 0.25, -0.125]' --frames-per-window 2
```

For a mono PCM16 input of 16384 followed by zero, the file contains 8192, 4096, −2048 and zero. Here are the linear measurements rounded to six decimal places.

```text
                 Frames    Peak       RMS
Input prefix       0–1     0.500000   0.353553
Output prefix      0–1     0.250000   0.197642
Output tail        2–3     0.062500   0.044194
```

#### Delay a PCM16 WAV from Python

The offline example reads a mono or stereo PCM16 WAV in blocks, applies the installed C delay and writes a new WAV with the same sample rate and channel count. By default it keeps the original number of frames. Set --include-tail to append the delay tail for a nonempty source.

```python
import struct
import wave

with open("delay-input.wav", "xb") as file, wave.open(file, "wb") as audio:
    audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    audio.writeframes(struct.pack("=6h", -32768, 32767, 16384, -1200, 1, -1))
```

```sh
python examples/c-api/portable_dsp_delay_wav.py ./c-abi-install/lib/libportable_dsp_c.so delay-input.wav delayed.wav --delay-frames 2 --block-frames 2
python examples/c-api/portable_dsp_delay_wav.py ./c-abi-install/lib/libportable_dsp_c.so delay-input.wav delayed-with-tail.wav --delay-frames 2 --block-frames 2 --include-tail
```

```text
Input              (-32768, 32767)  (16384, -1200)    (1, -1)
Same length        (0, 0)           (0, 0)            (-32768, 32767)
Tail included      (0, 0)           (0, 0)            (-32768, 32767)  (16384, -1200)  (1, -1)
```

The command returns a JSON frame count report after creating the output. It leaves the input bytes intact and publishes the output only after writing the complete WAV. An existing destination is refused. The output has a standard PCM header and omits ancillary metadata.

The same CLI and MCP operation also accept packed PCM24. With Python 3.12 or later they accept WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container and zero low padding bits. Both 24-bit inputs produce packed PCM24, including any requested tail. The receipt adds `sampleBits: 24` and, for the extensible input, `sourceContainerBits: 32`. Full-width PCM32 remains outside the accepted input profile.

#### Discover the WAV delay parameters

Run --describe to get the JSON descriptor before selecting a library or opening a WAV. The descriptor names the operation, its required backend ABI and the accepted audio format. It includes inputSchema for the request parameters and outputSchema for the successful frame count report.

```sh
python examples/c-api/portable_dsp_delay_wav.py --describe
```

delayFrames is a positive whole-frame count. blockFrames defaults to 4096 and includeTail defaults to false. The shared library path is supplied when launching a render and is outside the request schema. Loading the library for processing checks the ABI version and the delay functions.

#### Run the WAV delay as a local MCP tool

The optional stdio adapter exposes the same WAV delay descriptor and renderer. Install the pinned MCP dependencies in a Python 3.12 environment, then configure the client to launch the adapter with the installed shared library and an existing directory you control for audio files.

```sh
python -m pip install --only-binary=:all: -r examples/standalone/requirements-mcp.txt
python examples/c-api/portable_dsp_delay_wav_mcp.py ./c-abi-install/lib/libportable_dsp_c.so ./audio
```

Place the example delay-input.wav in that directory. Request the tool with file names relative to the configured directory. Use plain WAV names and choose a new destination.

```json
{"name":"portable_dsp_wav_delay","arguments":{"source":"delay-input.wav","destination":"delayed-with-tail.wav","delayFrames":2,"blockFrames":2,"includeTail":true}}
```

```json
{"artifact":{"name":"delayed-with-tail.wav","mediaType":"audio/wav"},"audioResult":{"sampleRateHz":48000,"channels":2,"sourceFrames":3,"outputFrames":5,"delayFrames":2,"tailFrames":2}}
```

Use artifact.name to locate the new WAV in the configured directory. The adapter returns a structured error for an existing destination, an invalid name or unreadable input.

#### Measure the peak shift after a delay

The client example opens two local MCP sessions. It renders the delay with its tail, then passes the returned artifact.name and audioResult.outputFrames to the WAV inspection tool. Build the standalone WAV executable and place the earlier delay-input.wav in the shared audio directory.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio delay-input.wav inspected-delay.wav --delay-frames 2
```

The report includes the frame accounting and the first peak frame in each channel for both files. In the example the original peaks occur at frame 0 and the delayed peaks at frame 2. An empty file or a silent channel has a null peak and a null difference.

```json
{"sourcePeakFrames":[0,0],"outputPeakFrames":[2,2],"peakFrameDelta":[2,2]}
```

## Filter a Float32 stream with a one-pole low-pass

Use OnePoleLowPass in an application that needs a simple low-pass filter on an audio stream. Prepare one instance with the sample rate, maximum block size in frames, channel count and cutoff frequency in hertz. A cutoff strictly between zero and half the sample rate sets the frequency where the gain is approximately −3 dB. The DC gain is one.

```cpp
#include <portable_dsp/one_pole_low_pass.hpp>

int main() {
    portable_dsp::OnePoleLowPass low_pass;
    if (!low_pass.prepare({48000, 2, 2}, 12000)) {
        return 1;
    }

    float block_a[]{1, 0};
    float block_b[]{0, 0, 0, 0};
    return low_pass.process(block_a, 1) && low_pass.process(block_b, 2) ? 0 : 1;
}
```

The example sends an impulse to the left channel and silence to the right. The left channel decays across both blocks, and the independent right channel stays at zero.

```text
Frame              0           1           2
Left output        0.732051    0.196152    0.052559
Right output       0           0           0
```

Keep the instance for consecutive Float32 blocks. Use process for interleaved samples, or process_planar for per-channel buffers. For separate planar inputs and outputs, an output may exactly reuse its own input buffer. Other input/output overlaps and overlaps between outputs are invalid.

Prepare and reset outside the audio callback. Processing allocates no memory and returns false on invalid block arguments before updating samples or history. Pass finite samples and serialize calls on the same instance.

### Change the low-pass cutoff while processing a stream

In a C++ instrument or effect, split the block at the parameter change and call `OnePoleLowPass::set_cutoff(double cutoff_hz) noexcept` on the prepared instance between processing calls. It returns a Boolean. The new cutoff applies to the next frame and each channel retains its previous filter history. The update allocates no memory. The host chooses the sample offset and serializes the calls.

The cutoff must be strictly between zero and half the prepared sample rate. An unprepared instance or an invalid cutoff returns false and preserves the filter state. Use `reset()` to clear history while retaining the current cutoff. Use `prepare()` when the stream configuration changes. This endpoint is part of the C++ API.

```sh
portable_dsp_planar_effect_chain --retune
```

The example feeds one impulse at 48 kHz. The first sample uses a 12 kHz cutoff. The following frames use 6 kHz and continue the impulse decay. The test compares the result to the expected response in both channels, including a switch from one-frame blocks to larger blocks. [C++ consumer](examples/standalone/filter_and_limit_stereo.cpp)

#### Change the cutoff through C and Python

The optional `low-pass-retune` capability extends C ABI 1. A dynamic host can query the capability ID and resolve `portable_dsp_c_low_pass_set_cutoff`. Call it between processing blocks. The next frame uses the new cutoff and the filter retains its channel history in either layout. An invalid cutoff or null handle returns `PORTABLE_DSP_C_INVALID_ARGUMENT`.

```c
int32_t portable_dsp_c_low_pass_set_cutoff(portable_dsp_c_low_pass* filter, double cutoff_hz);
```

In Python, check `low_pass.supports_retune`, then call `low_pass.set_cutoff(6000)` between blocks. With an older library, use the prepared fixed cutoff. The example changes from 12 kHz to 6 kHz after the first sample, and the next left-channel sample is approximately 0.346551.

```sh
python examples/c-api/portable_dsp_low_pass.py SHARED_LIBRARY --retune
```

[`portable_dsp_low_pass.py`](examples/c-api/portable_dsp_low_pass.py)

#### Change the low-pass cutoff at a WAV frame

The WAV example uses the initial cutoff through the frame before `--change-frame`. The zero-based change frame and later samples use `--target-cutoff-hz` while keeping the filter history. The change frame must be inside the source WAV. Invalid input leaves the destination unpublished.

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav output.wav --cutoff-hz 12000 --change-frame 24000 --target-cutoff-hz 6000
```

Use `--describe-retune` to read the request and result schema. The local MCP server discovers `portable_dsp_wav_low_pass_retune` when the library exposes `low-pass-retune`. The tool uses `cutoffHz`, `changeFrame` and `targetCutoffHz`, and returns the effective values with the usual WAV metadata.

#### Schedule cutoff changes in a WAV

Supply a JSON array of changes through `--cutoff-plan`. Each entry gives a zero-based source frame and a cutoff in hertz. Frames must be strictly increasing and inside the input. Each cutoff takes effect at its frame while the filter keeps its history. In this example a 48 kHz file must have at least 48,001 frames.

```json
[
  {"frame": 24000, "cutoffHz": 6000},
  {"frame": 48000, "cutoffHz": 3000}
]
```

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav output.wav --cutoff-hz 12000 --cutoff-plan changes.json
```

The local MCP tool `portable_dsp_wav_low_pass_plan` accepts the same array in `changes`. Run the CLI with `--describe-plan` to read its schema. Both interfaces return the applied changes with the WAV metadata.

To save a selection, add `--start-frame` and `--frame-count` to the `--cutoff-plan` command, or pass `startFrame` and `frameCount` to the MCP tool. Cutoff changes remain at their original source frames. The filter processes the preceding audio so the excerpt matches those frames of a full render. The result reports the whole input as `sourceFrames` and the excerpt length as `outputFrames`.

Use the read-only MCP tool `portable_dsp_wav_preview_low_pass_plan` to measure per-channel linear peak and RMS before and after filtering. It takes the same cutoff plan and source-frame selection as the renderer. Set `framesPerWindow` for up to 256 windows and `includeClipping` to count clipped output samples. The result uses the same PCM rounding as the WAV renderer and creates no file.

Use the CLI with no destination, or run it with `--describe-preview` to print the schema.

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav --preview --cutoff-hz 12000 --cutoff-plan changes.json --start-frame 2400 --frame-count 2400 --frames-per-window 1200
```

For a checked export, request `includeInputIdentities` in MCP or `--include-input-identities` on the CLI. Pass the returned `inputIdentities` object as `expectedInputIdentities` in MCP, or save the object as JSON and pass its path to `--expected-input-identities`. The check covers the WAV name and bytes, the normalized initial cutoff and schedule, and the effective source frame range. A mismatch leaves the destination absent.

The cutoff-plan and gain-plan previews report `sampleBits: 24` for both packed PCM24 and 24 valid bits in a 32-bit WAV container. The latter adds `sourceContainerBits: 32`. Levels use the 24-bit sample scale in both cases.

To verify an excerpt, run the comparison below. It checks the output PCM against the same frames of a full render and recomputes the preview levels from the WAV samples. The JSON report includes the measurements and hashes of both renders. The temporary WAVs are removed after the comparison. Pass `--reference-library PATH` to render the full WAV with a separate C ABI build.

```sh
python examples/c-api/verify_low_pass_excerpt.py SHARED_LIBRARY input.wav changes.json --cutoff-hz 12000 --start-frame 2400 --frame-count 2400 --frames-per-window 1200 > comparison.json
```

SDK distribution checks save `source.wav`, `plan.json` and `comparison.json` for Linux, Windows and macOS. Replay a downloaded `portable-dsp-low-pass-excerpt-*` directory with an installed library. Replay verifies both WAV hashes and the measured peak and RMS in every saved window.

```sh
python examples/c-api/low_pass_excerpt_evidence.py replay SHARED_LIBRARY portable-dsp-low-pass-excerpt-linux
```

<a name="measure-a-cutoff-plan-and-plot-the-result"></a>

### Measure a cutoff plan and plot the result

Use a WAV, the same JSON plan, the installed shared library and the built `portable_dsp_wav_gain` inspector. The bars show measured peaks and the horizontal lines show measured RMS for each window. Orange markers show the cutoffs on the processed panel. The example can use PCM16 input and leaves the source WAV intact.

[Measured stereo example](examples/c-api/low-pass-plan-preview.svg). At 48 kHz the 200 Hz tone in channel 1 stays near its original level. The 8 kHz tone in channel 2 drops as the cutoff changes from 16 kHz to 3 kHz and then to 1 kHz.

```sh
python examples/c-api/preview_low_pass_plan.py SHARED_LIBRARY WAV_INSPECTOR input.wav changes.json levels.svg --cutoff-hz 12000 --window-frames 1200
```

<a name="apply-a-frame-gain-plan-to-a-wav"></a>

### Apply a frame gain plan to a WAV

Use a JSON object with `initialGain` and strictly ordered `events`. Each event specifies the zero-based input `frame`, a target `linearGain`, and `rampFrames`. A zero-length ramp changes the gain on its event frame. A positive ramp advances on the event frame and reaches its target on the last ramp frame. A later event can interrupt the ramp.

```json
{"initialGain":0.25,"events":[{"frame":2,"linearGain":0.5,"rampFrames":0},{"frame":3,"linearGain":1,"rampFrames":4}]}
```

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY input.wav output.wav --gain-plan gain.json
```

For MCP, call `portable_dsp_wav_gain_plan` with the same JSON object under `gainPlan`. The tool is listed when the installed C library supports `gain-ramp`. Use the CLI’s `--describe` to read the parameter schema without loading the library.

```json
{"source":"input.wav","destination":"output.wav","gainPlan":{"initialGain":0.25,"events":[{"frame":2,"linearGain":0.5,"rampFrames":0},{"frame":3,"linearGain":1,"rampFrames":4}]}}
```

Before rendering, call `portable_dsp_wav_check_gain_plan` with `source` and `gainPlan`, or run the command below. The check reads the PCM, validates the schedule against the source WAV, and returns the stream dimensions and `lastEventEndFrameExclusive`. That value is one frame past the last step or the last frame of the final ramp, and is zero for an empty schedule.

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py --check input.wav --gain-plan gain.json
```

To measure the effect before saving, call `portable_dsp_wav_preview_gain_plan` with `source` and `gainPlan`, or use the command below. It runs the native gain plan and returns per-channel sample peak and RMS before and after the plan. The after values include the same PCM rounding and clipping as the WAV renderer. The operation creates no output file.

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py --preview SHARED_LIBRARY input.wav --gain-plan gain.json
```

For a time breakdown, add `--frames-per-window 2400` or set `framesPerWindow` to `2400` in MCP. At 48 kHz this gives 50 ms windows. `windows` contains up to 256 consecutive ranges from the first measured frame, including a shorter final range when needed. The whole-file levels remain available in the same result.

For just part of the WAV, pass `--start-frame 48000 --frame-count 24000` or MCP `startFrame: 48000` and `frameCount: 24000`. The report covers that source range while processing the original timeline, so a ramp started earlier continues inside the range. Window positions are absolute source frames. Omit the count to measure to the end.

To save the selected audio, pass the same range to the render command or to `portable_dsp_wav_gain_plan`. The result reports the full input length as `sourceFrames` and the excerpt length as `outputFrames`. `rejectClipping` applies to the frames written to the output WAV.

Add `--include-input-identities` to the preview, or set `includeInputIdentities` in MCP. Save the returned `inputIdentities` object and pass it to the render with `--expected-input-identities` or `expectedInputIdentities`. The render checks the WAV and plan SHA-256 and the effective start and frame count before processing, then checks the source file again before publishing.

Add `--include-clipping` or set MCP `includeClipping` to `true` to get `clippedSamples` per output channel, both for the whole file and each requested window. A sample counts only if the rounded value must be clamped to the signed PCM range. A sample already at an endpoint of that range does not count.

To enforce this when saving, add `--reject-clipping` to the CLI render or set `rejectClipping` to `true` in `portable_dsp_wav_gain_plan`. A sample that requires clamping aborts the render before publishing the output. MCP returns `clipping_detected`.

The standalone tool preserves length and PCM16 or PCM24 sample depth. If the plan includes `sampleRateHz`, `channels` or `frames`, those values must match the input. An event or final ramp outside the input fails without creating a WAV. Provenance fields from a Score-generated plan can travel with the DSP settings.

<a name="listen-to-and-measure-a-gain-plan"></a>

#### Listen to and measure a gain plan

This one-second stereo chord starts at gain 0.25, steps to 0.75 at frame 7200, ramps from frame 19200 to its target of 0.125 at frame 33599, then steps to 0.5 at frame 34200. Both WAVs contain 48,000 frames at 48 kHz. The bars show measured peaks and the horizontal lines show measured RMS in 2,400-frame windows.

[Listen before](examples/c-api/gain-before.wav) · [Listen after](examples/c-api/gain-after.wav) · [Open the gain plan](examples/c-api/gain_preview_plan.json)

![Measured peak and RMS before and after the gain plan](examples/c-api/gain-plan-preview.svg)

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY examples/c-api/sine_chord_program.json gain-before.wav --voice-pool 3 4096
python examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY gain-before.wav gain-after.wav --gain-plan examples/c-api/gain_preview_plan.json
python examples/c-api/preview_gain_plan.py SHARED_LIBRARY WAV_INSPECTOR gain-before.wav examples/c-api/gain_preview_plan.json gain-levels.svg --window-frames 2400
```

<a name="apply-a-low-pass-to-a-pcm16-wav"></a>

#### Apply a low-pass to a PCM16 or PCM24 WAV

The offline low-pass and high-pass examples accept mono or stereo PCM16 and packed PCM24. Each keeps a single filter instance for the file and writes a new WAV at the original bit depth, sample rate and channel count. By default it writes every source frame. The cutoff is in hertz, and the block length is in frames.

```python
import struct
import wave

with open("filter-input.wav", "xb") as file, wave.open(file, "wb") as audio:
    audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    audio.writeframes(struct.pack("=6h", 32767, 0, 0, 0, -32768, 0))
```

```sh
python examples/c-api/portable_dsp_low_pass_wav.py ./c-abi-install/lib/libportable_dsp_c.so filter-input.wav filtered.wav --cutoff-hz 12000 --block-frames 2
```

```text
Frame              0           1          2
Left input         32767           0     -32768
Left output        23987        6427     -22266
Right output           0           0          0
```

The WAV writer rounds to the nearest integer at the source bit depth, with ties away from zero. The JSON report includes the cutoff and frame counts, with `sampleBits: 24` for packed PCM24. Choose an unused destination.

To export only the second source frame with a fixed cutoff, add `--start-frame 1 --frame-count 1` to either the low-pass or high-pass command. Python callers use `start_frame` and `frame_count`. Local MCP callers use `startFrame` and `frameCount` with `portable_dsp_wav_low_pass` or `portable_dsp_wav_high_pass`. The filter processes the preceding audio so the selection matches the same frames cut from a full render. The report returns both resolved values when a range is supplied. An out-of-bounds selection leaves the destination unpublished. To change the low-pass cutoff during a ranged render, use `--cutoff-plan`.

Windows reference tests verified that both fixed-cutoff filters emit the same selected PCM as a full render for packed PCM24 and extensible PCM with 24 valid bits in a 32-bit WAV container. Both encodings produce packed PCM24 output.

##### Measure a fixed filter before export

Use the same source, cutoff and frame range you plan to export. Replace the output path with `--preview`. Optional per-window measurements use source-frame positions. `--include-clipping` reports how many samples the PCM writer would clamp on each channel.

```sh
python examples/c-api/portable_dsp_high_pass_wav.py ./c-abi-install/lib/libportable_dsp_c.so vocals.wav --cutoff-hz 80 --preview --start-frame 48000 --frame-count 48000 --frames-per-window 12000 --include-clipping
```

`--describe-fixed-preview` prints the JSON contract for either filter. Python callers can use `preview_low_pass_wav` or `preview_high_pass_wav`. The local MCP tools are `portable_dsp_wav_preview_low_pass` and `portable_dsp_wav_preview_high_pass`. They return peak and RMS per channel for the input PCM and for the quantized PCM that the filter would write. For a varying low-pass cutoff, pass `--cutoff-plan` with `--preview` and use `--describe-preview` for the plan-specific contract.

To refuse an export that would clip, use `--reject-clipping` on the render command. Python uses `reject_clipping=True` and local MCP uses `rejectClipping: true`. This applies to low-pass and high-pass, including the low-pass cutoff plan. It checks the samples to be written. Samples outside a selected range still contribute to filter history. By default, the writer clamps samples to the available PCM range.

Use `--include-clipping` during export to add `clippedSamples` to the JSON result. Python uses `include_clipping=True`, and local MCP uses `includeClipping: true`. Each count corresponds to one output channel and includes the samples that were clamped after rounding. With both options enabled, a successful export reports zero for every channel.

Add `--include-input-identities` to the preview to receive the WAV name and SHA-256, filter, cutoff and resolved frame range. Save the returned `inputIdentities` object to a JSON file and pass it as `--expected-input-identities` when rendering. Python uses `include_input_identities` and `expected_input_identities`, and local MCP uses `includeInputIdentities` and `expectedInputIdentities`. A mismatch or a source change during rendering leaves the destination unpublished. The identity covers the source and filter settings. It does not identify the native library build.

Save the complete preview JSON, including `inputIdentities`, to check the result in another process. `verify_fixed_filter_preview.py` recalculates peak and RMS from both WAVs for the measured range and each window. `--replay-library` also rerenders with the specified Portable DSP C library and checks the exact output WAV bytes. Use replay when verification needs to distinguish audio with the same peak and RMS, such as a polarity reversal.

```sh
python examples/c-api/verify_fixed_filter_preview.py vocals.wav filtered.wav preview.json
```

The Python C ABI WAV examples reject inputs whose declared audio data length ends inside a frame. For example, stereo PCM16 requires four bytes per frame, so a data chunk declaring six bytes is rejected before rendering. The input is kept and no output is published. The format header must also declare the correct byte rate and frame size. Extensible PCM16 and packed PCM24 require all container bits to be valid. The 24-in-32 input profile permits 24 valid bits in a 32-bit container.

#### Discover and apply the WAV low-pass over MCP

Use `--describe` to read the request and output schemas without opening a WAV. The required `cutoffHz` must be below half the source sample rate.

```sh
python examples/c-api/portable_dsp_low_pass_wav.py --describe
```

Use the same local MCP server as the delay example. It lists portable_dsp_wav_low_pass when the configured library has the C low-pass functions. A library that supports the delay still lists portable_dsp_wav_delay.

```json
{"name":"portable_dsp_wav_low_pass","arguments":{"source":"filter-input.wav","destination":"filtered.wav","cutoffHz":12000,"blockFrames":2}}
```

Put the example input in the server's audio directory. The result gives the output file name and its frame counts.

#### Measure peak and RMS changes after a low-pass

Use the two-session MCP client with --cutoff-hz to filter and compare the same frame range in both files. It passes the output WAV name to the existing peak and RMS tool and uses the requested inspection window size.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio filter-input.wav measured-filter.wav --cutoff-hz 12000 --frames-per-window 2
```

The example returns the rendered artifact and a comparison object. The following left-channel measurements are rounded to six decimal places. The right channel is silent throughout.

```text
File frames    Peak before    Peak after    RMS before    RMS after
0–1            0.999969       0.732025      0.707085      0.535878
2              1.000000       0.679504      1.000000      0.679504
```

## Apply a normalized biquad to a Float32 stream

Use Biquad when your application has five normalized coefficients and needs a second-order filter. Pass b0, b1, b2, a1 and a2 in that order with a0 equal to one. The filter subtracts the two feedback terms and starts each channel with zero history.

The denominator must have its poles strictly inside the unit circle. For example, a1 = 1 and a2 = 1e-16 are accepted. With a1 = 1 and a2 = 0, the pole at −1 causes preparation to fail.

```cpp
#include <portable_dsp/biquad.hpp>

int main() {
    portable_dsp::Biquad filter;
    if (!filter.prepare({48000, 4, 1}, {0.25, 0.5, 0.25, -0.5, 0.25})) {
        return 1;
    }
    float first[]{1, 0};
    float next[]{0, 0, 0, 0};
    return filter.process(first, 2) && filter.process(next, 4) ? 0 : 1;
}
```

```text
Frame            0       1       2       3         4          5
Input            1       0       0       0         0          0
Output           0.25    0.625   0.5     0.09375  -0.078125  -0.0625
```

Preparation checks that all coefficients are finite and the denominator is stable. It allocates the history and scratch buffer outside the audio callback. The recurrence keeps binary64 history and writes Float32 samples after a complete block is validated. A non-finite input or a result outside finite Float32 range rejects the block without changing its samples or the saved history.

The same instance supports interleaved and planar audio buffers. Keep it across consecutive blocks and call reset outside the audio callback to start from zero history.

<a name="standalone-fir"></a>

## Apply a fixed impulse response in a C++ application

Use Fir to apply a measured or designed impulse response to Float32 audio. Supply one finite kernel in increasing sample delay. Preparation copies it and allocates each channel's history and the scratch buffers. Processing uses the shared kernel and keeps the channel histories independent.

![A unit impulse produces 0.5, 0.25 and −0.125 in consecutive frames.](examples/standalone/fir-impulse.svg)

```cpp
#include <portable_dsp/fir.hpp>
#include <array>

int main() {
    const std::array<double, 3> kernel{0.5, 0.25, -0.125};
    std::array<float, 3> impulse{1, 0, 0};
    portable_dsp::Fir fir;
    if (!fir.prepare({48000, impulse.size(), 1}, kernel.data(), kernel.size()) ||
        !fir.process(impulse.data(), impulse.size())) {
        return 1;
    }
    return impulse == std::array<float, 3>{0.5f, 0.25f, -0.125f} ? 0 : 1;
}
```

The application supplies trailing silence to play the response after the last input sample. It may pass interleaved or planar blocks to the same prepared stream. A failed block keeps the samples and stream history. Accumulation takes place in binary64 in increasing tap order. Processing time scales with the number of coefficients and channels.

[Installed-library example](examples/standalone/main.cpp)

<a name="stereo-compression"></a>

## Compress stereo audio in a standalone C++ application

Link PortableDSP::portable_dsp and include portable_dsp/compressor.hpp. The standalone stereo example supplies two Float32 frames and runs the linked compressor with its own audio input as the detector. At a threshold of 0 dBFS and a 2:1 ratio, the input pair (4, −2) becomes (2, −1).

![The larger stereo input drives one gain for both channels.](examples/standalone/linked-compressor.svg)

CompressorSettings uses threshold_db and makeup_db in the range −120 to 24 dB, ratio from 1 to 1000, knee_db from 0 to 48 dB, and attack_frames and release_frames from 0 to 16777216. Time counts use the sample rate given to prepare. A zero time updates the envelope immediately.

Prepare outside the audio callback. Processing supports interleaved or planar Float32 buffers without allocation. The linked detector envelope carries over between calls. Reset clears the envelope. A failed block leaves both output and envelope intact. The C++ example uses static settings and the input detector.

Run the portable_dsp_stereo_compressor target from the installed-library example build. [Example source](examples/standalone/compress_stereo.cpp) · [Public header](include/portable_dsp/compressor.hpp)

<a id="standalone-sidechain"></a>

### Duck program audio from a separate sidechain

A voice or kick can duck the music without being mixed into it. Feed a separate mono or stereo Float32 key at the program sample rate. The largest absolute key sample in each frame drives one shared gain for all program channels.

```mermaid
flowchart LR
    Program["Music"] --> Apply["Apply gain to music"]
    Key["Voice or kick"] --> Detector["Linked peak and gain"] --> Apply
    Apply --> Out["Ducked music"]
```

```cpp
bool process_sidechain(float* interleaved, std::size_t frames,
                       const float* detector, std::size_t detector_channels) noexcept;
```

Prepare the compressor for the program channel count and maximum block size. Supply a disjoint detector buffer and the same number of frames in both buffers. Each buffer is interleaved at its own channel count. The key stays read-only. Attack and release state carry across blocks and switching between the built-in detector and the external key. An invalid block preserves both the program buffer and the envelope. The method runs without allocation after preparation.

Build and run the installed-library example target `portable_dsp_sidechain`. Its mono pulse halves stereo samples (0.5, −0.25) to (0.25, −0.125) for one frame at a 2:1 ratio and a threshold of about −12.04 dBFS. This preview exposes the sidechain through standalone C++. [C++](examples/standalone/duck_stereo.cpp) · [API](include/portable_dsp/compressor.hpp)

<a id="standalone-planar-sidechain"></a>

#### Use channel-separated sidechain buffers

If your host supplies one buffer per channel, pass the program input and output planes, followed by the mono or stereo detector planes. Provide the same frame count on every plane.

```cpp
bool process_sidechain_planar(const float* const* inputs, float* const* outputs,
                              std::size_t frames, std::size_t channels,
                              const float* const* detector, std::size_t detector_channels) noexcept;
```

Each program output can reuse its corresponding program input or use a separate buffer. Keep detector planes clear of all program outputs, including when processing in place. The detector may share a read-only program input when the outputs are separate. Contiguous interleaved and planar calls can share the same prepared compressor and envelope.

Run the installed example with `portable_dsp_sidechain --planar`. Its left output uses a separate buffer, its right output is in place, and the music ducks by the same amount as in the interleaved run.

<a name="standalone-hard-clip"></a>

### Hard-clip a wet signal

`process_hard_clip` multiplies the wet path by `drive`, clamps it to ±`ceiling`, and blends it with the original samples using `mix`. Drive is 0–64, ceiling is greater than 0 through 16, and mix is 0–1. At half mix the original signal can still take the blended output past the wet ceiling. The installed C++ example uses drive 2, ceiling 0.5 and mix 0.5. An input of ±1 becomes ±0.75 and ±0.25 becomes ±0.375. The interleaved and planar APIs reject non-finite samples before modifying the whole block. [C++ API](include/portable_dsp/hard_clip.hpp) · [C++ example](examples/standalone/clip_stereo.cpp)

C consumers call `portable_dsp_c_process_hard_clip` with the Float32 sample count, drive, ceiling and mix. Return code `PORTABLE_DSP_C_INVALID_ARGUMENT` covers invalid parameters and non-finite samples. The optional entry point is additive in ABI 1. Use the shared library built with this declaration when linking a new caller. [C](include/portable_dsp/c_api.h)

Python applications can call `HardClip(library_path).apply(samples, drive=2, ceiling=0.5, mix=0.5)` on a writable contiguous Float32 buffer. A library predating the optional C entry point raises `RuntimeError` when constructing the effect. The included example prints the same three stereo pairs as the installed C++ example. [Python](examples/c-api/portable_dsp_hard_clip.py)

<a name="standalone-hard-clip-wav"></a>

For file processing, the CLI reads a mono or stereo PCM16 WAV, runs the installed C effect, and writes a new WAV of the same duration. `--describe` lists the inputs and result schema. A wet ceiling of 0.5 with half mix yields PCM values ±24576 for a full-scale stereo input. [WAV CLI](examples/c-api/portable_dsp_hard_clip_wav.py)

```sh
python examples/c-api/portable_dsp_hard_clip_wav.py --describe
python examples/c-api/portable_dsp_hard_clip_wav.py /path/to/libportable_dsp_c.so input.wav clipped.wav --drive 2 --ceiling 0.5 --mix 0.5
```

Both saturation effects accept mono or stereo packed PCM24 in the CLI and MCP. With Python 3.12 or later, they also accept WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container and zero low padding bits. Both inputs produce packed PCM24 with the original frame count. The result includes `sampleBits: 24` and adds `sourceContainerBits: 32` for the extensible input.

<a name="standalone-hard-clip-over-mcp"></a>

The local MCP adapter advertises `portable_dsp_wav_hard_clip` when the installed library exports the effect. Use file names in its configured audio directory. The tool returns the new artifact name, source and output frame counts, and the applied drive, ceiling and mix.

```json
{"name":"portable_dsp_wav_hard_clip","arguments":{"source":"input.wav","destination":"clipped.wav","drive":2,"ceiling":0.5,"mix":0.5}}
```

<a name="compare-standalone-hard-clip"></a>

An app can pass the result to the separate WAV inspector and compare peak and RMS in aligned windows. In the two-frame stereo test, the left peak fell from 1.0 to 0.75 and RMS fell from about 0.79057 to 0.63738. A three-frame input gives one complete comparison window and a one-frame final window.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py LIBRARY examples/standalone/wav_gain_mcp.py \
  WAV_TOOL audio-directory input.wav clipped.wav --hard-clip 2 0.5 0.5 --frames-per-window 2
```

<a name="standalone-tanh-saturation"></a>

### Apply tanh saturation

`process_tanh_saturation` multiplies the input by `drive`, evaluates `ceiling * tanh(driven / ceiling)` for the wet path, and blends it with the dry signal using `mix`. The controls use the same ranges as hard clipping. With drive 2, ceiling 0.5 and half mix, input ±0.25 produced about ±0.3153985 in the installed C++ example. The planar function uses the same transfer and validates all samples before writing. [C++ API](include/portable_dsp/tanh_saturator.hpp) · [C++ example](examples/standalone/saturate_stereo.cpp)

Use `portable_dsp_c_process_tanh_saturation` for a C Float32 buffer. The function shares the drive, ceiling, mix and rejection rules of the hard clip. It is an additive entry point in ABI 1 and is included in the installed C example. [C](include/portable_dsp/c_api.h)

Call `TanhSaturator(library_path).apply(samples, drive=2, ceiling=0.5, mix=0.5)` from standalone Python. This uses the same Float32 buffer contract as `HardClip`. Preceding ABI 1 libraries that provide hard clipping continue to use that effect, and report a missing optional tanh entry point when the tanh effect is constructed. [Python](examples/c-api/portable_dsp_tanh_saturator.py)

<a name="standalone-tanh-saturation-wav"></a>

The tanh CLI applies the same effect to mono or stereo PCM16 WAV. Its descriptor lists `tanh-saturation` as the required native backend. At drive 2, ceiling 0.5 and half mix, input samples ±8192 produce ±10335 in PCM16. [WAV CLI](examples/c-api/portable_dsp_tanh_wav.py)

```sh
python examples/c-api/portable_dsp_tanh_wav.py --describe
python examples/c-api/portable_dsp_tanh_wav.py /path/to/libportable_dsp_c.so input.wav saturated.wav --drive 2 --ceiling 0.5 --mix 0.5
```

<a name="standalone-tanh-saturation-over-mcp"></a>

The local MCP adapter lists `portable_dsp_wav_tanh_saturation` when the installed library provides the tanh export. The tool returns the generated WAV file name, the applied settings and the frame counts.

```json
{"name":"portable_dsp_wav_tanh_saturation","arguments":{"source":"input.wav","destination":"saturated.wav","drive":2,"ceiling":0.5,"mix":0.5}}
```

<a name="compare-standalone-tanh-saturation"></a>


Use the independent inspection bridge with `--tanh-saturation 2 0.5 0.5 --frames-per-window 2` to measure peak and RMS after processing. For the same three-frame stereo input as the hard-clip test, the first two tanh output frames measured a left peak of 0.74985 and left RMS of 0.63378.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py LIBRARY examples/standalone/wav_gain_mcp.py \
  WAV_TOOL audio-directory input.wav saturated.wav --tanh-saturation 2 0.5 0.5 --frames-per-window 2
```

<a name="measured-saturation-curves"></a>

#### Measured transfer curves

Measure 257 samples from −1 to +1 against the installed Float32 library. At input 0.25, hard clip produced 0.375 and tanh about 0.3153985. The dashed dry curve shows the input level before either effect.

![Measured input and output curves for hard clip, tanh and unprocessed audio](examples/c-api/figures/saturation-curves.svg)

```sh
python examples/c-api/measure_saturation_curves.py /path/to/libportable_dsp_c.so saturation-curves.svg
```

<a name="sample-peak-limiter"></a>

## Limit sample peaks in a standalone C++ application

`SamplePeakLimiter` uses the largest absolute sample in each frame to choose one gain for all channels. Attenuation starts on that frame. When the input peak falls, the gain recovers toward one over subsequent frames. The configured ceiling applies to stored Float32 samples.

Set `ceiling_db` between −120 and 0 dBFS and `release_frames` between 0 and 16777216. A zero release removes attenuation as soon as the next frame permits it. `prepare` sets the channel count and maximum block size. `reset` restores unity gain. The interleaved and planar paths allocate no memory. A rejected block preserves the buffers and gain.

Run `portable_dsp_stereo_limiter` from the installed-library example build. At 0 dBFS with a two-frame release, (2, −4) becomes (0.5, −1). The next pair (0.25, −0.5) becomes approximately (0.136276, −0.272551) as the gain recovers. [Example source](examples/standalone/limit_stereo.cpp) · [Public header](include/portable_dsp/sample_peak_limiter.hpp)

<a name="standalone-limiter-lookahead"></a>

### Limit sample peaks with lookahead

Call `prepare_lookahead(spec, settings, lookahead_frames, max_history_bytes)` from setup. The frame count is positive and bounded at 16,777,216. The byte budget covers delayed samples and the peak queue. The processor chooses one gain for all channels from the frame being emitted and its future window. Each processed block returns the same number of frames it receives, with `latency_frames()` initial silent frames.

At the end of input, call `drain(interleaved, capacity_frames, written)` until it writes zero frames. Use buffers sized for the requested capacity and channel count. After a nonempty input, the drain returns a total of one latency window. The caller can discard the initial latency to recover the original duration. Call `reset()` before starting a new stream. Processing and draining allocate no memory. The lookahead API is available in C++.

Run `portable_dsp_stereo_limiter --lookahead` from the installed example build. For a two-frame lookahead, the six samples from `process` and four samples from `drain` represent these stereo frames.

```text
process  (0, 0)  (0, 0)  (0.125, 0.0625)
drain    (0.125, -0.0625)  (1, 0.5)
```

[Example source](examples/standalone/limit_stereo.cpp)

<a name="chain-planar-effects-in-standalone-c"></a>

### Chain planar effects in standalone C++

The installed-library C++ example passes the host’s left and right Float32 buffers through `OnePoleLowPass` and `SamplePeakLimiter`. It prepares both processors once for a 48 kHz stream, then processes the same planes in place. At end of input, it drains the limiter’s pending filtered samples into the planes and drops two startup frames to recover the input duration.

```sh
ctest --test-dir example-build -C Release -R '^portable_dsp_planar_effect_chain$' -V
```

The test compares Float32 samples against a one-block interleaved render at block sizes of 1, 2, 3, 5 and 8 frames. It also checks empty and single-frame clips. For the seven-frame clip the linear sample peak is 1.0. [Example source](examples/standalone/filter_and_limit_stereo.cpp)

<a name="inspect-c-preparation-parameters"></a>

### Inspect C++ preparation parameters

Read the descriptors before preparing a stream to label controls and apply their numeric bounds. The descriptors expose an ID, unit and typed endpoints, including whether each endpoint is allowed. The processor uses the same bounds during preparation.

```cpp
const auto cutoff = portable_dsp::OnePoleLowPass::cutoff_parameter(48000.0);
const auto ceiling = portable_dsp::SamplePeakLimiter::ceiling_parameter();
const auto release = portable_dsp::SamplePeakLimiter::release_parameter();
const auto lookahead = portable_dsp::SamplePeakLimiter::lookahead_parameter();
const bool supported_cutoff = cutoff && cutoff->contains(12000.0);
```

The cutoff query returns `std::nullopt` if the sample rate has no positive finite half-rate. At 48 kHz the cutoff must be greater than 0 and strictly less than 24 kHz. The limiter ceiling is −120 through 0 dBFS, release is 0 through 16,777,216 frames, and lookahead is 1 through 16,777,216 frames. The endpoints of those three limiter ranges are included. The full `prepare` or `prepare_lookahead` call also checks stream dimensions and, when applicable, the caller’s history byte budget. [Parameter descriptor header](include/portable_dsp/parameter_descriptor.hpp)

The standalone example also prints the native host’s control ranges before it prepares an audio stream. At 44.1 kHz the cutoff is greater than 0 and below 22,050 Hz. Parentheses exclude the endpoints and square brackets include them. Selecting another sample rate changes the cutoff range.

```text
portable_dsp_planar_effect_chain --parameters 44100
cutoffHz (0, 22050) Hz
ceilingDb [-120, 0] dBFS
releaseFrames [0, 16777216] frames
lookaheadFrames [1, 16777216] frames
```

A host can use `SamplePeakLimiter::max_lookahead_frames(spec, max_history_bytes)` to constrain its lookahead control for the selected stream and storage budget. The query returns the largest permitted positive value in frames, or zero when the stream or budget cannot support positive lookahead. It allocates no memory. `prepare_lookahead` uses the same limit and allocates the history when the host commits the setting.

```cpp
const portable_dsp::ProcessSpec spec{48000, 64, 2};
const auto maximum = portable_dsp::SamplePeakLimiter::max_lookahead_frames(spec, 1024);
```

<a name="standalone-sine-voice"></a>

### Render a standalone sine instrument voice

`SineVoice` writes interleaved Float32 audio from explicit note events. `prepare` sets the sample rate, maximum block size, channel count, and attack and release lengths in frames. A note-on supplies a block-relative frame, note ID, frequency in Hz and linear gain. A matching note-off starts the release. Supply a zero frequency and gain on note-off.

Events at the same frame run in the listed order. When a new note arrives while the previous one is audible, the new frequency takes effect while phase and envelope continue. After the envelope reaches zero, the next onset starts at phase zero. Calls allocate no memory while processing. An invalid event rejects the whole block. Use `reset` to cancel the note and clear the state.

The installed-library example runs eight stereo frames at 48 kHz with a 12 kHz oscillator, a four-frame attack, and a four-frame release. It uses a short high frequency so individual samples can be inspected. The first channel prints the following values.

```text
portable_dsp_sine_voice
[0, 0.5, 0, -1, 0, 0.5, 0, 0]
```

[Instrument source](examples/standalone/play_sine_voice.cpp)

<a name="standalone-sine-note-gain"></a>

### Change a held note's gain at a sample frame

Send a `SineVoiceEventKind::note_gain` event at the required frame offset with the held note's ID. Supply zero for `frequency_hz` and a gain between 0 and 1. The voice uses that gain immediately, ends the current attack ramp and continues from the current oscillator phase. Release starts from the updated level. Events for a different ID or a releasing note leave the current sound intact. A voice pool applies the gain to the matching held voice and keeps its slot assigned.

```cpp
{1, portable_dsp::SineVoiceEventKind::note_gain, 1, 0, 0.25f}
```

In the installed-library example, run `portable_dsp_sine_voice --note-gain`. The example sets the amplitude at frame 1 to 0.25 and releases the note at frame 4. At the positive peak in frame 5 the reconstructed stereo sample is 0.125 in each channel. [Example source](examples/standalone/play_sine_voice.cpp) · [C++ event API](include/portable_dsp/sine_voice.hpp)

<a name="standalone-sine-note-frequency"></a>

### Retune a held note

Send `SineVoiceEventKind::note_frequency` with the note ID, a frequency above zero and below Nyquist, and zero `linear_gain`. The voice advances its oscillator at the new rate from that frame. Phase and the active amplitude ramp continue. The pool applies the change only to the held voice with that ID.

```cpp
{1, portable_dsp::SineVoiceEventKind::note_frequency, 1, 6000, 0}
```

Run `portable_dsp_sine_voice --note-frequency` after building the installed-library example. The 48 kHz example changes 12000 Hz to 6000 Hz at frame 1 during the attack. Its two channels both read 0.500 at frame 1, 0.530 at frame 2 and −0.500 at frame 5. [C++](examples/standalone/play_sine_voice.cpp)

<a name="standalone-sine-planar"></a>

#### Render an instrument to separate channels

Use `process_planar(outputs, frames, channels, events, event_count)` to write one Float32 buffer per channel. Each channel needs `frames` samples and must be disjoint. `process` and `process_planar` share the same phase, gate and envelope. The installed example `portable_dsp_sine_voice --planar` prints the same eight frames as the interleaved run.

<a name="mix-a-voice-with-delay"></a>

#### Mix the direct sound with a delayed send

The host renders one `SineVoice` into a stereo buffer and copies the buffer into two paths. The direct path uses gain 0.5. The second uses a two-frame `Delay` and gain 0.25. The host sums the paths into the output. The example checks that processing the same eight frames in one block or in blocks of 3, 3 and 2 gives exactly the same samples. At frame 7 the delayed path still contributes 0.125 on each channel.

```mermaid
flowchart LR
    Voice[SineVoice] --> Dry["× 0.5"]
    Voice --> Delay["2-frame delay"] --> Wet["× 0.25"]
    Dry --> Mix["Stereo sum"]
    Wet --> Mix
```

`./example-build/portable_dsp_voice_delay` [Standalone C++ source](examples/standalone/mix_voice_delay.cpp)

<a name="mix-three-instrument-voices"></a>

#### Mix three voices and release each note separately

The installed-library example prepares one `SineVoice` for each note in C, E and G, assigns a distinct note ID to each, and routes note-off to the corresponding voice. The app sums three stereo buffers. E ends first while C and G continue. The test renders 128 frames in one block and in 17-frame blocks, and checks identical Float32 output against the individual sine and envelope equations.

The same example also supplies the ordered events to `SineVoicePool` using one 128-frame block, 8-frame blocks and 17-frame blocks. The host subtracts the current block start from each event's frame offset. An event at the end of a block belongs to the next block at offset zero. All three pool renders match the separate-voice mix sample by sample.

![Three independently triggered and released voices on a 128-frame timeline](examples/standalone/three-voice-timeline.svg)

`./example-build/portable_dsp_chord` [Standalone C++ source](examples/standalone/play_chord.cpp)

To hear the example, run `./example-build/portable_dsp_chord --output chord.wav` with an unused path. The C++ example renders C, E and G into a 48 kHz stereo PCM16 WAV with a short silent tail. Existing files are preserved.

Add `--sample-bits 24` after the output path to write packed PCM24. Both widths use the same note events, envelope and 49,152 stereo frames. `--sample-bits 16` gives the default output.

To compare both widths with the installed C ABI, pass the built chord executable, Python renderer and shared library to `test_chord_wav.py`. The comparison checks every stereo frame within one PCM code, using 257-frame blocks in the C ABI renderer.

```sh
python examples/standalone/test_chord_wav.py "$chord" --c-abi examples/c-api/portable_dsp_sine_voice_wav.py "$library"
```

For per-note expression, run `portable_dsp_chord --expression --output expression.wav --sample-bits 24`. While C4 and G4 keep playing, E4 drops from 0.25 to 0.125 linear gain at frame 8,192 and moves up to F4 at frame 8,224 without restarting its phase or envelope. The events land on different block boundaries in the C++ and C ABI renders.

<a name="sine-voice-pool"></a>

#### Allocate voices by note ID

`SineVoicePool` prepares a capacity for voices and events with a caller-supplied byte budget. A new ID takes the first free voice. A repeated ID retriggers the same voice. A matching note-off reserves that voice until its full release elapses. By default, if a block needs another voice before any becomes free, the full block is rejected and the previous output and voice state remain available. Interleaved and planar calls share the same state.

Set `SineVoiceLimitBehavior::drop_note_on` for live playback when existing voices must continue through excess note-ons. The pool drops only new IDs with no free voice, accepts the other valid events, and reports the count through `dropped_note_ons()`. The C ABI keeps strict rejection.

Use `SineVoiceEventKind::note_choke` to cut a held or releasing note at a specific frame. Set its note ID and leave frequency and gain at zero. In a pool, a new note later in the event list can take the freed voice at that same frame. This event is available in the standalone C++ API.

```cpp
portable_dsp::SineVoicePool pool;
if (!pool.prepare({48000, 128, 2}, {{8, 16}, 3, 6, 4096})) return 1;
```

[C++ API](include/portable_dsp/sine_voice_pool.hpp)

## Apply gain to a WAV file

The standalone example build also produces `portable_dsp_wav_gain`. Pass a source WAV, an unused output path and a linear gain. A gain of `0.5` halves the sample amplitude.

```sh
./example-build/portable_dsp_wav_gain input.wav output.wav 0.5
```

The tool accepts mono and stereo RIFF WAVE with PCM16 or packed PCM24, and keeps the sample width, sample rate and channel count. Results for PCM24 include `sampleBits: 24`. It writes a new WAV containing the processed audio and a standard PCM header. Ancillary chunks such as markers and metadata are omitted. The tool refuses an existing output path.

All standalone WAV operations accept classic PCM and `WAVE_FORMAT_EXTENSIBLE` integer PCM with matching valid and container widths of 16 or 24 bits. The extensible channel mask must specify front-center mono (`0x4`) or front-left/right stereo (`0x3`). Output uses a classic PCM header. Other channel layouts return `unsupported_wave`. [Microsoft WAVEFORMATEXTENSIBLE](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ksmedia/ns-ksmedia-waveformatextensible)

Read audio.extensibleChannelMasks in the standalone CLI descriptor, or input.extensibleChannelMasks in the MCP audio metadata, before passing WAVE_FORMAT_EXTENSIBLE input. The keys are channel counts, and the values are accepted masks in decimal. Mono accepts 4 and stereo accepts 3. Stereo-only tools advertise only the stereo mask, and stereo join advertises the mono mask for each input. Classic PCM output has no extensible channel mask.

For WAVE_FORMAT_EXTENSIBLE integer PCM, audio.extensibleValidBitsByContainerBits in the CLI descriptor and input.extensibleValidBitsByContainerBits in MCP map container widths to the accepted valid-bit counts. The map is {"16":[16],"24":[24],"32":[24]}. For 24 valid bits in a 32-bit container, the samples are left-aligned and the lowest eight bits must be zero. Processing writes classic PCM with the valid sample width, so 24-in-32 input becomes packed PCM24.

For operations that create a WAV, read outputAudio in the CLI or local JSON descriptor and output in MCP audio metadata. waveFormatTag is 1 for classic integer PCM. encodingByInputEncoding maps PCM16 to PCM16, packed PCM24 to packed PCM24, and 24-in-32 input to packed PCM24. The channels array lists possible output channel counts for the operation. Downmix and channel selection write mono, and stereo join writes stereo.

To check two WAV inputs before writing, use inputCompatibility from the CLI or local JSON descriptor, or from the MCP audio metadata. Inspect both complete files and compare the fields named in equal, using defaults for fields omitted by inspection. Stereo join requires equal sampleRateHz, sampleBits and frames. Concatenation requires equal sampleRateHz, sampleBits and channels. The default sampleBits is 16. Packed PCM24 and 24 valid bits in a 32-bit container both compare as 24.

For WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container, `--inspect` measures the valid samples and `--extract` copies selected frames to packed PCM24. The gain command and `portable_dsp_wav_gain` MCP tool accept this input directly and write packed PCM24 at the original sample rate, channel count and frame count. These operations report `sampleBits: 24` and `sourceContainerBits: 32`. Each sample they read must have a zero low byte.

Every standalone WAV tool accepts this 24-in-32 input profile for its supported channel layout. PCM24 writers produce packed PCM24. On MCP, discover the input-only format under `_meta["io.github.yoh-nak/portable-dsp-audio"].input.inputOnlyEncodings`, and read `output` for the formats a writer produces. For an audio-only workflow, run `--trim input.wav trimmed.wav 0`, make `trimmed.wav` available in the MCP server's audio directory, then call `portable_dsp_wav_remove_dc_offset`, `portable_dsp_wav_gain` and `portable_dsp_wav_inspect` in that order. Pass the preceding writer's `artifact.name` as the next tool's `source`.

On success it prints one JSON object to standard output. In this example one stereo frame at 48 kHz changes from (8192, -4096) to (4096, -2048).

```json
{"operation":"gain","resultVersion":1,"linearGain":0.5,"sampleRateHz":48000,"channels":2,"frames":1,"clippedSamples":0}
```

`linearGain` is a finite nonnegative float32 value. After float32 multiplication, samples round to the nearest integer with ties away from zero. Values outside the source width's integer range after rounding are clamped and counted in `clippedSamples`. For PCM24, the limits are −8,388,608 and +8,388,607. For example, doubling (−4,194,304, +4,194,304) yields (−8,388,608, +8,388,607) with one clipped sample. Errors go to standard error and return a nonzero exit status. When Python 3 is available, CTest also checks the output bytes and JSON with independent WAV I/O.

To discover the operation before supplying a file, run the command below. The JSON descriptor gives its own version, the result version, the accepted audio format and channel counts, and the gain parameter's unit, numeric representation and bounds.

```sh
./example-build/portable_dsp_wav_gain --describe
```

### Call the WAV tool from Python

The example client uses the Python standard library to discover the executable's capabilities and run it as a subprocess. Pass the same executable path when describing or rendering.

```sh
python examples/standalone/wav_gain_client.py ./example-build/portable_dsp_wav_gain describe
python examples/standalone/wav_gain_client.py ./example-build/portable_dsp_wav_gain render input.wav output.wav 0.5
```

The native command accepts an optional error mode before its positional arguments. With that mode, failures write one JSON object to standard error and leave standard output empty. The descriptor advertises the error format version. Direct calls without that mode still print human-readable errors. The Python client uses the JSON mode for rendering and forwards the version and code.

```sh
./example-build/portable_dsp_wav_gain --json-errors input.wav output.wav 0.5
```

| Error code | Meaning |
| --- | --- |
| `usage`, `invalid_gain` | A required argument is missing or the gain is invalid. |
| `input_open`, `invalid_wave`, `unsupported_wave` | The input could not be opened, is malformed, or uses an unsupported encoding or channel count. |
| `output_open`, `output_write` | A new file could not be created or writing failed. |
| `processing_failed`, `internal_error` | The processing operation failed or the executable encountered an unexpected error. |
| `backend_unavailable`, `backend_failed`, `incompatible_descriptor`, `invalid_backend_response` | The Python client could not start the executable, received an unstructured failure, or could not use its descriptor or result. |

### Use the local JSON tool

Start the adapter with the WAV executable and an existing audio directory. The adapter reads one UTF-8 JSON request from standard input and writes one JSON reply to standard output. The audio directory is selected at launch. Requests use WAV file names within that directory.

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio < request.json
```

```powershell
Get-Content -Raw request.json | python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain.exe ./audio
```

Pass `compare` with two WAV file names to measure aligned windows directly from the command line. Add `--start-frame` and `--frame-count` together to limit the measurement. `--include-rms` adds range RMS and `--include-window-rms` adds RMS per window. The command prints the same JSON result as the `compare` request. Use `describe-comparison` in the same command position to discover the supported capabilities.

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio compare before.wav after.wav --frames-per-window 1024 --include-rms
```

For long ranges, `compare` splits the work at the inspected window limit, then returns one report with the original frame positions and any shorter final window. Range-level RMS comes from a measurement over the full selected range. JSON requests sent through standard input use the advertised per-request window limit.

During a batched comparison the CLI checks each input’s file identity, size and timestamps after the range inspection and after each batch. If it detects a change, it returns `input_changed` in place of measurements.

Use `--summary-only` to get per-channel peak and RMS totals and their differences over the selected range. The command prints a `comparePeaksSummary` result without a list of windows. Omit the frame bounds to compare the whole files.

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio compare before.wav after.wav --summary-only
```

A local JSON client can discover the summary with `describe_comparison_summary` and run it with `compare_summary`. In a local MCP client, discover and call `portable_dsp_wav_compare_summary`. Both accept `before` and `after` file names and an optional pair of `startFrame` and `frameCount`.

```json
{"method":"compare_summary","arguments":{"before":"before.wav","after":"after.wav"}}
```

Use this request to discover the tool name, input schema, supported audio format, and result and error versions.

```json
{"method":"describe"}
```

Use this request to read an existing WAV and create a new one in the same directory.

```json
{"method":"render","arguments":{"source":"input.wav","destination":"output.wav","linearGain":0.5}}
```

On success the reply contains the output file name, media type and processing result. On failure the reply contains an error version and code, and the process exits with status 1. Absolute paths, parent paths, device names and symbolic links are rejected. Use an audio directory controlled by the caller.

### Connect a local MCP client

The optional adapter exposes the same WAV gain tool over Model Context Protocol (MCP) stdio. Install the pinned MCP Python SDK and its dependencies in a separate Python 3.12 environment.

```sh
python -m pip install --only-binary=:all: -r examples/standalone/requirements-mcp.txt
```

Use this command and its arguments to start the server from an MCP client. Provide the WAV executable and the existing audio directory. Paths are relative to the client's launch directory unless supplied as absolute paths.

```sh
python examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio
```

The client discovers the WAV gain tool and its input schema through the MCP tools list. A call returns the output WAV file name, media type and processing result. Failures return the same versioned error codes with the MCP error flag set. Audio files stay in the selected local directory.

Both WAV tools publish schemas for successful results in the MCP tools list. Clients can validate the result version, audio fields and inspection levels or output file information using those schemas.

Run this probe against the built executable to check initialization, discovery, rendering and errors through an independent stdio client.

```sh
python -B examples/standalone/test_wav_gain_mcp.py ./example-build/portable_dsp_wav_gain
```

### Measure peak and RMS in a WAV file

The inspector accepts mono or stereo integer PCM in RIFF WAVE format. It reports sample rate, frame count, peak and RMS in file channel order. Samples are scaled by 32,768 for PCM16 and 8,388,608 for packed PCM24. Empty files report zero peak and RMS.

For packed PCM24, `--inspect` and `portable_dsp_wav_inspect` return `sampleBits: 24`. For example, the sample −8,388,608 has linear magnitude 1 and +8,388,607 has magnitude 1 − 2⁻²³. Range and window measurements use the same normalization. Aligned comparisons can mix PCM16 and PCM24. Gain, peak normalization, fades, trimming, extraction, reversal, silence padding, concatenation, channel selection, downmix, stereo joining, polarity inversion and DC offset removal also accept PCM24. PCM16 endpoint counts still require PCM16.

```sh
./example-build/portable_dsp_wav_gain --inspect recording24.wav --frames-per-window 2400 --include-window-rms
```

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav
```

The four-frame stereo reference at 48 kHz gives this result. The command reads the source and writes the measurements to standard output.

```json
{"operation":"inspect","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":4,"levels":[{"peakLinear":0.5,"rmsLinear":0.3535533905932738},{"peakLinear":1,"rmsLinear":0.5}]}
```

From the local JSON tool, send an inspection request within the configured audio directory. The MCP tool named `portable_dsp_wav_inspect` accepts the same arguments.

```json
{"method":"inspect","arguments":{"source":"input.wav"}}
```

To measure part of a WAV, supply the zero-based start frame and the number of frames. The example measures frames 4095 through 4097. Omitting both values measures the whole file and keeps the existing result format.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 3
```

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4095,"frameCount":3}}
```

For MCP, pass the same three arguments to the inspection tool. For an explicit range, the response reports the start frame and the total source frames along with the measured frame count. A zero-length range is allowed up to and including the end of the file. A range beyond the source returns the error code below.

```json
{"errorVersion":1,"code":"invalid_frame_range"}
```

### Get peaks for a waveform preview

Specify a window size in frames to get an additional peak array for each window. The peaks follow the file's channel order. The example divides five frames into windows of two, two and one. A short final window reports its actual length.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 5 --frames-per-window 2
```

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2}}
```

The MCP inspection tool accepts the same arguments. This is the window section of the result for the reference stereo WAV.

```json
{
  "framesPerWindow": 2,
  "windows": [
    {"startFrame": 4095, "frames": 2, "peakLinear": [0.5, 1]},
    {"startFrame": 4097, "frames": 2, "peakLinear": [0.5, 0]},
    {"startFrame": 4099, "frames": 1, "peakLinear": [0, 0]}
  ]
}
```

An empty range returns an empty array. The response is limited to 4096 windows. If a request exceeds the limit, use a wider window or a shorter frame range. Omitting the window size keeps the previous result format.

### Draw the waveform preview

The Python example reads the inspection result and creates an SVG. Each bar shows the absolute peak over its frame interval. The shorter final interval takes half the width of either preceding interval in this example. Open the SVG in a browser to see both channels.

![Peak envelope for two channels over frames 4095 through 4099](examples/standalone/wav-preview-example.svg)

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 5 --frames-per-window 2 > inspection.json
python examples/standalone/wav_preview.py inspection.json preview.svg
```

```powershell
./example-build/portable_dsp_wav_gain.exe --inspect input.wav 4095 5 --frames-per-window 2 | Set-Content -Encoding utf8 inspection.json
python examples/standalone/wav_preview.py inspection.json preview.svg
```

Use the inspection result itself as the input JSON. For an MCP response, save its structured content. Choose a new output path for each SVG.

### Compare original and processed waveforms

Inspect the original WAV and the processed WAV using the same frame range and window size. Pass the original inspection JSON first and the processed inspection JSON with the comparison option. The two panels share the frame axis and the linear amplitude scale. The sample rate and channel count must also match.

```sh
python examples/standalone/wav_preview.py before.json comparison.svg --compare after.json
```

The example shows the same five frames before and after applying a linear gain of 0.5. The processed peak bars are half as high at the same frame positions.

To label positions, pass `--markers markers.json`. The JSON is a sorted array of objects with an integer `frame` within the measured range and a text `label`. For a two-panel plot, use `--compare-markers` to provide a separate marker array for the second WAV. Close labels stay available in the SVG marker tooltips.

![Before and after peak envelopes for two channels at half gain](examples/standalone/wav-preview-comparison.svg)

### Export the peak differences as JSON

Use the same two inspection results to write a machine-readable comparison. The output records the sample rate, channel count, frame range and window width. Each window carries the original and processed linear peaks in channel order, and the signed difference calculated as processed minus original.

```sh
python examples/standalone/wav_preview.py before.json comparison.json --compare after.json --format json
```

This is the first window of the half-gain reference. A negative difference indicates a decrease, and a positive difference indicates an increase. Two silent peaks produce a difference of zero.

```json
{"startFrame":4095,"frames":2,"beforePeakLinear":[0.5,1],"afterPeakLinear":[0.25,0.5],"peakDeltaLinear":[-0.25,-0.5]}
```

The local JSON and MCP adapters can also compare two WAV files directly. Both names refer to files in the configured audio directory. Supply a window size and use the same optional frame range for both files. The comparison reads the audio and returns the JSON result.

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2}}
```

For MCP, pass those arguments to the tool below. Its output schema describes the frame positions, channel peaks and signed differences.

```text
portable_dsp_wav_compare_peaks
```

When either input has 24 valid bits, the comparison reports `beforeSampleBits` and `afterSampleBits`. For 24-in-32 input, it also reports `beforeSourceContainerBits: 32` or `afterSourceContainerBits: 32` on the corresponding side. This identifies which source used a 32-bit container when a processor wrote packed PCM24. Peak and RMS use each file's own full-scale amplitude and the same frame windows.

### Include the change in RMS for the selected range

Request RMS to add channel-ordered arrays for the original RMS, the processed RMS and the signed difference. RMS is calculated over the entire selected range, and the difference uses the same linear amplitude unit as the peak values. The window entries and the default result remain unchanged.

```sh
python examples/standalone/wav_preview.py before.json comparison-rms.json --compare after.json --format json --include-rms
```

For the local JSON and MCP adapters, set the RMS option in the same comparison request.

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2,"includeRms":true}}
```

The half-gain reference produces these range-level values for the left and right channels.

```json
{
  "beforeRmsLinear": [0.31622776601683794, 0.4472135954999579],
  "afterRmsLinear": [0.15811388300841897, 0.22360679774997896],
  "rmsDeltaLinear": [-0.15811388300841897, -0.22360679774997896]
}
```

### Compare the change in RMS across successive windows

Use window RMS to compare how the signal level changed at each point in a recording. The two WAVs must use matching sample rates, channel counts and inspected ranges. Each window reports before, after and signed after-minus-before RMS in file channel order.

```text
Frames   Before PCM16     After PCM16     Before RMS      After RMS
0–1      8192, 0           8192, 8192     0.25 / sqrt(2)   0.25
2–3      16384, 0          8192, 8192     0.5 / sqrt(2)    0.25
4        0                    0           0                0
```

For the standalone preview script, inspect both files with the same range and window width and enable window RMS in both inspections. The script writes the comparison to JSON.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --frames-per-window 2 --include-window-rms > before.json
./example-build/portable_dsp_wav_gain --inspect output.wav --frames-per-window 2 --include-window-rms > after.json
python examples/standalone/wav_preview.py before.json delta.json --compare after.json --format json --include-window-rms
```

For local JSON or MCP, set includeWindowRms. This option can be combined with includeRms to also request the selected-range totals.

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","framesPerWindow":2,"includeWindowRms":true}}
```

```json
{"beforeRmsLinear":[0.1767766952966369],"afterRmsLinear":[0.25],"rmsDeltaLinear":[0.0732233047033631]}
```

#### Compare a selected range after applying gain

Create a stereo WAV in the local MCP audio directory. The example compares its last five frames after halving the gain. The first five frames are outside the comparison.

```python
import struct
import wave

with wave.open("gain-rms-stereo.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<2h", 1, -1) * 5
                       + struct.pack("<10h", 8192, -16384, -8192, 0, 16384, 0, 0, 8192, 1024, -1024))
```

Apply gain through MCP, then use the returned WAV name for the comparison. Select the same source frames in the original and processed WAVs.

```json
{"name":"portable_dsp_wav_gain","arguments":{"source":"gain-rms-stereo.wav","destination":"gain-rms-half.wav","linearGain":0.5}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"gain-rms-stereo.wav","after":"gain-rms-half.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeWindowRms":true}}
```

```text
Source frames    Before RMS (Left, Right)   After RMS (Left, Right)
5–6              0.25, 0.353553             0.125, 0.176777
7–8              0.353553, 0.176777         0.176777, 0.088388
9                0.03125, 0.03125           0.015625, 0.015625
```

The last window contains just one frame. Both channels have an RMS change of −0.015625 in that window.

### Compare Mid/Side RMS across aligned windows

Compare how much of each stereo window remains in the mono sum and how much is in the channel difference. Mid is (L + R) / 2 and Side is (L − R) / 2. The measurement uses linear PCM16 amplitude before rounding either component back to PCM16.

```python
import struct
import wave

before = [(8192, 8192), (-8192, -8192), (8192, 0), (0, 8192), (0, 0)]
after = [(8192, -8192), (-8192, 8192), (16384, 0), (0, 0), (32767, -32768)]
for name, frames in (("mid-side-before.wav", before), ("mid-side-after.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(8) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

Enable includeMidSideWindowRms in the local JSON or MCP comparison request. For saved inspection reports, enable the Mid/Side window option both when inspecting the WAVs and when comparing the JSON reports.

```json
{"method":"compare","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowRms":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowRms":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect mid-side-before.wav 2 5 --frames-per-window 2 --include-mid-side-window-rms > before.json
./example-build/portable_dsp_wav_gain --inspect mid-side-after.wav 2 5 --frames-per-window 2 --include-mid-side-window-rms > after.json
python examples/standalone/wav_preview.py before.json mid-side-rms-delta.json --compare after.json --format json --include-mid-side-window-rms
```

| File frames | beforeMidSideRms | afterMidSideRms | midSideRmsDelta |
| --- | --- | --- | --- |
| 2–3 | `(0.25, 0)` | `(0, 0.25)` | `(-0.25, 0.25)` |
| 4–5 | `(0.125, 0.125)` | `(0.176777, 0.176777)` | `(0.051777, 0.051777)` |
| 6 | `(0, 0)` | `(1/65536, 65535/65536)` | `(1/65536, 65535/65536)` |

The table shows Mid and Side pairs and rounds the second row to six decimal places. JSON labels the two values midLinear and sideLinear. Each signed difference subtracts the before RMS from the after RMS. A silent stereo window has zero RMS in both components, while all three fields are null for a mono window.

#### Compare Mid/Side peaks and RMS together

Use the same WAVs to compare the largest absolute amplitudes as well as the RMS in each window. In frames 4–5 the processed signal has a Mid and Side peak of 0.25 in a single frame. Its RMS is about 0.176777 in both components because the other frame is silent.

```json
{"method":"compare","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true,"includeMidSideWindowRms":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true,"includeMidSideWindowRms":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect mid-side-before.wav 2 5 --frames-per-window 2 --include-mid-side-window-peaks --include-mid-side-window-rms > before.json
./example-build/portable_dsp_wav_gain --inspect mid-side-after.wav 2 5 --frames-per-window 2 --include-mid-side-window-peaks --include-mid-side-window-rms > after.json
python examples/standalone/wav_preview.py before.json mid-side-level-delta.json --compare after.json --format json --include-mid-side-window-peaks --include-mid-side-window-rms
```

| File frames | beforeMidSidePeak | afterMidSidePeak | midSidePeakDelta |
| --- | --- | --- | --- |
| 2–3 | `(0.25, 0)` | `(0, 0.25)` | `(-0.25, 0.25)` |
| 4–5 | `(0.125, 0.125)` | `(0.25, 0.25)` | `(0.125, 0.125)` |
| 6 | `(0, 0)` | `(1/65536, 65535/65536)` | `(1/65536, 65535/65536)` |

Peak values and after-minus-before differences are in linear amplitude, in Mid and Side order. A mono window has null values for the before peak, after peak and difference.

### Compare stereo similarity across aligned windows

Compare the normalized dot product of the left and right channels over the same source frames in two WAVs. A value of 1 means the waveforms are proportional with the same polarity. A value of −1 means opposite polarity, and 0 means their dot product is zero.

```python
import struct
import wave

before = [(4096, 4096), (4096, 4096), (4096, 0), (0, 4096), (4096, 0)]
after = [(4096, -4096), (4096, -4096), (4096, 4096), (4096, 4096), (4096, 4096)]
for name, frames in (("stereo-before.wav", before), ("stereo-after.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(8) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

Enable includeStereoWindowSimilarity in the local JSON or MCP comparison request. For saved inspection reports, enable the stereo window option both when inspecting the WAVs and when comparing the JSON reports.

```json
{"method":"compare","arguments":{"before":"stereo-before.wav","after":"stereo-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeStereoWindowSimilarity":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"stereo-before.wav","after":"stereo-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeStereoWindowSimilarity":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect stereo-before.wav 2 5 --frames-per-window 2 --include-stereo-window-similarity > before.json
./example-build/portable_dsp_wav_gain --inspect stereo-after.wav 2 5 --frames-per-window 2 --include-stereo-window-similarity > after.json
python examples/standalone/wav_preview.py before.json stereo-delta.json --compare after.json --format json --include-stereo-window-similarity
```

| File frames | beforeStereoSimilarity | afterStereoSimilarity | stereoSimilarityDelta |
| --- | --- | --- | --- |
| 2–3 | 1 | −1 | −2 |
| 4–5 | 0 | 1 | 1 |
| 6 | `null` | 1 | `null` |

The difference is the after value minus the before value and ranges from −2 to 2. A mono window or a stereo window with a silent channel has a null similarity. If either value is null, the difference is also null.

### Compare peak frame positions across aligned windows

Use the same frame range and window size for both WAVs to see whether a channel's loudest sample moved. The first sample with the largest absolute amplitude wins a tie. Positions are zero-based frame numbers from the beginning of each WAV.

```python
import struct
import wave

before = [(500, -500), (-500, 100), (0, 0), (0, 0), (100, 100)]
after = [(0, 500), (500, -500), (0, 700), (0, 0), (100, 0)]
for name, frames in (("peak-before.wav", before), ("peak-after.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(12) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

Enable includeWindowPeakFrames on a local JSON or MCP comparison request. For saved inspection reports, enable the peak frame option when inspecting both WAVs and when comparing the JSON reports.

```json
{"method":"compare","arguments":{"before":"peak-before.wav","after":"peak-after.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPeakFrames":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"peak-before.wav","after":"peak-after.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPeakFrames":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect peak-before.wav 3 5 --frames-per-window 2 --include-window-peak-frames > before.json
./example-build/portable_dsp_wav_gain --inspect peak-after.wav 3 5 --frames-per-window 2 --include-window-peak-frames > after.json
python examples/standalone/wav_preview.py before.json peak-frame-delta.json --compare after.json --format json --include-window-peak-frames
```

| File frames | beforePeakFrames | afterPeakFrames | peakFrameDelta |
| --- | --- | --- | --- |
| 3–4 | `[3, 3]` | `[4, 3]` | `[1, 0]` |
| 5–6 | `[null, null]` | `[null, 5]` | `[null, null]` |
| 7 | `[7, 7]` | `[7, null]` | `[0, null]` |

Each pair is in left, right order. The difference is the after position minus the before position. A silent channel has a null position, and the difference is null whenever either position is null.

#### Extract excerpts centered on both peaks

Use the two WAVs and the MCP comparison above. The first window's left-channel peaks are at frames 3 and 4. Start each excerpt one frame before its own peak and extract three frames. The second frame of each new WAV now contains the detected peak, so the two excerpts can be compared with the peaks aligned.

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"peak-before.wav","destination":"peak-excerpt-before.wav","startFrame":2,"frameCount":3}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"peak-after.wav","destination":"peak-excerpt-after.wav","startFrame":3,"frameCount":3}}
```

```text
Excerpt         First stereo frame    Peak frame (L, R)    Last stereo frame
Before          (0, 0)                (500, -500)         (-500, 100)
After           (0, 500)              (500, -500)         (0, 700)
```

The comparison chooses the position using the left channel. Extraction keeps both channels and can include frames outside the comparison window. For other WAVs, check that both peaks exist and that the entire three-frame excerpt fits inside each source before requesting the same centered excerpts.

### Compare PCM16 limit counts across aligned windows

Use this comparison to find where a gain change adds or removes samples at the PCM16 endpoints. Counts are separate for −32768 and 32767 and follow file channel order. The signed difference is the processed count minus the original count.

Inspect both WAVs with the same frame range and window size, then compare the saved reports in JSON mode. Local JSON and MCP can measure and compare both WAVs in one request.

```python
import struct
import wave

before = [(-32768, 32767), (0, -32768), (32767, 0), (32766, -32767), (0, 32767)]
after = [(0, 32767), (32767, -32768), (32767, 32767), (32767, -32768), (0, 32766)]
for name, frames in (("input.wav", before), ("output.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(3 * 4) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 3 5 --frames-per-window 2 --include-window-pcm16-limits > before.json
./example-build/portable_dsp_wav_gain --inspect output.wav 3 5 --frames-per-window 2 --include-window-pcm16-limits > after.json
python examples/standalone/wav_preview.py before.json limits-delta.json --compare after.json --format json --include-window-pcm16-limits
```

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPcm16Limits":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"input.wav","after":"output.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPcm16Limits":true}}
```

In this measured stereo example, the final window is one frame long. Each pair shows the change in the negative and positive counts, in that order.

| File frames | Left channel | Right channel |
| --- | --- | --- |
| 3–4 | −1, +1 | 0, 0 |
| 5–6 | 0, +1 | +1, +1 |
| 7 | 0, 0 | 0, −1 |

Each window adds beforePcm16Limits, afterPcm16Limits and pcm16LimitsDelta. These endpoint counts describe the samples in the saved files. Use the processing report's clip counts to see how many samples were clipped during a gain operation.

### Compare DC offset across aligned windows

Compare the signed mean amplitude of each channel before and after processing over the same source frames. Both WAVs must have the same sample rate and channel count. The values in each window follow file channel order.

```text
File frames   Before stereo means   After stereo means   DC offset change
3–4           -1, 32767/32768       32767/32768, -1       65535/32768, -65535/32768
5–6            0.25, -0.125         0, 0                 -0.25, 0.125
7              1/32768, -1/32768    0, 0                 -1/32768, 1/32768
```

The difference is the processed offset minus the original offset. A change from −32768 to 32767 gives a linear difference of 65535/32768. A short final window uses its actual frame count.

To compare saved inspection reports, enable window DC offset on both and use the preview script in JSON mode. For local JSON or MCP, enable includeWindowDcOffset on the comparison request.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 3 5 --frames-per-window 2 --include-window-dc-offset > before.json
./example-build/portable_dsp_wav_gain --inspect output.wav 3 5 --frames-per-window 2 --include-window-dc-offset > after.json
python examples/standalone/wav_preview.py before.json dc-delta.json --compare after.json --format json --include-window-dc-offset
```

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowDcOffset":true}}
```

```json
{"beforeDcOffsetLinear":[0.25,-0.125],"afterDcOffsetLinear":[0,0],"dcOffsetDeltaLinear":[-0.25,0.125]}
```

#### Check local bias after removing the whole-file offset

Create this five-frame stereo WAV in the local MCP audio directory. Its first and second windows have different DC offsets. Apply DC removal to the entire WAV, then compare the original and the returned WAV in aligned windows.

```python
import struct
import wave

with wave.open("changing-offset.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 9216, -3072, 7168, -5120, 17408, -7168, 15360, -9216, 12288, -6144))
```

```json
{"name":"portable_dsp_wav_remove_dc_offset","arguments":{"source":"changing-offset.wav","destination":"centered.wav"}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"changing-offset.wav","after":"centered.wav","framesPerWindow":2,"includeWindowDcOffset":true}}
```

```text
File frames    Before DC (Left, Right)    After DC (Left, Right)
0–1              0.25,  -0.125             -0.125,  0.0625
2–3              0.5,   -0.25               0.125, -0.0625
4                0.375, -0.1875             0,      0
Whole WAV        0.375, -0.1875             0,      0
```

The whole-file mean reaches zero in both channels. In the first two windows, the remaining offsets have opposite signs. The last window contains one frame and is centered exactly.

### Extract a PCM frame range to a new WAV

The standalone command copies a selected frame range from mono or stereo PCM16 or packed PCM24 into a new WAV at the original sample width, sample rate and channel order. It writes a standard PCM header and omits ancillary chunks. An odd-length data chunk receives one padding byte outside the sample data. CLI, local JSON and MCP report `sampleBits: 24` when the excerpt is PCM24.

```sh
./example-build/portable_dsp_wav_gain --extract input.wav excerpt.wav 4095 3
```

The command takes a zero-based start frame and a frame count. This example includes frames 4095 through 4097. A zero-length range may start at the end of the file. Out-of-range requests and existing destination files are rejected.

```json
{"operation":"extract","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":3,"startFrame":4095,"sourceFrames":4100}
```

Use the descriptor command to discover the supported audio format and frame parameters.

```sh
./example-build/portable_dsp_wav_gain --describe-extraction
```

To extract through the local JSON adapter, pass the source and destination names within the configured audio directory. For MCP, use the same arguments with the tool named below the request. Both adapters return the new WAV name and the extraction result.

```json
{"method":"extract","arguments":{"source":"input.wav","destination":"excerpt.wav","startFrame":4095,"frameCount":3}}
```

```text
portable_dsp_wav_extract
```

### Normalize a WAV to a target peak

The CLI and MCP also accept WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container when each sample's lowest byte is zero. Peak measurement uses all 24 valid bits. The output is packed PCM24 at the original sample rate, channel count and frame count. Results include `sampleBits: 24` and `sourceContainerBits: 32`.

The standalone command measures the highest absolute PCM sample across all channels, then applies one linear gain to the entire file. Enter a target from 0 to 1. Using the same gain on every channel preserves their relative levels apart from PCM rounding and clipping.

```sh
./example-build/portable_dsp_wav_gain --normalize input.wav normalized.wav 0.75
./example-build/portable_dsp_wav_gain --describe-normalization
```

The result reports the requested peak, the measured input and output peaks, the gain and the number of clipped samples. Silent or empty inputs use unity gain and have an output peak of zero. The output keeps the bit depth for mono or stereo PCM16 and packed PCM24. At a target of 1, PCM16 saturates to −32,768 or +32,767 and PCM24 to −8,388,608 or +8,388,607. In a positive-only PCM24 file, the highest reported output peak is 1 − 2⁻²³, even when the requested target is 1. PCM24 results include `sampleBits: 24`.

```json
{"operation":"normalize","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":4100,"targetPeakLinear":0.75,"sourcePeakLinear":0.5,"outputPeakLinear":0.75,"linearGain":1.5,"clippedSamples":0}
```

For the local JSON adapter, send `describe_normalization` to read the input schema or send the following request to process a file.

```json
{"method":"normalize","arguments":{"source":"input.wav","destination":"normalized.wav","targetPeakLinear":0.75}}
```

The local MCP server advertises `portable_dsp_wav_normalize` when the executable supports it. Both adapters take WAV names within the configured audio directory and return the new file name in `artifact` and measured levels in `audioResult`. An invalid target returns `invalid_target_peak`. An existing destination returns `output_open` and keeps its original contents.

### Compare levels after normalization

To reproduce the MCP example, create this four-frame stereo WAV in the configured audio directory. Keep the destination name unused.

```python
import struct
import wave

with wave.open("normalize-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<8h", 16384, -32768, -16384, 0, 0, 0, 0, 0))
```

After initializing the local MCP connection, send these parameters for the first tool call.

```json
{"name":"portable_dsp_wav_normalize","arguments":{"source":"normalize-source.wav","destination":"normalized.wav","targetPeakLinear":0.5}}
```

On success, read the returned file name from the structured result and use it as the comparison's second input. In this example the second call uses two frames per window and requests RMS levels over the full file.

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"normalize-source.wav","after":"normalized.wav","framesPerWindow":2,"includeRms":true}}
```

In the first window, the left peak drops from 0.5 to 0.25 and the right peak from 1 to 0.5. The second window stays silent. The whole-file RMS levels are halved on both channels.

### Fade the beginning and end of a WAV

The CLI and MCP accept WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container when the lowest byte of each sample is zero. The fade keeps the sample rate, channel count and frame positions and writes packed PCM24. The result reports `sampleBits: 24` and `sourceContainerBits: 32`. The same fade lengths produce the same PCM samples with either PCM24 input encoding.

Use linear fades to bring a mono or stereo PCM16 or packed PCM24 WAV in from silence or take it out to silence. Both channels use the same gain at each frame. The output keeps the sample width, and a PCM24 result includes `sampleBits: 24` with the peak measured on the written samples.

```sh
./example-build/portable_dsp_wav_gain --fade input.wav faded.wav 5 9
./example-build/portable_dsp_wav_gain --describe-fade
```

The two counts include both endpoints of each fade. Zero skips that fade. Each active fade needs at least two frames, and the sum of both counts must fit in the input. The example below shows the gains for the first and last frames of a 4,100-frame WAV.

```text
frame   0     1     2     3     4   …   4091  4092  …  4095  4096  …  4099
gain    0     0.25  0.50  0.75  1   …   1     0.875 …  0.50  0.375 …  0
```

This command creates a new WAV and returns the frame counts and the measured output peak. An invalid count returns `invalid_fade_frames`. An existing destination returns `output_open` and keeps its original contents.

For the local JSON adapter, send `describe_fade` to read the input schema or send the following request to process a file.

```json
{"method":"fade","arguments":{"source":"input.wav","destination":"faded.wav","fadeInFrames":5,"fadeOutFrames":9}}
```

The local MCP server offers `portable_dsp_wav_fade` when the executable supports it. The response gives the generated file name in `artifact.name` and the measured peak in `audioResult.outputPeakLinear`. Use the returned file name to inspect the output or compare it with the original.

### Extract a clip and fade its edges

Create this eight-frame stereo PCM16 WAV in the configured audio directory. Use unused names for the excerpt and the faded output.

```python
import struct
import wave

samples = (30000, -30000, 16000, -8000, 12000, -4000, 8000, -12000,
           4000, -16000, -8000, 12000, -12000, 8000, -30000, 30000)
with wave.open("excerpt-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<16h", *samples))
```

After initializing the local MCP connection, extract source frames 1 through 6 with this tool call. Frame indices start at zero.

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"excerpt-source.wav","destination":"excerpt.wav","startFrame":1,"frameCount":6}}
```

On success, take the excerpt file name from `structuredContent.artifact.name` and pass it as the source of the fade. The fade lengths apply to the six-frame excerpt.

```json
{"name":"portable_dsp_wav_fade","arguments":{"source":"excerpt.wav","destination":"faded-excerpt.wav","fadeInFrames":3,"fadeOutFrames":3}}
```

The first and last excerpt frames become silent. Each channel follows the same 0, 0.5, 1, 1, 0.5, 0 gain sequence. The original source and the excerpt remain available as separate files.

### Convert a stereo WAV to mono

The CLI and MCP also accept stereo WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container and a zero low byte for each sample. They average the 24-bit sample values and write packed PCM24 mono. The result includes `sampleBits: 24` and `sourceContainerBits: 32`.

Use downmix to make a mono WAV from stereo PCM16 or packed PCM24. It preserves the sample width, sample rate and frame count. PCM24 results include `sampleBits: 24`.

```sh
./example-build/portable_dsp_wav_gain --downmix input.wav mono.wav
./example-build/portable_dsp_wav_gain --describe-downmix
```

Each output sample is the arithmetic mean of the left and right samples. Halfway values round away from zero. Equal signals keep their level, and signals with equal magnitude and opposite sign cancel.

```text
 L      R       (L + R) / 2  →  PCM16
 8192    8192       8192        8192
 8192       0       4096        4096
 8192   -8192          0           0
 2000    2001       2000.5      2001
-2000   -2001      -2000.5     -2001
```

The command creates a new WAV and reports the channel counts and the measured output peak. A mono input returns `unsupported_wave`. An existing destination returns `output_open` and keeps its original contents.

For the local JSON adapter, send `describe_downmix` to read the input schema or send the following request to process a file.

```json
{"method":"downmix","arguments":{"source":"input.wav","destination":"mono.wav"}}
```

The local MCP server offers `portable_dsp_wav_downmix` when the executable supports it. The result reports two source channels and one output channel, along with the generated file name and the measured output peak.

### Export one channel of a stereo WAV

Channel selection also reads stereo WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container and a zero low byte on both channels. The selected channel is copied sample for sample to packed PCM24, and the receipt reports `sourceContainerBits: 32`.

Select the left or right channel of a stereo PCM16 or packed PCM24 WAV. The mono output keeps the selected samples, sample width, sample rate and frame count. A PCM24 result includes `sampleBits: 24`.

```sh
./example-build/portable_dsp_wav_gain --select-channel stereo.wav left.wav left
./example-build/portable_dsp_wav_gain --select-channel stereo.wav right.wav right
./example-build/portable_dsp_wav_gain --describe-channel-selection
```

```text
stereo PCM16   (8192, -4096)    (-8192, 1024)
left.wav        8192           -8192
right.wav      -4096            1024
```

The result reports the selected channel and its measured peak. An unknown channel name returns `invalid_channel`. A mono input returns `unsupported_wave`.

For the local JSON adapter, send `describe_channel_selection` to read the input schema or send the following request to process a file.

```json
{"method":"selectChannel","arguments":{"source":"stereo.wav","destination":"left.wav","sourceChannel":"left"}}
```

Pass the same arguments to `portable_dsp_wav_select_channel` over MCP. The result includes the generated WAV file name and the selected channel in `audioResult.sourceChannel`.

### Join two mono WAV files as stereo

Use two mono PCM16 WAVs or two mono PCM24 WAVs with the same sample rate and frame count. Each PCM24 input may use packed samples or a 32-bit container with 24 valid bits and zero low padding. The first input becomes the left channel and the second becomes the right, preserving the samples and their positions. The packed PCM24 output reports `sampleBits: 24` and reports `leftSourceContainerBits: 32` or `rightSourceContainerBits: 32` for each applicable input.

```sh
./example-build/portable_dsp_wav_gain --join-stereo left.wav right.wav stereo.wav
./example-build/portable_dsp_wav_gain --describe-stereo-join
```

```text
left.wav       8192   -8192
right.wav     -4096    1024
stereo.wav    (8192, -4096)   (-8192, 1024)
```

The command returns the output sample rate, channel count and frame count. Different input rates, frame counts or valid bit depths return `incompatible_waves`. A stereo input returns `unsupported_wave`. The command uses a new destination and returns `output_limit` if the stereo result exceeds a RIFF header limit.

For the local JSON adapter, send `describe_stereo_join` to read the input schema or send the following request to process two files.

```json
{"method":"joinStereo","arguments":{"left":"left.wav","right":"right.wav","destination":"stereo.wav"}}
```

Pass the same arguments to `portable_dsp_wav_join_stereo` over MCP. Both input names and the output name must be in the configured audio directory.

### Split and rejoin a stereo WAV with MCP

Create the four-frame stereo WAV from the [normalization example](#compare-levels-after-normalization). Initialize the local MCP connection and choose new names for the three output files.

```json
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"normalize-source.wav","destination":"split-left.wav","sourceChannel":"left"}}
```

```json
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"normalize-source.wav","destination":"split-right.wav","sourceChannel":"right"}}
```

After each call succeeds, read the side from `structuredContent.audioResult.sourceChannel` and the file name from `structuredContent.artifact.name`. Use these to populate the matching left and right arguments of the join.

```json
{"name":"portable_dsp_wav_join_stereo","arguments":{"left":"split-left.wav","right":"split-right.wav","destination":"rejoined.wav"}}
```

After a successful join, check the channel count, sample width, sample rate, frame count and PCM samples.

```python
import wave

with wave.open("normalize-source.wav", "rb") as source, wave.open("rejoined.wav", "rb") as rejoined:
    assert source.getparams()[:4] == rejoined.getparams()[:4] == (2, 2, 48000, 4)
    assert source.readframes(source.getnframes()) == rejoined.readframes(rejoined.getnframes())
```

### Append one WAV after another

Append two PCM16 or two PCM24 WAVs with the same sample rate and channel count in playback order. Each PCM24 input may use packed samples or a 32-bit container with 24 valid bits and zero low padding. The PCM24 output stores the original sample values in packed form. Its receipt reports `sampleBits: 24` and `firstSourceContainerBits: 32` or `secondSourceContainerBits: 32` for each applicable input. `firstFrames` is the output frame where the second input begins.

```sh
./example-build/portable_dsp_wav_gain --concatenate first.wav second.wav combined.wav
./example-build/portable_dsp_wav_gain --describe-concatenation
```

```text
first.wav      [0  …  4096]
second.wav                  [0  …  5]
combined.wav   [0  …  4096][4097 … 4102]
```

The response reports the two input frame counts and the total. The first frame of the second file begins at output frame 4097 in this example. Different sample rates, channel counts or sample widths return `incompatible_waves`.

For the local JSON adapter, send `describe_concatenation` to read the input schema or send the following request to process two files.

```json
{"method":"concatenate","arguments":{"first":"first.wav","second":"second.wav","destination":"combined.wav"}}
```

Pass the same arguments to `portable_dsp_wav_concatenate` over MCP. The output file name is in `artifact.name`. The value of `audioResult.firstFrames` gives the zero-based output frame where the second file begins. A zero-frame input contributes no samples.

### Reverse a WAV in time

Reverse the frame order of a mono or stereo PCM16 or PCM24 WAV while preserving the sample values, channel order, sample rate and frame count. PCM24 inputs may be packed or use a 32-bit container with a zero low byte per sample. The result is packed PCM24 with `sampleBits: 24`, plus `sourceContainerBits: 32` for the 32-bit container input. An odd data length gets RIFF padding outside the sample data.

```sh
./example-build/portable_dsp_wav_gain --reverse input.wav reversed.wav
./example-build/portable_dsp_wav_gain --describe-reverse
```

```text
input.wav      (8192, -4096)  (-8192, 1024)  (0, 0)
reversed.wav   (0, 0)         (-8192, 1024)  (8192, -4096)
```

Reversing the result again restores the original PCM samples. This also works with a zero-frame WAV.

For the local JSON adapter, send `describe_reverse` to read the input schema or send the following request to process a file.

```json
{"method":"reverse","arguments":{"source":"input.wav","destination":"reversed.wav"}}
```

Pass the same arguments to `portable_dsp_wav_reverse` over MCP. Use the generated WAV file name as the source of a second reversal to restore the sample order.

### Add silence to the ends of a WAV

Add silent frames before and after a mono or stereo PCM16 or PCM24 WAV. A count of zero skips that side. The output preserves the original sample values, sample rate and channel order. PCM24 inputs may be packed or use a 32-bit container with a zero low byte per sample. Both write packed PCM24 and report `sampleBits: 24`, with `sourceContainerBits: 32` for a 32-bit input container. Extract `sourceFrames` at `prefixFrames` to recover the original sample values.

```sh
./example-build/portable_dsp_wav_gain --pad-silence input.wav padded.wav 7 4100
./example-build/portable_dsp_wav_gain --describe-padding
```

```text
input.wav         [source PCM]
padded.wav   [7 silent][source PCM][4100 silent]
```

The result reports the source frame count, both padding lengths and the total. The prefix count gives the zero-based output position of the first source frame. An empty input can produce a WAV containing only silence.

For the local JSON adapter, send `describe_padding` to read the input schema or send the following request to process a file.

```json
{"method":"padSilence","arguments":{"source":"input.wav","destination":"padded.wav","prefixFrames":7,"suffixFrames":4100}}
```

Pass the same arguments to `portable_dsp_wav_pad_silence` over MCP. The result gives the new file name, the start frame of the original audio in that file and the original frame count.

### Recover the original frames after adding silence

Create the four-frame stereo WAV from the [normalization example](#compare-levels-after-normalization). Initialize the local MCP connection and add two silent frames before the clip and one after it.

```json
{"name":"portable_dsp_wav_pad_silence","arguments":{"source":"normalize-source.wav","destination":"padded.wav","prefixFrames":2,"suffixFrames":1}}
```

Read the file name from `structuredContent.artifact.name`. Set the extract start to `audioResult.prefixFrames` and its frame count to `audioResult.sourceFrames`. This keeps the quiet frames that were already part of the source.

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"padded.wav","destination":"restored.wav","startFrame":2,"frameCount":4}}
```

The extraction reports four output frames at start frame 2 of the seven-frame padded WAV. Compare the decoded PCM and audio format with the original.

```python
import wave

with wave.open("normalize-source.wav", "rb") as source, wave.open("restored.wav", "rb") as restored:
    assert source.getparams()[:4] == restored.getparams()[:4] == (2, 2, 48000, 4)
    assert source.readframes(source.getnframes()) == restored.readframes(restored.getnframes())
```

### Invert the polarity of a WAV

Flip the sign of PCM16 or PCM24 samples in the selected channels. Use `all` for mono or stereo, or `left` or `right` for one stereo channel. The output keeps the sample rate, frame count and channel order. PCM24 input may be packed or use a 32-bit container with a zero low byte in every sample. The result is packed PCM24 with `sampleBits: 24`, plus `sourceContainerBits: 32` for the 32-bit container input.

```sh
./example-build/portable_dsp_wav_gain --invert-polarity input.wav inverted.wav right
./example-build/portable_dsp_wav_gain --describe-polarity
```

```text
input.wav      (8192, -32768)   (-8192, 1024)
inverted.wav   (8192,  32767)   (-8192, -1024)
```

PCM16 has an asymmetric range. Inverting −32768 clips the result to 32767. The response counts those saturated samples. A second inversion turns them into −32767. For PCM24, the corresponding sequence is −8,388,608 → +8,388,607 → −8,388,607.

In the local JSON adapter, `describe_polarity` returns the input schema. The following request inverts the right channel.

```json
{"method":"invertPolarity","arguments":{"source":"input.wav","destination":"inverted.wav","sourceChannel":"right"}}
```

Over MCP, `portable_dsp_wav_invert_polarity` accepts the same arguments and returns the new WAV name. `audioResult.saturatedSamples` counts the saturated samples.

#### Check cancellation after a polarity inversion

Create a 48 kHz stereo PCM16 WAV named equal-channels.wav with the three frames below. Invert the right channel, then use the file name returned by the first tool as the source of the second tool.

```text
equal-channels.wav   (8192, 8192)   (-32768, -32768)   (-1024, -1024)
opposite.wav         (8192,-8192)   (-32768,  32767)   (-1024,  1024)
residual.wav          0             -1                 0
```

```json
{"name":"portable_dsp_wav_invert_polarity","arguments":{"source":"equal-channels.wav","destination":"opposite.wav","sourceChannel":"right"}}
```

```json
{"name":"portable_dsp_wav_downmix","arguments":{"source":"opposite.wav","destination":"residual.wav"}}
```

The two ordinary frames cancel. At the PCM16 limit, the remaining stereo sum is −1. The mono average is −0.5 and rounds to −1.

### Measure DC offset in a WAV

DC offset is the signed mean amplitude for each channel. Use it to check how far a signal is shifted away from zero. For PCM16, the inspection divides the sum of the samples by the frame count and by 32768.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --include-dc-offset
./example-build/portable_dsp_wav_gain --inspect input.wav 4094 5 --frames-per-window 2 --include-dc-offset
```

The option adds `dcOffsetLinear` to each channel in `levels`. It measures the selected range, or the whole file when no range is specified. A zero-frame selection reports zero. The windows in the example still report peaks.

```text
PCM16       -4096      0     8192    16384
linear     -0.125      0    0.250    0.500
mean         0.15625
```

For local JSON, set `includeDcOffset` in the inspection arguments.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4094,"frameCount":5,"framesPerWindow":2,"includeDcOffset":true}}
```

Pass the same arguments to `portable_dsp_wav_inspect` over MCP. The option appears in the input schema when the executable supports DC offset measurement. Set it to true to receive the signed mean for each channel.

#### Measure DC offset across successive windows

A positive bias in one part of a recording can cancel a negative bias elsewhere in the whole-range mean. Measure each window to see where the bias changes.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4 5 --frames-per-window 2 --include-dc-offset --include-window-dc-offset
```

```text
File frames   Left samples     Right samples     dcOffsetLinear (Left, Right)
4–5            8192, 8192      -4096, -4096                [0.25, -0.125]
6–7           -8192, -8192      4096, 4096                [-0.25, 0.125]
8                 0                0                      [0, 0]
4–8 (whole range)                                         [0, 0]
```

Each window reports signed mean linear amplitudes in file channel order. A short final window uses its actual frame count. An empty range returns no windows.

Request a positive framesPerWindow and enable includeWindowDcOffset for local JSON or MCP. The optional includeDcOffset also reports the mean over the entire selected range.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4,"frameCount":5,"framesPerWindow":2,"includeDcOffset":true,"includeWindowDcOffset":true}}
```

#### Center an excerpt with a local DC offset

Create this stereo WAV in the local MCP server's audio directory. The first and second windows have opposite DC offsets, and their means cancel in the whole-file measurement.

```python
import struct
import wave

with wave.open("varying-bias.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 9216, -3072, 7168, -5120, -7168, 5120, -9216, 3072, 0, 0))
```

Inspect the windows and choose the one with a positive left offset. Use its start and length to extract it. Pass the returned file name to DC removal, then inspect the corrected file.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"varying-bias.wav","framesPerWindow":2,"includeDcOffset":true,"includeWindowDcOffset":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"varying-bias.wav","destination":"biased-clip.wav","startFrame":0,"frameCount":2}}
{"name":"portable_dsp_wav_remove_dc_offset","arguments":{"source":"biased-clip.wav","destination":"centered-clip.wav"}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"centered-clip.wav","includeDcOffset":true}}
```

```text
Whole-file DC    [0, 0]
Selected DC      [0.25, -0.125]
Corrected DC     [0, 0]
Corrected PCM16  (1024, 1024), (-1024, -1024)
```

The corrected excerpt keeps the variation around zero and has no clipped samples. The original and the uncorrected excerpt remain available as separate WAV files.

### Count PCM16 limit samples in a WAV

Use this inspection to see how often a recording reaches each PCM16 limit. A sample at either limit can be valid audio. This count alone cannot establish whether earlier processing clipped the recording.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 3 --include-pcm16-limits
```

```text
Frame        0        1        2         -32768 count    32767 count
Left    -32768    32767    32766              1              1
Right        0   -32768   -32767              1              0
```

The count covers the selected range, or the whole file when no range is supplied. The result lists channels in file order. An empty range gives zero counts. Window data still reports peaks.

```json
[{"negativeSamples":1,"positiveSamples":1},{"negativeSamples":1,"positiveSamples":0}]
```

Each entry above is the value of the corresponding channel's `levels[].pcm16Limits` field. The local JSON adapter accepts the following request.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":3,"includePcm16Limits":true}}
```

Use the same arguments with the MCP inspection tool. Check the input schema for the option before calling an older executable through either adapter.

#### Count PCM16 endpoint samples across successive windows

Inspect windows to find where samples at either numeric endpoint are concentrated. The counts describe the stored samples. A recording can contain valid endpoint samples, so use the processing report to determine whether a known operation clipped.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 5 --frames-per-window 2 --include-window-pcm16-limits
```

```text
Frames   Left samples       Right samples       Left (−,+)   Right (−,+)
0–1      -32768, 32767      32766, -32768          (1, 1)       (1, 0)
2–3           0, -32767         0, 32767           (0, 0)       (0, 1)
4        -32768             32767                  (1, 0)       (0, 1)
```

The optional pcm16Limits array inside each window follows file channel order. For each channel, negativeSamples counts −32768 and positiveSamples counts 32767. A short final window counts only the remaining frames.

Use a positive framesPerWindow and enable includeWindowPcm16Limits in local JSON or MCP. Enable includePcm16Limits as well to get totals for the whole selected range.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":5,"framesPerWindow":2,"includeWindowPcm16Limits":true}}
```

#### Compare PCM16 endpoints by window after applying gain

Create this mono WAV in the local MCP audio directory. Apply gain, then compare the original and processed WAV across two three-frame windows.

```python
import struct
import wave

with open("gain-windows.wav", "xb") as file, wave.open(file, "wb") as output:
    output.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 16384, 0, 0, 20000, -32768, 0))
```

Pass artifact.name from the gain response as after in the comparison request. The comparison returns the endpoint counts before and after processing and their signed differences.

```json
{"name":"portable_dsp_wav_gain","arguments":{"source":"gain-windows.wav","destination":"gain-windows-output.wav","linearGain":1.99993896484375}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"gain-windows.wav","after":"gain-windows-output.wav","framesPerWindow":3,"includeWindowPcm16Limits":true}}
```

```text
Frames   Input PCM16          Output PCM16          Endpoints (−,+) before → after   Delta
0–2      16384,     0, 0      32767,     0, 0             (0,0) → (0,1)               (0,+1)
3–5      20000, -32768, 0     32767, -32768, 0            (1,0) → (1,1)               (0,+1)
```

The gain report counts 2 clipped samples across the file. The saved WAV contains 3 samples at the PCM16 endpoints. In the first window, the gain takes 16384 to 32767 exactly. In the second, it pushes 20000 and −32768 beyond the limits and clips them.

#### Inspect before and after applying gain

To compare the two counts, create a three-frame mono PCM16 WAV and initialize the local MCP connection.

```python
import struct
import wave

with wave.open("gain-limits.wav", "wb") as output:
    output.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<3h", -32768, 16384, 20000))
```

Call the inspection tool, apply gain, then inspect the generated WAV. Use the file name returned by the gain tool as the source of the final call.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"gain-limits.wav","includePcm16Limits":true}}
{"name":"portable_dsp_wav_gain","arguments":{"source":"gain-limits.wav","destination":"gain-limits-output.wav","linearGain":1.99993896484375}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"gain-limits-output.wav","includePcm16Limits":true}}
```

```text
Input sample     After gain and PCM16 conversion    Clipped by gain
     -32768                  -32768                       yes
      16384                   32767                       no
      20000                   32767                       yes
```

The source has one sample at a limit. The output has three. The gain operation reports two clipped samples because 16384 reaches 32767 exactly with this gain.

### Compare the left and right channels of a WAV

Inspect aligned stereo PCM16 samples before converting a mix to mono. The measurement compares the two channels over the entire selected range, or the whole file by default. Peak windows report their individual peak levels.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 2 --include-stereo-similarity
```

```text
Left samples       Right samples      stereoSimilarity
 8192, -8192         8192, -8192             1
 8192, -8192        -8192,  8192            -1
 8192, -8192         8192,  8192             0
 8192, -8192            0,     0          null
```

The value is the sum of the paired sample products divided by the square root of the product of the two channel energies. Each energy is the sum of squared samples. The calculation keeps any DC offset and compares samples at the same frame.

A value near −1 indicates opposite polarity between matching waveforms and can warn of cancellation in a mono mix. Zero means the products sum to zero over this range. Mono input, an empty range, or silence in either channel returns null.

Send the following request to the local JSON adapter. Use the same arguments with the MCP inspection tool. Both publish the optional input when the executable supports it.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":2,"includeStereoSimilarity":true}}
```

#### Compare stereo similarity across successive windows

Check whether stereo channels change from aligned to opposite polarity during a recording. Each window compares samples at the same file frame using the same normalized dot product as the whole-range measurement.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-stereo-similarity --include-stereo-window-similarity
```

```text
File frames    Left samples     Right samples    stereoSimilarity
5–6            8192, -8192      8192, -8192               1
7–8            8192, -8192     -8192,  8192              -1
9              8192                 0                   null
5–9 (whole range)                                         0
```

The optional stereoSimilarity field in each window ranges from −1 to 1. A silent channel or mono input gives null. An empty range returns no windows. The last window uses only its actual frames.

The following inspection asks for both the whole-range value and the values per window. Use the same arguments with local JSON or MCP.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeStereoSimilarity":true,"includeStereoWindowSimilarity":true}}
```

#### Preview an opposite-polarity window in mono

Create the five-frame stereo WAV below in the local MCP server's audio directory. The first two frames match, the next two have opposite polarity, and the final frame has only a left sample.

```python
import struct
import wave

with wave.open("polarity-change.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 8192, 8192, -8192, -8192, 8192, -8192, -8192, 8192, 8192, 0))
```

Scan the whole file and find the window with a negative similarity. Use that window's start and length for extraction. Then pass the returned stereo excerpt name to downmix.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"polarity-change.wav","framesPerWindow":2,"includeStereoSimilarity":true,"includeStereoWindowSimilarity":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"polarity-change.wav","destination":"negative-window.wav","startFrame":2,"frameCount":2}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"negative-window.wav","destination":"mono-preview.wav"}}
```

```text
Similarity, whole file       0
Similarity, by window        [1, -1, null]
Stereo excerpt, PCM16        (8192, -8192), (-8192, 8192)
Mono preview, PCM16          [0, 0]
```

The whole-file result combines both polarities. The preview isolates the two frames whose samples cancel when averaged. The excerpt and the preview use separate output files.

#### Verify a polarity correction before mixing to mono

The example copies one signal to both channels and deliberately inverts the right one. Use the recording setup and an audition to decide which channel to invert on other material.

```python
import struct
import wave

with open("opposed-pair.wav", "xb") as file, wave.open(file, "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 8192, -8192, -4096, 4096, 0, 0))
```

Explicitly invert the right channel over MCP, then compare the original and corrected WAVs in two-frame windows. Use artifact.name from the inversion as the comparison's after file and as the source for the corrected mono mix.

```json
{"name":"portable_dsp_wav_invert_polarity","arguments":{"source":"opposed-pair.wav","destination":"aligned-pair.wav","sourceChannel":"right"}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"opposed-pair.wav","after":"aligned-pair.wav","framesPerWindow":2,"includeStereoWindowSimilarity":true}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"opposed-pair.wav","destination":"opposed-mono.wav"}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"aligned-pair.wav","destination":"aligned-mono.wav"}}
```

```text
File frames    Similarity before    Similarity after    Delta
0–1                    -1                    1             2
2                     null                 null          null

Source WAV          Mono WAV            PCM16 samples
opposed-pair.wav    opposed-mono.wav    [0, 0, 0]
aligned-pair.wav    aligned-mono.wav    [8192, -4096, 0]
```

### Measure mid and side RMS in a WAV

Use these levels to see how much of a stereo signal remains when averaged to mono and how much is in the difference between the channels.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 2 --include-mid-side-rms
```

```text
Left samples       Right samples      midLinear    sideLinear
 8192, -8192          8192, -8192          0.25          0
 8192, -8192         -8192,  8192          0             0.25
    1                    0                 1/65536       1/65536
```

For each frame, mid is half the sum of left and right. Side is half the difference between left and right. The tool divides by 32768 and computes RMS before rounding to PCM16. The values cover the entire requested range.

Silent and empty stereo ranges give two zeros. Mono input returns null. The optional result is named midSideRms.

Send the following request to the local JSON adapter, or use the same arguments with the MCP inspection tool. The option appears when the executable supports it.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":2,"includeMidSideRms":true}}
```

#### Compare Mid with the written mono WAV

This three-frame example shows what happens when the exact average of the two channels falls halfway between PCM16 sample values.

```python
import struct
import wave

with wave.open("half-step-stereo.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 1, 0, -1, 0, -32768, 32767))
```

Inspect the original with the local MCP connection, downmix it, then use the returned file name to inspect the written mono WAV.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"half-step-stereo.wav","includeMidSideRms":true}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"half-step-stereo.wav","destination":"half-step-mono.wav"}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"half-step-mono.wav","includeMidSideRms":true}}
```

```text
Left       Right      Exact average     Written mono sample
    1          0            0.5                  1
   -1          0           -0.5                 -1
-32768      32767           -0.5                 -1
```

The Mid RMS is 1/65536 in linear amplitude. The mono WAV has RMS 1/32768 because downmix rounds half ties away from zero. Use the mono channel's RMS to measure the written file.

### Find each channel's peak frame within a window

Use peakFrames to locate the peaks reported in peakLinear. The array follows file channel order. Frame zero is the start of the WAV, even when the selected range starts later.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-window-peak-frames
```

```text
File frames   Left samples   Right samples    peakFrames (Left, Right)
5–6            8192,-8192       0, 8192               [5, 6]
7–8               0,    0       0,-4096               [null, 8]
9                 0             0                     [null, null]
```

When equal nonzero peaks occur in a channel, the result gives the earliest frame, regardless of sign. A silent channel has a null position. An empty selection has no windows.

For local JSON or MCP inspection, set a positive framesPerWindow and enable includeWindowPeakFrames.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeWindowPeakFrames":true}}
```

#### Export the audio around one channel's peak

Create a stereo WAV with five silent frames followed by five frames with different left and right peaks. Inspect only frames 5 through 8.

```python
import struct
import wave

with wave.open("right-peak-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(bytes(5 * 4) + struct.pack("<10h", 8192, 0, -8192, 0, 4096, -16384, 2048, 0, 0, 0))
```

The right channel is the second entry in peakFrames. Use that file frame to extract the peak and its neighbors within the source file. Then pass the stereo excerpt returned by extraction to the channel selection tool.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"right-peak-source.wav","startFrame":5,"frameCount":4,"framesPerWindow":4,"includeWindowPeakFrames":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"right-peak-source.wav","destination":"right-peak-stereo.wav","startFrame":6,"frameCount":3}}
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"right-peak-stereo.wav","destination":"right-peak-mono.wav","sourceChannel":"right"}}
```

```text
Peak positions     [5, 7]
Stereo excerpt     (-8192, 0), (4096, -16384), (2048, 0)
Right channel      [0, -16384, 0]
```

The final WAV contains the right-channel samples in their original order. The stereo excerpt remains available as a separate file.

### Measure per-channel RMS across successive windows

Use per-channel RMS to measure how the signal level changes across the recording. The values are linear amplitudes in file channel order. Each window uses its actual frame count, including a shorter last window.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 2 5 --frames-per-window 2 --include-window-rms
```

```text
File frames   Left samples      Right samples       rmsLinear (Left, Right)
2–3           8192, -8192            0, 0                 [0.25, 0]
4–5              0, 0            16384, 0                 [0, 0.5 / sqrt(2)]
6               -1                  1                     [1/32768, 1/32768]
```

This option works on mono and stereo PCM16 WAVs. The file-wide or selected-range levels are also available in the same result. An empty range returns no windows.

Use a positive framesPerWindow and enable includeWindowRms with local JSON or MCP.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeWindowRms":true}}
```

#### Extract the window with the highest channel RMS

Create this stereo WAV in the local MCP audio directory. Its first window has a brief impulse. The next window carries a lower peak across all three frames.

```python
import struct
import wave

with wave.open("impulse-and-sustain.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<12h", 16384, 0, 0, 0, 0, 0, 12288, 2048, -12288, -2048, 12288, 2048))
```

Scan the file through MCP and compare the left RMS in each window. For a left-channel selection, use the first item in each channel array. Pass the winning window's start and actual frame count to extraction.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"impulse-and-sustain.wav","framesPerWindow":3,"includeWindowRms":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"impulse-and-sustain.wav","destination":"sustained.wav","startFrame":3,"frameCount":3}}
```

```text
Source frames    Left peak    Left RMS
0–2                0.5         0.5 / sqrt(3)
3–5                0.375       0.375
```

The second window has the higher RMS and is written to sustained.wav. Both stereo channels are copied for those three frames.

### Measure per-channel crest factor

Crest factor is the sample peak divided by RMS over the same frames. A larger ratio indicates that a peak stands farther above the average signal level. The result is a linear ratio. Silence and empty ranges report `null`.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor
```

For a five-frame stereo PCM16 file with the following samples, the complete range has a crest factor of √5 on the left and √(5/2) on the right. Each window uses its actual frame count.

| File frames | Left samples | Right samples | Window crest factor (left, right) |
| --- | --- | --- | --- |
| 0–1 | 16384, 0 | 0, 0 | √2, `null` |
| 2–3 | 0, 0 | −8192, 8192 | `null`, 1 |
| 4 | 0 | 0 | `null`, `null` |

Use `includeCrestFactor` for the selected range and `includeWindowCrestFactor` for successive windows. The range reports `crestFactorLinear` in each channel's `levels` entry. Each window reports an array in file channel order. Both options are advertised by MCP when the executable supports them.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"input.wav","includeCrestFactor":true,"framesPerWindow":2,"includeWindowCrestFactor":true}}
```

### Compare crest factor before and after processing

Use the same frame range and window length for both files. A delta is the after ratio minus the before ratio. If either side of the comparison is silent, the delta is `null`. In a four-frame channel with samples 24576, 8192, 0 and 0, halving the gain keeps the ratio at about 1.8974. Doubling the gain clips the first sample to 32767 and lowers the ratio to about 1.7888.

```sh
./example-build/portable_dsp_wav_gain --inspect before.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor > before.json
./example-build/portable_dsp_wav_gain --inspect after.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor > after.json
python examples/standalone/wav_preview.py before.json crest-delta.json --compare after.json --format json --include-crest-factor --include-window-crest-factor
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"before.wav","after":"after.wav","framesPerWindow":2,"includeCrestFactor":true,"includeWindowCrestFactor":true}}
```

### Measure mid and side peaks in a WAV

Use peak levels to find brief high amplitudes in the average of the channels or in the difference between them. A short impulse can have a high peak and a low RMS over the same range.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 3 --include-mid-side-peak --include-mid-side-rms
```

```text
Frame    Left     Right       Mid amplitude    Side amplitude
  0      8192      8192           0.25               0
  1      4096     -4096           0                  0.125
  2         0         0           0                  0
Peak                              0.25               0.125
```

The optional midSidePeak result gives the largest absolute linear amplitude for each component across the requested range, before PCM16 rounding. The two peaks can occur in different frames. Silent and empty stereo ranges return two zeros. Mono input returns null.

The following local JSON request asks for both peaks and RMS. Use the same arguments with the MCP inspection tool when its input schema lists the option.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":3,"includeMidSidePeak":true,"includeMidSideRms":true}}
```

#### Measure Mid and Side peaks across successive windows

Request Mid and Side peaks for each window to see how stereo content changes over time. The windows start at the selected first frame. If fewer frames remain than the requested width, the last window reports its actual length.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-mid-side-window-peaks
```

```text
Frames in the file   Left samples   Right samples    Mid peak    Side peak
5–6                  8192, 0         8192, 0           0.25        0
7–8                  4096, 0        -4096, 0           0           0.125
9                       1                0             1/65536     1/65536
```

The optional midSidePeak field inside each window gives its largest absolute Mid and Side amplitudes before PCM16 rounding. It is null for a mono window. An empty range returns an empty windows array.

For local JSON or MCP inspection, enable includeMidSideWindowPeaks and set framesPerWindow to a positive integer.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true}}
```

#### Measure Mid and Side RMS across successive windows

Compare a peak with the RMS in the same window to tell a brief spike from a sustained signal. RMS uses the actual number of frames in the window, including a shorter last window.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4 5 --frames-per-window 2 --include-mid-side-window-peaks --include-mid-side-window-rms
```

```text
Frames   Left samples   Right samples    Side samples      Side peak    Side RMS
4–5      8192, 8192     -8192, -8192      0.25, 0.25        0.25         0.25
6–7      8192, 0        -8192, 0          0.25, 0           0.25         0.25 / sqrt(2)
8          -1               0           -1/65536           1/65536      1/65536
```

The optional midSideRms field in each window reports linear amplitudes before PCM16 rounding. A mono window returns null. An empty range has no windows.

Both measurements can be requested in the same local JSON or MCP inspection. Set framesPerWindow to a positive integer.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true,"includeMidSideWindowRms":true}}
```

#### Open an excerpt around the strongest Side peak

Create a stereo file with ten frames. The first five frames are silent. The example scans the remaining frames in two windows of three and two frames.

```python
import struct
import wave

with wave.open("window-to-clip.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(bytes(5 * 4) + struct.pack("<10h", 8192, 8192, 0, 0, 4096, -4096, 2048, 2048, 16384, -16384))
```

Over local MCP, scan the range and choose the window with the highest Side peak. Inspect that window for the exact frame, then extract the peak and its neighbors within the file. Skip an empty scan or a null peak position.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"window-to-clip.wav","startFrame":5,"frameCount":5,"framesPerWindow":3,"includeMidSideWindowPeaks":true}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"window-to-clip.wav","startFrame":8,"frameCount":2,"includeMidSidePeakFrames":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"window-to-clip.wav","destination":"loud-side.wav","startFrame":8,"frameCount":2}}
```

```text
Scan             [5, 8) Side peak 0.125  |  [8, 10) Side peak 0.5
Inspect [8, 10)                             sideFrame = 9
Extract [8, 10)                             (2048, 2048), (16384, -16384)
```

The second window starts at frame 8 and the peak is at frame 9. The output includes its left neighbor. The file ends immediately after the peak.

#### Find the first frame of each Mid and Side peak

Read the frame positions when you need to open a short excerpt around a peak. Frame zero is the first frame of the file, including when the inspection starts later. Equal nonzero peaks of either sign report the earliest frame.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 480 3 --include-mid-side-peak-frames
```

```text
File frame      Left      Right      Mid amplitude    Side amplitude
   480          8192       8192          0.25              0
   481         -8192      -8192         -0.25              0
   482          4096      -4096          0                 0.125
```

```json
{"midSidePeakFrames":{"midFrame":480,"sideFrame":482}}
```

The position option can be requested on its own. A silent component has a null position. Empty stereo ranges return two null positions, and mono input returns null for the entire result.

Send this request to the local JSON adapter or use its arguments with the MCP inspection tool.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":480,"frameCount":3,"includeMidSidePeakFrames":true}}
```

#### Extract audio around a Mid or Side peak

Create a six-frame stereo WAV with a Mid peak at the first frame and a Side peak at the last frame. Use the audio directory configured for the local MCP server.

```python
import struct
import wave

with wave.open("edge-peaks.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<12h", 8192, 8192, 0, 0, 1024, 1024, -256, 256, 0, 0, 16384, -16384))
```

Inspect the whole file. The result reports peak frames 0 and 5 and a total of 6 frames.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"edge-peaks.wav","includeMidSidePeakFrames":true}}
```

For one neighboring frame on each side, calculate the start and exclusive end as follows. Use the frame count of the whole file. When inspecting a selected range, use the reported source frame count. Skip extraction when the selected peak position is null.

```python
start = max(0, peak_frame - 1)
end = min(source_frames, peak_frame + 2)
frame_count = end - start
```

The two requests below produce separate stereo excerpts. Each contains two frames because the other neighbor lies outside the file.

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"edge-peaks.wav","destination":"mid-peak.wav","startFrame":0,"frameCount":2}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"edge-peaks.wav","destination":"side-peak.wav","startFrame":4,"frameCount":2}}
```

```text
File frame       0       1       2       3       4       5
Mid peak         ^
Side peak                                                ^
mid-peak.wav     [-------]
side-peak.wav                                    [-------]
```

### Center a WAV around zero

Subtract each channel's mean to correct a constant DC offset in mono or stereo PCM16 or PCM24. PCM24 may use packed samples or a 32-bit container with 24 valid bits and zero low padding. The correction uses the 24-bit sample values and writes packed PCM24 at the original sample rate and frame count. The result reports `sampleBits: 24` and, for the 32-bit input container, `sourceContainerBits: 32`.

```sh
./example-build/portable_dsp_wav_gain --remove-dc-offset input.wav centered.wav
./example-build/portable_dsp_wav_gain --describe-dc-removal
```

The corrected samples are rounded to integers with halfway values rounded away from zero. For example, the samples below have a mean of 2.5 before correction.

```text
PCM16          1     2     3     4
− mean      -1.5  -0.5   0.5   1.5
output        -2    -1     1     2
```

If a rounded sample exceeds the range of the source bit depth, the output uses the nearest endpoint and counts the sample as clipped. The result reports each channel's measured offset before and after correction. Rounding and clipping can leave a residual offset.

For the local JSON adapter, send `describe_dc_removal` to read the input schema or send the following request to process a file.

```json
{"method":"removeDcOffset","arguments":{"source":"input.wav","destination":"centered.wav"}}
```

The local MCP server offers `portable_dsp_wav_remove_dc_offset` when the executable supports it. The response gives the generated file name in `artifact.name`. The `audioResult` records `sourceDcOffsetLinear` and `outputDcOffsetLinear` in channel order, plus `clippedSamples` across all channels. Pass the file name to the WAV inspection tool to measure the output again.

### Trim quiet audio from the ends of a WAV

The CLI and MCP accept WAVE_FORMAT_EXTENSIBLE with 24 valid bits in a 32-bit container when each sample's low byte is zero. The threshold uses the 24-bit sample values. The retained range is written as packed PCM24. The receipt adds `sourceContainerBits: 32` alongside `sampleBits: 24`, and `startFrame` is the frame offset in the source.

Use an explicit linear amplitude threshold from 0 to 1. The command keeps the range from the first to the last frame where any channel exceeds that threshold in absolute amplitude. It copies PCM16 or packed PCM24 samples to a new WAV at the source width and preserves quiet frames between those endpoints. PCM24 results include `sampleBits: 24`. Use the reported zero-based `startFrame` to place the output back on the source timeline.

```sh
./example-build/portable_dsp_wav_gain --trim input.wav trimmed.wav 0.125
./example-build/portable_dsp_wav_gain --describe-trim
```

```text
frame        4094   4095   4096   4097   4098
linear peak  .125   .250   .125   .500   .125
             trim   keep   keep   keep   trim
```

For this example the result reports a start frame of 4095 and a length of three frames. The source sample rate and channel count carry over. If every frame is at or below the threshold, the output has zero frames and the reported start frame equals the source frame count.

For the local JSON adapter, send `describe_trim` to read the input schema or send the following request to process a file.

```json
{"method":"trim","arguments":{"source":"input.wav","destination":"trimmed.wav","thresholdLinear":0.125}}
```

Pass the same arguments to `portable_dsp_wav_trim` over MCP. The result includes the output WAV file name, the zero-based start frame in the source and both frame counts. A zero-frame result is a valid WAV that can be passed to the inspection tool.

### Fade a trimmed clip and keep its source position

Create this nine-frame stereo PCM16 WAV in the configured audio directory. Choose unused names for both output files.

```python
import struct
import wave

samples = (0, 0, -4096, 4096, 8192, -8192, -8192, 4096, 0, 0,
           16384, 4096, 0, -8192, 4096, 0, 0, 0)
with wave.open("trim-fade-source.wav", "wb") as output:
    output.setparams((2, 2, 44100, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<18h", *samples))
```

After initializing the local MCP connection, trim the two quiet frames at each end.

```json
{"name":"portable_dsp_wav_trim","arguments":{"source":"trim-fade-source.wav","destination":"trimmed.wav","thresholdLinear":0.125}}
```

Keep the returned start frame and frame count in your application if you want to place the final clip back on the source timeline. For this clip, output frame 0 corresponds to source frame 2 and the clip ends before source frame 7.

Use the returned WAV file name as the input to the fade. Check that the requested fade lengths fit in the five retained frames. Three frames at each end would overlap and produce an error.

```json
{"name":"portable_dsp_wav_fade","arguments":{"source":"trimmed.wav","destination":"faded-trim.wav","fadeInFrames":3,"fadeOutFrames":2}}
```

The fade writes five frames with gains 0, 0.5, 1, 1, 0. The source frame mapping still applies to every output frame.

### Measure the mono WAV after conversion

Use the four-frame stereo WAV from the [normalization example](#compare-levels-after-normalization). After initializing the local MCP connection, convert it to a new mono file with this tool call.

```json
{"name":"portable_dsp_wav_downmix","arguments":{"source":"normalize-source.wav","destination":"mono.wav"}}
```

Read the generated file name from `structuredContent.artifact.name` and use it as the source for inspection. This call requests peaks in two-frame windows and returns the RMS over the whole file.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"mono.wav","framesPerWindow":2}}
```

The result has one channel. Its first two frames have a peak of 0.25 and the last two are silent. The whole-file RMS is about 0.1768. The inspection creates no new file.

## Apply gain to a block

```cpp
#include <portable_dsp/gain.hpp>

float samples[] = {0.5f, -0.5f, 1.0f, -1.0f};
const bool applied = portable_dsp::process_gain(samples, 4, 0.5f);
```

The function multiplies each sample by the same linear amplitude factor in place. The count is in samples. Planar hosts call it once per channel. A non-finite gain or null nonempty buffer returns false before writing. Supply finite samples and a gain that keeps the result finite. The call is stateless and does not allocate, clip or smooth gain changes.

## Change gain at a frame within a block

```cpp
#include <portable_dsp/gain.hpp>

float gain = 1.0f;
float stereo[] = {1.0f, -1.0f, 0.5f, -0.5f};
const portable_dsp::GainEvent change{1, 0.5f};
if (!portable_dsp::process_gain_events(stereo, 2, 2, &change, 1, gain)) {
    return 1;
}
// stereo: (1, -1) | (0.25, -0.25). Next block starts with gain 0.5.
```

```mermaid
flowchart LR
    A["(1, −1) | (0.5, −0.5)"] --> B["×1.0 | ×0.5"] --> C["(1, −1) | (0.25, −0.25)"]
```

Offsets are zero-based frame positions within the block. A change applies to all channels starting at that frame. Order events by strictly increasing offset. Deliver a change on the boundary as offset zero in the next block, carrying the updated gain state from the previous call.

The function validates the whole event list before writing. A duplicate or out-of-range offset or a non-finite gain leaves the buffer and the gain state untouched. Empty blocks accept no events. Keep the event array, gain state and audio buffer in separate storage. The operation applies immediate steps without smoothing or allocation. Supply finite samples and gains that keep the output finite.

## Ramp gain across block boundaries

```cpp
#include <portable_dsp/gain.hpp>

portable_dsp::GainSmoother smoother;
float stereo[] = {1.0f, -1.0f, 1.0f, -1.0f};
const portable_dsp::GainRampEvent fade{0, 0.0f, 4};
if (!smoother.process(stereo, 2, 2, &fade, 1)) {
    return 1;
}
// The gain applied to these two frames is 0.75, then 0.5.
// The same instance applies 0.25 and 0 to the next two frames.
```

```mermaid
flowchart LR
    A["1.0"] --> B["0.75 | 0.5"] --> C["0.25 | 0.0"]
```

A ramp moves from the previous frame's gain to its target in linear amplitude. The event frame takes the first step and the last ramp frame applies the target. A new event during a ramp starts from the gain used on the previous frame. Zero ramp frames apply the target immediately.

Use one smoother per stream and keep it across blocks. Pass events at zero-based frame offsets in strictly increasing order. A boundary event goes at offset zero in the next block. Empty blocks leave the ramp unchanged. Reset cancels any ramp and sets the gain for the next frame. Processing allocates no memory and validates all events before writing.

The installed-library example `portable_dsp_gain_timeline` compares two adjacent ramps at processing block sizes of 1, 257, 511, 512, 1024 and 48000 frames. Run it with `--stdin` to read a point count followed by absolute frame, ramp duration in frames, and linear gain for each point. An optional block size follows the flag, as in `--stdin 511`. The example processes 48000 stereo frames and writes one hexadecimal Float32 value per line in interleaved order. For example, the row `509 8 0.25` moves from the previous frame's gain to 0.25 over frames 509 through 516. [Standalone source](examples/standalone/render_gain_timeline.cpp)

## Map scheduled gain to audio blocks

```cpp
#include <portable_dsp/gain_timeline.hpp>

portable_dsp::GainTimeline timeline;
const portable_dsp::GainPoint points[] = {{100, 0.5f, 0}, {102, 1.0f, 2}};
if (!timeline.set_points(points, 2)) {
    return 1;
}
portable_dsp::GainRampEvent events[2]{};
const auto block = timeline.events_for_block(102, 2, events, 2);
if (block.status != portable_dsp::GainBlockStatus::ok) {
    return 2;
}
// One event at offset zero, with a target of 1.0 and a two-frame ramp.
```

```mermaid
flowchart LR
    A["100 → 0.5 | 102 → 1.0"] --> B["[100, 102) → offset 0 · gain 0.5"]
    A --> C["[102, 104) → offset 0 · gain 1.0"]
```

Install strictly increasing points outside the audio callback. Positions are absolute unsigned 64-bit frames in one host clock. Each query maps the points inside its block, including the first frame. A point on the end boundary belongs to the next block.

Pass the written events to the smoother. The query allocates no memory. On insufficient capacity it returns the required event count and leaves the output array untouched. Retry the same block with more space. A null array with zero capacity can probe the count.

Synchronize schedule replacement with block queries. The query can be repeated or made out of order. A block whose last frame would exceed the 64-bit range returns an invalid argument status.

## Restore gain after a seek

```cpp
portable_dsp::GainTimeline timeline;
portable_dsp::GainSmoother smoother;
const portable_dsp::GainPoint fade{100, 0.0f, 4};
if (!timeline.set_points(&fade, 1) || !timeline.restore_before(102, 1.0f, smoother)) {
    return 1;
}
float block[] = {1.0f, 1.0f};
portable_dsp::GainRampEvent events[1]{};
const auto query = timeline.events_for_block(102, 2, events, 1);
if (query.status != portable_dsp::GainBlockStatus::ok ||
    !smoother.process(block, 2, 1, events, query.event_count)) {
    return 2;
}
// block: 0.25, 0.0, as in continuous playback.
```

```mermaid
flowchart LR
    A["100: 0.75"] --> B["101: 0.5"] --> C["102: 0.25"] --> D["103: 0.0"]
    Seek["restore_before(102)"] --> C
```

Restore before the first frame you will play, using the gain that was active before frame zero. Events exactly at the seek position are delivered by the normal block query. The restore processes earlier gain points without replaying audio and skips whole gaps between points. Call it outside the audio callback. Synchronize schedule changes and access to the smoother with playback. This restores the gain smoother only.

## Delay a stream across blocks

```cpp
#include <portable_dsp/delay.hpp>

portable_dsp::Delay delay;
if (!delay.prepare({48000.0, 256, 2}, 1)) {
    return 1;
}
float block[] = {0.5f, -0.5f, 1.0f, -1.0f};
if (!delay.process(block, 2)) {
    return 2;
}
// The two output frames are (0, 0) and (0.5, -0.5).
delay.reset();
```

```mermaid
flowchart LR
    A["(0.5, −0.5) | (1, −1)"] --> B["Delay · 1 frame"] --> C["(0, 0) | (0.5, −0.5)"]
```

Prepare one instance per stream outside the audio callback. Supply the sample rate in Hz, the maximum block length in frames and the channel count. The final argument is a delay of whole frames. Preparing allocates and clears history. Invalid settings return false. If allocation fails, the exception propagates. A failed prepare preserves any previous configuration and history.

Process interleaved Float32 frames in place. The delay carries history across calls, so splitting the same stream into different block sizes gives the same output. Leading frames are silent. Processing allocates no memory. An unprepared instance, an oversized block or a null nonempty buffer returns false without changing the buffer or history. A prepared instance accepts a null empty block.

Reset clears history and preserves the configuration. Call reset outside the audio callback and serialize all access to an instance. The host supplies zero input to read the tail and decides where to route the delayed signal.

## Process separate channel buffers

```cpp
#include <portable_dsp/gain.hpp>

portable_dsp::GainSmoother smoother;
float left[] = {1.0f, 1.0f};
float right[] = {-1.0f, -1.0f};
float* channels[] = {left, right};
const portable_dsp::GainRampEvent fade{0, 0.0f, 2};
if (!smoother.process_planar(channels, 2, 2, &fade, 1)) {
    return 1;
}
// left: {0.5, 0.0}; right: {-0.5, 0.0}
```

```mermaid
flowchart LR
    L["L · 1 | 1"] --> G["process_planar"] --> LO["L · 0.5 | 0"]
    R["R · −1 | −1"] --> G --> RO["R · −0.5 | 0"]
```

Pass one writable Float32 array per channel. Each array holds the same number of frames and the arrays must not overlap. A null channel pointer in a nonempty block fails before audio or processing state changes. A zero-length block can use a null channel array.

The in-place Gain Smoother and Delay calls also reject duplicate or partially overlapping channel buffers before changing audio, ramp state or delay history.

Both the gain smoother and the delay share state across buffer layouts. Use the same channel order if you switch layouts between blocks. The delay also requires the channel count from prepare. The calls work in place without allocating or repacking the audio.

## Write to separate output buffers

```cpp
#include <portable_dsp/gain.hpp>

portable_dsp::GainSmoother smoother;
const float dry[] = {1.0f, -1.0f};
float wet[2]{};
const float* inputs[] = {dry};
float* outputs[] = {wet};
const portable_dsp::GainRampEvent fade{0, 0.0f, 2};
if (!smoother.process_planar(inputs, outputs, 2, 1, &fade, 1)) {
    return 1;
}
// dry: {1.0, -1.0}; wet: {0.5, 0.0}
```

```mermaid
flowchart LR
    A["dry · 1 | −1"] --> B["process_planar"] --> C["wet · 0.5 | 0"]
```

Both the gain smoother and the delay accept one input array and one output array of channel pointers. Each channel pointer refers to a buffer of the requested frame count. The output can exactly match its own input, so one block can mix in-place and separate outputs. Other overlaps, including partially shared regions and aliases across channels, are rejected. Output channels must be disjoint.

Keep pointer arrays and the event list separate from sample storage. Validation runs before any write or state change. Separate input samples remain intact, and the call allocates no memory. An empty block may use null pointer arrays.

## Build the optional CLAP gain effect

Build and install the core first with the commands above. The CLAP example is a separate CMake project. It uses the official CLAP headers and the installed Portable DSP target. The tested header tag is [CLAP 1.2.7](https://github.com/free-audio/clap/tree/1.2.7).

If you copy the CLAP example into a separate checkout, keep the sibling `examples/common` directory for the reference host tests.

```sh
git clone --depth 1 --branch 1.2.7 https://github.com/free-audio/clap.git clap-sdk
cmake -S examples/clap -B clap-build -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_PREFIX_PATH="$PWD/install" -DCLAP_INCLUDE_DIR="$PWD/clap-sdk/include"
cmake --build clap-build --config Release
ctest --test-dir clap-build -C Release --output-on-failure
```

The CLAP reference host can reproduce the shared stereo chain. It reads the Gain parameter ID from the loaded module and sends sample-offset automation. The host passes the plug-in output through the installed Portable DSP low-pass and delay. The test checks the same calculated waveform and reset silence at 44.1, 48 and 96 kHz with 1-, 3-, 7- and 16-frame blocks. An independent DAW and audio device timing require separate tests.

```sh
ctest --test-dir clap-build -C Release -R "^portable_dsp_clap_planar_chain_host$" --output-on-failure
```

### Check a traced planar chain in a host

With the trace option enabled, the planar chain fixture exposes the same two-channel low-pass and delay through CLAP. The capture checker compares 96,000 stereo frames at 48 kHz, starting at frame zero on the host timeline. It reports callback timing separately from PCM tolerance. For DAW replay, place the generated dry WAV at frame zero, insert the planar chain fixture, and play at least two seconds without seeking. Close or deactivate the plug-in to flush the trace.

Build with `PORTABLE_DSP_CLAP_NOTE_TRACE=ON`, set `PYTHONPATH` to `sdk/python/src`, and create an empty capture directory. Use the same environment variables when launching the reference host or DAW.

```sh
python examples/sdk/check-planar-chain-callback.py --prepare FIXTURE
export OSTF_CLAP_PREPARED_GAIN_STEPS=FIXTURE/gain-steps.txt
export OSTF_CLAP_NOTE_TRACE_DIR=CAPTURE
export OSTF_CLAP_CALLBACK_TIMING=1 OSTF_CLAP_CALLBACK_PCM=1
CLAP_BUILD/portable_dsp_clap_test CLAP_BUILD/portable_dsp_planar_chain_clap_fixture.clap --planar-chain-transport
python examples/sdk/check-planar-chain-callback.py --capture TRACE.json PCM.f32
```

When building the example from the full SDK checkout, CTest can generate the input, capture the callback and compare the waveform in one command. Set `CLAP_VALIDATOR_EXECUTABLE` to also register the independent CLAP checks.

```sh
ctest --test-dir clap-build -C Debug -R "portable_dsp_clap_planar_chain_(transport|validator)" --output-on-failure
```

Windows builds using MinGW link the compiler runtime into the CLAP modules. A host can load the modules without finding the compiler’s DLLs on its `PATH`. Include applicable toolchain runtime notices when distributing the binaries.

The MinGW reference host also links its compiler runtime statically. CTest limits `PATH` to the Windows system directories for the host tests and the independent validator. Configure the validator by absolute path.

The test host loads the built module and checks stereo Float32 processing, separate input and output buffers, and in-place processing. The Gain parameter uses linear amplitude. Automation applies at its frame offset. For multiple gain changes at the same offset, the last one applies.

This preview has a single gain parameter and stereo audio ports. DAW validation and a custom interface are pending. If you distribute the module, retain the MIT notices for Portable DSP and the CLAP SDK.

## Save and restore the CLAP gain

The CLAP state extension saves the current gain and restores it when the host reloads a project or duplicates an instance. A successful load updates the gain displayed by the host and is picked up at the start of the next audio block. Host automation can then set new values within that block.

The preview uses a 12-byte record. It stores the identifier and version, then the linear amplitude as little-endian IEEE Float32. The test host exercises short stream reads and writes. An unsupported version, invalid gain, incomplete record or trailing bytes are rejected before the current gain changes.

The test host also pauses an audio block, reloads the saved gain on the main thread, and resumes the block. Automation already in flight still affects that block. The reloaded gain takes effect at the next block boundary.

```text
0..3   PDSG
4      1
5..7   00 00 00
8..11  gain as Float32 LE
```

<a name="clap-lookahead-limiter"></a>

## Report lookahead latency to a CLAP host

The same build creates `portable_dsp_limiter_clap.clap`, a separate stereo Float32 effect. This preview uses a 0 dBFS sample ceiling, a 1 ms lookahead rounded up to a whole frame and a 10 ms release. Settings stay fixed while the module is active.

| Sample rate | Lookahead |
| ---: | ---: |
| 48 kHz | 48 frames |
| 44.1 kHz | 45 frames |

During activation, the module prepares the Portable DSP processor, publishes its delay through `clap.latency.get`, and calls the host’s `changed` callback if the value changed. The host can use the reported frames to align other tracks. The dynamic Windows test checked the callback, the stereo output position and reset. clap-validator 0.4.1 reported 18 passed, 26 skipped, zero failures and zero warnings. Validation in a production DAW and real-time performance measurement are pending. [Limiter module source](examples/clap/limiter_plugin.cpp)

The reference host also tests the same stereo peaks at 48 kHz and 44.1 kHz in three 64-frame blocks and in nine uneven blocks. It checks exact output agreement for separate input and output buffers and for in-place processing, with the lookahead latency active.

The x86-64 CLAP adapter treats subnormal Float32 values as zero during each audio callback. It restores the host thread’s floating-point state on both success and error. This is scoped to the adapter. The Windows test verified silence for positive and negative subnormal samples through the delay, and verified state restoration after a rejected nonfinite input.

<a id="clap-sidechain-compressor"></a>

## Try the optional CLAP sidechain compressor

Route your music to the stereo main input and a voice or drum trigger to the mono Sidechain input. One linked gain controls both output channels. A silent key lets the gain recover.

```mermaid
flowchart LR
    Music["Stereo music"] --> Compressor["Linked compressor"]
    Sidechain["Mono key"] --> Compressor --> Output["Stereo result"]
```

The example uses Float32, a default threshold of −18 dBFS, a 4:1 ratio, immediate attack and 50 ms release. The host may pair the stereo main input and output for in-place processing. The detector has a separate read-only buffer. The module prepares its compressor at activation and calls it directly from the audio callback.

Use the separate CLAP CMake project above. The reference host checks the detector port and compares whole and split blocks with the C++ compressor. [C++](examples/clap/sidechain_plugin.cpp)

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_sidechain_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain --output-on-failure
```

Use `ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_benchmark -V` to print the callback measurements. The reference host compares stereo Float32 output against direct C++ with a mono key at 48 kHz and 256 frames per block. After warm-up it takes 20,000 readings per path and prints median, p95, p99, maximum and the number above the 5.33 ms block period. These are observations from the reference host on the machine that ran the test.

For 44.1 kHz and 64 frames, run `ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_benchmark_44100 -V`. To choose another block configuration, pass `--sidechain-benchmark RATE_HZ BLOCK_FRAMES` to the reference host after the module path. The output compares the same configured sample rate and block size on both paths.

Run `ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_automation_benchmark -V` to measure with automation. The 64-frame test starts at −18 dBFS and 4:1, then applies −24 dBFS and 6:1 together at frame 16. It verifies the gain immediately before and at that frame, then compares both channels with the equivalent direct C++ curve. Use `--sidechain-automation-benchmark RATE_HZ BLOCK_FRAMES` with the reference host to choose another configuration with at least four frames.

The functional host test also sends both parameters on all eight frames of a prepared eight-frame block. It packs the same schedule into blocks of 3, 1 and 4 frames and checks that every Float32 output sample matches the direct C++ curve. The main input and detector buffers are checked for changes.

Run `python -B examples/sdk/tools-editing/check_clap_sidechain_parameter.py CLAP_HOST SIDECHAIN_MODULE --saved-automation` to replay saved Threshold and Ratio step lanes. The 48 kHz fixture reopens both WAV inputs and converts Source Ticks through a tempo change. Tick 5 falls at exact frame 3.5 and rounds to frame 4. Both the eight-frame block and the 3/1/4 split match direct C++ Float32 output. The saved OSTFP bytes are verified after replay.

Build the TypeScript SDK with `npm --prefix sdk/typescript run build`, then add `--compare-js` to the saved automation command. Python and TypeScript resolve the same sample-frame offsets and native parameter values. Each opens a separate CLAP process, and the check compares the Float32 stereo PCM byte for byte.

The same command also checks native placement at 44.1 kHz. The mono detector starts at exact frame 2.5 and uses its first interpolated sample at frame 3. Both SDKs resolve the saved WAV crop and device curve and compare the detector signal and output PCM byte for byte.

Use `--export-automation DIRECTORY` to save replay evidence. The two rate directories contain `source.ostfp`, `curve.json` and `output.f32le`. Run the same script with `--verify-automation DIRECTORY` and a CLAP reference host and module to reopen each archive in a fresh process and compare the event plan and PCM. The probe must confirm state restoration before it receives a render request.

For verification against installed SDKs, set `OSTF_TEST_INSTALLED_PYTHON` to the isolated wheel directory and `OSTF_TEST_INSTALLED_NPM` to the isolated npm package directory. With these variables unset, the checker uses the Python sources and the TypeScript build in the checkout.

The distribution comparison requires both sample rates. It compares frame offsets, threshold and ratio values and checks the rendered PCM within the cross-platform tolerance.

<a id="clap-sidechain-controls"></a>

### Automate and save the sidechain settings

| ID | Parameter | Range | Resolution |
| --- | --- | --- | --- |
| 0 | Threshold | −120 to 24 dBFS | 1/256 dB |
| 1 | Ratio | 1:1 to 1000:1 | 1/64 |

The host sends each change at its sample offset. Changes at the same offset are applied in event order, then the new curve is used for that frame. The detector envelope continues without resetting. Saving plugin state captures both settings. Loading that state restores the settings for the next processing block. A malformed state or failed audio block leaves the current settings intact.

The reference host saves a threshold of −12 dBFS and a 2:1 ratio, then loads them into a fresh instance before activation. With the same stereo input and mono key, both instances match the direct C++ compressor sample for sample, including across split blocks.

If state loads during audio processing, an in-flight block can finish with its own automation. The next block starts with the recalled settings. The reference host checks both blocks at a 0 dBFS detector level, with 3 dB of reduction in the automated block and 6 dB in the next block.

The OSTF Tools example reads Threshold in dBFS and Ratio as a `:1` value from the host's parameter catalog. Preview leaves both settings and PCM intact. Apply and Undo change the selected parameter and the PCM with an active detector. A silent detector keeps the main stereo samples unchanged. [Reference exercise](../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py)

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_parameter.py CLAP_HOST SIDECHAIN_MODULE --checkpoint
```

With `--checkpoint`, the host saves the edited CLAP state in OSTFP and restores two instances on the same mixer channel by device ID in fresh plug-in processes. It follows the Production Session sidechain connection to a bound mono WAV and matches the saved port ID against the live CLAP input. The other instance receives silence on its detector. Undo restores the original ZIP.

The fixture reopens six saved detector configurations. With the source fader at half gain, the pre-fader sample is −0.5 and the post-fader sample is −0.25. A route gain of about +6.02 dB restores −0.5, and the mute-follow and route-enabled settings determine when the detector receives silence.

The release fixture restores separate stereo program and mono detector WAV regions from OSTFP. The two assets have different saved source offsets and supply 4,500 frames each. One-block rendering matches a split at the first silent detector frame followed by 127-frame blocks. After recovery, the output matches the restored stereo program.

To compare the same saved project using the JavaScript SDK, build it with `npm --prefix sdk/typescript run build` and add `--compare-js` to the command. The two SDKs resolve the same channel, device, port and WAV slices. Separate native CLAP processes produce identical Float32 stereo output.

The Python replay stages a static gain edit with `replace_ostfp_sidechain_gain`. With `--compare-js`, the JavaScript replay runs `replaceOstfpSidechainGain` on the same project and compares every ZIP member. The native replay reopens the edited route and checks that a reduction of about 6.02 dB halves the detector signal. [API contract](../API_REFERENCE.md#edit-a-saved-sidechain-connection-gain)

The edited fixture includes a disabled connection to a second instance on the same channel. After reopening, its saved −3 dB and disabled flag are preserved. Its detector receives silence, so its stereo output matches the input.

The native reference checks the saved source channel count against the live detector port before submitting audio. A fixture declaring stereo for a mono detector is refused in Python and JavaScript even when the bound WAV is mono. The offline verifier also rejects the inconsistent declaration.

The two reference clients now use the SDK's native sidechain binding check. They submit the observed plug-in identity, detector port ID and count from the CLAP probe. [API contract](../API_REFERENCE.md#check-a-saved-sidechain-against-a-live-native-input)

When the saved CLAP identity is unavailable, the reference host reports the missing processor. The authored policy controls the preview. `preserveAndBypass` plays the dry input, `preserveAndSilence` plays silence, and `reportAndPreserve` leaves the preview unavailable. The host matches both plug-in format and ID. In all three cases, the host edits the Score title, saves the project, and reproduces the original processed audio after the exact plug-in becomes available.

Add `--export-replay NEW_DIR` to save `release.ostfp`, `reference.f32le` and `receipt.json`. The offline checker verifies the saved route, state, WAV slices and audio samples. To test another host, supply its 4,500-frame output as headerless interleaved stereo Float32 little-endian PCM via `--host-pcm`. The GitHub conformance run uploads the reference files as `portable-dsp-clap-sidechain-replay`.

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py NEW_DIR --host-pcm HOST_OUTPUT.f32le
```

Use `--write-host-receipt` with `--opened-archive`, `--host-name` and `--host-build` to save the comparison to a new JSON file. `--verify-host-receipt` rechecks the receipt against the PCM and the supplied input OSTFP. The host supplies its name, build and input file. The receipt marks restoration of the DAW's routing as unverified.

A host can also supply its routing observation with `--host-routing-observation`. The checker compares the live detector port, source channel, device state and both WAV slices with the saved project, then binds the report to the captured PCM. The receipt records agreement with the fixture. Restoration inside a DAW remains a separate verification.

The replay bundle contains an `after-save` capture. The reference host uses OSTF Tools to save a threshold of −12 dBFS and a 2:1 ratio in the OSTFP, then opens it in a fresh process. Run the evidence checker with `--verify-saved-reopen` to check both captures, the state change and the preserved routing and audio assets.

To submit another host's saved replay, open `release.ostfp`, apply the same two values, save a new OSTFP, and reopen it before exporting PCM. Supply the original with `--opened-archive`, the reopened file with `--host-saved-archive`, and the capture with `--host-pcm` when writing the host receipt. ZIP member ordering may differ. The checker compares the native state, route, both inputs, untouched members and reopened PCM.

To automate the same check, pass an adapter executable and its arguments to `run_clap_sidechain_host.py` with `--host-adapter` last. The runner invokes `save INPUT SAVED CHANNEL DEVICE` and then `reopen SAVED PCM ROUTING CHANNEL DEVICE` in separate processes. The adapter writes the edited OSTFP in the first invocation and the Float32 PCM and routing observation in the second. The supplied JavaScript reference adapter takes a CLAP probe and module path before the operation.

```sh
python -B examples/sdk/tools-editing/run_clap_sidechain_host.py REPLAY_DIR NEW_DIR \
  --host-name "JavaScript CLAP reference adapter" --host-build BUILD \
  --host-adapter node examples/sdk/tools-editing/clap-sidechain-reference-adapter.mjs CLAP_HOST SIDECHAIN_MODULE
```

The shared distribution check runs the same save, reopen and evidence verification on Linux, macOS and Windows. The macOS and Windows artifacts contain both the reference replay and the adapter's saved run. `macos-clap-sidechain-evidence` · `windows-clap-sidechain-evidence`

The cross-platform job rechecks each export and compares the saved project contents and stereo PCM before editing, after saving, and after the adapter reopens. The `clap-sidechain-cross-platform-comparison` report keeps each platform's binary identities and records the maximum sample difference for every capture.

The reference exercise also saves a separate Production edit that reduces the detector connection gain by about 6.02 dB. On reopen the detector receives half its previous amplitude, so the compressor reduces the stereo program less. The exercise verifies the plug-in state, Score and WAV members byte for byte.

Standalone C++ callers can pass an ordered array of `CompressorCurveEvent` to the planar sidechain overload. Its last curve is carried into the next successful call. Reset clears the detector envelope and keeps the curve. [C++](include/portable_dsp/compressor.hpp)

Run `portable_dsp_sidechain --curve` to compare the samples across two blocks. The mono key holds at 1.0. An event changes the threshold and ratio before frame 1, the second sample of the first block. The left output falls from 0.25 to 0.0625 and stays there in the next block without a new event. [Standalone C++ example](examples/standalone/duck_stereo.cpp)

<a name="clap-sine-instrument"></a>

## Build a standalone CLAP sine instrument

The same optional build creates `portable_dsp_sine_clap.clap`. The module has one MIDI 1.0 note input and a stereo Float32 output. It uses the installed Portable DSP `SineVoice` directly.

A MIDI note-on maps key 69 to 440 Hz, with other keys spaced in semitones. Velocity scales amplitude up to 0.25. The newest note replaces the previous note, and only note-off on the matching channel and key releases it. The adapter treats zero-velocity MIDI note-on as note-off. It uses a 1 ms attack and a 10 ms release, both rounded up to whole frames.

The host exposes one automatable `Output Gain` with ID 0 and a linear range of 0 to 1. The default 1 preserves the velocity-scaled source level. A global value event applies at its sample offset to both channels. The last event at an equal offset wins. Blocks support up to 256 distinct gain offsets. `flush` sets the value for the next block when the host delivers changes outside processing. The CLAP state stream stores the current output gain. A new instance can load it before activation. MIDI notes, oscillator phase and envelopes are transient. A successful load requests a host parameter rescan, and audio already in flight cannot replace the restored gain.

```text
0..3   PDSS
4      1
5..7   00 00 00
8..11  Output Gain · Float32 LE
```

The preview supports 1 Hz–768 kHz and processes up to 256 MIDI 1.0 note messages per block. At lower rates, a note whose frequency reaches Nyquist is skipped to avoid aliasing. The test host verifies the precise timing and stereo output at 48 kHz and checks note filtering at 8 kHz. A production DAW and real-time performance are pending. [Sine CLAP source](examples/clap/sine_plugin.cpp)

<a name="clap-polyphonic-sine-instrument"></a>

## Build the eight-voice CLAP instrument

The same optional build also produces `portable_dsp_sine_poly_clap.clap`, under the independent ID `org.ostf.portable-dsp.sine-poly-preview`. Each MIDI channel and key pair addresses its own note. The pool keeps voices reserved through release and skips an incoming note-on if all eight are occupied. Each voice peaks at 0.125 before the shared `Output Gain`. The gain state uses `PDSP` in the first four bytes and the same little-endian layout shown for the single-voice instrument. Windows load tests verified simultaneous notes, individual note-off, an extra note beyond capacity and saved gain recall.

<a name="clap-sine-pitch-bend"></a>

### Send MIDI Pitch Bend to the standalone CLAP instruments

Both sine modules accept channel MIDI 1.0 Pitch Bend through the existing MIDI port. At center, MIDI key 69 plays 440 Hz. The 14-bit endpoints apply two semitones in either direction. The last wheel position applies to later notes on its channel. A held note changes frequency at the event frame while keeping phase and envelope. Reset returns every channel to center. The adapter preserves each current valid frequency when a bend would reach Nyquist.

The host test compares the CLAP render sample for sample with the independent runtime. It bends channel 1 from about 493.88 Hz through 440 Hz to 392.00 Hz while a second channel holds 440 Hz in the eight-voice build. The adapter prepares enough event space to expand any of its 256 accepted messages across the corresponding channel’s 128 keys. No memory is allocated in audio processing. [C++](examples/clap/host_test.cpp)

<a id="clap-sine-note-volume"></a>
### Change the volume of one held MIDI note

Both standalone CLAP sine modules map `CLAP_NOTE_EXPRESSION_VOLUME` to the independent runtime's `note_gain` event. On the MIDI input, send port 0, an explicit channel and key, and `note_id: -1` to address a held note. Send the expression after note-on, including when both events share a frame. The expression value is a linear multiplier above 0 and up to 4. Each value scales the original velocity-derived gain. Processing applies the new gain immediately at the event frame. This preview covers addressed MIDI notes. Wildcard channel, key or port targets, host note IDs and released notes are ignored. [CLAP event definition](https://github.com/free-audio/clap/blob/1.2.7/include/clap/events.h#L189)

The reference hosts apply multipliers of 0.5, 2 and 0.5 while another voice with the same MIDI key on a different channel keeps its original gain. Rendering 128 frames at once matches two 64-frame blocks and the independent DSP reference sample for sample. A malformed value rejects the block and leaves output and held-note state intact. [C++ host test](examples/clap/host_test.cpp)

<a id="clap-sine-note-tuning"></a>

### Retune one held MIDI note

Use `CLAP_NOTE_EXPRESSION_TUNING` with the same explicit MIDI address. Its value is a replacement offset from the key in semitones, in the range −120 to +120. The voice applies the offset alongside its channel pitch bend. For an A4 with a +2 semitone bend, a +0.5 offset gives a total of +2.5 semitones. The frequency changes at the event frame through `note_frequency`, preserving phase and envelope. A note-on starts with zero note offset. An addressed held note whose requested frequency reaches Nyquist causes the block to be rejected. [CLAP](https://github.com/free-audio/clap/blob/1.2.7/include/clap/events.h#L180-L183)

<a id="clap-native-note-id"></a>

### Address stacked notes by CLAP note ID

Build `portable_dsp_sine_native_clap` to use the eight-voice reference instrument with the native CLAP note dialect. Send two `NOTE_ON` events on port 0 with the same channel and key and different note IDs. Address the first ID with a tuning expression of +1 semitone and the second with a volume expression of 0.5. The reference host checks the mixed samples against two independent DSP voices. Tuning and volume on the note-on frame set the starting pitch and attack level, regardless of whether the host sends them before or after note-on. When several matching values arrive for the same property, the last usable value wins.

The instrument emits `NOTE_END` with the original address after release, on choke, or when an incoming note exceeds the eight-voice limit. A full host event queue defers the notification to a later callback at frame zero. Out-of-range expression values and tuning at or above Nyquist retain the voice's current sound. [CLAP](https://github.com/free-audio/clap/blob/1.2.7/include/clap/events.h#L47-L83)

To replay block-boundary cases, run `ctest --test-dir clap-build -C Release -R portable_dsp_clap_sine_native_host --output-on-failure`. The host compares 640 stereo frames with five independently rendered voices. It moves the callback boundaries across release and choke, and checks all five `NOTE_END` messages. When the host temporarily refuses one of two simultaneous notifications, only the refused notification moves to the next callback.

To compare the live CLAP output with the independent C ABI renderer, build the CLAP examples and install Portable DSP with `PORTABLE_DSP_BUILD_C_API=ON`. From the Portable DSP source directory, pass the built host, native-note module and installed shared library to the comparison. Add `--output comparison` to keep the two renderers' PCM16 and packed PCM24 WAVs and the C ABI note program in a new directory.

```sh
python examples/clap/compare_native_wav.py "$host" "$module" "$library" --output comparison
```

Add `--audition` to render a 1.408-second version. It stretches the note timings while keeping the instrument's attack and release. Listen to the held note change pitch, the short break after the chord, and the final sustained note before the choke. For example, add `--audition --output audition` instead of `--output comparison` to keep this version's WAVs.

The output directory also contains `notes.svg`, drawn from the C ABI note program. Each row follows one note ID. Frequency and gain changes are marked at their authored frame. The pale segment continues through the release after note-off. A red mark shows an immediate choke.

The bottom row shows the maximum absolute sample in each window of the saved CLAP PCM24 WAV, across both channels. The audition uses 384 frames per window (8 ms). `peaks.json` keeps the exact PCM codes; the figure rounds their linear full-scale fractions for display.

![Five audition note lanes and measured PCM24 peaks on the same frame axis](examples/clap/audition-note-timeline.svg)

<a id="clap-audition-effects"></a>

### Apply an effect chain to the audition

After exporting the audition WAV, pass its `clap-24.wav` to this example. It applies an 880 Hz high-pass through the installed C ABI, then applies 0.5 linear gain with the standalone WAV tool. The tool inspects the input and output on the same 384-frame windows and writes `before-after.svg` alongside the intermediate and final WAVs.

```sh
python examples/clap/process_audition_wav.py "$library" "$wavTool" audition/clap-24.wav effects
```

The example checks that changing filter block sizes produces the same samples and that the second stage halves those samples with PCM rounding. During the final A4, the measured output RMS is 22.28% of the input, versus 22.35% from the filter response and gain calculation.

![Measured PCM24 peaks before and after the high-pass and half-gain chain](examples/clap/audition-effect-peaks.svg)

<a name="measure-polyphonic-clap"></a>

### Measure the eight-voice callback

The optional timing mode uses 48 kHz, 256 frames and an ordinary reference host thread. It measures 20,000 calls after 128 warm-up blocks per case. The timer measures elapsed wall time for a single processing call. Comparing the direct pool and CLAP module also checks that their output samples match.

```sh
./clap-build/portable_dsp_clap_test \
  ./clap-build/portable_dsp_sine_poly_clap.clap --sine-poly-benchmark
```

In three Windows runs on a Core i5-6600, the active-pool median ranged from 24.1 to 24.3 µs directly and 23.8 to 24.0 µs through CLAP. CLAP’s active p99 ranged from 62.2 to 148.3 µs. Between 29 and 34 of 20,000 active CLAP calls per run exceeded the 5.333 ms buffer period. Production DAW timing remains unverified.

## Run independent CLAP validation

To add the independent validation to CTest, pass the path to the verified executable from the [clap-validator 0.4.1 release](https://github.com/free-audio/clap-validator/releases/tag/0.4.1). Reuse the configured CLAP build directory.

```sh
cmake -S examples/clap -B clap-build -DCLAP_VALIDATOR_EXECUTABLE="/path/to/clap-validator"
ctest --test-dir clap-build -C Release -R portable_dsp_clap_validator --verbose
```

The Windows test used the validator's full suite. It passed 32 checks with 12 skipped and no failures. The applicable tests include parameter automation, invalid state input and reproducibility after saving and reloading state. Validation in a production DAW remains a separate step.

## Compatibility and distribution

The API is a source preview. Build the library with the consumer's compiler and runtime. The C++ ABI and floating-point results across toolchains are outside the preview guarantee. Rebuild consumers when the API changes and keep a commit identifier with any distributed build.

Copy this complete directory to build from source in another project. The core build and installed core package require no OSTF files or plugin SDK. This preview includes gain, a stateful fixed delay and an independent C++ example. Build the optional CLAP example separately. VST3 and AU adapters remain on the roadmap.

The code and example use the MIT license. Keep the license notice when distributing the library or its source. [License](LICENSE)

<a name="streaming-dc-block"></a>

## Remove DC from a live stream

Call `design_first_order_high_pass(sample_rate_hz, cutoff_hz)` outside the audio callback. Pass its `BiquadCoefficients` to `Biquad::prepare` at the same sample rate. The design places a zero at DC, has a −3 dB cutoff and passes Nyquist at unity gain. Supply a positive cutoff below Nyquist. The function returns an empty optional for invalid frequencies or when the pole rounds to the unit circle. Keep one prepared Biquad per stream and process successive blocks in order. The response starts from zero history. For PCM16 WAV with a complete file available, the existing mean-removal tool estimates one offset from the whole file.

Run `portable_dsp_dc_block` from the installed-library example build to process two constant input channels at 48 kHz with a 20 Hz cutoff. The example compares blocks of 257 and 1024 frames. [C++ API](include/portable_dsp/biquad.hpp) · [Standalone example](examples/standalone/remove_dc.cpp)

| Channel | Constant input | Measured last sample after 100 ms |
| --- | ---: | ---: |
| Left | +0.25 | +8.72965757 × 10⁻⁷ |
| Right | −0.125 | −4.36482878 × 10⁻⁷ |

An application using the shared C library can call `portable_dsp_c_design_first_order_high_pass` to fill a `portable_dsp_c_biquad_coefficients` record. Pass that record to `portable_dsp_c_biquad_create` at the same sample rate. Existing Biquad handles provide processing, reset and destruction. Invalid cutoff, an unstable design or a null result pointer returns `PORTABLE_DSP_C_INVALID_ARGUMENT`. On failure, a supplied coefficient record is preserved.

```c
portable_dsp_c_biquad_coefficients coefficients;
portable_dsp_c_biquad* filter = NULL;
int32_t status = portable_dsp_c_design_first_order_high_pass(48000, 20, &coefficients);
if (status == PORTABLE_DSP_C_OK) {
    status = portable_dsp_c_biquad_create(48000, 1024, 2, &coefficients, &filter);
}
```

This is an optional ABI 1 export. When dynamically loading the library, check that the symbol is available before invoking it. [C API](include/portable_dsp/c_api.h) · [Installed C example](examples/c-api/main.c)

The standalone Python binding returns the same five normalized coefficients. Use `design_first_order_high_pass` once when configuring a stream.

```python
from array import array
from portable_dsp_biquad import Biquad, design_first_order_high_pass

coefficients = design_first_order_high_pass(library_path, sample_rate_hz=48000, cutoff_hz=20)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024,
            channels=2, coefficients=coefficients) as biquad:
    block = array("f", [0.25, -0.125]) * 1024
    biquad.process(block)
```

A shared library shipped before the design export reports a missing high-pass design function. `Biquad` can still process any valid coefficient set supplied by the caller. [Standalone Python binding](examples/c-api/portable_dsp_biquad.py)

<a name="standalone-high-pass-wav"></a>

<a id="filter-a-pcm16-wav"></a>

### Apply a high-pass to a PCM16 or PCM24 WAV

```sh
python examples/c-api/portable_dsp_high_pass_wav.py --describe
python examples/c-api/portable_dsp_high_pass_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --cutoff-hz 20
```

Use an unused output path and a mono or stereo PCM16 or packed PCM24 WAV. The command designs coefficients at the input sample rate, keeps filter history across blocks and preserves the sample width and frame count. Its JSON result reports sample rate, channel and frame counts, cutoff in hertz and zero appended tail frames. PCM24 output includes `sampleBits: 24`. The descriptor can be read without opening a library. [WAV CLI](examples/c-api/portable_dsp_high_pass_wav.py)

<a name="standalone-high-pass-over-mcp"></a>

### Apply high-pass over local MCP

Launch `examples/c-api/portable_dsp_delay_wav_mcp.py` with the same library and an audio directory. When the library provides the high-pass design function and Biquad processing functions, tool discovery lists `portable_dsp_wav_high_pass`. Send file names relative to the configured audio directory.

```json
{"name":"portable_dsp_wav_high_pass","arguments":{"source":"input.wav","destination":"filtered.wav","cutoffHz":20}}
```

The tool returns the new WAV name and the processing report. A cutoff at or above half the input sample rate gives `invalid_input`. [Local MCP adapter](examples/c-api/portable_dsp_delay_wav_mcp.py)

<a name="standalone-high-pass-measurement"></a>

### Measure the before and after WAVs

The client can render with one local server and compare aligned PCM windows with an independent WAV inspector. For a repeatable input, write 4801 stereo PCM16 frames at 48 kHz with `8192` on the left and `-4096` on the right. Use `constant.wav` as the input name.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py \
  SHARED_LIBRARY examples/standalone/wav_gain_mcp.py WAV_TOOL \
  AUDIO_DIR constant.wav filtered.wav --high-pass-hz 20 --frames-per-window 1200
```

| Window start (ms) | Left input peak | Left output peak | Left output RMS |
| ---: | ---: | ---: | ---: |
| 0 | 0.25 | 0.249664 | 0.099642 |
| 25 | 0.25 | 0.010803 | 0.004306 |
| 50 | 0.25 | 0.000458 | 0.000186 |
| 75 | 0.25 | 0.000031 | 0.000009 |
| 100 | 0.25 | 0 | 0 |

The first four rows measure 1200 frames each. The final row is the single remaining frame. A zero in the PCM16 output can result from quantization of a small filter output. [Two-server client](examples/c-api/portable_dsp_delay_inspect_mcp.py)

<a name="peaking-eq-biquad-project"></a>

### Reuse a peaking EQ in an OSTF project

Use the existing comparison with `--peaking-eq` to write a 6.0 project. The native designer's five coefficients are stored on the existing `biquad` node. The project fixes the graph sample rate at 48 kHz. The comparison renders separate 1,200 Hz and 6,000 Hz test signals and compares the two SDKs with the independent native runtime.

```console
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --peaking-eq --output-directory peaking-eq-check
node examples/sdk/compare-high-pass-biquad.mjs peaking-eq-check
```

Use `--notch` and a fresh output directory to run the same comparison with a 60 Hz notch at Q 1 and test tones at 60 and 120 Hz. Both SDKs replay the same five coefficients stored in OSTFP.

<a name="band-pass-biquad-project"></a>

### Reuse a band-pass in an OSTF project

Run the same comparison with `--band-pass` to save a 1200 Hz, Q 5 design in the existing Serial Biquad. The separate 1200 Hz and 6000 Hz channels make the passband and attenuation visible in the reported RMS gains. Use a fresh output directory.

```console
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --band-pass --output-directory band-pass-check
node examples/sdk/compare-high-pass-biquad.mjs band-pass-check
```

The two SDKs agreed on all 4800 stereo Float64 frames in the Windows comparison. Rounding to Float32 matched the standalone runtime. Both Validators reported zero diagnostics. The signal and coefficient paths follow the diagram below.

<a name="high-pass-biquad-project"></a>

### Reuse a designed high-pass in an OSTF project

The app can copy `b0`, `b1`, `b2`, `a1` and `a2` into the existing Portable DSP `biquad` graph node at the same sample rate. The comparison example designs a 20 Hz cutoff, binds the coefficients to the project and checks the output against an installed native Biquad. The script writes one OSTFP and the input and output Float64 PCM bytes to an unused directory.

```mermaid
flowchart LR
    Design["Portable DSP · 20 Hz at 48 kHz"] --> Coefficients["Five coefficients"]
    Coefficients --> Native["Independent Biquad · Float32 output"]
    Coefficients --> Project["OSTFP · biquad node"]
    Project --> Serial["JavaScript / Python · Float64 output"]
    Serial --> Compare["Round to Float32 and compare bytes"]
    Native --> Compare
```

```sh
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --output-directory high-pass-check
node examples/sdk/compare-high-pass-biquad.mjs high-pass-check
```

Run from the repository root with the respective SDKs available. On the 4800-frame stereo input at 48 kHz, the two SDKs agreed on every Float64 byte. Rounding that result to Float32 matched the independent native output. [Python design and render](../../examples/sdk/compare-high-pass-biquad.py) · [JavaScript comparison](../../examples/sdk/compare-high-pass-biquad.mjs)

<a id="clap-audition-ostfp"></a>

### Reopen the audition and its effect chain from OSTFP

The optional comparison takes the dry `clap-24.wav` and the standalone `high-pass-half-gain.wav` from the audition above. It saves the dry WAV in `assets/audition.wav`, binds it to a Core resource, and saves the 880 Hz biquad followed by linear gain 0.5 in the Portable DSP companion document.

```sh
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --audition clap-24.wav high-pass-half-gain.wav --output-directory audition-project
node examples/sdk/compare-high-pass-biquad.mjs audition-project --audition
```

Run from the repository root with the SDKs available. The example reopens `filter.ostfp`, decodes the archived WAV and supplies Float64 PCM to the graph's `main` input. The JavaScript comparison opens the archive, checks its WAV and the comparison files against `receipt.json`, then compares the renders byte for byte. On Windows both SDKs returned identical Float64 bytes for all 67,584 stereo frames. The Float64 rendition rounded to PCM24 differed from the standalone reference by at most one sample code. The standalone file chain quantizes between stages, while the saved graph keeps Float64 samples through both stages. [Python example](../../examples/sdk/compare-high-pass-biquad.py) · [JavaScript comparison](../../examples/sdk/compare-high-pass-biquad.mjs)

JavaScript also decodes the bound PCM24 WAV before rendering and compares its Float64 input with Python's. The example refuses altered comparison PCM even if its receipt has been updated. It also refuses a bound PCM16 WAV or a missing Core resource binding.

Listen to `output.wav` in the comparison directory. It contains the saved-graph output at 48 kHz, stereo PCM24. The receipt records its SHA-256, and JavaScript compares its decoded samples with the rounded output of its own Float64 render. When the Linux workflow passes, its `portable-dsp-ostfp-audition` artifact contains the WAV, OSTFP and receipt.

<a id="clap-audition-ostfp-levels"></a>

### Compare the archived source and the rendered WAV

Measure both WAVs with the standalone inspector. The preview resolves the dry recording from the Core binding and checks both WAV identities against the render receipt.

```sh
python examples/sdk/preview-ostfp-audition.py audition-project WAV_TOOL audition-levels
```

The preview writes the archived source to `source.wav`. The bars in `levels.svg` show peak and the lines show RMS on the same time and amplitude scales. `levels.json` records both measurements for each channel and 384-frame window, together with the project and WAV hashes. On Windows, whole-file RMS per channel was 0.08593 before processing and 0.02150 after processing, on a normalized linear scale.

<a name="measure-polyphonic-clap-bends"></a>

## Find active regions and attacks

Inspect one mono or stereo PCM16 WAV channel at 8–48 kHz for up to 60 seconds. Regions use 10 ms RMS windows. Lower release to keep quieter tails. Gaps shorter than gap_ms are bridged but do not count toward min_active_ms. The supplied lyric mode accepts the same controls. Defaults preserve the previous lyric boundaries.

```sh
cd sdk/portable-dsp/examples/c-api
python -c "from pathlib import Path; from itertools import chain, repeat; from transient_demo import drums, write; write(Path('eight-hits.wav'), chain(repeat(0, 4800), drums()))"
python portable_dsp_activity.py eight-hits.wav --gap-ms 100
python -m unittest test_portable_dsp_activity
```

```text
analyze_activity_wav(source, *, channel=0, start_frame=0, frame_count=None,
    threshold=0.01, release=None, gap_ms=300, min_active_ms=0,
    rise_db=9.0, spacing_ms=30) -> dict
lyric_candidates_wav(..., lines=lines, release=None, min_active_ms=0) -> dict
ValueError outside: 0 < release <= threshold <= 1 (linear RMS, None = threshold)
                    0 < rise_db <= 120
                    gap_ms 10..60000, min_active_ms 0..60000, spacing_ms 5..60000
regions / attacks: [startFrame, endFrameExclusive) on the source clock
attacks: peakFrame, peak, rms, referenceRms, riseDb (null after silence)
48 kHz    0.10  0.60  1.10  1.60  2.10  2.60  3.10  3.60 s
           |     |     |     |     |     |     |     |
frames   4800 28800 52800 76800 100800 124800 148800 172800
```

Attacks use an independent 5 ms RMS comparison against the preceding 20 ms. No attacks are reported during that warm-up. A rise must reach both threshold and rise_db. Silence makes the dB ratio undefined. Keep the first qualifying window per spacing interval. The last window can be partial. The peak locates a sample inside the window. These markers cannot distinguish a click from a drum or consonant.

## Preview a timed lyric track from a WAV

Choose a vocal channel and one text source. Without a text file the Windows speech example below supplies provisional phrases and word estimates. Singing accuracy is untested. With a UTF-8 file, enter one line per separated passage. This mode requires no recognizer. It assigns lines in order using 10 ms RMS windows. It cannot check the words. Continuous accompaniment can obscure gaps.

```sh
cd sdk/portable-dsp/examples/c-api
python portable_dsp_lyrics.py vocal.wav --layer-id lead --language ja-JP --lines lyrics.txt --lrc guide.lrc
python portable_dsp_lyrics.py vocal.wav --layer-id lead --language ja-JP --lrc recognized.lrc
python -m unittest test_portable_dsp_lyrics
```

```text
lyric_candidates_wav(source, *, layer_id, language, provider=None, lines=None,
    channel=0, start_frame=0, frame_count=None, threshold=0.01, gap_ms=300,
    release=None, min_active_ms=0) -> dict
lyric_lrc(track) -> str

16 kHz     [2400,9600)      [14400,21600)
              220+330 Hz        220+330 Hz
lyrics.txt    空                空
LRC           [00:00.15]空      [00:00.90]空
```

Use mono or stereo PCM16 at 8–48 kHz for up to 60 seconds. Supply either a provider or lines. Threshold is linear RMS in (0,1] and gap_ms is an integer from 10 to 60000. A count mismatch raises ValueError. Check the line boundaries even if counts match. Keep the candidate JSON for source frames, ends, repeated lines, word confidence and PCM hash. LRC retains starts rounded to centiseconds and text only. Duplicate timestamps, brackets and starts at 100 minutes or later are refused. Existing files remain untouched. No score is written.

## Locate spoken words in a WAV

Find a spoken cue on a narration track. Build this optional local provider with Windows PowerShell and .NET Framework, then run Python 3.11 or later. Install the matching dictation language beforehand. Select one channel of mono or stereo PCM16 WAV, 8–48 kHz, up to 60 seconds. Supply a layer label for each take. The example reads the file without a microphone or network service.

```powershell
cd sdk/portable-dsp/examples/c-api
Add-Type -AssemblyName System.Speech
$speech = [System.Speech.Recognition.SpeechRecognitionEngine].Assembly.Location
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo "/reference:$speech" /reference:System.Web.Extensions.dll SpeechProvider.cs
$voice = New-Object System.Speech.Synthesis.SpeechSynthesizer
$voice.SelectVoice("Microsoft Haruka Desktop")
$env:OSTF_SPEECH_TEST_WAV = Join-Path $env:TEMP ([guid]::NewGuid().ToString() + ".wav")
$voice.SetOutputToWaveFile($env:OSTF_SPEECH_TEST_WAV)
$voice.Speak("今日はいい天気です。明日は音楽を聞きます。")
$voice.Dispose()
python portable_dsp_transcribe.py $env:OSTF_SPEECH_TEST_WAV --language ja-JP --layer-id narration
python -m unittest test_portable_dsp_transcribe
```

```text
transcribe_wav(source, *, layer_id, language, provider, channel=0,
               start_frame=0, frame_count=None) -> dict
provider(pcm16le_bytes, sample_rate_hz, language) -> {engine, language, phrases}
phrase: text, pcm (base64 of exact mono samples), words
word: text, confidence [0,1], startTicks, durationTicks (100 ns from phrase start)

22,050 Hz | [0, 30800)             [49280, 89980)
          | 今日はいい天気です        明日は音楽を聴きます
          |                              音楽 [61380, 70620)
```

Search the JSON words for a cue. Times are zero-based source frames with exclusive ends. The layer label is supplied by the caller. Word boundaries and confidence are estimates. The selected PCM hash identifies the analyzed samples. A missing or ambiguous phrase match or invalid timing raises ValueError. Empty recognition returns no-recognition. A missing provider or unsupported language fails. Review candidates before editing. No audio or score is changed.

## Compare a take with background noise

Select a passage of room tone and a second passage with the instrument. Use a separate profile per passage and channel. Add only complete windows inside each selection. Keep the gain and sample rate fixed. Compare the same bins before and after an effect, or locate the first window with the largest power in a bin. A musical sound in the reference also contributes to the mean.

```text
#include <portable_dsp/spectral_profile.hpp>
portable_dsp::SpectralProfile
  bool add(const SpectrumAnalyzer::Frame&)    ready frames, hop 256
  void reset()                              discard the entire selection
  uint64_t windows(), start_frame(), end_frame_exclusive()
  double bin_hz()
  optional<Bin> bin(size_t index)            0..512
    mean_power, max_power, max_start_frame
  optional<Band> compare(const SpectralProfile& measured,
                         size_t first_bin, size_t end_bin)
    reference_power, measured_power         sum of means over [first_bin,end_bin)
    change_db                               10 log10(measured / reference)

add -> false, unchanged: invalid power, wrong grid, gap or duplicate
bin / compare -> nullopt: empty, incompatible grid or invalid range
change_db -> nullopt: either power is zero

48 kHz       noise        noise + 750 Hz       change
[15,18)    1.6880e-7  ->    7.8079e-3        +46.6515 dB
[63,66)    1.9058e-7  ->    1.9058e-7         +0.0000 dB
```

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/noise_profile.cpp -o noise_profile
./noise_profile
```

The example adds a 750 Hz tone to identical synthetic noise. Each band covers three bins. A positive change means more measured power. This difference cannot identify the source, establish a signal-to-noise ratio or remove noise. The peak position marks the start of a window, not the exact sample of an event.

## Check an independent meter and measure playback cost

Run from sdk/portable-dsp with Python and NumPy 2.3.5. The reference computes K weighting from filter parameters, applies direct convolution and evaluates gates and percentiles on complete PCM16 selections. It shares the report comparator with the worker. Without the separately obtained CC0 file below, omit --recording and --emit and skip the comparison command. Use a fresh output path.

```sh
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
python examples/c-api/check_independent_loudness.py ./loudness_meter --recording timp_snare.wav --emit independent.json
python examples/c-api/compare_loudness.py examples/c-api/timp-snare.loudness.json independent.json
c++ -std=c++17 -O2 -Iinclude examples/loudness_playback_cost.cpp -o playback_cost
./playback_cost
```

```text
Windows x64 · Clang 23.1.6 -O2 · push + read_live
48000 Hz LR     p50 us    p99 us     max us   > interval / 4096
 32               2.9       3.3      3670.5      1
 64               5.0      71.8      7943.8      6
128               9.2      35.4      4480.2      6
256              17.8      98.7      5010.4      0
512              34.9     190.2      4612.1      0
```

Across both rates and layouts, 12 generated selections and one recording agreed within 1e−7 LU or dB. Frame positions, counts and linear peaks matched exactly. After 3 s of warm-up the standalone loop measured 4096 blocks per setting with a monotonic clock. See examples/loudness-playback-windows.csv for all 20 settings. Wall time exceeded the block duration 35 times in 81920 calls. Scheduling affects the tails. These measurements cannot predict DAW dropouts.

## Compare loudness reports between hosts

Use the same mono or L/R stereo PCM and select the same source frames at 44100 or 48000 Hz. Start with fresh filters, no resampling or downmix. The optional --report flag adds contract metadata and a SHA-256 of the selected interleaved little-endian float32 samples. Compare complete reports with matching clocks, intervals, audio and units. The example prints candidate minus reference. A missing value only matches another missing value. There is no automatic pass threshold.

After rebuilding, run from sdk/portable-dsp. The first command measures a one-second selection. For the full recording use the second command. The peak check uses NumPy 2.3.5. The recording is supplied separately.

```sh
python examples/c-api/portable_dsp_loudness_wav.py timp_snare.wav ./loudness_meter --report --start-frame 441 --frame-count 44100
python examples/c-api/portable_dsp_loudness_wav.py timp_snare.wav ./loudness_meter --report > candidate.json
python examples/c-api/compare_loudness.py examples/c-api/timp-snare.loudness.json candidate.json
python examples/c-api/check_peak_44100.py ./loudness_meter timp_snare.wav
python examples/c-api/check_legacy_loudness.py ./previous_meter ./loudness_meter
```

```text
portable-dsp.loudness/1    loudness-v1.json
portable_dsp::LoudnessMeter
  static capabilities(uint32_t hz, unsigned channels) -> Capabilities { playback, offline }
  reset_selection(uint32_t rate_hz, unsigned channels, uint64_t start_frame, uint32_t max_frames) -> bool
  progress() const -> optional<Progress>
  read_live() const -> optional<Reading>
  read() const -> optional<Reading>
  read_range() const -> Range

bit    1 M    2 S    4 maxima    8 sample_peak    16 true_peak    32 I    64 LRA
       |------------ playback 31 ---------------------------|
       |---------------------- offline 127 ---------------------------------|

timp_snare.wav     44100 Hz   LR   [0,101788)
[0 ------------------------ 101430)       100 ms / 10 ms
[0 -------------------------------- 101788) PCM
M -94.3993 LUFS    I -19.5549 LUFS    S null    LRA null
sample 0.798859 linearFS    true 0.800568 linearFS    -1.932035 dBTP
```

[VSCO-2-CE · timp_snare.wav](https://raw.githubusercontent.com/sgossner/VSCO-2-CE/440300901dfe9275fd84e0b7763af1f8443ae62e/Miscellania%20Raw/Misc%201/timp_snare.wav) · [CC0 1.0](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/LICENSE)

Unsupported rates or layouts return two zero masks. Prepare outside playback. After reset, push and read_live use no allocation. A snapshot covers the prefix as if it ended now, flushing a copy of the peak filter. Integrated loudness and gated block count are unavailable live. Use read for integrated loudness and read_range for LRA offline. Serialize access on one thread. No host deadline guarantee.

Progress reports absolute half-open frame intervals from start_frame to limit_end (requested capacity) and processed_end (accepted PCM). A rejected block advances nothing. loudness_end and maxima_end mark complete 100 and 10 ms hops. Legacy Reading offsets are relative to the selection. Empty input gives no reading and empty WAV selections are rejected. Silence gives zero linear peaks and null dBTP. Missing or silent windows yield null loudness and positions. M and I require 400 ms, S and LRA require 3 s. No surviving gate gives null aggregate. One retained LRA window gives 0 LU. The 64× FFT estimate differed by 0.005879 dB on this recording and at most 0.137762 dB on five shifted pulses.

## Measure at the source sample rate

For a 44.1 kHz mix, rebuild the worker and pass the original mono or stereo WAV. The reader uses the header rate without resampling. Divide frame offsets by sampleRateHz to locate the loudest passage. The 48 kHz example below still works.

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
python examples/c-api/portable_dsp_loudness_wav.py mix44100.wav ./loudness_meter
```

```text
LoudnessMeter::reset(rate_hz, channels, max_frames) -> bool
rate_hz       10 ms      100 ms     400 ms      3 s      997 Hz S (mono, -20 dBFS)
44100           441        4410      17640   132300      -23.007524 LUFS
48000           480        4800      19200   144000      -23.010286 LUFS
44100 Hz   |-- 1323 frames --|------- 132300 frames -------|
           0               0.03 s                        3.03 s
```

Use 44100 or 48000 Hz, one or two channels and a positive frame limit. Other rates return false without resetting the meter and the WAV reader raises ValueError. The optional final rate argument of --native-float and --trace defaults to 48000. At 44.1 kHz the four-phase estimator runs at 176.4 kHz. A unit sine at 11025 Hz and 45° measured +0.0453 dBTP. Across four synthetic frequency and phase pairs, estimates ranged from −0.2924 to +0.0453 dBTP.

## Compare loudness range across mixes

Compare the same song before and after compression. A smaller LRA means less variation between quieter and louder passages. Use the same selection and check the number of retained windows. One retained window yields 0 LU and tells little about a whole mix.

```cpp
// After reset() and push(), outside the audio callback
const auto range = meter.read_range();
if (range.range_lu) std::printf("%.2f LU", *range.range_lu);
```

```text
LoudnessMeter::Range read_range() const
  std::uint32_t windows, gated_windows
  std::optional<double> low_lufs, high_lufs, range_lu
WAV JSON
  lraWindows, lraGatedWindows, lraLowLufs, lraHighLufs, loudnessRangeLu

1 kHz stereo, 20 s x 5             627 / 971
-20 LUFS                 +-----+              P95  -19.99330 LUFS
-35 LUFS          +------+     +------+       P10  -34.99330 LUFS
-50 LUFS   -------+                   +------ LRA   15.00000 LU
```

[EBU Tech 3342 (2023), §§3–5](https://tech.ebu.ch/docs/tech/tech3342.pdf) · [EBU Loudness test set v05 © EBU](https://tech.ebu.ch/publications/ebu_loudness_test_set)

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
python examples/c-api/portable_dsp_loudness_wav.py mix.wav ./loudness_meter
python examples/c-api/check_loudness_reference.py --range-only /path/to/ebu-loudness-test-setv05.zip ./loudness_meter
```

Rebuild the worker. The offline call allocates and sorts complete 3 s windows every 100 ms. It retains levels at or above −70 LUFS and within 20 LU below the power average of those windows or higher. LRA is P95 minus P10, using nearest indices with half steps rounded up. No usable windows means absent levels and range. The last command requires Python 3.11+ and a separately licensed ZIP for internal non-commercial research.

## Locate the loudest windows

To review a drum hit or a sustained passage, seek to the start frame divided by sampleRateHz. Rebuild the example below. The four new Reading fields are optional. A silent or incomplete window has no result. Complete windows advance every 10 ms from reset, with the earliest exact tie retained. Current readings and gates keep their 100 ms grid.

```text
LoudnessMeter::Reading
  std::optional<double>        max_momentary_lufs, max_short_term_lufs
  std::optional<std::uint32_t> max_momentary_start_frame, max_short_term_start_frame
WAV JSON
  maxMomentaryLufs, maxMomentaryStartFrame, maxShortTermLufs, maxShortTermStartFrame
drums.wav (48 kHz)
  M          [1.10 ---- 1.50) s    -26.3174 LUFS
  S   [0.70 ----------------------------- 3.70) s    -27.8772 LUFS
```

[EBU Loudness test set v05 © EBU](https://tech.ebu.ch/publications/ebu_loudness_test_set) · [EBU Tech 3341 (2023), Table 1](https://tech.ebu.ch/docs/tech/tech3341.pdf#page=8)

```sh
python examples/c-api/check_loudness_reference.py /path/to/ebu-loudness-test-setv05.zip ./loudness_meter
```

Optional internal non-commercial research only. Use Python 3.11+ and a separately licensed ZIP. The checker verifies SHA-256 and reads in memory without playback. Cases 1–5 and 7–23 passed the selected absolute readings on 60 stereo files. Multichannel case 6, relative displays and loudness range are outside this check.

## Measure loudness and true peak at 48 kHz

Check a mono or stereo mix before export. Run the C++17 example for two synthetic signals. For your own 48 kHz PCM16 or PCM24 WAV, give the Python reader the path to your compiled example. On Windows include the .exe extension. The file is read in blocks without changing its samples or rate.

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
./loudness_meter
python examples/c-api/portable_dsp_loudness_wav.py mix.wav ./loudness_meter
```

```text
#include <portable_dsp/loudness_meter.hpp>
portable_dsp::LoudnessMeter
  bool reset(uint32_t rate_hz, unsigned channels, uint32_t max_frames)
  bool push(const float* pcm, size_t frames)
  optional<Reading> read() const
  reset: 48000 Hz, 1 or 2 channels, max_frames > 0, allocation may throw
  push: finite interleaved floats, 1..remaining frames, headroom allowed
  false -> invalid input, no samples consumed
  read: nullopt before input
  Reading: frames, loudness_end_frame, blocks, gated_blocks, sample_peak,
           true_peak, true_peak_dbtp, momentary_lufs, short_term_lufs, integrated_lufs
  measure_wav(source, executable) -> dict

997 Hz mono    |---- -20 dBFS ----| -60 dBFS |
               0 s               2 s        3 s
M (400 ms)                         [--------]   -63.0107 LUFS
S (3 s)        [----------------------------]   -24.7710 LUFS
I (-70 LUFS, -10 LU)       20 / 27 blocks       -23.3489 LUFS
12 kHz, 45 deg   sample -3.0103 dBFS   4x +0.0447 dBTP
```

[ITU-R BS.1770-5, Annexes 1–2](https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1770-5-202311-I%21%21PDF-E.pdf) · [EBU Tech 3341](https://tech.ebu.ch/loudness)

Read the latest complete 400 ms and 3 s windows on a 100 ms grid. Integrated loudness uses all complete 400 ms blocks above both gates. A missing value means silence, no qualifying blocks or insufficient duration. Peaks include the partial tail and the interpolator drains into zeros on a copy. The example estimates a 12 kHz sine with a known 0 dB peak at +0.0447 dBTP. The difference is interpolation error. Allocate at reset and run read outside the audio callback, as it scans the full history. No formal compliance claim.

## Track a frequency band over time

Use one meter per band. Feed consecutive ready frames from SpectrumAnalyzer for mono or StereoAnalyzer for Mid, Side and stereo. Stereo power is the sum of Mid and Side power, equal to the average of left and right power. Select bins by their centers in Hz. For a half-open frequency range, round both edges up after dividing by bin_hz.

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/band_meter.cpp -o band_meter
./band_meter
```

```text
#include <portable_dsp/band_meter.hpp>
portable_dsp::BandMeter
  bool reset(uint32_t rate_hz, Source source, size_t first_bin, size_t end_bin,
             double attack_ms=10, double release_ms=150, uint32_t hold_ms=500)
  bool push(const SpectrumAnalyzer::Frame&, Reading&)
  bool push(const StereoAnalyzer::Frame&, Reading&)
  Reading: start_frame, end_frame_exclusive, peak_start_frame, rms, smoothed_rms, held_rms
  Source: mono | mid | side | stereo
  rate_hz > 0, 0 <= first_bin < end_bin <= 513, 0..60000 ms
  false -> invalid settings, clock, sequence, source or selected power
           state and output unchanged

48 kHz   Side [63,66)   3000 Hz   attack 0 ms   release 40 ms   hold 30 ms
start_frame    rms       smoothed_rms    held_rms
       1024    0.176777      0.176777    0.176777
       2048    0.000000      0.148304    0.176777
       2560    0.000000      0.129792    0.000000
```

![Side band RMS, smoothed level and held peak](examples/band_meter.svg)

The first reading initializes the display. Attack and release smooth power before taking the square root. Zero disables that direction of smoothing. Hold tracks the unsmoothed band RMS. An equal or higher level restarts the timer. At expiry the next reading replaces the held value, even below the smoothed display. Reset after a seek. This measures band energy, not true peak.

## Check stereo cancellation in mono

Check a stereo bus after widening. Construct one C++17 analyzer per pair before playback. Supply synchronized left and right samples across block boundaries. Reset at a seek. Every 256 samples after the first 1024, inspect the updated frame. A positive overall correlation can hide cancellation at individual frequencies.

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/stereo_meter.cpp -o stereo_meter
./stereo_meter
```

```text
#include <portable_dsp/stereo_analyzer.hpp>
portable_dsp::StereoAnalyzer
  bool reset(uint32_t sample_rate_hz, uint64_t first_frame = 0)
    false: zero rate or first_frame > UINT64_MAX - 1024, state unchanged
  Status push(float left, float right, Frame& output)
    invalid: no reset, nonfinite sample or clock overflow, neither input consumed
    collecting: output unchanged
    ready: [start_frame, end_frame_exclusive), bin_hz, left_rms, right_rms,
           mid_rms, side_rms, optional<double> correlation
           spectrum[0..512]: mid_power, side_power, optional<double> phase_rad

48 kHz       L         R       |phase|     Mid=(L+R)/2    Side=(L-R)/2
 750 Hz    +0.50     +0.50        0°         +0.50             0
3000 Hz    +0.25     -0.25      180°           0              +0.25
correlation +0.600000                RMS    0.353553         0.176777
```

The meter includes DC in the unwindowed RMS and normalized zero-lag correlation. Correlation is absent when either channel is silent. Phase is right minus left in radians, absent when either corrected bin amplitude is below 0.000001. Sum the one-sided Hann powers for a band. In this example the 3000 Hz tone disappears in the mono average. Phase at one frequency cannot establish a unique time delay.

## Monitor a continuous audio spectrum

Use one C++17 analyzer per channel to compare an effect input and output, display a track or bus spectrum, or inspect oscillator harmonics. Construct it before processing. Keep it across blocks and reset on seeks. The first complete window needs 1024 samples. Every 256 samples after that, copy the needed values to a separate display buffer. Only ready updates the frame.

```cpp
#include <portable_dsp/spectrum_analyzer.hpp>
using Meter = portable_dsp::SpectrumAnalyzer;
Meter meter;
Meter::Frame frame;
if (!meter.reset(48000, 0)) return 1;
for (float sample : samples) {
    const auto state = meter.push(sample, frame);
    if (state == Meter::Status::invalid) return 1;
    if (state == Meter::Status::ready) consume(frame);
}
```

```text
bool reset(uint32_t sample_rate_hz, uint64_t first_frame = 0)
  false -> rate == 0 or first_frame > UINT64_MAX - 1024 (state unchanged)
Status push(float sample, Frame& output)
  invalid -> no reset, nonfinite input or clock overflow (no advance)
  collecting -> incomplete window or hop
  ready -> [start_frame, end_frame_exclusive), peak, rms, bin_hz,
           spectrum[513], amplitude[513], power[513]

48 kHz   750 Hz       3000 Hz
           |             |
        0.500000      0.250000      amplitude
           |             |
        0.353553      0.176777      band RMS
           +---sqrt(a²+b²)---+
                0.395285            RMS
```

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/spectrum_meter.cpp -o spectrum_meter
./spectrum_meter
```

Peak and RMS use the original samples. The complex FFT uses a periodic Hann window. Multiply the bin index by bin_hz for frequency. Amplitude estimates the peak of an isolated bin-centered sine. Sum power over a band and take its square root for a window-weighted level. The example splits at 1500 Hz. No pitch or note detection is required.

## Measure pitch and level in a PCM window

Run this Python preview in the c-api example directory. Pass one channel of normalized samples. The channel and first frame label the selection on the original recording.

```python
from portable_dsp_analysis import analyze_pcm_window
import math

pcm = [0.5 * math.sin(math.tau * 440 * i / 16000) for i in range(1600)]
result = analyze_pcm_window(pcm, sample_rate_hz=16000, start_frame=3200)
print(result["pitchHz"], result["peak"], result["rms"])
```

```text
analyze_pcm_window(samples, *, sample_rate_hz, start_frame, channel=0,
                   min_hz=80.0, max_hz=1000.0, cache=None) -> dict
ValueError: 1 <= min_hz < max_hz <= sample_rate_hz / 4  (required)
            L = ceil(sample_rate_hz / min_hz) <= 1024
            3L + 1 <= len(samples) <= 4096
PCM 16 kHz   3200 |~~~~ 440 Hz ~~~~| 4800 (exclusive)
                  +-> pitchHz 440.108   peak 0.5   rms 0.353553
```

Use finite samples from −1 to 1 and zero-based integer positions. Peak and RMS include DC. Pitch estimation removes DC. A null pitch carries a reason. Periodicity measures repetition and cannot establish isolation.

## Reuse unchanged PCM windows

Share one in-memory cache per offline worker across the PCM, WAV pitch, contour and note candidate examples. Each call validates the input and hashes the selected channel as little-endian binary64 samples with SHA-256. Reuse requires the same digest, frame range, channel, rate, pitch limits and engine. WAV files are still read. Dropping the cache releases the entries.

```python
from portable_dsp_analysis import PcmWindowCache, analyze_pcm_window

cache = PcmWindowCache(capacity=64)
pcm = [0.0] * 1024
options = dict(sample_rate_hz=16000, start_frame=0, cache=cache)
first = analyze_pcm_window(pcm, **options)
assert analyze_pcm_window(pcm.copy(), **options) == first
pcm[0] = 0.25
assert analyze_pcm_window(pcm, **options)["peak"] == 0.25
assert (cache.hits, cache.misses) == (1, 2)
```

```text
WAV     [440 Hz] [440 Hz] [440 Hz]
           |        |        |
edit    [440 Hz] [silence] [440 Hz]
         reuse    compute   reuse
```

Capacity counts windows. Values outside 1–4096 and non-integers raise ValueError. The least recently used window is evicted first. Omit cache to keep the original behavior. Results remain independent dictionaries.

## Estimate a pitch contour from a PCM WAV

Use the [Python analysis example](examples/c-api/portable_dsp_pitch_wav.py) to inspect one channel of a sustained voice or instrument. Call `analyze_pitch_wav` for one window or `analyze_pitch_contour_wav` for multiple full windows. Both run offline and require only Python and the example files.

From the repository root, this command analyzes eight windows from the bundled sustain example.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --hop-frames 2048 --window-count 8
```

Each result gives the zero-based source frame offset and channel, sample rate, PCM precision, estimated `pitchHz`, and `periodicity` from the normalized difference curve. Periodicity is a measure of agreement between time-shifted samples. A window without a usable estimate has null values for both fields and a reason. The example keeps those windows in the contour so an app can display gaps. [YIN method](https://doi.org/10.1121/1.1458024)

| Input | Supported range |
| --- | --- |
| WAV | Mono or stereo PCM16, packed PCM24 and 24 valid bits in 32-bit PCM when the Python WAV reader supports its header |
| Window | Up to 4096 frames, with at least three maximum candidate periods plus one frame |
| Search | Defaults to 80–1000 Hz. Maximum period 1024 frames. Maximum frequency one quarter of sample rate |
| Contour | Up to 64 full windows at a caller-selected positive hop |

The eight windows in the example returned about 440.48 Hz at the start and 440.02 Hz thereafter. The reference assumes a single dominant periodic source. Transitions and mixtures can produce incorrect estimates. Precise onset detection, variable pitch editing and stem separation remain future work.

### Preview note candidates on the source frame grid

`analyze_note_candidates_wav` groups adjacent full windows whose estimates round to the same MIDI pitch at A4 = 440 Hz. Set the minimum number of windows to suppress short runs. A missing estimate ends the run. The JSON includes the original contour and the candidates, with `midiPitch`, `startFrame`, `endFrameExclusive` and `windowCount`. Boundaries are on the analysis grid.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --window-count 8 --min-note-windows 2
```

<a id="align-wav-note-candidates-to-the-score"></a>
### Align WAV note candidates to the score

These commands require a development build containing the Core source-tick API. Use the Python SDK from this checkout and build the JavaScript SDK from the same source. The API returns exact source-order positions and can continue past the last tempo change at that tempo. It leaves quantization and clip placement to the caller.

Run these commands from the repository root with the Python SDK installed. The first command produces the candidates and the second previews where they land on the score. `--wav-origin-tick` sets the Source Tick for WAV frame zero. The preview uses the written tempo map and retains exact fractional boundaries.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --window-count 8 --min-note-windows 2 > note-candidates.json
python examples/sdk/preview-audio-note-alignment.py examples/6.0/a-path-into-the-chorus.ostf note-candidates.json --wav-origin-tick 960 --snap-ticks 120
```

`--snap-ticks 120` also previews the nearest 120-tick grid line, with ties going to the even grid index. The report includes each boundary’s signed error. When both ends round to one grid line, the result records a collapsed candidate and keeps the exact boundaries. The preview uses source order and leaves both input files intact.

<a id="stage-wav-note-candidates-in-an-empty-clip"></a>
### Stage WAV note candidates in an empty Clip

Reuse the note-candidate JSON from the WAV example above. Run the first command and inspect the grid preview before using the second command. It recomputes the alignment against the exact score and analysis bytes and writes a separate score only if every candidate fits. The example calls the development SDK’s public Core staging API.

```sh
python examples/sdk/preview-audio-note-alignment.py examples/sdk/composition-with-intro.ostf note-candidates.json --wav-origin-tick 1440 --snap-ticks 120 > reviewed-alignment.json
python examples/sdk/preview-audio-note-alignment.py examples/sdk/composition-with-intro.ostf note-candidates.json --review reviewed-alignment.json --track lead --clip lead-1 --stage-output candidate.ostf
```

The target is an enabled empty Clip on an enabled melodic Track without Take Groups. An existing Note on the target Track cannot overlap an imported candidate. The example writes only the target Note array and leaves velocity unset. The example reopens as MIDI pitch 69 from Source Tick 1440 to 1800.

<a id="stage-wav-note-candidates-in-javascript"></a>
### Review and stage WAV note candidates in JavaScript

Use the same WAV analysis JSON. Build the repository’s TypeScript SDK first with `npm ci --prefix sdk/typescript` and `npm run build --prefix sdk/typescript`. The reference example can also load the isolated npm distribution when `OSTF_TEST_INSTALLED_NPM` names the installed package directory.

```sh
node examples/sdk/preview-audio-note-alignment.mjs examples/sdk/composition-with-intro.ostf note-candidates.json --wav-origin-tick 1440 --snap-ticks 120 > reviewed-alignment-js.json
node examples/sdk/preview-audio-note-alignment.mjs examples/sdk/composition-with-intro.ostf note-candidates.json --review reviewed-alignment-js.json --track lead --clip lead-1 --stage-output candidate-js.ostf
```

Python and JavaScript can each stage a review produced by the other. Both examples call the public Core staging API. The Windows check compared the exact JSON values, refusal cases and bytes of the resulting Core. WAV pitch estimation runs in the Python example.

## Measure 128 pitch bends per block

Add `--sine-poly-bend-benchmark` to the same executable and module invocation. Each 256-frame block at 48 kHz contains 16 bend points on each of eight channels. Wheel values alternate between both endpoints. After 128 warm-up blocks, the test measures 20000 callbacks per case and checks for exact Float32 equality between direct and CLAP output.

Windows x64, Clang 23.1.6, Release build. Wall-clock elapsed time includes host scheduling. On this run, direct DSP exceeded the 5333 µs block period 9 times and CLAP exceeded it 11 times.

| Path | Median µs | P99 µs | Max µs | Over period |
| --- | ---: | ---: | ---: | ---: |
| Portable DSP | 26.2 | 130.7 | 27710.1 | 9 |
| CLAP | 43.9 | 308.1 | 7653.6 | 11 |

<a id="measure-polyphonic-clap-note-volume"></a>
## Measure 128 held-note volume events per block

At 48 kHz, each 256-frame block contains 16 addressed volume events for each of eight pitches. The multipliers alternate between 0.5 and 2. The host compares 128 consecutive stereo Float32 blocks with direct DSP, checks equality again after timing, and measures 20,000 callbacks per path after 128 warm-up calls.

```sh
./clap-build/portable_dsp_clap_test \
  ./clap-build/portable_dsp_sine_poly_clap.clap --sine-poly-volume-benchmark
```

On Windows x64 with an Intel Core i5-6600 and Clang 23.1.6 Release, the three runs used an ordinary host thread. Elapsed wall time includes scheduling. Each run had 20,000 measured callbacks per path and the buffer period was 5.33 ms.

| Path | Median µs | P99 µs | Calls over 5.33 ms |
| --- | ---: | ---: | ---: |
| Portable DSP | 29.8–31.1 | 104.8–142.6 | 5, 0, 1 |
| CLAP | 30.4–31.8 | 108.7–157.2 | 4, 4, 1 |

<a name="score-pitch-bend-audition"></a>

## Audition a saved Score pitch bend

The Score stores an unsigned MIDI `value14`, with 8192 at the center. The audition asks for the receiver's range and maps 0 and 16383 to its lower and upper endpoints. A single selected sustained note owns the audition voice. The SDK resolves the clip, the Note target and Source Tick. The program uses the tempo map to set exact sample frames, then sends absolute Hz to the independent renderer.

| Event | Source Tick | Sample frame | Hz |
| --- | ---: | ---: | ---: |
| Base note | 240 | 12000 | 440.00 |
| Maximum | 480 | 24000 | 493.88 |
| Minimum | 720 | 36000 | 392.00 |
| Center | 960 | 52000 | 440.00 |
| Note off | 1200 | 68000 | |

```sh
python examples/sdk/preview-pitch-bend.py examples/sdk/pitch-bend-audition.ostf bend.json --bend-range 2
node examples/sdk/preview-pitch-bend.mjs examples/sdk/pitch-bend-audition.ostf bend-js.json --bend-range 2
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY bend.json bend.wav
```

This audition covers one deterministic note and its targeted bends. The MIDI receiver state, channel configuration and plugin playback remain the host's responsibility. [Core example](../../examples/sdk/pitch-bend-audition.ostf) · [Python source](../../examples/sdk/preview-pitch-bend.py)

Both examples use the SDK source-frame reader, which integrates the original decimal BPM tokens. It rounds exact half-frames to the even index. The event values and stereo WAV match across bindings on the sample. [JavaScript](../../examples/sdk/preview-pitch-bend.mjs)

<a id="c-processor-lifecycle"></a>

## C API for resetting processors and rendering a voice pool

[C header](include/portable_dsp/c_api.h)

| Operation | When to call it |
|---|---|
| `portable_dsp_c_capability_id` | List the installed native processing capability IDs. |
| `portable_dsp_c_delay_process_planar` | Process separate Float32 delay input and output channels. |
| `portable_dsp_c_delay_reset` | Clear the delay history. |
| `portable_dsp_c_low_pass_reset` | Clear the low-pass filter history. |
| `portable_dsp_c_biquad_reset` | Clear the biquad filter history. |
| `portable_dsp_c_low_pass_process_planar` | Process the one-pole low-pass with separate channels. |
| [`portable_dsp_c_low_pass_set_cutoff`](#change-the-cutoff-through-c-and-python) | Change the cutoff of a running low-pass stream. |
| `portable_dsp_c_biquad_process_planar` | Process the biquad with separate channels. |
| `portable_dsp_c_fir_process_planar` | Apply FIR with separate channels. |
| `portable_dsp_c_fir_reset` | Clear the FIR filter history. |
| `portable_dsp_c_compressor_process_planar` | Compress separate Float32 channels with one shared detector. |
| `portable_dsp_c_compressor_reset` | Reset the compressor envelope. |
| `portable_dsp_c_sample_peak_limiter_process_planar` | Process separate Float32 channels with one linked limiter. |
| `portable_dsp_c_sample_peak_limiter_drain_planar` | Read pending lookahead output into separate channel buffers. |
| `portable_dsp_c_sample_peak_limiter_reset` | Reset the sample-peak limiter envelope. |
| `portable_dsp_c_sine_voice_pool_render` | Render a block into the output buffer. If no voice is available for an event, the call preserves the output and voice state. |
| `portable_dsp_c_sine_voice_render_planar` | Render a single voice into separate Float32 channels. |
| `portable_dsp_c_sine_voice_pool_render_planar` | Render the voice pool into separate Float32 channels. |
| `portable_dsp_c_sine_voice_pool_reset` | Clear the active voices while retaining the prepared pool. |
| `portable_dsp_c_sine_voice_pool_destroy` | Release the pool and its storage outside the audio callback. |

<a id="parametric-eq-wav"></a>
## Offline parametric EQ

Cut muddiness at 250 Hz and boost presence at 3 kHz. Repeat --band with Hz, Q and dB for one to eight fixed bells. Use a new output path. Clipping stops export. Mono or stereo PCM16 and PCM24. The 24-in-32 input becomes packed PCM24. No metadata copy or real-time automation.

[`portable_dsp_parametric_eq_wav.py`](examples/c-api/portable_dsp_parametric_eq_wav.py) · [`parametric_eq_demo.py`](examples/c-api/parametric_eq_demo.py)

```sh
cd sdk/portable-dsp/examples/c-api
python parametric_eq_demo.py LIBRARY eq-demo
python portable_dsp_parametric_eq_wav.py LIBRARY eq-demo/dry.wav result.wav --band 250 1 -6 --band 3000 1.2 5
```

`LIBRARY` = Portable DSP C ABI 1 (.dll / .so / .dylib) · `dry.wav` → `wet.wav` · 48 kHz · 4 s

![Measured gain at 20 frequencies](examples/c-api/eq-response.svg)

250 Hz → −5.975 dB · 3 kHz → +4.956 dB

## Crossfade two EQ settings

Run the installed C++ example with a new WAV path. Both eight-band banks process every stereo frame. The mix moves from dark to bright over 500 ms and reverses direction twice around 2.25 s. A new ramp starts at the current mix. Only the mix changes, with no per-band edits or host integration.

[`eq_morph.cpp`](examples/standalone/eq_morph.cpp)

```sh
cmake --build example-build --target portable_dsp_eq_morph
ctest --test-dir example-build -R eq_morph --output-on-failure
./example-build/portable_dsp_eq_morph morph.wav
```

```text
A ── EQ × 8 ── × (1 − mix) ──┐
                              + ── morph.wav
B ── EQ × 8 ── × mix ─────────┘
mix   0 → 1 → 0.75 → 1 → 0
```

## Stereo and ping-pong delay

Compare three six-second renders of the same phrase. Stereo repeats each side independently at 250 ms left and 375 ms right. Ping-pong sends each repeat to the opposite side every 250 ms. The mix is half dry and half wet. Each repeat halves in amplitude. Use new file names. The diagram shows a unit impulse on the left.

[`stereo_echo.cpp`](examples/standalone/stereo_echo.cpp) · 48 kHz · PCM16

```text
ms                0       250       500       750
Stereo     L    0.500    0.500     0.250     0.125
           R    0        0         0         0
Ping-pong  L    0.500    0         0.250     0
           R    0        0.500     0         0.125
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
ctest --test-dir example-build -R stereo_echo --output-on-failure
./example-build/portable_dsp_stereo_echo dry dry.wav
./example-build/portable_dsp_stereo_echo stereo stereo.wav
./example-build/portable_dsp_stereo_echo ping-pong ping-pong.wav
```

### Set delay time by note value

After the new WAV path, enter a constant quarter-note tempo (20–400 BPM, up to three decimal places) and a note. Use 1/4, 1/8 or 1/16. Append a period for dotted notes or t for triplets. Stereo accepts a second note for the right channel. Ping-pong uses one interval. Each interval rounds to the nearest 48 kHz frame, with ties up. Only the echoes follow the tempo. The six-second source stays fixed and the file ends even if repeats remain.

```text
120 BPM     0 ms     166.67 ms     250 ms     333.33 ms     375 ms     500 ms
1/8t        L          R                        L                        R
1/8         L                        R                                   L
1/8.        L                                                 R
```

```sh
./example-build/portable_dsp_stereo_echo ping-pong eighth.wav 120 1/8
./example-build/portable_dsp_stereo_echo ping-pong dotted.wav 120 1/8.
./example-build/portable_dsp_stereo_echo ping-pong triplet.wav 120 1/8t
./example-build/portable_dsp_stereo_echo stereo split.wav 123.456 1/4t 1/16.
```

## Tape delay

Compare the same six-second phrase at 120 BPM. The first two commands use eighth notes and equal dry and wet levels. Tape mode varies the delay around the note interval and softens each repeat with saturation and a low-pass filter. Both channels share the modulation but keep separate audio histories. The last command uses a dotted eighth with more feedback.

```text
          0.7 Hz ±48 frames + 6.1 Hz ±4 frames
                         ↓
in ──┬── (+) ── delay ── tanh ── LP 3.2 kHz ──┬── × wet ──┐
     │    ↑                                   │           │
     │    └──────────── × feedback ────────────┘           (+) ── out
     └──────────────────── × (1 − wet) ───────────────────┘
```

After BPM and note, supply both integer percentages or neither. Feedback accepts 0–95 and wet accepts 0–100. Both default to 50. Wet at zero preserves the dry samples. Use new filenames. The 48 kHz WAV ends after six seconds, including any remaining echoes.

```sh
./example-build/portable_dsp_stereo_echo stereo clean.wav 120 1/8
./example-build/portable_dsp_stereo_echo tape tape.wav 120 1/8
./example-build/portable_dsp_stereo_echo tape long.wav 120 1/8. 75 65
```

## Stereo chorus

Listen to the same centered chords dry, with the default chorus and with wider modulation. Each channel mixes its own dry signal with a voice delayed around 15 ms. The right oscillator leads by the specified angle. Use new filenames. Supply all four integers or omit all four. A speed of 40 means 0.40 Hz.

```text
L ── dry + delay (15 ms ± depth, 0°)    ── L
R ── dry + delay (15 ms ± depth, phase) ── R

          rate (0.01 Hz)   depth (ms)   phase (°)   wet (%)
          1–500            0–10         0–180       0–100
chorus    40               3            90          40
wide      65               5            180         45
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo chorus chords.wav 40 3 90 0
./example-build/portable_dsp_stereo_echo chorus chorus.wav
./example-build/portable_dsp_stereo_echo chorus wide.wav 65 5 180 45
```

For this six-second 48 kHz PCM16 phrase, averaging left and right changed RMS by −0.71 dB for the default and −0.98 dB for the wide setting relative to the combined stereo RMS. Other material can differ.

## Stereo flanger

Compare the same six-second chords with positive and negative feedback. The short delay sweeps around 2.5 ms. Negative feedback inverts the returning signal. The input to the loop is scaled by one minus the absolute feedback gain. The dry path remains independent.

Use new filenames. Supply all five integers or omit them for the defaults below. With depth and feedback at zero and wet at 50%, a 200 Hz tone cancels and a 400 Hz tone passes after the first 120 frames at 48 kHz.

```text
          rate (0.01 Hz)   depth (0.1 ms)   phase (°)   feedback (%)   wet (%)
          1–500            0–24             0–180       −95…95         0–100
default   25               20               90          55             50

L delay   0.5 ms ←──── 2.5 ms ────→ 4.5 ms
R delay   0.5 ms ←──── 2.5 ms ────→ 4.5 ms   (+90°)
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo flanger dry-chords.wav 25 20 90 55 0
./example-build/portable_dsp_stereo_echo flanger flanger.wav
./example-build/portable_dsp_stereo_echo flanger negative.wav 25 20 90 -55 50
```

## Stereo phaser

Mix the original chords with a cascade of all-pass filters. Each stage sweeps around 1 kHz. At the default depth of 24 semitones the sweep covers 250 Hz to 4 kHz. The right oscillator leads by 90 degrees. Use new files and supply all six integers or omit them together.

```text
          stages    rate (0.01 Hz)   depth (semitones)   phase (°)   feedback (%)   wet (%)
          2/4/6/8   1–500            0–36                0–180       −90…90         0–100
default   4         30               24                  90          25             50

250 Hz ←──── 1 kHz ────→ 4 kHz
         −24       +24
```

To isolate the stage count, change only the first number. For a static test with depth and feedback at zero and wet at 50%, the 1 kHz tone cancels with two or six stages and passes with four or eight.

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo phaser dry-phaser.wav 4 30 24 90 25 0
./example-build/portable_dsp_stereo_echo phaser four.wav
./example-build/portable_dsp_stereo_echo phaser eight.wav 8 30 24 90 25 50
./example-build/portable_dsp_stereo_echo phaser negative-six.wav 6 30 24 90 -35 50
```

## Tremolo and auto-pan

Compare the same six-second chords. Tremolo changes both gains together. Auto-pan moves the centered sound to the right first. It preserves total power for identical channels by allowing a gain of up to √2 on one side. It does not move audio between channels.

```text
120 BPM · 1/4 · 100%
ms              0       125       250       375       500
Tremolo L+R     1       0.5       0         0.5       1
Auto Pan L      1       0         1         √2        1
Auto Pan R      1       √2        1         0         1
```

Use a new filename. Choose sine or triangle, depth (0–100%), then speed in hundredths of a hertz (1–999) or fixed BPM and a note. One note is one full cycle. Periods retain fractional frames. Defaults are sine at 75% and 4 Hz for tremolo, 100% and 0.5 Hz for auto-pan.

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo tremolo chords.wav sine 0 400
./example-build/portable_dsp_stereo_echo tremolo tremolo.wav
./example-build/portable_dsp_stereo_echo auto-pan auto-pan.wav
./example-build/portable_dsp_stereo_echo tremolo tremolo-sync.wav triangle 85 123.456 1/8.
./example-build/portable_dsp_stereo_echo auto-pan auto-pan-sync.wav triangle 85 123.456 1/8.
```

## Room and hall reverb

Compare the same six-second phrase in a small room and a hall. The first wet tap follows the pre-delay. Later reflections feed a diffuse tail with eight delay lines. Use new filenames. Supply all five integers or omit them. Decay sets the nominal low-frequency loop time in hundredths of a second. The cutoff filters each return. Width zero centers only the wet sound.

```text
        pre (ms)   decay (0.01 s)   cutoff (kHz)   width (%)   wet (%)
        0–200      20–600           1–20           0–100       0–100
room    8          90               9              100         40
hall    35         300              6              100         40

−60 dB    0         0.5        1.0        1.5        2.0 s
room      ├────────────┤ 0.58
hall      ├─────────────────────────────────────┤ 1.75
```

The impulse modes send a 0.5 pulse on the left, defaulting to 100% wet. Reverse integration of stereo PCM16 energy at 48 kHz gave estimated 60 dB decay times of 0.58 s and 1.75 s by tripling the interval from −5 to −25 dB. Exports reserve the nominal decay plus 0.5 s after the source.

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo dry dry.wav
./example-build/portable_dsp_stereo_echo room room.wav
./example-build/portable_dsp_stereo_echo hall hall.wav
./example-build/portable_dsp_stereo_echo room-ir room-ir.wav
./example-build/portable_dsp_stereo_echo hall-ir hall-ir.wav
./example-build/portable_dsp_stereo_echo room-ir mono-ir.wav 0 90 9 0 100
```

## Plate reverb

Compare the same six-second phrase with room and hall. Six all-pass stages per side spread the first return before the eight-line network. The default pre-delay is 15 ms, nominal decay 2.2 s, cutoff 12 kHz, width 100% and wet mix 40%. The impulse export defaults to fully wet.

For the left impulse at half scale, count 1 ms windows reaching −60 dBFS on either side in the first 50 ms after pre-delay. The bars show counts, not timing. The estimated 60 dB decay from the −5 to −25 dB energy interval is 1.51 s. This is an algorithmic effect without a measured physical plate model.

```text
Room    24/50  ████████████████████████
Hall     7/50  ███████
Plate   50/50  ██████████████████████████████████████████████████
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo plate plate.wav
./example-build/portable_dsp_stereo_echo plate-ir plate-ir.wav
./example-build/portable_dsp_stereo_echo plate-ir narrow-plate.wav 0 220 12 0 100
```

## Overdrive, distortion and fuzz

Use the standalone C ABI library with a mono or stereo PCM16 or PCM24 WAV at 16–96 kHz. The demo creates a new directory with four RMS-matched files. The second command processes your own file. Existing destinations and clipped exports are refused. The original frame count is retained. Metadata is not copied and 24-in-32 input becomes packed PCM24.

[`drive_demo.py`](examples/c-api/drive_demo.py) · [`portable_dsp_drive_wav.py`](examples/c-api/portable_dsp_drive_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python drive_demo.py LIBRARY drive-demo
python portable_dsp_drive_wav.py LIBRARY input.wav output.wav fuzz --drive 24 --tone-hz 6000 --level 0.22 --mix 1
```

The wet path interpolates to four times the rate, shapes the waveform, removes DC and filters before downsampling. The dry path has no phase compensation. Drive is linear, tone is the cutoff in Hz below Nyquist, level scales the wet signal and mix sets its proportion. The chart shows the third harmonic relative to a 500 Hz sine at 0.25 peak, 48 kHz, using default settings.

```text
                drive (0,64]    H3 (dBc)       −30                      0
overdrive       4               −23.50         ██████
distortion      10              −11.57         ██████████████████
fuzz            24               −9.78         ████████████████████

tone-hz [20, Fs/2)     level [0,1]     mix [0,1]     block-frames [1,65536]
```

## Bit crusher

Compare six-bit quantization, holding each captured frame for 12 frames, and both together on a 48 kHz riff. A full-range ramp uses all 64 signed levels. This quieter riff uses 17. Holding intentionally introduces aliasing. The WAV sample rate and frame count stay unchanged.

```text
48 kHz → 4,000 Hz × 12
frame      0   1   …  11  12  13  …  23  24
dry        A   B   …   L   M   N  …   X   Y
hold       A   A   …   A   M   M  …   M   Y
```

Use a new directory or output file. Set bits (2–24), timing or both. Choose a positive integer hold length or an integer update rate from 1 Hz through the source rate. Capture starts at frame zero, with a shared clock and separate channel values. Midpoints round away from zero. Mix ranges from 0 (dry) to 1 (wet, default). Mono and stereo PCM16 and PCM24 are supported. Padded 24-bit input becomes packed PCM24. Metadata is not copied. Python needs no native library here.

[`bitcrusher_demo.py`](examples/c-api/bitcrusher_demo.py) · [`portable_dsp_bitcrusher_wav.py`](examples/c-api/portable_dsp_bitcrusher_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python bitcrusher_demo.py crusher
python portable_dsp_bitcrusher_wav.py crusher/dry.wav result.wav --bits 6 --hold-frames 12
python portable_dsp_bitcrusher_wav.py crusher/dry.wav blend.wav --update-hz 4000 --mix 0.5
```

## Dynamic EQ for one band

Compare the dry phrase with a fixed 9 dB cut and a dynamic cut at 2 kHz, Q 5. The louder channel’s 10 ms band RMS controls both sides. Above threshold, the ratio sets the reduction up to the cut limit. Attack and release smooth the dB control. The processor subtracts part of the filtered band from the original. Peak reduction reports the control value.

[`dynamic_eq_demo.py`](examples/c-api/dynamic_eq_demo.py) · [`portable_dsp_dynamic_eq_wav.py`](examples/c-api/portable_dsp_dynamic_eq_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python dynamic_eq_demo.py LIBRARY dynamic-eq
python portable_dsp_dynamic_eq_wav.py LIBRARY dynamic-eq/dry.wav result.wav --center-hz 2000 --q 5 --threshold-dbfs -24 --ratio 4 --max-cut-db 9 --attack-ms 10 --release-ms 100
```

Use a new folder or file. LIBRARY is the Portable DSP C ABI 1 library. Use mono or stereo PCM16 or PCM24 at 16–96 kHz. The center must be below Nyquist. The output preserves frame count and packs 24-in-32 samples into three bytes. Metadata is not copied. Clipping and overwrites are refused. The separate 48 kHz probe measures 100 ms windows at 1 kHz, Q 4 with a steady 250 Hz tone.

```text
Q 0.1–100    threshold −120…0 dBFS    ratio 1–100    max cut 0–48 dB
attack / release 0.1–5000 ms          block 1–65536 frames

               0.3–0.4 s       1.2–1.3 s       2.3–2.4 s
 250 Hz          0.00 dB        −0.02 dB         0.00 dB
1000 Hz          0.00 dB        −8.33 dB         0.00 dB
```

## Three-band compressor

Compare the dry loop with compression on bass, keys or percussion, then all three bands. Each band has its own linked stereo peak detector. Set threshold in dBFS, ratio, attack and release in milliseconds, in that order. A ratio of 1 leaves that band unchanged. Two linear-phase FIR filters split the signal. Export compensates their roughly 6 ms delay and keeps the frame count.

[`multiband_demo.py`](examples/c-api/multiband_demo.py) · [`portable_dsp_multiband_wav.py`](examples/c-api/portable_dsp_multiband_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python multiband_demo.py LIBRARY multiband
python portable_dsp_multiband_wav.py LIBRARY multiband/dry.wav result.wav --crossovers 300 3000 --low -24 4 5 80 --mid -24 4 5 80 --high -24 4 5 80
```

Use a new folder or file and a Portable DSP C ABI 1 library. Mono and stereo PCM16 and PCM24 at 16–96 kHz are supported. Keep at least 200 Hz between the crossovers and from DC and Nyquist. Filters overlap near each crossover. The table uses three simultaneous tones at 48 kHz with one band active at a time. Overwrites and clipping are refused. Ancillary chunks are omitted and 24-in-32 becomes packed PCM24.

```text
threshold −96…0 dBFS    ratio 1–20    attack / release 0–5000 ms
low ─── 300 Hz ─── mid ─── 3000 Hz ─── high

             100 Hz       1000 Hz       6000 Hz
low         −8.36 dB       0.00 dB       0.00 dB
mid         +0.01 dB      −8.32 dB       0.00 dB
high         0.00 dB       0.00 dB      −8.40 dB
```

## Noise gate and expander

Use the gate to quiet gaps or the expander for gentler attenuation. Both share a 5 ms peak across channels. The gate starts closed, opens at −32 dBFS and holds for 40 ms below −37 dBFS. The expander adds 1 dB of attenuation per dB below −32 dBFS. Both limit reduction to 48 dB and smooth it in dB with 2 ms opening and 80 ms closing time constants. Use new output paths.

[gate_demo.py](examples/c-api/gate_demo.py) · [portable_dsp_gate_wav.py](examples/c-api/portable_dsp_gate_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python gate_demo.py gate
python portable_dsp_gate_wav.py gate/dry.wav tight.wav --mode gate --hold-ms 15
python portable_dsp_gate_wav.py gate/dry.wav soft.wav --mode expander --ratio 1.5
```

Measured RMS in each second of the 48 kHz PCM24 demo, pooled across eight notes.

```text
RMS dBFS     50–150 ms   520–620 ms   850–950 ms
dry             -17.36       -41.34       -43.19
gate            -17.36       -41.34       -87.43
expander        -17.36       -42.30       -49.46
```

## De-esser

Compare dry.wav and wet.wav, then check removed.wav for unwanted loss of voice. This synthetic example combines harmonics and hiss. The 4.5–9.5 kHz band must exceed −32 dBFS and be within 12 dB of the full signal on the same channel. Both channels share up to 8 dB of reduction. Use new paths and a Portable DSP C ABI 1 library.

[deesser_demo.py](examples/c-api/deesser_demo.py) · [portable_dsp_deesser_wav.py](examples/c-api/portable_dsp_deesser_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python deesser_demo.py LIBRARY deesser
python portable_dsp_deesser_wav.py LIBRARY deesser/dry.wav check.wav --listen
```

Two-tone test at 48 kHz. The 6500 Hz amplitude stays at 0.08 while the 250 Hz amplitude falls from 0.42 to 0.08. The table shows output gain.

```text
PCM16/24    1–2 ch    16–96 kHz    FIR 2 ms
1000 Hz ≤ --low-hz ≤ --high-hz − 500 Hz    --high-hz ≤ Nyquist − 500 Hz
--threshold-dbfs −120…0    --relative-db −60…0    --max-cut-db 0…24
                150–250 ms    450–550 ms
 250 Hz            0.00 dB       0.00 dB
6500 Hz            0.00 dB      −7.07 dB
```

## Transient Shaper

Use punch.wav to emphasize the hit, short.wav to tighten its tail, or soft-long.wav to soften the hit and bring out the decay. The difference between fast and slow peak envelopes sets how much of each control applies. Both channels share one gain. All controls default to zero. Use new paths. If peaks would clip, lower trim and retry.

[transient_demo.py](examples/c-api/transient_demo.py) · [portable_dsp_transient_wav.py](examples/c-api/portable_dsp_transient_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python transient_demo.py transient
python portable_dsp_transient_wav.py transient/dry.wav check.wav --attack-db -6 --sustain-db 6
```

RMS change from dry.wav across eight synthetic drum hits at 48 kHz, measured from each onset.

```text
PCM16/24    1–2 ch    16–96 kHz
--attack-db / --sustain-db −18…+18    --trim-db −36…0

                attack   sustain     0–10 ms    120–220 ms
punch              +6         0     +4.69 dB       0.00 dB
short               0        −9      0.00 dB      −6.47 dB
soft-long          −6        +6     −4.50 dB      +4.34 dB
```

## Sidechain Ducker

Compare before.wav and after.wav with the same melody. The command writes only the backing track. Use new paths and two mono or stereo WAVs with identical rates and frame counts. A peak on either key channel at or above −30 dBFS lowers both backing channels by up to 12 dB. Each trigger restarts the 100 ms hold. Full attack and release take 5 and 250 ms with linear ramps in dB.

[ducker_demo.py](examples/c-api/ducker_demo.py) · [portable_dsp_ducker_wav.py](examples/c-api/portable_dsp_ducker_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python ducker_demo.py ducker
python portable_dsp_ducker_wav.py ducker/bed.wav ducker/key.wav check.wav --depth-db 12
```

Backing RMS change within each two-second phrase, pooled over four synthetic phrases at 48 kHz. The 760–790 ms gap stays quiet.

```text
PCM16/24    --threshold-dbfs −120…0    --depth-db 0…96
--attack-ms / --hold-ms / --release-ms 0…10000
ms      100–200   400–600   760–790   1400–1450   1700–1900
dB         0.00    −12.00    −12.00       −8.24        0.00
```

## Stereo Imager

Compare dry.wav with wide.wav and narrow.wav on headphones, then check the center in mono.wav. Width scales the left/right difference in each band. Zero suppresses it, one preserves it and two doubles it. Bands overlap around 200 Hz by default. Export compensates the 10 ms FIR delay and rejects clipping. Use a Portable DSP C ABI 1 library and new paths.

[imager_demo.py](examples/c-api/imager_demo.py) · [portable_dsp_imager_wav.py](examples/c-api/portable_dsp_imager_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python imager_demo.py LIBRARY imager
python portable_dsp_imager_wav.py LIBRARY imager/dry.wav check.wav --low-width 0 --high-width 1.5
```

Measured on a 48 kHz PCM24 probe with a 440 Hz center tone and two side tones. Maximum change in the mono average was half a PCM24 step.

```text
Stereo PCM16/24    16–96 kHz    100 Hz ≤ --crossover-hz ≤ Nyquist − 200 Hz
--low-width / --high-width    0…2
Side = (L − R) / 2       60 Hz       2000 Hz
wide (0 / 1.5)        −46.15 dB     +3.52 dB
```

## WAV Auto Pan

Compare center.wav, sweep.wav (four beats, full depth) and pulse.wav (one beat, 55%) on headphones. Choose Hz or fixed BPM with quarter notes per cycle. The sine starts at center moving right by default. Mono uses equal-power panning. Stereo moves the opposite channel into the nearer one, so correlated signals can add or cancel. If clipping stops export, reduce trim. Use new paths.

[autopan_demo.py](examples/c-api/autopan_demo.py) · [portable_dsp_autopan_wav.py](examples/c-api/portable_dsp_autopan_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python autopan_demo.py autopan
python portable_dsp_autopan_wav.py autopan/arp.wav check.wav --bpm 120 --beats 4
```

Measured stereo samples from a constant 0.5 mono input at 48 kHz PCM24, 120 BPM and four beats per cycle.

```text
PCM16/24   1–2 ch → 2 ch
--rate-hz 0.005…60    |    --bpm 20…400   --beats 0.125…64
--depth 0…1     --phase-deg −360…360     --trim-db −36…0
s       0.0      0.5      1.0      1.5      2.0
L     0.35355   0.000   0.35355   0.500   0.35355
R     0.35355   0.500   0.35355   0.000   0.35355
```

## Auto Wah

Compare the plucked notes in dry.wav, up.wav and down.wav. In up mode stronger notes move the band center from 400 to 2400 Hz as the envelope rises from −36 to −15 dBFS. Down reverses the sweep. Both channels follow the louder input using 5 ms attack and 65 ms release. Higher Q narrows the band. Mix defaults to 75% filtered sound. Use new paths. Clipping stops export.

[wah_demo.py](examples/c-api/wah_demo.py) · [portable_dsp_wah_wav.py](examples/c-api/portable_dsp_wah_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python wah_demo.py wah
python portable_dsp_wah_wav.py wah/dry.wav check.wav --direction down
```

Measured gain for two simultaneous tones in a 48 kHz PCM24 probe. Both amplitudes rise from 0.004 to 0.32 at 0.5 s.

```text
PCM16/24   1–2 ch   16–96 kHz
20 Hz ≤ --low-hz < --high-hz ≤ 0.45 × Fs
−120 ≤ --floor-dbfs < --ceiling-dbfs ≤ 0
--q 0.5…20   --mix 0…1   --attack-ms / --release-ms 0.1…5000

             0.30–0.40 s             0.80–0.90 s
          400 Hz     2400 Hz      400 Hz     2400 Hz
up        0.00 dB   −11.84 dB   −11.84 dB     0.00 dB
down    −11.84 dB     0.00 dB     0.00 dB   −11.84 dB
```

## Ring Modulator

Compare dry.wav with metal.wav (317 Hz), blend.wav (50% dry) and sweep.wav (external carrier from 40 to 640 Hz). Use new paths. An external carrier must match the sample rate and frame count. A mono carrier drives both channels. A stereo carrier requires stereo input and multiplies corresponding channels. Sums above Nyquist fold back into the audio band.

[ringmod_demo.py](examples/c-api/ringmod_demo.py) · [portable_dsp_ringmod_wav.py](examples/c-api/portable_dsp_ringmod_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python ringmod_demo.py ringmod
python portable_dsp_ringmod_wav.py ringmod/dry.wav check.wav --carrier-wav ringmod/carrier.wav
```

Measured peak amplitudes for a 1000 Hz sine at 0.5 amplitude multiplied by a 250 Hz sine at full mix, 48 kHz PCM24.

```text
PCM16/24    1–2 ch    16–96 kHz    --mix 0…1
0 < --carrier-hz < Fs/2    --phase-deg −360…360
Hz          250        750       1000       1250
Peak     <0.000001    0.250    <0.000001    0.250
```

## Frequency Shifter

Compare dry.wav with up.wav (+75 Hz), down.wav (−75 Hz) and ring.wav (both directions). Each component moves by the same number of Hz, changing harmonic ratios. The 10 ms Hilbert FIR delay is compensated. Rejection of the opposite shift weakens near DC and Nyquist. Crossing either edge causes folding. Use a Portable DSP C ABI 1 library and new paths. Lower trim if clipping stops export.

[frequency_shift_demo.py](examples/c-api/frequency_shift_demo.py) · [portable_dsp_frequency_shift_wav.py](examples/c-api/portable_dsp_frequency_shift_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python frequency_shift_demo.py LIBRARY shift
python portable_dsp_frequency_shift_wav.py LIBRARY shift/dry.wav check.wav --shift-hz 75
```

Measured peak amplitudes for simultaneous 1000 and 1600 Hz tones at 0.2 each, 48 kHz PCM24, from 50 to 150 ms.

```text
PCM16/24   1–2 ch   16–96 kHz   |--shift-hz| < Fs/2
--mix 0…1    --trim-db −36…0
Hz           800        1200        1400        1800
−200        0.200     <0.000001    0.200     <0.000001
+200      <0.000001    0.200     <0.000001    0.200
```

## Vocoder

Listen to chord.wav (carrier) and vowels.wav (synthetic modulator), then vocoder.wav and blend.wav (25% original chord). The louder modulator channel in each of 18 bands controls the corresponding chord band. The output keeps the carrier channels. Match sample rates and frame counts. Use a Portable DSP C ABI 1 library and new paths. Lower the wet gain if clipping stops export.

[vocoder_demo.py](examples/c-api/vocoder_demo.py) · [portable_dsp_vocoder_wav.py](examples/c-api/portable_dsp_vocoder_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python vocoder_demo.py LIBRARY vocoder
python portable_dsp_vocoder_wav.py LIBRARY vocoder/chord.wav vocoder/vowels.wav check.wav
```

Measured output peak amplitudes at 48 kHz with two simultaneous carrier tones of amplitude 0.16. The control tone switches at 0.5 s.

```text
PCM16/24   1–2 ch   16–96 kHz   18 × 1/3 octave   125–6350 Hz
--attack-ms 0.1…500    --release-ms 0.1…2000    --gain-db −36…36    --mix 0…1
                         500 Hz     2000 Hz
0.30–0.40 s   500 Hz →   0.1676     0.0323
0.80–0.90 s  2000 Hz →   0.0319     0.1661
```

## Granular Delay

Compare dry.wav with fixed.wav (300 ms), scatter.wav (up to 140 ms extra per grain) and reverse.wav (each grain plays backward). The 100 ms grains overlap by half. Both channels share the same seeded timing. For reverse playback set delay at least as long as the grain. Export includes the maximum delay tail, possibly ending in silence. Use new paths.

[granular_delay_demo.py](examples/c-api/granular_delay_demo.py) · [portable_dsp_granular_delay_wav.py](examples/c-api/portable_dsp_granular_delay_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python granular_delay_demo.py granular
python portable_dsp_granular_delay_wav.py granular/dry.wav check.wav --reverse --scatter-ms 140 --seed 42 --mix .65
```

Measured impulse frames at 48 kHz PCM24 with a 300 ms delay, 100 ms grains, zero scatter and fully wet output.

```text
PCM16/24   1–2 ch   16–96 kHz   --seed 0…4294967295    --mix 0…1
--delay-ms 0…3000    --grain-ms 5…500    --scatter-ms 0…1000
             frame    amplitude
dry           1200      0.50000
fixed        15600      0.50000
reverse      13199      0.24984
             17999      0.25016
```

## Spectral Freeze

Compare dry.wav with freeze.wav and blend.wav (55% frozen). The first chord is captured at 0.3 s and sustained until 4.3 s. Each channel uses the preceding 1280 frames to estimate phase advances. The hold replaces the selected interval with crossfades and can extend past the end. Keep the first fade inside the source and each fade within half the hold. Use new paths. The commands build the helper for Windows.

[freeze_synth.cpp](examples/c-api/freeze_synth.cpp) · [freeze_demo.py](examples/c-api/freeze_demo.py) · [portable_dsp_freeze_wav.py](examples/c-api/portable_dsp_freeze_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include freeze_synth.cpp -o freeze_synth.exe
python freeze_demo.py freeze_synth.exe freeze
python portable_dsp_freeze_wav.py freeze_synth.exe freeze/dry.wav check.wav --start-frame 14400 --hold-ms 4000 --fade-ms 150
```

Measured amplitudes for a 48 kHz PCM24 source ending at 0.5 s, frozen at 0.25 s for two seconds.

```text
PCM16/24   1–2 ch   16–96 kHz   --start-frame ≥ 1280
--hold-ms 10…30000   --fade-ms 1…15000   --mix 0…1
             0.1–0.2 s    1.0–1.1 s    2.0–2.1 s
 440 Hz       0.25000      0.24999      0.24998
1230 Hz       0.12500      0.12499      0.12497
```

## Spectral Delay

Compare dry.wav, rising.wav (bass first) and falling.wav (bell first). Enter delays in low, mid, high order. FFT bins split at 500 and 3000 Hz by default. Different delays reserve 1023 extra tail frames beyond the longest delay. Attacks near a crossover may smear. Use new paths and reduce trim if clipping stops export. Windows build commands follow.

[spectral_delay.cpp](examples/c-api/spectral_delay.cpp) · [spectral_delay_demo.py](examples/c-api/spectral_delay_demo.py) · [portable_dsp_spectral_delay_wav.py](examples/c-api/portable_dsp_spectral_delay_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include spectral_delay.cpp -o spectral_delay.exe
python spectral_delay_demo.py spectral_delay.exe spectral
python portable_dsp_spectral_delay_wav.py spectral_delay.exe spectral/dry.wav check.wav --delays-ms 300 150 0
```

Measured peak amplitudes for three simultaneous 150 ms tones at 48 kHz PCM24 with delays of 0, 150 and 300 ms.

```text
PCM16/24   1–2 ch   16–96 kHz   FFT 1024   hop 256
--delays-ms 0…3000 × 3   --crossovers 500 3000   --mix 0…1   --trim-db −36…0
ms               200 Hz       1200 Hz       4800 Hz
 25–125          0.150       <0.000001     <0.000001
175–275         <0.000001     0.150        <0.000001
325–425         <0.000001    <0.000001      0.150
```

## Shimmer Reverb

Compare dry.wav, hall.wav, shimmer.wav and octave.wav. The hall receives 0%, 65% or 100% octave-up sound while the dry notes keep their pitch. Mix sets the amount of reverb in the output, 45% in all three demos. The pitch shift uses overlapping 100 ms slices and can color attacks. Use new paths and lower trim if clipping stops export. For Windows replace LIBRARY with the path to the Portable DSP static library built with the same toolchain.

[shimmer.cpp](examples/c-api/shimmer.cpp) · [shimmer_demo.py](examples/c-api/shimmer_demo.py) · [portable_dsp_shimmer_wav.py](examples/c-api/portable_dsp_shimmer_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include shimmer.cpp LIBRARY -o shimmer.exe
python shimmer_demo.py shimmer.exe shimmer
python portable_dsp_shimmer_wav.py shimmer.exe shimmer/dry.wav check.wav --shimmer 65
```

Measured left-channel peak amplitudes from 100 to 200 ms after a one-second 400 Hz tone stopped. The test uses wet output only and a one-second nominal decay.

```text
PCM16/24   48 kHz   1–2 ch → 2 ch
--shimmer 0…100 %   --decay-cs 20…600 (0.2–6 s)   --pre-ms 0…200
--mix 0…1   --trim-db −36…0
                400 Hz       800 Hz
  0 %          0.033261     0.000027
100 %          0.000064     0.040530
```

## Reverse Reverb

Compare dry.wav, hall.wav, reverse.wav and rise.wav (65% octave-up send). Use the Shimmer Reverb helper above. Only the reverb swells backward. The dry performance plays forward, offset by leadFrames (78030 frames in the demo). Add --keep-length to preserve timing and discard any swell before frame zero. The pre-delay sets the gap before each isolated hit. Use new output paths.

[shimmer.cpp](examples/c-api/shimmer.cpp) · [reverse_reverb_demo.py](examples/c-api/reverse_reverb_demo.py) · [portable_dsp_shimmer_wav.py](examples/c-api/portable_dsp_shimmer_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python reverse_reverb_demo.py shimmer.exe reverse
python portable_dsp_shimmer_wav.py shimmer.exe reverse/dry.wav check.wav --reverse --shimmer 0 --decay-cs 150 --mix .65
```

Measured left-channel RMS for a 0.5 impulse, 100% wet hall, 1.5 s decay and 25 ms gap. Negative times precede the dry hit.

```text
48 kHz   PCM16/24    1–2 ch → 2 ch    --reverse [--keep-length]
ms         −1000…−900     −500…−400     −125…−25
RMS dBFS      −99.52         −77.22       −51.43
```
