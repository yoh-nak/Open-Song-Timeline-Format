// SPDX-License-Identifier: MIT
#include <portable_dsp/one_pole_low_pass.hpp>
#include <portable_dsp/sample_peak_limiter.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>
#include <iomanip>
#include <iostream>
#include <limits>
#include <locale>
#include <sstream>
#include <string_view>

namespace {

constexpr std::size_t channels = 2;
constexpr std::size_t lookahead = 2;
constexpr double sample_rate = 48000;
constexpr double cutoff = 12000;
constexpr portable_dsp::SamplePeakLimiterSettings settings{0, 3};
constexpr std::size_t history_bytes = 1024;

template <std::size_t Frames>
using Stereo = std::array<std::array<float, Frames>, channels>;

std::string_view unit_label(portable_dsp::ParameterUnit unit) {
    switch (unit) {
        case portable_dsp::ParameterUnit::hertz: return "Hz";
        case portable_dsp::ParameterUnit::dbfs: return "dBFS";
        case portable_dsp::ParameterUnit::frames: return "frames";
    }
    return {};
}

template <typename Value>
void print_parameter(portable_dsp::ParameterDescriptor<Value> parameter) {
    std::cout << parameter.id << ' ' << (parameter.minimum_inclusive ? '[' : '(') << parameter.minimum
              << ", " << parameter.maximum << (parameter.maximum_inclusive ? ']' : ')')
              << ' ' << unit_label(parameter.unit) << '\n';
}

int print_parameters(const char* rate_text) {
    std::istringstream input(rate_text);
    input.imbue(std::locale::classic());
    double rate = 0;
    if (!(input >> rate) || !(input >> std::ws).eof()) {
        std::fputs("Expected a sample rate in Hz.\n", stderr);
        return 2;
    }
    const auto cutoff = portable_dsp::OnePoleLowPass::cutoff_parameter(rate);
    if (!cutoff) {
        std::fputs("The sample rate must have a positive finite half-rate.\n", stderr);
        return 2;
    }
    std::cout.imbue(std::locale::classic());
    std::cout << std::setprecision(std::numeric_limits<double>::max_digits10);
    print_parameter(*cutoff);
    print_parameter(portable_dsp::SamplePeakLimiter::ceiling_parameter());
    print_parameter(portable_dsp::SamplePeakLimiter::release_parameter());
    print_parameter(portable_dsp::SamplePeakLimiter::lookahead_parameter());
    return std::cout ? 0 : 1;
}

int retune_impulse() {
    portable_dsp::OnePoleLowPass filter;
    std::array<float, 4> samples{1, 0, 0, 0};
    constexpr std::size_t change_frame = 1;
    // End the first block at the event. Keep the same running instance.
    if (!filter.prepare({sample_rate, samples.size(), 1}, cutoff) ||
        !filter.process(samples.data(), change_frame) ||
        !filter.set_cutoff(6000) ||
        !filter.process(samples.data() + change_frame, samples.size() - change_frame)) {
        std::fputs("The low-pass could not process the cutoff change.\n", stderr);
        return 1;
    }
    std::cout.imbue(std::locale::classic());
    for (std::size_t frame = 0; frame < samples.size(); ++frame) {
        std::cout << frame << ' ' << samples[frame] << '\n';
    }
    return std::cout ? 0 : 1;
}

bool check_preparation_parameters() {
    using portable_dsp::OnePoleLowPass;
    using portable_dsp::ParameterUnit;
    using portable_dsp::SamplePeakLimiter;
    constexpr auto cutoff_info = OnePoleLowPass::cutoff_parameter(sample_rate);
    constexpr auto ceiling = SamplePeakLimiter::ceiling_parameter();
    constexpr auto release = SamplePeakLimiter::release_parameter();
    constexpr auto latency = SamplePeakLimiter::lookahead_parameter();
    static_assert(cutoff_info && cutoff_info->id == "cutoffHz" && cutoff_info->unit == ParameterUnit::hertz);
    static_assert(ceiling.id == "ceilingDb" && ceiling.unit == ParameterUnit::dbfs);
    static_assert(release.id == "releaseFrames" && release.unit == ParameterUnit::frames);
    static_assert(latency.id == "lookaheadFrames" && latency.unit == ParameterUnit::frames);
    static_assert(cutoff_info->maximum == 24000 && !cutoff_info->contains(0) && !cutoff_info->contains(24000));
    static_assert(ceiling.contains(-120) && ceiling.contains(0) && !ceiling.contains(1));
    static_assert(release.contains(0) && release.contains(16777216) && !release.contains(16777217));
    static_assert(!latency.contains(0) && latency.contains(1) && latency.contains(16777216));

    const portable_dsp::ProcessSpec spec{sample_rate, 4, channels};
    const auto inside_cutoff = std::nextafter(cutoff_info->maximum, 0.0);
    const auto infinity = std::numeric_limits<double>::infinity();
    const auto nan = std::numeric_limits<double>::quiet_NaN();
    const auto usable_lookahead = SamplePeakLimiter::max_lookahead_frames(spec, history_bytes);
    OnePoleLowPass filter;
    SamplePeakLimiter limiter;
    return !OnePoleLowPass::cutoff_parameter(infinity) && !OnePoleLowPass::cutoff_parameter(nan) &&
           cutoff_info->contains(inside_cutoff) && filter.prepare(spec, inside_cutoff) &&
           !filter.prepare(spec, cutoff_info->maximum) && !filter.prepare(spec, cutoff_info->minimum) &&
           limiter.prepare(spec, {ceiling.minimum, release.maximum}) &&
           limiter.prepare(spec, {ceiling.maximum, release.minimum}) &&
           !limiter.prepare(spec, {nan, release.minimum}) && !limiter.prepare(spec, {0.1, release.minimum}) &&
           !limiter.prepare(spec, {ceiling.maximum, release.maximum + 1}) &&
           usable_lookahead >= latency.minimum &&
           limiter.prepare_lookahead(spec, settings, usable_lookahead, history_bytes) &&
           !limiter.prepare_lookahead(spec, settings, usable_lookahead + 1, history_bytes) &&
           !limiter.prepare_lookahead(spec, settings, latency.minimum, 0);
}

template <std::size_t Frames>
bool render_planar(const Stereo<Frames>& source, std::size_t block_frames, Stereo<Frames>& output) {
    portable_dsp::OnePoleLowPass filter;
    portable_dsp::SamplePeakLimiter limiter;
    const portable_dsp::ProcessSpec spec{sample_rate, block_frames, channels};
    if (!filter.prepare(spec, cutoff) || !limiter.prepare_lookahead(spec, settings, lookahead, history_bytes)) {
        return false;
    }
    // The host sets aside both planes and space for the pending output before processing.
    Stereo<Frames + lookahead> buffers{};
    for (std::size_t channel = 0; channel < channels; ++channel) {
        std::copy(source[channel].begin(), source[channel].end(), buffers[channel].begin());
    }
    for (std::size_t start = 0; start < Frames; start += block_frames) {
        const auto frames = std::min(Frames - start, block_frames);
        float* planes[]{buffers[0].data() + start, buffers[1].data() + start};
        if (!filter.process_planar(planes, frames, channels) || !limiter.process_planar(planes, frames, channels)) {
            return false;
        }
    }

    // The limiter already holds filtered samples. Drain it directly into the host planes.
    const auto latency = limiter.latency_frames();
    const auto pending = Frames == 0 ? 0 : latency;
    for (std::size_t offset = 0; offset < pending; offset += block_frames) {
        const auto count = std::min(pending - offset, block_frames);
        float* tail[]{buffers[0].data() + Frames + offset, buffers[1].data() + Frames + offset};
        std::size_t written = 0;
        if (!limiter.drain_planar(tail, count, channels, written) || written != count) {
            return false;
        }
    }
    for (std::size_t channel = 0; channel < channels; ++channel) {
        std::copy_n(buffers[channel].begin() + latency, Frames, output[channel].begin());
    }
    return true;
}

template <std::size_t Frames>
bool check_partitioned_render(const Stereo<Frames>& source, Stereo<Frames>& output) {
    // Use the interleaved API and one block as an independent reference for the layout and partitioning.
    portable_dsp::OnePoleLowPass filter;
    portable_dsp::SamplePeakLimiter limiter;
    const portable_dsp::ProcessSpec spec{sample_rate, std::max(Frames, lookahead), channels};
    std::array<float, channels * (Frames + lookahead)> reference{};
    for (std::size_t frame = 0; frame < Frames; ++frame) {
        for (std::size_t channel = 0; channel < channels; ++channel) {
            reference[frame * channels + channel] = source[channel][frame];
        }
    }
    std::size_t written = 0;
    if (!filter.prepare(spec, cutoff) || !limiter.prepare_lookahead(spec, settings, lookahead, history_bytes) ||
        !filter.process(reference.data(), Frames) || !limiter.process(reference.data(), Frames) ||
        !limiter.drain(reference.data() + Frames * channels, lookahead, written) ||
        written != (Frames == 0 ? 0 : lookahead)) {
        return false;
    }
    for (const std::size_t block_frames : {1, 2, 3, 5, 8}) {
        if (!render_planar(source, block_frames, output)) {
            return false;
        }
        for (std::size_t frame = 0; frame < Frames; ++frame) {
            for (std::size_t channel = 0; channel < channels; ++channel) {
                if (output[channel][frame] != reference[(frame + lookahead) * channels + channel]) {
                    return false;
                }
            }
        }
    }
    return true;
}

}  // namespace

