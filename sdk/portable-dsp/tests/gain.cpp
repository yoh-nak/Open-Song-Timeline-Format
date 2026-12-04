// SPDX-License-Identifier: MIT
#include <portable_dsp/gain.hpp>

#include <array>
#include <limits>

int main() {
    const std::array<float, 4> input{0.5f, -0.25f, 1.0f, -0.5f};
    auto block = input;
    if (!portable_dsp::process_gain(block.data(), block.size(), -2.0f) ||
        block != std::array<float, 4>{-1.0f, 0.5f, -2.0f, 1.0f}) {
        return 1;
    }
    block = input;
    if (portable_dsp::process_gain(block.data(), block.size(), std::numeric_limits<float>::infinity()) ||
        portable_dsp::process_gain(block.data(), block.size(), std::numeric_limits<float>::quiet_NaN()) ||
        block != input) {
        return 2;
    }
    if (!portable_dsp::process_gain(nullptr, 0, 1.0f) ||
        portable_dsp::process_gain(nullptr, 1, 1.0f)) {
        return 3;
    }
    if (!portable_dsp::process_gain(block.data(), 2, 0.0f) ||
        block != std::array<float, 4>{0.0f, 0.0f, 1.0f, -0.5f}) {
        return 4;
    }
    return 0;
}
