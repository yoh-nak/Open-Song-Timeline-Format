// SPDX-License-Identifier: MIT
#include <portable_dsp/c_api.h>
#include <portable_dsp/gain.hpp>

#include <limits>

static_assert(sizeof(float) == 4 && std::numeric_limits<float>::is_iec559,
              "The Portable DSP C ABI requires IEEE 754 Float32.");

uint32_t PORTABLE_DSP_C_CALL portable_dsp_c_abi_version(void) {
    return PORTABLE_DSP_C_ABI_VERSION;
}

int32_t PORTABLE_DSP_C_CALL portable_dsp_c_process_gain(float* samples, size_t sample_count,
                                                      float linear_gain) {
    return portable_dsp::process_gain(samples, sample_count, linear_gain)
        ? PORTABLE_DSP_C_OK : PORTABLE_DSP_C_INVALID_ARGUMENT;
}
