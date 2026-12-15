// SPDX-License-Identifier: MIT
#pragma once

#include <cstddef>
#include <cstring>

namespace portable_dsp_example {

// Frame-zero commands select the entire current block. Later commands only
// choose the following block. The adapter publishes next after a valid render.
struct StereoSourceSelection {
    explicit StereoSourceSelection(bool main) noexcept : current(main), next(main) {}

    static bool valid(double value) noexcept { return value == 0.0 || value == 1.0; }

    bool add(std::size_t offset, double value, std::size_t frames) noexcept {
        if (offset >= frames || offset < previous_offset || !valid(value)) return false;
        previous_offset = offset;
        next = value == 1.0;
        if (offset == 0) current = next;
        changed = true;
        return true;
    }

    bool copy(const float* const* main, const float* const* alternate, float* const* output,
              std::size_t frames) const noexcept {
        const auto* source = current ? main : alternate;
        if (!source || !output || !source[0] || !source[1] || !output[0] || !output[1] ||
            output[0] == output[1] || output[0] == source[1] || output[1] == source[0]) return false;
        for (std::size_t channel = 0; channel < 2; ++channel) {
            std::memmove(output[channel], source[channel], frames * sizeof(float));
        }
        return true;
    }

    bool current, next;
    bool changed{};
    std::size_t previous_offset{};
};

}  // namespace portable_dsp_example
