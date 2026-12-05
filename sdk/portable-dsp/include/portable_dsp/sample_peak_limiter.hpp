// SPDX-License-Identifier: MIT
#pragma once

#include <portable_dsp/process_spec.hpp>

#include <cstddef>

namespace portable_dsp {

struct SamplePeakLimiterSettings {
    double ceiling_db{};
    std::size_t release_frames{};
};

// Zero-lookahead limiting with one gain shared by all channels.
class SamplePeakLimiter final {
public:
    // A rejected configuration retains any prepared stream.
    bool prepare(ProcessSpec spec, SamplePeakLimiterSettings settings) noexcept;
    void reset() noexcept;

    // Each successful frame advances the release. An invalid block leaves both
    // the buffers and gain unchanged. Calls on an instance must be serialized.
    bool process(float* interleaved, std::size_t frames) noexcept;
    bool process_planar(float* const* buffers, std::size_t frames, std::size_t channels) noexcept;
    bool process_planar(const float* const* inputs, float* const* outputs,
                        std::size_t frames, std::size_t channels) noexcept;

private:
    template <typename Block>
    bool process_block(Block block, std::size_t frames) noexcept;

    std::size_t channels_{};
    std::size_t max_block_frames_{};
    double ceiling_{1};
    float output_ceiling_{1};
    double release_{};
    double gain_{1};
};

}  // namespace portable_dsp
