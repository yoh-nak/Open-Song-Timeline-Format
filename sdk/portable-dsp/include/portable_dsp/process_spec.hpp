// SPDX-License-Identifier: MIT
#pragma once

#include <cstddef>

namespace portable_dsp {

struct ProcessSpec {
    double sample_rate_hz;
    std::size_t max_block_frames;
    std::size_t channels;
};

}  // namespace portable_dsp
