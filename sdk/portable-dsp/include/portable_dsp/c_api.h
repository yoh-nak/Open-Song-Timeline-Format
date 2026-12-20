/* SPDX-License-Identifier: MIT */
#ifndef PORTABLE_DSP_C_API_H
#define PORTABLE_DSP_C_API_H

#include <stddef.h>
#include <stdint.h>

#if defined(_WIN32)
#  if defined(PORTABLE_DSP_C_BUILDING_LIBRARY)
#    define PORTABLE_DSP_C_API __declspec(dllexport)
#  else
#    define PORTABLE_DSP_C_API __declspec(dllimport)
#  endif
#  define PORTABLE_DSP_C_CALL __cdecl
#else
#  if defined(__GNUC__) || defined(__clang__)
#    define PORTABLE_DSP_C_API __attribute__((visibility("default")))
#  else
#    define PORTABLE_DSP_C_API
#  endif
#  define PORTABLE_DSP_C_CALL
#endif

#ifdef __cplusplus
extern "C" {
#endif

/* Preview ABI. Check the loaded library against the header before processing. */
#define PORTABLE_DSP_C_ABI_VERSION UINT32_C(1)
#define PORTABLE_DSP_C_OK INT32_C(0)
#define PORTABLE_DSP_C_INVALID_ARGUMENT INT32_C(1)
#define PORTABLE_DSP_C_OUT_OF_MEMORY INT32_C(2)
#define PORTABLE_DSP_C_INTERNAL_ERROR INT32_C(3)
#define PORTABLE_DSP_C_NUMERIC_ERROR INT32_C(4)
#define PORTABLE_DSP_C_RESOURCE_LIMIT INT32_C(5)

/* Each stateful handle has one caller at a time. Finish all processing before
   resetting, changing settings, or destroying that handle. Separate handles
   can be used by separate threads with independent writable buffers. */

PORTABLE_DSP_C_API uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void);

/* Additive ABI 1 discovery. Enumerate from index zero until NULL. Each
   result is a stable, NUL-terminated ASCII ID owned by the library and valid
   until it unloads. Indices are enumeration positions, not persistent IDs.
   This call does not allocate or require a processor instance.

   Processor and layout IDs for the entry points below:
   gain, gain-ramp (interleaved), gain-ramp-planar, hard-clip,
   tanh-saturation, delay, delay-planar, low-pass, low-pass-planar, low-pass-retune, biquad,
   biquad-planar, fir, fir-planar, compressor, compressor-planar,
   compressor-sidechain, compressor-sidechain-planar, compressor-sidechain-curve-planar,
   compressor-preflight,
   sample-peak-limiter, sample-peak-limiter-planar,
   sample-peak-limiter-lookahead (includes drain),
   sample-peak-limiter-lookahead-planar (includes planar drain),
   sample-peak-limiter-lookahead-budget,
   sine-voice, sine-voice-planar, sine-voice-pool, sine-voice-pool-planar.
   Biquad designer IDs: biquad-design-first-order-high-pass,
   biquad-design-peaking-eq, biquad-design-notch, biquad-design-band-pass,
   biquad-design-low-shelf, biquad-design-high-shelf.
   Optional event IDs for the sine renderers: sine-note-choke,
   sine-note-gain, sine-note-frequency. Offline: offline-reverb-v1, offline-pitch-v1. */
PORTABLE_DSP_C_API const char* PORTABLE_DSP_C_CALL portable_dsp_c_capability_id(size_t index);

/* offline-pitch-v1. Offline only. All frame positions are absolute, zero-based
   source frames. A span excludes end_frame; omit unvoiced and unknown regions.
   The host verifies source identity and supplies a monophonic selection. */
typedef struct portable_dsp_c_pitch_cent {
    uint32_t frame;
    int32_t cents;
} portable_dsp_c_pitch_cent;

typedef struct portable_dsp_c_pitch_hz {
    uint32_t frame;
    double hz;
} portable_dsp_c_pitch_hz;

