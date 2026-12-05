// SPDX-License-Identifier: MIT
#include <portable_dsp/c_api.h>
#include <portable_dsp/biquad.hpp>
#include <portable_dsp/compressor.hpp>
#include <portable_dsp/delay.hpp>
#include <portable_dsp/fir.hpp>
#include <portable_dsp/gain.hpp>
#include <portable_dsp/one_pole_low_pass.hpp>
#include <portable_dsp/sample_peak_limiter.hpp>

#include <limits>
#include <memory>
#include <new>

static_assert(sizeof(float) == 4 && std::numeric_limits<float>::is_iec559,
              "The Portable DSP C ABI requires IEEE 754 Float32.");

namespace {

template <typename Processor>
struct StreamHandle {
    Processor stream;
    size_t channels{};
    size_t max_block_frames{};
};

}  // namespace

struct portable_dsp_c_delay : StreamHandle<portable_dsp::Delay> {};
struct portable_dsp_c_low_pass : StreamHandle<portable_dsp::OnePoleLowPass> {};
struct portable_dsp_c_biquad : StreamHandle<portable_dsp::Biquad> {};
struct portable_dsp_c_fir : StreamHandle<portable_dsp::Fir> {};
struct portable_dsp_c_compressor : StreamHandle<portable_dsp::Compressor> {};
struct portable_dsp_c_sample_peak_limiter : StreamHandle<portable_dsp::SamplePeakLimiter> {};

uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void) {
    return PORTABLE_DSP_C_ABI_VERSION;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(float* samples, size_t sample_count,
                                                      float linear_gain) {
    return portable_dsp::process_gain(samples, sample_count, linear_gain)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

namespace {

template <typename Handle, typename... Settings>
int32_t prepare_stream(portable_dsp::ProcessSpec spec, Handle** result, Settings... settings) noexcept {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    try {
        auto handle = std::make_unique<Handle>();
        if (!handle->stream.prepare(spec, settings...)) {
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
        }
        handle->channels = spec.channels;
        handle->max_block_frames = spec.max_block_frames;
        *result = handle.release();
        return PORTABLE_DSP_C_OK;
    } catch (const std::bad_alloc&) {
        return PORTABLE_DSP_C_OUT_OF_MEMORY;
    } catch (...) {
        return PORTABLE_DSP_C_INTERNAL_ERROR;
    }
}

template <typename Handle>
int32_t process_stream(Handle* handle, float* interleaved, size_t frames, size_t sample_count,
                       int32_t failure_status = PORTABLE_DSP_C_INVALID_ARGUMENT) noexcept {
    if (handle == nullptr || frames > handle->max_block_frames ||
        (interleaved == nullptr && frames != 0) ||
        frames > std::numeric_limits<size_t>::max() / handle->channels ||
        sample_count != frames * handle->channels) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return handle->stream.process(interleaved, frames) ? PORTABLE_DSP_C_OK : failure_status;
}

template <typename Handle>
int32_t reset_stream(Handle* handle) noexcept {
    if (handle == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    handle->stream.reset();
    return PORTABLE_DSP_C_OK;
}

}  // namespace

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_create(double sample_rate_hz, size_t max_block_frames,
                                                       size_t channels, size_t delay_frames,
                                                       portable_dsp_c_delay** result) {
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, result, delay_frames);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process(portable_dsp_c_delay* delay, float* interleaved,
                                                        size_t frames, size_t sample_count) {
    return process_stream(delay, interleaved, frames, sample_count);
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

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_reset(portable_dsp_c_low_pass* filter) {
    return reset_stream(filter);
}

void PORTABLE_DSP_C_CALL portable_dsp_c_low_pass_destroy(portable_dsp_c_low_pass* filter) {
    delete filter;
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

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_fir_reset(portable_dsp_c_fir* filter) {
    return reset_stream(filter);
}

void PORTABLE_DSP_C_CALL portable_dsp_c_fir_destroy(portable_dsp_c_fir* filter) {
    delete filter;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_create(
    double sample_rate_hz, size_t max_block_frames, size_t channels,
    const portable_dsp_c_compressor_settings* settings, portable_dsp_c_compressor** result) {
    if (settings == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    const portable_dsp::CompressorSettings values{
        settings->threshold_db, settings->ratio, settings->knee_db,
        settings->attack_frames, settings->release_frames, settings->makeup_db,
    };
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, result, values);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_compressor_process(portable_dsp_c_compressor* compressor,
                                                             float* interleaved, size_t frames, size_t sample_count) {
    return process_stream(compressor, interleaved, frames, sample_count, PORTABLE_DSP_C_NUMERIC_ERROR);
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
    return process_stream(limiter, interleaved, frames, sample_count, PORTABLE_DSP_C_NUMERIC_ERROR);
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_reset(portable_dsp_c_sample_peak_limiter* limiter) {
    return reset_stream(limiter);
}

void PORTABLE_DSP_C_CALL portable_dsp_c_sample_peak_limiter_destroy(portable_dsp_c_sample_peak_limiter* limiter) {
    delete limiter;
}
