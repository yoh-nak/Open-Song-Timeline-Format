// SPDX-License-Identifier: MIT
#include <portable_dsp/compressor.hpp>

#include <array>
#include <cmath>
#include <cstdio>
#include <limits>

namespace {

bool check_layouts_and_release() {
    constexpr portable_dsp::CompressorSettings settings{0, 2, 0, 1, 3, 0};
    constexpr std::array<float, 10> input{4, 0.5f, 0.25f, 0.5f, 0.125f, -0.25f, 0.125f, -0.25f, 0.5f, -8};
    constexpr std::array<float, 10> expected{2.5155332f, 0.31444165f, 0.17886959f, 0.35773918f,
                                             0.10307757f, -0.20615514f, 0.11787255f, -0.2357451f,
                                             0.21377131f, -3.4203408f};
    portable_dsp::Compressor compressor;
    if (compressor.process(nullptr, 0) || !compressor.prepare({48000, 5, 2}, settings)) {
        return false;
    }
    auto all = input;
    if (!compressor.process(all.data(), 5)) {
        return false;
    }
    for (std::size_t index = 0; index < all.size(); ++index) {
        if (std::abs(all[index] - expected[index]) > 5e-7f) {
            return false;
        }
    }

    compressor.reset();
    std::array<float, 4> start{input[0], input[1], input[2], input[3]};
    const float left[]{input[4], input[6], input[8]};
    float right[]{input[5], input[7], input[9]};
    const float* inputs[]{left, right};
    float left_out[]{0, 0, 0};
    float* outputs[]{left_out, right};
    float* aliased[]{left_out, left_out};
    return compressor.process(start.data(), 2) && compressor.process(nullptr, 0) &&
           !compressor.process_planar(inputs, aliased, 3, 2) &&
           compressor.process_planar(inputs, outputs, 3, 2) &&
           start == std::array<float, 4>{all[0], all[1], all[2], all[3]} &&
           left_out[0] == all[4] && right[0] == all[5] && left_out[1] == all[6] && right[1] == all[7] &&
           left_out[2] == all[8] && right[2] == all[9];
}

bool check_soft_knee_and_makeup() {
    portable_dsp::Compressor compressor;
    std::array<float, 4> input{0.125f, 0.5f, 1.0f, 2.0f};
    constexpr std::array<float, 4> expected{0.1765672f, 0.6482269f, 1.0f, 1.4142136f};
    if (!compressor.prepare({48000, input.size(), 1}, {-6, 2, 12, 0, 0, 3}) ||
        !compressor.process(input.data(), input.size())) {
        return false;
    }
    for (std::size_t index = 0; index < input.size(); ++index) {
        if (std::abs(input[index] - expected[index]) > 5e-7f) {
            return false;
        }
    }
    return true;
}

bool check_sidechain() {
    constexpr portable_dsp::ProcessSpec spec{48000, 4, 2};
    const double threshold = 20 * std::log10(0.25);
    constexpr std::array<float, 8> program{0.5f, -0.25f, 0.5f, -0.25f, 0.5f, -0.25f, 0.5f, -0.25f};
    constexpr std::array<float, 4> mono{0, -1, 0.25f, 0};
    constexpr std::array<float, 8> stereo{0, 0, 0.125f, -1, 0.25f, -0.125f, 0, 0};
    portable_dsp::Compressor compressor;
    auto exact = program;
    if (compressor.process_sidechain(nullptr, 0, nullptr, 1) ||
        !compressor.prepare(spec, {threshold, 2, 0, 0, 0, 0}) ||
        !compressor.process_sidechain(exact.data(), 4, mono.data(), 1) ||
        exact != std::array<float, 8>{0.5f, -0.25f, 0.25f, -0.125f, 0.5f, -0.25f, 0.5f, -0.25f}) {
        return false;
    }

    const portable_dsp::CompressorSettings smooth{threshold, 2, 0, 2, 5, 0};
    portable_dsp::Compressor reference;
    auto one_block = program;
    auto split = program;
    if (!reference.prepare(spec, smooth) || !compressor.prepare(spec, smooth) ||
        !reference.process_sidechain(one_block.data(), 4, stereo.data(), 2) ||
        !compressor.process_sidechain(split.data(), 2, mono.data(), 1)) {
        return false;
    }
    std::array<float, 2> invalid{0, std::numeric_limits<float>::quiet_NaN()};
    auto invalid_program = std::array<float, 4>{0.5f, -0.25f, std::numeric_limits<float>::infinity(), -0.25f};
    auto unchanged = split;
    if (compressor.process_sidechain(split.data() + 4, 2, invalid.data(), 1) || split != unchanged ||
        compressor.process_sidechain(invalid_program.data(), 2, stereo.data() + 4, 2) ||
        invalid_program != std::array<float, 4>{0.5f, -0.25f, std::numeric_limits<float>::infinity(), -0.25f} ||
        compressor.process_sidechain(split.data() + 4, 2, split.data() + 3, 1) || split != unchanged ||
        compressor.process_sidechain(split.data() + 4, 2, nullptr, 1) ||
        compressor.process_sidechain(split.data() + 4, 2, stereo.data(), 3) ||
        !compressor.process_sidechain(nullptr, 0, nullptr, 2) ||
        !compressor.process_sidechain(split.data() + 4, 2, stereo.data() + 4, 2) || split != one_block) {
        return false;
    }
    float left[]{0.5f}, right[]{-0.25f};
    float* planar[]{left, right};
    std::array<float, 2> interleaved{0.5f, -0.25f};
    return compressor.process_planar(planar, 1, 2) && reference.process(interleaved.data(), 1) &&
           left[0] == interleaved[0] && right[0] == interleaved[1];
}

bool check_planar_sidechain() {
    constexpr portable_dsp::ProcessSpec spec{48000, 4, 2};
    constexpr portable_dsp::CompressorSettings settings{-12, 2, 0, 2, 5, 0};
    std::array<float, 8> interleaved{0.5f, -0.25f, 0.25f, -0.125f, 0.5f, -0.25f, 0.25f, -0.125f};
    constexpr std::array<float, 8> stereo_key{0, -1, 0.125f, 0, 0.5f, -0.25f, 0.25f, 0};
    const float left[]{0.25f, 0.5f, 0.25f};
    float right[]{-0.125f, -0.25f, -0.125f};
    const float key_left[]{0.125f, 0.5f, 0.25f};
    const float key_right[]{0, -0.25f, 0};
    const float* key[]{key_left, key_right};
    const float* inputs[]{left, right};
    float left_out[]{7, 7, 7, 7};
    float* outputs[]{left_out, right};
    const float* overlaps_output[]{key_left, left_out + 1};
    const float* missing_plane[]{nullptr, key_right};
    const float nonfinite[]{0, 0, std::numeric_limits<float>::quiet_NaN()};
    const float* bad_key[]{key_left, nonfinite};
    portable_dsp::Compressor compressor;
    portable_dsp::Compressor reference;
    float first[]{0.5f, -0.25f};
    if (!reference.prepare(spec, settings) || !compressor.prepare(spec, settings) ||
        !reference.process_sidechain(interleaved.data(), 4, stereo_key.data(), 2) ||
        !compressor.process_sidechain(first, 1, stereo_key.data(), 2) ||
        compressor.process_sidechain_planar(inputs, outputs, 3, 2, overlaps_output, 2) ||
        compressor.process_sidechain_planar(inputs, outputs, 3, 2, missing_plane, 2) ||
        compressor.process_sidechain_planar(inputs, outputs, 3, 2, nullptr, 1) ||
        compressor.process_sidechain_planar(inputs, outputs, 3, 2, bad_key, 2) ||
        left_out[0] != 7 || left_out[1] != 7 || left_out[2] != 7 ||
        right[0] != -0.125f || right[1] != -0.25f || right[2] != -0.125f ||
        !compressor.process_sidechain_planar(nullptr, nullptr, 0, 2, nullptr, 1) ||
        !compressor.process_sidechain_planar(inputs, outputs, 3, 2, key, 2)) {
        return false;
    }
    const std::array<float, 8> mixed{first[0], first[1], left_out[0], right[0],
                                     left_out[1], right[1], left_out[2], right[2]};
    return mixed == interleaved && left_out[3] == 7 && key_left[1] == 0.5f && key_right[1] == -0.25f;
}

bool check_curve_events() {
    portable_dsp::Compressor compressor;
    const float program[]{0.5f, -0.5f, 0.25f};
    const float key[]{4, 4, 4};
    const float broken_key[]{4, 4, std::numeric_limits<float>::quiet_NaN()};
    float output[]{9, 9, 9};
    const float* inputs[]{program}, *detector[]{key}, *broken_detector[]{broken_key};
    float* outputs[]{output};
    const portable_dsp::CompressorCurveEvent duplicate[]{ {1, 0, 2}, {1, 0, 4} };
    const portable_dsp::CompressorCurveEvent change{1, 0, 2};
    if (!compressor.prepare({48000, 3, 1}, {0, 1, 0, 0, 0, 0}) ||
        compressor.process_sidechain_planar(inputs, outputs, 3, 1, detector, 1, duplicate, 2) ||
        compressor.process_sidechain_planar(inputs, outputs, 3, 1, broken_detector, 1, &change, 1) ||
        output[0] != 9 || output[1] != 9 || output[2] != 9 ||
        !compressor.process_sidechain_planar(inputs, outputs, 3, 1, detector, 1) || output[1] != -0.5f ||
        !compressor.process_sidechain_planar(inputs, outputs, 3, 1, detector, 1, &change, 1) ||
        output[0] != 0.5f || output[1] != -0.25f || output[2] != 0.125f) return false;
    compressor.reset();
    return compressor.process_sidechain_planar(inputs, outputs, 1, 1, detector, 1) && output[0] == 0.25f;
}

bool check_detector_gain_floor() {
    constexpr portable_dsp::ProcessSpec spec{48000, 6, 1};
    constexpr portable_dsp::CompressorSettings settings{0, 1, 0, 0, 0, 6};
    constexpr std::array<float, 6> program{0.5f, -0.5f, 0.5f, -0.5f, 0.5f, -0.5f};
    const float quiet = std::numeric_limits<float>::denorm_min();
    const std::array<float, 6> key{0, quiet, 1e-21f, 1, -quiet, 0};
    const double threshold = 20 * std::log10(0.25);
    const portable_dsp::CompressorCurveEvent full_event{2, threshold, 2}, split_event{0, threshold, 2};
    portable_dsp::Compressor whole, segmented;
    std::array<float, 6> actual{}, split{};
    const float* inputs[]{program.data()}, *detector[]{key.data()};
    float* outputs[]{actual.data()}, *split_outputs[]{split.data()};
    const float* remaining_inputs[]{program.data() + 2}, *remaining_detector[]{key.data() + 2};
    float* remaining_outputs[]{split.data() + 2};
    if (!whole.prepare(spec, settings) || !segmented.prepare(spec, settings) ||
        !whole.process_sidechain_planar(inputs, outputs, 6, 1, detector, 1, &full_event, 1) ||
        !segmented.process_sidechain_planar(inputs, split_outputs, 2, 1, detector, 1) ||
        !segmented.process_sidechain_planar(remaining_inputs, remaining_outputs, 4, 1, remaining_detector, 1,
                                          &split_event, 1) || actual != split) return false;
    const auto quiet_output = static_cast<float>(0.5 * std::pow(10.0, 6.0 / 20.0));
    return actual[0] == quiet_output && actual[1] == -quiet_output && actual[2] == quiet_output &&
           actual[3] == -quiet_output / 2 && actual[4] == quiet_output && actual[5] == -quiet_output;
}

bool check_transactionality() {
    constexpr portable_dsp::ProcessSpec spec{48000, 2, 2};
    constexpr portable_dsp::CompressorSettings settings{-6, 2, 12, 0, 3, 24};
    portable_dsp::Compressor compressor;
    portable_dsp::Compressor reference;
    if (!compressor.prepare(spec, settings) || !reference.prepare(spec, settings)) {
        return false;
    }
    std::array<float, 2> seed{1, 0.5f};
    auto control = seed;
    if (!compressor.process(seed.data(), 1) || !reference.process(control.data(), 1) || seed != control) {
        return false;
    }
    auto invalid = settings;
    invalid.ratio = std::numeric_limits<double>::infinity();
    std::array<float, 4> non_finite{2, 1, 1, std::numeric_limits<float>::quiet_NaN()};
    std::array<float, 2> next{0.125f, 0.25f};
    control = next;
    if (compressor.prepare(spec, invalid) || compressor.prepare({48000, std::numeric_limits<std::size_t>::max(), 2}, settings) ||
        compressor.process(non_finite.data(), 2) || non_finite[0] != 2 || non_finite[1] != 1 ||
        non_finite[2] != 1 || !std::isnan(non_finite[3]) ||
        !compressor.process(next.data(), 1) || !reference.process(control.data(), 1) || next != control) {
        return false;
    }

    constexpr portable_dsp::CompressorSettings makeup{0, 1, 0, 0, 0, 24};
    std::array<float, 4> overflow{1, 0.5f, 1, std::numeric_limits<float>::max()};
    const auto original = overflow;
    return compressor.prepare(spec, makeup) && !compressor.process(overflow.data(), 2) && overflow == original;
}

}  // namespace

int main() {
    if (!check_layouts_and_release() || !check_soft_knee_and_makeup() || !check_sidechain() ||
        !check_planar_sidechain() || !check_detector_gain_floor() || !check_curve_events() || !check_transactionality()) {
        std::fputs("Compressor stereo, layout or transactional verification failed.\n", stderr);
        return 1;
    }
}