typedef struct portable_dsp_c_pitch_span {
    uint32_t first_frame, end_frame;
    const portable_dsp_c_pitch_hz* contour;
    size_t contour_count;
} portable_dsp_c_pitch_span;

typedef struct portable_dsp_c_pitch_plan {
    uint32_t rate_hz, first_frame;
    const portable_dsp_c_pitch_cent* curve;
    size_t curve_count;
    const portable_dsp_c_pitch_span* voiced;
    size_t voiced_count;
} portable_dsp_c_pitch_plan;

/* Mono signed PCM16, 16000..48000 Hz, at most two seconds. Curve: 2..256
   strictly increasing points from first_frame to first_frame+frames, +/-600
   integer cents. Supply 1..40 ordered, disjoint spans, each at least
   4*ceil(rate_hz/80) frames, with strictly increasing in-span measurements
   (80..1000 Hz). Pointers remain caller-owned for this call. Capacity counts
   samples, not bytes. Exact in-place operation is supported. On success writes
   frames samples with zero offset and tail. On failure writes nothing. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_pitch_render(
    const portable_dsp_c_pitch_plan* plan, const int16_t* source, size_t frames,
    int16_t* destination, size_t capacity);

/* offline-reverb-v1. No callbacks. Text is exact ASCII bytes without NUL.
   Inspect before allocating. Output is unclipped 48000 Hz interleaved L,R.
   All offsets and lengths except sample_count and capacity are in frames. */
#define PORTABLE_DSP_C_HALL UINT32_C(0)
#define PORTABLE_DSP_C_ROOM UINT32_C(1)
#define PORTABLE_DSP_C_PLATE UINT32_C(2)
typedef struct portable_dsp_c_reverb_info {
    uint64_t first_frame, frame_count;
    uint32_t space, reverse, keep_length, duck_wet, decay_cs, pre_ms, mix_permille;
    size_t output_frames, dry_offset_frames, tail_frames, latency_frames;
} portable_dsp_c_reverb_info;

typedef struct portable_dsp_c_reverb_input {
    const float* samples;
    size_t sample_count;
    uint32_t channels, rate_hz;
} portable_dsp_c_reverb_input;

PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_inspect(
    const char* text, size_t bytes, portable_dsp_c_reverb_info* result);

/* Full synchronized mono or interleaved stereo buffers. Key is required
   exactly when duck_wet=1. Provide at least 2*output_frames floats, separate
   from the inputs. Both functions preserve the destination on failure. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_reverb_render(
    const char* text, size_t bytes, const portable_dsp_c_reverb_input* source,
    const portable_dsp_c_reverb_input* key, float* stereo, size_t capacity);

/* Scale sample_count caller-owned Float32 samples in place. A zero count
   permits a null pointer. A null nonempty buffer or a non-finite gain returns
   INVALID_ARGUMENT before writing. Supply finite samples and a gain that
   keeps the output finite. The function does not allocate or clip. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(
    float* samples, size_t sample_count, float linear_gain);

/* One smoother owns the gain state of one interleaved stream. Serialize
   all calls per handle. Applications loading ABI 1 dynamically can check
   for the smoother symbols before using this optional interface. */
typedef struct portable_dsp_c_gain_smoother portable_dsp_c_gain_smoother;

typedef struct portable_dsp_c_gain_event {
    size_t frame_offset;
    float linear_gain;
    size_t ramp_frames;
} portable_dsp_c_gain_event;

