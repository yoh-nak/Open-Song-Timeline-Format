// SPDX-License-Identifier: MIT
#include <portable_dsp/gain.hpp>

#include <cmath>

namespace portable_dsp {

bool process_gain(float* samples, std::size_t sample_count, float linear_gain) noexcept {
    if ((samples == nullptr && sample_count != 0) || !std::isfinite(linear_gain)) {
        return false;
    }
    for (std::size_t index = 0; index < sample_count; ++index) {
        samples[index] *= linear_gain;
    }
    return true;
}

}  // namespace portable_dsp
