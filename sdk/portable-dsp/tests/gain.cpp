// SPDX-License-Identifier: MIT
#include <portable_dsp/gain.hpp>

#include <array>
#include <limits>

namespace {

int test_gain_events() {
    using portable_dsp::GainEvent;
    using portable_dsp::process_gain_events;
    const std::array<float, 8> input{1, -1, 2, -2, 3, -3, 4, -4};
    constexpr std::array<GainEvent, 2> events{{{2, 0.5f}, {3, -1.0f}}};
    constexpr std::array<GainEvent, 2> next_block{{{0, 0.5f}, {1, -1.0f}}};
    auto full = input;
    auto split = input;
    float full_gain = 1.0f;
    float split_gain = 1.0f;
    if (!process_gain_events(full.data(), 4, 2, events.data(), events.size(), full_gain) ||
        full != std::array<float, 8>{1, -1, 2, -2, 1.5f, -1.5f, -4, 4} || full_gain != -1) {
        return 5;
    }
    if (!process_gain_events(split.data(), 2, 2, nullptr, 0, split_gain) ||
        !process_gain_events(nullptr, 0, 2, nullptr, 0, split_gain) ||
        !process_gain_events(split.data() + 4, 2, 2, next_block.data(), next_block.size(), split_gain) ||
        split != full || split_gain != full_gain) {
        return 6;
    }
    std::array<float, 2> following{1.0f, -0.5f};
    if (!process_gain_events(following.data(), 1, 2, nullptr, 0, split_gain) ||
        following != std::array<float, 2>{-1.0f, 0.5f}) {
        return 7;
    }

    auto unchanged = input;
    float gain = 2.0f;
    const std::array<GainEvent, 2> duplicate{{{0, 1.0f}, {0, 0.5f}}};
    const std::array<GainEvent, 2> backwards{{{1, 1.0f}, {0, 0.5f}}};
    const std::array<GainEvent, 2> nonfinite{{{0, 1.0f}, {1, std::numeric_limits<float>::infinity()}}};
    if (process_gain_events(unchanged.data(), 2, 2, events.data(), 1, gain) ||
        process_gain_events(unchanged.data(), 4, 2, duplicate.data(), duplicate.size(), gain) ||
        process_gain_events(unchanged.data(), 4, 2, backwards.data(), backwards.size(), gain) ||
        process_gain_events(unchanged.data(), 4, 2, nonfinite.data(), nonfinite.size(), gain) ||
        process_gain_events(unchanged.data(), 4, 2, nullptr, 1, gain) ||
        process_gain_events(unchanged.data(), std::numeric_limits<std::size_t>::max(), 2, nullptr, 0, gain) ||
        process_gain_events(nullptr, 0, 2, next_block.data(), 1, gain) || unchanged != input || gain != 2) {
        return 8;
    }
    return 0;
}

}  // namespace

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
    return test_gain_events();
}
