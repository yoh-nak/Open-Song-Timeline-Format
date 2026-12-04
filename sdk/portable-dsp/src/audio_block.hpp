// SPDX-License-Identifier: MIT
#pragma once

#include <cstddef>

namespace portable_dsp::detail {

struct InterleavedBlock {
    float* samples;
    std::size_t channels;

    float& sample(std::size_t frame, std::size_t channel) const noexcept {
        return samples[frame * channels + channel];
    }
};

struct PlanarBlock {
    float* const* buffers;
    std::size_t channels;

    float& sample(std::size_t frame, std::size_t channel) const noexcept {
        return buffers[channel][frame];
    }

    bool has_buffers(std::size_t frames) const noexcept {
        if (frames == 0) {
            return true;
        }
        if (buffers == nullptr) {
            return false;
        }
        for (std::size_t channel = 0; channel < channels; ++channel) {
            if (buffers[channel] == nullptr) {
                return false;
            }
        }
        return true;
    }
};

}  // namespace portable_dsp::detail
