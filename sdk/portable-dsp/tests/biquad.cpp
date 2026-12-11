// SPDX-License-Identifier: MIT
#include <portable_dsp/biquad.hpp>

#include <array>
#include <cmath>
#include <complex>
#include <cstdio>
#include <limits>

namespace {

constexpr portable_dsp::BiquadCoefficients coefficients{0.25, 0.5, 0.25, -0.5, 0.25};
constexpr std::array<float, 6> expected{0.25f, 0.625f, 0.5f, 0.09375f, -0.078125f, -0.0625f};

bool check_impulse() {
    constexpr portable_dsp::ProcessSpec spec{48000, 6, 2};
    constexpr std::array<float, 12> input{1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0};
    auto planar_left = std::array<float, 6>{1, 0, 0, 0, 0, 0};
    const std::array<float, 6> planar_right{};
    std::array<float, 6> left_output{};
    std::array<float, 6> right_output{};
    const float* planar_inputs[]{planar_left.data(), planar_right.data()};
    float* planar_outputs[]{left_output.data(), right_output.data()};
    auto single = input;
    auto split = input;
    portable_dsp::Biquad filter;
    if (filter.process(nullptr, 0) || !filter.prepare(spec, coefficients) ||
        !filter.process(single.data(), 6)) {
        return false;
    }
    filter.reset();
    if (!filter.process(split.data(), 2) || !filter.process(nullptr, 0) ||
        filter.prepare(spec, {0.25, 0.5, 0.25, -1.25, 0.25}) ||
        filter.prepare(spec, {0.25, 0.5, 0.25, 0, 1}) ||
        !filter.process(split.data() + 4, 4) || split != single) {
        return false;
    }
    filter.reset();
    if (!filter.process_planar(planar_inputs, planar_outputs, 6, 2) ||
        left_output != expected || right_output != planar_right || planar_left[0] != 1) {
        return false;
    }
    for (std::size_t frame = 0; frame < expected.size(); ++frame) {
        if (single[frame * 2] != expected[frame] || single[frame * 2 + 1] != 0) {
            return false;
        }
    }
    return true;
}

bool check_failed_block() {
    portable_dsp::Biquad filter;
    if (!filter.prepare({48000, 2, 1}, {1, 2, 0, 0, 0})) {
        return false;
    }
    float seed = 1;
    if (!filter.process(&seed, 1) || seed != 1) {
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

bool check_denominator_boundaries() {
    constexpr portable_dsp::ProcessSpec spec{48000, 2, 1};
    portable_dsp::Biquad filter;
    std::array<float, 2> signal{1, 0};
    if (!filter.prepare(spec, {1, 0, 0, 1e-16, -0.9999999999999999}) ||
        filter.prepare(spec, {1, 0, 0, 0x1p-53, -0.9999999999999999}) ||
        !filter.process(signal.data(), 2) || signal != std::array<float, 2>{1, -1e-16f}) {
        return false;
    }
    signal = {1, 0};
    if (!filter.prepare(spec, {1, 0, 0, 1, 1e-16}) || !filter.process(signal.data(), 2) ||
        signal != std::array<float, 2>{1, -1}) {
        return false;
    }
    signal = {1, 0};
    return filter.prepare(spec, {1, 0, 0, 0.9999999999999999, -1e-16}) &&
           filter.process(signal.data(), 2) && signal == std::array<float, 2>{1, -1};
}

bool check_first_order_high_pass() {
    constexpr double rate = 48000;
    constexpr double cutoff = 1200;
    constexpr auto inf = std::numeric_limits<double>::infinity();
    const auto design = portable_dsp::design_first_order_high_pass(rate, cutoff);
    const auto near_nyquist = portable_dsp::design_first_order_high_pass(rate, 23999.99999);
    if (!design || !near_nyquist || near_nyquist->b0 - near_nyquist->b1 != 1 - near_nyquist->a1 ||
        portable_dsp::design_first_order_high_pass(0, cutoff) ||
        portable_dsp::design_first_order_high_pass(inf, cutoff) ||
        portable_dsp::design_first_order_high_pass(rate, inf) ||
        portable_dsp::design_first_order_high_pass(rate, 0) ||
        portable_dsp::design_first_order_high_pass(rate, rate / 2) ||
        portable_dsp::design_first_order_high_pass(rate, rate) ||
        portable_dsp::design_first_order_high_pass(rate, 1e-30)) {
        return false;
    }
    const auto response = [&](std::complex<double> z) {
        return std::abs((design->b0 + design->b1 * z + design->b2 * z * z) /
                        (1.0 + design->a1 * z + design->a2 * z * z));
    };
    constexpr double tau = 6.28318530717958647692;
    return response(1.0) == 0 && std::abs(response(-1.0) - 1) < 1e-12 &&
           std::abs(response(std::polar(1.0, -tau * cutoff / rate)) - std::sqrt(0.5)) < 1e-12;
}

double response_magnitude(portable_dsp::BiquadCoefficients c, std::complex<double> z) {
    return std::abs((c.b0 + c.b1 * z + c.b2 * z * z) / (1.0 + c.a1 * z + c.a2 * z * z));
}

bool check_peaking_eq() {
    using portable_dsp::design_peaking_eq;
    constexpr double rate = 48000;
    constexpr double center = 1200;
    constexpr double tau = 6.28318530717958647692;
    const auto boost = design_peaking_eq(rate, center, 1.2, 6);
    const auto cut = design_peaking_eq(rate, center, 1.2, -6);
    const auto flat = design_peaking_eq(rate, center, 1.2, 0);
    if (!boost || !cut || !flat || flat->b0 != 1 || flat->b1 != 0 || flat->b2 != 0 || flat->a1 != 0 || flat->a2 != 0 ||
        design_peaking_eq(rate, rate / 2, 1, 6) || design_peaking_eq(0, center, 1, 6) ||
        design_peaking_eq(rate, center, 0, 6) || design_peaking_eq(rate, center, 1, 1e9) ||
        design_peaking_eq(rate, 1e-30, 1, 6) || design_peaking_eq(rate, center, 1e20, 6)) {
        return false;
    }
    const auto at_center = std::polar(1.0, -tau * center / rate);
    const auto away = std::polar(1.0, -tau * center / (rate * 3));
    return std::abs(response_magnitude(*boost, 1.0) - 1) < 1e-12 &&
           std::abs(response_magnitude(*boost, -1.0) - 1) < 1e-12 &&
           std::abs(response_magnitude(*boost, at_center) - std::pow(10.0, .3)) < 1e-12 &&
           std::abs(response_magnitude(*cut, at_center) - std::pow(10.0, -.3)) < 1e-12 &&
           std::abs(response_magnitude(*boost, away) * response_magnitude(*cut, away) - 1) < 1e-12;
}

bool check_notch() {
    using portable_dsp::design_notch;
    constexpr double rate = 48000;
    constexpr double center = 60;
    constexpr double tau = 6.28318530717958647692;
    const auto broad = design_notch(rate, center, 1);
    const auto narrow = design_notch(rate, center, 5);
    if (!broad || !narrow || design_notch(0, center, 5) || design_notch(rate, rate / 2, 5) ||
        design_notch(rate, center, 0) || design_notch(rate, center, std::numeric_limits<double>::infinity()) ||
        design_notch(rate, 1e-30, 5) || design_notch(rate, center, 1e20)) {
        return false;
    }
    const auto at_center = std::polar(1.0, -tau * center / rate);
    const auto nearby = std::polar(1.0, -tau * 75 / rate);
    return response_magnitude(*narrow, at_center) < 1e-9 &&
           std::abs(response_magnitude(*narrow, 1.0) - 1) < 1e-10 &&
           std::abs(response_magnitude(*narrow, -1.0) - 1) < 1e-12 &&
           response_magnitude(*narrow, nearby) > response_magnitude(*broad, nearby);
}

bool check_band_pass() {
    using portable_dsp::design_band_pass;
    constexpr double rate = 48000;
    constexpr double center = 1200;
    constexpr double tau = 6.28318530717958647692;
    const auto broad = design_band_pass(rate, center, 1);
    const auto narrow = design_band_pass(rate, center, 5);
    if (!broad || !narrow || design_band_pass(0, center, 5) || design_band_pass(rate, rate / 2, 5) ||
        design_band_pass(rate, center, 0) || design_band_pass(rate, center, 1e20)) {
        return false;
    }
    const auto at_center = std::polar(1.0, -tau * center / rate);
    const auto away = std::polar(1.0, -tau * 6000 / rate);
    return std::abs(response_magnitude(*narrow, at_center) - 1) < 1e-12 &&
           response_magnitude(*narrow, 1.0) == 0 && response_magnitude(*narrow, -1.0) == 0 &&
           response_magnitude(*narrow, away) < response_magnitude(*broad, away);
}

bool check_shelf(bool high_shelf) {
    const auto design = high_shelf ? portable_dsp::design_high_shelf : portable_dsp::design_low_shelf;
    constexpr double rate = 48000;
    constexpr double center = 1200;
    constexpr double tau = 6.28318530717958647692;
    const auto boost = design(rate, center, 6);
    const auto cut = design(rate, center, -6);
    const auto flat = design(rate, center, 0);
    if (!boost || !cut || !flat || design(0, center, 6) || design(rate, rate / 2, 6) ||
        design(rate, center, 1e9) || design(rate, center, -1e9) ||
        design(rate, center, std::numeric_limits<double>::quiet_NaN()) || design(rate, 1e-30, 6)) {
        return false;
    }
    const auto at_center = std::polar(1.0, -tau * center / rate);
    const auto below_center = std::polar(1.0, -tau * (center / 2) / rate);
    const auto above_center = std::polar(1.0, -tau * (center * 2) / rate);
    const double midpoint = response_magnitude(*boost, at_center);
    const double boosted_edge = high_shelf ? -1 : 1;
    return flat->b0 == 1 && flat->b1 == 0 && flat->b2 == 0 && flat->a1 == 0 && flat->a2 == 0 &&
           std::abs(response_magnitude(*boost, boosted_edge) - std::pow(10.0, 0.3)) < 1e-12 &&
           std::abs(response_magnitude(*cut, boosted_edge) - std::pow(10.0, -0.3)) < 1e-12 &&
           std::abs(response_magnitude(*boost, -boosted_edge) - 1) < 1e-12 &&
           std::abs(midpoint - std::pow(10.0, 0.15)) < 1e-12 &&
           response_magnitude(*boost, high_shelf ? above_center : below_center) > midpoint &&
           response_magnitude(*boost, high_shelf ? below_center : above_center) < midpoint;
}

}  // namespace

int main() {
    if (!check_impulse() || !check_failed_block() || !check_denominator_boundaries() ||
        !check_first_order_high_pass() || !check_peaking_eq() || !check_notch() || !check_band_pass() ||
        !check_shelf(false) || !check_shelf(true)) {
        std::fputs("Biquad impulse, transactional block or coefficient verification failed.\n", stderr);
        return 1;
    }
    return 0;
}
