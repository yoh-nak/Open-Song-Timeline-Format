# OSTF SDK C ABI reference

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[API reference](../reference/README.md) · [C signatures](#c-abi)

The C ABI defines how an application calls a compiled library. Choose a task below, then select a function to see its parameters and return type.

- [Check an OSTFP project before opening](#ostfp) · OSTFP (6)
- [Process or synthesize audio](#portable-dsp) · Portable DSP (70)
- [Split harmonic and percussive audio](#hpss) · HPSS (4)
- [Discover methods or isolate a guided pitch](#separation) · Separation (3)

## OSTFP

[`package_c.h`](../cpp/include/ostf/package_c.h) · [C example](../../examples/sdk/check_ostfp_package_c.c)

Check `ostf_package_c_abi_version()` for 1 independently of DSP. For preflight, pass NULL and zero capacity to get the JSON size in bytes, excluding a terminator. Retry with unchanged inputs and caller-owned storage. Even on OK, inspect blocking findings before opening.

| C function | When to use | What you get |
|---|---|---|
| [`ostf_package_c_abi_version`](#ostf_package_c_abi_version) | Load the project reader | Get its ABI number to compare with the header. |
| [`ostf_package_status_code_v1`](#ostf_package_status_code_v1) | Log a numeric status | Get a diagnostic name owned by the library. |
| [`ostf_package_check_archive_sha256_v1`](#ostf_package_check_archive_sha256_v1) | Check a reviewed file before accessing assets | A changed archive returns OSTF_PACKAGE_C_STALE_ARTIFACT without opening the ZIP. |
| [`ostf_package_preflight_external_assets_v1`](#ostf_package_preflight_external_assets_v1) | Find missing recordings | A JSON report lists findings and unresolved optional asset IDs without opening URIs. |
| [`ostf_package_preflight_opening_v1`](#ostf_package_preflight_opening_v1) | Decide which project operations to offer | Check readiness by operation and see a score summary when readable. |
| [`ostf_package_preflight_reviewed_opening_v1`](#ostf_package_preflight_reviewed_opening_v1) | Reopen the exact project that was reviewed | A digest mismatch blocks opening and records SDK.STALE_ARTIFACT in JSON. |

## Portable DSP

[`c_api.h`](../portable-dsp/include/portable_dsp/c_api.h) · [C example](../portable-dsp/examples/c-api/main.c)

Check `portable_dsp_c_abi_version()` for 1. Enumerate capability IDs from zero to NULL before using optional features such as `offline-pitch-v1`. Serialize calls on each handle and destroy it after the last block. Gain uses a sample count. For 512 stereo frames pass 1024 samples.

[Library and offline effects](#dsp-abi_version) · [Gain and distortion](#dsp-process_gain) · [Delay](#dsp-delay_create) · [Filters and EQ](#dsp-low_pass_create) · [Compression](#dsp-compressor_preflight) · [Peak limiting](#dsp-sample_peak_limiter_create) · [Sine instruments](#dsp-sine_voice_create)

<a id="dsp-abi_version"></a>
### Library and offline effects

| C function | When to use | What you get |
|---|---|---|
| [`portable_dsp_c_abi_version`](#portable_dsp_c_abi_version) | Load the DSP library | Read the DSP ABI number before processing audio. |
| [`portable_dsp_c_capability_id`](#portable_dsp_c_capability_id) | Enable only available effects | Each index gives a feature ID. NULL ends the list. |
| [`portable_dsp_c_pitch_render`](#portable_dsp_c_pitch_render) | Retune a short monophonic phrase offline | The pitch curve produces mono PCM16 with the original frame count. |
| [`portable_dsp_c_reverb_inspect`](#portable_dsp_c_reverb_inspect) | Size a buffer before adding reverb | Read output length, tail and latency in frames before rendering. |
| [`portable_dsp_c_reverb_render`](#portable_dsp_c_reverb_render) | Add room ambience offline | Writes interleaved 48 kHz stereo with the selected reverb. |

<a id="dsp-process_gain"></a>
### Gain and distortion

| C function | When to use | What you get |
|---|---|---|
| [`portable_dsp_c_process_gain`](#portable_dsp_c_process_gain) | Change the whole clip by a fixed factor | Multiplies samples in place. A gain of 0.5 halves amplitude. |
| [`portable_dsp_c_gain_smoother_create`](#portable_dsp_c_gain_smoother_create) | Fade a clip · setup | Prepares a gain smoother for repeated blocks. |
| [`portable_dsp_c_gain_smoother_process`](#portable_dsp_c_gain_smoother_process) | Fade a clip · interleaved | Ramps the gain at event positions. Updates the input buffer in place. |
| [`portable_dsp_c_gain_smoother_process_planar`](#portable_dsp_c_gain_smoother_process_planar) | Fade a clip · separate channels | Ramps the gain at event positions. Each channel has its own output buffer. |
| [`portable_dsp_c_gain_smoother_reset`](#portable_dsp_c_gain_smoother_reset) | Interrupt a fade | The next frame starts at the supplied gain. |
| [`portable_dsp_c_gain_smoother_destroy`](#portable_dsp_c_gain_smoother_destroy) | Finish using the gain smoother | Frees its resources. The handle is no longer valid. |
| [`portable_dsp_c_process_hard_clip`](#portable_dsp_c_process_hard_clip) | Give drums a hard distortion | Cuts the driven signal at the ceiling and blends it with the dry signal. |
| [`portable_dsp_c_process_tanh_saturation`](#portable_dsp_c_process_tanh_saturation) | Soften peaks with saturation | A tanh curve rounds peaks before blending with dry audio. |

<a id="dsp-delay_create"></a>
### Delay

| C function | When to use | What you get |
|---|---|---|
| [`portable_dsp_c_delay_create`](#portable_dsp_c_delay_create) | Shift audio by a fixed interval · setup | Prepares a delay for repeated blocks. |
| [`portable_dsp_c_delay_process`](#portable_dsp_c_delay_process) | Shift audio by a fixed interval · interleaved | Delays each channel by the configured frame count. Updates the input buffer in place. |
| [`portable_dsp_c_delay_process_planar`](#portable_dsp_c_delay_process_planar) | Shift audio by a fixed interval · separate channels | Delays each channel by the configured frame count. Each channel has its own output buffer. |
| [`portable_dsp_c_delay_reset`](#portable_dsp_c_delay_reset) | Restart the delay after a seek | Clears previous state so the next passage starts fresh. |
| [`portable_dsp_c_delay_destroy`](#portable_dsp_c_delay_destroy) | Finish using the delay | Frees its resources. The handle is no longer valid. |

<a id="dsp-low_pass_create"></a>
### Filters and EQ

| C function | When to use | What you get |
|---|---|---|
| [`portable_dsp_c_low_pass_create`](#portable_dsp_c_low_pass_create) | Tame harsh treble · setup | Prepares a low-pass filter for repeated blocks. |
| [`portable_dsp_c_low_pass_process`](#portable_dsp_c_low_pass_process) | Tame harsh treble · interleaved | Attenuates frequencies above the cutoff. Updates the input buffer in place. |
| [`portable_dsp_c_low_pass_process_planar`](#portable_dsp_c_low_pass_process_planar) | Tame harsh treble · separate channels | Attenuates frequencies above the cutoff. Each channel has its own output buffer. |
| [`portable_dsp_c_low_pass_set_cutoff`](#portable_dsp_c_low_pass_set_cutoff) | Change brightness during playback | The new cutoff applies next frame without clearing filter history. |
| [`portable_dsp_c_low_pass_reset`](#portable_dsp_c_low_pass_reset) | Restart the low-pass filter after a seek | Clears previous state so the next passage starts fresh. |
| [`portable_dsp_c_low_pass_destroy`](#portable_dsp_c_low_pass_destroy) | Finish using the low-pass filter | Frees its resources. The handle is no longer valid. |
| [`portable_dsp_c_design_first_order_high_pass`](#portable_dsp_c_design_first_order_high_pass) | Reduce low rumble | Get coefficients for biquad_create without changing audio. |
| [`portable_dsp_c_design_peaking_eq`](#portable_dsp_c_design_peaking_eq) | Boost or cut a band around a chosen frequency | Get coefficients for biquad_create without changing audio. |
| [`portable_dsp_c_design_notch`](#portable_dsp_c_design_notch) | Suppress a narrow ringing tone | Get coefficients for biquad_create without changing audio. |
| [`portable_dsp_c_design_band_pass`](#portable_dsp_c_design_band_pass) | Isolate a frequency band | Get coefficients for biquad_create without changing audio. |
| [`portable_dsp_c_design_low_shelf`](#portable_dsp_c_design_low_shelf) | Adjust the bass range as a whole | Get coefficients for biquad_create without changing audio. |
| [`portable_dsp_c_design_high_shelf`](#portable_dsp_c_design_high_shelf) | Adjust the treble range as a whole | Get coefficients for biquad_create without changing audio. |
| [`portable_dsp_c_biquad_create`](#portable_dsp_c_biquad_create) | Apply designed EQ coefficients · setup | Prepares a biquad filter for repeated blocks. |
| [`portable_dsp_c_biquad_process`](#portable_dsp_c_biquad_process) | Apply designed EQ coefficients · interleaved | Filters each channel using the copied coefficients. Updates the input buffer in place. |
| [`portable_dsp_c_biquad_process_planar`](#portable_dsp_c_biquad_process_planar) | Apply designed EQ coefficients · separate channels | Filters each channel using the copied coefficients. Each channel has its own output buffer. |
| [`portable_dsp_c_biquad_reset`](#portable_dsp_c_biquad_reset) | Restart the biquad filter after a seek | Clears previous state so the next passage starts fresh. |
| [`portable_dsp_c_biquad_destroy`](#portable_dsp_c_biquad_destroy) | Finish using the biquad filter | Frees its resources. The handle is no longer valid. |
| [`portable_dsp_c_fir_create`](#portable_dsp_c_fir_create) | Apply a finite impulse response · setup | Prepares a FIR filter for repeated blocks. |
| [`portable_dsp_c_fir_process`](#portable_dsp_c_fir_process) | Apply a finite impulse response · interleaved | Convolves each channel with the supplied taps. Updates the input buffer in place. |
| [`portable_dsp_c_fir_process_planar`](#portable_dsp_c_fir_process_planar) | Apply a finite impulse response · separate channels | Convolves each channel with the supplied taps. Each channel has its own output buffer. |
| [`portable_dsp_c_fir_reset`](#portable_dsp_c_fir_reset) | Restart the FIR filter after a seek | Clears previous state so the next passage starts fresh. |
| [`portable_dsp_c_fir_destroy`](#portable_dsp_c_fir_destroy) | Finish using the FIR filter | Frees its resources. The handle is no longer valid. |

<a id="dsp-compressor_preflight"></a>
### Compression

| C function | When to use | What you get |
|---|---|---|
| [`portable_dsp_c_compressor_preflight`](#portable_dsp_c_compressor_preflight) | Check memory before preparing compression | Reports scratch bytes or an invalid field without allocating a compressor. |
| [`portable_dsp_c_compressor_create`](#portable_dsp_c_compressor_create) | Even out a vocal take · setup | Prepares a compressor for repeated blocks. |
| [`portable_dsp_c_compressor_create_with_curve`](#portable_dsp_c_compressor_create_with_curve) | Automate compression within a block | Reserves room for up to max_events curve changes per block. |
| [`portable_dsp_c_compressor_process`](#portable_dsp_c_compressor_process) | Even out a vocal take · interleaved | Uses a common gain envelope to reduce loud passages. Updates the input buffer in place. |
| [`portable_dsp_c_compressor_process_planar`](#portable_dsp_c_compressor_process_planar) | Even out a vocal take · separate channels | Uses a common gain envelope to reduce loud passages. Each channel has its own output buffer. |
| [`portable_dsp_c_compressor_process_sidechain`](#portable_dsp_c_compressor_process_sidechain) | Duck bass when a kick hits | A separate detector signal controls gain on interleaved program audio. |
| [`portable_dsp_c_compressor_process_sidechain_planar`](#portable_dsp_c_compressor_process_sidechain_planar) | Duck a mix using separate channel buffers | The detector drives one gain envelope across program channels. |
| [`portable_dsp_c_compressor_process_sidechain_curve_planar`](#portable_dsp_c_compressor_process_sidechain_curve_planar) | Time sidechain changes to beats | Curve events apply before their specified frames in the planar block. |
| [`portable_dsp_c_compressor_reset`](#portable_dsp_c_compressor_reset) | Start a new take | Clears the gain envelope and keeps the compression curve. |
| [`portable_dsp_c_compressor_destroy`](#portable_dsp_c_compressor_destroy) | Finish using the compressor | Frees its resources. The handle is no longer valid. |

<a id="dsp-sample_peak_limiter_create"></a>
### Peak limiting

| C function | When to use | What you get |
|---|---|---|
| [`portable_dsp_c_sample_peak_limiter_create`](#portable_dsp_c_sample_peak_limiter_create) | Limit sample peaks · setup | Prepares a sample peak limiter with zero lookahead for repeated blocks. |
| [`portable_dsp_c_sample_peak_limiter_process`](#portable_dsp_c_sample_peak_limiter_process) | Limit sample peaks · interleaved | Reduces peaks with linked gain across channels. Updates the input buffer in place. |
| [`portable_dsp_c_sample_peak_limiter_process_planar`](#portable_dsp_c_sample_peak_limiter_process_planar) | Limit sample peaks · separate channels | Reduces peaks with linked gain across channels. Each channel has its own output buffer. |
| [`portable_dsp_c_sample_peak_limiter_reset`](#portable_dsp_c_sample_peak_limiter_reset) | Restart the sample peak limiter after a seek | Clears previous state so the next passage starts fresh. |
| [`portable_dsp_c_sample_peak_limiter_destroy`](#portable_dsp_c_sample_peak_limiter_destroy) | Finish using the sample peak limiter | Frees its resources. The handle is no longer valid. |
| [`portable_dsp_c_sample_peak_limiter_max_lookahead_frames`](#portable_dsp_c_sample_peak_limiter_max_lookahead_frames) | Fit lookahead to a memory budget | Get the largest feasible frame count. Zero means no positive lookahead fits. |
| [`portable_dsp_c_sample_peak_limiter_create_lookahead`](#portable_dsp_c_sample_peak_limiter_create_lookahead) | Anticipate peaks before they reach the output | Prepares a limiter with the requested delay within the history budget. |
| [`portable_dsp_c_sample_peak_limiter_latency_frames`](#portable_dsp_c_sample_peak_limiter_latency_frames) | Align a limited track with other tracks | Read the actual delay in frames for compensation. |
| [`portable_dsp_c_sample_peak_limiter_drain`](#portable_dsp_c_sample_peak_limiter_drain) | Finish a lookahead export | Retrieves pending interleaved audio and the number of frames written. |
| [`portable_dsp_c_sample_peak_limiter_drain_planar`](#portable_dsp_c_sample_peak_limiter_drain_planar) | Keep the end of each channel | Writes pending frames to separate channel buffers and reports their count. |

<a id="dsp-sine_voice_create"></a>
### Sine instruments

| C function | When to use | What you get |
|---|---|---|
| [`portable_dsp_c_sine_voice_create`](#portable_dsp_c_sine_voice_create) | Play a single-note melody · setup | Prepares a single sine voice for repeated blocks. |
| [`portable_dsp_c_sine_voice_render`](#portable_dsp_c_sine_voice_render) | Play a single-note melody · interleaved | Writes a sine wave following note events. Overwrites the output buffer. |
| [`portable_dsp_c_sine_voice_render_planar`](#portable_dsp_c_sine_voice_render_planar) | Play a single-note melody · separate channels | Writes a sine wave following note events. Each channel has its own output buffer. |
| [`portable_dsp_c_sine_voice_reset`](#portable_dsp_c_sine_voice_reset) | Restart the single sine voice after a seek | Clears previous state so the next passage starts fresh. |
| [`portable_dsp_c_sine_voice_destroy`](#portable_dsp_c_sine_voice_destroy) | Finish using the single sine voice | Frees its resources. The handle is no longer valid. |
| [`portable_dsp_c_sine_voice_pool_create`](#portable_dsp_c_sine_voice_pool_create) | Play chords · setup | Prepares a sine voice pool for repeated blocks. |
| [`portable_dsp_c_sine_voice_pool_render`](#portable_dsp_c_sine_voice_pool_render) | Play chords · interleaved | Mixes simultaneous sine voices within the prepared voice limit. Overwrites the output buffer. |
| [`portable_dsp_c_sine_voice_pool_render_planar`](#portable_dsp_c_sine_voice_pool_render_planar) | Play chords · separate channels | Mixes simultaneous sine voices within the prepared voice limit. Each channel has its own output buffer. |
| [`portable_dsp_c_sine_voice_pool_reset`](#portable_dsp_c_sine_voice_pool_reset) | Restart the sine voice pool after a seek | Clears previous state so the next passage starts fresh. |
| [`portable_dsp_c_sine_voice_pool_destroy`](#portable_dsp_c_sine_voice_pool_destroy) | Finish using the sine voice pool | Frees its resources. The handle is no longer valid. |

## HPSS

[`ostf_hpss.h`](../source-separation/include/ostf_hpss.h) · [C example](../source-separation/examples/installed-c/main.c)

Offline only. Provide three separate interleaved buffers of frames × channels floats. Input must be finite and within [−1, 1]. For block processing, discard partial output on error even when written_frames is positive.

| C function | When to use | What you get |
|---|---|---|
| [`ostf_hpss_v1`](#ostf_hpss_v1) | Separate a short recording in memory | Get harmonic and percussive buffers with the same frame count as the input. |
| [`ostf_separation_method_v1`](#ostf_separation_method_v1) | List separation methods | Read one method name per index until NULL. |
| [`ostf_separation_role_v1`](#ostf_separation_role_v1) | Label the output tracks of a method | Get the role name or NULL for an unknown method or output. |
| [`ostf_hpss_blocks_v1`](#ostf_hpss_blocks_v1) | Split a long recording in blocks | Callbacks receive both components together. The counter tracks accepted frames. |

## Separation

[`ostf_separation.h`](../source-separation/include/ostf_separation.h) · [C example](../source-separation/examples/installed-c/pitch.c)

Query each capability from index zero until NULL. Metadata belongs to the library. Harmonic and percussive components do not identify individual instruments. For pitch guidance, keep the guide unchanged during the call. Outside the spans the target is silent and the residual retains the input.

| C function | When to use | What you get |
|---|---|---|
| [`ostf_separation_query_v1`](#ostf_separation_query_v1) | Choose a method for a required output | Inspect method version, model metadata and output roles for that capability. |
| [`ostf_separation_run_v1`](#ostf_separation_run_v1) | Separate a selected clip offline | Receive synchronized outputs by role. Keep them only when status is zero. |
| [`ostf_separation_run_pitch_v1`](#ostf_separation_run_pitch_v1) | Follow a melody using known note frequencies | Get a pitch-guided signal and residual aligned to the input. |

<a id="c-abi"></a>
## C signatures

Choose a task to see the C signatures. Each function links to its declaration. Use the matching header for types, calling conventions and status codes. This index covers the development tree. Check the symbols in your installed build. Machine-assisted text.

### `ostf_package_c_abi_version`

Load the project reader — Get its ABI number to compare with the header.

```c
OSTF_PACKAGE_C_API uint32_t OSTF_PACKAGE_C_CALL ostf_package_c_abi_version(void);
```

[`package_c.h L58`](../cpp/include/ostf/package_c.h#L58) · [↑ OSTFP](#ostfp)

### `ostf_package_status_code_v1`

Log a numeric status — Get a diagnostic name owned by the library.

```c
OSTF_PACKAGE_C_API const char* OSTF_PACKAGE_C_CALL ostf_package_status_code_v1(int32_t status);
```

[`package_c.h L61`](../cpp/include/ostf/package_c.h#L61) · [↑ OSTFP](#ostfp)

### `ostf_package_check_archive_sha256_v1`

Check a reviewed file before accessing assets — A changed archive returns OSTF_PACKAGE_C_STALE_ARTIFACT without opening the ZIP.

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_check_archive_sha256_v1(
    const uint8_t* archive, uint64_t archive_size, uint64_t max_archive_bytes,
    const char* expected_sha256, uint64_t expected_size);
```

[`package_c.h L69`](../cpp/include/ostf/package_c.h#L69) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_external_assets_v1`

Find missing recordings — A JSON report lists findings and unresolved optional asset IDs without opening URIs.

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_external_assets_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);
```

[`package_c.h L85`](../cpp/include/ostf/package_c.h#L85) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_opening_v1`

Decide which project operations to offer — Check readiness by operation and see a score summary when readable.

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, uint8_t* report, uint64_t report_capacity,
    uint64_t* report_size);
```

[`package_c.h L104`](../cpp/include/ostf/package_c.h#L104) · [↑ OSTFP](#ostfp)

### `ostf_package_preflight_reviewed_opening_v1`

Reopen the exact project that was reviewed — A digest mismatch blocks opening and records SDK.STALE_ARTIFACT in JSON.

```c
OSTF_PACKAGE_C_API int32_t OSTF_PACKAGE_C_CALL ostf_package_preflight_reviewed_opening_v1(
    const uint8_t* archive, uint64_t archive_size,
    const ostf_package_external_asset_v1* assets, uint64_t asset_count,
    const ostf_package_limits_v1* limits, const char* expected_sha256, uint64_t expected_size,
    uint8_t* report, uint64_t report_capacity, uint64_t* report_size);
```

[`package_c.h L115`](../cpp/include/ostf/package_c.h#L115) · [↑ OSTFP](#ostfp)

### `portable_dsp_c_abi_version`

Load the DSP library — Read the DSP ABI number before processing audio.

```c
PORTABLE_DSP_C_API uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void);
```

[`c_api.h L41`](../portable-dsp/include/portable_dsp/c_api.h#L41) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_capability_id`

Enable only available effects — Each index gives a feature ID. NULL ends the list.

```c
PORTABLE_DSP_C_API const char* PORTABLE_DSP_C_CALL portable_dsp_c_capability_id(size_t index);
```

[`c_api.h L64`](../portable-dsp/include/portable_dsp/c_api.h#L64) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_pitch_render`

Retune a short monophonic phrase offline — The pitch curve produces mono PCM16 with the original frame count.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_pitch_render(
    const portable_dsp_c_pitch_plan* plan, const int16_t* source, size_t frames,
    int16_t* destination, size_t capacity);
```

[`c_api.h L100`](../portable-dsp/include/portable_dsp/c_api.h#L100) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_reverb_inspect`

Size a buffer before adding reverb — Read output length, tail and latency in frames before rendering.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_inspect(
    const char* text, size_t bytes, portable_dsp_c_reverb_info* result);
```

[`c_api.h L122`](../portable-dsp/include/portable_dsp/c_api.h#L122) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_reverb_render`

Add room ambience offline — Writes interleaved 48 kHz stereo with the selected reverb.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_render(
    const char* text, size_t bytes, const portable_dsp_c_reverb_input* source,
    const portable_dsp_c_reverb_input* key, float* stereo, size_t capacity);
```

[`c_api.h L128`](../portable-dsp/include/portable_dsp/c_api.h#L128) · [↑ Portable DSP](#dsp-abi_version)

### `portable_dsp_c_process_gain`

Change the whole clip by a fixed factor — Multiplies samples in place. A gain of 0.5 halves amplitude.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(
    float* samples, size_t sample_count, float linear_gain);
```

[`c_api.h L136`](../portable-dsp/include/portable_dsp/c_api.h#L136) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_create`

Fade a clip · setup — Prepares a gain smoother for repeated blocks.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_create(
    size_t max_block_frames, size_t channels, size_t max_events, float initial_gain,
    portable_dsp_c_gain_smoother** result);
```

[`c_api.h L154`](../portable-dsp/include/portable_dsp/c_api.h#L154) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_process`

Fade a clip · interleaved — Ramps the gain at event positions. Updates the input buffer in place.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process(
    portable_dsp_c_gain_smoother* smoother, float* interleaved, size_t frames, size_t sample_count,
    const portable_dsp_c_gain_event* events, size_t event_count);
```

[`c_api.h L166`](../portable-dsp/include/portable_dsp/c_api.h#L166) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_process_planar`

Fade a clip · separate channels — Ramps the gain at event positions. Each channel has its own output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process_planar(
    portable_dsp_c_gain_smoother* smoother, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const portable_dsp_c_gain_event* events, size_t event_count);
```

[`c_api.h L176`](../portable-dsp/include/portable_dsp/c_api.h#L176) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_reset`

Interrupt a fade — The next frame starts at the supplied gain.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_reset(
    portable_dsp_c_gain_smoother* smoother, float linear_gain);
```

[`c_api.h L182`](../portable-dsp/include/portable_dsp/c_api.h#L182) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_gain_smoother_destroy`

Finish using the gain smoother — Frees its resources. The handle is no longer valid.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_destroy(
    portable_dsp_c_gain_smoother* smoother);
```

[`c_api.h L184`](../portable-dsp/include/portable_dsp/c_api.h#L184) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_process_hard_clip`

Give drums a hard distortion — Cuts the driven signal at the ceiling and blends it with the dry signal.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_hard_clip(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);
```

[`c_api.h L191`](../portable-dsp/include/portable_dsp/c_api.h#L191) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_process_tanh_saturation`

Soften peaks with saturation — A tanh curve rounds peaks before blending with dry audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_tanh_saturation(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);
```

[`c_api.h L197`](../portable-dsp/include/portable_dsp/c_api.h#L197) · [↑ Portable DSP](#dsp-process_gain)

### `portable_dsp_c_delay_create`

Shift audio by a fixed interval · setup — Prepares a delay for repeated blocks.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t delay_frames, portable_dsp_c_delay** result);
```

[`c_api.h L207`](../portable-dsp/include/portable_dsp/c_api.h#L207) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_process`

Shift audio by a fixed interval · interleaved — Delays each channel by the configured frame count. Updates the input buffer in place.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process(
    portable_dsp_c_delay* delay, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L214`](../portable-dsp/include/portable_dsp/c_api.h#L214) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_process_planar`

Shift audio by a fixed interval · separate channels — Delays each channel by the configured frame count. Each channel has its own output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process_planar(
    portable_dsp_c_delay* delay, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L224`](../portable-dsp/include/portable_dsp/c_api.h#L224) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_reset`

Restart the delay after a seek — Clears previous state so the next passage starts fresh.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_reset(portable_dsp_c_delay* delay);
```

[`c_api.h L229`](../portable-dsp/include/portable_dsp/c_api.h#L229) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_delay_destroy`

Finish using the delay — Frees its resources. The handle is no longer valid.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_delay_destroy(portable_dsp_c_delay* delay);
```

[`c_api.h L232`](../portable-dsp/include/portable_dsp/c_api.h#L232) · [↑ Portable DSP](#dsp-delay_create)

### `portable_dsp_c_low_pass_create`

Tame harsh treble · setup — Prepares a low-pass filter for repeated blocks.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    double cutoff_hz, portable_dsp_c_low_pass** result);
```

[`c_api.h L240`](../portable-dsp/include/portable_dsp/c_api.h#L240) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_process`

Tame harsh treble · interleaved — Attenuates frequencies above the cutoff. Updates the input buffer in place.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process(
    portable_dsp_c_low_pass* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L246`](../portable-dsp/include/portable_dsp/c_api.h#L246) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_process_planar`

Tame harsh treble · separate channels — Attenuates frequencies above the cutoff. Each channel has its own output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process_planar(
    portable_dsp_c_low_pass* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L251`](../portable-dsp/include/portable_dsp/c_api.h#L251) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_set_cutoff`

Change brightness during playback — The new cutoff applies next frame without clearing filter history.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_set_cutoff(
    portable_dsp_c_low_pass* filter, double cutoff_hz);
```

[`c_api.h L258`](../portable-dsp/include/portable_dsp/c_api.h#L258) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_reset`

Restart the low-pass filter after a seek — Clears previous state so the next passage starts fresh.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_reset(portable_dsp_c_low_pass* filter);
```

[`c_api.h L262`](../portable-dsp/include/portable_dsp/c_api.h#L262) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_low_pass_destroy`

Finish using the low-pass filter — Frees its resources. The handle is no longer valid.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_destroy(portable_dsp_c_low_pass* filter);
```

[`c_api.h L263`](../portable-dsp/include/portable_dsp/c_api.h#L263) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_first_order_high_pass`

Reduce low rumble — Get coefficients for biquad_create without changing audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_first_order_high_pass(
    double sample_rate_hz, double cutoff_hz, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L278`](../portable-dsp/include/portable_dsp/c_api.h#L278) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_peaking_eq`

Boost or cut a band around a chosen frequency — Get coefficients for biquad_create without changing audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_peaking_eq(
    double sample_rate_hz, double center_hz, double quality_factor, double gain_db,
    portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L283`](../portable-dsp/include/portable_dsp/c_api.h#L283) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_notch`

Suppress a narrow ringing tone — Get coefficients for biquad_create without changing audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_notch(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L289`](../portable-dsp/include/portable_dsp/c_api.h#L289) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_band_pass`

Isolate a frequency band — Get coefficients for biquad_create without changing audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_band_pass(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L294`](../portable-dsp/include/portable_dsp/c_api.h#L294) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_low_shelf`

Adjust the bass range as a whole — Get coefficients for biquad_create without changing audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_low_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L300`](../portable-dsp/include/portable_dsp/c_api.h#L300) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_design_high_shelf`

Adjust the treble range as a whole — Get coefficients for biquad_create without changing audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_high_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);
```

[`c_api.h L305`](../portable-dsp/include/portable_dsp/c_api.h#L305) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_create`

Apply designed EQ coefficients · setup — Prepares a biquad filter for repeated blocks.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_biquad_coefficients* coefficients, portable_dsp_c_biquad** result);
```

[`c_api.h L312`](../portable-dsp/include/portable_dsp/c_api.h#L312) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_process`

Apply designed EQ coefficients · interleaved — Filters each channel using the copied coefficients. Updates the input buffer in place.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process(
    portable_dsp_c_biquad* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L319`](../portable-dsp/include/portable_dsp/c_api.h#L319) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_process_planar`

Apply designed EQ coefficients · separate channels — Filters each channel using the copied coefficients. Each channel has its own output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process_planar(
    portable_dsp_c_biquad* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L323`](../portable-dsp/include/portable_dsp/c_api.h#L323) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_reset`

Restart the biquad filter after a seek — Clears previous state so the next passage starts fresh.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_reset(portable_dsp_c_biquad* filter);
```

[`c_api.h L326`](../portable-dsp/include/portable_dsp/c_api.h#L326) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_biquad_destroy`

Finish using the biquad filter — Frees its resources. The handle is no longer valid.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_biquad_destroy(portable_dsp_c_biquad* filter);
```

[`c_api.h L327`](../portable-dsp/include/portable_dsp/c_api.h#L327) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_create`

Apply a finite impulse response · setup — Prepares a FIR filter for repeated blocks.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const double* coefficients, size_t tap_count, portable_dsp_c_fir** result);
```

[`c_api.h L335`](../portable-dsp/include/portable_dsp/c_api.h#L335) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_process`

Apply a finite impulse response · interleaved — Convolves each channel with the supplied taps. Updates the input buffer in place.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process(
    portable_dsp_c_fir* filter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L342`](../portable-dsp/include/portable_dsp/c_api.h#L342) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_process_planar`

Apply a finite impulse response · separate channels — Convolves each channel with the supplied taps. Each channel has its own output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process_planar(
    portable_dsp_c_fir* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L346`](../portable-dsp/include/portable_dsp/c_api.h#L346) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_reset`

Restart the FIR filter after a seek — Clears previous state so the next passage starts fresh.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_reset(portable_dsp_c_fir* filter);
```

[`c_api.h L349`](../portable-dsp/include/portable_dsp/c_api.h#L349) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_fir_destroy`

Finish using the FIR filter — Frees its resources. The handle is no longer valid.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_fir_destroy(portable_dsp_c_fir* filter);
```

[`c_api.h L350`](../portable-dsp/include/portable_dsp/c_api.h#L350) · [↑ Portable DSP](#dsp-low_pass_create)

### `portable_dsp_c_compressor_preflight`

Check memory before preparing compression — Reports scratch bytes or an invalid field without allocating a compressor.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_preflight(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t detector_channels,
    size_t max_events, size_t max_scratch_bytes, const portable_dsp_c_compressor_settings* settings,
    portable_dsp_c_compressor_preflight_result* result);
```

[`c_api.h L398`](../portable-dsp/include/portable_dsp/c_api.h#L398) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_create`

Even out a vocal take · setup — Prepares a compressor for repeated blocks.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);
```

[`c_api.h L405`](../portable-dsp/include/portable_dsp/c_api.h#L405) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_create_with_curve`

Automate compression within a block — Reserves room for up to max_events curve changes per block.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create_with_curve(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_events,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);
```

[`c_api.h L412`](../portable-dsp/include/portable_dsp/c_api.h#L412) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process`

Even out a vocal take · interleaved — Uses a common gain envelope to reduce loud passages. Updates the input buffer in place.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L419`](../portable-dsp/include/portable_dsp/c_api.h#L419) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_planar`

Even out a vocal take · separate channels — Uses a common gain envelope to reduce loud passages. Each channel has its own output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L429`](../portable-dsp/include/portable_dsp/c_api.h#L429) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain`

Duck bass when a kick hits — A separate detector signal controls gain on interleaved program audio.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count);
```

[`c_api.h L440`](../portable-dsp/include/portable_dsp/c_api.h#L440) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain_planar`

Duck a mix using separate channel buffers — The detector drives one gain envelope across program channels.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels);
```

[`c_api.h L449`](../portable-dsp/include/portable_dsp/c_api.h#L449) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_process_sidechain_curve_planar`

Time sidechain changes to beats — Curve events apply before their specified frames in the planar block.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_curve_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels,
    const portable_dsp_c_compressor_curve_event* events, size_t event_count);
```

[`c_api.h L461`](../portable-dsp/include/portable_dsp/c_api.h#L461) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_reset`

Start a new take — Clears the gain envelope and keeps the compression curve.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_reset(portable_dsp_c_compressor* compressor);
```

[`c_api.h L466`](../portable-dsp/include/portable_dsp/c_api.h#L466) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_compressor_destroy`

Finish using the compressor — Frees its resources. The handle is no longer valid.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_compressor_destroy(portable_dsp_c_compressor* compressor);
```

[`c_api.h L467`](../portable-dsp/include/portable_dsp/c_api.h#L467) · [↑ Portable DSP](#dsp-compressor_preflight)

### `portable_dsp_c_sample_peak_limiter_create`

Limit sample peaks · setup — Prepares a sample peak limiter with zero lookahead for repeated blocks.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, portable_dsp_c_sample_peak_limiter** result);
```

[`c_api.h L474`](../portable-dsp/include/portable_dsp/c_api.h#L474) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_process`

Limit sample peaks · interleaved — Reduces peaks with linked gain across channels. Updates the input buffer in place.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t frames, size_t sample_count);
```

[`c_api.h L481`](../portable-dsp/include/portable_dsp/c_api.h#L481) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_process_planar`

Limit sample peaks · separate channels — Reduces peaks with linked gain across channels. Each channel has its own output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process_planar(
    portable_dsp_c_sample_peak_limiter* limiter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
```

[`c_api.h L488`](../portable-dsp/include/portable_dsp/c_api.h#L488) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_reset`

Restart the sample peak limiter after a seek — Clears previous state so the next passage starts fresh.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_reset(
    portable_dsp_c_sample_peak_limiter* limiter);
```

[`c_api.h L491`](../portable-dsp/include/portable_dsp/c_api.h#L491) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_destroy`

Finish using the sample peak limiter — Frees its resources. The handle is no longer valid.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_destroy(
    portable_dsp_c_sample_peak_limiter* limiter);
```

[`c_api.h L493`](../portable-dsp/include/portable_dsp/c_api.h#L493) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_max_lookahead_frames`

Fit lookahead to a memory budget — Get the largest feasible frame count. Zero means no positive lookahead fits.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_history_bytes, size_t* result);
```

[`c_api.h L500`](../portable-dsp/include/portable_dsp/c_api.h#L500) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_create_lookahead`

Anticipate peaks before they reach the output — Prepares a limiter with the requested delay within the history budget.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create_lookahead(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, size_t lookahead_frames, size_t max_history_bytes,
    portable_dsp_c_sample_peak_limiter** result);
```

[`c_api.h L507`](../portable-dsp/include/portable_dsp/c_api.h#L507) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_latency_frames`

Align a limited track with other tracks — Read the actual delay in frames for compensation.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_latency_frames(
    const portable_dsp_c_sample_peak_limiter* limiter, size_t* result);
```

[`c_api.h L511`](../portable-dsp/include/portable_dsp/c_api.h#L511) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_drain`

Finish a lookahead export — Retrieves pending interleaved audio and the number of frames written.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t capacity_frames,
    size_t sample_count, size_t* written);
```

[`c_api.h L519`](../portable-dsp/include/portable_dsp/c_api.h#L519) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sample_peak_limiter_drain_planar`

Keep the end of each channel — Writes pending frames to separate channel buffers and reports their count.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain_planar(
    portable_dsp_c_sample_peak_limiter* limiter, float* const* outputs, size_t capacity_frames,
    size_t channel_count, size_t* written);
```

[`c_api.h L528`](../portable-dsp/include/portable_dsp/c_api.h#L528) · [↑ Portable DSP](#dsp-sample_peak_limiter_create)

### `portable_dsp_c_sine_voice_create`

Play a single-note melody · setup — Prepares a single sine voice for repeated blocks.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t attack_frames, size_t release_frames, size_t max_events, portable_dsp_c_sine_voice** result);
```

[`c_api.h L550`](../portable-dsp/include/portable_dsp/c_api.h#L550) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_render`

Play a single-note melody · interleaved — Writes a sine wave following note events. Overwrites the output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render(
    portable_dsp_c_sine_voice* voice, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L565`](../portable-dsp/include/portable_dsp/c_api.h#L565) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_render_planar`

Play a single-note melody · separate channels — Writes a sine wave following note events. Each channel has its own output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render_planar(
    portable_dsp_c_sine_voice* voice, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L574`](../portable-dsp/include/portable_dsp/c_api.h#L574) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_reset`

Restart the single sine voice after a seek — Clears previous state so the next passage starts fresh.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_reset(portable_dsp_c_sine_voice* voice);
```

[`c_api.h L577`](../portable-dsp/include/portable_dsp/c_api.h#L577) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_destroy`

Finish using the single sine voice — Frees its resources. The handle is no longer valid.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_destroy(portable_dsp_c_sine_voice* voice);
```

[`c_api.h L578`](../portable-dsp/include/portable_dsp/c_api.h#L578) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_create`

Play chords · setup — Prepares a sine voice pool for repeated blocks.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_sine_voice_pool_settings* settings, portable_dsp_c_sine_voice_pool** result);
```

[`c_api.h L593`](../portable-dsp/include/portable_dsp/c_api.h#L593) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_render`

Play chords · interleaved — Mixes simultaneous sine voices within the prepared voice limit. Overwrites the output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render(
    portable_dsp_c_sine_voice_pool* pool, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L601`](../portable-dsp/include/portable_dsp/c_api.h#L601) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_render_planar`

Play chords · separate channels — Mixes simultaneous sine voices within the prepared voice limit. Each channel has its own output buffer.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render_planar(
    portable_dsp_c_sine_voice_pool* pool, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
```

[`c_api.h L606`](../portable-dsp/include/portable_dsp/c_api.h#L606) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_reset`

Restart the sine voice pool after a seek — Clears previous state so the next passage starts fresh.

```c
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_reset(portable_dsp_c_sine_voice_pool* pool);
```

[`c_api.h L609`](../portable-dsp/include/portable_dsp/c_api.h#L609) · [↑ Portable DSP](#dsp-sine_voice_create)

### `portable_dsp_c_sine_voice_pool_destroy`

Finish using the sine voice pool — Frees its resources. The handle is no longer valid.

```c
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_destroy(portable_dsp_c_sine_voice_pool* pool);
```

[`c_api.h L610`](../portable-dsp/include/portable_dsp/c_api.h#L610) · [↑ Portable DSP](#dsp-sine_voice_create)

### `ostf_hpss_v1`

Separate a short recording in memory — Get harmonic and percussive buffers with the same frame count as the input.

```c
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

[`ostf_hpss.h L13`](../source-separation/include/ostf_hpss.h#L13) · [↑ HPSS](#hpss)

### `ostf_separation_method_v1`

List separation methods — Read one method name per index until NULL.

```c
const char *ostf_separation_method_v1(size_t index);
```

[`ostf_hpss.h L18`](../source-separation/include/ostf_hpss.h#L18) · [↑ HPSS](#hpss)

### `ostf_separation_role_v1`

Label the output tracks of a method — Get the role name or NULL for an unknown method or output.

```c
const char *ostf_separation_role_v1(const char *method, size_t output);
```

[`ostf_hpss.h L19`](../source-separation/include/ostf_hpss.h#L19) · [↑ HPSS](#hpss)

### `ostf_hpss_blocks_v1`

Split a long recording in blocks — Callbacks receive both components together. The counter tracks accepted frames.

```c
int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned sample_rate_hz,
                        size_t block_frames, void *user, ostf_hpss_read_v1 read_pcm,
                        ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel,
                        uint64_t *written_frames);
```

[`ostf_hpss.h L31`](../source-separation/include/ostf_hpss.h#L31) · [↑ HPSS](#hpss)

### `ostf_separation_query_v1`

Choose a method for a required output — Inspect method version, model metadata and output roles for that capability.

```c
const ostf_separation_info_v1 *ostf_separation_query_v1(const char *capability, size_t index);
```

[`ostf_separation.h L36`](../source-separation/include/ostf_separation.h#L36) · [↑ Separation](#separation)

### `ostf_separation_run_v1`

Separate a selected clip offline — Receive synchronized outputs by role. Keep them only when status is zero.

```c
int ostf_separation_run_v1(const char *capability, const char *method,
                           uint64_t input_start, uint64_t frames, unsigned channels,
                           unsigned sample_rate_hz, size_t block_frames, void *user,
                           ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                           ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

[`ostf_separation.h L57`](../source-separation/include/ostf_separation.h#L57) · [↑ Separation](#separation)

### `ostf_separation_run_pitch_v1`

Follow a melody using known note frequencies — Get a pitch-guided signal and residual aligned to the input.

```c
int ostf_separation_run_pitch_v1(const ostf_pitch_span_v1 *guide, size_t count,
                                 uint64_t input_start, uint64_t frames, unsigned channels,
                                 unsigned sample_rate_hz, size_t block_frames, void *user,
                                 ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                                 ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

[`ostf_separation.h L76`](../source-separation/include/ostf_separation.h#L76) · [↑ Separation](#separation)
