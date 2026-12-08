// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/parameter_descriptor.hpp>
#include <portable_dsp/process_spec.hpp>

#include <cstddef>
#include <limits>
#include <optional>
#include <vector>

namespace portable_dsp {

// A one-pole low-pass for finite Float32 samples. Each channel
// owns its history. The host serializes all calls to an instance.
class OnePoleLowPass final {
public:
    OnePoleLowPass() = default;
    OnePoleLowPass(const OnePoleLowPass&) = delete;
    OnePoleLowPass& operator=(const OnePoleLowPass&) = delete;

    // The upper cutoff boundary is half the sample rate and is excluded.
    // Return no descriptor when the sample rate has no positive finite half-rate.
    static constexpr std::optional<ParameterDescriptor<double>> cutoff_parameter(double sample_rate_hz) noexcept {
        const double nyquist = sample_rate_hz / 2;
        if (!(nyquist > 0 && sample_rate_hz <= std::numeric_limits<double>::max())) {
            return std::nullopt;
        }
        return ParameterDescriptor<double>{"cutoffHz", ParameterUnit::hertz, 0, nyquist, false, false};
    }

    // Allocate zero history with unity DC gain and a -3 dB point at cutoff_hz.
    // The cutoff must be strictly between zero and half the sample rate.
    // Invalid configuration or allocation failure preserves the previous stream.
    // Allocation failure propagates. Call prepare outside the audio callback.
    bool prepare(ProcessSpec spec, double cutoff_hz);

    // Change the cutoff of a prepared stream at a host-chosen block boundary.
    // The new cutoff applies to the next frame. History is retained and no
    // memory is allocated. An invalid cutoff or unprepared instance returns false.
    bool set_cutoff(double cutoff_hz) noexcept;

    // Clear history without changing the cutoff or block configuration.
    // Call reset outside the audio callback.
    void reset() noexcept;

    // Apply the filter in place to frames * channels interleaved samples.
    // A prepared instance accepts an empty null block. Invalid calls leave
    // audio and history untouched. Processing allocates no memory.
    bool process(float* interleaved, std::size_t frames) noexcept;

    // Apply the same filter to one writable buffer per channel. Buffers
    // must hold frames samples, and routes must satisfy the separate-buffer
    // rules below.
    bool process_planar(float* const* buffers, std::size_t frames, std::size_t channels) noexcept;

    // Outputs must not overlap one another. An output may exactly match its
    // own input. Other input/output overlaps fail before processing.
    // Empty blocks permit null arrays when the channel count matches.
    bool process_planar(const float* const* inputs, float* const* outputs,
                        std::size_t frames, std::size_t channels) noexcept;

private:
    template <typename Block>
    void process_block(Block block, std::size_t frames) noexcept;

    std::vector<double> history_;
    std::size_t max_block_frames_{};
    double alpha_{};
    double sample_rate_hz_{};
};

}  // namespace portable_dsp
