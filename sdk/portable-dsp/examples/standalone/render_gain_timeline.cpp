// SPDX-License-Identifier: MIT
#include <portable_dsp/gain_timeline.hpp>

#include <algorithm>
#include <array>
#include <charconv>
#include <cmath>
#include <iostream>
#include <string>
#include <string_view>
#include <vector>

namespace {
constexpr std::size_t frames = 48000;
constexpr std::size_t channels = 2;
constexpr std::size_t default_block_frames = 512;
using portable_dsp::GainPoint;

bool read_points(std::vector<GainPoint>& points) {
    std::size_t count{};
    if (!(std::cin >> count) || count > frames) return false;
    points.resize(count);
    for (auto& point : points) {
        if (!(std::cin >> point.frame >> point.ramp_frames >> point.linear_gain)
            || point.frame > frames || point.ramp_frames > frames
            || !std::isfinite(point.linear_gain) || point.linear_gain < 0 || point.linear_gain > 1) {
            return false;
        }
    }
    std::string trailing;
    return !(std::cin >> trailing);
}

bool render(const std::vector<GainPoint>& points, std::size_t block_frames, std::vector<float>& samples) {
    portable_dsp::GainTimeline timeline;
    portable_dsp::GainSmoother smoother;
    std::vector<portable_dsp::GainRampEvent> events(points.size());
    if (!timeline.set_points(points.data(), points.size()) || !smoother.reset(.75f)) return false;
    for (std::size_t frame = 0; frame < frames; ++frame) {
        samples[frame * channels] = .5f;
        samples[frame * channels + 1] = -.25f;
    }
    for (std::size_t start = 0; start < frames; start += block_frames) {
        const auto length = std::min(block_frames, frames - start);
        const auto mapped = timeline.events_for_block(start, length, events.data(), events.size());
        if (mapped.status != portable_dsp::GainBlockStatus::ok
            || !smoother.process(samples.data() + start * channels, length, channels,
                                 events.data(), mapped.event_count)) {
            return false;
        }
    }
    return true;
}
}  // namespace

int main(int argc, char** argv) {
    const bool stream = (argc == 2 || argc == 3) && std::string_view(argv[1]) == "--stdin";
    if (argc != 1 && !stream) return 2;
    auto block_frames = default_block_frames;
    if (argc == 3) {
        const std::string_view input(argv[2]);
        const auto end = input.data() + input.size();
        const auto parsed = std::from_chars(input.data(), end, block_frames);
        if (parsed.ec != std::errc{} || parsed.ptr != end || block_frames == 0 || block_frames > frames) {
            return 2;
        }
    }
    std::vector<GainPoint> points{{509, .25f, 8}, {517, .5f, 4}};
    if (stream && !read_points(points)) return 2;
    std::vector<float> samples(frames * channels);
    if (!render(points, block_frames, samples)) return 3;
    if (stream) {
        // Hexadecimal floats preserve the exact Float32 values in a text stream.
        std::cout << std::hexfloat;
        for (auto sample : samples) std::cout << sample << '\n';
        return std::cout ? 0 : 4;
    }
    const auto left = [&](std::size_t frame) { return samples[frame * channels]; };
    if (left(508) != .375f || left(509) != .34375f || left(516) != .125f
        || left(520) != .25f || left(frames - 1) != .25f) {
        return 5;
    }
    constexpr std::array<std::size_t, 5> other_sizes{1, 257, 511, 1024, frames};
    std::vector<float> alternate(samples.size());
    for (auto size : other_sizes) {
        if (!render(points, size, alternate) || samples != alternate) return 6;
    }
    return 0;
}
