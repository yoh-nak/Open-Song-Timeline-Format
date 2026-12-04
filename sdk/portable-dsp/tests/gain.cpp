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

int test_gain_ramps() {
    using portable_dsp::GainRampEvent;
    using portable_dsp::GainSmoother;
    constexpr std::array<float, 12> input{1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1};
    constexpr std::array<float, 12> expected{1, -1, .75f, -.75f, .5f, -.5f, 1, -1, 1.5f, -1.5f, -.5f, .5f};
    const std::array<GainRampEvent, 3> events{{{1, 0, 4}, {3, 1.5f, 2}, {5, -.5f, 0}}};
    auto full = input;
    auto split = input;
    GainSmoother single;
    GainSmoother partitioned;
    if (!single.process(full.data(), 6, 2, events.data(), events.size()) || full != expected ||
        !partitioned.process(split.data(), 2, 2, events.data(), 1)) {
        return 9;
    }
    const auto before_rejection = split;
    const std::array<GainRampEvent, 2> invalid{{{0, 2, 1}, {1, std::numeric_limits<float>::infinity(), 2}}};
    if (partitioned.process(split.data() + 4, 2, 2, invalid.data(), invalid.size()) ||
        partitioned.reset(std::numeric_limits<float>::quiet_NaN()) || split != before_rejection ||
        !partitioned.process(nullptr, 0, 2, nullptr, 0) ||
        !partitioned.process(split.data() + 4, 1, 2, nullptr, 0)) {
        return 10;
    }
    const std::array<GainRampEvent, 2> last_block{{{0, 1.5f, 2}, {2, -.5f, 0}}};
    if (!partitioned.process(split.data() + 6, 3, 2, last_block.data(), last_block.size()) || split != full) {
        return 11;
    }

    // Carry an uninterrupted ramp into a later block and land exactly on the target.
    const GainRampEvent close{0, 0, 3};
    float first = 1;
    std::array<float, 3> tail{1, 1, 1};
    if (!partitioned.reset() || !partitioned.process(&first, 1, 1, &close, 1) || first != 2.0f / 3.0f ||
        !partitioned.process(tail.data(), tail.size(), 1, nullptr, 0) ||
        tail != std::array<float, 3>{1.0f / 3.0f, 0, 0}) {
        return 12;
    }

    const auto limit = std::numeric_limits<float>::max();
    const GainRampEvent reverse{0, limit, 2};
    float middle = 1;
    if (!partitioned.reset(-limit) || !partitioned.process(&middle, 1, 1, &reverse, 1) || middle != 0 ||
        !partitioned.reset(0.5f)) {
        return 13;
    }
    float after_reset = 1;
    if (!partitioned.process(&after_reset, 1, 1, nullptr, 0) || after_reset != 0.5f) {
        return 14;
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
    if (const auto result = test_gain_events(); result != 0) {
        return result;
    }
    return test_gain_ramps();
}
