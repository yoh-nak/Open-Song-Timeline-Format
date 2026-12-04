// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/process_spec.hpp>

#include <cstddef>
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
