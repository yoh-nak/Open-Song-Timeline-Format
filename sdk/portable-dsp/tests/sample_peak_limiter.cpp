// SPDX-License-Identifier: MIT
#include <portable_dsp/sample_peak_limiter.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <limits>
#include <utility>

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

bool check_lookahead_and_drain() {
    constexpr portable_dsp::ProcessSpec spec{48000, 4, 2};
    portable_dsp::SamplePeakLimiter limiter;
    std::array<float, 8> frames{0.5F, 0.25F, 0.5F, -0.25F, 4, 2, 0.25F, -0.5F};
    const auto input = frames;
    const std::array<float, 8> prefix{0, 0, 0, 0, 0.125F, 0.0625F, 0.125F, -0.0625F};
    if (!limiter.prepare_lookahead(spec, {0, 0}, 2, 256) || limiter.latency_frames() != 2 ||
        limiter.prepare_lookahead(spec, {0, 0}, 3, 1) || limiter.latency_frames() != 2 ||
        !limiter.process(frames.data(), 4) || frames != prefix) {
        return false;
    }
    std::array<float, 4> tail{9, 9, 9, 9};
    std::size_t written = 100;
    if (limiter.drain(nullptr, 1, written) || written != 100 ||
        !limiter.drain(tail.data(), 1, written) || written != 1 ||
        tail != std::array<float, 4>{1, 0.5F, 9, 9} ||
        limiter.process(frames.data(), 1) || frames != prefix ||
        !limiter.drain(tail.data() + 2, 1, written) || written != 1 ||
        tail != std::array<float, 4>{1, 0.5F, 0.25F, -0.5F} ||
        !limiter.drain(tail.data(), 1, written) || written != 0) {
        return false;
    }

    limiter.reset();
    frames = input;
    const float left[]{input[2], input[4], input[6]};
    const float right[]{input[3], input[5], input[7]};
    const float* sources[]{left, right};
    float left_output[]{0, 0, 0};
    float right_output[]{0, 0, 0};
    float* outputs[]{left_output, right_output};
    std::array<float, 4> invalid{8, -16, 0, std::numeric_limits<float>::infinity()};
    const auto unchanged = invalid;
    if (!limiter.process(frames.data(), 1) || frames[0] != 0 || frames[1] != 0 ||
        limiter.process(invalid.data(), 2) || invalid != unchanged ||
        !limiter.process_planar(sources, outputs, 3, 2) ||
        !limiter.drain(tail.data(), 2, written) || written != 2 ||
        tail != std::array<float, 4>{1, 0.5F, 0.25F, -0.5F}) {
        return false;
    }
    for (std::size_t i = 0; i < 3; ++i) {
        if (left_output[i] != prefix[2 + i * 2] || right_output[i] != prefix[3 + i * 2]) {
            return false;
        }
    }
    return limiter.prepare(spec, {0, 0}) && limiter.latency_frames() == 0;
}

bool check_lookahead_budget_query() {
    using portable_dsp::SamplePeakLimiter;
    constexpr auto unlimited = std::numeric_limits<std::size_t>::max();
    const portable_dsp::ProcessSpec stereo{48000, 64, 2};
    if (SamplePeakLimiter::max_lookahead_frames(stereo, unlimited) != SamplePeakLimiter::lookahead_parameter().maximum ||
        SamplePeakLimiter::max_lookahead_frames({0, 64, 2}, 256) != 0 ||
        SamplePeakLimiter::max_lookahead_frames({48000, 0, 2}, 256) != 0 ||
        SamplePeakLimiter::max_lookahead_frames({48000, 64, 0}, 256) != 0 ||
        SamplePeakLimiter::max_lookahead_frames({48000, 1, unlimited}, unlimited) != 0) {
        return false;
    }
    std::array<std::size_t, 2> first_usable{};
    for (const std::size_t channels : {1, 2}) {
        const portable_dsp::ProcessSpec spec{48000, 64, channels};
        SamplePeakLimiter limiter;
        std::size_t previous = 0;
        for (std::size_t budget = 0; budget <= 256; ++budget) {
            const auto limit = SamplePeakLimiter::max_lookahead_frames(spec, budget);
            if (limit < previous || limit > previous + 1 ||
                limiter.prepare_lookahead(spec, {0, 0}, limit + 1, budget) ||
                (limit > 0 && !limiter.prepare_lookahead(spec, {0, 0}, limit, budget)) ||
                limiter.latency_frames() != limit) {
                return false;
            }
            if (previous == 0 && limit == 1) {
                first_usable[channels - 1] = budget;
            }
            previous = limit;
        }
    }
    return first_usable[0] > 0 && first_usable[1] == first_usable[0] + sizeof(float);
}

bool check_short_lookahead_stream() {
    portable_dsp::SamplePeakLimiter limiter;
    std::size_t written = 0;
    std::array<float, 3> tail{9, 9, 9};
    float frame = -2;
    return limiter.prepare_lookahead({48000, 3, 1}, {0, 0}, 3, 256) &&
           limiter.drain(tail.data(), 3, written) && written == 0 &&
           limiter.process(&frame, 1) && frame == 0 &&
           limiter.drain(tail.data(), 3, written) && written == 3 &&
           tail == std::array<float, 3>{0, 0, -1};
}

bool check_copy_and_move() {
    portable_dsp::SamplePeakLimiter original;
    float first = 2;
    if (!original.prepare_lookahead({48000, 1, 1}, {0, 0}, 1, 128) ||
        !original.process(&first, 1) || first != 0) {
        return false;
    }
    portable_dsp::SamplePeakLimiter copy;
    copy = original;
    auto moved = std::move(original);
    float outputs[]{0, 0};
    std::size_t written = 0;
    return !original.process(nullptr, 0) && moved.drain(outputs, 1, written) && written == 1 &&
           copy.drain(outputs + 1, 1, written) && written == 1 && outputs[0] == 1 && outputs[1] == 1;
}

}  // namespace

int main() {
    if (!check_linked_release_and_layouts() || !check_ceiling_and_rejected_blocks() ||
        !check_lookahead_and_drain() || !check_lookahead_budget_query() ||
        !check_short_lookahead_stream() || !check_copy_and_move()) {
        std::fputs("Sample peak limiter verification failed.\n", stderr);
        return 1;
    }
}
