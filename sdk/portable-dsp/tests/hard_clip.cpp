// SPDX-License-Identifier: MIT
#include <portable_dsp/hard_clip.hpp>

#include <array>
#include <cmath>
#include <limits>

namespace {

using portable_dsp::process_hard_clip;
using portable_dsp::process_hard_clip_planar;

bool threshold_and_partition() {
    constexpr float largest = std::numeric_limits<float>::max();
    constexpr std::array<float, 9> input{-largest, -1, -.375f, -.25f, 0, .25f, .375f, 1, largest};
    constexpr std::array<float, 9> expected{-largest / 2, -.75f, -.4375f, -.375f, 0,
                                            .375f, .4375f, .75f, largest / 2};
    auto whole = input;
    auto split = input;
    const portable_dsp::HardClipSettings settings{2, .5f, .5f};
    return process_hard_clip(whole.data(), whole.size(), settings) &&
        process_hard_clip(split.data(), 3, settings) &&
        process_hard_clip(split.data() + 3, split.size() - 3, settings) &&
        whole == expected && split == whole;
}

bool planar_routes_and_dry_bypass() {
    std::array<float, 3> left{-.75f, -.25f, -0.0f}, right{.25f, .75f, 1};
    std::array<float, 3> out{99, 99, 99};
    const float* inputs[]{left.data(), right.data()};
    float* invalid[]{right.data(), out.data()};
    float* outputs[]{left.data(), out.data()};
    if (process_hard_clip_planar(inputs, invalid, 3, 2, {2, .5f, 1}) ||
        right != std::array<float, 3>{.25f, .75f, 1} || out[0] != 99) return false;
    if (!process_hard_clip_planar(inputs, outputs, 3, 2, {64, .5f, 0}) ||
        out != right || !std::signbit(left[2])) return false;
    return process_hard_clip_planar(inputs, outputs, 3, 2, {2, .5f, 1}) &&
        left == std::array<float, 3>{-.5f, -.5f, 0} && out == std::array<float, 3>{.5f, .5f, .5f};
}

bool rejected_block_stays_untouched() {
    std::array<float, 3> blocked{2, -2, std::numeric_limits<float>::infinity()};
    std::array<float, 3> audio{2, -2, 0};
    const auto original = audio;
    if (process_hard_clip(blocked.data(), blocked.size()) || blocked[0] != 2 || blocked[1] != -2 ||
        !std::isinf(blocked[2])) return false;
    return !process_hard_clip(audio.data(), audio.size(), {1, 0, 1}) &&
        !process_hard_clip(audio.data(), audio.size(), {65, 1, 1}) &&
        !process_hard_clip(audio.data(), audio.size(), {1, 1, std::numeric_limits<float>::quiet_NaN()}) &&
        !process_hard_clip(nullptr, 1) && process_hard_clip(nullptr, 0) && audio == original;
}

}  // namespace

int main() {
    return threshold_and_partition() && planar_routes_and_dry_bypass() && rejected_block_stays_untouched() ? 0 : 1;
}
