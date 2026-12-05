// SPDX-License-Identifier: MIT
#include <portable_dsp/sample_peak_limiter.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <limits>

namespace {

bool check_linked_release_and_layouts() {
    constexpr std::array<float, 8> input{2, -4, 0.25F, -0.5F, 0.25F, 0.5F, 0.25F, -2};
    const auto release_step = static_cast<float>(1.0 - 0.75 * std::exp(-0.5));
    const auto release_second = static_cast<float>(1.0 - 0.75 * std::exp(-1.0));
    const std::array<float, 8> expected{
        0.5F, -1.0F, 0.25F * release_step, -0.5F * release_step,
        0.25F * release_second, 0.5F * release_second, 0.125F, -1.0F,
    };
    portable_dsp::SamplePeakLimiter limiter;
    auto interleaved = input;
    if (limiter.process(nullptr, 0) || !limiter.prepare({48000, 4, 2}, {0, 2}) ||
        !limiter.process(interleaved.data(), 4) ||
        !std::equal(interleaved.begin(), interleaved.end(), expected.begin(),
                    [](float a, float b) { return std::abs(a - b) <= 1e-7F; })) {
        return false;
    }
    limiter.reset();
    float first[]{2, -4};
    const float left[]{0.25F, 0.25F, 0.25F};
    float right[]{-0.5F, 0.5F, -2.0F};
    const float* inputs[]{left, right};
    float left_out[]{0, 0, 0};
    float* outputs[]{left_out, right};
    float* overlapping[]{left_out, left_out};
    return limiter.process(first, 1) && limiter.process(nullptr, 0) &&
           !limiter.process_planar(inputs, overlapping, 3, 2) &&
           limiter.process_planar(inputs, outputs, 3, 2) &&
           first[0] == interleaved[0] && first[1] == interleaved[1] &&
           left_out[0] == interleaved[2] && right[0] == interleaved[3] &&
           left_out[1] == interleaved[4] && right[1] == interleaved[5] &&
           left_out[2] == interleaved[6] && right[2] == interleaved[7];
}

bool check_ceiling_and_rejected_blocks() {
    constexpr portable_dsp::ProcessSpec spec{48000, 2, 2};
    portable_dsp::SamplePeakLimiter limiter;
    portable_dsp::SamplePeakLimiter control;
    constexpr float largest = std::numeric_limits<float>::max();
    std::array<float, 2> frame{largest, -largest};
    auto reference = frame;
    if (!limiter.prepare(spec, {-1, 3}) || !control.prepare(spec, {-1, 3}) ||
        !limiter.process(frame.data(), 1) || !control.process(reference.data(), 1) ||
        reference != frame || frame[0] <= 0.89F || frame[0] > std::pow(10.0, -0.05) || frame[1] != -frame[0]) {
        return false;
    }
    std::array<float, 4> invalid{2, -4, 0.25F, std::numeric_limits<float>::infinity()};
    auto invalid_original = invalid;
    if (limiter.prepare(spec, {1, 0}) || limiter.prepare(spec, {0, 16777217}) ||
        limiter.prepare({48000, std::numeric_limits<std::size_t>::max(), 2}, {0, 0}) ||
        limiter.process(invalid.data(), 2) || invalid != invalid_original || limiter.process(invalid.data(), 3)) {
        return false;
    }
    std::array<float, 2> next{0.25F, -0.5F};
    reference = next;
    if (!limiter.process(next.data(), 1) || !control.process(reference.data(), 1) || next != reference) {
        return false;
    }
    limiter.reset();
    std::array<float, 2> restored{0.25F, -0.5F};
    std::array<float, 4> immediate{2, -4, 0.25F, -0.5F};
    return limiter.process(restored.data(), 1) && restored == std::array<float, 2>{0.25F, -0.5F} &&
           limiter.prepare(spec, {0, 0}) && limiter.process(immediate.data(), 2) &&
           immediate == std::array<float, 4>{0.5F, -1, 0.25F, -0.5F};
}

}  // namespace

int main() {
    if (!check_linked_release_and_layouts() || !check_ceiling_and_rejected_blocks()) {
        std::fputs("Sample peak limiter verification failed.\n", stderr);
        return 1;
    }
}
