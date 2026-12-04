// SPDX-License-Identifier: MIT
#include <portable_dsp/fir.hpp>

#include <array>
#include <cmath>
#include <cstdio>
#include <limits>

namespace {

bool check_channels_and_block_layouts() {
    std::array<double, 3> kernel{0.5, 0.25, -0.125};
    constexpr std::array<float, 8> input{1, 0, 0, -1, 0, 0, 0, 0};
    constexpr std::array<float, 8> expected{0.5f, 0, 0.25f, -0.5f, -0.125f, -0.25f, 0, 0.125f};
    portable_dsp::Fir filter;
    if (filter.process(nullptr, 0) || !filter.prepare({48000, 4, 2}, kernel.data(), kernel.size())) {
        return false;
    }
    kernel.fill(0);
    auto all = input;
    if (!filter.process(all.data(), 4) || all != expected) {
        return false;
    }
    filter.reset();
    auto first = input;
    std::array<float, 2> silence{};
    const float* channels[]{silence.data(), silence.data()};
    std::array<float, 2> left{};
    std::array<float, 2> right{};
    float* outputs[]{left.data(), right.data()};
    float* aliased[]{left.data(), left.data()};
    return filter.process(first.data(), 2) && filter.process(nullptr, 0) &&
           !filter.process_planar(channels, aliased, 2, 2) &&
           filter.process_planar(channels, outputs, 2, 2) &&
           first == std::array<float, 8>{0.5f, 0, 0.25f, -0.5f, 0, 0, 0, 0} &&
           left == std::array<float, 2>{-0.125f, 0} && right == std::array<float, 2>{-0.25f, 0.125f} &&
           silence == std::array<float, 2>{};
}

bool check_order_and_transactionality() {
    portable_dsp::Fir filter;
    constexpr portable_dsp::ProcessSpec spec{48000, 3, 1};
    constexpr std::array<double, 3> sum{1, 1, 1};
    std::array<float, 3> signal{1, -1, 1e-20f};
    if (!filter.prepare(spec, sum.data(), sum.size()) || !filter.process(signal.data(), signal.size()) ||
        signal != std::array<float, 3>{1, 0, 0}) {
        return false;
    }
    constexpr std::array<double, 2> kernel{1, 2};
    if (!filter.prepare(spec, kernel.data(), kernel.size())) {
        return false;
    }
    float seed = 1;
    constexpr double infinity = std::numeric_limits<double>::infinity();
    if (!filter.process(&seed, 1) || filter.prepare(spec, &infinity, 1) ||
        filter.prepare(spec, kernel.data(), 0) || filter.prepare(spec, nullptr, 1) ||
        filter.prepare(spec, kernel.data(), std::numeric_limits<std::size_t>::max())) {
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

}  // namespace

int main() {
    if (!check_channels_and_block_layouts() || !check_order_and_transactionality()) {
        std::fputs("FIR channel, tap-order or transactional block verification failed.\n", stderr);
        return 1;
    }
    return 0;
}
