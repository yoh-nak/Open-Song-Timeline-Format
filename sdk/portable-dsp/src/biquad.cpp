// SPDX-License-Identifier: MIT
#include <portable_dsp/biquad.hpp>

#include "audio_block.hpp"

#include <algorithm>
#include <cmath>
#include <limits>

namespace portable_dsp {
namespace {

constexpr double pi = 3.14159265358979323846;

bool valid_coefficients(BiquadCoefficients coefficients) noexcept {
    const auto magnitude = std::abs(coefficients.a1);
    const auto a2 = coefficients.a2;
    // Compare the small difference directly near either end of the stability interval.
    const bool inside = magnitude < 0.5 ? magnitude < 1 + a2 : magnitude - 1 < a2;
    return std::isfinite(coefficients.b0) && std::isfinite(coefficients.b1) && std::isfinite(coefficients.b2) &&
           std::abs(a2) < 1 && inside;
}

std::optional<double> center_angle(double sample_rate_hz, double center_hz, double quality_factor) noexcept {
    if (!std::isfinite(sample_rate_hz) || sample_rate_hz <= 0 || !std::isfinite(center_hz) || center_hz <= 0 ||
        !std::isfinite(quality_factor) || quality_factor <= 0) {
        return std::nullopt;
    }
    const double ratio = center_hz / sample_rate_hz;
    if (!(0 < ratio && ratio < 0.5)) {
        return std::nullopt;
    }
    return 2 * pi * ratio;
}

}  // namespace

std::optional<BiquadCoefficients> design_first_order_high_pass(
    double sample_rate_hz, double cutoff_hz) noexcept {
    if (!std::isfinite(sample_rate_hz) || !std::isfinite(cutoff_hz) ||
        sample_rate_hz <= 0 || cutoff_hz <= 0) {
        return std::nullopt;
    }
    const double ratio = cutoff_hz / sample_rate_hz;
    if (!(ratio < 0.5)) {
        return std::nullopt;
    }
    const double pole = 2 / (1 + std::tan(pi * ratio)) - 1;
    if (!(std::abs(pole) < 1)) {
        return std::nullopt;
    }
    // Normalize using the representable pole, especially close to Nyquist.
    const double gain = (1 + pole) / 2;
    return BiquadCoefficients{gain, -gain, 0, -pole, 0};
}

std::optional<BiquadCoefficients> design_peaking_eq(
    double sample_rate_hz, double center_hz, double quality_factor, double gain_db) noexcept {
    const auto omega = center_angle(sample_rate_hz, center_hz, quality_factor);
    if (!omega || !std::isfinite(gain_db)) {
        return std::nullopt;
    }
    if (gain_db == 0) {
        return BiquadCoefficients{1, 0, 0, 0, 0};
    }
    // Peaking response from the W3C Audio EQ Cookbook.
    const double amplitude = std::pow(10.0, gain_db / 40.0);
    const double alpha = (std::sin(*omega) / 2) / quality_factor;
    if (!(0 < amplitude && std::isfinite(amplitude) && 0 < alpha && std::isfinite(alpha))) {
        return std::nullopt;
    }
    const double feedback = alpha / amplitude;
    const double numerator = alpha * amplitude;
    const double scale = 1 + feedback;
    const double middle = -2 * std::cos(*omega) / scale;
    const BiquadCoefficients coefficients{(1 + numerator) / scale, middle, (1 - numerator) / scale,
                                          middle, (1 - feedback) / scale};
    if (!valid_coefficients(coefficients)) {
        return std::nullopt;
    }
    return coefficients;
}

std::optional<BiquadCoefficients> design_notch(
    double sample_rate_hz, double center_hz, double quality_factor) noexcept {
    const auto omega = center_angle(sample_rate_hz, center_hz, quality_factor);
    if (!omega) {
        return std::nullopt;
    }
    // Notch response from the W3C Audio EQ Cookbook.
    const double alpha = (std::sin(*omega) / 2) / quality_factor;
    if (!(0 < alpha && std::isfinite(alpha))) {
        return std::nullopt;
    }
    const double scale = 1 + alpha;
    const double edge = 1 / scale;
    const double middle = -2 * std::cos(*omega) / scale;
    const BiquadCoefficients coefficients{edge, middle, edge, middle, (1 - alpha) / scale};
    if (!valid_coefficients(coefficients)) {
        return std::nullopt;
    }
    return coefficients;
}

std::optional<BiquadCoefficients> design_band_pass(
    double sample_rate_hz, double center_hz, double quality_factor) noexcept {
    const auto omega = center_angle(sample_rate_hz, center_hz, quality_factor);
    if (!omega) {
        return std::nullopt;
    }
    // Unity-peak band-pass response from the W3C Audio EQ Cookbook.
    const double alpha = (std::sin(*omega) / 2) / quality_factor;
    if (!(0 < alpha && std::isfinite(alpha))) {
        return std::nullopt;
    }
    const double scale = 1 + alpha;
    const double edge = alpha / scale;
    const BiquadCoefficients coefficients{edge, 0, -edge, -2 * std::cos(*omega) / scale, (1 - alpha) / scale};
    if (!valid_coefficients(coefficients)) {
        return std::nullopt;
    }
    return coefficients;
}

namespace {

std::optional<BiquadCoefficients> design_shelf(
    double sample_rate_hz, double center_hz, double gain_db, bool high_shelf) noexcept {
    const auto omega = center_angle(sample_rate_hz, center_hz, 1);
    if (!omega || !std::isfinite(gain_db)) {
        return std::nullopt;
    }
    if (gain_db == 0) {
        return BiquadCoefficients{1, 0, 0, 0, 0};
    }
    // Audio EQ Cookbook shelf at the steepest monotonic slope (S = 1).
    // A high shelf reflects a low shelf around half Nyquist. Reflect the
    // cosine directly so a small center frequency survives the transform.
    const double amplitude = std::pow(10.0, gain_db / 40.0);
    const double direction = high_shelf ? -1.0 : 1.0;
    const double cosine = std::cos(*omega) * direction;
    const double beta = std::sqrt(amplitude) * std::sqrt(2.0) * std::sin(*omega);
    const double low = (amplitude + 1) - (amplitude - 1) * cosine;
    const double high = (amplitude + 1) + (amplitude - 1) * cosine;
    const double a0 = high + beta;
    if (!(amplitude > 0 && beta > 0 && std::isfinite(a0) && a0 > 0)) {
        return std::nullopt;
    }
    const BiquadCoefficients coefficients{
        (low + beta) / a0 * amplitude,
        2 * ((amplitude - 1) - (amplitude + 1) * cosine) / a0 * amplitude * direction,
        (low - beta) / a0 * amplitude,
        -2 * ((amplitude - 1) + (amplitude + 1) * cosine) / a0 * direction,
        (high - beta) / a0,
    };
    if (!valid_coefficients(coefficients)) {
        return std::nullopt;
    }
    return coefficients;
}

}  // namespace

std::optional<BiquadCoefficients> design_low_shelf(
    double sample_rate_hz, double center_hz, double gain_db) noexcept {
    return design_shelf(sample_rate_hz, center_hz, gain_db, false);
}

std::optional<BiquadCoefficients> design_high_shelf(
    double sample_rate_hz, double center_hz, double gain_db) noexcept {
    return design_shelf(sample_rate_hz, center_hz, gain_db, true);
}

bool Biquad::prepare(ProcessSpec spec, BiquadCoefficients coefficients) {
    if (!std::isfinite(spec.sample_rate_hz) || spec.sample_rate_hz <= 0 ||
        spec.channels == 0 || spec.channels > history_.max_size() || spec.max_block_frames == 0 ||
        spec.max_block_frames > output_.max_size() / spec.channels ||
        !valid_coefficients(coefficients)) {
        return false;
    }

    std::vector<History> history(spec.channels);
    std::vector<History> next_history(spec.channels);
    std::vector<float> output(spec.max_block_frames * spec.channels);
    history_.swap(history);
    next_history_.swap(next_history);
    output_.swap(output);
    coefficients_ = coefficients;
    max_block_frames_ = spec.max_block_frames;
    return true;
}

void Biquad::reset() noexcept {
    std::fill(history_.begin(), history_.end(), History{});
}

bool Biquad::process(float* interleaved, std::size_t frames) noexcept {
    if (history_.empty() || frames > max_block_frames_ || (interleaved == nullptr && frames != 0)) {
        return false;
    }
    return process_block(detail::InterleavedBlock{interleaved, history_.size()}, frames);
}

bool Biquad::process_planar(float* const* buffers, std::size_t frames, std::size_t channels) noexcept {
    return process_planar(buffers, buffers, frames, channels);
}

bool Biquad::process_planar(const float* const* inputs, float* const* outputs,
                            std::size_t frames, std::size_t channels) noexcept {
    const detail::PlanarBlock block{inputs, outputs, channels};
    if (history_.empty() || frames > max_block_frames_ || channels != history_.size() ||
        !block.valid_routes(frames)) {
        return false;
    }
    return process_block(block, frames);
}

template <typename Block>
bool Biquad::process_block(Block block, std::size_t frames) noexcept {
    if (frames == 0) {
        return true;
    }
    std::copy(history_.begin(), history_.end(), next_history_.begin());
    const auto coefficients = coefficients_;
    const auto channels = history_.size();
    constexpr double max_sample = std::numeric_limits<float>::max();
    for (std::size_t frame = 0; frame < frames; ++frame) {
        for (std::size_t channel = 0; channel < channels; ++channel) {
            const double input = block.input(frame, channel);
            if (!std::isfinite(input)) {
                return false;
            }
            History& state = next_history_[channel];
            double sample = coefficients.b0 * input;
            sample += coefficients.b1 * state.x1;
            sample += coefficients.b2 * state.x2;
            sample -= coefficients.a1 * state.y1;
            sample -= coefficients.a2 * state.y2;
            if (!(std::abs(sample) <= max_sample)) {
                return false;
            }
            output_[frame * channels + channel] = static_cast<float>(sample);
            state = {input, state.x1, sample, state.y1};
        }
    }
    for (std::size_t frame = 0; frame < frames; ++frame) {
        for (std::size_t channel = 0; channel < channels; ++channel) {
            block.sample(frame, channel) = output_[frame * channels + channel];
        }
    }
    history_.swap(next_history_);
    return true;
}

}  // namespace portable_dsp
