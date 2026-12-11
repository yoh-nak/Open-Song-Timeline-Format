// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/process_spec.hpp>

#include <cstddef>
#include <optional>
#include <vector>

namespace portable_dsp {

// Normalized real coefficients with a0 = 1. The feedback coefficients
// are subtracted in the recurrence.
struct BiquadCoefficients {
    double b0;
    double b1;
    double b2;
    double a1;
    double a2;
};

// Designs a first-order high-pass with a -3 dB cutoff and unity gain at
// Nyquist. Use the same sample rate when preparing Biquad. Returns no
// coefficients for invalid frequencies or poles rounded to the unit circle.
std::optional<BiquadCoefficients> design_first_order_high_pass(
    double sample_rate_hz, double cutoff_hz) noexcept;

// Designs a bell EQ with unity gain at DC and Nyquist and gain_db at
// center_hz. quality_factor is the Audio EQ Cookbook peaking Q.
// Returns no coefficients for invalid or numerically unstable settings.
std::optional<BiquadCoefficients> design_peaking_eq(
    double sample_rate_hz, double center_hz, double quality_factor, double gain_db) noexcept;

// Designs a notch at center_hz with positive quality_factor and unity at DC and Nyquist.
// Returns no coefficients for invalid or numerically unstable settings.
std::optional<BiquadCoefficients> design_notch(
    double sample_rate_hz, double center_hz, double quality_factor) noexcept;

// Designs a band-pass with unity gain at center_hz, a positive Q and zeros at DC and Nyquist.
// Returns no coefficients for invalid or numerically unstable settings.
std::optional<BiquadCoefficients> design_band_pass(
    double sample_rate_hz, double center_hz, double quality_factor) noexcept;

// Designs a monotonic low shelf with gain_db at DC and unity at Nyquist.
// center_hz is the half-gain point in dB. Returns no coefficients for invalid
// or numerically unstable settings.
std::optional<BiquadCoefficients> design_low_shelf(
    double sample_rate_hz, double center_hz, double gain_db) noexcept;

// Designs a monotonic high shelf with unity at DC and gain_db at Nyquist.
// center_hz is the half-gain point in dB. Invalid or unstable settings fail.
std::optional<BiquadCoefficients> design_high_shelf(
    double sample_rate_hz, double center_hz, double gain_db) noexcept;

class Biquad final {
public:
    Biquad() = default;
    Biquad(const Biquad&) = delete;
    Biquad& operator=(const Biquad&) = delete;

    // Prepare independent zero-valued history for each channel. Coefficients
    // must be finite and the poles must lie strictly inside the unit circle.
    // Invalid configuration returns false, allocation failure propagates,
    // and both preserve any prepared stream. Call outside the audio callback.
    bool prepare(ProcessSpec spec, BiquadCoefficients coefficients);

    // Clear all history while retaining the configuration. Call off the callback.
    void reset() noexcept;

    // In-place interleaved Float32 processing. Both processing layouts allocate
    // no memory after preparation. Invalid buffers, non-finite samples and
    // results outside finite Float32 range leave audio and history untouched.
    // A prepared instance accepts an empty null block. Serialize calls.
    bool process(float* interleaved, std::size_t frames) noexcept;
    bool process_planar(float* const* buffers, std::size_t frames, std::size_t channels) noexcept;

    // An output may exactly match its own input. Other input/output overlap
    // and overlapping outputs are invalid. Each buffer holds frames samples.
    bool process_planar(const float* const* inputs, float* const* outputs,
                        std::size_t frames, std::size_t channels) noexcept;

private:
    struct History {
        double x1{};
        double x2{};
        double y1{};
        double y2{};
    };

    template <typename Block>
    bool process_block(Block block, std::size_t frames) noexcept;

    std::vector<History> history_;
    std::vector<History> next_history_;
    std::vector<float> output_;
    BiquadCoefficients coefficients_{};
    std::size_t max_block_frames_{};
};

}  // namespace portable_dsp
