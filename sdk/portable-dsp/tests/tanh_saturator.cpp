// SPDX-License-Identifier: MIT
#include <portable_dsp/tanh_saturator.hpp>

#include <array>
#include <cmath>
#include <limits>

namespace {

using portable_dsp::process_tanh_saturation;
using portable_dsp::process_tanh_saturation_planar;

bool matched_curve_and_blocks() {
    constexpr std::array<float, 7> signal{-1, -.25f, -.125f, 0, .125f, .25f, 1};
    constexpr std::array<float, 7> expected{-.7498323f, -.3153985f, -.1780293f, 0, .1780293f, .3153985f, .7498323f};
    auto whole = signal;
    auto split = signal;
    const portable_dsp::TanhSaturatorSettings settings{2, .5f, .5f};
    if (!process_tanh_saturation(whole.data(), whole.size(), settings) ||
        !process_tanh_saturation(split.data(), 3, settings) ||
        !process_tanh_saturation(split.data() + 3, split.size() - 3, settings) || split != whole) return false;
    for (std::size_t i = 0; i < whole.size(); ++i) {
        if (std::abs(whole[i] - expected[i]) > 1e-6f) return false;
    }
    return true;
}

bool extreme_values_and_planar_routes() {
    constexpr auto largest = std::numeric_limits<float>::max();
    constexpr auto minimum = std::numeric_limits<float>::min();
    std::array<float, 3> left{-largest, -.25f, -0.0f}, right{largest, .25f, 0};
    std::array<float, 3> result{99, 99, 99};
    const float* inputs[]{left.data(), right.data()};
    float* outputs[]{left.data(), result.data()};
    float* invalid[]{right.data(), result.data()};
    if (process_tanh_saturation_planar(inputs, invalid, 3, 2, {64, minimum, 1}) ||
        right[0] != largest || result[0] != 99 ||
        !process_tanh_saturation_planar(inputs, outputs, 3, 2, {64, minimum, 0}) ||
        !std::signbit(left[2]) || result != right) return false;
    return process_tanh_saturation_planar(inputs, outputs, 3, 2, {64, .5f, 1}) &&
        left == std::array<float, 3>{-.5f, -.5f, 0} && result == std::array<float, 3>{.5f, .5f, 0};
}

bool reject_nonfinite_before_writing() {
    std::array<float, 3> input{1, -1, std::numeric_limits<float>::quiet_NaN()};
    const float* inputs[]{input.data()};
    std::array<float, 3> output{99, 99, 99};
    float* outputs[]{output.data()};
    return !process_tanh_saturation_planar(inputs, outputs, 3, 1) &&
        output == std::array<float, 3>{99, 99, 99} &&
        !process_tanh_saturation(input.data(), 3) && input[0] == 1 && input[1] == -1 && std::isnan(input[2]) &&
        !process_tanh_saturation(nullptr, 0, {1, 0, 1}) && process_tanh_saturation(nullptr, 0);
}

}  // namespace

int main() {
    return matched_curve_and_blocks() && extreme_values_and_planar_routes() && reject_nonfinite_before_writing() ? 0 : 1;
}
