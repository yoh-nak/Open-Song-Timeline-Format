// SPDX-License-Identifier: MIT
#include <portable_dsp/c_api.h>
#include <portable_dsp/delay.hpp>
#include <portable_dsp/gain.hpp>

#include <limits>
#include <memory>
#include <new>

static_assert(sizeof(float) == 4 && std::numeric_limits<float>::is_iec559,
              "The Portable DSP C ABI requires IEEE 754 Float32.");

struct portable_dsp_c_delay {
    portable_dsp::Delay stream;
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

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_create(double sample_rate_hz, size_t max_block_frames,
                                                       size_t channels, size_t delay_frames,
                                                       portable_dsp_c_delay** result) {
    if (result == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    try {
        auto delay = std::make_unique<portable_dsp_c_delay>();
        if (!delay->stream.prepare({sample_rate_hz, max_block_frames, channels}, delay_frames)) {
            return PORTABLE_DSP_C_INVALID_ARGUMENT;
        }
        delay->channels = channels;
        *result = delay.release();
        return PORTABLE_DSP_C_OK;
    } catch (const std::bad_alloc&) {
        return PORTABLE_DSP_C_OUT_OF_MEMORY;
    } catch (...) {
        return PORTABLE_DSP_C_INTERNAL_ERROR;
    }
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_process(portable_dsp_c_delay* delay, float* interleaved,
                                                        size_t frames, size_t sample_count) {
    if (delay == nullptr || frames > std::numeric_limits<size_t>::max() / delay->channels ||
        sample_count != frames * delay->channels) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    return delay->stream.process(interleaved, frames) ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_delay_reset(portable_dsp_c_delay* delay) {
    if (delay == nullptr) {
        return PORTABLE_DSP_C_INVALID_ARGUMENT;
    }
    delay->stream.reset();
    return PORTABLE_DSP_C_OK;
}

void PORTABLE_DSP_C_CALL portable_dsp_c_delay_destroy(portable_dsp_c_delay* delay) {
    delete delay;
}
