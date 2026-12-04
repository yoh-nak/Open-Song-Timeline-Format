// SPDX-License-Identifier: MIT
#include <portable_dsp/gain.hpp>

#include <array>
#include <iostream>

int main() {
    // Two stereo frames in interleaved order, supplied by the application.
    std::array<float, 4> block{0.5f, -0.5f, 1.0f, -1.0f};
    if (!portable_dsp::process_gain(block.data(), block.size(), 0.5f)) {
        return 1;
    }
    for (const float sample : block) {
        std::cout << sample << '\n';
    }
    return block == std::array<float, 4>{0.25f, -0.25f, 0.5f, -0.5f} ? 0 : 2;
}