/* Allocate a smoother and its event scratch space off the audio callback.
   Block width and channel count must be positive. max_events may be zero
   and must be at most max_block_frames. initial_gain must be finite.
   On failure, leave result untouched. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_create(
    size_t max_block_frames, size_t channels, size_t max_events, float initial_gain,
    portable_dsp_c_gain_smoother** result);

/* Process interleaved Float32 samples in place without allocation.
   sample_count equals frames * channels. Event offsets strictly increase
   within [0, frames). A zero-length ramp applies the target immediately.
   Otherwise the event frame takes the first step and the last ramp frame
   applies the target. Incomplete ramps continue into the next block.
   Empty blocks accept no events, permit a null buffer and keep state.
   Invalid calls preserve audio and ramp state. Supply finite samples and
   gains that keep output finite. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process(
    portable_dsp_c_gain_smoother* smoother, float* interleaved, size_t frames, size_t sample_count,
    const portable_dsp_c_gain_event* events, size_t event_count);

/* Apply the same events to one input and output buffer per channel.
   channel_count must match creation, and each buffer holds frames Float32
   samples. A channel may use its exact input as output. Other overlap
   between input and output, and between outputs, is invalid. Keep pointer
   arrays separate from sample buffers. Empty blocks may use null arrays.
   Invalid routes preserve audio and ramp state. No allocation occurs. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process_planar(
    portable_dsp_c_gain_smoother* smoother, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const portable_dsp_c_gain_event* events, size_t event_count);

/* Cancel the ramp and set the gain for the next frame. Invalid gain leaves
   the state untouched. Destroy off the audio callback; null is allowed. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_reset(
    portable_dsp_c_gain_smoother* smoother, float linear_gain);
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_destroy(
    portable_dsp_c_gain_smoother* smoother);

/* Hard-clip the driven wet path to +/-ceiling and blend it with the dry path.
   The buffer holds sample_count Float32 samples. Drive is 0..64, ceiling is
   in (0, 16], and mix is 0..1. A zero count permits NULL. Invalid arguments
   or non-finite samples return INVALID_ARGUMENT before writing. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_hard_clip(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);

/* Apply ceiling * tanh(drive * input / ceiling) to the wet signal and
   blend it with the dry input. Uses the hard-clip buffer, settings and
   rejection contract. This stateless function does not allocate. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_tanh_saturation(
    float* samples, size_t sample_count, float drive, float ceiling, float mix);

/* One handle owns one delay history across both layouts. Serialize all calls
   for a handle. */
typedef struct portable_dsp_c_delay portable_dsp_c_delay;

/* Allocate a prepared delay off the audio callback. The sample rate must be
   finite and positive, and all three counts must be positive. On success,
   write a new handle to result. On failure, leave result untouched. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t delay_frames, portable_dsp_c_delay** result);

/* Process frames in place without allocating. sample_count must equal
   frames * channels. Empty blocks allow a null buffer. Invalid calls
   leave audio and history untouched. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process(
    portable_dsp_c_delay* delay, float* interleaved, size_t frames, size_t sample_count);

/* Additive ABI 1. Process the same delay history with one input and output
   plane per prepared channel, each holding at least frames samples. A channel
   may write in place by using the same plane for its input and output. Other
   output overlaps are invalid and leave audio and history untouched. Keep
   pointer arrays separate from the audio. With zero frames, the arrays may
   be NULL, but the channel count must still match preparation. This call
   does not allocate. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process_planar(
    portable_dsp_c_delay* delay, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);

/* Clear history while keeping the configuration. Call off the callback. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_reset(portable_dsp_c_delay* delay);

/* Free the handle off the audio callback. A null handle is valid here. */
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_delay_destroy(portable_dsp_c_delay* delay);

/* One low-pass handle owns one stream. Serialize calls per handle. */
typedef struct portable_dsp_c_low_pass portable_dsp_c_low_pass;

