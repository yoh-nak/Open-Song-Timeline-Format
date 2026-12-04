// SPDX-License-Identifier: MIT
#include <portable_dsp/c_api.h>
#include <portable_dsp/delay.hpp>
#include <portable_dsp/gain.hpp>
#include <portable_dsp/one_pole_low_pass.hpp>

#include <limits>
#include <memory>
#include <new>

static_assert(sizeof(float) == 4 && std::numeric_limits<float>::is_iec559,
              "The Portable DSP C ABI requires IEEE 754 Float32.");

struct portable_dsp_c_delay {
    portable_dsp::Delay stream;
    size_t channels;
};

struct portable_dsp_c_low_pass {
    portable_dsp::OnePoleLowPass stream;
    size_t channels;
};

uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void) {
    return PORTABLE_DSP_C_ABI_VERSION;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(float* samples, size_t sample_count,
                                                      float linear_gain) {
    return portable_dsp::process_gain(samples, sample_count, linear_gain)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

namespace {

template <typename Handle, typename Setting>
int32_t prepare_stream(portable_dsp::ProcessSpec spec, Setting setting, Handle** result) noexcept {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    try {
        auto handle = std::make_unique<Handle>();
        if (!handle->stream.prepare(spec, setting)) {
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
        }
        handle->channels = spec.channels;
        *result = handle.release();
        return PORTABLE_DSP_C_OK;
    } catch (const std::bad_alloc&) {
        return PORTABLE_DSP_C_OUT_OF_MEMORY;
    } catch (...) {
        return PORTABLE_DSP_C_INTERNAL_ERROR;
    }
}

template <typename Handle>
int32_t process_stream(Handle* handle, float* interleaved, size_t frames, size_t sample_count) noexcept {
    if (handle == nullptr || frames > std::numeric_limits<size_t>::max() / handle->channels ||
        sample_count != frames * handle->channels) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return handle->stream.process(interleaved, frames) ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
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
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, delay_frames, result);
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
    return prepare_stream({sample_rate_hz, max_block_frames, channels}, cutoff_hz, result);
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