int main(int argc, char** argv) {
    if (argc == 2 && std::string_view(argv[1]) == "--retune") {
        return retune_impulse();
    }
    if (argc == 3 && std::string_view(argv[1]) == "--parameters") {
        return print_parameters(argv[2]);
    }
    if (argc != 1) {
        std::fputs("Usage: portable_dsp_planar_effect_chain [--parameters SAMPLE_RATE_HZ | --retune]\n", stderr);
        return 2;
    }
    if (!check_preparation_parameters()) {
        std::fputs("The preparation parameter metadata differed from runtime validation.\n", stderr);
        return 1;
    }
    const Stereo<7> input{{{0, 0.5F, 4, -4, 0.25F, 0, 0}, {0.25F, -0.25F, 0, 1, -0.5F, 0, 0}}};
    const Stereo<1> short_input{{{4}, {-2}}};
    Stereo<7> output{};
    Stereo<1> short_output{};
    Stereo<0> empty{};
    if (!check_partitioned_render(input, output) || !check_partitioned_render(short_input, short_output) ||
        !check_partitioned_render(Stereo<0>{}, empty) || short_output != Stereo<1>{{{1}, {-0.5F}}}) {
        std::fputs("The planar render differed from the aligned interleaved reference.\n", stderr);
        return 1;
    }
    float peak = 0;
    for (const auto& plane : output) {
        for (const float value : plane) {
            peak = std::max(peak, std::abs(value));
        }
    }
    std::printf("frames %zu, compensated delay %zu, peak %.3f\n", output[0].size(), lookahead, peak);
    return peak == 1 ? 0 : 1;
}