/* Prepare a low-pass off the audio callback. The cutoff is in hertz and
   must be positive and below half the sample rate. Creation uses the
   same status and result-pointer rules as delay creation. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    double cutoff_hz, portable_dsp_c_low_pass** result);

/* Apply the filter in place. Block validation and empty blocks follow
   the delay process contract. Supply finite Float32 samples. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process(
    portable_dsp_c_low_pass* filter, float* interleaved, size_t frames, size_t sample_count);

/* Additive ABI 1 planar processing uses the delay's buffer rules and the
   same filter history as interleaved processing. Supply finite samples. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process_planar(
    portable_dsp_c_low_pass* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);

/* Additive ABI 1 entry point. Between processing calls, change the cutoff
   at the next frame without allocating or clearing channel history.
   A null handle or cutoff outside (0, sample rate / 2) is INVALID_ARGUMENT. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_set_cutoff(
    portable_dsp_c_low_pass* filter, double cutoff_hz);

/* Clear or release the history outside the audio callback. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_reset(portable_dsp_c_low_pass* filter);
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_destroy(portable_dsp_c_low_pass* filter);

/* Fixed real coefficients for a normalized denominator with a0 = 1. */
typedef struct portable_dsp_c_biquad_coefficients {
    double b0;
    double b1;
    double b2;
    double a1;
    double a2;
} portable_dsp_c_biquad_coefficients;

/* Design a first-order high-pass for this sample rate and its -3 dB cutoff.
   Pass these coefficients to biquad_create with the same sample rate.
   Invalid frequencies, a numerically unstable design, or a null result
   return INVALID_ARGUMENT. On failure a provided record is unchanged. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_first_order_high_pass(
    double sample_rate_hz, double cutoff_hz, portable_dsp_c_biquad_coefficients* result);

/* Design a bell EQ with Audio EQ Cookbook peaking Q and a signed center gain in dB.
   Prepare the biquad at the same sample rate. Invalid settings preserve result. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_peaking_eq(
    double sample_rate_hz, double center_hz, double quality_factor, double gain_db,
    portable_dsp_c_biquad_coefficients* result);

/* Design a notch at center_hz using a positive Q. Prepare the biquad at the
   same sample rate. Invalid settings preserve result. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_notch(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);

/* Design a band-pass at center_hz with unity center gain and positive Q.
   Prepare the biquad at the same sample rate. Invalid settings preserve result. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_band_pass(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result);

/* Design a monotonic low shelf at center_hz with gain_db at DC and unity at
   Nyquist. Prepare the biquad at the same sample rate. Invalid settings
   preserve result. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_low_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);

/* Design a monotonic high shelf with unity at DC and gain_db at Nyquist.
   Prepare at the same sample rate. Invalid settings preserve result. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_high_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result);

typedef struct portable_dsp_c_biquad portable_dsp_c_biquad;

/* Copy the coefficients and prepare a stream off the audio callback.
   The creation status and result-pointer rules match delay creation. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_biquad_coefficients* coefficients, portable_dsp_c_biquad** result);

/* Serialize calls per handle. Invalid layout returns INVALID_ARGUMENT.
   Non-finite input or an out-of-range result returns NUMERIC_ERROR without
   changing the samples or the history. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process(
    portable_dsp_c_biquad* filter, float* interleaved, size_t frames, size_t sample_count);
/* Additive ABI 1. The delay's planar buffer rules and the biquad's numerical
   status rules apply. Both layouts share the same histories. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process_planar(
    portable_dsp_c_biquad* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_reset(portable_dsp_c_biquad* filter);
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_biquad_destroy(portable_dsp_c_biquad* filter);

/* One FIR handle owns a kernel and independent channel histories.
   Serialize calls per handle. */
typedef struct portable_dsp_c_fir portable_dsp_c_fir;

