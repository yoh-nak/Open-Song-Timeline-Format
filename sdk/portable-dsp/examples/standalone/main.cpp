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
    if (block != std::array<float, 4>{0.0f, 0.0f, 0.25f, -0.25f}) {
        return 4;
    }
    float gain = 1.0f;
    const portable_dsp::GainEvent change{1, 2.0f};
    if (!portable_dsp::process_gain_events(block.data(), 2, 2, &change, 1, gain) ||
        block != std::array<float, 4>{0.0f, 0.0f, 0.5f, -0.5f} || gain != 2.0f) {
        return 5;
    }
    portable_dsp::GainSmoother smoother;
    std::array<float, 4> fade{1.0f, -1.0f, 1.0f, -1.0f};
    const portable_dsp::GainRampEvent fade_out{0, 0.0f, 2};
    if (!smoother.process(fade.data(), 2, 2, &fade_out, 1) ||
        fade != std::array<float, 4>{0.5f, -0.5f, 0.0f, 0.0f}) {
        return 6;
    }
    return 0;
}
