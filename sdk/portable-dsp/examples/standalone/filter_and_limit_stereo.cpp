// SPDX-License-Identifier: MIT
#include <portable_dsp/one_pole_low_pass.hpp>
#include <portable_dsp/sample_peak_limiter.hpp>

#include <algorithm>
#include <array>
#include <cmath>
#include <cstdio>

namespace {

constexpr std::size_t channels = 2;
constexpr std::size_t lookahead = 2;
constexpr double sample_rate = 48000;
constexpr double cutoff = 12000;
constexpr portable_dsp::SamplePeakLimiterSettings settings{0, 3};
constexpr std::size_t history_bytes = 1024;

template <std::size_t Frames>
using Stereo = std::array<std::array<float, Frames>, channels>;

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

int main() {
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
