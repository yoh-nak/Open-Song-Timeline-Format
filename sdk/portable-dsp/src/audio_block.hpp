// SPDX-License-Identifier: MIT
#pragma once

#include <cstddef>
#include <functional>

namespace portable_dsp::detail {

inline bool buffers_overlap(const float* left, std::size_t left_samples,
                            const float* right, std::size_t right_samples) noexcept {
    const std::less<const float*> less;
    return less(left, right + right_samples) && less(right, left + left_samples);
}

struct InterleavedBlock {
    float* samples;
    std::size_t channels;

    float& sample(std::size_t frame, std::size_t channel) const noexcept {
        return samples[frame * channels + channel];
    }

    float input(std::size_t frame, std::size_t channel) const noexcept {
        return sample(frame, channel);
    }
};

struct PlanarBlock {
    const float* const* inputs;
    float* const* outputs;
    std::size_t channels;

    float& sample(std::size_t frame, std::size_t channel) const noexcept {
        return outputs[channel][frame];
    }

    float input(std::size_t frame, std::size_t channel) const noexcept {
        return inputs[channel][frame];
    }

    bool has_buffers(std::size_t frames) const noexcept {
        if (frames == 0) {
            return true;
        }
        if (inputs == nullptr || outputs == nullptr) {
            return false;
        }
        for (std::size_t channel = 0; channel < channels; ++channel) {
            if (inputs[channel] == nullptr || outputs[channel] == nullptr) {
                return false;
            }
        }
        return true;
    }

    bool valid_routes(std::size_t frames) const noexcept {
        if (!has_buffers(frames)) {
            return false;
        }
        if (frames == 0) {
            return true;
        }
        for (std::size_t channel = 0; channel < channels; ++channel) {
            for (std::size_t other = 0; other < channel; ++other) {
                if (buffers_overlap(outputs[channel], frames, outputs[other], frames)) {
                    return false;
                }
            }
            for (std::size_t source = 0; source < channels; ++source) {
                if (channel == source && outputs[channel] == inputs[source]) {
                    continue;
                }
                if (buffers_overlap(outputs[channel], frames, inputs[source], frames)) {
                    return false;
                }
            }
        }
        return true;
    }
};

}  // namespace portable_dsp::detail