/* Copy tap_count finite coefficients in order of increasing sample delay.
   Prepare off the audio callback. On failure, leave result untouched. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const double* coefficients, size_t tap_count, portable_dsp_c_fir** result);

/* Apply the kernel to interleaved Float32 in place. Empty blocks may have
   null buffers. Layout and numerical errors follow the biquad status rules
   and preserve both the supplied samples and the prepared history. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process(
    portable_dsp_c_fir* filter, float* interleaved, size_t frames, size_t sample_count);
/* Additive ABI 1. The planar biquad's buffer and status rules also apply
   to FIR. Both layouts share the same channel histories. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process_planar(
    portable_dsp_c_fir* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_reset(portable_dsp_c_fir* filter);
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_fir_destroy(portable_dsp_c_fir* filter);

typedef struct portable_dsp_c_compressor portable_dsp_c_compressor;

typedef struct portable_dsp_c_compressor_settings {
    double threshold_db;
    double ratio;
    double knee_db;
    size_t attack_frames;
    size_t release_frames;
    double makeup_db;
} portable_dsp_c_compressor_settings;

typedef struct portable_dsp_c_compressor_curve_event {
    size_t frame_offset;
    double threshold_db;
    double ratio;
} portable_dsp_c_compressor_curve_event;

/* Diagnostic fields reported by compressor_preflight. The report uses a
   fixed-width integer so its representation does not depend on enum size. */
enum portable_dsp_c_compressor_preflight_field {
    PORTABLE_DSP_C_COMPRESSOR_FIELD_NONE = 0,
    PORTABLE_DSP_C_COMPRESSOR_FIELD_SAMPLE_RATE = 1,
    PORTABLE_DSP_C_COMPRESSOR_FIELD_CHANNELS = 2,
    PORTABLE_DSP_C_COMPRESSOR_FIELD_BLOCK_FRAMES = 3,
    PORTABLE_DSP_C_COMPRESSOR_FIELD_SETTINGS = 4,
    PORTABLE_DSP_C_COMPRESSOR_FIELD_DETECTOR_CHANNELS = 5,
    PORTABLE_DSP_C_COMPRESSOR_FIELD_MAX_EVENTS = 6,
    PORTABLE_DSP_C_COMPRESSOR_FIELD_SCRATCH_LIMIT = 7
};

typedef struct portable_dsp_c_compressor_preflight_result {
    uint32_t field;
    size_t required_scratch_bytes;
} portable_dsp_c_compressor_preflight_result;

