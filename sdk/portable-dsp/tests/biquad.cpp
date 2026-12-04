// SPDX-License-Identifier: MIT
#include <portable_dsp/biquad.hpp>

#include <array>
#include <cmath>
#include <cstdio>
#include <limits>

namespace {

constexpr portable_dsp::BiquadCoefficients coefficients{0.25, 0.5, 0.25, -0.5, 0.25};
constexpr std::array<float, 6> expected{0.25f, 0.625f, 0.5f, 0.09375f, -0.078125f, -0.0625f};

bool check_impulse() {
    constexpr portable_dsp::ProcessSpec spec{48000, 6, 2};
    constexpr std::array<float, 12> input{1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
    auto planar_left = std::array<float, 6>{1, 0, 0, 0, 0, 0};
    const std::array<float, 6> planar_right{};
    std::array<float, 6> left_output{};
    std::array<float, 6> right_output{};
    const float* planar_inputs[]{planar_left.data(), planar_right.data()};
    float* planar_outputs[]{left_output.data(), right_output.data()};
    auto single = input;
    auto split = input;
    portable_dsp::Biquad filter;
    if (filter.process(nullptr, 0) || !filter.prepare(spec, coefficients) ||
        !filter.process(single.data(), 6)) {
        return false;
    }
    filter.reset();
    if (!filter.process(split.data(), 2) || !filter.process(nullptr, 0) ||
        filter.prepare(spec, {0.25, 0.5, 0.25, -1.25, 0.25}) ||
        filter.prepare(spec, {0.25, 0.5, 0.25, 0, 1}) ||
        !filter.process(split.data() + 4, 4) || split != single) {
        return false;
    }
    filter.reset();
    if (!filter.process_planar(planar_inputs, planar_outputs, 6, 2) ||
        left_output != expected || right_output != planar_right || planar_left[0] != 1) {
        return false;
    }
    for (std::size_t frame = 0; frame < expected.size(); ++frame) {
        if (single[frame * 2] != expected[frame] || single[frame * 2 + 1] != 0) {
            return false;
        }
    }
    return true;
}

bool check_failed_block() {
    portable_dsp::Biquad filter;
    if (!filter.prepare({48000, 2, 1}, {1, 2, 0, 0, 0})) {
        return false;
    }
    float seed = 1;
    if (!filter.process(&seed, 1) || seed != 1) {
        return false;
    }
    std::array<float, 2> overflow{std::numeric_limits<float>::max(), 0};
    const auto original = overflow;
    std::array<float, 2> non_finite{4, std::numeric_limits<float>::quiet_NaN()};
    float after = 0;
    return !filter.process(overflow.data(), 2) && overflow == original &&
           !filter.process(non_finite.data(), 2) && non_finite[0] == 4 && std::isnan(non_finite[1]) &&
           filter.process(&after, 1) && after == 2;
}

bool check_denominator_boundaries() {
    constexpr portable_dsp::ProcessSpec spec{48000, 2, 1};
    portable_dsp::Biquad filter;
    std::array<float, 2> signal{1, 0};
    if (!filter.prepare(spec, {1, 0, 0, 1e-16, -0.9999999999999999}) ||
        filter.prepare(spec, {1, 0, 0, 0x1p-53, -0.9999999999999999}) ||
        !filter.process(signal.data(), 2) || signal != std::array<float, 2>{1, -1e-16f}) {
        return false;
    }
    signal = {1, 0};
    if (!filter.prepare(spec, {1, 0, 0, 1, 1e-16}) || !filter.process(signal.data(), 2) ||
        signal != std::array<float, 2>{1, -1}) {
        return false;
    }
    signal = {1, 0};
    return filter.prepare(spec, {1, 0, 0, 0.9999999999999999, -1e-16}) &&
           filter.process(signal.data(), 2) && signal == std::array<float, 2>{1, -1};
}

}  // namespace

int main() {
    if (!check_impulse() || !check_failed_block() || !check_denominator_boundaries()) {
        std::fputs("Biquad impulse, transactional block or denominator verification failed.\n", stderr);
        return 1;
    }
    return 0;
}
