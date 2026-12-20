// SPDX-License-Identifier: MIT
#include <portable_dsp/c_api.h>
#include <portable_dsp/biquad.hpp>
#include <portable_dsp/compressor.hpp>
#include <portable_dsp/delay.hpp>
#include <portable_dsp/fir.hpp>
#include <portable_dsp/gain.hpp>
#include <portable_dsp/hard_clip.hpp>
#include <portable_dsp/one_pole_low_pass.hpp>
#include <portable_dsp/sample_peak_limiter.hpp>
#include <portable_dsp/sine_voice.hpp>
#include <portable_dsp/sine_voice_pool.hpp>
#include <portable_dsp/tanh_saturator.hpp>

#include "audio_block.hpp"
#include "compressor_curve.hpp"

#include <cstddef>
#include <limits>
#include <memory>
#include <new>
#include <vector>

static_assert(sizeof(float) == 4 && std::numeric_limits<float>::is_iec559,
              "The Portable DSP C ABI requires IEEE 754 Float32.");

namespace {

template <typename Processor>
struct StreamHandle {
    Processor stream;
    size_t channels{};
    size_t max_block_frames{};
};

struct GainStream {
    portable_dsp::GainSmoother smoother;
    std::vector<portable_dsp::GainRampEvent> events;

    bool prepare(float initial_gain, size_t max_events) {
        if (max_events > events.max_size() || !smoother.reset(initial_gain)) return false;
        events.resize(max_events);
        return true;
    }
};

template <typename Instrument>
struct SineStream {
    Instrument instrument;
    std::vector<portable_dsp::SineVoiceEvent> events;

    template <typename Settings>
    bool prepare(portable_dsp::ProcessSpec spec, Settings settings, size_t max_events) {
        if (max_events > 65536 || !instrument.prepare(spec, settings)) return false;
        events.resize(max_events);
        return true;
    }

    void reset() noexcept { instrument.reset(); }
};

}  // namespace

struct portable_dsp_c_gain_smoother : StreamHandle<GainStream> {};
struct portable_dsp_c_delay : StreamHandle<portable_dsp::Delay> {};
struct portable_dsp_c_low_pass : StreamHandle<portable_dsp::OnePoleLowPass> {};
struct portable_dsp_c_biquad : StreamHandle<portable_dsp::Biquad> {};
struct portable_dsp_c_fir : StreamHandle<portable_dsp::Fir> {};
struct portable_dsp_c_compressor : StreamHandle<portable_dsp::Compressor> {
    std::vector<portable_dsp::CompressorCurveEvent> events;
};
struct portable_dsp_c_sample_peak_limiter : StreamHandle<portable_dsp::SamplePeakLimiter> {
    bool draining{};
};
struct portable_dsp_c_sine_voice : StreamHandle<SineStream<portable_dsp::SineVoice>> {};
struct portable_dsp_c_sine_voice_pool : StreamHandle<SineStream<portable_dsp::SineVoicePool>> {};

uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void) {
    return PORTABLE_DSP_C_ABI_VERSION;
}