/* Additive ABI 1. Check a static compressor configuration without audio or
   a handle. A detector width of zero selects the program signal; 1 or 2
   selects a separate input. Curve events require a separate planar input.

   The scratch budget covers the output sample array and reserved curve event
   array, apart from handle and allocator overhead. A budget failure returns
   RESOURCE_LIMIT and reports the required bytes, or zero if the sum cannot
   be represented in size_t. Invalid configuration returns
   INVALID_ARGUMENT with its field and zero required bytes. A result pointer
   is required. Success does not reserve memory or validate audio buffers,
   event contents or callback deadlines. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_preflight(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t detector_channels,
    size_t max_events, size_t max_scratch_bytes, const portable_dsp_c_compressor_settings* settings,
    portable_dsp_c_compressor_preflight_result* result);

/* Prepare a linked compressor and copy its static settings.
   Prepare off the audio callback. On failure, leave result untouched. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);

/* Additive ABI 1. Reserve storage for up to max_events per block off the
   audio callback. max_events must not exceed max_block_frames. Zero reserves
   no event storage. Uses the same settings and result-pointer rules as create. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create_with_curve(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_events,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result);

/* Serialize calls per handle. Process interleaved Float32 in place with one
   shared gain per frame. A null buffer is valid for an empty block.
   Layout and numerical failures preserve both samples and the envelope. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count);

/* Additive ABI 1. Each input and output plane holds frames Float32 samples.
   The channel count must match preparation. A channel's output may exactly
   match its own input. Other output overlaps are invalid. Keep the pointer
   arrays separate from sample storage. Empty blocks permit NULL arrays.
   The same linked envelope is used across layouts. Invalid routing returns
   INVALID_ARGUMENT and invalid samples or results return NUMERIC_ERROR.
   Both failures preserve output and envelope. Processing does not allocate. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);

/* Additive ABI 1. A separate read-only, mono or stereo detector drives one
   gain for every program channel. Both interleaved sample counts must equal
   frames times their respective channel counts, and the buffers must not
   overlap. Null buffers with zero sample counts are valid for an empty block.
   The envelope is shared across calls. Invalid routing or counts return
   INVALID_ARGUMENT; invalid samples or results return NUMERIC_ERROR.
   Both preserve the output and envelope. Processing does not allocate. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count);

/* Additive ABI 1. All program and detector planes hold frames Float32
   samples. Program routing follows compressor_process_planar. Detector
   planes may share read-only inputs and must be disjoint from all outputs.
   Keep pointer arrays separate from sample storage. Empty blocks permit null
   arrays. Channel counts, state and statuses follow the calls above. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels);

/* Additive ABI 1. Apply each event before its block-relative frame. Offsets
   must be strictly increasing and less than frames. Threshold is [-120, 24]
   dBFS and ratio is [1, 1000]. Null events require a zero count. The event
   buffer stays caller-owned and is read only during the call. The last
   successful curve carries across calls, including calls without events.
   Reset clears the envelope and preserves the curve. Routing or event errors
   return INVALID_ARGUMENT; invalid audio or results return NUMERIC_ERROR.
   Failure preserves output, envelope and curve. Processing does not allocate. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_curve_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels,
    const portable_dsp_c_compressor_curve_event* events, size_t event_count);

PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_reset(portable_dsp_c_compressor* compressor);
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_compressor_destroy(portable_dsp_c_compressor* compressor);

typedef struct portable_dsp_c_sample_peak_limiter portable_dsp_c_sample_peak_limiter;

/* Prepare a linked limiter with zero lookahead. ceiling_db ranges from
   -120 to 0 dBFS and release_frames from 0 to 16777216. Create off the audio
   callback. Creation uses the delay status and result-pointer rules. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, portable_dsp_c_sample_peak_limiter** result);

/* Serialize calls per handle. Process interleaved Float32 in place without
   allocation. Layout errors and non-finite input preserve samples and gain.
   A null buffer is allowed for an empty block. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t frames, size_t sample_count);

/* Additive ABI 1. The planar buffer rules match the compressor. Both
   layouts share the same limiter state and latency. Invalid routing or input
   after a successful drain returns INVALID_ARGUMENT. Non-finite input
   returns NUMERIC_ERROR. Rejected calls leave output and state unchanged. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process_planar(
    portable_dsp_c_sample_peak_limiter* limiter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count);
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_reset(
    portable_dsp_c_sample_peak_limiter* limiter);
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_destroy(
    portable_dsp_c_sample_peak_limiter* limiter);

/* Additive ABI 1. Query the largest usable positive lookahead for a stream
   and history budget without allocating a limiter. On OK, zero means the
   stream or budget cannot support positive lookahead. A NULL result
   returns INVALID_ARGUMENT. Discover sample-peak-limiter-lookahead-budget. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_history_bytes, size_t* result);

/* Additive ABI 1 symbols. Create off the audio callback. The positive
   lookahead is at most 16777216 frames; history storage must fit the byte
   budget. On failure, result is unchanged. Use the same process, reset
   and destroy functions as for a zero-lookahead handle. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create_lookahead(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, size_t lookahead_frames, size_t max_history_bytes,
    portable_dsp_c_sample_peak_limiter** result);
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_latency_frames(
    const portable_dsp_c_sample_peak_limiter* limiter, size_t* result);

/* Retrieve remaining interleaved Float32 output after the last input.
   sample_count equals capacity_frames * channels. The capacity may be zero
   to perform no work. With positive capacity, continue until written is zero.
   Frames beyond written and outputs on failure remain unchanged. After the
   drain writes any frames, processing nonempty input requires a reset. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t capacity_frames,
    size_t sample_count, size_t* written);

/* Additive ABI 1. Retrieve the same pending output into nonoverlapping
   Float32 planes with room for capacity_frames per prepared channel. Keep
   the pointer table and written counter separate from the planes. Zero
   capacity permits a NULL array. The interleaved drain lifecycle applies
   to both layouts. On failure, written, output and state are unchanged. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain_planar(
    portable_dsp_c_sample_peak_limiter* limiter, float* const* outputs, size_t capacity_frames,
    size_t channel_count, size_t* written);

typedef struct portable_dsp_c_sine_voice portable_dsp_c_sine_voice;
#define PORTABLE_DSP_C_SINE_NOTE_ON UINT32_C(0)
#define PORTABLE_DSP_C_SINE_NOTE_OFF UINT32_C(1)
#define PORTABLE_DSP_C_SINE_NOTE_CHOKE UINT32_C(2)
#define PORTABLE_DSP_C_SINE_NOTE_GAIN UINT32_C(3)
#define PORTABLE_DSP_C_SINE_NOTE_FREQUENCY UINT32_C(4)

typedef struct portable_dsp_c_sine_event {
    size_t frame_offset;
    uint32_t kind;
    uint32_t note_id;
    double frequency_hz;
    float linear_gain;
} portable_dsp_c_sine_event;

/* Additive ABI 1 instrument functions. Prepare off the audio callback.
   Ramps accept 0..16777216 frames and max_events accepts 0..65536.
   A failed call leaves result unchanged. Serialize calls on each handle. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    size_t attack_frames, size_t release_frames, size_t max_events, portable_dsp_c_sine_voice** result);

/* Overwrite interleaved Float32 with frames * channels samples. Events are
   sorted by frame offset and break ties in supplied order. Note-on frequency
   is in (0, Nyquist) with gain in [0, 1]. Note-off and note-choke require zero
   frequency and gain. A matching note-choke cuts the sound immediately.
   Note-gain requires zero frequency and gain in [0, 1]. It replaces the
   amplitude of the matching held note at that frame, preserving its phase.
   Note-frequency uses a frequency in (0, Nyquist) and zero gain. It retunes
   the matching held note while preserving oscillator phase and envelope.
   ABI 1 binaries that predate an event kind reject it as invalid input.
   Keep events separate from samples. A rejected call leaves the complete
   audio block and voice state unchanged. Rendering performs no allocation. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render(
    portable_dsp_c_sine_voice* voice, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);

/* Additive ABI 1. Render the same instrument state to one writable plane per
   prepared channel. Every plane has room for frames Float32 samples. Keep
   planes disjoint, including from the pointer table and events. With zero
   frames and no events, outputs may be NULL. Channel count must always match
   preparation. A rejected call preserves output and instrument state. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render_planar(
    portable_dsp_c_sine_voice* voice, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_reset(portable_dsp_c_sine_voice* voice);
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_destroy(portable_dsp_c_sine_voice* voice);

typedef struct portable_dsp_c_sine_voice_pool portable_dsp_c_sine_voice_pool;

typedef struct portable_dsp_c_sine_voice_pool_settings {
    size_t attack_frames;
    size_t release_frames;
    size_t max_voices;
    size_t max_events;
    size_t max_storage_bytes;
} portable_dsp_c_sine_voice_pool_settings;

/* Additive ABI 1 pool functions. Prepare off the callback. The storage
   budget includes the C event conversion buffer and the pool's element
   storage. A failed creation leaves result unchanged. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_sine_voice_pool_settings* settings, portable_dsp_c_sine_voice_pool** result);

/* Render with the same layout and event rules as the single voice. An
   event follows its note ID. A note-choke makes its slot available at that frame.
   When no voice is available, return
   PORTABLE_DSP_C_INVALID_ARGUMENT and preserve state and output. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render(
    portable_dsp_c_sine_voice_pool* pool, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
/* Same planar buffer contract as the single voice and the same capacity
   and event rules as the interleaved pool. Rendering does not allocate. */
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render_planar(
    portable_dsp_c_sine_voice_pool* pool, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count);
PORTABLE_DSP_C_API int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_reset(portable_dsp_c_sine_voice_pool* pool);
PORTABLE_DSP_C_API void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_destroy(portable_dsp_c_sine_voice_pool* pool);

#ifdef __cplusplus
}
#endif

#endif
