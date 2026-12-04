// SPDX-License-Identifier: MIT
#include <portable_dsp/gain.hpp>
#include <portable_dsp/delay.hpp>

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
    if (block != std::array<float, 4>{0.25f, -0.25f, 0.5f, -0.5f}) {
        return 2;
    }
    portable_dsp::Delay delay;
    if (!delay.prepare({48000.0, 2, 2}, 1) || !delay.process(block.data(), 2)) {
        return 3;
    }
    return block == std::array<float, 4>{0.0f, 0.0f, 0.25f, -0.25f} ? 0 : 4;
}