const char* PORTABLE_DSP_C_CALL portable_dsp_c_capability_id(size_t index) {
    static constexpr const char* ids[] = {
        "gain",
        "gain-ramp",
        "gain-ramp-planar",
        "hard-clip",
        "tanh-saturation",
        "delay",
        "delay-planar",
        "low-pass",
        "low-pass-planar",
        "biquad",
        "biquad-planar",
        "biquad-design-first-order-high-pass",
        "biquad-design-peaking-eq",
        "biquad-design-notch",
        "biquad-design-band-pass",
        "biquad-design-low-shelf",
        "biquad-design-high-shelf",
        "fir",
        "fir-planar",
        "compressor",
        "compressor-planar",
        "sample-peak-limiter",
        "sample-peak-limiter-planar",
        "sample-peak-limiter-lookahead",
        "sample-peak-limiter-lookahead-planar",
        "sine-voice",
        "sine-voice-planar",
        "sine-voice-pool",
        "sine-voice-pool-planar",
        "sine-note-choke",
        "sine-note-gain",
        "sine-note-frequency",
        "sample-peak-limiter-lookahead-budget",
        "compressor-sidechain",
        "compressor-sidechain-planar",
        "low-pass-retune",
        "compressor-sidechain-curve-planar",
        "compressor-preflight",
        "offline-reverb-v1",
        "offline-pitch-v1",
    };
    return index < sizeof ids / sizeof ids[0] ? ids[index] : nullptr;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(float* samples, size_t sample_count,
                                                      float linear_gain) {
    return portable_dsp::process_gain(samples, sample_count, linear_gain)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_hard_clip(
    float* samples, size_t sample_count, float drive, float ceiling, float mix) {
    return portable_dsp::process_hard_clip(samples, sample_count, {drive, ceiling, mix})
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_tanh_saturation(
    float* samples, size_t sample_count, float drive, float ceiling, float mix) {
    return portable_dsp::process_tanh_saturation(samples, sample_count, {drive, ceiling, mix})
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

namespace {

template <typename Handle, typename Prepare>
int32_t create_stream(size_t max_block_frames, size_t channels, Handle** result, Prepare prepare) noexcept {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    try {
        auto handle = std::make_unique<Handle>();
        if (!prepare(handle->stream)) {
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
        }
        handle->channels = channels;
        handle->max_block_frames = max_block_frames;
        *result = handle.release();
        return PORTABLE_DSP_C_OK;
    } catch (const std::bad_alloc&) {
        return PORTABLE_DSP_C_OUT_OF_MEMORY;
    } catch (...) {
        return PORTABLE_DSP_C_INTERNAL_ERROR;
    }
}

template <typename Handle, typename... Settings>
int32_t prepare_stream(portable_dsp::ProcessSpec spec, Handle** result, Settings... settings) noexcept {
    return create_stream(spec.max_block_frames, spec.channels, result,
                         [&](auto& stream) { return stream.prepare(spec, settings...); });
}

template <typename Handle>
bool valid_block(const Handle* handle, const float* interleaved, size_t frames, size_t sample_count) noexcept {
    return handle != nullptr && frames <= handle->max_block_frames &&
        (interleaved != nullptr || frames == 0) &&
        frames <= std::numeric_limits<size_t>::max() / handle->channels &&
        sample_count == frames * handle->channels;
}

template <typename Handle>
int32_t process_stream(Handle* handle, float* interleaved, size_t frames, size_t sample_count,
                       int32_t failure_status = PORTABLE_DSP_C_INVALID_ARGUMENT) noexcept {
    if (!valid_block(handle, interleaved, frames, sample_count)) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return handle->stream.process(interleaved, frames) ? PORTABLE_DSP_C_OK : failure_status;
}

template <typename Handle>
int32_t process_checked_planar_stream(Handle* handle, const float* const* inputs, float* const* outputs,
                                      size_t frames, size_t channel_count) noexcept {
    if (!handle || frames > handle->max_block_frames || channel_count != handle->channels) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    if (handle->stream.process_planar(inputs, outputs, frames, channel_count)) {
        return PORTABLE_DSP_C_OK;
    }
    // These processors validate routing before samples. Classify only failed blocks here.
    const portable_dsp::detail::PlanarBlock block{inputs, outputs, channel_count};
    return block.valid_routes(frames) ? PORTABLE_DSP_C_NUMERIC_ERROR : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

template <typename Handle>
int32_t reset_stream(Handle* handle) noexcept {
    if (handle == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    handle->stream.reset();
    return PORTABLE_DSP_C_OK;
}

bool copy_gain_events(GainStream& stream, const portable_dsp_c_gain_event* events, size_t count) noexcept {
    if (count > stream.events.size() || (count != 0 && events == nullptr)) {
        return false;
    }
    for (size_t index = 0; index < count; ++index) {
        stream.events[index] = {events[index].frame_offset, events[index].linear_gain, events[index].ramp_frames};
    }
    return true;
}

}  // namespace

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_create(
    size_t max_block_frames, size_t channels, size_t max_events, float initial_gain,
    portable_dsp_c_gain_smoother** result) {
    if (channels == 0 || max_block_frames == 0
        || max_block_frames > std::numeric_limits<size_t>::max() / channels || max_events > max_block_frames) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return create_stream(max_block_frames, channels, result,
                         [&](auto& stream) { return stream.prepare(initial_gain, max_events); });
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process(
    portable_dsp_c_gain_smoother* smoother, float* interleaved, size_t frames, size_t sample_count,
    const portable_dsp_c_gain_event* events, size_t event_count) {
    if (!valid_block(smoother, interleaved, frames, sample_count)
        || !copy_gain_events(smoother->stream, events, event_count)) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return smoother->stream.smoother.process(interleaved, frames, smoother->channels,
                                             smoother->stream.events.data(), event_count)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_process_planar(
    portable_dsp_c_gain_smoother* smoother, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const portable_dsp_c_gain_event* events, size_t event_count) {
    if (smoother == nullptr || frames > smoother->max_block_frames || channel_count != smoother->channels
        || !copy_gain_events(smoother->stream, events, event_count)) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return smoother->stream.smoother.process_planar(inputs, outputs, frames, channel_count,
                                                    smoother->stream.events.data(), event_count)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_reset(
    portable_dsp_c_gain_smoother* smoother, float linear_gain) {
    return smoother != nullptr && smoother->stream.smoother.reset(linear_gain)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

void PORTABLE_DSP_C_CALL portable_dsp_c_gain_smoother_destroy(portable_dsp_c_gain_smoother* smoother) {
    delete smoother;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_create(double sample_rate_hz, size_t max_block_frames,
                                                       size_t channels, size_t delay_frames,
                                                       portable_dsp_c_delay** result) {
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, result, delay_frames);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process(portable_dsp_c_delay* delay, float* interleaved,
                                                        size_t frames, size_t sample_count) {
    return process_stream(delay, interleaved, frames, sample_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process_planar(
    portable_dsp_c_delay* delay, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count) {
    return delay != nullptr && delay->stream.process_planar(inputs, outputs, frames, channel_count)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_reset(portable_dsp_c_delay* delay) {
    return reset_stream(delay);
}

void PORTABLE_DSP_C_CALL portable_dsp_c_delay_destroy(portable_dsp_c_delay* delay) {
    delete delay;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_create(double sample_rate_hz, size_t max_block_frames,
                                                          size_t channels, double cutoff_hz,
                                                          portable_dsp_c_low_pass** result) {
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, result, cutoff_hz);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process(portable_dsp_c_low_pass* filter, float* interleaved,
                                                           size_t frames, size_t sample_count) {
    return process_stream(filter, interleaved, frames, sample_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_process_planar(
    portable_dsp_c_low_pass* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count) {
    return filter != nullptr && filter->stream.process_planar(inputs, outputs, frames, channel_count)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_reset(portable_dsp_c_low_pass* filter) {
    return reset_stream(filter);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_set_cutoff(portable_dsp_c_low_pass* filter, double cutoff_hz) {
    return filter != nullptr && filter->stream.set_cutoff(cutoff_hz)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

void PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_destroy(portable_dsp_c_low_pass* filter) {
    delete filter;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_first_order_high_pass(
    double sample_rate_hz, double cutoff_hz, portable_dsp_c_biquad_coefficients* result) {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    const auto coefficients = portable_dsp::design_first_order_high_pass(sample_rate_hz, cutoff_hz);
    if (!coefficients) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    *result = {coefficients->b0, coefficients->b1, coefficients->b2, coefficients->a1, coefficients->a2};
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_peaking_eq(
    double sample_rate_hz, double center_hz, double quality_factor, double gain_db,
    portable_dsp_c_biquad_coefficients* result) {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    const auto coefficients = portable_dsp::design_peaking_eq(sample_rate_hz, center_hz, quality_factor, gain_db);
    if (!coefficients) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    *result = {coefficients->b0, coefficients->b1, coefficients->b2, coefficients->a1, coefficients->a2};
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_notch(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result) {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    const auto coefficients = portable_dsp::design_notch(sample_rate_hz, center_hz, quality_factor);
    if (!coefficients) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    *result = {coefficients->b0, coefficients->b1, coefficients->b2, coefficients->a1, coefficients->a2};
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_band_pass(
    double sample_rate_hz, double center_hz, double quality_factor, portable_dsp_c_biquad_coefficients* result) {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    const auto coefficients = portable_dsp::design_band_pass(sample_rate_hz, center_hz, quality_factor);
    if (!coefficients) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    *result = {coefficients->b0, coefficients->b1, coefficients->b2, coefficients->a1, coefficients->a2};
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_low_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result) {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    const auto coefficients = portable_dsp::design_low_shelf(sample_rate_hz, center_hz, gain_db);
    if (!coefficients) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    *result = {coefficients->b0, coefficients->b1, coefficients->b2, coefficients->a1, coefficients->a2};
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_design_high_shelf(
    double sample_rate_hz, double center_hz, double gain_db, portable_dsp_c_biquad_coefficients* result) {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    const auto coefficients = portable_dsp::design_high_shelf(sample_rate_hz, center_hz, gain_db);
    if (!coefficients) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    *result = {coefficients->b0, coefficients->b1, coefficients->b2, coefficients->a1, coefficients->a2};
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_biquad_coefficients* coefficients, portable_dsp_c_biquad** result) {
    if (coefficients == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    const portable_dsp::BiquadCoefficients values{
        coefficients->b0, coefficients->b1, coefficients->b2, coefficients->a1, coefficients->a2,
    };
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, result, values);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process(portable_dsp_c_biquad* filter, float* interleaved,
                                                         size_t frames, size_t sample_count) {
    return process_stream(filter, interleaved, frames, sample_count, PORTABLE_DSP_C_NUMERIC_ERROR);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_process_planar(
    portable_dsp_c_biquad* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count) {
    return process_checked_planar_stream(filter, inputs, outputs, frames, channel_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_biquad_reset(portable_dsp_c_biquad* filter) {
    return reset_stream(filter);
}

void PORTABLE_DSP_C_CALL portable_dsp_c_biquad_destroy(portable_dsp_c_biquad* filter) {
    delete filter;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const double* coefficients, size_t tap_count, portable_dsp_c_fir** result) {
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, result, coefficients, tap_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process(portable_dsp_c_fir* filter, float* interleaved,
                                                      size_t frames, size_t sample_count) {
    return process_stream(filter, interleaved, frames, sample_count, PORTABLE_DSP_C_NUMERIC_ERROR);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_process_planar(
    portable_dsp_c_fir* filter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count) {
    return process_checked_planar_stream(filter, inputs, outputs, frames, channel_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_reset(portable_dsp_c_fir* filter) {
    return reset_stream(filter);
}

void PORTABLE_DSP_C_CALL portable_dsp_c_fir_destroy(portable_dsp_c_fir* filter) {
    delete filter;
}

namespace {

portable_dsp::CompressorSettings compressor_settings(const portable_dsp_c_compressor_settings& settings) noexcept {
    return {settings.threshold_db, settings.ratio, settings.knee_db, settings.attack_frames,
            settings.release_frames, settings.makeup_db};
}

bool valid_compressor_event_capacity(size_t max_block_frames, size_t max_events, size_t capacity) noexcept {
    return max_events <= max_block_frames && max_events <= capacity;
}

}  // namespace

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_preflight(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t detector_channels,
    size_t max_events, size_t max_scratch_bytes, const portable_dsp_c_compressor_settings* settings,
    portable_dsp_c_compressor_preflight_result* result) {
    if (!result) return PORTABLE_DSP_C_INVALID_ARGUMENT;
    const auto invalid = [&](uint32_t field) {
        *result = {field, 0};
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    };
    if (!settings) return invalid(PORTABLE_DSP_C_COMPRESSOR_FIELD_SETTINGS);
    using Issue = portable_dsp::detail::CompressorPreparationIssue;
    // Limit each array to an addressable byte span without constructing an allocating debug vector.
    constexpr auto max_array_bytes = static_cast<size_t>(std::numeric_limits<std::ptrdiff_t>::max());
    const auto issue = portable_dsp::detail::compressor_preparation_issue(
        {sample_rate_hz, max_block_frames, channels}, compressor_settings(*settings), max_array_bytes / sizeof(float));
    switch (issue) {
        case Issue::sample_rate: return invalid(PORTABLE_DSP_C_COMPRESSOR_FIELD_SAMPLE_RATE);
        case Issue::channels: return invalid(PORTABLE_DSP_C_COMPRESSOR_FIELD_CHANNELS);
        case Issue::block_frames: return invalid(PORTABLE_DSP_C_COMPRESSOR_FIELD_BLOCK_FRAMES);
        case Issue::settings: return invalid(PORTABLE_DSP_C_COMPRESSOR_FIELD_SETTINGS);
        case Issue::none: break;
    }
    if (detector_channels && !portable_dsp::detail::valid_detector_channels(detector_channels))
        return invalid(PORTABLE_DSP_C_COMPRESSOR_FIELD_DETECTOR_CHANNELS);
    if ((max_events != 0 && detector_channels == 0) ||
        !valid_compressor_event_capacity(max_block_frames, max_events,
                                         max_array_bytes / sizeof(portable_dsp::CompressorCurveEvent)))
        return invalid(PORTABLE_DSP_C_COMPRESSOR_FIELD_MAX_EVENTS);

    const size_t output_bytes = max_block_frames * channels * sizeof(float);
    if (max_events > (std::numeric_limits<size_t>::max() - output_bytes) / sizeof(portable_dsp::CompressorCurveEvent)) {
        *result = {PORTABLE_DSP_C_COMPRESSOR_FIELD_SCRATCH_LIMIT, 0};
        return PORTABLE_DSP_C_RESOURCE_LIMIT;
    }
    const size_t scratch = output_bytes + max_events * sizeof(portable_dsp::CompressorCurveEvent);
    if (scratch > max_scratch_bytes) {
        *result = {PORTABLE_DSP_C_COMPRESSOR_FIELD_SCRATCH_LIMIT, scratch};
        return PORTABLE_DSP_C_RESOURCE_LIMIT;
    }
    *result = {PORTABLE_DSP_C_COMPRESSOR_FIELD_NONE, scratch};
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result) {
    if (settings == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, result, compressor_settings(*settings));
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create_with_curve(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_events,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result) {
    if (!result || !valid_compressor_event_capacity(max_block_frames, max_events,
                                                     std::vector<portable_dsp::CompressorCurveEvent>().max_size())) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    portable_dsp_c_compressor* prepared = nullptr;
    const auto status = portable_dsp_c_compressor_create(sample_rate_hz, max_block_frames, channels, settings, &prepared);
    if (status != PORTABLE_DSP_C_OK) {
        return status;
    }
    std::unique_ptr<portable_dsp_c_compressor> compressor(prepared);
    try {
        compressor->events.resize(max_events);
        *result = compressor.release();
        return PORTABLE_DSP_C_OK;
    } catch (const std::bad_alloc&) {
        return PORTABLE_DSP_C_OUT_OF_MEMORY;
    } catch (...) {
        return PORTABLE_DSP_C_INTERNAL_ERROR;
    }
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process(portable_dsp_c_compressor* compressor,
                                                             float* interleaved, size_t frames, size_t sample_count) {
    return process_stream(compressor, interleaved, frames, sample_count, PORTABLE_DSP_C_NUMERIC_ERROR);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count) {
    return process_checked_planar_stream(compressor, inputs, outputs, frames, channel_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count) {
    if (!valid_block(compressor, interleaved, frames, sample_count) ||
        !portable_dsp::detail::valid_detector_channels(detector_channels) ||
        frames > std::numeric_limits<size_t>::max() / detector_channels ||
        detector_sample_count != frames * detector_channels) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    if (compressor->stream.process_sidechain(interleaved, frames, detector, detector_channels)) {
        return PORTABLE_DSP_C_OK;
    }
    const portable_dsp::detail::InterleavedBlock block{interleaved, compressor->channels};
    return block.valid_detector(detector, detector_channels, frames)
        ? PORTABLE_DSP_C_NUMERIC_ERROR : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels) {
    return portable_dsp_c_compressor_process_sidechain_curve_planar(
        compressor, inputs, outputs, frames, channel_count, detector, detector_channels, nullptr, 0);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process_sidechain_curve_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels,
    const portable_dsp_c_compressor_curve_event* events, size_t event_count) {
    if (!compressor || frames > compressor->max_block_frames || channel_count != compressor->channels ||
        event_count > frames || event_count > compressor->events.size() || (event_count != 0 && !events)) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    for (size_t index = 0; index < event_count; ++index) {
        const auto& event = events[index];
        compressor->events[index] = {event.frame_offset, event.threshold_db, event.ratio};
    }
    const auto* curve = compressor->events.data();
    if (compressor->stream.process_sidechain_planar(inputs, outputs, frames, channel_count, detector, detector_channels,
                                                  curve, event_count)) {
        return PORTABLE_DSP_C_OK;
    }
    const portable_dsp::detail::PlanarBlock block{inputs, outputs, channel_count};
    return block.valid_detector(detector, detector_channels, frames) &&
           portable_dsp::detail::valid_compressor_curve(curve, event_count, frames)
        ? PORTABLE_DSP_C_NUMERIC_ERROR : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_reset(portable_dsp_c_compressor* compressor) {
    return reset_stream(compressor);
}

void PORTABLE_DSP_C_CALL portable_dsp_c_compressor_destroy(portable_dsp_c_compressor* compressor) {
    delete compressor;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, portable_dsp_c_sample_peak_limiter** result) {
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, result,
                          portable_dsp::SamplePeakLimiterSettings{ceiling_db, release_frames});
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t frames, size_t sample_count) {
    if (limiter != nullptr && limiter->draining && frames != 0) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return process_stream(limiter, interleaved, frames, sample_count, PORTABLE_DSP_C_NUMERIC_ERROR);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_process_planar(
    portable_dsp_c_sample_peak_limiter* limiter, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count) {
    if (limiter && limiter->draining && frames != 0) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return process_checked_planar_stream(limiter, inputs, outputs, frames, channel_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_reset(portable_dsp_c_sample_peak_limiter* limiter) {
    if (limiter == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    limiter->draining = false;
    return reset_stream(limiter);
}

void PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_destroy(portable_dsp_c_sample_peak_limiter* limiter) {
    delete limiter;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t max_history_bytes, size_t* result) {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    const portable_dsp::ProcessSpec spec{sample_rate_hz, max_block_frames, channels};
    *result = portable_dsp::SamplePeakLimiter::max_lookahead_frames(spec, max_history_bytes);
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_create_lookahead(
    double sample_rate_hz, size_t max_block_frames, size_t channels, double ceiling_db,
    size_t release_frames, size_t lookahead_frames, size_t max_history_bytes,
    portable_dsp_c_sample_peak_limiter** result) {
    const portable_dsp::ProcessSpec spec{sample_rate_hz, max_block_frames, channels};
    return create_stream(max_block_frames, channels, result, [&](auto& stream) {
        return stream.prepare_lookahead(spec, {ceiling_db, release_frames}, lookahead_frames, max_history_bytes);
    });
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_latency_frames(
    const portable_dsp_c_sample_peak_limiter* limiter, size_t* result) {
    if (limiter == nullptr || result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    *result = limiter->stream.latency_frames();
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain(
    portable_dsp_c_sample_peak_limiter* limiter, float* interleaved, size_t capacity_frames,
    size_t sample_count, size_t* written) {
    if (written == nullptr || !valid_block(limiter, interleaved, capacity_frames, sample_count) ||
        !limiter->stream.drain(interleaved, capacity_frames, *written)) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    limiter->draining = limiter->draining || *written != 0;
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_drain_planar(
    portable_dsp_c_sample_peak_limiter* limiter, float* const* outputs, size_t capacity_frames,
    size_t channel_count, size_t* written) {
    if (!limiter || !written || !limiter->stream.drain_planar(outputs, capacity_frames, channel_count, *written)) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    limiter->draining = limiter->draining || *written != 0;
    return PORTABLE_DSP_C_OK;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels, size_t attack_frames, size_t release_frames,
    size_t max_events, portable_dsp_c_sine_voice** result) {
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, result,
                          portable_dsp::SineVoiceSettings{attack_frames, release_frames}, max_events);
}

namespace {

bool copy_sine_events(std::vector<portable_dsp::SineVoiceEvent>& scratch,
                      const portable_dsp_c_sine_event* events, size_t event_count) noexcept {
    if (event_count > scratch.size() || (event_count != 0 && events == nullptr)) {
        return false;
    }
    for (size_t index = 0; index < event_count; ++index) {
        const auto& event = events[index];
        portable_dsp::SineVoiceEventKind kind;
        switch (event.kind) {
        case PORTABLE_DSP_C_SINE_NOTE_ON:
            kind = portable_dsp::SineVoiceEventKind::note_on;
            break;
        case PORTABLE_DSP_C_SINE_NOTE_OFF:
            kind = portable_dsp::SineVoiceEventKind::note_off;
            break;
        case PORTABLE_DSP_C_SINE_NOTE_CHOKE:
            kind = portable_dsp::SineVoiceEventKind::note_choke;
            break;
        case PORTABLE_DSP_C_SINE_NOTE_GAIN:
            kind = portable_dsp::SineVoiceEventKind::note_gain;
            break;
        case PORTABLE_DSP_C_SINE_NOTE_FREQUENCY:
            kind = portable_dsp::SineVoiceEventKind::note_frequency;
            break;
        default:
            return false;
        }
        scratch[index] = {event.frame_offset, kind, event.note_id, event.frequency_hz, event.linear_gain};
    }
    return true;
}

template <typename Handle>
int32_t render_sine_stream(Handle* handle, float* output, size_t frames, size_t sample_count,
                           const portable_dsp_c_sine_event* events, size_t event_count) noexcept {
    if (!valid_block(handle, output, frames, sample_count) ||
        !copy_sine_events(handle->stream.events, events, event_count)) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return handle->stream.instrument.process(output, frames, handle->stream.events.data(), event_count)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

template <typename Handle>
int32_t render_sine_planar(Handle* handle, float* const* outputs, size_t frames, size_t channel_count,
                           const portable_dsp_c_sine_event* events, size_t event_count) noexcept {
    if (!handle || frames > handle->max_block_frames || channel_count != handle->channels ||
        !copy_sine_events(handle->stream.events, events, event_count)) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return handle->stream.instrument.process_planar(outputs, frames, channel_count,
                                                     handle->stream.events.data(), event_count)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

}  // namespace

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render(
    portable_dsp_c_sine_voice* voice, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count) {
    return render_sine_stream(voice, output, frames, sample_count, events, event_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_render_planar(
    portable_dsp_c_sine_voice* voice, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count) {
    return render_sine_planar(voice, outputs, frames, channel_count, events, event_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_reset(portable_dsp_c_sine_voice* voice) {
    return reset_stream(voice);
}

void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_destroy(portable_dsp_c_sine_voice* voice) {
    delete voice;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_sine_voice_pool_settings* settings, portable_dsp_c_sine_voice_pool** result) {
    if (!settings || settings->max_events > settings->max_storage_bytes / sizeof(portable_dsp::SineVoiceEvent)) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    const auto pool_budget = settings->max_storage_bytes - settings->max_events * sizeof(portable_dsp::SineVoiceEvent);
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, result,
                          portable_dsp::SineVoicePoolSettings{{settings->attack_frames, settings->release_frames},
                              settings->max_voices, settings->max_events, pool_budget}, settings->max_events);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render(
    portable_dsp_c_sine_voice_pool* pool, float* output, size_t frames, size_t sample_count,
    const portable_dsp_c_sine_event* events, size_t event_count) {
    return render_sine_stream(pool, output, frames, sample_count, events, event_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_render_planar(
    portable_dsp_c_sine_voice_pool* pool, float* const* outputs, size_t frames, size_t channel_count,
    const portable_dsp_c_sine_event* events, size_t event_count) {
    return render_sine_planar(pool, outputs, frames, channel_count, events, event_count);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_reset(portable_dsp_c_sine_voice_pool* pool) {
    return reset_stream(pool);
}

void PORTABLE_DSP_C_CALL portable_dsp_c_sine_voice_pool_destroy(portable_dsp_c_sine_voice_pool* pool) {
    delete pool;
}
