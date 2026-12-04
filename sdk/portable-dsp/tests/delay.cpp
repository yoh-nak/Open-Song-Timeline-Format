// SPDX-License-Identifier: MIT
#include <portable_dsp/delay.hpp>

#include <array>
#include <limits>

int main() {
    constexpr portable_dsp::ProcessSpec spec{48000.0, 6, 2};
    constexpr std::array<float, 12> input{1, 10, 2, 20, 3, 30, 4, 40, 5, 50, 6, 60};
    constexpr std::array<float, 12> expected{0, 0, 0, 0, 1, 10, 2, 20, 3, 30, 4, 40};

    portable_dsp::Delay contiguous;
    portable_dsp::Delay partitioned;
    auto one_block = input;
    auto split = input;
    if (contiguous.process(one_block.data(), 6) || one_block != input ||
        !contiguous.prepare(spec, 2) || !partitioned.prepare(spec, 2) ||
        !contiguous.process(one_block.data(), 6) || one_block != expected) {
        return 1;
    }

    if (!partitioned.process(split.data(), 1)) {
        return 2;
    }
    const auto before_rejections = split;
    if (partitioned.prepare({0, 6, 2}, 2) || partitioned.prepare(spec, 0) ||
        partitioned.prepare(spec, std::numeric_limits<std::size_t>::max()) ||
        partitioned.prepare({48000, std::numeric_limits<std::size_t>::max(), 2}, 2) ||
        partitioned.process(nullptr, 1) || partitioned.process(split.data(), 7) ||
        split != before_rejections || !partitioned.process(nullptr, 0) ||
        !partitioned.process(split.data() + 2, 3) || !partitioned.process(split.data() + 8, 2) ||
        split != one_block) {
        return 3;
    }
    // The delay also preserves the same tail across different block cuts.
    std::array<float, 4> tail{};
    std::array<float, 4> split_tail{};
    if (!contiguous.process(tail.data(), 2) || !partitioned.process(split_tail.data(), 2) ||
        tail != std::array<float, 4>{5, 50, 6, 60} || tail != split_tail) {
        return 4;
    }

    contiguous.reset();
    auto replay = input;
    if (!contiguous.process(replay.data(), 6) || replay != expected ||
        !contiguous.prepare({44100, 1, 1}, 1)) {
        return 5;
    }
    float first = 0.5f;
    float second = -0.25f;
    if (!contiguous.process(&first, 1) || first != 0 ||
        !contiguous.process(&second, 1) || second != 0.5f) {
        return 6;
    }
    return 0;
}
