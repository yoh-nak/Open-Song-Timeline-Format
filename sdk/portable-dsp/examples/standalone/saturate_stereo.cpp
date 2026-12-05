// SPDX-License-Identifier: MIT
#include <portable_dsp/tanh_saturator.hpp>

#include <array>
#include <cmath>
#include <cstdio>

int main() {
    std::array<float, 6> samples{-1, 1, -.25f, .25f, -.125f, .125f};
    if (!portable_dsp::process_tanh_saturation(samples.data(), samples.size(), {2, .5f, .5f})) return 1;
    const std::array<float, 3> expected{.7498323f, .3153985f, .1780293f};
    for (std::size_t frame = 0; frame < expected.size(); ++frame) {
        const auto left = samples[2 * frame];
        const auto right = samples[2 * frame + 1];
        if (std::abs(left + expected[frame]) > 1e-6f || std::abs(right - expected[frame]) > 1e-6f) return 2;
        std::printf("%.7f %.7f\n", left, right);
    }
}
