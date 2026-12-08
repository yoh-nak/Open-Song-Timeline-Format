// SPDX-License-Identifier: MIT
#include <portable_dsp/compressor.hpp>

#include <array>
#include <cmath>
#include <cstdio>
#include <string_view>

namespace {

int render_curve() {
    constexpr std::array<float, 2> left{0.5f, 0.5f};
    constexpr std::array<float, 2> right{-0.25f, -0.25f};
    constexpr std::array<float, 2> key{1.0f, 1.0f};
    std::array<float, 2> left_out{}, right_out{};
    const float* inputs[]{left.data(), right.data()};
    float* outputs[]{left_out.data(), right_out.data()};
    const float* detector[]{key.data()};
    portable_dsp::Compressor compressor;
    const double initial_threshold = 20 * std::log10(0.25);
    const portable_dsp::CompressorCurveEvent change{1, 20 * std::log10(0.0625), 4};
    if (!compressor.prepare({48000, key.size(), 2}, {initial_threshold, 2, 0, 0, 0, 0}) ||
        !compressor.process_sidechain_planar(inputs, outputs, key.size(), 2, detector, 1, &change, 1)) {
        return 1;
    }
    const auto matches = [](float actual, float expected) {
        return std::abs(actual - expected) < 1e-7f;
    };
    std::printf("Before change: %.5f %.5f\n", left_out[0], right_out[0]);
    std::printf("At change: %.5f %.5f\n", left_out[1], right_out[1]);
    if (!matches(left_out[0], 0.25f) || !matches(right_out[0], -0.125f) ||
        !matches(left_out[1], 0.0625f) || !matches(right_out[1], -0.03125f)) {
        return 1;
    }
    // The next block has no new events and uses the last successful curve.
    if (!compressor.process_sidechain_planar(inputs, outputs, key.size(), 2, detector, 1)) {
        return 1;
    }
    std::printf("Next block: %.5f %.5f\n", left_out[0], right_out[0]);
    for (std::size_t frame = 0; frame < key.size(); ++frame) {
        if (!matches(left_out[frame], 0.0625f) || !matches(right_out[frame], -0.03125f)) {
            return 1;
        }
    }
    return 0;
}

} // namespace

int main(int argc, char** argv) {
    if (argc == 2 && std::string_view(argv[1]) == "--curve") {
        return render_curve();
    }
    const bool planar = argc == 2 && std::string_view(argv[1]) == "--planar";
    if (argc != 1 && !planar) {
        std::fputs("Usage: portable_dsp_sidechain [--planar|--curve]\n", stderr);
        return 1;
    }
    // Program and key are aligned on the same frame clock.
    std::array<float, 6> music{0.5f, -0.25f, 0.5f, -0.25f, 0.5f, -0.25f};
    constexpr std::array<float, 3> key{0.0f, 1.0f, 0.0f};
    portable_dsp::Compressor compressor;
    const double threshold = 20 * std::log10(0.25);
    if (!compressor.prepare({48000, key.size(), 2}, {threshold, 2, 0, 0, 0, 0})) {
        return 1;
    }
    if (planar) {
        const float left[]{music[0], music[2], music[4]};
        float right[]{music[1], music[3], music[5]};
        float left_out[3]{};
        const float* inputs[]{left, right};
        float* outputs[]{left_out, right};
        const float* detector[]{key.data()};
        if (!compressor.process_sidechain_planar(inputs, outputs, key.size(), 2, detector, 1)) {
            return 1;
        }
        for (std::size_t frame = 0; frame < key.size(); ++frame) {
            music[frame * 2] = left_out[frame];
            music[frame * 2 + 1] = right[frame];
        }
    } else if (!compressor.process_sidechain(music.data(), key.size(), key.data(), 1)) {
        return 1;
    }
    for (std::size_t frame = 0; frame < key.size(); ++frame) {
        std::printf("%.3f %.3f %.3f\n", key[frame], music[frame * 2], music[frame * 2 + 1]);
    }
    return music == std::array<float, 6>{0.5f, -0.25f, 0.25f, -0.125f, 0.5f, -0.25f} ? 0 : 1;
}
