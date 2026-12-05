// SPDX-License-Identifier: MIT
#include <portable_dsp/biquad.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>

int main() {
    constexpr std::size_t frames = 4800;
    constexpr portable_dsp::ProcessSpec spec{48000, 1024, 2};
    const auto coefficients = portable_dsp::design_first_order_high_pass(spec.sample_rate_hz, 20);
    portable_dsp::Biquad filter;
    if (!coefficients || !filter.prepare(spec, *coefficients)) {
        return 1;
    }
    std::array<float, frames * 2> input{};
    for (std::size_t index = 0; index < input.size(); index += 2) {
        input[index] = 0.25f;
        input[index + 1] = -0.125f;
    }
    auto render = [&](auto& samples, std::size_t block_frames) {
        for (std::size_t at = 0; at < frames; at += block_frames) {
            if (!filter.process(samples.data() + at * 2, std::min(block_frames, frames - at))) {
                return false;
            }
        }
        return true;
    };
    auto short_blocks = input;
    auto long_blocks = input;
    if (!render(short_blocks, 257)) {
        return 1;
    }
    filter.reset();
    if (!render(long_blocks, 1024) || short_blocks != long_blocks) {
        return 1;
    }
    const auto left = long_blocks[long_blocks.size() - 2];
    const auto right = long_blocks.back();
    std::printf("After 100 ms: left %.9g, right %.9g\n", left, right);
    return long_blocks.front() > 0.24f && std::abs(left) < 1e-6f && right == -0.5f * left ? 0 : 1;
}
