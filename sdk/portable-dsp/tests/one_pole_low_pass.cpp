// SPDX-License-Identifier: MIT
#include <portable_dsp/one_pole_low_pass.hpp>

#include <array>
#include <cmath>
#include <cstdio>
#include <limits>

namespace {

bool close(double actual, double expected) {
    return std::abs(actual - expected) < 2e-7;
}

bool check_stream() {
    portable_dsp::OnePoleLowPass filter;
    const portable_dsp::ProcessSpec spec{48000, 2, 2};
    if (filter.process(nullptr, 0) || !filter.prepare(spec, 12000) || !filter.process(nullptr, 0)) {
        return false;
    }
    std::array<float, 2> first{1, 0};
    std::array<float, 4> next{0, -1, 0, 0};
    std::array<float, 6> oversized{1, 2, 3, 4, 5, 6};
    const double alpha = std::sqrt(3.0) - 1;
    const double pole = 1 - alpha;
    const auto original = oversized;
    if (!filter.process(first.data(), 1) || filter.prepare(spec, 24000) ||
        filter.prepare({48000, 2, 0}, 12000) ||
        filter.prepare(spec, std::numeric_limits<double>::quiet_NaN()) ||
        filter.process(oversized.data(), 3) || oversized != original ||
        !filter.process(next.data(), 2)) {
        return false;
    }
    if (!close(first[0], alpha) || first[1] != 0 || !close(next[0], alpha * pole) ||
        !close(next[1], -alpha) || !close(next[2], alpha * pole * pole) ||
        !close(next[3], -alpha * pole)) {
        return false;
    }
    filter.reset();
    std::array<float, 2> quiet{};
    return filter.process(quiet.data(), 1) && quiet[0] == 0 && quiet[1] == 0;
}

bool check_planar() {
    portable_dsp::OnePoleLowPass filter;
    const portable_dsp::ProcessSpec spec{48000, 2, 2};
    std::array<float, 3> left{1, 0, 0};
    std::array<float, 2> right{0, 1};
    std::array<float, 2> left_output{};
    std::array<float, 2> right_output{};
    const float* inputs[]{left.data(), right.data()};
    float* overlap[]{left.data() + 1, right_output.data()};
    float* outputs[]{left_output.data(), right_output.data()};
    if (!filter.prepare(spec, 12000) || filter.process_planar(inputs, overlap, 2, 2) || left[1] != 0 ||
        !filter.process_planar(inputs, outputs, 2, 2)) {
        return false;
    }
    const double alpha = std::sqrt(3.0) - 1;
    if (!close(left_output[0], alpha) || !close(left_output[1], alpha * (1 - alpha)) ||
        right_output[0] != 0 || !close(right_output[1], alpha) || left[0] != 1 || right[1] != 1) {
        return false;
    }
    filter.reset();
    float* in_place[]{left.data(), right.data()};
    return !filter.process_planar(in_place, 2, 1) && filter.process_planar(in_place, 2, 2) &&
           left[0] == left_output[0] && left[1] == left_output[1] && right == right_output;
}

bool check_cutoff_change() {
    portable_dsp::OnePoleLowPass filter;
    portable_dsp::OnePoleLowPass divided;
    const portable_dsp::ProcessSpec spec{48000, 4, 2};
    if (filter.set_cutoff(6000) || !filter.prepare(spec, 12000) || !divided.prepare(spec, 12000)) {
        return false;
    }
    std::array<float, 8> interleaved{1, -0.5F, 0, 0, 0, 0, 0.25F, 0};
    std::array<float, 4> left{1, 0, 0, 0.25F};
    std::array<float, 4> right{-0.5F, 0, 0, 0};
    float* first_planes[]{left.data(), right.data()};
    float* second_planes[]{left.data() + 1, right.data() + 1};
    float* last_planes[]{left.data() + 3, right.data() + 3};
    if (!filter.process(interleaved.data(), 1) || !divided.process_planar(first_planes, 1, 2) ||
        !filter.set_cutoff(6000) || !divided.set_cutoff(6000) ||
        filter.set_cutoff(0) || filter.set_cutoff(24000) ||
        filter.set_cutoff(std::numeric_limits<double>::quiet_NaN()) ||
        filter.set_cutoff(std::numeric_limits<double>::infinity()) ||
        !filter.process(interleaved.data() + 2, 3) || !divided.process_planar(second_planes, 2, 2) ||
        !divided.process_planar(last_planes, 1, 2)) {
        return false;
    }
    const double alpha = std::sqrt(3.0) - 1;
    const double cosine = std::sqrt(0.5);
    const double next_alpha = std::sqrt((1 - cosine) * (3 - cosine)) - (1 - cosine);
    const double second = alpha * (1 - next_alpha);
    const double third = second * (1 - next_alpha);
    if (!close(left[1], second) || !close(left[2], third) ||
        !close(left[3], third + next_alpha * (0.25 - third)) ||
        !close(right[3], -0.5 * third * (1 - next_alpha))) {
        return false;
    }
    for (std::size_t index = 0; index < left.size(); ++index) {
        if (left[index] != interleaved[2 * index] || right[index] != interleaved[2 * index + 1]) {
            return false;
        }
    }
    filter.reset();
    std::array<float, 2> after_reset{1, 0};
    return filter.process(after_reset.data(), 1) && close(after_reset[0], next_alpha) && after_reset[1] == 0;
}

double measure_response(double sample_rate, double frequency) {
    portable_dsp::OnePoleLowPass filter;
    std::array<float, 4096> samples{};
    if (!filter.prepare({sample_rate, samples.size(), 1}, 6000)) {
        return -1;
    }
    constexpr double tau = 6.28318530717958647692;
    for (std::size_t index = 0; index < samples.size(); ++index) {
        samples[index] = static_cast<float>(std::sin(tau * frequency * index / sample_rate));
    }
    auto settled = samples;
    if (!filter.process(samples.data(), samples.size()) || !filter.process(settled.data(), settled.size())) {
        return -1;
    }
    double energy = 0;
    for (double value : settled) {
        energy += value * value;
    }
    return std::sqrt(2 * energy / settled.size());
}

bool check_frequency_response() {
    for (const double sample_rate : {48000.0, 96000.0}) {
        const double below = measure_response(sample_rate, 1500);
        const double cutoff = measure_response(sample_rate, 6000);
        const double above = measure_response(sample_rate, 12000);
        if (!(below > 0.96 && below < 1 && close(cutoff, std::sqrt(0.5)) && above > 0.4 && above < 0.5)) {
            return false;
        }
    }
    return true;
}

}  // namespace

int main() {
    if (!check_stream() || !check_planar() || !check_cutoff_change() || !check_frequency_response()) {
        std::fputs("One-pole low-pass verification failed.\n", stderr);
        return 1;
    }
    return 0;
}
